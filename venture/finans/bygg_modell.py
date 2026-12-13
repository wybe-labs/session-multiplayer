#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bygg_modell.py - genererer Krino_finansmodell.xlsx med levende formler.

Modellen bygges fra bunnen hver gang. Alle forutsetninger ligger i arket
"Forutsetninger" (globale) og "Klinikker" (per klinikk). Ingen tall er
hardkodet i formlene utover enhetsomregninger (12 mnd/år, 60 min/time, MNOK).

Bruk:
  python3 bygg_modell.py              # bygg + scenariokjøring i LibreOffice + CSV-eksport
  python3 bygg_modell.py --kun-bygg   # bare bygg arbeidsboken (krever ikke LibreOffice)

Krav: Python 3, openpyxl. For scenariokjøring/CSV: LibreOffice (soffice) på PATH.
Kilder: venture/BESLUTNINGER.md og venture/research/01-12 (se kolonnen "Kilde").
"""
import argparse
import csv
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

HER = Path(__file__).resolve().parent
UT = HER / "Krino_finansmodell.xlsx"
CSV_DIR = HER / "csv"
STATISK_JSON = HER / "csv" / "scenarioresultater.json"

D = dt.datetime

# --------------------------------------------------------------------------------------
# Stil
# --------------------------------------------------------------------------------------
ARIAL = "Arial"
F_IN = Font(name=ARIAL, size=10, color="0000FF")
F_CALC = Font(name=ARIAL, size=10, color="000000")
F_CALC_B = Font(name=ARIAL, size=10, color="000000", bold=True)
F_BOLD = Font(name=ARIAL, size=10, bold=True)
F_HEAD = Font(name=ARIAL, size=10, bold=True, color="FFFFFF")
F_TITLE = Font(name=ARIAL, size=15, bold=True, color="0E1A24")
F_SUB = Font(name=ARIAL, size=10, italic=True, color="56626C")
F_TXT = Font(name=ARIAL, size=10, color="0E1A24")
F_NOTE = Font(name=ARIAL, size=9, italic=True, color="56626C")
F_STATIC = Font(name=ARIAL, size=10, color="8A5E17")
FILL_HEAD = PatternFill("solid", fgColor="0E1A24")   # Polarnatt
FILL_SEC = PatternFill("solid", fgColor="D7DDE0")    # Hårlinje
FILL_TOT = PatternFill("solid", fgColor="E9E1D8")    # Sand
FILL_KEY = PatternFill("solid", fgColor="FFFF00")    # nøkkelinput (scenariovelger)
FILL_IN = PatternFill("solid", fgColor="F4F6F5")     # Isbre
THIN = Side(style="thin", color="D7DDE0")
BOX = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)

FMT_MNOK = '#,##0.0;(#,##0.0);"-"'
FMT_MNOK2 = '#,##0.00;(#,##0.00);"-"'
FMT_MNOK3 = '#,##0.000;(#,##0.000);"-"'
FMT_INT = '#,##0;(#,##0);"-"'
FMT_NOK = '#,##0;(#,##0);"-"'
FMT_PCT = '0.0%;(0.0%);"-"'
FMT_DATE = 'mmm yyyy'
FMT_DATEF = 'dd.mm.yyyy'
FMT_FTE = '0.0;(0.0);"-"'
FMT_X = '0.00'
FMT_X3 = '0.000'
FMT_YEAR = '0'
FMT_FLAG = '0'

SCEN = ["Base", "Nedside", "Oppside"]


def put(ws, r, c, v, font=F_CALC, fmt=None, fill=None, align=None, border=None, comment=None):
    cell = ws.cell(row=r, column=c, value=v)
    if font is not None:
        cell.font = font
    if fmt:
        cell.number_format = fmt
    if fill is not None:
        cell.fill = fill
    if align is not None:
        cell.alignment = align
    if border is not None:
        cell.border = border
    if comment:
        cell.comment = Comment(comment, "Krino-modell")
    return cell


def header_row(ws, r, values, start_col=1, widths=None):
    for i, v in enumerate(values):
        put(ws, r, start_col + i, v, font=F_HEAD, fill=FILL_HEAD,
            align=Alignment(horizontal="center" if i else "left", vertical="center", wrap_text=True))


def section(ws, r, text, ncols):
    for c in range(1, ncols + 1):
        put(ws, r, c, None, fill=FILL_SEC)
    put(ws, r, 1, text, font=F_BOLD, fill=FILL_SEC)


def add_name(wb, name, ref):
    wb.defined_names[name] = DefinedName(name, attr_text=ref)


def q(sheet):
    return "'" + sheet + "'"


# --------------------------------------------------------------------------------------
# Sheet names
# --------------------------------------------------------------------------------------
S_FOR = "Forside"
S_INP = "Forutsetninger"
S_KL = "Klinikker"
S_M = "Månedlig"
S_A = "Årlig"
S_OE = "Oslo_enhet"
S_ET = "Etablering_Oslo"
S_KAP = "Kapital"
S_SEN = "Sensitivitet"
S_KTR = "Kontroller"

# Månedlig: kolonne D = tom "før modellstart", E..CJ = jan 2027 - des 2033, CL = sum
M_FIRST = 5
N_MONTHS = 84
M_LAST = M_FIRST + N_MONTHS - 1  # 88 = CJ
M_SUM = M_LAST + 2                # 90 = CL
MC = [CL(c) for c in range(M_FIRST, M_LAST + 1)]
MF, ML = MC[0], MC[-1]
YEARS = list(range(2027, 2034))  # 2027-2033
NY = len(YEARS)
Y0, Y1 = YEARS[0], YEARS[-1]

# --------------------------------------------------------------------------------------
# 1. Forutsetninger (globale inputs med scenario-kolonner)
# --------------------------------------------------------------------------------------
# Hver post: n=navn, l=tekst, u=enhet, v=verdi (eller tuple Base/Ned/Opp), f=format, s=kilde, k=kommentar
# calc=formel (svart, ingen scenario-kolonner)
INPUTS = [
    ("#", "1. Generelt, tid og valuta"),
    dict(n="inp_Start", l="Modellstart (første måned)", u="dato", v=D(2027, 1, 1), f=FMT_DATEF,
         s="Månedlig jan. 2027 - des. 2033 (BESLUTNINGER v1.3 §8 og §12 #12)"),
    dict(n="KrPerMNOK", l="Kroner per MNOK (enhetsomregning)", u="kr", v=1_000_000, f=FMT_NOK, s="Enhet"),
    dict(n="inp_Basisaar", l="Basisår for lønn, priser og kostnader", u="år", v=2027, f=FMT_YEAR,
         s="BESLUTNINGER v1.3 §4 (lønn 2027)"),
    dict(n="inp_P90", l="P90-åpning Oslo (kapital dimensjoneres hit)", u="dato", v=D(2028, 2, 1), f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §7 (P50 1.11.2027, P90 feb. 2028)"),
    dict(n="inp_EUR", l="Valutakurs EUR", u="NOK per EUR", v=10.73, f=FMT_X,
         s="notat 09 (innledning) / notat 12: Norges Bank 11.12.2026"),
    dict(n="inp_DKK", l="Valutakurs DKK", u="NOK per DKK", v=1.44, f=FMT_X,
         s="notat 09 (innledning): avledet av EUR/DKK 7,46"),

    ("#", "2. Priser (NOK per måling, sluttpris; helsetjenester er mva-unntatt i Norge, mval. § 3-2)"),
    dict(n="inp_Listepris", l="Listepris Krino Kroppsmåling", u="kr", v=(4490, 3990, 4490), f=FMT_NOK,
         s="BESLUTNINGER v1.3 §3. Nedside: prisport-fallback 3 990 (BESLUTNINGER v1.3 §3 og §11)"),
    dict(n="inp_Medlemspris", l="Krino Medlem (gjentak etter 12 mnd)", u="kr", v=(3790, 3390, 3790), f=FMT_NOK,
         s="BESLUTNINGER v1.3 §3. Nedside: notat 08 §2.1 (3 390)"),
    dict(n="inp_Grunnleggerpris", l="Grunnleggerpris (de første 2 000 private)", u="kr", v=(3690, 3290, 3690),
         f=FMT_NOK, s="BESLUTNINGER v1.3 §3. Nedside: notat 08 §2.1 (3 290)"),
    dict(n="inp_GrunnleggerSluttPlan", l="Grunnleggerpris: fast sluttdato (plan)", u="dato", v=D(2028, 1, 31),
         f=FMT_DATEF, s="BESLUTNINGER v1.3 §3"),
    dict(n="inp_Pilotpris", l="Pilotpris (400 inviterte, okt. 2027)", u="kr", v=2490, f=FMT_NOK,
         s="BESLUTNINGER v1.3 §3 og §7"),
    dict(n="inp_SammenPris", l="Krino Sammen (pris for to personer)", u="kr", v=(8290, 7190, 8290), f=FMT_NOK,
         s="BESLUTNINGER v1.3 §3. Nedside: notat 08 §2.1 (3 595 per person)"),
    dict(n="inp_SammenPers", l="Personer per Sammen-kjøp", u="pers.", v=2, f=FMT_INT, s="BESLUTNINGER v1.3 §3"),
    dict(n="inp_B2BPris", l="Krino Bedrift, vektet pris per ansatt", u="kr", v=(3590, 3200, 3590), f=FMT_NOK,
         s="BESLUTNINGER v1.3 §3 (3 890 / 3 590 / 3 290; vektet ca. 3 590). Nedside: notat 08 §2.1 (snitt 3 200)"),
    dict(n="inp_ForsikringPris", l="Forsikringspartner", u="kr", v=(3590, 3400, 3590), f=FMT_NOK,
         s="BESLUTNINGER v1.3 §3. Nedside: notat 08 §2.1 (3 400)"),
    dict(n="inp_RefListe", l="Referanse-listepris for prisindeks (utland)", u="kr", v=4490, f=FMT_NOK,
         s="Modellvalg: prisindeks i Klinikker = kundepris i NOK / 4 490", k="Holdes fast i alle scenarioer slik at prisendringer i Norge slår likt ut i alle land."),
    dict(n="inp_NyListe2029", l="Ny listepris fra 1.1.2029 (0 = ingen prissteg, bare KPI-justering)", u="kr",
         v=(4990, 0, 5290), f=FMT_NOK,
         s="BESLUTNINGER v1.3 §3 og §12 #1 (4 990 fra 1.1.2029 i Base, alle segmentpriser +11,1 %, deretter KPI). "
           "Nedside: prisporten nås ikke (0). Oppside: 5 290",
         k="Prissteget skalerer alle segmentpriser og lokalpriser i utlandet med samme indeks (inp_NyListe2029/inp_Listepris)."),
    dict(n="inp_PrisjustFraAar", l="Første år med prisjustering", u="år", v=2029, f=FMT_YEAR,
         s="notat 08 §2.1 (KPI +3 % fra 2029)"),
    dict(n="inp_Prisvekst", l="Årlig prisjustering (KPI) fra 2029", u="%/år", v=0.03, f=FMT_PCT,
         s="notat 08 §2.1"),
    dict(n="inp_FolgPris", l="Følgetjenester per måling (Krino Hud, hudlegetime, fjerning)", u="kr", v=200,
         f=FMT_NOK, s="BESLUTNINGER v1.3 §3 (200 kr fra år 2); notat 08 §2.1"),
    dict(n="inp_FolgFraAar", l="Følgetjenester fra driftsår", u="driftsår", v=2, f=FMT_INT,
         s="BESLUTNINGER v1.3 §3"),
    dict(n="inp_FolgCOGS", l="Varekost følgetjenester", u="% av oms.", v=0.40, f=FMT_PCT,
         s="Oppdrag; notat 08 §2.1"),

    ("#", "3. Kundemiks for nye kunder (andel av nye betalende målinger; privat liste/grunnlegger = resten)"),
    dict(n="inp_AndelSammen", l="Andel Krino Sammen", u="%", v=0.15, f=FMT_PCT, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_AndelForsikring", l="Andel forsikringspartner", u="%", v=0.08, f=FMT_PCT, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_B2BLav", l="Andel Krino Bedrift, 2027-2028", u="%", v=0.08, f=FMT_PCT,
         s="BESLUTNINGER v1.3 §4 (8 % i 2027-28); notat 09 §4.5 (7,5 % år 1)"),
    dict(n="inp_B2BHoy", l="Andel Krino Bedrift fra 2029", u="%", v=(0.15, 0.15, 0.20), f=FMT_PCT,
         s="BESLUTNINGER v1.3 §4 (15 %). Oppside: 20 % (oppdrag)"),
    dict(n="inp_B2BLavTilAar", l="Siste år med lav B2B-andel", u="år", v=2028, f=FMT_YEAR, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_AndelPrivatHoy", l="Andel privat liste/grunnlegger fra 2029 (beregnet)", u="%",
         calc="=1-inp_B2BHoy-inp_AndelSammen-inp_AndelForsikring", f=FMT_PCT, s="BESLUTNINGER v1.3 §4 (62 %)"),

    ("#", "4. Gjenkjøp"),
    dict(n="inp_GjenkjopForste", l="Gjenkjøp: førstegangskunder etter 12 mnd", u="%", v=0.45, f=FMT_PCT,
         s="BESLUTNINGER v1.3 §4 (ikke Nekos PR-tall på 75 %)"),
    dict(n="inp_GjenkjopMedlem", l="Gjenkjøp: medlemmer (gjentakere) etter nye 12 mnd", u="%", v=0.80,
         f=FMT_PCT, s="BESLUTNINGER v1.3 §4"),

    ("#", "5. Variable kostnader per måling (NOK, 2027-nivå, inkl. ikke-fradragsberettiget mva)"),
    dict(n="inp_Lab", l="Laboratoriepanel (Fürst, mva-fritt)", u="kr", v=(500, 700, 500), f=FMT_NOK,
         s="BESLUTNINGER v1.3 §4 og §12 #4 (500; fallback 650). Nedside 700: BESLUTNINGER v1.3 §12 #4"),
    dict(n="inp_POC", l="POC-blod (Afinion, HbA1c og lipider) inkl. mva", u="kr", v=250, f=FMT_NOK,
         s="BESLUTNINGER v1.3 §4; notat 08 §2.2"),
    dict(n="inp_Forbruk", l="Forbruk, fundus, KI og sky inkl. mva", u="kr", v=311, f=FMT_NOK,
         s="BESLUTNINGER v1.3 §4; notat 05 §7, notat 08 §2.2"),
    dict(n="inp_Betaling", l="Betalingsgebyr (Adyen)", u="kr", v=50, f=FMT_NOK, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_Hudlege", l="Ekstern hudlege (25 % x 350 kr)", u="kr", v=88, f=FMT_NOK,
         s="BESLUTNINGER v1.3 §2 og §4; notat 06 §7"),
    dict(n="inp_Oppfolging", l="Inkludert oppfølging i 12 mnd", u="kr", v=100, f=FMT_NOK, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_VarSum", l="Sum variabel kostnad per måling (beregnet)", u="kr",
         calc="=inp_Lab+inp_POC+inp_Forbruk+inp_Betaling+inp_Hudlege+inp_Oppfolging", f=FMT_NOK,
         s="BESLUTNINGER v1.3 §4 (1 300 kr; 1 299)"),
    dict(n="inp_KPI", l="Kostnadsvekst (KPI) for variable kostnader og drift", u="%/år", v=0.03, f=FMT_PCT,
         s="notat 08 §2.1 (KPI 3 %)"),

    ("#", "6. Kapasitet, opptrapping og tidsplan"),
    dict(n="inp_SlotMin", l="Slot per målesuite", u="min", v=45, f=FMT_INT, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_SlotTimer", l="Timer med slot-oppstart per suite per uke", u="t/uke", v=61, f=FMT_INT,
         s="notat 06 §2 (61 oppstarter/uke ved 60 min); notat 08 §2.6 (16 104 ved 45 min)"),
    dict(n="inp_Uker", l="Åpne uker per år", u="uker", v=49.5, f="0.0", s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_KapPerSuite", l="Teoretisk kapasitet per suite per år (beregnet)", u="målinger",
         calc="=inp_SlotTimer*60/inp_SlotMin*inp_Uker", f=FMT_INT, s="Beregnet"),
    dict(n="inp_RefSuiter", l="Referanse: suiter i Oslo-standarden", u="suiter", v=4, f=FMT_INT,
         s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_RefAreal", l="Referanse: areal Oslo Majorstuen", u="m²", v=567, f=FMT_INT,
         s="BESLUTNINGER v1.3 §5 (Oscars gate 20, ca. 567 m²)"),
    dict(n="inp_KapOslo", l="Teoretisk kapasitet Oslo, 4 suiter (beregnet)", u="målinger/år",
         calc="=inp_KapPerSuite*inp_RefSuiter", f=FMT_INT, s="BESLUTNINGER v1.3 §4 (≈ 16 100)"),
    dict(n="inp_Ramp1", l="Opptrapping: snitt driftsår 1 (andel av teoretisk)", u="%", v=(0.45, 0.405, 0.55),
         f=FMT_PCT, s="BESLUTNINGER v1.3 §4 (snitt 45 %). Nedside: -10 % volum. Oppside: raskere opptrapping (oppdrag)"),
    dict(n="inp_Ramp2", l="Opptrapping: snitt driftsår 2", u="%", v=(0.75, 0.675, 0.80), f=FMT_PCT,
         s="BESLUTNINGER v1.3 §4 (snitt 75 %)"),
    dict(n="inp_Ramp3", l="Opptrapping: driftsår 3 og senere (fra driftsmåned 24)", u="%", v=(0.85, 0.765, 0.88),
         f=FMT_PCT, s="BESLUTNINGER v1.3 §4 (85 % fra måned 24)"),
    dict(n="inp_Ramp12", l="Lineær opptrapping: nivå i driftsmåned 12 og 13 (beregnet = 2 x snitt år 2 - år 3)",
         u="%", calc="=2*inp_Ramp2-inp_Ramp3", f=FMT_PCT,
         s="BESLUTNINGER v1.3 §4 og §12 #5 (65 % i måned 12; samme årssnitt som før)"),
    dict(n="inp_RampStart", l="Lineær opptrapping: nivå i driftsmåned 1 (beregnet = 2 x snitt år 1 - måned 12)",
         u="%", calc="=2*inp_Ramp1-inp_Ramp12", f=FMT_PCT,
         s="BESLUTNINGER v1.3 §4 (25 % i måned 1). Måned 1-12 og 13-24 er lineære; måned 25+ = driftsår 3"),
    dict(n="inp_PopupUtn", l="Utnyttelse pop-up i aktive måneder", u="%", v=(0.70, 0.63, 0.80), f=FMT_PCT,
         s="Estimat 70 % (Base). Port i BESLUTNINGER v1.3 §8: pop-up ≥ 65 % belegg (Bergen fast, Trondheim)"),
    dict(n="inp_JuliMnd", l="Sesongmåned (juli)", u="mnd", v=7, f=FMT_INT, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_JuliFaktor", l="Sesongfaktor juli", u="faktor", v=0.7, f=FMT_X, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_ForsinkelseOslo", l="Forsinkelse åpning Oslo Majorstuen", u="mnd", v=(0, 3, 0), f=FMT_INT,
         s="Nedside: P90 feb. 2028 (BESLUTNINGER v1.3 §7)"),
    dict(n="inp_ForsinkelseOvrige", l="Forsinkelse øvrige klinikker og pop-up", u="mnd", v=(0, 3, 0), f=FMT_INT,
         s="Nedside: tregere utrulling (oppdrag)"),
    dict(n="inp_Suite5Aktiv", l="Suite nr. 5 i Oslo Majorstuen fra sep. 2029 (1 = ja)", u="1/0", v=(1, 0, 1),
         f=FMT_FLAG, s="BESLUTNINGER v1.3 §8 (flaggskip 4 -> 5 suiter) og §4 (lokalet forberedt for suite nr. 5 i 2029). "
                       "Nedside: ikke bygget"),
    dict(n="inp_GrunnleggerSlutt", l="Grunnleggerpris: sluttdato justert for forsinkelse (beregnet)", u="dato",
         calc="=EDATE(inp_GrunnleggerSluttPlan,inp_ForsinkelseOslo)", f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §3 og §12 #39: flyttes like mye som åpningen (forsinkelsen kjent før uke 35)"),

    ("#", "7. Bemanning og lønn (globale parametre; roller i tabell under)"),
    dict(n="inp_Legeminutter", l="Legeminutter per måling (20 samtale + 2 forberedelse)", u="min", v=22,
         f=FMT_INT, s="BESLUTNINGER v1.3 §4 og §12 #2 (22 legeminutter)"),
    dict(n="inp_ProdTimer", l="Produktive timer per årsverk", u="t/år", v=1500, f=FMT_INT, s="notat 06 §2"),
    dict(n="inp_Sosfaktor", l="Sosiale kostnader og pensjon (faktor på lønn)", u="faktor", v=1.28, f=FMT_X,
         s="BESLUTNINGER v1.3 §4 (5 % OTP + 10 % over 7,1G, AGA 14,1 %)"),
    dict(n="inp_Skift", l="Kvelds- og lørdagstillegg for skiftroller", u="%", v=0.07, f=FMT_PCT,
         s="notat 06 §5.1 og §6.3 (ca. 7 %)"),
    dict(n="inp_Vikar", l="Buffer vikar og overtid (andel av klinikklønn)", u="%", v=0.03, f=FMT_PCT,
         s="notat 06 §10.5; notat 08 §2.1"),
    dict(n="inp_Lonnsvekst", l="Lønnsvekst per år", u="%/år", v=0.04, f=FMT_PCT, s="BESLUTNINGER v1.3 §4"),
    dict(n="inp_KursPerLege", l="Kurs og fagutvikling per lege-årsverk", u="kr/år", v=30000, f=FMT_NOK,
         s="notat 06 §10.5"),
    dict(n="inp_LedSpl", l="Ledende sykepleier før åpning (antall)", u="FTE", v=1, f=FMT_FTE,
         s="BESLUTNINGER v1.3 §6 (aug. 2027)"),
    dict(n="inp_LedSplTillegg", l="Tillegg ledende sykepleier per fast klinikk (grunnlønn, 2027-nivå)", u="kr/år",
         v=70_000, f=FMT_NOK,
         s="BESLUTNINGER v1.3 §4 og §12 #29 (ledende sykepleier 790 k = sykepleier 720 k + 70 k; ett tillegg per "
           "klinikk, ca. 0,1 MNOK per klinikk per år)",
         k="Egen rad i hver klinikkblokk i Månedlig og i Oslo_enhet. x sosiale kostnader (inp_Sosfaktor), lønnsvekst og "
           "klinikkens lønnsindeks; uten skifttillegg og vikarbuffer. Starter når ledende sykepleier starter (klead mnd "
           "før åpning). Antall per klinikk i Klinikker (rad n_lead; pop-up 0)."),
    dict(n="inp_RekrMnd", l="Rekrutteringskost bokføres (mnd før åpning)", u="mnd", v=3, f=FMT_INT,
         s="Modellvalg"),
    dict(n="inp_LandssjefLonn", l="Landssjef, grunnlønn (Norge-nivå, x lønnsindeks)", u="kr/år", v=1_200_000,
         f=FMT_NOK, s="Estimat: IKT-leder median 1,2 MNOK (notat 06 §4.3)"),
    dict(n="inp_LandssjefMnd", l="Landssjef ansettes (mnd før åpning i nytt land)", u="mnd", v=12, f=FMT_INT,
         s="BESLUTNINGER v1.3 §6 (country manager DK 2029); notat 12 §4.6 (T-9)"),

    ("#", "8. Lokaler"),
    dict(n="inp_LeiePerM2", l="Husleie per m² (Oslo Majorstuen, 2027)", u="kr/m²/år", v=3800, f=FMT_NOK,
         s="BESLUTNINGER v1.3 §5"),
    dict(n="inp_FellesPerM2", l="Felleskostnader per m²", u="kr/m²/år", v=525, f=FMT_NOK, s="BESLUTNINGER v1.3 §5"),
    dict(n="inp_LeieMvaNO", l="Mva-effekt på husleie (Norge; utleier mister fradrag)", u="%", v=0.075,
         f=FMT_PCT, s="BESLUTNINGER v1.3 §5 (ca. 7,5 %); notat 08 §4.4"),
    dict(n="inp_Leiefri", l="Leiefri periode fra leiestart", u="mnd", v=5, f=FMT_INT, s="BESLUTNINGER v1.3 §5"),
    dict(n="inp_LeieFor", l="Leiestart før åpning (nye klinikker)", u="mnd", v=8, f=FMT_INT,
         s="Som Oslo: leiestart 1.3.2027, åpning 1.11.2027 (notat 08 §2.1)"),
    dict(n="inp_KPIHusleie", l="KPI-regulering husleie", u="%/år", v=0.03, f=FMT_PCT,
         s="BESLUTNINGER v1.3 §5 (100 % KPI); notat 08 §2.1 (3 %)"),
    dict(n="inp_GarantiMnd", l="Bankgaranti (måneder husleie, bundne midler)", u="mnd", v=6, f=FMT_INT,
         s="BESLUTNINGER v1.3 §5"),

    ("#", "9. Annen klinikkdrift (MNOK/år, 2027-nivå, Oslo-standard med 4 suiter, inkl. mva)"),
    dict(n="inp_Service", l="Service- og driftskontrakter (utstyr, EPJ, sky, sikkerhet)", u="MNOK/år", v=1.63,
         f=FMT_MNOK2, s="notat 08 §2.1 (1,30 eks. mva = 1,63 inkl.); notat 05 §6"),
    dict(n="inp_Drift", l="Renhold, strøm og vedlikehold", u="MNOK/år", v=1.15, f=FMT_MNOK2,
         s="notat 08 §2.1"),
    dict(n="inp_ComplLop", l="Compliance løpende (internkontroll, revisjon, personvern)", u="MNOK/år", v=0.81,
         f=FMT_MNOK2, s="notat 08 §2.1; notat 02 §3"),

    ("#", "10. Markedsføring"),
    dict(n="inp_CAC", l="CAC per ny betalende kunde (etter lanseringsvindu)", u="kr", v=(700, 1200, 600),
         f=FMT_NOK, s="Oppdrag (600-800); BESLUTNINGER v1.3 §9 (A-krav CAC ≤ 800); notat 08 §5.4. Nedside 1 200"),
    dict(n="inp_LansSlutt", l="Lanseringsvindu varer til (mnd etter åpning)", u="mnd", v=1, f=FMT_INT,
         s="Modellvalg: Oslo-budsjettet 2,8 MNOK dekker hele 2027 (BESLUTNINGER v1.3 §7)"),
    dict(n="inp_MerkevarePst", l="Sentralt merkevarebudsjett (andel av konsernomsetning)", u="%", v=0.02,
         f=FMT_PCT, s="Estimat (egen vurdering)"),
    dict(n="inp_MerkevareFraAar", l="Merkevarebudsjett fra år", u="år", v=2028, f=FMT_YEAR, s="Modellvalg"),

    ("#", "11. Capex-tidspunkt, avskrivning og leasing"),
    dict(n="inp_ByggStart", l="Ombygging starter (mnd før åpning)", u="mnd", v=6, f=FMT_INT,
         s="BESLUTNINGER v1.3 §7 (byggestart mai 2027)"),
    dict(n="inp_ByggSlutt", l="Ombygging ferdig (mnd før åpning)", u="mnd", v=2, f=FMT_INT,
         s="BESLUTNINGER v1.3 §7 (installasjon sep. 2027)"),
    dict(n="inp_UtstyrStart", l="Utstyr betales fra (mnd før åpning)", u="mnd", v=2, f=FMT_INT,
         s="BESLUTNINGER v1.3 §7 (sep. 2027)"),
    dict(n="inp_UtstyrSlutt", l="Utstyr betales til (mnd før åpning)", u="mnd", v=1, f=FMT_INT,
         s="BESLUTNINGER v1.3 §7"),
    dict(n="inp_AppStart", l="App og plattform: eksternt kjøp fra (mnd før åpning)", u="mnd", v=8, f=FMT_INT,
         s="BESLUTNINGER v1.3 §7 (appen startes mars-april 2027)"),
    dict(n="inp_AvsOmb", l="Avskrivningstid ombygging (= leietid)", u="mnd", v=84, f=FMT_INT,
         s="Oppdrag; BESLUTNINGER v1.3 §5 (7 år fast)"),
    dict(n="inp_AvsUtst", l="Avskrivningstid utstyr", u="mnd", v=60, f=FMT_INT, s="Oppdrag"),
    dict(n="inp_AvsApp", l="Avskrivningstid app", u="mnd", v=48, f=FMT_INT, s="Oppdrag"),
    dict(n="inp_LeaseAndel", l="Leaset andel av utstyrskost (IT og felles utstyr)", u="%", v=0.24, f=FMT_PCT,
         s="BESLUTNINGER v1.3 §5; notat 05 §5: (IT 0,65 + felles 0,545) x 1,08 x 1,10 / 5,91 MNOK eks. mva"),
    dict(n="inp_LeaseRente", l="Leasingrente (nominell)", u="%/år", v=0.09, f=FMT_PCT, s="notat 09 §2.2 (7-11 %)"),
    dict(n="inp_LeaseMnd", l="Leasingløpetid", u="mnd", v=60, f=FMT_INT, s="BESLUTNINGER v1.3 §5; notat 09 §2.2"),
    dict(n="inp_LeaseFaktor", l="Annuitetsfaktor leasing per måned (beregnet)", u="per kr",
         calc="=(inp_LeaseRente/12)/(1-(1+inp_LeaseRente/12)^(-inp_LeaseMnd))", f="0.00000", s="Beregnet"),
    dict(n="inp_ReinvMnd", l="Reinvestering utstyr: måneder etter åpning (kjøpes i driftsmåned nr. + 1)", u="mnd",
         v=60, f=FMT_INT,
         s="BESLUTNINGER v1.3 §5 og §12 #17 (utstyr byttes etter 5 år: Oslo nov. 2032, pop-up-settet aug. 2033)",
         k="Reinvesteringen kjøpes i driftsmåned 61 og avskrives over inp_AvsUtst. Ombyggingen reinvesteres ikke "
           "før ny leieperiode (§5)."),
    dict(n="inp_ReinvAndel", l="Reinvestering utstyr: andel av opprinnelig utstyrskost (nominelt)", u="%", v=1.0,
         f=FMT_PCT, s="BESLUTNINGER v1.3 §5 (samme kostnad som ved åpning). Samme mva-behandling og leasingandel som "
                      "det opprinnelige kjøpet",
         k="0 % slår av reinvesteringen (brukes i variant «Base uten reinvestering» i Sensitivitet tabell 6)."),

    ("#", "12. Skatt, mva og SkatteFUNN"),
    dict(n="inp_Skatt", l="Selskapsskatt (når fremførbart underskudd er brukt opp)", u="%", v=0.22, f=FMT_PCT,
         s="Oppdrag; skatteloven"),
    dict(n="inp_Mva", l="Mva-sats Norge (ikke-fradragsberettiget på innkjøp)", u="%", v=0.25, f=FMT_PCT,
         s="Oppdrag; notat 02, notat 08 §4"),
    dict(n="inp_MvaDK", l="Dansk moms på tjenesten (basecase)", u="%", v=0.25, f=FMT_PCT,
         s="BESLUTNINGER v1.3 §8; notat 11 §6 (SKM2011.48.SR)"),
    dict(n="inp_SFBelop", l="SkatteFUNN-utbetaling per år (risikomotor)", u="MNOK", v=0.4, f=FMT_MNOK2,
         s="notat 09 §2.1 og §2.4 (0,3-0,6 MNOK/år)"),
    dict(n="inp_SFFraAar", l="SkatteFUNN: første utbetalingsår", u="år", v=2028, f=FMT_YEAR,
         s="notat 09 §2.1 (kostnader 2027 utbetales høsten 2028)"),
    dict(n="inp_SFMnd", l="SkatteFUNN: utbetalingsmåned", u="mnd", v=10, f=FMT_INT, s="notat 09 §2.4 (okt.)"),

    ("#", "13. Hovedkontor (HK) - drift; bemanning i tabell under"),
    dict(n="inp_HKDrift", l="HK annen drift per HK-årsverk (revisjon, verktøy, juridisk, reiser)", u="MNOK/år",
         v=0.2425, f=FMT_MNOK3, s="notat 08 §2.1 (1,94 MNOK for 8 HK-årsverk)"),

    ("#", "14. Finansiering"),
    dict(n="inp_BroDato", l="Bro (konvertibel) - dato", u="dato", v=D(2027, 1, 1), f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §7 og §9 (des. 2026-jan. 2027)"),
    dict(n="inp_BroBelop", l="Bro (konvertibel) - beløp, konverteres i seed", u="MNOK", v=10, f=FMT_MNOK,
         s="BESLUTNINGER v1.3 §9"),
    dict(n="inp_Seed1Dato", l="Seed transje 1 - dato", u="dato", v=D(2027, 2, 1), f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §7"),
    dict(n="inp_Seed1Belop", l="Seed transje 1 - beløp", u="MNOK", v=45, f=FMT_MNOK, s="BESLUTNINGER v1.3 §9"),
    dict(n="inp_Seed2Dato", l="Seed transje 2 - dato", u="dato", v=D(2027, 5, 1), f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §7"),
    dict(n="inp_Seed2Belop", l="Seed transje 2 - beløp", u="MNOK", v=36, f=FMT_MNOK,
         s="BESLUTNINGER v1.3 §7, §9 og §12 #7 (36; seed 81 = 45 + 36, slik at kassen før Series A aldri er under "
           "3 mnd brenning)"),
    dict(n="inp_ADato", l="Series A - dato (Nedside: innsideforlengelse)", u="dato",
         v=(D(2028, 12, 1), D(2029, 6, 1), D(2028, 12, 1)), f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §9 (des. 2028). Nedside: A-porten nås ikke; innsideforlengelse juni 2029 (oppdrag v1.1)"),
    dict(n="inp_ABelop", l="Series A - beløp (EUR 25 m; Nedside: innsideforlengelse)", u="MNOK", v=(270, 100, 270),
         f=FMT_MNOK, s="BESLUTNINGER v1.3 §9 (EUR 25 m ≈ 270). Nedside: 100 MNOK fra eksisterende investorer"),
    dict(n="inp_BDato", l="Series B - dato (2030 Q2)", u="dato", v=D(2030, 5, 1), f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §9"),
    dict(n="inp_BBelop", l="Series B - beløp (EUR 20 m)", u="MNOK", v=(215, 0, 215), f=FMT_MNOK,
         s="BESLUTNINGER v1.3 §9 og §12 #16 (EUR 20 m ≈ 215 MNOK; 20 x 10,73 = 214,6). Nedside: ingen Series B "
           "(B-porten nås ikke)"),
    dict(n="inp_INDato", l="Innovasjon Norge oppstartslån - utbetaling", u="dato", v=D(2027, 4, 1),
         f=FMT_DATEF, s="notat 09 §2.1 (søkes når seed lukkes)"),
    dict(n="inp_INBelop", l="Innovasjon Norge oppstartslån - beløp", u="MNOK", v=2, f=FMT_MNOK,
         s="BESLUTNINGER v1.3 §9; notat 09 §2.1"),
    dict(n="inp_INRentefri", l="Oppstartslån: rentefri periode", u="mnd", v=24, f=FMT_INT, s="notat 09 §2.1"),
    dict(n="inp_INRente", l="Oppstartslån: rente etter rentefri periode", u="%/år", v=0.082, f=FMT_PCT,
         s="notat 09 §2.1 (8,20 %)"),
    dict(n="inp_INAvdragsfri", l="Oppstartslån: avdragsfri periode", u="mnd", v=36, f=FMT_INT, s="notat 09 §2.1"),
    dict(n="inp_INLopetid", l="Oppstartslån: løpetid", u="mnd", v=72, f=FMT_INT, s="notat 09 §2.1 (6 år)"),
    dict(n="inp_VDRamme", l="Venturelån: ramme (trekkes automatisk ved behov)", u="MNOK", v=80, f=FMT_MNOK,
         s="BESLUTNINGER v1.3 §9 (venturelån med ramme 80 MNOK fra 2029)"),
    dict(n="inp_VDFra", l="Venturelån: tilgjengelig fra", u="dato", v=D(2029, 1, 1), f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §9 (2029-)"),
    dict(n="inp_VDBuffer", l="Venturelån: trekkes når kontanter ellers < buffer", u="MNOK", v=20, f=FMT_MNOK,
         s="BESLUTNINGER v1.3 §9 (trekkes bare hvis kassen ellers faller under 20 MNOK)"),
    dict(n="inp_VDRente", l="Venturelån: rente (kun renter, ingen avdrag til og med 2033)", u="%/år", v=0.12,
         f=FMT_PCT, s="Estimat (egen vurdering)"),
    dict(n="inp_SBRamme", l="Standby-fasilitet: ramme (siste skanse, trekkes automatisk)", u="MNOK", v=30,
         f=FMT_MNOK, s="BESLUTNINGER v1.3 §9 (standby-fasilitet ≥ 30 MNOK avtales sammen med seed)"),
    dict(n="inp_SBFra", l="Standby-fasilitet: tilgjengelig fra", u="dato", v=D(2027, 2, 1), f=FMT_DATEF,
         s="BESLUTNINGER v1.3 §9 (avtales sammen med seed, feb. 2027)"),
    dict(n="inp_SBBuffer", l="Standby-fasilitet: trekkes når kontanter etter venturelån ellers < buffer", u="MNOK",
         v=5, f=FMT_MNOK, s="Modellvalg: forsikring, ikke planlagt finansiering. Brukes ikke i Base og Oppside",
         k="Lavere buffer enn venturelånet (20 MNOK) slik at fasiliteten bare brukes for å unngå at kassen går tom."),
    dict(n="inp_SBRente", l="Standby-fasilitet: rente (kun renter, ingen avdrag til og med 2033)", u="%/år", v=0.12,
         f=FMT_PCT, s="Estimat (som venturelånet)"),
    dict(n="inp_Innskuddsrente", l="Renteinntekt på bankinnskudd", u="%/år", v=0.02, f=FMT_PCT,
         s="Estimat (egen vurdering)"),

    ("#", "15. Verdsettelse og eierskap (indikativt, forutsetninger)"),
    dict(n="inp_SeedPre", l="Seed pre-money", u="MNOK", v=130, f=FMT_MNOK,
         s="Forutsetning: 120-150 (oppdrag); notat 09 §2.5 (EUR 10-12 m); notat 12 §6.1 (110-150)"),
    dict(n="inp_APre", l="Series A pre-money (Nedside: innsideforlengelse)", u="MNOK", v=(700, 250, 700), f=FMT_MNOK,
         s="Forutsetning: 600-800 (oppdrag); notat 12 §6.1 (EUR 55-80 m). Nedside: 250 (nedrunde-nær forlengelse, oppdrag v1.1)"),
    dict(n="inp_BPre", l="Series B pre-money", u="MNOK", v=1500, f=FMT_MNOK,
         s="BESLUTNINGER v1.3 §9 og §12 #28 (konservativ pre-money 1 500 MNOK i modellen, ned fra 2 250; endrer bare "
           "eiertabellen)"),
    dict(n="inp_BroRabatt", l="Bro: konverteringsrabatt i seed", u="%", v=0.20, f=FMT_PCT,
         s="Estimat (markedsstandard)"),
    dict(n="inp_ESOPSeed", l="Opsjonsprogram (ESOP) etter seed, andel fullt utvannet", u="%", v=0.10,
         f=FMT_PCT, s="Oppdrag (10-12 %); BESLUTNINGER v1.3 §1 (skatteloven § 5-14)"),
    dict(n="inp_ESOPA", l="ESOP fylles opp til (etter Series A)", u="%", v=0.12, f=FMT_PCT,
         s="Oppdrag (10-12 %)"),

    ("#", "16. Styringsregler: tilbakebetaling per fast klinikk (tabell nederst i Klinikker og i Oslo_enhet) og tak "
          "for pop-up-kretsen (Kontroller)"),
    dict(n="inp_PBDriftsaar", l="Enkel tilbakebetaling måles på driftsår nr. (driftsmåned 25-36 ved 3)", u="driftsår",
         v=3, f=FMT_INT, s="BESLUTNINGER v1.3 §8 og §12 #18 (moden klinikk-EBITDA, driftsår 3)",
         k="Er driftsåret ikke fullt innen des. 2033, annualiseres de tilgjengelige månedene fra første måned i "
           "driftsåret. Finnes ingen slike måneder: «for tidlig»."),
    dict(n="inp_PBEnkelMaal", l="Mål: enkel tilbakebetaling (capex / klinikk-EBITDA i driftsår 3)", u="mnd", v=36,
         f=FMT_INT, s="BESLUTNINGER v1.3 §8 (≤ 36 mnd)"),
    dict(n="inp_PBAkkMaal", l="Mål: akkumulert tilbakebetaling fra åpning, inkl. kostnader før åpning", u="mnd",
         v=60, f=FMT_INT, s="BESLUTNINGER v1.3 §8 (≤ 60 mnd; uten 60 mnd innen des. 2033 brukes modellens lineære "
                            "anslag i kolonne M)"),
    dict(n="inp_PopupTak", l="Tak: pop-up-kretsens klinikk-EBITDA per kalenderår (kontrolleres i Kontroller)",
         u="MNOK/år", v=-1.5, f=FMT_MNOK2,
         s="BESLUTNINGER v1.3 §8 og §12 #27 (test- og anskaffelsesverktøy med tak −1,5 MNOK/år; utenfor "
           "tilbakebetalingsregelen)"),
    dict(n="inp_PopupTakFraAar", l="Pop-up-taket kontrolleres fra kalenderår (til og med siste modellår)", u="år",
         v=2029, f=FMT_YEAR,
         s="BESLUTNINGER v1.3 §8 og §12 #36 (per kalenderår fra 2029, første hele driftsår; oppstartsåret 2028 er "
           "unntatt og budsjettert til ca. −1,6 MNOK). 2028 står i Kontroller som opplysning"),
]

# Bemanningsmodell per klinikkrolle
ROLES = [
    # key, navn, min FTE, minutter per måling (None = legeminutter), planleggingstap, lønn 2027, skiftrolle, kilde
    ("Lege", "Lege (konsultasjon, deltid/bistilling)", 2.5, None, 0.0, 1_350_000, 1,
     "BESLUTNINGER v1.3 §4 (lønn 1,35 MNOK; 22 legeminutter; ca. 3,3 FTE moden). Min 2,5: notat 06 §10.2 (én lege hele åpningstiden)"),
    ("Spl", "Sykepleier", 5.0, 45, 0.15, 720_000, 1,
     "BESLUTNINGER v1.3 §4 (720 k; ca. 7,7 FTE moden). Bundet til suiten hele sloten; tap +15 % (notat 06 §2)"),
    ("Bio", "Bioingeniør / helsesekretær (felles stasjon)", 2.0, 15, 0.15, 720_000, 1,
     "BESLUTNINGER v1.3 §4 (felles stasjon ca. 15 min; ca. 2,6 FTE moden)"),
    ("Vert", "Kundevert", 3.0, 12, 0.15, 520_000, 1,
     "BESLUTNINGER v1.3 §4 og §12 #3 (vert 520 k; 12 min per kunde med digital innsjekk; 3,0 FTE moden). Min 3,0: notat 06 §10.2"),
    ("Sjef", "Klinikksjef", 1.0, 0, 0.0, 900_000, 0, "BESLUTNINGER v1.3 §4 og §6 (900 k)"),
]

# Hovedkontor (FTE som årssnitt; ansettes fra startdato). 2032-2033 = 2031-nivå (ingen nye roller).
# Flagg (Base, Nedside, Oppside): 0 = rollen ansettes ikke i scenariet. I Nedside stopper utrullingen ved portene
# (BESLUTNINGER v1.3 §12 #13), så roller som bare finnes for utrullingen ansettes ikke.
ALLE = (1, 1, 1)
UTRULL = (1, 0, 1)
HK = [
    ("CEO (founder)", 1_400_000, D(2027, 1, 1), [1, 1, 1, 1, 1, 1, 1], ALLE,
     "notat 06 §4.3 og §10.2; BESLUTNINGER v1.3 §6"),
    ("Medisinsk direktør", 1_750_000, D(2027, 5, 1), [1, 1, 1, 1, 1, 1, 1], ALLE,
     "BESLUTNINGER v1.3 §4 og §6 (starter senest mai 2027)"),
    ("CTO", 1_400_000, D(2027, 1, 1), [1, 1, 1, 1, 1, 1, 1], ALLE, "BESLUTNINGER v1.3 §6; notat 06 §4.3"),
    ("Utviklere (inkl. data/KI)", 1_050_000, D(2027, 2, 1), [3, 3, 4, 5, 5, 5, 5], ALLE,
     "BESLUTNINGER v1.3 §6 (3 utviklere jan.-mars 2027); notat 06 §10.3 (5 i år 3)"),
    ("Produktdesigner", 900_000, D(2027, 2, 1), [1, 1, 1, 1.5, 1.5, 1.5, 1.5], ALLE,
     "BESLUTNINGER v1.3 §6; notat 06 §10.3"),
    ("Markedssjef", 1_000_000, D(2027, 3, 1), [1, 1, 1, 1, 1, 1, 1], ALLE, "BESLUTNINGER v1.3 §6 (mars 2027)"),
    ("Growth og innhold", 1_000_000, D(2030, 1, 1), [0, 0, 0, 1, 1, 1, 1], UTRULL,
     "notat 08 §2.1 (growth fra 2030); notat 06 §10.3. Nedside: ikke ansatt (utrullingen stopper)"),
    ("Kundeservice", 620_000, D(2027, 7, 1), [1, 1, 2, 2, 3, 3, 3], ALLE,
     "notat 06 §4.3 og §10.3 (2 i år 3); skaleres med klinikker"),
    ("B2B-salg (Krino Bedrift), første selger", 850_000, D(2028, 3, 1), [0, 1, 1, 1, 1, 1, 1], ALLE,
     "BESLUTNINGER v1.3 §6 (B2B-selger mars 2028); notat 09 §4.5"),
    ("B2B-salg, øvrige selgere (følger utrullingen)", 850_000, D(2029, 1, 1), [0, 0, 0.5, 1, 1.5, 1.5, 1.5], UTRULL,
     "notat 06 §10.3 (1,5); totalt 1,5 / 2 / 2,5 FTE i 2029-31. Nedside: bare første selger"),
    ("Kvalitet og regulatorisk (ISO 13485/MDR)", 900_000, D(2028, 1, 1), [0, 0.5, 1, 1.5, 1.5, 1.5, 1.5], ALLE,
     "BESLUTNINGER v1.3 §6 (0,5 FTE 2028); notat 06 §10.3; notat 11 §2.2"),
    ("CFO/COO", 1_250_000, D(2029, 1, 1), [0, 0, 1, 1, 1, 1, 1], UTRULL,
     "BESLUTNINGER v1.3 §6 (2029); notat 06 §10.3. Nedside: ikke ansatt"),
    ("People/HR", 850_000, D(2029, 1, 1), [0, 0, 0.5, 1, 1, 1, 1], UTRULL, "notat 06 §10.3 (0,5). Nedside: ikke ansatt"),
    ("Utrulling og etablering (prosjektleder)", 1_100_000, D(2029, 1, 1), [0, 0, 1, 1, 1, 1, 1], UTRULL,
     "Estimat; notat 12 §4.6 (playbook per ny klinikk). Nedside: ikke ansatt"),
    ("Sentral hudlege-hub (telemedisin)", 1_550_000, D(2029, 1, 1), [0, 0, 0.4, 0.8, 1, 1, 1], UTRULL,
     "BESLUTNINGER v1.3 §8; notat 06 §7 (20-40 % stilling fra 10-12 000 målinger); notat 12 §4.3. Nedside: ikke ansatt"),
    ("Krino Academy (opplæring)", 790_000, D(2029, 1, 1), [0, 0, 0.5, 1, 1, 1, 1], UTRULL,
     "BESLUTNINGER v1.3 §8; lønn som teamleder sykepleie (notat 06 §4.3). Nedside: ikke ansatt"),
]

FOU = [
    ("ISO 13485 og MDR klasse IIa for egen KI (kontrollorgan, klinisk evaluering, rådgivning)",
     [0, 2.5, 2.5, 1.0, 1.0, 1.0, 1.0], ALLE,
     "notat 11 §2.2 (3-8 MNOK over to år); BESLUTNINGER v1.3 §1 (IIa i 2029). Beholdes i Nedside"),
    ("Sensor-FoU (termografi og radar)", [0, 1.0, 1.5, 2.0, 2.0, 2.0, 2.0], UTRULL,
     "BESLUTNINGER v1.3 §5 (1-2 MNOK/år fra 2028). Nedside: stoppes"),
]

# --------------------------------------------------------------------------------------
# 2. Klinikker
# --------------------------------------------------------------------------------------
CLINICS = ["OSL1", "POP", "OSL2", "BGO", "CPH", "HEL", "TRD", "STV"]
K_FIRST = 4  # kolonne D
KCOL = {cid: CL(K_FIRST + i) for i, cid in enumerate(CLINICS)}
FIXED = [c for c in CLINICS if c != "POP"]

# Pop-up-opphold (by, planlagt start, måneder)
STINTS = [
    ("Bergen", D(2028, 8, 1), 3), ("Stavanger", D(2028, 11, 1), 3),
    ("Trondheim", D(2029, 3, 1), 3), ("Stavanger", D(2029, 9, 1), 3),
    ("Trondheim", D(2030, 3, 1), 3), ("Stavanger", D(2030, 9, 1), 3),
    ("Stavanger", D(2031, 3, 1), 3), ("Kristiansand", D(2031, 9, 1), 3),
    ("Tromsø", D(2032, 3, 1), 3), ("Kristiansand", D(2032, 9, 1), 3),
    ("Tromsø", D(2033, 3, 1), 3), ("Kristiansand", D(2033, 9, 1), 3),
]
STINT_NY_BOLGE = D(2031, 9, 1)  # fra her: Kristiansand og Tromsø som test for neste bølge (BESLUTNINGER v1.3 §12 #22)

ROLE_MIN_LINK = "MIN_LINK"  # markør: lenke til rolletabellen

# rad-spesifikasjon: key, tekst, enhet, verdier (liste per klinikk) eller ("F", mal), format, kilde
# I maler: {c} = klinikkens kolonne, {r:key} = rad for annen parameter
KROWS = [
    ("navn", "Klinikk", "", ["Oslo Majorstuen", "Pop-up-krets (Bergen/Stavanger/Trondheim, fra sep. 2031 "
                              "Kristiansand/Tromsø)", "Oslo Vika/Aker Brygge",
                              "Bergen (fast)", "København", "Helsinki", "Trondheim", "Stavanger (fast)"], None,
     "BESLUTNINGER v1.3 §8"),
    ("land", "Land", "", ["Norge", "Norge", "Norge", "Norge", "Danmark", "Finland", "Norge", "Norge"], None,
     "BESLUTNINGER v1.3 §8"),
    ("format", "Format", "", ["Flaggskip", "Pop-up (2 suiter)", "Standard (B2B-tung)", "Standard", "Standard",
                               "Standard", "Standard", "Standard"], None,
     "BESLUTNINGER v1.3 §8 og §12 #14. København: Standard, 4 suiter, ca. 450 m² (BESLUTNINGER v1.3 §8 og §12 #23-24; "
     "var Flaggskip DK i v1.2)"),
    ("#", "Tidsplan og omfang"),
    ("popup", "Pop-up (1 = ja)", "1/0", [0, 1, 0, 0, 0, 0, 0, 0], FMT_FLAG, "BESLUTNINGER v1.3 §8"),
    ("nyland", "Nytt land: landssjef ansettes (1 = ja)", "1/0", [0, 0, 0, 0, 1, 1, 0, 0], FMT_FLAG,
     "BESLUTNINGER v1.3 §6 og §8 (Stavanger er Norge: ingen landssjef)"),
    ("plan_open", "Planlagt åpning (1. i måneden)", "dato",
     [D(2027, 11, 1), ("F", "='Klinikker'!$D${r:st_plan1}"), D(2029, 5, 1), D(2029, 11, 1), D(2030, 5, 1),
      D(2030, 11, 1), D(2031, 2, 1), D(2031, 8, 1)], FMT_DATEF,
     "BESLUTNINGER v1.3 §7-8 (Q2 = mai, Q4 = nov., Q1 = feb., Q3 = aug.; pop-up = første opphold). Stavanger "
     "fast 2031 Q3 = aug. 2031 (§12 #14)"),
    ("delaygrp", "Forsinkelsesgruppe (1 = Oslo, 2 = øvrige)", "1/2", [1, 2, 2, 2, 2, 2, 2, 2], FMT_INT,
     "Modellvalg"),
    ("delay", "Forsinkelse i aktivt scenario", "mnd",
     ("F", "=IF({c}{r:delaygrp}=1,inp_ForsinkelseOslo,inp_ForsinkelseOvrige)"), FMT_INT, "Forutsetninger §6"),
    ("open", "Faktisk åpning (aktivt scenario)", "dato",
     ("F", "=DATE(YEAR(EDATE({c}{r:plan_open},{c}{r:delay})),MONTH(EDATE({c}{r:plan_open},{c}{r:delay})),1)"),
     FMT_DATEF, "Beregnet"),
    ("inc_b", "Inkludert - Base (1/0)", "1/0", [1, 1, 1, 1, 1, 1, 1, 1], FMT_FLAG,
     "BESLUTNINGER v1.3 §8 (Stavanger fast erstatter Dublin, §12 #14)"),
    ("inc_n", "Inkludert - Nedside (1/0)", "1/0", [1, 0, 0, 0, 0, 0, 0, 0], FMT_FLAG,
     "BESLUTNINGER v1.3 §8 og §12 #13: portene nås ikke i Nedside, så utrullingen stopper. Bare Oslo Majorstuen"),
    ("inc_o", "Inkludert - Oppside (1/0)", "1/0", [1, 1, 1, 1, 1, 1, 1, 1], FMT_FLAG, "BESLUTNINGER v1.3 §8"),
    ("incl", "Inkludert (aktivt scenario)", "1/0", ("F", "=CHOOSE(ScenIdx,{c}{r:inc_b},{c}{r:inc_n},{c}{r:inc_o})"),
     FMT_FLAG, "Beregnet"),
    ("suites", "Målesuiter", "suiter", [4, 2, 4, 4, 4, 4, 4, 4], FMT_INT,
     "BESLUTNINGER v1.3 §4 og §8; notat 09 §5.3"),
    ("dagfakt", "Åpningstid-faktor (andel av Oslos åpningstid)", "faktor", [1, 0.44, 1, 1, 1, 1, 1, 1], FMT_X,
     "Pop-up 3 dager/uke i leid legekontor: notat 09 §5.2 variant F (2 673/år ved 60-min slot = ca. 3 560 ved 45 min)"),
    ("kap_aar", "Teoretisk kapasitet (målinger/år)", "målinger",
     ("F", "={c}{r:suites}*inp_KapPerSuite*{c}{r:dagfakt}"), FMT_INT, "BESLUTNINGER v1.3 §4 (Oslo ≈ 16 100)"),
    ("rampfakt", "Opptrappingsfaktor (x globale opptrappingssatser)", "faktor", [1, 1, 1, 1, 1, 1, 1, 1], FMT_X,
     "Modellvalg (spak per klinikk)"),
    ("ext_in", "Utvidelse: ekstra suiter (krever bryter i Forutsetninger)", "suiter", [1, 0, 0, 0, 0, 0, 0, 0],
     FMT_INT, "BESLUTNINGER v1.3 §4/§5 (suite nr. 5)"),
    ("ext_date", "Utvidelse fra (dato)", "dato", [D(2029, 9, 1), None, None, None, None, None, None, None],
     FMT_DATEF, "BESLUTNINGER v1.3 §5 (2029)"),
    ("ext_capex_in", "Utvidelse: capex (MNOK inkl. mva)", "MNOK", [1.5, 0, 0, 0, 0, 0, 0, 0], FMT_MNOK2,
     "notat 05 §4 (956 k eks. mva per suite x 1,25) + 0,3 ombygging (estimat)"),
    ("ext", "Utvidelse aktiv: ekstra suiter", "suiter", ("F", "={c}{r:ext_in}*inp_Suite5Aktiv"), FMT_INT,
     "Beregnet"),
    ("#", "Pris og mva"),
    ("valuta", "Valuta", "", ["NOK", "NOK", "NOK", "NOK", "DKK", "EUR", "NOK", "NOK"], None, ""),
    ("lokalpris", "Lokal listepris (kunden betaler, inkl. ev. mva)", "lokal valuta",
     [("F", "=inp_RefListe"), ("F", "=inp_RefListe"), ("F", "=inp_RefListe"), ("F", "=inp_RefListe"), 4250, 399,
      ("F", "=inp_RefListe"), ("F", "=inp_RefListe")], FMT_NOK,
     "DK: DKK 4 250 inkl. moms i 2027-prisnivå (BESLUTNINGER v1.3 §8 og §12 #23-24) ≈ NOK 6 120; ca. DKK 4 870 ved "
     "åpning 2030. FI: EUR 399 i 2027-prisnivå, mva-unntatt (BESLUTNINGER v1.3 §8 og §12 #25) ≈ NOK 4 281; ca. "
     "EUR 457 ved åpning 2030 (399 x 1,1447; §8 sier ca. EUR 455). Lokalpris = prisnivå 2027-28; følger prissteg 2029 og KPI via prisindeksen"),
    ("fx", "Valutakurs (NOK per enhet)", "NOK",
     [1, 1, 1, 1, ("F", "=inp_DKK"), ("F", "=inp_EUR"), 1, 1], FMT_X, "Forutsetninger §1"),
    ("kundepris", "Kundepris omregnet til NOK", "kr", ("F", "={c}{r:lokalpris}*{c}{r:fx}"), FMT_NOK, "Beregnet"),
    ("pidx", "Prisindeks (kundepris / referanse-listepris)", "indeks", ("F", "={c}{r:kundepris}/inp_RefListe"),
     FMT_X3, "Beregnet; alle segmentpriser skaleres med indeksen"),
    ("mva", "Mva på tjenesten (inntekt føres netto)", "%",
     [0, 0, 0, 0, ("F", "=inp_MvaDK"), 0, 0, 0], FMT_PCT,
     "Norge/Finland: unntatt (notat 11 §6). DK: 25 % basecase (BESLUTNINGER v1.3 §8)"),
    ("fradrag", "Fradrag for inngående mva (1 = ja)", "1/0", [0, 0, 0, 0, 1, 0, 0, 0], FMT_FLAG,
     "DK momspliktig => fradrag (BESLUTNINGER v1.3 §8); ellers ikke fradrag (mval. § 3-2)"),
    ("innkjop", "Innkjøpsfaktor (1 = kostnad inkl. mva; DK = eks. mva)", "faktor",
     ("F", "=IF({c}{r:fradrag}=1,1/(1+inp_Mva),1)"), FMT_X3, "Beregnet"),
    ("varkost", "Variabel kost per måling (2027-nivå)", "kr",
     ("F", "=inp_Lab+inp_Hudlege+inp_Betaling+inp_Oppfolging+(inp_POC+inp_Forbruk)*{c}{r:innkjop}"), FMT_NOK,
     "BESLUTNINGER v1.3 §4; DK: mva-andelen (POC, forbruk) eks. mva"),
    ("#", "Lønn og bemanning"),
    ("wageidx", "Lønnsindeks (Oslo = 1,00)", "indeks", [1, 1, 1, 1, 1.30, 0.85, 1, 1], FMT_X,
     "notat 10 §3.5: sykepleierlønn DK 94 124 / NO 72 430 USD = 1,30; FI vektet lege/sykepleier ≈ 0,85. "
     "Norske klinikker 1,00 (BESLUTNINGER v1.3 §4)"),
    ("min_Lege", "Minimum lege-FTE når åpent", "FTE", [ROLE_MIN_LINK, 0.5] + [ROLE_MIN_LINK] * 6, FMT_FTE,
     "Rolletabell (Forutsetninger); pop-up: lege på video (notat 09 §5.2)"),
    ("min_Spl", "Minimum sykepleier-FTE", "FTE", [ROLE_MIN_LINK, 2.0] + [ROLE_MIN_LINK] * 6, FMT_FTE,
     "Rolletabell; pop-up: notat 09 §5.2"),
    ("min_Bio", "Minimum bioingeniør/helsesekretær-FTE", "FTE", [ROLE_MIN_LINK, 1.0] + [ROLE_MIN_LINK] * 6,
     FMT_FTE, "Rolletabell; pop-up: notat 09 §5.2"),
    ("min_Vert", "Minimum vert-FTE", "FTE", [ROLE_MIN_LINK, 1.0] + [ROLE_MIN_LINK] * 6, FMT_FTE,
     "Rolletabell; pop-up: estimat"),
    ("min_Sjef", "Klinikksjef-FTE", "FTE", [ROLE_MIN_LINK, 0.0] + [ROLE_MIN_LINK] * 6, FMT_FTE,
     "Rolletabell; pop-up styres fra Oslo"),
    ("min_tot", "Minimumsbemanning totalt", "FTE", ("F", "=SUM({c}{r:min_Lege}:{c}{r:min_Sjef})"), FMT_FTE,
     "BESLUTNINGER v1.3 §4 (14,5 FTE ved åpning)"),
    ("kmgr", "Klinikksjef starter (mnd før åpning)", "mnd", [5, 0, 3, 3, 3, 3, 3, 3], FMT_INT,
     "BESLUTNINGER v1.3 §6 (juni 2027); øvrige: notat 12 §4.6"),
    ("klead", "Ledende sykepleier starter (mnd før åpning)", "mnd", [3, 0, 2, 2, 2, 2, 2, 2], FMT_INT,
     "BESLUTNINGER v1.3 §6 (aug. 2027)"),
    ("n_lead", "Ledende sykepleier med tillegg (antall per klinikk)", "antall", [1, 0, 1, 1, 1, 1, 1, 1], FMT_INT,
     "BESLUTNINGER v1.3 §4 og §12 #29 (ett tillegg på 70 k per klinikk; inp_LedSplTillegg). Pop-up: 0 (styres fra "
     "Oslo)"),
    ("kclin", "Klinisk stab starter (mnd før åpning)", "mnd", [1.5, 0, 2, 2, 2, 2, 2, 2], FMT_X,
     "BESLUTNINGER v1.3 §6 (15.09.2027 = 1,5 mnd); øvrige 2 mnd (oppdrag 2-3; notat 12 §4.6)"),
    ("rekr", "Rekrutteringskost (engang)", "MNOK", [1.2, 0.3, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6], FMT_MNOK2,
     "notat 06 §10.5 (1,2 år 0, deretter 0,6)"),
    ("#", "Volum og kunder"),
    ("pilot", "Pilotmålinger måneden før åpning", "målinger", [400, 0, 0, 0, 0, 0, 0, 0], FMT_INT,
     "BESLUTNINGER v1.3 §3 og §7"),
    ("quota", "Grunnleggerkvote (private kunder)", "kunder", [2000, 0, 0, 0, 0, 0, 0, 0], FMT_INT,
     "BESLUTNINGER v1.3 §3"),
    ("rep", "Gjenkjøp modelleres (1 = ja)", "1/0", [1, 0, 1, 1, 1, 1, 1, 1], FMT_FLAG,
     "Pop-up: engangsbesøk (modellvalg)"),
    ("#", "Lokaler"),
    ("areal", "Areal", "m²", [567, 0, 467, 450, 450, 450, 450, 450], FMT_INT,
     "BESLUTNINGER v1.3 §5 (567); notat 03 §10 (Munkedamsveien 59B 467 m²); notat 09 §5.3 (standard 350-450). "
     "København ca. 450 m² (BESLUTNINGER v1.3 §8 og §12 #24; var 567 i v1.2)"),
    ("leieidx", "Leieindeks per m² (Oslo Majorstuen = 1,00)", "indeks",
     [1, 0, 1.24, 0.55, 0.85, 0.60, 0.51, 0.55], FMT_X,
     "Vika: notat 03 §10 (≈ 2,5 MNOK for 467 m²). Bergen/Trondheim: notat 09 §5.1 (2 200-3 000 / 2 000-2 800 "
     "mot 4 745 kr/m²). Stavanger: samme grunnlag som Bergen (notat 09 §5.1 har ikke leietall for Stavanger; "
     "estimat, må hentes fra meglere). CPH/HEL: notat 10 §3.5 (1 749 / 1 224 mot Oslo 2 057 EUR/m²)"),
    ("leiemva", "Mva-effekt på husleie", "%",
     [("F", "=inp_LeieMvaNO"), ("F", "=inp_LeieMvaNO"), ("F", "=inp_LeieMvaNO"), ("F", "=inp_LeieMvaNO"), 0,
      ("F", "=inp_LeieMvaNO"), ("F", "=inp_LeieMvaNO"), ("F", "=inp_LeieMvaNO")], FMT_PCT,
     "BESLUTNINGER v1.3 §5; DK: fradrag => 0; FI: som Norge (estimat)"),
    ("leie_ovr", "Husleie overstyrt (MNOK/år, tom = beregnet)", "MNOK/år",
     [None, 0.35, None, None, None, None, None, None], FMT_MNOK2,
     "Pop-up: notat 09 §5.2 variant F (leid legekontor 0,35 MNOK/år; belastes bare i aktive måneder)"),
    ("leie", "Husleie inkl. mva-effekt (MNOK/år, 2027-nivå)", "MNOK/år",
     ("F", "=IF({c}{r:leie_ovr}>0,{c}{r:leie_ovr},{c}{r:areal}*(inp_LeiePerM2+inp_FellesPerM2)*{c}{r:leieidx}*(1+{c}{r:leiemva})/KrPerMNOK)"),
     FMT_MNOK2, "BESLUTNINGER v1.3 §5 (Oslo ≈ 2,45 + 7,5 %)"),
    ("lstart_ovr", "Leiestart overstyrt (dato)", "dato", [D(2027, 3, 1), None, None, None, None, None, None, None],
     FMT_DATEF, "notat 08 §2.1 (leieforhold fra 1.3.2027; signering 15.02.2027, BESLUTNINGER v1.3 §5)"),
    ("lstart", "Leiestart", "dato",
     ("F", "=IF({c}{r:lstart_ovr}>0,{c}{r:lstart_ovr},DATE(YEAR(EDATE({c}{r:open},-inp_LeieFor)),MONTH(EDATE({c}{r:open},-inp_LeieFor)),1))"),
     FMT_DATEF, "Beregnet"),
    ("gar_ovr", "Bankgaranti overstyrt (MNOK)", "MNOK", [1.2, None, None, None, None, None, None, None], FMT_MNOK2,
     "BESLUTNINGER v1.3 §8 (25,1 + garanti 1,2); notat 08 §2.1"),
    ("garanti", "Bankgaranti (bundne midler)", "MNOK",
     ("F", "=IF({c}{r:popup}=1,0,IF({c}{r:gar_ovr}>0,{c}{r:gar_ovr},{c}{r:leie}*inp_GarantiMnd/12))"), FMT_MNOK2,
     "BESLUTNINGER v1.3 §5 (6 mnd)"),
    ("#", "Capex (MNOK; input inkl. mva, effektivt etter innkjøpsfaktor)"),
    ("omb_in", "Ombygging netto etter TI (inkl. mva)", "MNOK", [16.5, 0, 14.5, 14.5, 18.1, 15.2, 14.5, 14.5],
     FMT_MNOK2, "BESLUTNINGER v1.3 §5 (16,5); øvrige: total iht. BESLUTNINGER v1.3 §8 fordelt 69/31 som Oslo. "
                "København 18,1 av 26,2 inkl. moms (BESLUTNINGER v1.3 §8 og §12 #23-24)"),
    ("utst_in", "Medisinsk utstyr og IT (inkl. mva)", "MNOK", [7.4, 5.0, 6.5, 6.5, 8.1, 6.8, 6.5, 6.5], FMT_MNOK2,
     "BESLUTNINGER v1.3 §5 (7,4); pop-up-sett 5 (BESLUTNINGER v1.3 §8). København 8,1 av 26,2 inkl. moms "
     "(BESLUTNINGER v1.3 §8 og §12 #23-24)"),
    ("app_in", "App og plattform, eksternt kjøp (inkl. mva)", "MNOK", [1.25, 0, 0, 0, 0, 0, 0, 0], FMT_MNOK2,
     "BESLUTNINGER v1.3 §5"),
    ("capex_in", "Capex totalt iht. BESLUTNINGER v1.3 §8 (kontroll)", "MNOK",
     ("F", "={c}{r:omb_in}+{c}{r:utst_in}+{c}{r:app_in}"), FMT_MNOK2,
     "BESLUTNINGER v1.3 §8: 25,1 / 5 / 21 / 21 / 26,2 / 22 / 21 / 21 (København ca. 21,0 etter fradrag for "
     "inngående moms)"),
    ("omb", "Ombygging (effektiv)", "MNOK", ("F", "={c}{r:omb_in}*{c}{r:innkjop}"), FMT_MNOK2, "Beregnet"),
    ("utst", "Utstyr (effektiv)", "MNOK", ("F", "={c}{r:utst_in}*{c}{r:innkjop}"), FMT_MNOK2, "Beregnet"),
    ("app", "App (effektiv)", "MNOK", ("F", "={c}{r:app_in}*{c}{r:innkjop}"), FMT_MNOK2, "Beregnet"),
    ("ext_capex", "Utvidelse capex (effektiv)", "MNOK", ("F", "={c}{r:ext_capex_in}*{c}{r:innkjop}*{c}{r:ext}"),
     FMT_MNOK2, "Beregnet"),
    ("capex", "Capex effektivt totalt (ekskl. garanti)", "MNOK",
     ("F", "={c}{r:omb}+{c}{r:utst}+{c}{r:app}+{c}{r:ext_capex}"), FMT_MNOK2, "Beregnet"),
    ("reinv", "Reinvestering utstyr etter 5 år (effektiv, = utstyr x andel)", "MNOK",
     ("F", "={c}{r:utst}*inp_ReinvAndel"), FMT_MNOK2,
     "BESLUTNINGER v1.3 §5 og §12 #17 (samme kostnad som ved åpning; samme mva-behandling og leasingandel). "
     "Suite nr. 5 (2029) byttes først i 2034 og er ikke med"),
    ("reinv_date", "Reinvestering kjøpes i måned (åpning + inp_ReinvMnd = driftsmåned 61)", "dato",
     ("F", "=EDATE({c}{r:open},inp_ReinvMnd)"), FMT_DATEF,
     "Beregnet. Innenfor horisonten (t.o.m. des. 2033) bare Oslo Majorstuen (nov. 2032) og pop-up-settet (aug. 2033)"),
    ("#", "Drift og markedsføring"),
    ("opex_ovr", "Annen drift overstyrt (MNOK/år i aktive mnd)", "MNOK/år",
     [None, 1.7, None, None, None, None, None, None], FMT_MNOK2,
     "Pop-up: notat 09 §5.2 (service, IT og annet 1,1) + reise/opphold 0,6 (estimat)"),
    ("opex", "Annen klinikkdrift (MNOK/år, 2027-nivå)", "MNOK/år",
     ("F", "=IF({c}{r:opex_ovr}>0,{c}{r:opex_ovr},(inp_Service*{c}{r:suites}/inp_RefSuiter+inp_Drift*{c}{r:areal}/inp_RefAreal+inp_ComplLop)*{c}{r:innkjop})"),
     FMT_MNOK2, "notat 08 §2.1 (1,63 + 1,15 + 0,81), skalert med suiter og areal"),
    ("compl", "Compliance- og juridisk etablering (engang)", "MNOK", [1.5, 0.2, 0.3, 0.3, 0.5, 0.5, 0.3, 0.3],
     FMT_MNOK2, "Oslo: notat 08 §2.1 (1,5 inkl. mva). Nytt land: notat 11 §9 (øvre del). Øvrige: estimat"),
    ("complmnd", "Compliance-etablering fordeles over (mnd før åpning)", "mnd", [10, 2, 4, 4, 4, 4, 4, 4], FMT_INT,
     "BESLUTNINGER v1.3 §7 (jan.-okt. 2027)"),
    ("launch_in", "Lanseringsbudsjett (MNOK inkl. mva)", "MNOK", [2.8, 0, 1.5, 1.5, 2.8, 2.8, 1.5, 1.5], FMT_MNOK2,
     "BESLUTNINGER v1.3 §7 (2,8 i 2027). Ny by i Norge 1,5 og nytt land 2,8 (estimat)"),
    ("launch", "Lanseringsbudsjett (effektivt)", "MNOK", ("F", "={c}{r:launch_in}*{c}{r:innkjop}"), FMT_MNOK2,
     "Beregnet"),
    ("lstartm", "Lanseringsvindu starter (mnd før åpning)", "mnd", [10, 0, 3, 3, 3, 3, 3, 3], FMT_INT,
     "BESLUTNINGER v1.3 §7 (venteliste 15.01.2027)"),
    ("lokalmkt", "Lokal markedsføring per aktiv måned (pop-up)", "MNOK/mnd", [0, 0.13, 0, 0, 0, 0, 0, 0],
     FMT_MNOK2, "notat 09 §5.2 (lokal markedsføring 0,8 MNOK/år ≈ 0,4 per opphold)"),
    ("#", "Port (go/no-go) - kontrolleres i tabellen under"),
    ("port", "Port iht. BESLUTNINGER v1.3 §8 (måles på beslutningsdatoen)", "",
     ["-", "Juni 2028: Oslo ≥ 45 % snitt apr.-juni; ≥ 1 500 på venteliste i Bergen",
      "Aug. 2028: Oslo ≥ 55 %; ≥ 5 B2B-avtaler", "Mars 2029: pop-up Bergen ≥ 65 % belegg; venteliste ≥ 3:1",
      "Sep. 2029: Oslo ≥ 80 % og Vika ≥ 35 %; Series B-prosess; bindende momsafgørelse; pristest DKK 4 250 ≥ 80 % "
      "av konverteringen på DKK 3 750",
      "Mars 2030: lisens LVV/Valvira og forsikringspilot; pristest EUR 399 ≥ 80 % av konverteringen på EUR 349",
      "Juni 2030: pop-up Trondheim ≥ 65 % belegg",
      "Des. 2030: pop-up Stavanger ≥ 65 % belegg; Series B lukket"], None,
     "BESLUTNINGER v1.3 §8 (pristestene i København og Helsinki: §12 #26). Modellerte deler kontrolleres i "
     "porttabellen under"),
]

# --------------------------------------------------------------------------------------
# Builder
# --------------------------------------------------------------------------------------


class Model:
    def __init__(self, static=None):
        self.wb = Workbook()
        self.static = static or {}
        self.names = {}
        self.krow = {}
        self.mrow = {}
        self.arow = {}
        self.oe = {}
        wb = self.wb
        wb.active.title = S_FOR
        for s in [S_INP, S_KL, S_M, S_A, S_OE, S_ET, S_KAP, S_SEN, S_KTR]:
            wb.create_sheet(s)
        self.ws = {s: wb[s] for s in wb.sheetnames}

    # ---------------- Forutsetninger ----------------
    def build_inputs(self):
        ws = self.ws[S_INP]
        wb = self.wb
        put(ws, 1, 1, "Forutsetninger - alle globale inputs", font=F_TITLE)
        put(ws, 2, 1, "Blå tekst = input (endres her). Svart = formel. Kolonne G er aktiv verdi for valgt scenario "
                      "og brukes av alle formler via navn (kolonne A). Klinikk-spesifikke inputs ligger i arket Klinikker.",
            font=F_SUB)
        put(ws, 3, 2, "Aktivt scenario:", font=F_BOLD)
        put(ws, 3, 3, "=Scenario", font=F_CALC_B)
        put(ws, 3, 6, "Scenarioindeks:", font=F_BOLD)
        put(ws, 3, 7, "=MATCH(C3,$D$5:$F$5,0)", font=F_CALC_B, fmt="0")
        add_name(wb, "ScenIdx", f"{q(S_INP)}!$G$3")
        header_row(ws, 5, ["Navn (brukes i formler)", "Forutsetning", "Enhet", "Base", "Nedside", "Oppside",
                           "Aktiv verdi", "Kilde", "Kommentar"])
        r = 6
        for item in INPUTS:
            if isinstance(item, tuple):
                section(ws, r, item[1], 9)
                r += 1
                continue
            n = item["n"]
            put(ws, r, 1, n, font=F_NOTE)
            put(ws, r, 2, item["l"], font=F_TXT)
            put(ws, r, 3, item.get("u", ""), font=F_TXT)
            fmt = item.get("f")
            if "calc" in item:
                put(ws, r, 7, item["calc"], font=F_CALC_B, fmt=fmt)
            else:
                v = item["v"]
                vals = v if isinstance(v, tuple) else (v, v, v)
                for j, val in enumerate(vals):
                    put(ws, r, 4 + j, val, font=F_IN, fmt=fmt, fill=FILL_IN)
                put(ws, r, 7, f"=INDEX($D{r}:$F{r},ScenIdx)", font=F_CALC_B, fmt=fmt)
            put(ws, r, 8, item.get("s", ""), font=F_NOTE)
            if item.get("k"):
                put(ws, r, 9, item["k"], font=F_NOTE)
            add_name(wb, n, f"{q(S_INP)}!$G${r}")
            self.names[n] = (S_INP, r, 7)
            r += 1

        # Rolletabell
        r += 1
        section(ws, r, "17. Bemanningsmodell per klinikkrolle (Oslo-standard; FTE = maks(minimum, målinger x minutter "
                       "x (1 + tap) / 60 / produktive timer))", 9)
        r += 1
        header_row(ws, r, ["Navn", "Rolle", "Min. FTE (standard)", "Minutter per måling", "Planleggingstap",
                           "Lønn 2027 (kr)", "Skiftrolle (1/0)", "Kostnad per FTE (kr/år, lastet)", "Kilde"])
        r += 1
        r0 = r
        for key, navn, mn, mins, tap, lonn, skift, kilde in ROLES:
            put(ws, r, 1, f"Rolle_{key}", font=F_NOTE)
            put(ws, r, 2, navn, font=F_TXT)
            put(ws, r, 3, mn, font=F_IN, fmt=FMT_FTE, fill=FILL_IN)
            if mins is None:
                put(ws, r, 4, "=inp_Legeminutter", font=F_CALC, fmt=FMT_INT)
            else:
                put(ws, r, 4, mins, font=F_IN, fmt=FMT_INT, fill=FILL_IN)
            put(ws, r, 5, tap, font=F_IN, fmt=FMT_PCT, fill=FILL_IN)
            put(ws, r, 6, lonn, font=F_IN, fmt=FMT_NOK, fill=FILL_IN)
            put(ws, r, 7, skift, font=F_IN, fmt=FMT_FLAG, fill=FILL_IN)
            put(ws, r, 8, f"=F{r}*(1+inp_Skift*G{r})*inp_Sosfaktor", font=F_CALC, fmt=FMT_NOK)
            put(ws, r, 9, kilde, font=F_NOTE)
            add_name(wb, f"Rolle_{key}_Min", f"{q(S_INP)}!$C${r}")
            add_name(wb, f"Rolle_{key}_MinPer", f"{q(S_INP)}!$D${r}")
            add_name(wb, f"Rolle_{key}_Tap", f"{q(S_INP)}!$E${r}")
            add_name(wb, f"Rolle_{key}_Kost", f"{q(S_INP)}!$H${r}")
            r += 1
        add_name(wb, "RolleKost", f"{q(S_INP)}!$H${r0}:$H${r - 1}")
        put(ws, r, 2, "Sum minimumsbemanning per klinikk (+ medisinsk direktør i HK = 14,5 FTE i Oslo, "
                      "BESLUTNINGER v1.3 §4 og notat 06 §10.2)", font=F_BOLD)
        put(ws, r, 3, f"=SUM(C{r0}:C{r - 1})", font=F_CALC_B, fmt=FMT_FTE)
        r += 1
        # Kontroll: moden bemanning ved 85 % i Oslo
        put(ws, r, 2, "Kontroll: FTE ved moden drift i Oslo (4 suiter, 85 %, årssnitt etter sesong) - "
                      "BESLUTNINGER v1.3 §4: ca. 17,5", font=F_TXT)
        frm = "+".join([f"MAX(C{r0 + i},inp_KapOslo*inp_Ramp3*(12-1+inp_JuliFaktor)/12*D{r0 + i}*(1+E{r0 + i})/60/inp_ProdTimer)"
                        for i in range(len(ROLES))])
        put(ws, r, 3, "=" + frm, font=F_CALC_B, fmt=FMT_FTE)
        self.names["moden_fte_row"] = r
        r += 2

        # HK-tabell
        section(ws, r, "18. Hovedkontor - bemanning (årsverk som snitt i året; lønn x sosiale kostnader x lønnsvekst)", 9)
        r += 1
        cK = CL(4 + NY)            # siste årskolonne (K)
        cCost = 5 + NY             # kostnad per FTE (L)
        cFl = cCost + 1            # flagg Base / Nedside / Oppside (M-O)
        cAkt = cFl + 3             # aktivt flagg (P)
        cSrc = cAkt + 1            # kilde (Q)
        self.hk_cols = dict(last=cK, cost=CL(cCost), akt=CL(cAkt))
        header_row(ws, r, ["", "Rolle", "Lønn 2027 (kr)", "Start (dato)"] + [str(y) for y in YEARS] +
                   ["Kostnad per FTE (kr/år)", "Base (1/0)", "Nedside (1/0)", "Oppside (1/0)", "Aktiv (1/0)", "Kilde"])
        self.hk_hdr = r
        for j, y in enumerate(YEARS):
            put(ws, r, 5 + j, y, font=F_HEAD, fill=FILL_HEAD, fmt=FMT_YEAR, align=Alignment(horizontal="center"))
        add_name(wb, "HK_Aar", f"{q(S_INP)}!$E${r}:${cK}${r}")
        r += 1
        self.hk_rows = []
        for navn, lonn, start, ftes, flags, kilde in HK:
            assert len(ftes) == NY, navn
            put(ws, r, 2, navn, font=F_TXT)
            put(ws, r, 3, lonn, font=F_IN, fmt=FMT_NOK, fill=FILL_IN)
            put(ws, r, 4, start, font=F_IN, fmt=FMT_DATEF, fill=FILL_IN)
            for j, v in enumerate(ftes):
                put(ws, r, 5 + j, v, font=F_IN, fmt=FMT_FTE, fill=FILL_IN)
            put(ws, r, cCost, f"=C{r}*inp_Sosfaktor", font=F_CALC, fmt=FMT_NOK)
            for j, fl in enumerate(flags):
                put(ws, r, cFl + j, fl, font=F_IN, fmt=FMT_FLAG, fill=FILL_IN)
            put(ws, r, cAkt, f"=INDEX({CL(cFl)}{r}:{CL(cFl + 2)}{r},ScenIdx)", font=F_CALC_B, fmt=FMT_FLAG)
            put(ws, r, cSrc, kilde, font=F_NOTE)
            self.hk_rows.append(r)
            r += 1
        put(ws, r, 2, "Sum HK-årsverk i aktivt scenario (ekskl. landssjefer, som beregnes per nytt land)", font=F_BOLD)
        for j in range(NY):
            c = CL(5 + j)
            put(ws, r, 5 + j, f"=SUMPRODUCT({c}{self.hk_rows[0]}:{c}{self.hk_rows[-1]},"
                              f"${CL(cAkt)}${self.hk_rows[0]}:${CL(cAkt)}${self.hk_rows[-1]})", font=F_CALC_B, fmt=FMT_FTE)
        add_name(wb, "HK_Kost", f"{q(S_INP)}!${CL(cCost)}${self.hk_rows[0]}:${CL(cCost)}${self.hk_rows[-1]}")
        r += 2

        # FoU
        section(ws, r, "19. FoU og regulatorisk program (MNOK per år, eksterne kostnader; personell ligger i HK)", 9)
        r += 1
        header_row(ws, r, ["", "Program", "", ""] + [str(y) for y in YEARS] +
                   ["", "Base (1/0)", "Nedside (1/0)", "Oppside (1/0)", "Aktiv (1/0)", "Kilde"])
        for j, y in enumerate(YEARS):
            put(ws, r, 5 + j, y, font=F_HEAD, fill=FILL_HEAD, fmt=FMT_YEAR, align=Alignment(horizontal="center"))
        add_name(wb, "FoU_Aar", f"{q(S_INP)}!$E${r}:${cK}${r}")
        r += 1
        self.fou_rows = []
        for navn, vals, flags, kilde in FOU:
            assert len(vals) == NY, navn
            put(ws, r, 2, navn, font=F_TXT)
            for j, v in enumerate(vals):
                put(ws, r, 5 + j, v, font=F_IN, fmt=FMT_MNOK, fill=FILL_IN)
            for j, fl in enumerate(flags):
                put(ws, r, cFl + j, fl, font=F_IN, fmt=FMT_FLAG, fill=FILL_IN)
            put(ws, r, cAkt, f"=INDEX({CL(cFl)}{r}:{CL(cFl + 2)}{r},ScenIdx)", font=F_CALC_B, fmt=FMT_FLAG)
            put(ws, r, cSrc, kilde, font=F_NOTE)
            self.fou_rows.append(r)
            r += 1

        ws.column_dimensions["A"].width = 24
        ws.column_dimensions["B"].width = 62
        ws.column_dimensions["C"].width = 13
        for c in "DEFG":
            ws.column_dimensions[c].width = 13
        ws.column_dimensions["H"].width = 70
        ws.column_dimensions["I"].width = 40
        for c in "JKL":
            ws.column_dimensions[c].width = 16
        for c in "MNOP":
            ws.column_dimensions[c].width = 11
        ws.column_dimensions["Q"].width = 70
        ws.freeze_panes = "C6"

    # ---------------- Klinikker ----------------
    def build_klinikker(self):
        ws = self.ws[S_KL]
        wb = self.wb
        put(ws, 1, 1, "Klinikker - utrullingsplan og parametre per klinikk", font=F_TITLE)
        put(ws, 2, 1, "Rekkefølge og porter fra BESLUTNINGER v1.3 §8. Blå = input, svart = formel. Datoer skal være 1. i "
                      "måneden. Inkludering og forsinkelse styres av scenario.", font=F_SUB)
        header_row(ws, 4, ["Parameter", "Nøkkel", "Enhet"] + CLINICS + ["Kilde / forutsetning"])
        # Allokér rader
        r = 5
        rows_spec = []
        for spec in KROWS:
            if spec[0] == "#":
                rows_spec.append(("#", spec[1], r))
            else:
                self.krow[spec[0]] = r
                rows_spec.append((spec, None, r))
            r += 1
        # pop-up-opphold
        r += 1
        st_head = r
        r += 2
        self.st_rows = []
        for i in range(len(STINTS)):
            self.st_rows.append(r)
            r += 1
        self.krow["st_plan1"] = self.st_rows[0]
        self.kl_gate_start = r + 1

        def fill_tmpl(tmpl, col):
            out = tmpl.replace("{c}", col)
            while "{r:" in out:
                i = out.index("{r:")
                j = out.index("}", i)
                key = out[i + 3:j]
                out = out[:i] + str(self.krow[key]) + out[j + 1:]
            return out

        role_row_key = {"min_Lege": "Lege", "min_Spl": "Spl", "min_Bio": "Bio", "min_Vert": "Vert",
                        "min_Sjef": "Sjef"}
        for spec, title, rr in rows_spec:
            if spec == "#":
                section(ws, rr, title, 3 + len(CLINICS) + 1)
                continue
            key, label, unit, vals, fmt, src = spec
            put(ws, rr, 1, label, font=F_TXT)
            put(ws, rr, 2, key, font=F_NOTE)
            put(ws, rr, 3, unit, font=F_TXT)
            put(ws, rr, 4 + len(CLINICS), src, font=F_NOTE)
            for i, cid in enumerate(CLINICS):
                col = KCOL[cid]
                if isinstance(vals, tuple) and vals[0] == "F":
                    put(ws, rr, K_FIRST + i, fill_tmpl(vals[1], col), font=F_CALC, fmt=fmt)
                    continue
                v = vals[i]
                if v == ROLE_MIN_LINK:
                    put(ws, rr, K_FIRST + i, f"=Rolle_{role_row_key[key]}_Min", font=F_CALC, fmt=fmt)
                elif isinstance(v, tuple) and v[0] == "F":
                    put(ws, rr, K_FIRST + i, fill_tmpl(v[1], col), font=F_CALC, fmt=fmt)
                elif isinstance(v, str) and key in ("navn", "land", "format", "valuta", "port"):
                    put(ws, rr, K_FIRST + i, v, font=F_BOLD if key == "navn" else F_TXT,
                        align=Alignment(wrap_text=True, vertical="top"))
                else:
                    put(ws, rr, K_FIRST + i, v, font=F_IN, fmt=fmt, fill=FILL_IN)
        # Pop-up-opphold
        section(ws, st_head, "Pop-up-krets: opphold (BESLUTNINGER v1.3 §8: Bergen og Stavanger 2028 H2, 3 mnd hver; "
                             "deretter Stavanger og Trondheim før de faste klinikkene i 2031, og Kristiansand og "
                             "Tromsø fra sep. 2031 som test for neste bølge, §12 #22)",
                3 + len(CLINICS) + 1)
        header_row(ws, st_head + 1, ["Opphold", "By", "Mnd", "Planlagt start", "", "Faktisk start", "Slutt (ekskl.)",
                                     "", "", "", "", "Kilde"])
        for i, (by, start, mnd) in enumerate(STINTS):
            rr = self.st_rows[i]
            put(ws, rr, 1, f"Opphold {i + 1}", font=F_TXT)
            put(ws, rr, 2, by, font=F_IN, fill=FILL_IN)
            put(ws, rr, 3, mnd, font=F_IN, fmt=FMT_INT, fill=FILL_IN)
            put(ws, rr, 4, start, font=F_IN, fmt=FMT_DATEF, fill=FILL_IN)
            put(ws, rr, 6, f"=DATE(YEAR(EDATE(D{rr},inp_ForsinkelseOvrige)),MONTH(EDATE(D{rr},inp_ForsinkelseOvrige)),1)",
                font=F_CALC, fmt=FMT_DATEF)
            put(ws, rr, 7, f"=EDATE(F{rr},C{rr})", font=F_CALC, fmt=FMT_DATEF)
            put(ws, rr, 12, "BESLUTNINGER v1.3 §8; notat 09 §5.5" if i < 2 else
                ("BESLUTNINGER v1.3 §8 og §12 #22 (Kristiansand og Tromsø etter 2031; to opphold per år, samme "
                 "økonomi; ingen nye faste klinikker)" if start >= STINT_NY_BOLGE else "Modellvalg (to opphold per år)"),
                font=F_NOTE)
        add_name(wb, "Popup_Start", f"{q(S_KL)}!$F${self.st_rows[0]}:$F${self.st_rows[-1]}")
        add_name(wb, "Popup_Slutt", f"{q(S_KL)}!$G${self.st_rows[0]}:$G${self.st_rows[-1]}")

        ws.column_dimensions["A"].width = 50
        ws.column_dimensions["B"].width = 11
        ws.column_dimensions["C"].width = 12
        for i in range(len(CLINICS)):
            ws.column_dimensions[CL(K_FIRST + i)].width = 15
        ws.column_dimensions[CL(K_FIRST + len(CLINICS))].width = 80
        ws.freeze_panes = "D5"

    def K(self, cid, key):
        return f"{q(S_KL)}!${KCOL[cid]}${self.krow[key]}"

    # ---------------- Månedlig ----------------
    def build_maanedlig(self):
        ws = self.ws[S_M]
        wb = self.wb
        put(ws, 1, 1, f"Månedlig modell jan. {Y0} - des. {Y1} (MNOK der ikke annet er angitt; kostnader negative)",
            font=F_TITLE)
        specs = []  # (key, label, unit, fn, fmt, kind) kind: 'row'|'sec'|'blank'

        def sec(t):
            specs.append(("#", t))

        def row(key, label, unit, fn, fmt, note="", total=True, bold=False):
            specs.append((key, label, unit, fn, fmt, note, total, bold))

        R = self.mrow
        K = self.K

        # Globale tidsrader (rad 2-5 skrives separat)
        sec("Globale drivere")
        row("price", "Prisnivå (indeks mot 2027-28)", "indeks",
            lambda c, p, i: f"=IF({c}$3<inp_PrisjustFraAar,1,IF(inp_NyListe2029>0,inp_NyListe2029/inp_Listepris,1+inp_Prisvekst)*(1+inp_Prisvekst)^({c}$3-inp_PrisjustFraAar))",
            FMT_X3, total=False)
        row("wage", "Lønnsnivå (indeks 2027 = 1)", "indeks",
            lambda c, p, i: f"=(1+inp_Lonnsvekst)^({c}$3-inp_Basisaar)", FMT_X3, total=False)
        row("kpi", "Kostnadsnivå KPI (indeks 2027 = 1)", "indeks",
            lambda c, p, i: f"=(1+inp_KPI)^({c}$3-inp_Basisaar)", FMT_X3, total=False)
        row("rentidx", "Husleienivå (indeks 2027 = 1)", "indeks",
            lambda c, p, i: f"=(1+inp_KPIHusleie)^({c}$3-inp_Basisaar)", FMT_X3, total=False)
        row("season", "Sesongfaktor", "faktor",
            lambda c, p, i: f"=IF({c}$4=inp_JuliMnd,inp_JuliFaktor,1)", FMT_X, total=False)
        row("b2b", "Andel Krino Bedrift av nye", "%",
            lambda c, p, i: f"=IF({c}$3<=inp_B2BLavTilAar,inp_B2BLav,inp_B2BHoy)", FMT_PCT, total=False)
        row("priv", "Andel privat liste/grunnlegger av nye", "%",
            lambda c, p, i: f"=1-{c}{R['b2b']}-inp_AndelSammen-inp_AndelForsikring", FMT_PCT, total=False)
        row("popcal", "Pop-up-kalender (1 = opphold pågår)", "1/0",
            lambda c, p, i: f"=MIN(1,SUMPRODUCT(({c}$2>=Popup_Start)*({c}$2<Popup_Slutt)))", FMT_FLAG, total=False)
        row("foundflag", "Grunnleggerpris gjelder (1/0)", "1/0",
            lambda c, p, i: f"=IF({c}$2<=inp_GrunnleggerSlutt,1,0)", FMT_FLAG, total=False)
        row("brandflag", "Sentralt merkevarebudsjett aktivt (1/0)", "1/0",
            lambda c, p, i: f"=IF({c}$3>=inp_MerkevareFraAar,1,0)", FMT_FLAG, total=False)

        # Klinikkblokker
        for cid in CLINICS:
            k = lambda key, cid=cid: K(cid, key)
            r_ = lambda key, cid=cid: R[(cid, key)]
            sec(f"Klinikk {cid}: " + {"OSL1": "Oslo Majorstuen", "POP": "Pop-up-krets", "OSL2": "Oslo Vika",
                                       "BGO": "Bergen", "CPH": "København", "HEL": "Helsinki", "TRD": "Trondheim",
                                       "STV": "Stavanger"}[cid])

            def add(key, label, unit, fn, fmt, total=True, bold=False, cid=cid):
                row((cid, key), label, unit, fn, fmt, cid, total, bold)

            add("akt", "Aktiv drift (1/0)", "1/0",
                lambda c, p, i, k=k: f"={k('incl')}*IF({k('popup')}=1,{c}{R['popcal']},IF({c}$2>={k('open')},1,0))",
                FMT_FLAG, total=False)
            add("dm", "Driftsmåned nr.", "mnd",
                lambda c, p, i, k=k: f"=IF(AND({k('incl')}=1,{c}$2>={k('open')}),(YEAR({c}$2)-YEAR({k('open')}))*12+MONTH({c}$2)-MONTH({k('open')})+1,0)",
                FMT_INT, total=False)
            add("da", "Driftsår nr.", "år",
                lambda c, p, i, r_=r_: f"=IF({c}{r_('dm')}>0,ROUNDUP({c}{r_('dm')}/12,0),0)", FMT_INT, total=False)
            add("suites", "Suiter", "suiter",
                lambda c, p, i, k=k: f"={k('suites')}+IF(AND({k('ext')}>0,{c}$2>={k('ext_date')}),{k('ext')},0)",
                FMT_INT, total=False)
            add("cap", "Teoretisk kapasitet", "målinger",
                lambda c, p, i, k=k, r_=r_: f"={k('incl')}*{c}{r_('suites')}*inp_KapPerSuite/12*{k('dagfakt')}",
                FMT_INT, total=False)
            add("capakt", "Kapasitet i aktive måneder", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('cap')}*{c}{r_('akt')}", FMT_INT)
            add("util", "Utnyttelse (mål, andel av teoretisk)", "%",
                lambda c, p, i, k=k, r_=r_: (f"=IF({c}{r_('akt')}=0,0,MIN(1,IF({k('popup')}=1,inp_PopupUtn,"
                                                     f"IF({c}{r_('da')}=1,inp_RampStart+(inp_Ramp12-inp_RampStart)*({c}{r_('dm')}-1)/11,"
                                                     f"IF({c}{r_('da')}=2,inp_Ramp12+(inp_Ramp3-inp_Ramp12)*({c}{r_('dm')}-13)/11,"
                                                     f"inp_Ramp3))*{k('rampfakt')})))"),
                FMT_PCT, total=False)
            add("target", "Målvolum (kapasitet x utnyttelse x sesong)", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('cap')}*{c}{r_('util')}*{c}{R['season']}", FMT_INT)
            add("lagN", "Nye kunder for 12 mnd siden", "kunder",
                lambda c, p, i, r_=r_: None if i < 12 else f"={MC[i - 12]}{r_('new')}", FMT_INT, total=False)
            add("lagR", "Gjentakere for 12 mnd siden", "kunder",
                lambda c, p, i, r_=r_: None if i < 12 else f"={MC[i - 12]}{r_('rep')}", FMT_INT, total=False)
            add("repD", "Gjentaksetterspørsel (45 % / 80 %)", "målinger",
                lambda c, p, i, k=k, r_=r_: f"={k('rep')}*(inp_GjenkjopForste*{c}{r_('lagN')}+inp_GjenkjopMedlem*{c}{r_('lagR')})",
                FMT_INT)
            add("rep", "Gjentaksmålinger (medlem)", "målinger",
                lambda c, p, i, r_=r_: f"=MIN({c}{r_('repD')},{c}{r_('cap')}*{c}{R['season']}*{c}{r_('akt')})", FMT_INT)
            add("pilot", "Pilotmålinger", "målinger",
                lambda c, p, i, k=k: f"=IF(AND({k('incl')}=1,{c}$2=EDATE({k('open')},-1)),{k('pilot')},0)", FMT_INT)
            add("newpaid", "Nye betalende kunder (ekskl. pilot)", "målinger",
                lambda c, p, i, r_=r_: f"=MAX(0,{c}{r_('target')}-{c}{r_('rep')})", FMT_INT)
            add("new", "Nye kunder inkl. pilot", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('newpaid')}+{c}{r_('pilot')}", FMT_INT)
            add("tot", "Målinger totalt", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('new')}+{c}{r_('rep')}", FMT_INT, bold=True)
            add("privn", "  herav privat (liste/grunnlegger)", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('newpaid')}*{c}{R['priv']}", FMT_INT)
            add("found", "  herav grunnleggerpris", "målinger",
                lambda c, p, i, k=k, r_=r_: f"={c}{R['foundflag']}*MIN({c}{r_('privn')},MAX(0,{k('quota')}-{p}{r_('fcum')}))",
                FMT_INT)
            add("fcum", "  grunnleggerkunder akkumulert", "kunder",
                lambda c, p, i, r_=r_: f"={p}{r_('fcum')}+{c}{r_('found')}", FMT_INT, total=False)
            add("list", "  herav listepris", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('privn')}-{c}{r_('found')}", FMT_INT)
            add("sam", "  herav Krino Sammen", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('newpaid')}*inp_AndelSammen", FMT_INT)
            add("b2bn", "  herav Krino Bedrift", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('newpaid')}*{c}{R['b2b']}", FMT_INT)
            add("ins", "  herav forsikring", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('newpaid')}*inp_AndelForsikring", FMT_INT)
            add("rev_scan", "Omsetning målinger", "MNOK",
                lambda c, p, i, k=k, r_=r_: (
                    f"=(({c}{r_('found')}*inp_Grunnleggerpris+{c}{r_('list')}*inp_Listepris"
                    f"+{c}{r_('sam')}*inp_SammenPris/inp_SammenPers+{c}{r_('b2bn')}*inp_B2BPris"
                    f"+{c}{r_('ins')}*inp_ForsikringPris+{c}{r_('rep')}*inp_Medlemspris)*{c}{R['price']}"
                    f"+{c}{r_('pilot')}*inp_Pilotpris)*{k('pidx')}/(1+{k('mva')})/KrPerMNOK"), FMT_MNOK3)
            add("rev_oth", "Omsetning følgetjenester", "MNOK",
                lambda c, p, i, k=k, r_=r_: f"={c}{r_('tot')}*IF({c}{r_('da')}>=inp_FolgFraAar,inp_FolgPris,0)*{c}{R['price']}*{k('pidx')}/(1+{k('mva')})/KrPerMNOK",
                FMT_MNOK3)
            add("rev", "Omsetning totalt", "MNOK",
                lambda c, p, i, r_=r_: f"={c}{r_('rev_scan')}+{c}{r_('rev_oth')}", FMT_MNOK3, bold=True)
            add("var", "Variable kostnader (inkl. varekost følgetjenester)", "MNOK",
                lambda c, p, i, k=k, r_=r_: f"=-({c}{r_('tot')}*{k('varkost')}*{c}{R['kpi']}/KrPerMNOK+{c}{r_('rev_oth')}*inp_FolgCOGS)",
                FMT_MNOK3)
            add("pre_mgr", "Før åpning: klinikksjef ansatt (1/0)", "1/0",
                lambda c, p, i, k=k: f"=IF(AND({k('incl')}=1,{c}$2<{k('open')},{c}$2>=EDATE({k('open')},-{k('kmgr')})),1,0)",
                FMT_FLAG, total=False)
            add("pre_lead", "Før åpning: ledende sykepleier ansatt (1/0)", "1/0",
                lambda c, p, i, k=k: f"=IF(AND({k('incl')}=1,{c}$2<{k('open')},{c}$2>=EDATE({k('open')},-{k('klead')})),1,0)",
                FMT_FLAG, total=False)
            add("pre_clin", "Før åpning: andel klinisk stab ansatt", "andel",
                lambda c, p, i, k=k: f"=IF(AND({k('incl')}=1,{c}$2<{k('open')}),MAX(0,MIN(1,{k('kclin')}-((YEAR({k('open')})-YEAR({c}$2))*12+MONTH({k('open')})-MONTH({c}$2))+1)),0)",
                FMT_X, total=False)
            for rk in ["Lege", "Spl", "Bio", "Vert", "Sjef"]:
                if rk == "Sjef":
                    fn = (lambda c, p, i, k=k, r_=r_: f"=IF({c}{r_('akt')}=1,{k('min_Sjef')},{c}{r_('pre_mgr')}*{k('min_Sjef')})")
                elif rk == "Spl":
                    fn = (lambda c, p, i, k=k, r_=r_: (
                        f"=IF({c}{r_('akt')}=1,MAX({k('min_Spl')},{c}{r_('tot')}*Rolle_Spl_MinPer*(1+Rolle_Spl_Tap)/60/(inp_ProdTimer/12)),"
                        f"MIN({k('min_Spl')},{c}{r_('pre_lead')}*inp_LedSpl+{c}{r_('pre_clin')}*MAX(0,{k('min_Spl')}-inp_LedSpl)))"))
                else:
                    fn = (lambda c, p, i, k=k, r_=r_, rk=rk: (
                        f"=IF({c}{r_('akt')}=1,MAX({k('min_' + rk)},{c}{r_('tot')}*Rolle_{rk}_MinPer*(1+Rolle_{rk}_Tap)/60/(inp_ProdTimer/12)),"
                        f"{c}{r_('pre_clin')}*{k('min_' + rk)})"))
                add(f"fte_{rk}", {"Lege": "FTE lege", "Spl": "FTE sykepleier", "Bio": "FTE bioingeniør/helsesekretær",
                                  "Vert": "FTE vert", "Sjef": "FTE klinikksjef"}[rk], "FTE", fn, FMT_FTE, total=False)
            add("fte", "FTE klinikk totalt", "FTE",
                lambda c, p, i, r_=r_: f"=SUM({c}{r_('fte_Lege')}:{c}{r_('fte_Sjef')})", FMT_FTE, total=False,
                bold=True)
            add("lonn", "Lønn klinikk (inkl. sosiale, skift, vikarbuffer)", "MNOK",
                lambda c, p, i, k=k, r_=r_: f"=-SUMPRODUCT({c}{r_('fte_Lege')}:{c}{r_('fte_Sjef')},RolleKost)*{c}{R['wage']}*{k('wageidx')}*(1+inp_Vikar)/12/KrPerMNOK",
                FMT_MNOK3)
            add("lonn_lead", "Tillegg ledende sykepleier (inkl. sosiale; fra klead mnd før åpning)", "MNOK",
                lambda c, p, i, k=k: (f"=-IF(AND({k('incl')}=1,{c}$2>=EDATE({k('open')},-{k('klead')})),{k('n_lead')},0)"
                                      f"*inp_LedSplTillegg*inp_Sosfaktor*{c}{R['wage']}*{k('wageidx')}/12/KrPerMNOK"),
                FMT_MNOK3)
            add("perskost", "Andre personalkostnader (kurs, rekruttering)", "MNOK",
                lambda c, p, i, k=k, r_=r_: f"=-({c}{r_('fte_Lege')}*inp_KursPerLege/12*{c}{R['kpi']}/KrPerMNOK+IF(AND({k('incl')}=1,{c}$2=EDATE({k('open')},-inp_RekrMnd)),{k('rekr')},0))",
                FMT_MNOK3)
            add("rent", "Husleie inkl. mva-effekt", "MNOK",
                lambda c, p, i, k=k, r_=r_: f"=-IF({k('popup')}=1,{c}{r_('akt')}*{k('leie')}/12,IF(AND({k('incl')}=1,{c}$2>=EDATE({k('lstart')},inp_Leiefri)),{k('leie')}/12,0))*{c}{R['rentidx']}",
                FMT_MNOK3)
            add("opex", "Annen klinikkdrift (service, renhold, compliance)", "MNOK",
                lambda c, p, i, k=k, r_=r_: f"=-{c}{r_('akt')}*{k('opex')}/12*{c}{R['kpi']}", FMT_MNOK3)
            add("compl", "Compliance-etablering (engang)", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{c}$2<{k('open')},{c}$2>=EDATE({k('open')},-{k('complmnd')})),{k('compl')}/MAX(1,{k('complmnd')}),0)",
                FMT_MNOK3)
            add("mkt", "Markedsføring (lansering + CAC + lokal)", "MNOK",
                lambda c, p, i, k=k, r_=r_: (
                    f"=-(IF(AND({k('incl')}=1,{c}$2>=EDATE({k('open')},-{k('lstartm')}),{c}$2<=EDATE({k('open')},inp_LansSlutt)),{k('launch')}/({k('lstartm')}+inp_LansSlutt+1),0)"
                    f"+IF(AND({k('incl')}=1,{c}$2>EDATE({k('open')},inp_LansSlutt)),{c}{r_('newpaid')}*inp_CAC*{c}{R['kpi']}/KrPerMNOK,0)"
                    f"+{c}{r_('akt')}*{k('lokalmkt')})"), FMT_MNOK3)
            add("ebitda", "Klinikk-EBITDA", "MNOK",
                lambda c, p, i, r_=r_: f"={c}{r_('rev')}+{c}{r_('var')}+{c}{r_('lonn')}+{c}{r_('lonn_lead')}+{c}{r_('perskost')}+{c}{r_('rent')}+{c}{r_('opex')}+{c}{r_('compl')}+{c}{r_('mkt')}",
                FMT_MNOK3, bold=True)
            add("lm_fte", "Landssjef (HK) FTE", "FTE",
                lambda c, p, i, k=k: f"=IF(AND({k('incl')}=1,{k('nyland')}=1,{c}$2>=EDATE({k('open')},-inp_LandssjefMnd)),1,0)",
                FMT_FTE, total=False)
            add("lm_cost", "Landssjef (HK) lønnskost", "MNOK",
                lambda c, p, i, k=k, r_=r_: f"=-{c}{r_('lm_fte')}*inp_LandssjefLonn*inp_Sosfaktor*{c}{R['wage']}*{k('wageidx')}/12/KrPerMNOK",
                FMT_MNOK3)
            add("cx_omb", "Capex ombygging", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{c}$2>=EDATE({k('open')},-inp_ByggStart),{c}$2<=EDATE({k('open')},-inp_ByggSlutt)),{k('omb')}/(inp_ByggStart-inp_ByggSlutt+1),0)",
                FMT_MNOK3)
            add("cx_utst", "Capex utstyr", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{c}$2>=EDATE({k('open')},-inp_UtstyrStart),{c}$2<=EDATE({k('open')},-inp_UtstyrSlutt)),{k('utst')}/(inp_UtstyrStart-inp_UtstyrSlutt+1),0)",
                FMT_MNOK3)
            add("cx_app", "Capex app og plattform (eksternt)", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{c}$2>=EDATE({k('open')},-inp_AppStart),{c}$2<{k('open')}),{k('app')}/inp_AppStart,0)",
                FMT_MNOK3)
            add("cx_ext", "Capex utvidelse (suite 5)", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{k('ext')}>0,{c}$2=EDATE({k('ext_date')},-1)),{k('ext_capex')},0)",
                FMT_MNOK3)
            add("cx_reinv", "Capex reinvestering utstyr (etter 5 år; driftsmåned 61)", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{c}$2=EDATE({k('open')},inp_ReinvMnd)),{k('reinv')},0)",
                FMT_MNOK3)
            add("garanti", "Bankgaranti (bundne midler)", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{c}$2={k('lstart')}),{k('garanti')},0)", FMT_MNOK3)
            add("da_omb", "Avskrivning ombygging", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{c}$2>={k('open')},{c}$2<EDATE({k('open')},inp_AvsOmb)),{k('omb')}/inp_AvsOmb,0)",
                FMT_MNOK3)
            add("da_utst", "Avskrivning utstyr (inkl. utvidelse)", "MNOK",
                lambda c, p, i, k=k: (
                    f"=-IF(AND({k('incl')}=1,{c}$2>={k('open')},{c}$2<EDATE({k('open')},inp_AvsUtst)),{k('utst')}/inp_AvsUtst,0)"
                    f"-IF(AND({k('incl')}=1,{k('ext')}>0,{c}$2>={k('ext_date')},{c}$2<EDATE({k('ext_date')},inp_AvsUtst)),{k('ext_capex')}/inp_AvsUtst,0)"),
                FMT_MNOK3)
            add("da_app", "Avskrivning app", "MNOK",
                lambda c, p, i, k=k: f"=-IF(AND({k('incl')}=1,{c}$2>={k('open')},{c}$2<EDATE({k('open')},inp_AvsApp)),{k('app')}/inp_AvsApp,0)",
                FMT_MNOK3)
            add("da_reinv", "Avskrivning reinvestering utstyr", "MNOK",
                lambda c, p, i, k=k: (
                    f"=-IF(AND({k('incl')}=1,{c}$2>=EDATE({k('open')},inp_ReinvMnd),"
                    f"{c}$2<EDATE({k('open')},inp_ReinvMnd+inp_AvsUtst)),{k('reinv')}/inp_AvsUtst,0)"),
                FMT_MNOK3)
            add("lease_new", "Leasingfinansiering av utstyr (IT og felles, inkl. reinvestering)", "MNOK",
                lambda c, p, i, r_=r_: f"=-({c}{r_('cx_utst')}+{c}{r_('cx_ext')}+{c}{r_('cx_reinv')})*inp_LeaseAndel",
                FMT_MNOK3)
            add("cumcf", "Akkumulert klinikk-EBITDA + capex (tilbakebetaling; ekskl. reinvestering)", "MNOK",
                lambda c, p, i, r_=r_: f"={p}{r_('cumcf')}+{c}{r_('ebitda')}+{c}{r_('cx_omb')}+{c}{r_('cx_utst')}+{c}{r_('cx_app')}+{c}{r_('cx_ext')}",
                FMT_MNOK2, total=False)
            add("capchk", "Kontroll: ledig kapasitet (skal være ≥ 0)", "målinger",
                lambda c, p, i, r_=r_: f"={c}{r_('cap')}-{c}{r_('tot')}", FMT_INT, total=False)

        # ---- Konsern ----
        def sumc(key):
            return lambda c, p, i: "=" + "+".join(f"{c}{R[(cid, key)]}" for cid in CLINICS)

        sec("Konsern: volum og klinikker")
        row("g_new", "Nye kunder inkl. pilot", "målinger", sumc("new"), FMT_INT)
        row("g_pilot", "  herav pilot", "målinger", sumc("pilot"), FMT_INT)
        row("g_rep", "Gjentaksmålinger", "målinger", sumc("rep"), FMT_INT)
        row("g_tot", "Målinger totalt", "målinger", sumc("tot"), FMT_INT, bold=True)
        row("g_capakt", "Teoretisk kapasitet i aktive klinikker", "målinger", sumc("capakt"), FMT_INT)
        row("g_open", "Faste klinikker i drift", "antall",
            lambda c, p, i: "=" + "+".join(f"{c}{R[(cid, 'akt')]}" for cid in FIXED), FMT_INT, total=False)
        row("g_popakt", "Pop-up aktiv (1/0)", "1/0", lambda c, p, i: f"={c}{R[('POP', 'akt')]}", FMT_FLAG)
        row("g_fte_kl", "FTE klinikker", "FTE", sumc("fte"), FMT_FTE, total=False)

        sec("Konsern: resultat (MNOK)")
        row("g_rev", "Omsetning", "MNOK", sumc("rev"), FMT_MNOK3, bold=True)
        row("g_rev_scan", "  herav målinger", "MNOK", sumc("rev_scan"), FMT_MNOK3)
        row("g_rev_oth", "  herav følgetjenester", "MNOK", sumc("rev_oth"), FMT_MNOK3)
        row("g_var", "Variable kostnader", "MNOK", sumc("var"), FMT_MNOK3)
        row("g_lonn", "Lønn klinikker (inkl. tillegg ledende sykepleier)", "MNOK",
            lambda c, p, i: "=" + "+".join(f"{c}{R[(cid, k_)]}" for cid in CLINICS for k_ in ("lonn", "lonn_lead")),
            FMT_MNOK3)
        row("g_lonn_lead", "  herav tillegg ledende sykepleier", "MNOK", sumc("lonn_lead"), FMT_MNOK3)
        row("g_perskost", "Andre personalkostnader klinikker", "MNOK", sumc("perskost"), FMT_MNOK3)
        row("g_rent", "Husleie", "MNOK", sumc("rent"), FMT_MNOK3)
        row("g_opex", "Annen klinikkdrift", "MNOK", sumc("opex"), FMT_MNOK3)
        row("g_compl", "Compliance-etablering", "MNOK", sumc("compl"), FMT_MNOK3)
        row("g_mkt", "Markedsføring klinikker", "MNOK", sumc("mkt"), FMT_MNOK3)
        row("g_kebitda", "Klinikk-EBITDA (sum klinikker)", "MNOK", sumc("ebitda"), FMT_MNOK3, bold=True)
        # HK
        hk0 = self.hk_rows[0]
        for j, hr in enumerate(self.hk_rows):
            row(f"hk_{j}", "HK FTE: " + HK[j][0], "FTE",
                lambda c, p, i, hr=hr: (f"=IF({c}$2>={q(S_INP)}!$D${hr},INDEX({q(S_INP)}!$E${hr}:${self.hk_cols['last']}${hr},"
                                        f"MATCH({c}$3,HK_Aar,0)),0)*{q(S_INP)}!${self.hk_cols['akt']}${hr}"),
                FMT_FTE, total=False)
        row("hk_lm", "HK FTE: landssjefer", "FTE", sumc("lm_fte"), FMT_FTE, total=False)
        row("hk_fte", "HK FTE totalt", "FTE",
            lambda c, p, i: f"=SUM({c}{R['hk_0']}:{c}{R['hk_lm']})", FMT_FTE, total=False, bold=True)
        row("hk_lonn", "HK lønn (ekskl. landssjefer)", "MNOK",
            lambda c, p, i: f"=-SUMPRODUCT({c}{R['hk_0']}:{c}{R['hk_' + str(len(HK) - 1)]},HK_Kost)*{c}{R['wage']}/12/KrPerMNOK",
            FMT_MNOK3)
        row("hk_lmcost", "HK landssjefer", "MNOK", sumc("lm_cost"), FMT_MNOK3)
        row("hk_drift", "HK annen drift", "MNOK",
            lambda c, p, i: f"=-{c}{R['hk_fte']}*inp_HKDrift/12*{c}{R['kpi']}", FMT_MNOK3)
        row("hk_brand", "Sentralt merkevarebudsjett", "MNOK",
            lambda c, p, i: f"=-{c}{R['brandflag']}*inp_MerkevarePst*{c}{R['g_rev']}", FMT_MNOK3)
        row("hk_tot", "Hovedkontor totalt", "MNOK",
            lambda c, p, i: f"={c}{R['hk_lonn']}+{c}{R['hk_lmcost']}+{c}{R['hk_drift']}+{c}{R['hk_brand']}",
            FMT_MNOK3, bold=True)
        for j, fr in enumerate(self.fou_rows):
            row(f"fou_{j}", "FoU: " + FOU[j][0], "MNOK",
                lambda c, p, i, fr=fr: (f"=-INDEX({q(S_INP)}!$E${fr}:${self.hk_cols['last']}${fr},MATCH({c}$3,FoU_Aar,0))/12"
                                        f"*{q(S_INP)}!${self.hk_cols['akt']}${fr}"), FMT_MNOK3)
        row("fou_tot", "FoU og regulatorisk totalt", "MNOK",
            lambda c, p, i: f"=SUM({c}{R['fou_0']}:{c}{R['fou_' + str(len(FOU) - 1)]})", FMT_MNOK3, bold=True)
        row("g_ebitda", "Konsern-EBITDA", "MNOK",
            lambda c, p, i: f"={c}{R['g_kebitda']}+{c}{R['hk_tot']}+{c}{R['fou_tot']}", FMT_MNOK3, bold=True)
        row("g_da", "Avskrivninger", "MNOK",
            lambda c, p, i: "=" + "+".join(f"{c}{R[(cid, k_)]}" for cid in CLINICS
                                           for k_ in ("da_omb", "da_utst", "da_app", "da_reinv")),
            FMT_MNOK3)
        row("g_ebit", "EBIT", "MNOK", lambda c, p, i: f"={c}{R['g_ebitda']}+{c}{R['g_da']}", FMT_MNOK3, bold=True)

        sec("Finansiering, renter og skatt (MNOK)")
        row("l_new", "Leasing: ny finansiering", "MNOK", sumc("lease_new"), FMT_MNOK3)
        row("l_pmt", "Leasing: terminbeløp", "MNOK",
            lambda c, p, i: f"=-SUMIFS(${MF}{R['l_new']}:${ML}{R['l_new']},${MF}$5:${ML}$5,\">=\"&({c}$5-inp_LeaseMnd),${MF}$5:${ML}$5,\"<=\"&({c}$5-1))*inp_LeaseFaktor",
            FMT_MNOK3)
        row("l_int", "Leasing: renter", "MNOK", lambda c, p, i: f"=-{p}{R['l_bal']}*inp_LeaseRente/12", FMT_MNOK3)
        row("l_princ", "Leasing: avdrag", "MNOK", lambda c, p, i: f"={c}{R['l_pmt']}-{c}{R['l_int']}", FMT_MNOK3)
        row("l_bal", "Leasing: saldo", "MNOK",
            lambda c, p, i: f"={p}{R['l_bal']}+{c}{R['l_new']}+{c}{R['l_princ']}", FMT_MNOK2, total=False)
        row("in_draw", "IN oppstartslån: utbetaling", "MNOK",
            lambda c, p, i: f"=IF(AND(YEAR({c}$2)=YEAR(inp_INDato),MONTH({c}$2)=MONTH(inp_INDato)),inp_INBelop,0)",
            FMT_MNOK3)
        row("in_int", "IN oppstartslån: renter", "MNOK",
            lambda c, p, i: f"=-{p}{R['in_bal']}*IF({c}$2>=EDATE(inp_INDato,inp_INRentefri),inp_INRente/12,0)",
            FMT_MNOK3)
        row("in_rep", "IN oppstartslån: avdrag", "MNOK",
            lambda c, p, i: f"=-IF(AND({c}$2>=EDATE(inp_INDato,inp_INAvdragsfri),{c}$2<EDATE(inp_INDato,inp_INLopetid)),inp_INBelop/(inp_INLopetid-inp_INAvdragsfri),0)",
            FMT_MNOK3)
        row("in_bal", "IN oppstartslån: saldo", "MNOK",
            lambda c, p, i: f"={p}{R['in_bal']}+{c}{R['in_draw']}+{c}{R['in_rep']}", FMT_MNOK2, total=False)
        row("vd_int", "Venturelån: renter", "MNOK", lambda c, p, i: f"=-{p}{R['vd_bal']}*inp_VDRente/12", FMT_MNOK3)
        row("sb_int", "Standby-fasilitet: renter", "MNOK", lambda c, p, i: f"=-{p}{R['sb_bal']}*inp_SBRente/12",
            FMT_MNOK3)
        row("int_inc", "Renteinntekter bankinnskudd", "MNOK",
            lambda c, p, i: f"=MAX(0,{p}{R['cash']})*inp_Innskuddsrente/12", FMT_MNOK3)
        row("fin", "Netto finansposter", "MNOK",
            lambda c, p, i: f"={c}{R['l_int']}+{c}{R['in_int']}+{c}{R['vd_int']}+{c}{R['sb_int']}+{c}{R['int_inc']}",
            FMT_MNOK3)
        row("ebt", "Resultat før skatt", "MNOK", lambda c, p, i: f"={c}{R['g_ebit']}+{c}{R['fin']}", FMT_MNOK3,
            bold=True)
        row("cumebt", "Akkumulert resultat før skatt", "MNOK",
            lambda c, p, i: f"={p}{R['cumebt']}+{c}{R['ebt']}", FMT_MNOK2, total=False)
        row("taxcum", "Akkumulert betalbar skatt", "MNOK",
            lambda c, p, i: f"=MAX({p}{R['taxcum']},inp_Skatt*MAX(0,{c}{R['cumebt']}))", FMT_MNOK2, total=False)
        row("tax", "Skatt (22 % når underskudd er brukt opp)", "MNOK",
            lambda c, p, i: f"=-({c}{R['taxcum']}-{p}{R['taxcum']})", FMT_MNOK3)
        row("sf", "SkatteFUNN (utbetaling)", "MNOK",
            lambda c, p, i: f"=IF(AND({c}$3>=inp_SFFraAar,{c}$4=inp_SFMnd),inp_SFBelop,0)", FMT_MNOK3)
        row("net", "Årsresultat", "MNOK", lambda c, p, i: f"={c}{R['ebt']}+{c}{R['tax']}+{c}{R['sf']}", FMT_MNOK3,
            bold=True)

        sec("Kontantstrøm (MNOK)")
        row("cf_ebitda", "Konsern-EBITDA", "MNOK", lambda c, p, i: f"={c}{R['g_ebitda']}", FMT_MNOK3)
        row("cf_tax", "Skatt og SkatteFUNN", "MNOK", lambda c, p, i: f"={c}{R['tax']}+{c}{R['sf']}", FMT_MNOK3)
        row("cf_capex", "Capex", "MNOK",
            lambda c, p, i: "=" + "+".join(f"{c}{R[(cid, k_)]}" for cid in CLINICS
                                           for k_ in ("cx_omb", "cx_utst", "cx_app", "cx_ext", "cx_reinv")),
            FMT_MNOK3)
        row("cf_capex_reinv", "  herav reinvestering utstyr (etter 5 år)", "MNOK", sumc("cx_reinv"), FMT_MNOK3)
        row("cf_gar", "Bankgarantier (bundne midler)", "MNOK", sumc("garanti"), FMT_MNOK3)
        row("cf_pre", "Kontantstrøm før finansiering", "MNOK",
            lambda c, p, i: f"={c}{R['cf_ebitda']}+{c}{R['cf_tax']}+{c}{R['cf_capex']}+{c}{R['cf_gar']}", FMT_MNOK3,
            bold=True)
        row("cumpre", "Akkumulert kontantstrøm før finansiering", "MNOK",
            lambda c, p, i: f"={p}{R['cumpre']}+{c}{R['cf_pre']}", FMT_MNOK2, total=False)
        for key, lab, dn, bn in [("eq_bro", "Bro (konvertibel)", "inp_BroDato", "inp_BroBelop"),
                                 ("eq_s1", "Seed transje 1", "inp_Seed1Dato", "inp_Seed1Belop"),
                                 ("eq_s2", "Seed transje 2", "inp_Seed2Dato", "inp_Seed2Belop"),
                                 ("eq_a", "Series A", "inp_ADato", "inp_ABelop"),
                                 ("eq_b", "Series B", "inp_BDato", "inp_BBelop")]:
            row(key, "Egenkapital: " + lab, "MNOK",
                lambda c, p, i, dn=dn, bn=bn: f"=IF(AND(YEAR({c}$2)=YEAR({dn}),MONTH({c}$2)=MONTH({dn})),{bn},0)",
                FMT_MNOK3)
        row("eq_tot", "Egenkapital totalt", "MNOK", lambda c, p, i: f"=SUM({c}{R['eq_bro']}:{c}{R['eq_b']})",
            FMT_MNOK3, bold=True)
        row("cf_in", "IN oppstartslån (utbetaling og avdrag)", "MNOK",
            lambda c, p, i: f"={c}{R['in_draw']}+{c}{R['in_rep']}", FMT_MNOK3)
        row("cf_lease", "Leasing (ny finansiering og avdrag)", "MNOK",
            lambda c, p, i: f"={c}{R['l_new']}+{c}{R['l_princ']}", FMT_MNOK3)
        row("cf_int", "Renter netto", "MNOK", lambda c, p, i: f"={c}{R['fin']}", FMT_MNOK3)
        row("cash_pre", "Kontanter før venturelån", "MNOK",
            lambda c, p, i: f"={p}{R['cash']}+{c}{R['cf_pre']}+{c}{R['eq_tot']}+{c}{R['cf_in']}+{c}{R['cf_lease']}+{c}{R['cf_int']}",
            FMT_MNOK2, total=False)
        row("vd_draw", "Venturelån: trekk ved behov", "MNOK",
            lambda c, p, i: f"=IF({c}$2>=inp_VDFra,MIN(inp_VDRamme-{p}{R['vd_bal']},MAX(0,inp_VDBuffer-{c}{R['cash_pre']})),0)",
            FMT_MNOK3)
        row("vd_bal", "Venturelån: saldo", "MNOK", lambda c, p, i: f"={p}{R['vd_bal']}+{c}{R['vd_draw']}",
            FMT_MNOK2, total=False)
        row("sb_draw", "Standby-fasilitet: trekk som siste skanse", "MNOK",
            lambda c, p, i: f"=IF({c}$2>=inp_SBFra,MIN(inp_SBRamme-{p}{R['sb_bal']},MAX(0,inp_SBBuffer-({c}{R['cash_pre']}+{c}{R['vd_draw']}))),0)",
            FMT_MNOK3)
        row("sb_bal", "Standby-fasilitet: saldo", "MNOK", lambda c, p, i: f"={p}{R['sb_bal']}+{c}{R['sb_draw']}",
            FMT_MNOK2, total=False)
        row("cf_net", "Netto kontantstrøm", "MNOK",
            lambda c, p, i: f"={c}{R['cf_pre']}+{c}{R['eq_tot']}+{c}{R['cf_in']}+{c}{R['cf_lease']}+{c}{R['cf_int']}+{c}{R['vd_draw']}+{c}{R['sb_draw']}",
            FMT_MNOK3, bold=True)
        row("cash_open", "Kontanter inngående", "MNOK", lambda c, p, i: f"={p}{R['cash']}", FMT_MNOK2, total=False)
        row("cash", "Kontanter utgående", "MNOK", lambda c, p, i: f"={c}{R['cash_open']}+{c}{R['cf_net']}",
            FMT_MNOK2, total=False, bold=True)
        row("cash_a1", "Kontanter ved forsinket Series A (alt. 1)", "MNOK",
            lambda c, p, i: f"={c}{R['cash']}-IF(AND({c}$2>=inp_ADato,{c}$2<EDATE(inp_ADato,Sens_ADelay1)),inp_ABelop,0)",
            FMT_MNOK2, total=False)
        row("cash_a2", "Kontanter ved forsinket Series A (alt. 2)", "MNOK",
            lambda c, p, i: f"={c}{R['cash']}-IF(AND({c}$2>=inp_ADato,{c}$2<EDATE(inp_ADato,Sens_ADelay2)),inp_ABelop,0)",
            FMT_MNOK2, total=False)
        row("burn6", "Snitt kontantstrøm før finansiering siste 6 mnd", "MNOK/mnd",
            lambda c, p, i: f"=AVERAGE({MC[max(0, i - 5)]}{R['cf_pre']}:{c}{R['cf_pre']})", FMT_MNOK2, total=False)
        row("runway", "Kontanter i måneder brenning (kontanter / snitt brenning siste 6 mnd)", "mnd",
            lambda c, p, i: f"=IF({c}{R['burn6']}<0,{c}{R['cash']}/-{c}{R['burn6']},99)", "0.0", total=False)

        sec("Kontroller og balanse (MNOK)")
        row("chk_cash", "Kontroll: kontanter = sum av alle kontantstrømmer (skal være 0)", "MNOK",
            lambda c, p, i: (f"={c}{R['cash']}-(SUM(${MF}{R['cf_ebitda']}:{c}{R['cf_ebitda']})+SUM(${MF}{R['cf_tax']}:{c}{R['cf_tax']})"
                             f"+SUM(${MF}{R['cf_capex']}:{c}{R['cf_capex']})+SUM(${MF}{R['cf_gar']}:{c}{R['cf_gar']})"
                             f"+SUM(${MF}{R['eq_tot']}:{c}{R['eq_tot']})+SUM(${MF}{R['cf_in']}:{c}{R['cf_in']})"
                             f"+SUM(${MF}{R['cf_lease']}:{c}{R['cf_lease']})+SUM(${MF}{R['cf_int']}:{c}{R['cf_int']})"
                             f"+SUM(${MF}{R['vd_draw']}:{c}{R['vd_draw']})+SUM(${MF}{R['sb_draw']}:{c}{R['sb_draw']}))"),
            FMT_MNOK3, total=False)
        row("bs_ppe", "Varige driftsmidler netto", "MNOK",
            lambda c, p, i: f"={p}{R['bs_ppe']}-{c}{R['cf_capex']}+{c}{R['g_da']}", FMT_MNOK2, total=False)
        row("bs_dep", "Bundne midler (bankgarantier)", "MNOK",
            lambda c, p, i: f"={p}{R['bs_dep']}-{c}{R['cf_gar']}", FMT_MNOK2, total=False)
        row("bs_eq", "Egenkapital (innskutt + akkumulert resultat)", "MNOK",
            lambda c, p, i: f"={p}{R['bs_eq']}+{c}{R['eq_tot']}+{c}{R['net']}", FMT_MNOK2, total=False)
        row("bs_chk", "Kontroll: eiendeler - gjeld - egenkapital (skal være 0)", "MNOK",
            lambda c, p, i: f"={c}{R['cash']}+{c}{R['bs_ppe']}+{c}{R['bs_dep']}-{c}{R['l_bal']}-{c}{R['in_bal']}-{c}{R['vd_bal']}-{c}{R['sb_bal']}-{c}{R['bs_eq']}",
            FMT_MNOK3, total=False)
        row("g_fte", "FTE totalt (klinikker + HK)", "FTE",
            lambda c, p, i: f"={c}{R['g_fte_kl']}+{c}{R['hk_fte']}", FMT_FTE, total=False, bold=True)
        row("cum_eq", "Akkumulert egenkapital hentet", "MNOK",
            lambda c, p, i: f"={p}{R['cum_eq']}+{c}{R['eq_tot']}", FMT_MNOK2, total=False)
        row("cum_cap", "Akkumulert kapital (EK + lån + leasing trukket)", "MNOK",
            lambda c, p, i: f"={p}{R['cum_cap']}+{c}{R['eq_tot']}+{c}{R['in_draw']}+{c}{R['l_new']}+{c}{R['vd_draw']}+{c}{R['sb_draw']}",
            FMT_MNOK2, total=False)

        # ---- Allokér rader og skriv ----
        r = 7
        alloc = []
        for s in specs:
            if s[0] == "#":
                alloc.append((s, r))
                r += 1
                continue
            R[s[0]] = r
            alloc.append((s, r))
            r += 1
        self.m_last_row = r - 1
        # tidsrader
        put(ws, 2, 1, "Måned", font=F_BOLD)
        put(ws, 3, 1, "År", font=F_BOLD)
        put(ws, 4, 1, "Måned nr.", font=F_BOLD)
        put(ws, 5, 1, "Indeks", font=F_BOLD)
        put(ws, 6, 1, "Rad / post", font=F_HEAD, fill=FILL_HEAD)
        put(ws, 6, 2, "Enhet", font=F_HEAD, fill=FILL_HEAD)
        put(ws, 6, 3, "Klinikk", font=F_HEAD, fill=FILL_HEAD)
        put(ws, 6, 4, "", fill=FILL_HEAD)
        put(ws, 6, M_SUM, f"Sum {Y0}-{str(Y1)[2:]}", font=F_HEAD, fill=FILL_HEAD)
        put(ws, 2, 4, "Før start", font=F_NOTE)
        for i, c in enumerate(MC):
            col = M_FIRST + i
            put(ws, 2, col, "=inp_Start" if i == 0 else f"=EDATE({MC[i - 1]}2,1)", font=F_CALC_B, fmt="mmm yy",
                align=Alignment(horizontal="center"))
            put(ws, 3, col, f"=YEAR({c}$2)", fmt=FMT_YEAR, align=Alignment(horizontal="center"))
            put(ws, 4, col, f"=MONTH({c}$2)", fmt="0", align=Alignment(horizontal="center"))
            put(ws, 5, col, f"=(YEAR({c}$2)-YEAR(inp_Start))*12+MONTH({c}$2)-MONTH(inp_Start)+1", fmt="0",
                align=Alignment(horizontal="center"))
            put(ws, 6, col, f"={c}2", font=F_HEAD, fill=FILL_HEAD, fmt="mmm yy", align=Alignment(horizontal="center"))
        grp_start = None
        for s, rr in alloc:
            if s[0] == "#":
                section(ws, rr, s[1], M_SUM)
                continue
            key, label, unit, fn, fmt, note, total, bold = s
            put(ws, rr, 1, label, font=F_BOLD if bold else F_TXT)
            put(ws, rr, 2, unit, font=F_NOTE)
            if isinstance(key, tuple):
                put(ws, rr, 3, key[0], font=F_NOTE)
            for i, c in enumerate(MC):
                p = CL(M_FIRST + i - 1)
                v = fn(c, p, i)
                if v is not None:
                    put(ws, rr, M_FIRST + i, v, font=F_CALC_B if bold else F_CALC, fmt=fmt)
            if total:
                put(ws, rr, M_SUM, f"=SUM({MF}{rr}:{ML}{rr})", font=F_CALC_B, fmt=fmt, fill=FILL_TOT)
            if bold:
                for cc in range(1, M_SUM + 1):
                    ws.cell(rr, cc).fill = FILL_TOT if cc != M_SUM else FILL_TOT
        # Grupper klinikkblokker
        for cid in CLINICS:
            r1 = R[(cid, "akt")]
            r2 = R[(cid, "capchk")]
            ws.row_dimensions.group(r1, r2, outline_level=1, hidden=False)
        ws.column_dimensions["A"].width = 52
        ws.column_dimensions["B"].width = 10
        ws.column_dimensions["C"].width = 7
        ws.column_dimensions["D"].width = 6
        for c in MC:
            ws.column_dimensions[c].width = 9.5
        ws.column_dimensions[CL(M_SUM - 1)].width = 2
        ws.column_dimensions[CL(M_SUM)].width = 12
        ws.freeze_panes = ws.cell(7, M_FIRST)
        # navn for nøkkelrader
        add_name(wb, "M_Dato", f"{q(S_M)}!${MF}$2:${ML}$2")
        add_name(wb, "M_Aar", f"{q(S_M)}!${MF}$3:${ML}$3")
        add_name(wb, "M_Mnd", f"{q(S_M)}!${MF}$4:${ML}$4")
        add_name(wb, "M_Kontant", f"{q(S_M)}!${MF}${R['cash']}:${ML}${R['cash']}")
        add_name(wb, "M_FFin", f"{q(S_M)}!${MF}${R['cf_pre']}:${ML}${R['cf_pre']}")
        add_name(wb, "M_EBITDA", f"{q(S_M)}!${MF}${R['g_ebitda']}:${ML}${R['g_ebitda']}")
        add_name(wb, "M_AkkFFin", f"{q(S_M)}!${MF}${R['cumpre']}:${ML}${R['cumpre']}")

    def mref(self, key, abs_=True):
        r = self.mrow[key]
        return f"{q(S_M)}!${MF}${r}:${ML}${r}"

    # ---------------- Klinikker: portsjekk ----------------
    def build_gates(self):
        """Porttabell etter BESLUTNINGER v1.3 §3, §8 og §9. Portene måles på beslutningsdatoen. Tabellen er
        informativ: datoene styrer tidsplanen i Base og Oppside, og Nedside er portstyrt ved konstruksjon."""
        ws = self.ws[S_KL]
        wb = self.wb
        r = self.kl_gate_start
        ncol = 3 + len(CLINICS) + 1
        section(ws, r, "Portsjekk (BESLUTNINGER v1.3 §3, §8 og §9) - måles på beslutningsdatoen; informativ for aktivt "
                       "scenario", ncol)
        r += 1
        put(ws, r, 1, "Utnyttelse = målraden før sesong i Månedlig («Utnyttelse (mål, andel av teoretisk)»), som er "
                      "lineær opptrapping per driftsmåned (BESLUTNINGER v1.3 §4). Pop-up-belegg = samme rad for pop-up i "
                      "aktive måneder. Datoene i tabellen er beslutningsdatoene i BESLUTNINGER v1.3 og flyttes ikke med "
                      "scenarioet. Portene styrer ikke modellen: datoene styrer Base og Oppside, og Nedside er portstyrt "
                      "ved konstruksjon (bare Oslo Majorstuen, innsideforlengelse i stedet for Series A, ingen Series B).",
            font=F_NOTE, align=Alignment(wrap_text=True, vertical="top"))
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=ncol)
        ws.row_dimensions[r].height = 40
        r += 1
        header_row(ws, r, ["Port / modellert del", "Beslutnings-dato", "Måling fra", "Måling til", "Modellverdi",
                           "Krav", "Status", "", "", "", "", "Operasjonelle deler (ikke modellert) / kilde"])
        r += 1
        M = self.mref
        st_rows = self.st_rows

        def util_avg(cid):
            return (f"=IFERROR(AVERAGEIFS({M((cid, 'util'))},M_Dato,\">=\"&$C{{r}},M_Dato,\"<=\"&$D{{r}}),0)")

        def ebitda_m(cid):
            return f"=SUMIFS({M((cid, 'ebitda'))},M_Dato,$C{{r}})"

        def popup_city(city):
            idx = [i for i, (by, _, _) in enumerate(STINTS) if by == city]
            num = "+".join(f"SUMIFS({M(('POP', 'util'))},M_Dato,\">=\"&{q(S_KL)}!$F${st_rows[i]},M_Dato,"
                           f"\"<\"&MIN({q(S_KL)}!$G${st_rows[i]},$B{{g}}))" for i in idx)
            den = "+".join(f"COUNTIFS(M_Dato,\">=\"&{q(S_KL)}!$F${st_rows[i]},M_Dato,"
                           f"\"<\"&MIN({q(S_KL)}!$G${st_rows[i]},$B{{g}}))" for i in idx)
            return f"=IFERROR(({num})/({den}),0)"

        # (navn, beslutningsdato, operasjonelle deler, [(label, fra, til, formel, krav, op, fmt)])
        gates = [
            ("Prisport før prislås (§3)", D(2027, 6, 1),
             "Operasjonell – ikke modellert: betalingsvilje-studie (n ≈ 1 000) og A/B-test 3 990 / 4 490 / 4 990; "
             "konvertering 4 490 ≥ 80 % av 3 990, ellers 3 990 kr (Nedside)", []),
            ("Prissteg 4 990 kr fra 1.1.2029 (§3)", D(2028, 11, 1),
             "Operasjonell – ikke modellert: konvertering i 4 990-armen ≥ 85 % av 4 490-armen (2027-testen); NPS ≥ 70",
             [("Oslo utnyttelse ≥ 60 %, snitt okt.-nov. 2028", D(2028, 10, 1), D(2028, 11, 1), util_avg("OSL1"),
               0.60, ">=", FMT_PCT)]),
            ("Pop-up-krets 2028 H2 (§8)", D(2028, 6, 1),
             "Operasjonell – ikke modellert: ≥ 1 500 på venteliste i Bergen",
             [("Oslo utnyttelse ≥ 45 %, snitt apr.-juni 2028", D(2028, 4, 1), D(2028, 6, 1), util_avg("OSL1"),
               0.45, ">=", FMT_PCT)]),
            ("Oslo Vika (§8, leien signeres)", D(2028, 8, 1),
             "Operasjonell – ikke modellert: ≥ 5 signerte B2B-avtaler; leien signeres med forbehold om Series A",
             [("Oslo utnyttelse ≥ 55 %, aug. 2028", D(2028, 8, 1), D(2028, 8, 1), util_avg("OSL1"), 0.55, ">=",
               FMT_PCT)]),
            ("Bergen fast (§8)", D(2029, 3, 1),
             "Operasjonell – ikke modellert: ventelisteforhold ≥ 3:1",
             [("Pop-up Bergen belegg ≥ 65 % (opphold før beslutningsdato)", "pop-up", None, popup_city("Bergen"),
               0.65, ">=", FMT_PCT)]),
            ("København (§8)", D(2029, 9, 1),
             "Operasjonell – ikke modellert: Series B-prosess startet; bindende momsafgørelse (prisen holdes også ved "
             "25 % moms); lokal pristest i København: konverteringen på DKK 4 250 ≥ 80 % av konverteringen på "
             "DKK 3 750 (§8 og §12 #26)",
             [("Oslo utnyttelse ≥ 80 %, sep. 2029 (beslutningsmåneden; §8 angir ikke snittperiode)",
               D(2029, 9, 1), D(2029, 9, 1), util_avg("OSL1"), 0.80, ">=", FMT_PCT),
              ("Vika utnyttelse ≥ 35 %, sep. 2029 (beslutningsmåneden)", D(2029, 9, 1), D(2029, 9, 1),
               util_avg("OSL2"), 0.35, ">=", FMT_PCT)]),
            ("Helsinki (§8)", D(2030, 3, 1),
             "Operasjonell – ikke modellert: lisens fra LVV/Valvira og pilotavtale med forsikringsselskap; lokal "
             "pristest i Helsingfors: konverteringen på EUR 399 ≥ 80 % av konverteringen på EUR 349 (§8 og §12 #26)",
             []),
            ("Trondheim fast (§8)", D(2030, 6, 1), "",
             [("Pop-up Trondheim belegg ≥ 65 % (opphold før beslutningsdato)", "pop-up", None,
               popup_city("Trondheim"), 0.65, ">=", FMT_PCT)]),
            ("Stavanger fast (§8, leien signeres)", D(2030, 12, 1),
             "Begge deler er modellert (BESLUTNINGER v1.3 §8 og §12 #14)",
             [("Pop-up Stavanger belegg ≥ 65 % (opphold før beslutningsdato)", "pop-up", None,
               popup_city("Stavanger"), 0.65, ">=", FMT_PCT),
              ("Series B lukket innen beslutningsdatoen (1 = ja)", None, None,
               "=IF(AND(inp_BBelop>0,inp_BDato<=$B{g}),1,0)", 1, ">=", FMT_FLAG)]),
            ("Series A, term sheet okt. 2028 (§9)", D(2028, 10, 1),
             "Operasjonell – ikke modellert: NPS ≥ 70; ≥ 40 % av de første kundene har forhåndsbetalt medlemskap "
             "eller ny time; ≥ 10 B2B-avtaler",
             [("Oslo utnyttelse ≥ 60 %, snitt sep.-okt. 2028", D(2028, 9, 1), D(2028, 10, 1), util_avg("OSL1"),
               0.60, ">=", FMT_PCT),
              ("Oslo klinikk-EBITDA ≥ -0,1 MNOK, sep. 2028", D(2028, 9, 1), D(2028, 9, 1), ebitda_m("OSL1"), -0.1,
               ">=", FMT_MNOK3),
              ("Oslo klinikk-EBITDA ≥ -0,1 MNOK, okt. 2028", D(2028, 10, 1), D(2028, 10, 1), ebitda_m("OSL1"), -0.1,
               ">=", FMT_MNOK3),
              ("CAC ≤ 800 kr (input i modellen)", None, None, "=inp_CAC", 800, "<=", FMT_NOK)]),
            ("Series B, term sheet mars 2030 (§9)", D(2030, 3, 1),
             "Operasjonell – ikke modellert: Bergen åpnet på plan (følger av tidsplanen) og København-lokalet signert",
             [("Oslo klinikk-EBITDA > 0, feb. 2030", D(2030, 2, 1), D(2030, 2, 1), ebitda_m("OSL1"), 0, ">",
               FMT_MNOK3),
              ("Oslo klinikk-EBITDA > 0, mars 2030", D(2030, 3, 1), D(2030, 3, 1), ebitda_m("OSL1"), 0, ">",
               FMT_MNOK3),
              ("Vika klinikk-EBITDA > 0, feb. 2030", D(2030, 2, 1), D(2030, 2, 1), ebitda_m("OSL2"), 0, ">",
               FMT_MNOK3),
              ("Vika klinikk-EBITDA > 0, mars 2030", D(2030, 3, 1), D(2030, 3, 1), ebitda_m("OSL2"), 0, ">",
               FMT_MNOK3)]),
        ]
        self.gate_info = []
        metric_status_cells = []
        for gname, gdate, oper, metrics in gates:
            g = r
            put(ws, g, 1, gname, font=F_BOLD, fill=FILL_TOT)
            put(ws, g, 2, gdate, font=F_IN, fmt=FMT_DATE, fill=FILL_IN)
            for cc in range(3, 7):
                put(ws, g, cc, None, fill=FILL_TOT)
            put(ws, g, 12, oper or "-", font=F_NOTE)
            r += 1
            mrows = []
            for lab, d0, d1, frm, krav, op, fmt in metrics:
                put(ws, r, 1, "  " + lab, font=F_TXT)
                if isinstance(d0, dt.datetime):
                    put(ws, r, 3, d0, font=F_IN, fmt=FMT_DATE, fill=FILL_IN)
                    put(ws, r, 4, d1, font=F_IN, fmt=FMT_DATE, fill=FILL_IN)
                elif d0:
                    put(ws, r, 3, d0, font=F_NOTE)
                put(ws, r, 5, frm.replace("{r}", str(r)).replace("{g}", str(g)), font=F_CALC_B, fmt=fmt)
                put(ws, r, 6, krav, font=F_IN, fmt=fmt, fill=FILL_IN)
                put(ws, r, 7, f'=IF(E{r}{op}F{r},"OK","IKKE OK")', font=F_CALC_B)
                mrows.append(r)
                metric_status_cells.append(f"G{r}")
                r += 1
            if mrows:
                put(ws, g, 7, f'=IF(COUNTIF(G{mrows[0]}:G{mrows[-1]},"IKKE OK")=0,"OK","IKKE OK")', font=F_CALC_B,
                    fill=FILL_TOT)
            else:
                put(ws, g, 7, "ikke modellert", font=F_NOTE, fill=FILL_TOT)
            self.gate_info.append((gname, gdate, g, mrows, [m[0] for m in metrics], [m[4] for m in metrics]))
        r += 1
        put(ws, r, 1, "Antall modellerte deler som ikke er oppfylt (aktivt scenario)", font=F_BOLD)
        put(ws, r, 5, "=" + "+".join(f'IF({c}="IKKE OK",1,0)' for c in metric_status_cells), font=F_CALC_B,
            fmt=FMT_INT)
        add_name(wb, "PORT_IkkeOK", f"{q(S_KL)}!$E${r}")
        self.gate_fail_row = r
        self.gate_rows = (self.kl_gate_start + 3, r)

        # Tilbakebetaling per klinikk: BESLUTNINGER v1.3 §8 og §12 #18. To regler: (a) enkel tilbakebetaling =
        # capex effektivt / klinikk-EBITDA i driftsår 3 (driftsmåned 25-36) <= 36 mnd, og (b) akkumulert
        # tilbakebetaling fra åpning (akk. klinikk-EBITDA inkl. kostnader før åpning minus capex >= 0) <= 60 mnd.
        # Styringsregel, ikke en port. Samme definisjoner brukes i Oslo_enhet.
        r += 2
        section(ws, r, "Tilbakebetaling per klinikk (BESLUTNINGER v1.3 §8 og §12 #18) - (a) enkel: capex effektivt / "
                       "klinikk-EBITDA i driftsår 3 (driftsmåned 25-36), mål ≤ 36 mnd; (b) akkumulert: første måned "
                       "fra åpning der akkumulert klinikk-EBITDA fra jan. 2027 (inkl. kostnader før åpning) minus "
                       "capex ≥ 0, mål ≤ 60 mnd; uten 60 mnd innen des. 2033 brukes det lineære anslaget i kolonne M "
                       "(§8). Styringsregel for faste klinikker, ikke en port. Gjelder ikke pop-up-kretsen", ncol + 2)
        r += 1
        put(ws, r, 1, "Metode: Er driftsår 3 ikke fullt innen des. " + str(Y1) + ", annualiseres de tilgjengelige "
                      "månedene fra driftsmåned 25 (sum x 12 / antall måneder); uten slike måneder står «for tidlig». "
                      "Driftsmånedene telles fra åpning (pop-up: fra første opphold, også måneder uten opphold). "
                      "Reinvesteringen etter 5 år er ikke med: den kjøpes i driftsmåned 61, etter 60-månedersgrensen. "
                      "Er klinikken ikke tilbakebetalt innen des. " + str(Y1) + " og har den ikke hatt 60 måneder, "
                      "vurderes regel (b) på modellens lineære anslag i kolonne M (BESLUTNINGER v1.3 §8): «OK (anslag N "
                      "mnd)» eller «IKKE OK (anslag N mnd)»; antall måneder i modellen står i merknaden. Anslaget er "
                      "gjenstående underskudd des. " + str(Y1) + " delt på klinikk-EBITDA i " + str(Y1) + " per måned, "
                      "rundet opp, uten reinvestering og uten videre vekst. Pop-up-kretsen er et test- og "
                      "anskaffelsesverktøy (§8 og §12 #27): regelen gjelder ikke, og den telles ikke.",
            font=F_NOTE, align=Alignment(wrap_text=True, vertical="top"))
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=ncol + 2)
        ws.row_dimensions[r].height = 64
        r += 1
        header_row(ws, r, ["Klinikk", "Åpning", "Capex effektivt (MNOK)", "Driftsår 3: mnd i modellen (av 12)",
                           "Klinikk-EBITDA driftsår 3 (MNOK/år)", "(a) Enkel tilbakebetaling (mnd)",
                           "(a) Mot mål ≤ 36 mnd", f"Mnd fra åpning til des. {Y1}",
                           f"Akk. EBITDA minus capex des. {Y1} (MNOK)", "(b) Akkumulert tilbakebetaling (mnd fra åpning)",
                           "(b) Tilbakebetalt i måned", "(b) Mot mål ≤ 60 mnd (anslag når < 60 mnd i modellen)",
                           f"(b) Lineært anslag ved EBITDA-nivå {Y1} (mnd fra åpning)", "Merknad"])
        r += 1
        self.pb_rows = {}
        lo = "(inp_PBDriftsaar-1)*12+1"
        hi = "inp_PBDriftsaar*12"
        last = "INDEX(M_Dato,1,COLUMNS(M_Dato))"
        for cid in CLINICS:
            cum = M((cid, "cumcf"))
            dm = M((cid, "dm"))
            eb = M((cid, "ebitda"))
            incl = self.K(cid, "incl")
            put(ws, r, 1, f"={self.K(cid, 'navn')}", font=F_TXT)
            put(ws, r, 2, f"={self.K(cid, 'open')}", fmt=FMT_DATE)
            put(ws, r, 3, f"={self.K(cid, 'capex')}", fmt=FMT_MNOK2)
            put(ws, r, 4, f'=COUNTIFS({dm},">="&{lo},{dm},"<="&{hi})', fmt=FMT_INT)
            # Klinikk som ikke er med i aktivt scenario (incl = 0): «ikke med», som i kolonne F og J, ikke «for tidlig»
            put(ws, r, 5, f'=IF({incl}=0,"ikke med",IF(D{r}=0,"for tidlig",'
                          f'SUMIFS({eb},{dm},">="&{lo},{dm},"<="&{hi})*12/D{r}))',
                fmt=FMT_MNOK2)
            put(ws, r, 6, f'=IF({incl}=0,"ikke med",IF(D{r}=0,"for tidlig",IF(E{r}>0,C{r}/(E{r}/12),'
                          f'"ingen (EBITDA ≤ 0)")))', font=F_CALC_B, fmt="0.0")
            popup = self.K(cid, "popup")
            irr = '"ikke relevant (test- og anskaffelsesverktøy)"'
            put(ws, r, 7, f'=IF({incl}=0,"-",IF({popup}=1,{irr},IF(ISNUMBER(F{r}),'
                          f'IF(F{r}<=inp_PBEnkelMaal,"OK","IKKE OK"),IF(D{r}=0,"for tidlig","IKKE OK"))))',
                font=F_CALC_B)
            put(ws, r, 8, f"=IF({incl}=0,0,MAX(0,(YEAR({last})-YEAR(B{r}))*12+MONTH({last})-MONTH(B{r})+1))",
                fmt=FMT_INT)
            put(ws, r, 9, f"=INDEX({cum},1,COLUMNS(M_Dato))", fmt=FMT_MNOK2)
            first = f'_xlfn.MINIFS(M_Dato,{cum},">=0",M_Dato,">="&B{r})'
            put(ws, r, 10, f'=IF({incl}=0,"ikke med",IF(COUNTIFS({cum},">=0",M_Dato,">="&B{r})=0,'
                           f'"ikke innen des. {Y1}",(YEAR({first})-YEAR(B{r}))*12+MONTH({first})-MONTH(B{r})+1))',
                font=F_CALC_B, fmt="0")
            put(ws, r, 11, f'=IF(ISNUMBER(J{r}),EDATE(B{r},J{r}-1),"-")', fmt=FMT_DATE)
            # BESLUTNINGER v1.3 §8: uten 60 mnd innen des. 2033 vurderes (b) på modellens lineære anslag (kolonne M)
            put(ws, r, 12, f'=IF({incl}=0,"-",IF({popup}=1,{irr},IF(ISNUMBER(J{r}),'
                           f'IF(J{r}<=inp_PBAkkMaal,"OK","IKKE OK"),IF(H{r}>=inp_PBAkkMaal,"IKKE OK",'
                           f'IF(ISNUMBER(M{r}),IF(M{r}<=inp_PBAkkMaal,"OK (anslag "&M{r}&" mnd)",'
                           f'"IKKE OK (anslag "&M{r}&" mnd)"),"IKKE OK (ingen anslag)")))))',
                font=F_CALC_B)
            e12 = f"SUMIFS({eb},M_Aar,{Y1})"
            put(ws, r, 13, f'=IF({incl}=0,"-",IF(ISNUMBER(J{r}),J{r},IF({e12}<=0,"ingen (EBITDA ≤ 0)",'
                           f'H{r}+ROUNDUP(-I{r}/({e12}/12),0))))', fmt="0")
            dyn = f'IF(AND(D{r}>0,D{r}<12),"Driftsår 3 annualisert fra "&D{r}&" mnd","")'
            dyn2 = (f'IF(AND({incl}=1,{popup}=0,NOT(ISNUMBER(J{r})),H{r}<inp_PBAkkMaal),"(b) vurdert på anslag: "'
                    f'&H{r}&" av "&inp_PBAkkMaal&" mnd i modellen","")')
            fast = {"OSL1": "Capex inkl. suite nr. 5 (Base og Oppside); samme tall som Oslo_enhet. ",
                    "POP": "Test- og kundeanskaffelsesverktøy, ikke en klinikk: tilbakebetalingsregelen gjelder ikke "
                           "og pop-up telles ikke (BESLUTNINGER v1.3 §8 og §12 #27). Tak −1,5 MNOK klinikk-EBITDA per "
                           "år: se Kontroller. ",
                    }.get(cid, "")
            if cid == "CPH":
                # capex inkl. moms med én desimal og komma, uavhengig av språkinnstilling (følger variantene)
                t10 = f'ROUND(({self.K(cid, "omb_in")}+{self.K(cid, "utst_in")})*10,0)'
                fast_x = (f'"Capex etter fradrag for inngående moms ("&INT({t10}/10)&","&MOD({t10},10)'
                          f'&" MNOK inkl. moms). "')
            else:
                fast_x = f'"{fast}"'
            put(ws, r, 14, f'=IF(({fast_x}&{dyn}&{dyn2})="","-",{fast_x}&{dyn}&IF(AND({dyn}<>"",{dyn2}<>""),"; ","")'
                           f'&{dyn2})', font=F_NOTE)
            self.pb_rows[cid] = r
            r += 1
        fx = [self.pb_rows[c] for c in FIXED]
        put(ws, r, 1, "Faste klinikker (ekskl. pop-up) med OK i aktivt scenario: inkludert / (a) / (b) (b: faktisk "
                      "eller på anslag)", font=F_BOLD)
        put(ws, r, 3, "=" + "+".join(self.K(c, "incl") for c in FIXED), font=F_CALC_B, fmt=FMT_INT)
        put(ws, r, 7, "=" + "+".join(f'IF(G{x}="OK",1,0)' for x in fx), font=F_CALC_B, fmt=FMT_INT)
        put(ws, r, 12, "=" + "+".join(f'IF(LEFT(L{x},2)="OK",1,0)' for x in fx), font=F_CALC_B, fmt=FMT_INT)
        add_name(wb, "PB_Inkl", f"{q(S_KL)}!$C${r}")
        add_name(wb, "PB_AOK", f"{q(S_KL)}!$G${r}")
        add_name(wb, "PB_BOK", f"{q(S_KL)}!$L${r}")
        r += 1
        put(ws, r, 1, "Faste klinikker som oppfyller begge reglene (a) og (b)", font=F_BOLD)
        put(ws, r, 3, "=" + "+".join(f'IF(AND(G{x}="OK",LEFT(L{x},2)="OK"),1,0)' for x in fx), font=F_CALC_B,
            fmt=FMT_INT)
        put(ws, r, 14, "BESLUTNINGER v1.3 §8: en by som ikke kan nå begge i modellen, tas ikke inn i Base. Uten 60 mnd "
                       "innen des. 2033 gjelder det lineære anslaget for (b). Pop-up-kretsen er utenfor regelen og "
                       "telles ikke", font=F_NOTE)
        add_name(wb, "PB_Begge", f"{q(S_KL)}!$C${r}")
        self.pb_sum_rows = (r - 1, r)
        ws.column_dimensions[CL(ncol + 1)].width = 16
        ws.column_dimensions[CL(ncol + 2)].width = 60

    # ---------------- Årlig ----------------
    def build_aarlig(self):
        ws = self.ws[S_A]
        R = self.mrow
        A = self.arow
        put(ws, 1, 1, f"Årlig sammendrag {Y0}-{Y1} (summert fra Månedlig med SUMIFS; MNOK der ikke annet er angitt)",
            font=F_TITLE)
        put(ws, 2, 1, "Aktivt scenario:", font=F_BOLD)
        put(ws, 2, 2, "=Scenario", font=F_CALC_B)
        cY1 = CL(2 + NY)       # siste årskolonne (I)
        cTot = 3 + NY          # sumkolonne (J)
        cNote = cTot + 1       # merknad (K)
        self.a_cols = dict(last=cY1, tot=cTot)
        header_row(ws, 3, ["Post", "Enhet"] + [str(y) for y in YEARS] + [f"Sum {Y0}-{str(Y1)[2:]}", "Merknad"])
        for j, y in enumerate(YEARS):
            put(ws, 3, 3 + j, y, font=F_HEAD, fill=FILL_HEAD, fmt=FMT_YEAR, align=Alignment(horizontal="center"))
        lines = []

        def sec(t):
            lines.append(("#", t))

        def s(key, label, unit, mkey, fmt, total=True, bold=False, note=""):
            lines.append((key, label, unit, ("sum", mkey), fmt, total, bold, note))

        def e(key, label, unit, mkey, fmt, bold=False, note=""):
            lines.append((key, label, unit, ("eoy", mkey), fmt, False, bold, note))

        def f(key, label, unit, tmpl, fmt, total=False, bold=False, note=""):
            lines.append((key, label, unit, ("f", tmpl), fmt, total, bold, note))

        sec("Nøkkeltall")
        e("open", "Faste klinikker i drift ved årsslutt", "antall", "g_open", FMT_INT, bold=True)
        s("popm", "Pop-up: aktive måneder", "mnd", "g_popakt", FMT_INT)
        s("tot", "Målinger totalt", "målinger", "g_tot", FMT_INT, bold=True)
        s("new", "  herav nye kunder (inkl. pilot)", "målinger", "g_new", FMT_INT)
        s("rep", "  herav gjentak (medlem)", "målinger", "g_rep", FMT_INT)
        s("pilot", "  herav pilot", "målinger", "g_pilot", FMT_INT)
        s("cap", "Teoretisk kapasitet i aktive klinikker", "målinger", "g_capakt", FMT_INT)
        f("util", "Utnyttelse (ekskl. pilot)", "%", "=IFERROR(({c}{A[tot]}-{c}{A[pilot]})/{c}{A[cap]},0)", FMT_PCT)
        f("rps", "Omsetning per måling", "kr", "=IFERROR({c}{A[rev]}*KrPerMNOK/{c}{A[tot]},0)", FMT_NOK)
        f("repsh", "Andel gjentak av målinger", "%", "=IFERROR({c}{A[rep]}/{c}{A[tot]},0)", FMT_PCT)
        e("fte_kl", "FTE klinikker ved årsslutt", "FTE", "g_fte_kl", FMT_FTE)
        e("fte_hk", "FTE hovedkontor ved årsslutt", "FTE", "hk_fte", FMT_FTE)
        e("fte", "FTE totalt ved årsslutt", "FTE", "g_fte", FMT_FTE, bold=True)

        sec("Resultat")
        s("rev", "Omsetning", "MNOK", "g_rev", FMT_MNOK, bold=True)
        s("rev_scan", "  målinger", "MNOK", "g_rev_scan", FMT_MNOK)
        s("rev_oth", "  følgetjenester", "MNOK", "g_rev_oth", FMT_MNOK)
        s("var", "Variable kostnader", "MNOK", "g_var", FMT_MNOK)
        f("db", "Dekningsbidrag", "MNOK", "={c}{A[rev]}+{c}{A[var]}", FMT_MNOK, total=True)
        s("lonn", "Lønn klinikker (inkl. tillegg ledende sykepleier)", "MNOK", "g_lonn", FMT_MNOK)
        s("lonn_lead", "  herav tillegg ledende sykepleier", "MNOK", "g_lonn_lead", FMT_MNOK2)
        s("perskost", "Andre personalkostnader", "MNOK", "g_perskost", FMT_MNOK)
        s("rent", "Husleie", "MNOK", "g_rent", FMT_MNOK)
        s("opex", "Annen klinikkdrift", "MNOK", "g_opex", FMT_MNOK)
        s("compl", "Compliance-etablering", "MNOK", "g_compl", FMT_MNOK)
        s("mkt", "Markedsføring klinikker", "MNOK", "g_mkt", FMT_MNOK)
        s("kebitda", "Klinikk-EBITDA", "MNOK", "g_kebitda", FMT_MNOK, bold=True)
        f("kmargin", "Klinikk-EBITDA-margin", "%", "=IFERROR({c}{A[kebitda]}/{c}{A[rev]},0)", FMT_PCT)
        s("hk", "Hovedkontor (lønn, landssjefer, drift, merkevare)", "MNOK", "hk_tot", FMT_MNOK)
        s("fou", "FoU og regulatorisk program", "MNOK", "fou_tot", FMT_MNOK)
        f("hkfou", "HK + FoU", "MNOK", "={c}{A[hk]}+{c}{A[fou]}", FMT_MNOK, total=True)
        s("ebitda", "Konsern-EBITDA", "MNOK", "g_ebitda", FMT_MNOK, bold=True)
        f("gmargin", "Konsern-EBITDA-margin", "%", "=IFERROR({c}{A[ebitda]}/{c}{A[rev]},0)", FMT_PCT)
        s("da", "Avskrivninger", "MNOK", "g_da", FMT_MNOK)
        s("ebit", "EBIT", "MNOK", "g_ebit", FMT_MNOK)
        s("fin", "Netto finansposter", "MNOK", "fin", FMT_MNOK)
        s("tax", "Skatt", "MNOK", "tax", FMT_MNOK)
        s("sf", "SkatteFUNN", "MNOK", "sf", FMT_MNOK)
        s("net", "Årsresultat", "MNOK", "net", FMT_MNOK, bold=True)

        sec("Kontantstrøm")
        s("cf_ebitda", "Konsern-EBITDA", "MNOK", "cf_ebitda", FMT_MNOK)
        s("cf_tax", "Skatt og SkatteFUNN", "MNOK", "cf_tax", FMT_MNOK)
        s("capex", "Capex", "MNOK", "cf_capex", FMT_MNOK)
        s("capex_reinv", "  herav reinvestering utstyr (etter 5 år)", "MNOK", "cf_capex_reinv", FMT_MNOK)
        s("gar", "Bankgarantier", "MNOK", "cf_gar", FMT_MNOK)
        s("cf_pre", "Kontantstrøm før finansiering", "MNOK", "cf_pre", FMT_MNOK, bold=True)
        s("eq", "Egenkapital hentet", "MNOK", "eq_tot", FMT_MNOK)
        s("cf_in", "IN oppstartslån", "MNOK", "cf_in", FMT_MNOK)
        s("cf_lease", "Leasing netto", "MNOK", "cf_lease", FMT_MNOK)
        s("vd", "Venturelån trukket", "MNOK", "vd_draw", FMT_MNOK)
        s("sb", "Standby-fasilitet trukket", "MNOK", "sb_draw", FMT_MNOK)
        s("cf_int", "Renter netto", "MNOK", "cf_int", FMT_MNOK)
        s("cf_net", "Netto kontantstrøm", "MNOK", "cf_net", FMT_MNOK, bold=True)
        e("cash", "Kontanter ved årsslutt", "MNOK", "cash", FMT_MNOK, bold=True)
        f("cashmin", "Laveste kontantbeholdning i året", "MNOK", f"=_xlfn.MINIFS(M_Kontant,M_Aar,{{c}}$3)", FMT_MNOK)
        e("cumeq", "Akkumulert egenkapital hentet", "MNOK", "cum_eq", FMT_MNOK)
        e("cumcap", "Akkumulert kapital (EK + lån + leasing)", "MNOK", "cum_cap", FMT_MNOK)
        e("lbal", "Gjeld: leasing ved årsslutt", "MNOK", "l_bal", FMT_MNOK)
        e("inbal", "Gjeld: IN-lån ved årsslutt", "MNOK", "in_bal", FMT_MNOK)
        e("vdbal", "Gjeld: venturelån ved årsslutt", "MNOK", "vd_bal", FMT_MNOK)
        e("sbbal", "Gjeld: standby-fasilitet ved årsslutt", "MNOK", "sb_bal", FMT_MNOK)

        sec("Klinikk-EBITDA per klinikk (MNOK)")
        for cid in CLINICS:
            s(f"keb_{cid}", cid, "MNOK", (cid, "ebitda"), FMT_MNOK)
        sec("Målinger per klinikk")
        for cid in CLINICS:
            s(f"tot_{cid}", cid, "målinger", (cid, "tot"), FMT_INT)
        sec("Omsetning per klinikk (MNOK)")
        for cid in CLINICS:
            s(f"rev_{cid}", cid, "MNOK", (cid, "rev"), FMT_MNOK)
        sec(f"Kontroll mot Månedlig (sum {Y0}-{str(Y1)[2:]} skal være 0)")
        f("chk_rev", "Omsetning: Årlig - Månedlig", "MNOK",
          "", FMT_MNOK3)
        f("chk_ebitda", "Konsern-EBITDA: Årlig - Månedlig", "MNOK", "", FMT_MNOK3)
        f("chk_cf", "Netto kontantstrøm: Årlig - Månedlig", "MNOK", "", FMT_MNOK3)
        f("chk_tot", "Målinger: Årlig - Månedlig", "målinger", "", FMT_INT)

        r = 4
        for ln in lines:
            if ln[0] == "#":
                r += 0
            if ln[0] != "#":
                A[ln[0]] = r
            r += 1
        r = 4
        for ln in lines:
            if ln[0] == "#":
                section(ws, r, ln[1], cNote)
                r += 1
                continue
            key, label, unit, (kind, ref), fmt, total, bold, note = ln
            put(ws, r, 1, label, font=F_BOLD if bold else F_TXT)
            put(ws, r, 2, unit, font=F_NOTE)
            for j in range(NY):
                c = CL(3 + j)
                if kind == "sum":
                    v = f"=SUMIFS({self.mref(ref)},M_Aar,{c}$3)"
                elif kind == "eoy":
                    v = f"=SUMIFS({self.mref(ref)},M_Aar,{c}$3,M_Mnd,12)"
                else:
                    if key.startswith("chk_"):
                        mk = {"chk_rev": ("rev", "g_rev"), "chk_ebitda": ("ebitda", "g_ebitda"),
                              "chk_cf": ("cf_net", "cf_net"), "chk_tot": ("tot", "g_tot")}[key]
                        if j == 0:
                            v = f"=SUM(C{A[mk[0]]}:{cY1}{A[mk[0]]})-{q(S_M)}!{CL(M_SUM)}{R[mk[1]]}"
                        else:
                            v = None
                    else:
                        v = ref.replace("{c}", c)
                        while "{A[" in v:
                            i0 = v.index("{A[")
                            j0 = v.index("]}", i0)
                            v = v[:i0] + str(A[v[i0 + 3:j0]]) + v[j0 + 2:]
                if v is not None:
                    put(ws, r, 3 + j, v, font=F_CALC_B if bold else F_CALC, fmt=fmt)
            if total:
                put(ws, r, cTot, f"=SUM(C{r}:{cY1}{r})", font=F_CALC_B, fmt=fmt, fill=FILL_TOT)
            if note:
                put(ws, r, cNote, note, font=F_NOTE)
            if bold:
                for cc in range(1, cTot):
                    ws.cell(r, cc).fill = FILL_TOT
            r += 1
        ws.column_dimensions["A"].width = 52
        ws.column_dimensions["B"].width = 10
        for j in range(NY):
            ws.column_dimensions[CL(3 + j)].width = 12
        ws.column_dimensions[CL(cTot)].width = 13
        ws.column_dimensions[CL(cNote)].width = 40
        add_name(self.wb, "A_Aar", f"{q(S_A)}!$C$3:${cY1}$3")
        add_name(self.wb, "A_EBITDA", f"{q(S_A)}!$C${A['ebitda']}:${cY1}${A['ebitda']}")
        add_name(self.wb, "A_KEBITDA", f"{q(S_A)}!$C${A['kebitda']}:${cY1}${A['kebitda']}")
        ws.freeze_panes = "C4"

    def aref(self, key, year):
        return f"{q(S_A)}!${CL(3 + YEARS.index(year))}${self.arow[key]}"

    # ---------------- Oslo_enhet ----------------
    def build_oslo(self):
        ws = self.ws[S_OE]
        wb = self.wb
        O = self.oe
        K = lambda key: self.K("OSL1", key)
        put(ws, 1, 1, "Oslo Majorstuen - enhetsøkonomi ved moden drift (steady state, formelbasert)", font=F_TITLE)
        put(ws, 2, 1, "Ett år i driftsår 3+ (85 % av teoretisk kapasitet i Base) i valgt analyseårs pris- og "
                      "lønnsnivå. Bemanning per rolle = maks(minimum, behov). Kostnader negative.", font=F_SUB)
        r = 4
        rows = []

        def line(key, label, unit, frm, fmt, inp=False, bold=False, note=""):
            rows.append((key, label, unit, frm, fmt, inp, bold, note))

        def sec(t):
            rows.append(("#", t))

        M = self.mref
        sec("A. Forutsetninger for moden drift")
        line("aar", "Analyseår (pris-, lønns- og kostnadsnivå)", "år", 2030, FMT_YEAR, inp=True,
             note=f"Velg 2029-{Y1}. 2030 = Oslos driftsår 3")
        line("suiter", "Målesuiter i enhetsanalysen", "suiter", 4, FMT_INT, inp=True,
             note="BESLUTNINGER v1.3 §4 (Oslo-standard 4 suiter). Modellen har suite nr. 5 fra sep. 2029 i Base og Oppside")
        line("cap", "Teoretisk kapasitet (45-min slot)", "målinger/år", "={suiter}*inp_KapPerSuite", FMT_INT)
        line("util", "Utnyttelse moden drift", "%", "=inp_Ramp3", FMT_PCT,
             note="BESLUTNINGER v1.3 §4 (85 % fra driftsmåned 24)")
        line("seas", "Sesongjustering årssnitt (juli 0,7)", "faktor", "=(12-1+inp_JuliFaktor)/12", FMT_X3)
        line("S", "Målinger per år", "målinger", "={cap}*{util}*{seas}", FMT_INT, bold=True)
        line("repsh", "Andel gjentak (Oslo i analyseåret, fra modellen)", "%",
             f"=IFERROR(SUMIFS({M(('OSL1', 'rep'))},M_Aar,{{aar}})/SUMIFS({M(('OSL1', 'tot'))},M_Aar,{{aar}}),0)",
             FMT_PCT)
        line("newsh", "Andel nye betalende", "%", "=1-{repsh}", FMT_PCT)
        line("plev", "Prisnivå", "indeks",
             "=IF({aar}<inp_PrisjustFraAar,1,IF(inp_NyListe2029>0,inp_NyListe2029/inp_Listepris,1+inp_Prisvekst)*(1+inp_Prisvekst)^({aar}-inp_PrisjustFraAar))",
             FMT_X3, note="Base: prissteg til 4 990 kr 1.1.2029 (BESLUTNINGER v1.3 §3), deretter KPI")
        line("plev29", "Prisnivå 2029 (første år etter prissteget)", "indeks",
             "=IF(inp_NyListe2029>0,inp_NyListe2029/inp_Listepris,1+inp_Prisvekst)", FMT_X3,
             note="Brukes i sensitivitetene for listepris 2029")
        line("liste29", "Listepris 2029 i aktivt scenario", "kr", "=inp_Listepris*{plev29}", FMT_NOK)
        line("wlev", "Lønnsnivå", "indeks", "=(1+inp_Lonnsvekst)^({aar}-inp_Basisaar)", FMT_X3)
        line("klev", "KPI-nivå", "indeks", "=(1+inp_KPI)^({aar}-inp_Basisaar)", FMT_X3)
        line("rlev", "Husleienivå", "indeks", "=(1+inp_KPIHusleie)^({aar}-inp_Basisaar)", FMT_X3)
        line("b2bsh", "Andel B2B av nye i analyseåret", "%",
             "=IF({aar}<=inp_B2BLavTilAar,inp_B2BLav,inp_B2BHoy)", FMT_PCT)
        sec("B. Per måling (NOK)")
        line("pnew", "Snittpris ny betalende kunde (miks)", "kr",
             "=((1-{b2bsh}-inp_AndelSammen-inp_AndelForsikring)*inp_Listepris+inp_AndelSammen*inp_SammenPris/inp_SammenPers+{b2bsh}*inp_B2BPris+inp_AndelForsikring*inp_ForsikringPris)*{plev}",
             FMT_NOK)
        line("pmem", "Medlemspris (gjentak)", "kr", "=inp_Medlemspris*{plev}", FMT_NOK)
        line("preal", "Realisert snittpris per måling", "kr", "={newsh}*{pnew}+{repsh}*{pmem}", FMT_NOK, bold=True)
        line("folg", "Følgetjenester netto etter 40 % varekost", "kr", "=inp_FolgPris*{plev}*(1-inp_FolgCOGS)", FMT_NOK)
        line("var", "Variabel kostnad", "kr", f"=-{K('varkost')}*{{klev}}", FMT_NOK)
        line("db", "Dekningsbidrag", "kr", "={preal}+{folg}+{var}", FMT_NOK, bold=True)
        line("cac", "CAC per måling (andel nye x CAC)", "kr", "=-{newsh}*inp_CAC*{klev}", FMT_NOK)
        line("dbc", "Bidrag etter CAC", "kr", "={db}+{cac}", FMT_NOK, bold=True)
        line("staffps", "Klinikklønn per måling (roller)", "kr", "={staff}*KrPerMNOK/{S}", FMT_NOK)
        line("leadps", "Tillegg ledende sykepleier per måling", "kr", "={lead}*KrPerMNOK/{S}", FMT_NOK,
             note="BESLUTNINGER v1.3 §4 og §12 #29")
        line("rentps", "Husleie per måling", "kr", "={rent}*KrPerMNOK/{S}", FMT_NOK)
        line("opexps", "Annen drift per måling", "kr", "={opex}*KrPerMNOK/{S}", FMT_NOK)
        line("ebps", "Klinikk-EBITDA per måling", "kr", "={ebitda}*KrPerMNOK/{S}", FMT_NOK, bold=True)
        sec("C. Bemanning ved moden drift")
        for rk, lab in [("Lege", "lege"), ("Spl", "sykepleier"), ("Bio", "bioingeniør/helsesekretær"),
                        ("Vert", "vert"), ("Sjef", "klinikksjef")]:
            line(f"k_{rk}", f"FTE-behov per måling: {lab}", "FTE/måling",
                 f"=Rolle_{rk}_MinPer*(1+Rolle_{rk}_Tap)/60/inp_ProdTimer", "0.000000")
            line(f"m_{rk}", f"Minimum FTE: {lab}", "FTE", f"={K('min_' + rk)}", FMT_FTE)
            line(f"c_{rk}", f"Kostnad per FTE i analyseåret: {lab}", "kr",
                 f"=Rolle_{rk}_Kost*{{wlev}}*{K('wageidx')}*(1+inp_Vikar)", FMT_NOK)
            line(f"f_{rk}", f"FTE ved moden drift: {lab}", "FTE", f"=MAX({{m_{rk}}},{{S}}*{{k_{rk}}})", FMT_FTE)
        line("fte", "FTE klinikk totalt", "FTE", "={f_Lege}+{f_Spl}+{f_Bio}+{f_Vert}+{f_Sjef}", FMT_FTE, bold=True)
        sec("D. Årsresultat ved moden drift (MNOK)")
        line("rev", "Omsetning (målinger + følgetjenester)", "MNOK",
             "={S}*({preal}+inp_FolgPris*{plev})/KrPerMNOK", FMT_MNOK2)
        line("varm", "Variable kostnader inkl. varekost følgetjenester", "MNOK",
             "={S}*({var}-inp_FolgPris*{plev}*inp_FolgCOGS)/KrPerMNOK", FMT_MNOK2)
        line("cacm", "Markedsføring (CAC)", "MNOK", "={S}*{cac}/KrPerMNOK", FMT_MNOK2)
        line("staff", "Klinikklønn", "MNOK",
             "=-({f_Lege}*{c_Lege}+{f_Spl}*{c_Spl}+{f_Bio}*{c_Bio}+{f_Vert}*{c_Vert}+{f_Sjef}*{c_Sjef})/KrPerMNOK",
             FMT_MNOK2)
        line("lead", "Tillegg ledende sykepleier (70 k x sosiale x lønnsnivå x lønnsindeks)", "MNOK",
             f"=-{K('n_lead')}*inp_LedSplTillegg*inp_Sosfaktor*{{wlev}}*{K('wageidx')}/KrPerMNOK", FMT_MNOK2,
             note="BESLUTNINGER v1.3 §4 og §12 #29: ledende sykepleier 790 k mot 720 k (ett tillegg per klinikk)")
        line("kurs", "Kurs (leger)", "MNOK", "=-{f_Lege}*inp_KursPerLege*{klev}/KrPerMNOK", FMT_MNOK2)
        line("rent", "Husleie inkl. mva-effekt", "MNOK", f"=-{K('leie')}*{{rlev}}", FMT_MNOK2)
        line("opex", "Annen klinikkdrift", "MNOK",
             f"=-(inp_Service*{{suiter}}/inp_RefSuiter+inp_Drift*{K('areal')}/inp_RefAreal+inp_ComplLop)*{K('innkjop')}*{{klev}}",
             FMT_MNOK2)
        line("ebitda", "Klinikk-EBITDA moden drift", "MNOK",
             "={rev}+{varm}+{cacm}+{staff}+{lead}+{kurs}+{rent}+{opex}", FMT_MNOK2, bold=True)
        line("margin", "Klinikk-EBITDA-margin", "%", "=IFERROR({ebitda}/{rev},0)", FMT_PCT)
        line("model", "Kontroll: Oslo klinikk-EBITDA i analyseåret fra Månedlig", "MNOK",
             f"=SUMIFS({M(('OSL1', 'ebitda'))},M_Aar,{{aar}})", FMT_MNOK2,
             note="Avviker fordi modellen har suite nr. 5 fra sep. 2029 (Base), månedlig bemanning og faktisk miks")
        sec("E. Tilbakebetaling (BESLUTNINGER v1.3 §8 og §12 #18)")
        line("capex", "Capex Oslo i enhetsanalysen (ombygging + utstyr + app, 4 suiter, ekskl. garanti)", "MNOK",
             f"={K('omb')}+{K('utst')}+{K('app')}", FMT_MNOK2)
        line("pb_simple", "Enkel tilbakebetaling, enhetsanalysen (capex / moden EBITDA over, 4 suiter)", "mnd",
             '=IF({ebitda}>0,{capex}/({ebitda}/12),"Ingen (EBITDA ≤ 0)")', "0.0",
             note="Steady state i analyseåret. Viser enhetsøkonomien; regel (a) under bruker modellens driftsår 3")
        line("pb_simple_ok", "Enhetsanalysen mot mål ≤ 36 mnd", "",
             '=IF(ISNUMBER({pb_simple}),IF({pb_simple}<=inp_PBEnkelMaal,"OK","IKKE OK"),"IKKE OK")', None)
        pbr = self.pb_rows["OSL1"]
        kl = q(S_KL)
        line("capex_m", "Capex effektivt i modellen (inkl. suite nr. 5 i Base og Oppside)", "MNOK",
             f"={K('capex')}", FMT_MNOK2, note="Samme capex som tabellen for tilbakebetaling per klinikk i Klinikker")
        line("da3_ebitda", "Klinikk-EBITDA i driftsår 3 i modellen (driftsmåned 25-36)", "MNOK",
             f"={kl}!$E${pbr}", FMT_MNOK2, note="Oslo: nov. 2029 - okt. 2030 i Base og Oppside (inkl. suite nr. 5)")
        line("pb_da3", "(a) Enkel tilbakebetaling: capex effektivt / klinikk-EBITDA i driftsår 3", "mnd",
             f"={kl}!$F${pbr}", "0.0", note="BESLUTNINGER v1.3 §8: ≤ 36 mnd")
        line("pb_da3_ok", "(a) Mot mål ≤ 36 mnd", "", f"={kl}!$G${pbr}", None)
        line("pb_model", "(b) Akkumulert tilbakebetaling fra åpning (akk. klinikk-EBITDA minus capex ≥ 0)", "mnd",
             f"={kl}!$J${pbr}", "0",
             note="Første måned fra åpning (åpningsmåneden = 1) med akkumulert klinikk-EBITDA minus capex ≥ 0. "
                  "Inkluderer kostnader før åpning, oppstartsår og suite nr. 5. BESLUTNINGER v1.3 §8: ≤ 60 mnd")
        line("pb_month", "(b) Tilbakebetalt i måned", "dato", f"={kl}!$K${pbr}", FMT_DATE)
        line("pb_model_ok", "(b) Mot mål ≤ 60 mnd", "", f"={kl}!$L${pbr}", None)

        # allokér
        for ln in rows:
            if ln[0] != "#":
                O[ln[0]] = r
            r += 1
        r = 4
        header_row(ws, 3, ["Post", "Enhet", "Verdi", "Merknad"])

        def sub(frm):
            out = frm
            for kk, rr in sorted(O.items(), key=lambda x: -len(x[0])):
                out = out.replace("{" + kk + "}", f"$C${rr}")
            return out

        for ln in rows:
            if ln[0] == "#":
                section(ws, r, ln[1], 4)
                r += 1
                continue
            key, label, unit, frm, fmt, inp, bold, note = ln
            put(ws, r, 1, label, font=F_BOLD if bold else F_TXT)
            put(ws, r, 2, unit, font=F_NOTE)
            if inp:
                put(ws, r, 3, frm, font=F_IN, fmt=fmt, fill=FILL_IN)
            else:
                put(ws, r, 3, sub(frm) if isinstance(frm, str) else frm, font=F_CALC_B if bold else F_CALC, fmt=fmt)
            if note:
                put(ws, r, 4, note, font=F_NOTE)
            r += 1
        for kk, rr in O.items():
            add_name(wb, f"OE_{kk}", f"{q(S_OE)}!$C${rr}")

        # F. Utnyttelsestabell
        r += 1
        section(ws, r, "F. Klinikk-EBITDA ved ulik utnyttelse (moden drift, analyseåret)", 8)
        r += 1
        header_row(ws, r, ["Post", "Enhet", "60 %", "70 %", "80 %", "90 %", "Base (moden)", ""])
        self.oe_util_hdr = r
        utils = [0.6, 0.7, 0.8, 0.9, "=OE_util"]
        r += 1
        put(ws, r, 1, "Utnyttelse (andel av teoretisk)", font=F_TXT)
        for j, u in enumerate(utils):
            put(ws, r, 3 + j, u, font=F_IN if not isinstance(u, str) else F_CALC, fmt=FMT_PCT,
                fill=FILL_IN if not isinstance(u, str) else None)
        ur = r
        r += 1
        S_expr = lambda col: f"OE_cap*{col}{ur}*OE_seas"
        put(ws, r, 1, "Målinger per år", font=F_TXT)
        put(ws, r, 2, "målinger", font=F_NOTE)
        for j in range(5):
            col = CL(3 + j)
            put(ws, r, 3 + j, "=" + S_expr(col), fmt=FMT_INT)
        sr = r
        r += 1
        put(ws, r, 1, "Klinikk-EBITDA", font=F_BOLD)
        put(ws, r, 2, "MNOK", font=F_NOTE)
        for j in range(5):
            col = CL(3 + j)
            put(ws, r, 3 + j, "=" + self.ebitda_expr(f"{col}{sr}"), font=F_CALC_B, fmt=FMT_MNOK2)
        er = r
        r += 1
        put(ws, r, 1, "Klinikk-EBITDA-margin", font=F_TXT)
        for j in range(5):
            col = CL(3 + j)
            put(ws, r, 3 + j, f"=IFERROR({col}{er}/({col}{sr}*(OE_preal+inp_FolgPris*OE_plev)/KrPerMNOK),0)",
                fmt=FMT_PCT)
        r += 1
        put(ws, r, 1, "FTE klinikk", font=F_TXT)
        for j in range(5):
            col = CL(3 + j)
            S = f"{col}{sr}"
            put(ws, r, 3 + j, "=" + "+".join(f"MAX(OE_m_{rk},{S}*OE_k_{rk})" for rk in ["Lege", "Spl", "Bio", "Vert", "Sjef"]),
                fmt=FMT_FTE)
        r += 1
        put(ws, r, 1, "Klinikk-EBITDA med én suite ekstra (suite nr. 5) ved samme utnyttelse", font=F_TXT)
        put(ws, r, 2, "MNOK", font=F_NOTE)
        for j in range(5):
            col = CL(3 + j)
            S5 = f"((OE_suiter+1)*inp_KapPerSuite*{col}{ur}*OE_seas)"
            put(ws, r, 3 + j, "=" + self.ebitda_expr(S5) + "-inp_Service/inp_RefSuiter*OE_klev", fmt=FMT_MNOK2)
        add_name(wb, "OE_Suite5Base", f"{q(S_OE)}!$G${r}")
        self.oe_s5_row = r
        self.oe_util_rows = (ur, sr, er)
        r += 2

        # G. Break-even
        section(ws, r, "G. Break-even for klinikken (før HK) - interpolert i et rutenett av volum", 8)
        r += 1
        npts = 33
        header_row(ws, r, ["Punkt", "", "Målinger/år", "Klinikk-EBITDA (MNOK)", "", "", "", ""])
        r += 1
        g0 = r
        for i in range(npts):
            put(ws, r, 1, i, font=F_NOTE)
            put(ws, r, 3, f"=OE_cap*A{r}/MAX($A${g0}:$A${g0 + npts - 1})", fmt=FMT_INT)
            put(ws, r, 4, "=" + self.ebitda_expr(f"C{r}"), fmt=FMT_MNOK2)
            r += 1
        g1 = r - 1
        r += 1
        put(ws, r, 1, "Antall punkter med negativ EBITDA", font=F_TXT)
        put(ws, r, 3, f'=COUNTIF(D{g0}:D{g1},"<0")', fmt=FMT_INT)
        nr = r
        r += 1
        put(ws, r, 1, "Break-even målinger per år (klinikk-EBITDA = 0)", font=F_BOLD)
        put(ws, r, 3,
            f'=IF(C{nr}=0,0,IF(C{nr}>=ROWS(C{g0}:C{g1}),"Ikke innen kapasitet",INDEX(C{g0}:C{g1},C{nr})+(0-INDEX(D{g0}:D{g1},C{nr}))*(INDEX(C{g0}:C{g1},C{nr}+1)-INDEX(C{g0}:C{g1},C{nr}))/(INDEX(D{g0}:D{g1},C{nr}+1)-INDEX(D{g0}:D{g1},C{nr}))))',
            font=F_CALC_B, fmt=FMT_INT)
        add_name(wb, "OE_BreakEven", f"{q(S_OE)}!$C${r}")
        ber = r
        r += 1
        put(ws, r, 1, "Break-even som andel av teoretisk kapasitet", font=F_TXT)
        put(ws, r, 3, f"=IFERROR(C{ber}/OE_cap,0)", fmt=FMT_PCT)
        add_name(wb, "OE_BreakEvenPst", f"{q(S_OE)}!$C${r}")
        r += 1
        put(ws, r, 1, "Break-even per måned (snitt)", font=F_TXT)
        put(ws, r, 3, f"=IFERROR(C{ber}/12,0)", fmt=FMT_INT)
        ws.column_dimensions["A"].width = 64
        ws.column_dimensions["B"].width = 12
        for c in "CDEFG":
            ws.column_dimensions[c].width = 14
        ws.column_dimensions["D"].width = 22
        ws.freeze_panes = "C4"

    def ebitda_expr(self, S, pm="1", lab="inp_Lab", dmin="inp_Legeminutter", cac="inp_CAC"):
        """Klinikk-EBITDA (MNOK) for Oslo i moden drift ved S målinger/år. Brukes i utnyttelses-, break-even- og
        sensitivitetstabeller. pm = prismultiplikator, lab = labkost (kr), dmin = legeminutter, cac = CAC (kr)."""
        kL = f"{dmin}*(1+Rolle_Lege_Tap)/60/inp_ProdTimer"
        staff = (f"(MAX(OE_m_Lege,{S}*{kL})*(OE_c_Lege+inp_KursPerLege*OE_klev)"
                 f"+MAX(OE_m_Spl,{S}*OE_k_Spl)*OE_c_Spl+MAX(OE_m_Bio,{S}*OE_k_Bio)*OE_c_Bio"
                 f"+MAX(OE_m_Vert,{S}*OE_k_Vert)*OE_c_Vert+OE_m_Sjef*OE_c_Sjef)/KrPerMNOK")
        # pm skalerer både målingene og følgetjenestene, som i Månedlig (begge følger prisnivået)
        unit = (f"((OE_preal+OE_folg)*{pm}+OE_var+(inp_Lab-{lab})*OE_klev-OE_newsh*{cac}*OE_klev)/KrPerMNOK")
        # OE_lead = tillegg ledende sykepleier (fast kostnad, negativ; BESLUTNINGER v1.3 §4 og §12 #29)
        return f"{S}*{unit}-{staff}+OE_lead+OE_rent+OE_opex"

    # ---------------- Etablering_Oslo ----------------
    def build_etablering(self):
        ws = self.ws[S_ET]
        wb = self.wb
        M = self.mref
        put(ws, 1, 1, "Etableringsbudsjett Oslo Majorstuen - kontantbehov til åpning og til P90", font=F_TITLE)
        put(ws, 2, 1, "Summert fra Månedlig (SUMIFS). «Til åpning» = alle måneder før åpningsmåneden. "
                      "«Til P90» = til og med P90-måneden (feb. 2028). Utbetalinger negative.", font=F_SUB)
        put(ws, 4, 1, "Åpning Oslo (aktivt scenario)", font=F_BOLD)
        put(ws, 4, 3, f"={self.K('OSL1', 'open')}", font=F_CALC_B, fmt=FMT_DATEF)
        put(ws, 5, 1, "P90-måned", font=F_BOLD)
        put(ws, 5, 3, "=inp_P90", font=F_CALC_B, fmt=FMT_DATEF)
        header_row(ws, 7, ["Post", "Kilde i modellen", "Til åpning (MNOK)", "Til P90 (MNOK)",
                           "Referanse (MNOK)", "Referansekilde"])

        def til(rowkey, col):
            if col == "open":
                return f"SUMIFS({M(rowkey)},M_Dato,\"<\"&$C$4)"
            return f"SUMIFS({M(rowkey)},M_Dato,\"<=\"&$C$5)"

        lines = [
            ("Ombygging netto etter TI", [("OSL1", "cx_omb")], "Capex", -16.5, "BESLUTNINGER v1.3 §5"),
            ("Medisinsk utstyr og IT (4 suiter)", [("OSL1", "cx_utst")], "Capex", -7.4, "BESLUTNINGER v1.3 §5"),
            ("App og plattform (eksternt kjøp)", [("OSL1", "cx_app")], "Capex", -1.25, "BESLUTNINGER v1.3 §5"),
            ("Bankgaranti (6 mnd husleie, bundet)", [("OSL1", "garanti")], "Garanti", -1.2, "BESLUTNINGER v1.3 §8"),
            ("Lønn hovedkontor før åpning", ["hk_lonn", "hk_lmcost"], "HK", None, ""),
            ("Lønn klinikk før åpning (inkl. pilotmåneden og tillegg ledende sykepleier)",
             [("OSL1", "lonn"), ("OSL1", "lonn_lead")], "Klinikk", None, ""),
            ("  Sum lønn før åpning (HK + klinikk)", "SUMLONN", "", -12.1, "notat 08 §2.1 (jan.-okt.: 12,1)"),
            ("Andre personalkostnader (rekruttering, kurs)", [("OSL1", "perskost")], "Klinikk", -1.2,
             "notat 06 §10.5 (rekruttering 1,2)"),
            ("Markedsføring (venteliste, forhåndslansering, lansering)", [("OSL1", "mkt"), "hk_brand"], "Klinikk/HK",
             -2.8, "BESLUTNINGER v1.3 §7 (2,8 for hele 2027)"),
            ("Compliance-etablering (juridisk, DPIA, Normen, pen-test)", [("OSL1", "compl")], "Klinikk", -1.5,
             "notat 08 §2.1"),
            ("Husleie (etter 5 mnd leiefritt)", [("OSL1", "rent")], "Klinikk", None, ""),
            ("Annen klinikkdrift (service, renhold, compliance)", [("OSL1", "opex")], "Klinikk", None, ""),
            ("HK annen drift (revisjon, verktøy, juridisk, reiser)", ["hk_drift"], "HK", None, ""),
            ("FoU og regulatorisk program", ["fou_tot"], "FoU", None, ""),
            ("Omsetning (pilot og første driftsmåneder)", [("OSL1", "rev")], "Klinikk", 1.0,
             "BESLUTNINGER v1.3 §3 (400 x 2 490 kr)"),
            ("Variable kostnader", [("OSL1", "var")], "Klinikk", None, ""),
            ("Skatt og SkatteFUNN", ["cf_tax"], "Konsern", None, ""),
        ]
        r = 8
        first = r
        line_rows = []
        sumlonn_row = None
        lonn_rows = []
        for lab, keys, src, ref, refsrc in lines:
            put(ws, r, 1, lab, font=F_TXT if not lab.startswith("  ") else F_NOTE)
            put(ws, r, 2, src, font=F_NOTE)
            if keys == "SUMLONN":
                put(ws, r, 3, f"={'+'.join('C' + str(x) for x in lonn_rows)}", font=F_NOTE, fmt=FMT_MNOK2)
                put(ws, r, 4, f"={'+'.join('D' + str(x) for x in lonn_rows)}", font=F_NOTE, fmt=FMT_MNOK2)
                sumlonn_row = r
            else:
                for j, col in enumerate(["open", "p90"]):
                    put(ws, r, 3 + j, "=" + "+".join(til(k_, col) for k_ in keys), fmt=FMT_MNOK2)
                line_rows.append(r)
                if lab.startswith("Lønn"):
                    lonn_rows.append(r)
            if ref is not None:
                put(ws, r, 5, ref, font=F_IN, fmt=FMT_MNOK2, fill=FILL_IN)
                put(ws, r, 6, refsrc, font=F_NOTE)
            r += 1
        put(ws, r, 1, "A. Kontantbehov før finansiering (sum poster)", font=F_BOLD)
        for j in range(2):
            col = CL(3 + j)
            put(ws, r, 3 + j, "=" + "+".join(f"{col}{x}" for x in line_rows), font=F_CALC_B, fmt=FMT_MNOK2,
                fill=FILL_TOT)
        ra = r
        add_name(wb, "ET_BehovAapning", f"{q(S_ET)}!$C${ra}")
        add_name(wb, "ET_BehovP90", f"{q(S_ET)}!$D${ra}")
        r += 1
        put(ws, r, 1, "Kontroll: kumulativ kontantstrøm før finansiering fra Månedlig", font=F_NOTE)
        put(ws, r, 3, f"={til('cf_pre', 'open')}", fmt=FMT_MNOK2)
        put(ws, r, 4, f"={til('cf_pre', 'p90')}", fmt=FMT_MNOK2)
        put(ws, r, 5, f"=ROUND(C{r}-C{ra},6)+ROUND(D{r}-D{ra},6)", fmt=FMT_MNOK3)
        put(ws, r, 6, "Avvik (skal være 0)", font=F_NOTE)
        rchk = r
        self.et_chk = rchk
        r += 1
        put(ws, r, 1, "Leasing (ny finansiering minus avdrag) og renter", font=F_TXT)
        put(ws, r, 3, f"={til('cf_lease', 'open')}+{til('cf_int', 'open')}", fmt=FMT_MNOK2)
        put(ws, r, 4, f"={til('cf_lease', 'p90')}+{til('cf_int', 'p90')}", fmt=FMT_MNOK2)
        rl = r
        r += 1
        put(ws, r, 1, "B. Netto kontantbehov etter leasing (finansieres med egenkapital og lån)", font=F_BOLD)
        put(ws, r, 3, f"=C{ra}+C{rl}", font=F_CALC_B, fmt=FMT_MNOK2, fill=FILL_TOT)
        put(ws, r, 4, f"=D{ra}+D{rl}", font=F_CALC_B, fmt=FMT_MNOK2, fill=FILL_TOT)
        rb = r
        r += 2
        put(ws, r, 1, "Finansiering hentet i perioden (bro, seed, IN-lån)", font=F_TXT)
        put(ws, r, 3, f"={til('eq_tot', 'open')}+{til('in_draw', 'open')}", fmt=FMT_MNOK2)
        put(ws, r, 4, f"={til('eq_tot', 'p90')}+{til('in_draw', 'p90')}", fmt=FMT_MNOK2)
        rf = r
        r += 1
        put(ws, r, 1, "Kontantbeholdning ved periodens slutt (= finansiering + netto behov)", font=F_BOLD)
        put(ws, r, 3, f"=C{rf}+C{rb}", font=F_CALC_B, fmt=FMT_MNOK2)
        put(ws, r, 4, f"=D{rf}+D{rb}", font=F_CALC_B, fmt=FMT_MNOK2)
        rk = r
        r += 1
        put(ws, r, 1, "Kontroll mot Månedlig (kontanter siste måned i perioden)", font=F_NOTE)
        put(ws, r, 3, f"=INDEX(M_Kontant,1,MATCH(EDATE($C$4,-1),M_Dato,0))", fmt=FMT_MNOK2)
        put(ws, r, 4, f"=INDEX(M_Kontant,1,MATCH($C$5,M_Dato,0))", fmt=FMT_MNOK2)
        r += 2
        put(ws, r, 1, "Lesing: Kontantbehov A er det founder må finansiere før første krone fra driften. Referansen "
                      "(kolonne E) viser tallene i BESLUTNINGER og notat 08 for sammenligning.", font=F_NOTE)
        ws.column_dimensions["A"].width = 66
        ws.column_dimensions["B"].width = 14
        ws.column_dimensions["C"].width = 18
        ws.column_dimensions["D"].width = 18
        ws.column_dimensions["E"].width = 16
        ws.column_dimensions["F"].width = 40
        ws.freeze_panes = "A8"

    # ---------------- Kapital ----------------
    def build_kapital(self):
        ws = self.ws[S_KAP]
        wb = self.wb
        put(ws, 1, 1, "Kapital - runder, verdsettelse (indikativ) og eiertabell", font=F_TITLE)
        put(ws, 2, 1, "Beløp og datoer fra Forutsetninger §14 (BESLUTNINGER v1.3 §9). Pre-money er forutsetninger, ikke "
                      "avtalte vilkår. Broen konverterer i seed med rabatt.", font=F_SUB)
        header_row(ws, 4, ["Runde", "Dato", "Beløp (MNOK)", "Pre-money (MNOK)", "Post-money (MNOK)",
                           "Andel til nye investorer", "Kilde / grunnlag"])
        r = 5
        put(ws, r, 1, "Bro (konvertibel, konverterer i seed)", font=F_TXT)
        put(ws, r, 2, "=inp_BroDato", fmt=FMT_DATEF)
        put(ws, r, 3, "=inp_BroBelop", fmt=FMT_MNOK)
        put(ws, r, 7, "BESLUTNINGER v1.3 §9; rabatt inp_BroRabatt", font=F_NOTE)
        rb = r
        r += 1
        put(ws, r, 1, "Seed (transje 1 + 2)", font=F_TXT)
        put(ws, r, 2, "=inp_Seed1Dato", fmt=FMT_DATEF)
        put(ws, r, 3, "=inp_Seed1Belop+inp_Seed2Belop", fmt=FMT_MNOK)
        put(ws, r, 4, "=inp_SeedPre", fmt=FMT_MNOK)
        put(ws, r, 5, f"=D{r}+C{r}+C{rb}/(1-inp_BroRabatt)", fmt=FMT_MNOK)
        put(ws, r, 6, f"=(C{r}+C{rb}/(1-inp_BroRabatt))/E{r}", fmt=FMT_PCT)
        put(ws, r, 7, "BESLUTNINGER v1.3 §9 (45 + 36 = 81); post-money inkl. konvertert bro", font=F_NOTE)
        rs = r
        r += 1
        put(ws, r, 1, '=IF(ScenIdx=2,"Innsideforlengelse (erstatter Series A i Nedside)","Series A")', font=F_TXT)
        put(ws, r, 2, "=inp_ADato", fmt=FMT_DATEF)
        put(ws, r, 3, "=inp_ABelop", fmt=FMT_MNOK)
        put(ws, r, 4, "=inp_APre", fmt=FMT_MNOK)
        put(ws, r, 5, f"=D{r}+C{r}", fmt=FMT_MNOK)
        put(ws, r, 6, f"=C{r}/E{r}", fmt=FMT_PCT)
        put(ws, r, 7, "BESLUTNINGER v1.3 §9 (EUR 25 m, des. 2028). Nedside: 100 MNOK fra eksisterende investorer "
                      "juni 2029, pre-money 250", font=F_NOTE)
        ra = r
        r += 1
        put(ws, r, 1, "Series B", font=F_TXT)
        put(ws, r, 2, "=inp_BDato", fmt=FMT_DATEF)
        put(ws, r, 3, "=inp_BBelop", fmt=FMT_MNOK)
        put(ws, r, 4, "=inp_BPre", fmt=FMT_MNOK)
        put(ws, r, 5, f"=D{r}+C{r}", fmt=FMT_MNOK)
        put(ws, r, 6, f"=C{r}/E{r}", fmt=FMT_PCT)
        put(ws, r, 7, "BESLUTNINGER v1.3 §9 og §12 #16 (EUR 20 m ≈ 215 MNOK, mai 2030); pre-money 1 500 (§9 og "
                      "§12 #28). Nedside: ingen Series B", font=F_NOTE)
        rB = r
        r += 1
        put(ws, r, 1, "Sum egenkapital", font=F_BOLD)
        put(ws, r, 3, f"=SUM(C{rb}:C{rB})", font=F_CALC_B, fmt=FMT_MNOK)
        r += 1
        put(ws, r, 1, "Innovasjon Norge oppstartslån", font=F_TXT)
        put(ws, r, 2, "=inp_INDato", fmt=FMT_DATEF)
        put(ws, r, 3, "=inp_INBelop", fmt=FMT_MNOK)
        put(ws, r, 7, "notat 09 §2.1", font=F_NOTE)
        r += 1
        put(ws, r, 1, f"Leasing (IT og felles utstyr, trukket {Y0}-{str(Y1)[2:]})", font=F_TXT)
        put(ws, r, 3, f"=SUM({self.mref('l_new')})", fmt=FMT_MNOK)
        put(ws, r, 7, "BESLUTNINGER v1.3 §5; Månedlig", font=F_NOTE)
        r += 1
        put(ws, r, 1, f"Venturelån (trukket ved behov 2029-{str(Y1)[2:]})", font=F_TXT)
        put(ws, r, 2, "=inp_VDFra", fmt=FMT_DATEF)
        put(ws, r, 3, f"=SUM({self.mref('vd_draw')})", fmt=FMT_MNOK)
        put(ws, r, 7, "BESLUTNINGER v1.3 §9 (ramme 80 MNOK fra 2029, trekkes bare når kassen ellers < 20 MNOK)",
            font=F_NOTE)
        r += 1
        put(ws, r, 1, f"Standby-fasilitet (siste skanse, trukket {Y0}-{str(Y1)[2:]})", font=F_TXT)
        put(ws, r, 2, "=inp_SBFra", fmt=FMT_DATEF)
        put(ws, r, 3, f"=SUM({self.mref('sb_draw')})", fmt=FMT_MNOK)
        put(ws, r, 7, "BESLUTNINGER v1.3 §9 (≥ 30 MNOK med seed); trekkes bare når kassen etter venturelån ellers "
                      "< inp_SBBuffer", font=F_NOTE)
        r += 2

        # Eiertabell
        section(ws, r, "Eiertabell (fullt utvannet, indikativ)", 7)
        r += 1
        header_row(ws, r, ["Eier", "Før bro", "Etter seed", "Etter Series A (Nedside: forlengelse)", "Etter Series B",
                           "Verdi etter siste runde (MNOK)", "Merknad"])
        r += 1
        holders = ["Gründere", "Opsjonsprogram (ESOP)", "Bro-investorer", "Seed-investorer", "Series A-investorer",
                   "Series B-investorer"]
        hr = {h: r + i for i, h in enumerate(holders)}
        dA = f"(D{ra}/E{ra})"
        dB = f"(D{rB}/E{rB})"
        # Etter seed
        seed_post = f"E{rs}"
        vals = {
            "Gründere": (1, f"=D{rs}/{seed_post}-inp_ESOPSeed"),
            "Opsjonsprogram (ESOP)": (0, "=inp_ESOPSeed"),
            "Bro-investorer": (0, f"=C{rb}/(1-inp_BroRabatt)/{seed_post}"),
            "Seed-investorer": (0, f"=C{rs}/{seed_post}"),
            "Series A-investorer": (0, 0),
            "Series B-investorer": (0, 0),
        }
        # Etter A: ESOP fylles opp til inp_ESOPA fra pre-money (pro rata fra øvrige eksisterende)
        topup = f"MAX(0,inp_ESOPA-C{hr['Opsjonsprogram (ESOP)']}*{dA})"
        others_factor = f"(((1-C{hr['Opsjonsprogram (ESOP)']})*{dA}-{topup})/(1-C{hr['Opsjonsprogram (ESOP)']}))"
        for h in holders:
            rr = hr[h]
            put(ws, rr, 1, h, font=F_TXT)
            put(ws, rr, 2, vals[h][0], fmt=FMT_PCT, font=F_CALC)
            put(ws, rr, 3, vals[h][1], fmt=FMT_PCT)
            if h == "Opsjonsprogram (ESOP)":
                put(ws, rr, 4, f"=C{rr}*{dA}+{topup}", fmt=FMT_PCT)
            elif h == "Series A-investorer":
                put(ws, rr, 4, f"=F{ra}", fmt=FMT_PCT)
            elif h == "Series B-investorer":
                put(ws, rr, 4, 0, fmt=FMT_PCT)
            else:
                put(ws, rr, 4, f"=C{rr}*{others_factor}", fmt=FMT_PCT)
            if h == "Series B-investorer":
                put(ws, rr, 5, f"=F{rB}", fmt=FMT_PCT)
            else:
                put(ws, rr, 5, f"=D{rr}*{dB}", fmt=FMT_PCT)
            put(ws, rr, 6, f"=E{rr}*IF(C{rB}>0,E{rB},E{ra})", fmt=FMT_MNOK)
        rr = hr[holders[-1]] + 1
        put(ws, rr, 1, "Sum (skal være 100 %)", font=F_BOLD)
        for j in range(4):
            col = CL(2 + j)
            put(ws, rr, 2 + j, f"=SUM({col}{hr[holders[0]]}:{col}{hr[holders[-1]]})", font=F_CALC_B, fmt=FMT_PCT)
        put(ws, rr, 6, f"=SUM(F{hr[holders[0]]}:F{hr[holders[-1]]})", font=F_CALC_B, fmt=FMT_MNOK)
        self.kap_sum_row = rr
        add_name(wb, "KAP_GrundereB", f"{q(S_KAP)}!$E${hr['Gründere']}")
        put(ws, hr["Opsjonsprogram (ESOP)"], 7, "10 % etter seed, fylles opp til 12 % i Series A (oppdrag)",
            font=F_NOTE)
        put(ws, hr["Bro-investorer"], 7, "Konverterer til seed-pris minus rabatt", font=F_NOTE)
        r = rr + 2
        put(ws, r, 1, "Nøkkeltall kapital", font=F_BOLD)
        r += 1
        for lab, frm, fmt in [
            (f"Laveste kontantbeholdning {Y0}-{str(Y1)[2:]} (MNOK)", "=MIN(M_Kontant)", FMT_MNOK),
            ("Måned for laveste kontantbeholdning", "=INDEX(M_Dato,1,MATCH(MIN(M_Kontant),M_Kontant,0))", FMT_DATE),
            (f"Kontanter ved utgangen av {Y1} (MNOK)", "=INDEX(M_Kontant,1,COLUMNS(M_Kontant))", FMT_MNOK),
            (f"Største akkumulerte kontantbehov før finansiering, {Y0}-{str(Y1)[2:]} (MNOK)",
             f"=MIN({self.mref('cumpre')})", FMT_MNOK),
            ("Måned for største akkumulerte kontantbehov",
             f"=INDEX(M_Dato,1,MATCH(MIN({self.mref('cumpre')}),{self.mref('cumpre')},0))", FMT_DATE),
            ("Venturelån trukket totalt (MNOK)", f"=SUM({self.mref('vd_draw')})", FMT_MNOK),
            ("Standby-fasilitet trukket totalt (MNOK)", f"=SUM({self.mref('sb_draw')})", FMT_MNOK),
            (f"Gjeld ved utgangen av {Y1}: leasing + IN-lån + venturelån + standby (MNOK)",
             f"=INDEX({self.mref('l_bal')},1,{N_MONTHS})+INDEX({self.mref('in_bal')},1,{N_MONTHS})"
             f"+INDEX({self.mref('vd_bal')},1,{N_MONTHS})+INDEX({self.mref('sb_bal')},1,{N_MONTHS})", FMT_MNOK),
        ]:
            put(ws, r, 1, lab, font=F_TXT)
            put(ws, r, 3, frm, font=F_CALC_B, fmt=fmt)
            r += 1
        ws.column_dimensions["A"].width = 58
        for c in "BCDEF":
            ws.column_dimensions[c].width = 16
        ws.column_dimensions["G"].width = 52

    # ---------------- Sensitivitet ----------------
    def build_sens(self):
        ws = self.ws[S_SEN]
        wb = self.wb
        put(ws, 1, 1, "Sensitivitet", font=F_TITLE)
        put(ws, 2, 1, "Tabell 1-5 er formelbaserte og regnes om når forutsetningene endres. Tabell 6 og 7 er statiske "
                      "(brun tekst), beregnet i Python ved omregning i LibreOffice.", font=F_SUB)
        r = 4
        pm29 = lambda v: f"({v}/OE_liste29)"   # prismultiplikator: listepris 2029 v mot aktivt scenario
        uten = "inp_Listepris*(1+inp_Prisvekst)"  # listepris 2029 uten prissteg (bare KPI)
        # Tabell 1: listepris 2029 x utnyttelse
        section(ws, r, "1. Oslo klinikk-EBITDA moden drift (MNOK) - listepris 2029 x utnyttelse (alle segmentpriser "
                       "skaleres med listeprisen; deretter KPI)", 8)
        r += 1
        put(ws, r, 1, "Listepris 2029 (kr) \\ utnyttelse", font=F_BOLD)
        utils = [0.6, 0.7, 0.8, 0.85, 0.9]
        for j, u in enumerate(utils):
            put(ws, r, 2 + j, u, font=F_IN, fmt=FMT_PCT, fill=FILL_IN)
        hr = r
        r += 1
        self.sens_t1 = []
        for pz, note in [(3990, "Prisport-fallback (Nedside-pris)"),
                         (4490, "Uten prissteg og uten KPI i 2029 (KPI fra 2030)"),
                         (f"={uten}", "Uten prissteg (4 490 + KPI fra 2029, som inp_NyListe2029 = 0)"),
                         (4990, "Med prissteg (Base, BESLUTNINGER v1.3 §3)"), (5290, "Oppside")]:
            put(ws, r, 1, pz, font=F_IN if not isinstance(pz, str) else F_CALC, fmt=FMT_NOK,
                fill=FILL_IN if not isinstance(pz, str) else None)
            for j in range(len(utils)):
                col = CL(2 + j)
                S = f"(OE_cap*{col}${hr}*OE_seas)"
                put(ws, r, 2 + j, "=" + self.ebitda_expr(S, pm=pm29(f"$A{r}")), fmt=FMT_MNOK2)
            put(ws, r, 7, note, font=F_NOTE)
            self.sens_t1.append(r)
            r += 1
        r += 1
        # Tabell 2: lab x legeminutter
        section(ws, r, "2. Oslo klinikk-EBITDA moden drift (MNOK) - labkost per panel x legeminutter per måling "
                       "(utnyttelse og pris som i aktivt scenario)", 8)
        r += 1
        put(ws, r, 1, "Labkost (kr) \\ legeminutter", font=F_BOLD)
        mins = [20, 22, 25, 30, 35]
        for j, m in enumerate(mins):
            put(ws, r, 2 + j, m, font=F_IN, fmt=FMT_INT, fill=FILL_IN)
        hr = r
        r += 1
        self.sens_t2 = []
        for lab in [450, 500, 650, 700, 900]:
            put(ws, r, 1, lab, font=F_IN, fmt=FMT_NOK, fill=FILL_IN)
            for j in range(len(mins)):
                col = CL(2 + j)
                put(ws, r, 2 + j, "=" + self.ebitda_expr("OE_S", lab=f"$A{r}", dmin=f"{col}${hr}"), fmt=FMT_MNOK2)
            self.sens_t2.append(r)
            r += 1
        r += 1
        # Tabell 3: med og uten prissteg x lab
        section(ws, r, "3. Oslo klinikk-EBITDA moden drift (MNOK) med og uten prissteget 2029 - labkost per panel "
                       "(utnyttelse og analyseår som i Oslo_enhet)", 8)
        r += 1
        header_row(ws, r, ["Labkost (kr)", "Uten prissteg", "Med prissteg", "Effekt av prissteget",
                           "Margin uten", "Margin med", "", ""])
        r += 1
        put(ws, r, 1, "Listepris 2029 (kr)", font=F_NOTE)
        put(ws, r, 2, f"={uten}", font=F_CALC, fmt=FMT_NOK)
        put(ws, r, 3, 4990, font=F_IN, fmt=FMT_NOK, fill=FILL_IN)
        put(ws, r, 7, "Uten = 4 490 + KPI (Nedside-mekanikk). Med = 4 990 (BESLUTNINGER v1.3 §3)", font=F_NOTE)
        pr = r
        r += 1
        self.sens_t3 = []
        rev_expr = lambda pm: f"OE_S*(OE_preal+inp_FolgPris*OE_plev)*{pm}/KrPerMNOK"
        for lab in [450, 500, 650, 700]:
            put(ws, r, 1, lab, font=F_IN, fmt=FMT_NOK, fill=FILL_IN)
            put(ws, r, 2, "=" + self.ebitda_expr("OE_S", pm=pm29(f"B${pr}"), lab=f"$A{r}"), fmt=FMT_MNOK2)
            put(ws, r, 3, "=" + self.ebitda_expr("OE_S", pm=pm29(f"C${pr}"), lab=f"$A{r}"), fmt=FMT_MNOK2)
            put(ws, r, 4, f"=C{r}-B{r}", fmt=FMT_MNOK2)
            put(ws, r, 5, f"=IFERROR(B{r}/({rev_expr(pm29(f'B${pr}'))}),0)", fmt=FMT_PCT)
            put(ws, r, 6, f"=IFERROR(C{r}/({rev_expr(pm29(f'C${pr}'))}),0)", fmt=FMT_PCT)
            self.sens_t3.append(r)
            r += 1
        r += 1
        # Tabell 4: Series A-forsinkelse
        section(ws, r, "4. Konsernets laveste kontantbeholdning (MNOK) ved forsinket Series A "
                       "(driften uendret; ekskl. renteeffekt; Nedside: innsideforlengelsen)", 8)
        r += 1
        header_row(ws, r, ["Forsinkelse Series A (mnd)", "Laveste kontanter (MNOK)", "Måned", "", "", "", "", ""])
        r += 1
        self.sens_t4 = [r]
        put(ws, r, 1, 0, font=F_CALC, fmt=FMT_INT)
        put(ws, r, 2, "=MIN(M_Kontant)", fmt=FMT_MNOK2)
        put(ws, r, 3, "=INDEX(M_Dato,1,MATCH(MIN(M_Kontant),M_Kontant,0))", fmt=FMT_DATE)
        r += 1
        for nm, dv, key in [("Sens_ADelay1", 3, "cash_a1"), ("Sens_ADelay2", 6, "cash_a2")]:
            put(ws, r, 1, dv, font=F_IN, fmt=FMT_INT, fill=FILL_IN)
            add_name(wb, nm, f"{q(S_SEN)}!$A${r}")
            rng = self.mref(key)
            put(ws, r, 2, f"=MIN({rng})", fmt=FMT_MNOK2)
            put(ws, r, 3, f"=INDEX(M_Dato,1,MATCH(MIN({rng}),{rng},0))", fmt=FMT_DATE)
            self.sens_t4.append(r)
            r += 1
        put(ws, r, 1, "Negativ verdi = finansieringsgap som må dekkes av standby-fasiliteten eller venturelånet før "
                      "runden. Tabellen trekker bare rundebeløpet ut av kassen i forsinkelsesmånedene: venturelån og "
                      "standby reagerer ikke på forsinkelsen, og renteeffekten er ikke med.", font=F_NOTE)
        r += 2
        # Tabell 5: enkeltvariabler
        section(ws, r, "5. Enkeltvariabler: Oslo klinikk-EBITDA moden drift (MNOK)", 8)
        r += 1
        header_row(ws, r, ["Variabel", "Lav", "Høy", "EBITDA lav", "EBITDA høy", "Basis", "", ""])
        r += 1
        singles = [
            ("Listepris 2029 (uten prissteg / Oppside)", f"={uten}", 5290,
             lambda v: self.ebitda_expr("OE_S", pm=pm29(v))),
            ("Labkost per panel (kr)", 450, 900, lambda v: self.ebitda_expr("OE_S", lab=v)),
            ("Legeminutter per måling", 20, 30, lambda v: self.ebitda_expr("OE_S", dmin=v)),
            ("CAC per ny kunde (kr)", 400, 1200, lambda v: self.ebitda_expr("OE_S", cac=v)),
            ("Utnyttelse moden drift", 0.70, 0.90, lambda v: self.ebitda_expr(f"(OE_cap*{v}*OE_seas)")),
        ]
        self.sens_t5 = []
        for lab, lo, hi, fn in singles:
            put(ws, r, 1, lab, font=F_TXT)
            fmt = FMT_PCT if isinstance(lo, float) and lo < 1 else FMT_NOK
            put(ws, r, 2, lo, font=F_IN if not isinstance(lo, str) else F_CALC, fmt=fmt,
                fill=FILL_IN if not isinstance(lo, str) else None)
            put(ws, r, 3, hi, font=F_IN if not isinstance(hi, str) else F_CALC, fmt=fmt,
                fill=FILL_IN if not isinstance(hi, str) else None)
            put(ws, r, 4, "=" + fn(f"B{r}"), fmt=FMT_MNOK2)
            put(ws, r, 5, "=" + fn(f"C{r}"), fmt=FMT_MNOK2)
            put(ws, r, 6, "=OE_ebitda", fmt=FMT_MNOK2)
            self.sens_t5.append(r)
            r += 1
        r += 1
        st = self.static
        # Tabell 6: statisk - prissteget for konsernet
        section(ws, r, "6. Statiske varianter for konsernet: prissteget 2029, v1.2-pris i København og Helsinki, pause "
                       "etter København, by til neste bølge, reinvestering og Series B (ekstra LibreOffice-kjøringer; "
                       "oppdateres når bygg_modell.py kjøres)", 8)
        r += 1
        header_row(ws, r, ["Variant"] + [lab for lab, _, _ in VAR_KEYS])
        r += 1
        var = (st or {}).get("varianter") or {}
        if var:
            for vkey, vlab, _, _ in VARIANTS:
                put(ws, r, 1, vlab, font=F_TXT)
                for j, (_, k, fmt) in enumerate(VAR_KEYS):
                    put(ws, r, 2 + j, var.get(vkey, {}).get(k), font=F_STATIC, fmt=fmt)
                r += 1
            put(ws, r, 1, "«Uten prissteg» = inp_NyListe2029 satt til 0 (bare KPI fra 2029), alt annet likt. "
                          "«v1.2-pris og -format»: København DKK 3 950, Flaggskip DK 567 m², 20,7 + 9,3 = 30 MNOK inkl. "
                          "moms og Helsinki EUR 359 (begge 2027-prisnivå); viser effekten av v1.3-beslutningen "
                          "(§12 #23-25). «Pause etter København»: uten prissteg, Helsinki, Trondheim og Stavanger fast "
                          "ikke åpnet (BESLUTNINGER v1.3 §3 og §11), pop-up fortsetter; landssjef Finland faller bort og "
                          "prosjektleder for utrulling er 0 fra 2031, øvrige HK-roller som før.",
                font=F_NOTE)
            r += 1
            put(ws, r, 1, "«Til neste bølge» (BESLUTNINGER v1.3 §8, §11 og §12 #38): Base med prissteg; Helsinki, eller "
                          "København og Helsinki, åpnes ikke fordi den lokale pristesten ikke holder, og ingen by tar "
                          "plassen (bare scenarioflagget er 0). Klinikkens kostnader, compliance-etablering og "
                          "landssjefen i landet faller bort med flagget; øvrige HK-roller og prosjektleder for "
                          "utrulling som i Base. Series B (€20 m, mai 2030) er beholdt. Uten København erstattes "
                          "portdelen «København-lokalet signert» (§9) av en signert intensjonsavtale om lokale i "
                          "Trondheim og et styrevedtak om neste marked (§12 #40, ikke modellert).",
                font=F_NOTE)
            r += 1
            put(ws, r, 1, "«Uten reinvestering» = inp_ReinvAndel satt til 0 (som v1.1). «Uten Series B» = inp_BBelop "
                          "satt til 0, med driften uendret: viser hvor mye av runden som er buffer.", font=F_NOTE)
            r += 1
        else:
            put(ws, r, 1, "Ikke beregnet ennå (kjør bygg_modell.py uten --kun-bygg)", font=F_NOTE)
            r += 1
        r += 1
        # Tabell 7: statisk scenariotabell
        section(ws, r, "7. Scenarioer - statisk tabell, beregnet i Python ved omregning i LibreOffice "
                       "(oppdateres når bygg_modell.py kjøres)", 8)
        r += 1
        header_row(ws, r, ["Nøkkeltall"] + SCEN + ["", "", "", ""])
        r += 1
        if st and all(sc in st for sc in SCEN):
            for lab, key, fmt in STATIC_KEYS:
                put(ws, r, 1, lab, font=F_TXT)
                for j, sc in enumerate(SCEN):
                    v = st.get(sc, {}).get(key)
                    put(ws, r, 2 + j, v, font=F_STATIC, fmt=fmt)
                r += 1
        else:
            put(ws, r, 1, "Ikke beregnet ennå (kjør bygg_modell.py uten --kun-bygg)", font=F_NOTE)
        ws.column_dimensions["A"].width = 52
        for c in "BCDEFGHIJK":
            ws.column_dimensions[c].width = 16

    # ---------------- Kontroller ----------------
    def build_kontroller(self):
        ws = self.ws[S_KTR]
        R = self.mrow
        put(ws, 1, 1, "Kontroller (alle skal vise OK)", font=F_TITLE)
        header_row(ws, 3, ["Kontroll", "Verdi", "Toleranse", "Status", "Forklaring"])
        r = 4
        cap_mins = ",".join(f"MIN({self.mref((cid, 'capchk'))})" for cid in CLINICS)
        pop_rng = f"{q(S_A)}!$C${self.arow['keb_POP']}:${self.a_cols['last']}${self.arow['keb_POP']}"

        def kl_rng(key):
            rr = self.krow[key]
            return f"{q(S_KL)}!${KCOL[CLINICS[0]]}${rr}:${KCOL[CLINICS[-1]]}${rr}"
        # Feilskann over hele brukt område i hvert modellark (Forside og Kontroller er lenker til disse)
        errs = "+".join(
            f"SUMPRODUCT(--ISERROR({q(s)}!A1:{CL(self.ws[s].max_column + 1)}{self.ws[s].max_row + 1}))"
            for s in [S_INP, S_KL, S_M, S_A, S_OE, S_ET, S_KAP, S_SEN])
        checks = [
            ("Antall feilverdier (REF, VALUE, DIV/0, NAME m.fl.) i modellarkene", f"={errs}", 0,
             "abs", "Teller ISERROR i alle modellark"),
            (f"Kontantavstemming: sum |kontanter - sum av kontantstrømmer| over {N_MONTHS} mnd",
             f"=SUMPRODUCT(ABS({self.mref('chk_cash')}))", 0.000001, "abs",
             "Inngående + strømmer = utgående, uavhengig beregnet"),
            (f"Balanse: sum |eiendeler - gjeld - egenkapital| over {N_MONTHS} mnd",
             f"=SUMPRODUCT(ABS({self.mref('bs_chk')}))", 0.000001, "abs", "Kontanter + driftsmidler + garantier"),
            ("Årlig = Månedlig: omsetning", f"={q(S_A)}!C{self.arow['chk_rev']}", 0.000001, "abs", "SUMIFS-kontroll"),
            ("Årlig = Månedlig: konsern-EBITDA", f"={q(S_A)}!C{self.arow['chk_ebitda']}", 0.000001, "abs", ""),
            ("Årlig = Månedlig: netto kontantstrøm", f"={q(S_A)}!C{self.arow['chk_cf']}", 0.000001, "abs", ""),
            ("Årlig = Månedlig: målinger", f"={q(S_A)}!C{self.arow['chk_tot']}", 0.000001, "abs", ""),
            ("Kapasitet: minste ledige kapasitet i noen klinikk/måned (≥ 0)", f"=MIN({cap_mins})", 0, "min",
             "Målinger overstiger aldri teoretisk kapasitet"),
            ("Etablering: sum poster = kumulativ kontantstrøm fra Månedlig", f"={q(S_ET)}!E{self.et_chk}",
             0.000001, "abs", ""),
            ("Eiertabell summerer til 100 % etter Series B", f"={q(S_KAP)}!E{self.kap_sum_row}-1", 0.000001, "abs",
             ""),
            ("Reinvestering: capex i Månedlig = sum per klinikk i Klinikker (kjøpt innen des. 2033)",
             f"=SUM({self.mref('cf_capex_reinv')})+SUMPRODUCT({kl_rng('reinv')},{kl_rng('incl')},"
             f"--({kl_rng('reinv_date')}<=INDEX(M_Dato,1,COLUMNS(M_Dato))))", 0.000001, "abs",
             "BESLUTNINGER v1.3 §5: utstyr byttes etter 5 år (driftsmåned 61)"),
            ("Laveste kontantbeholdning ≥ 0 (MNOK)", "=MIN(M_Kontant)", 0, "min", "Ingen måned med negative kontanter"),
            (f"Laveste kontantbeholdning i måneder brenning (minste verdi over {N_MONTHS} mnd av kontanter / "
             "snitt brenning siste 6 mnd)", f"=MIN({self.mref('runway')})", 3,
             "min", "BESLUTNINGER v1.3 §9 (kassen før Series A aldri under 3 mnd brenning); sjekkes over hele perioden"),
            (f"Pop-up-krets: laveste klinikk-EBITDA i et kalenderår fra inp_PopupTakFraAar til {Y1} (MNOK) ≥ tak "
             "inp_PopupTak", f"=_xlfn.MINIFS({pop_rng},A_Aar,\">=\"&inp_PopupTakFraAar)", "=inp_PopupTak", "min",
             "BESLUTNINGER v1.3 §8 og §12 #27 (tak −1,5 MNOK klinikk-EBITDA per år). Ikke justert for å passere; "
             "verdiene per år står under"),
        ]
        for lab, frm, tol, kind, note in checks:
            put(ws, r, 1, lab, font=F_TXT)
            put(ws, r, 2, frm, font=F_CALC_B, fmt="0.000")
            if isinstance(tol, str):
                put(ws, r, 3, tol, font=F_CALC, fmt="0.000000")
            else:
                put(ws, r, 3, tol, font=F_IN, fmt="0.000000", fill=FILL_IN)
            if kind == "abs":
                put(ws, r, 4, f'=IF(ABS(B{r})<=C{r},"OK","FEIL")', font=F_CALC_B)
            else:
                put(ws, r, 4, f'=IF(B{r}>=C{r},"OK","FEIL")', font=F_CALC_B)
            put(ws, r, 5, note, font=F_NOTE)
            if lab.startswith("Laveste kontantbeholdning i måneder"):
                add_name(self.wb, "KTR_BurnMnd", f"{q(S_KTR)}!$B${r}")
                put(ws, r + 1, 1, "  Måned med færrest måneder brenning", font=F_NOTE)
                put(ws, r + 1, 2, f"=INDEX(M_Dato,1,MATCH(MIN({self.mref('runway')}),{self.mref('runway')},0))",
                    font=F_CALC, fmt=FMT_DATE)
                add_name(self.wb, "KTR_BurnDato", f"{q(S_KTR)}!$B${r + 1}")
                add_name(self.wb, "KTR_BurnKontant", f"{q(S_KTR)}!$B${r + 2}")
                put(ws, r + 2, 1, "  Kontanter i den måneden (MNOK)", font=F_NOTE)
                put(ws, r + 2, 2, f"=INDEX(M_Kontant,1,MATCH(MIN({self.mref('runway')}),{self.mref('runway')},0))",
                    font=F_CALC, fmt=FMT_MNOK)
                r += 2
            if lab.startswith("Pop-up-krets: laveste"):
                add_name(self.wb, "KTR_PopupMin", f"{q(S_KTR)}!$B${r}")
                for y in YEARS[1:]:
                    r += 1
                    put(ws, r, 1, f"  Pop-up klinikk-EBITDA {y} (MNOK)" + ("" if y >= 2029 else
                                                                          " - oppstartsår, ikke i kontrollen"),
                        font=F_NOTE)
                    put(ws, r, 2, f"={self.aref('keb_POP', y)}", font=F_CALC, fmt="0.000")
                    put(ws, r, 5, f'=IF({y}<inp_PopupTakFraAar,"opplysning",IF(B{r}>=inp_PopupTak,"innenfor taket",'
                                  f'"bryter taket"))', font=F_NOTE)
            r += 1
        put(ws, r + 1, 1, "Samlet status", font=F_BOLD)
        put(ws, r + 1, 4, f'=IF(COUNTIF(D4:D{r - 1},"FEIL")=0,"ALT OK","SJEKK")', font=F_CALC_B)
        self.ktr_status = f"{q(S_KTR)}!$D${r + 1}"
        ws.column_dimensions["A"].width = 80
        ws.column_dimensions["B"].width = 14
        ws.column_dimensions["C"].width = 12
        ws.column_dimensions["D"].width = 10
        ws.column_dimensions["E"].width = 50

    # ---------------- Forside ----------------
    def build_forside(self):
        ws = self.ws[S_FOR]
        wb = self.wb
        put(ws, 1, 1, f"KRINO - finansmodell {Y0}-{Y1} (v1.3)", font=Font(name=ARIAL, size=20, bold=True, color="0E1A24"))
        put(ws, 2, 1, "Krino Kroppsmåling: legeledet kroppsmåling med lege samme dag og 12 mnd oppfølging. "
                      "Første klinikk Oslo Majorstuen 1.11.2027.", font=F_SUB)
        put(ws, 3, 1, "Mer signal. Mindre støy.", font=Font(name=ARIAL, size=11, italic=True, color="0A7A6E"))
        r = 5
        put(ws, r, 1, "Formål", font=F_BOLD)
        put(ws, r, 2, f"Månedlig drifts-, kontantstrøm- og kapitalmodell for Krino Group (klinikker, hovedkontor, "
                      f"FoU og finansiering) jan. {Y0} - des. {Y1}, bygget på founder-beslutningene i BESLUTNINGER.md "
                      f"v1.3 og research-notatene 01-12. Sju faste klinikker i tre land (Norge, Danmark, Finland) og "
                      f"en pop-up-krets. Ingen nye klinikker åpner etter Stavanger (aug. 2031).",
            font=F_TXT, align=Alignment(wrap_text=True, vertical="top"))
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3 + NY)
        ws.row_dimensions[r].height = 30
        r += 2
        put(ws, r, 1, "Velg scenario", font=F_BOLD)
        put(ws, r, 2, "Base", font=Font(name=ARIAL, size=12, bold=True, color="0000FF"), fill=FILL_KEY,
            border=BOX, align=Alignment(horizontal="center"))
        dv = DataValidation(type="list", formula1='"Base,Nedside,Oppside"', allow_blank=False,
                            showDropDown=False)
        dv.error = "Velg Base, Nedside eller Oppside"
        dv.prompt = "Velg scenario"
        ws.add_data_validation(dv)
        dv.add(ws.cell(r, 2))
        add_name(wb, "Scenario", f"{q(S_FOR)}!$B${r}")
        put(ws, r, 3, "<- nedtrekksliste: Base / Nedside / Oppside. Alle ark regnes om.", font=F_NOTE)
        self.sel_cell = (r, 2)
        r += 1
        put(ws, r, 1, "Kontrollstatus", font=F_BOLD)
        put(ws, r, 2, f"={self.ktr_status}", font=F_CALC_B, align=Alignment(horizontal="center"))
        put(ws, r, 3, "Se arket Kontroller", font=F_NOTE)
        r += 2
        # Nøkkeltall per år
        section(ws, r, "Sammendrag per år (lenket til Årlig; MNOK der ikke annet er angitt)", 3 + NY)
        r += 1
        header_row(ws, r, ["Nøkkeltall", "Enhet"] + [str(y) for y in YEARS] + ["Sum"])
        for j, y in enumerate(YEARS):
            put(ws, r, 3 + j, y, font=F_HEAD, fill=FILL_HEAD, fmt=FMT_YEAR, align=Alignment(horizontal="center"))
        r += 1
        summary = [
            ("Faste klinikker i drift (årsslutt)", "antall", "open", FMT_INT, False),
            ("Målinger", "antall", "tot", FMT_INT, True),
            ("Utnyttelse (ekskl. pilot)", "%", "util", FMT_PCT, False),
            ("Omsetning", "MNOK", "rev", FMT_MNOK, True),
            ("Omsetning per måling", "kr", "rps", FMT_NOK, False),
            ("Klinikk-EBITDA", "MNOK", "kebitda", FMT_MNOK, True),
            ("Klinikk-EBITDA-margin", "%", "kmargin", FMT_PCT, False),
            ("Hovedkontor + FoU", "MNOK", "hkfou", FMT_MNOK, True),
            ("Konsern-EBITDA", "MNOK", "ebitda", FMT_MNOK, True),
            ("Capex", "MNOK", "capex", FMT_MNOK, True),
            ("  herav reinvestering utstyr", "MNOK", "capex_reinv", FMT_MNOK, True),
            ("Kontantstrøm før finansiering", "MNOK", "cf_pre", FMT_MNOK, True),
            ("Egenkapital hentet", "MNOK", "eq", FMT_MNOK, True),
            ("Kontanter ved årsslutt", "MNOK", "cash", FMT_MNOK, False),
            ("FTE ved årsslutt", "FTE", "fte", FMT_FTE, False),
        ]
        for lab, unit, key, fmt, tot in summary:
            put(ws, r, 1, lab, font=F_TXT)
            put(ws, r, 2, unit, font=F_NOTE)
            for j, y in enumerate(YEARS):
                put(ws, r, 3 + j, f"={self.aref(key, y)}", fmt=fmt)
            if tot:
                put(ws, r, 3 + NY, f"=SUM(C{r}:{CL(2 + NY)}{r})", font=F_CALC_B, fmt=fmt, fill=FILL_TOT)
            r += 1
        r += 1
        section(ws, r, "Nøkkeltall kapital, lønnsomhet og enhetsøkonomi", 3 + NY)
        r += 1
        keys = [
            ("Kontantbehov før finansiering til åpning Oslo", "=-ET_BehovAapning", FMT_MNOK, "MNOK"),
            ("Kontantbehov før finansiering til P90 (feb. 2028)", "=-ET_BehovP90", FMT_MNOK, "MNOK"),
            (f"Laveste kontantbeholdning {Y0}-{str(Y1)[2:]}", "=MIN(M_Kontant)", FMT_MNOK, "MNOK"),
            ("Måned for laveste kontantbeholdning", "=INDEX(M_Dato,1,MATCH(MIN(M_Kontant),M_Kontant,0))", FMT_DATE, ""),
            ("Trangeste punkt: færrest måneder brenning i kassen", "=KTR_BurnMnd", "0.0", "mnd"),
            ("Trangeste punkt: måned", "=KTR_BurnDato", FMT_DATE, ""),
            ("Trangeste punkt: kontanter", "=KTR_BurnKontant", FMT_MNOK, "MNOK"),
            ("Største finansieringsbehov: dypeste akkumulerte kontantstrøm før finansiering", "=MIN(M_AkkFFin)",
             FMT_MNOK, "MNOK"),
            ("Største finansieringsbehov: måned", "=INDEX(M_Dato,1,MATCH(MIN(M_AkkFFin),M_AkkFFin,0))", FMT_DATE, ""),
            (f"Kontanter des. {Y1}", "=INDEX(M_Kontant,1,COLUMNS(M_Kontant))", FMT_MNOK, "MNOK"),
            ("Venturelån trukket totalt", f"=SUM({self.mref('vd_draw')})", FMT_MNOK, "MNOK"),
            ("Standby-fasilitet trukket totalt", f"=SUM({self.mref('sb_draw')})", FMT_MNOK, "MNOK"),
            ("Første måned med positiv konsern-EBITDA",
             f'=IF(COUNTIF(M_EBITDA,">0")=0,"ikke innen {Y1}",_xlfn.MINIFS(M_Dato,M_EBITDA,">0"))', FMT_DATE, ""),
            ("Konsern-EBITDA positiv i alle måneder fra og med",
             f'=IF(INDEX(M_EBITDA,1,COLUMNS(M_EBITDA))<=0,"ikke innen {Y1}",'
             f'IF(COUNTIF(M_EBITDA,"<=0")=0,INDEX(M_Dato,1,1),EDATE(_xlfn.MAXIFS(M_Dato,M_EBITDA,"<=0"),1)))',
             FMT_DATE, ""),
            ("Første år med positiv konsern-EBITDA",
             f'=IF(COUNTIF(A_EBITDA,">0")=0,"ikke innen {Y1}",_xlfn.MINIFS(A_Aar,A_EBITDA,">0"))', FMT_YEAR, "år"),
            ("Første år med positiv klinikk-EBITDA (sum klinikker)",
             f'=IF(COUNTIF(A_KEBITDA,">0")=0,"ikke innen {Y1}",_xlfn.MINIFS(A_Aar,A_KEBITDA,">0"))', FMT_YEAR, "år"),
            ("Oslo: klinikk-EBITDA moden drift (analyseår i Oslo_enhet)", "=OE_ebitda", FMT_MNOK, "MNOK"),
            ("Oslo: klinikk-EBITDA-margin moden drift", "=OE_margin", FMT_PCT, "%"),
            ("Oslo: break-even for klinikken (målinger per år)", "=OE_BreakEven", FMT_INT, "målinger"),
            ("Oslo: break-even som andel av teoretisk kapasitet", "=OE_BreakEvenPst", FMT_PCT, "%"),
            ("Oslo: enkel tilbakebetaling, enhetsanalyse 4 suiter (moden EBITDA)", "=OE_pb_simple", "0.0", "mnd"),
            ("Oslo: (a) enkel tilbakebetaling på driftsår 3 i modellen (mål ≤ 36 mnd)", "=OE_pb_da3", "0.0", "mnd"),
            ("Oslo: (b) akkumulert tilbakebetaling fra åpning (mål ≤ 60 mnd)", "=OE_pb_model", "0", "mnd"),
            ("Oslo: tilbakebetalt i måned (modell)", "=OE_pb_month", FMT_DATE, ""),
            ("Faste klinikker som oppfyller tilbakebetalingsregel (a) ≤ 36 mnd", "=PB_AOK", FMT_INT, "antall"),
            ("Faste klinikker som oppfyller tilbakebetalingsregel (b) ≤ 60 mnd (faktisk eller lineært anslag)", "=PB_BOK", FMT_INT, "antall"),
            ("Faste klinikker som oppfyller begge reglene (av inkluderte)", "=PB_Begge", FMT_INT, "antall"),
            ("Pop-up-krets: laveste klinikk-EBITDA i et kalenderår 2029-2033 (tak −1,5 MNOK, se Kontroller)",
             "=KTR_PopupMin", FMT_MNOK2, "MNOK"),
            ("Porter: modellerte deler som ikke er oppfylt (se Klinikker)", "=PORT_IkkeOK", FMT_INT, "antall"),
        ]
        self.fs_cells = {}
        for lab, frm, fmt, unit in keys:
            put(ws, r, 1, lab, font=F_TXT)
            put(ws, r, 2, unit, font=F_NOTE)
            put(ws, r, 3, frm, font=F_CALC_B, fmt=fmt)
            self.fs_cells[lab] = r
            r += 1
        r += 1
        section(ws, r, "Slik bruker du modellen", 3 + NY)
        r += 1
        how = [
            "1. Velg scenario i den gule cellen over. Alle ark regnes om automatisk.",
            "2. Endre globale forutsetninger i arket Forutsetninger (kolonne D-F per scenario; G er aktiv verdi).",
            "3. Endre klinikkplan (datoer, suiter, capex, priser, indekser, inkludering per scenario) i arket Klinikker. "
            "Datoer = 1. i måneden. Nederst i Klinikker står porttabellen (BESLUTNINGER v1.3 §3, §8 og §9).",
            "4. Månedlig har hele motoren (én blokk per klinikk, deretter konsern, finansiering og kontantstrøm). "
            "Blokkene kan foldes sammen (+/- i margen).",
            "5. Årlig summerer Månedlig med SUMIFS. Oslo_enhet viser enhetsøkonomi og break-even. Etablering_Oslo "
            "viser kontantbehov til åpning og P90. Kapital viser runder og eiertabell. Sensitivitet har formelbaserte "
            "tabeller og to statiske tabeller (prissteget for konsernet og scenarioene).",
            "6. Kontroller må vise ALT OK (Nedside: SJEKK bare på kravet om 3 mnd brenning). Kjør bygg_modell.py for å "
            "bygge modellen på nytt og oppdatere CSV-uttrekk.",
        ]
        for t in how:
            put(ws, r, 1, t, font=F_TXT)
            r += 1
        r += 1
        section(ws, r, "Fargekoder og konvensjoner", 3 + NY)
        r += 1
        put(ws, r, 1, "Blå tekst", font=F_IN)
        put(ws, r, 2, "Input (hardkodet forutsetning) - kan endres", font=F_TXT)
        r += 1
        put(ws, r, 1, "Svart tekst", font=F_CALC)
        put(ws, r, 2, "Formel - skal ikke overskrives", font=F_TXT)
        r += 1
        put(ws, r, 1, "Gul celle", font=F_CALC, fill=FILL_KEY)
        put(ws, r, 2, "Scenariovelger", font=F_TXT)
        r += 1
        put(ws, r, 1, "Brun tekst", font=F_STATIC)
        put(ws, r, 2, "Statisk verdi beregnet i Python (tabell 6 og 7 i Sensitivitet)", font=F_TXT)
        r += 1
        put(ws, r, 1, "Fortegn", font=F_TXT)
        put(ws, r, 2, "Inntekter og innbetalinger positive, kostnader og utbetalinger negative. Beløp i MNOK, "
                      "priser i kr. Helsetjenester er mva-unntatt i Norge: kostnader inkl. ikke-fradragsberettiget mva.",
            font=F_TXT)
        r += 1
        put(ws, r, 1, "Kilder", font=F_TXT)
        put(ws, r, 2, "Kolonnen «Kilde» viser BESLUTNINGER v1.3 §x eller notat 0x §y. «Estimat» = egen vurdering.",
            font=F_TXT)
        ws.column_dimensions["A"].width = 58
        ws.column_dimensions["B"].width = 14
        for j in range(NY + 1):
            ws.column_dimensions[CL(3 + j)].width = 13

    def build(self):
        self.build_inputs()
        self.build_klinikker()
        self.build_maanedlig()
        self.build_gates()
        self.build_aarlig()
        self.build_oslo()
        self.build_etablering()
        self.build_kapital()
        self.build_sens()
        self.build_kontroller()
        self.build_forside()
        self.wb.calculation.fullCalcOnLoad = True
        for ws in self.wb.worksheets:
            ws.sheet_view.showGridLines = False
            ws.sheet_view.zoomScale = 90
        return self.wb


STATIC_KEYS = [
    ("Åpning Oslo", "oslo_open", FMT_DATE),
    (f"Faste klinikker i drift ved utgangen av {Y1}", "open_eoy", FMT_INT),
    ("Målinger 2028", "tot_2028", FMT_INT),
    ("Målinger 2031", "tot_2031", FMT_INT),
    (f"Målinger {Y1}", "tot_2033", FMT_INT),
    ("Omsetning 2028 (MNOK)", "rev_2028", FMT_MNOK),
    ("Omsetning 2031 (MNOK)", "rev_2031", FMT_MNOK),
    (f"Omsetning {Y1} (MNOK)", "rev_2033", FMT_MNOK),
    ("Klinikk-EBITDA 2029 (MNOK)", "kebitda_2029", FMT_MNOK),
    ("Klinikk-EBITDA 2031 (MNOK)", "kebitda_2031", FMT_MNOK),
    (f"Klinikk-EBITDA {Y1} (MNOK)", "kebitda_2033", FMT_MNOK),
    ("Konsern-EBITDA 2031 (MNOK)", "ebitda_2031", FMT_MNOK),
    ("Konsern-EBITDA 2032 (MNOK)", "ebitda_2032", FMT_MNOK),
    (f"Konsern-EBITDA {Y1} (MNOK)", "ebitda_2033", FMT_MNOK),
    ("Første måned med positiv konsern-EBITDA", "first_pos_month", FMT_DATE),
    ("Konsern-EBITDA positiv i alle måneder fra og med", "sust_pos_month", FMT_DATE),
    ("Første år med positiv konsern-EBITDA", "first_pos_year", FMT_YEAR),
    ("Første år med positiv klinikk-EBITDA (sum klinikker)", "first_pos_kl_year", FMT_YEAR),
    ("Oslo klinikk-EBITDA moden drift (MNOK)", "oe_ebitda", FMT_MNOK),
    ("Oslo klinikk-EBITDA-margin moden drift", "oe_margin", FMT_PCT),
    ("Oslo break-even (målinger/år)", "oe_be", FMT_INT),
    ("Oslo enkel tilbakebetaling, enhetsanalyse 4 suiter (mnd)", "oe_pb_simple", "0.0"),
    ("Oslo (a) enkel tilbakebetaling, driftsår 3 i modellen (mnd)", "oe_pb_da3", "0.0"),
    ("Oslo (b) akkumulert tilbakebetaling fra åpning (mnd)", "oe_pb_model", "0"),
    ("Oslo tilbakebetalt i modellen (måned)", "oe_pb_month", FMT_DATE),
    ("Faste klinikker med (a) ≤ 36 mnd / (b) ≤ 60 mnd / begge", "pb_counts", None),
    ("Pop-up: laveste klinikk-EBITDA i et kalenderår 2029-2033 (tak −1,5 MNOK)", "popup_min", FMT_MNOK2),
    ("Kontantbehov til åpning (MNOK)", "need_open", FMT_MNOK),
    ("Kontantbehov til P90 (MNOK)", "need_p90", FMT_MNOK),
    ("Laveste kontanter (MNOK)", "min_cash", FMT_MNOK),
    ("Måned for laveste kontanter", "min_cash_date", FMT_DATE),
    ("Laveste kontanter før Series A / forlengelse (MNOK)", "min_cash_pre_a", FMT_MNOK),
    ("Måned for laveste kontanter før Series A / forlengelse", "min_cash_pre_a_date", FMT_DATE),
    ("Færrest måneder brenning i kassen", "runway_min", "0.0"),
    ("Måned for færrest måneder brenning", "runway_date", FMT_DATE),
    ("Største finansieringsbehov: dypeste akk. kontantstrøm før finansiering (MNOK)", "trough", FMT_MNOK),
    ("Måned for største finansieringsbehov", "trough_date", FMT_DATE),
    ("Egenkapital hentet totalt (MNOK)", "eq_total", FMT_MNOK),
    ("Venturelån trukket (MNOK)", "vd", FMT_MNOK),
    ("Standby-fasilitet trukket (MNOK)", "sb", FMT_MNOK),
    ("Kontanter des. 2031 (MNOK)", "cash_2031", FMT_MNOK),
    (f"Kontanter des. {Y1} (MNOK)", "cash_2033", FMT_MNOK),
    ("Porter: modellerte deler som ikke er oppfylt", "gates_fail", FMT_INT),
    ("Kontrollstatus", "status", None),
]

# Statiske varianter for tabell 6 i Sensitivitet: (nøkkel, tekst, scenario, overstyringer)
# Overstyring: ("inp", navn) -> verdi i scenarioets kolonne, ("kl", klinikk, rad) -> verdi i Klinikker,
# ("hk", rollenavn, år) -> FTE for HK-rollen i året (Forutsetninger tabell 18; årskolonnene er felles for scenarioene,
# men hver variant kjøres i sin egen kopi).
V12_DKFI = {("kl", "CPH", "lokalpris"): 3950, ("kl", "CPH", "format"): "Flaggskip DK", ("kl", "CPH", "areal"): 567,
            ("kl", "CPH", "omb_in"): 20.7, ("kl", "CPH", "utst_in"): 9.3, ("kl", "HEL", "lokalpris"): 359}
# Pause etter København (BESLUTNINGER v1.3 §3 og §11: uten prissteget settes utrullingen etter København på vent).
# Helsinki, Trondheim og Stavanger (faste) åpnes ikke; pop-up-kretsen fortsetter. HK: landssjef Finland faller bort
# av seg selv (Helsinki ikke inkludert); prosjektleder for utrulling har ingen åpninger etter mai 2030 og settes til 0
# fra 2031. Roller som betjener alle klinikker (kundeservice, B2B, hudlege-hub, Academy, growth) beholdes.
PAUSE = {("inp", "inp_NyListe2029"): 0, ("kl", "HEL", "inc_b"): 0, ("kl", "TRD", "inc_b"): 0,
         ("kl", "STV", "inc_b"): 0}
PAUSE.update({("hk", "Utrulling og etablering (prosjektleder)", y): 0 for y in (2031, 2032, 2033)})
# Neste bølge (BESLUTNINGER v1.3 §8, §11 og §12 #38): pristesten i byen holder ikke, byen flyttes til neste bølge
# og ingen by tar plassen. Base med prissteg 2029. Bare scenarioflagget settes til 0. Alt som tilhører klinikken
# faller bort av seg selv, fordi det er bundet til flagget: bemanning før åpning, rekruttering, husleie og garanti,
# compliance-etablering (0,5 MNOK per nytt land; etter notat 11 §9 dekker det bindende momssvar i DK og lisens fra
# LVV i FI), lansering, capex, reinvestering, leasing, avskrivning og landssjefen i landet (Klinikker rad «nyland»).
# HK-drift følger HK-årsverkene og faller også for landssjefen. Modellen har ingen andre DK- eller FI-spesifikke HK-,
# FoU- eller compliance-kostnader, så det trengs ingen HK-overstyring. Roller som betjener alle klinikker og
# prosjektleder for utrulling beholdes som i Base (Trondheim og Stavanger åpnes fortsatt i 2031). Series B
# (inp_BBelop, inp_BDato) er beholdt; se merknaden under tabell 6.
NB_HEL = {("kl", "HEL", "inc_b"): 0}
NB_DKFI = {("kl", "CPH", "inc_b"): 0, ("kl", "HEL", "inc_b"): 0}
VARIANTS = [
    ("base_med", "Base med prissteg (4 990 fra 1.1.2029)", "Base", None),
    ("base_uten", "Base uten prissteg (4 490 + KPI)", "Base", {("inp", "inp_NyListe2029"): 0}),
    ("opp_med", "Oppside med prissteg (5 290 fra 1.1.2029)", "Oppside", None),
    ("opp_uten", "Oppside uten prissteg (4 490 + KPI)", "Oppside", {("inp", "inp_NyListe2029"): 0}),
    ("base_v12dkfi", "Base med v1.2-pris og -format i København og Helsinki (DKK 3 950 flaggskip / EUR 359)", "Base",
     V12_DKFI),
    ("base_pause", "Base uten prissteg, utrulling pauset etter København (ikke Helsinki, Trondheim og Stavanger fast; "
                   "pop-up fortsetter)", "Base", PAUSE),
    ("base_hel_nb", "Base, Helsinki til neste bølge (pristesten i Helsinki holder ikke; ingen erstatning)", "Base",
     NB_HEL),
    ("base_dkfi_nb", "Base, København og Helsinki til neste bølge (begge pristestene holder ikke; ingen erstatning)",
     "Base", NB_DKFI),
    ("base_ureinv", "Base uten reinvestering av utstyr (inp_ReinvAndel = 0)", "Base",
     {("inp", "inp_ReinvAndel"): 0}),
    ("base_utenB", "Base uten Series B (inp_BBelop = 0; venturelånet trekkes ved behov)", "Base",
     {("inp", "inp_BBelop"): 0}),
]
VAR_KEYS = [
    ("Konsern-EBITDA 2031", "ebitda_2031", FMT_MNOK),
    ("Konsern-EBITDA 2032", "ebitda_2032", FMT_MNOK),
    (f"Konsern-EBITDA {Y1}", "ebitda_2033", FMT_MNOK),
    ("Første år positiv konsern-EBITDA", "first_pos_year", FMT_YEAR),
    (f"Klinikk-EBITDA {Y1}", "kebitda_2033", FMT_MNOK),
    (f"Kontanter des. {Y1}", "cash_2033", FMT_MNOK),
    ("Oslo moden EBITDA", "oe_ebitda", FMT_MNOK),
    ("Færrest mnd brenning", "runway_min", "0.0"),
    ("Største finansieringsbehov", "trough", FMT_MNOK),
    ("Faste klinikker (a) / (b) / begge", "pb_counts", None),
]


# --------------------------------------------------------------------------------------
# LibreOffice-hjelpere
# --------------------------------------------------------------------------------------

def lo_recalc(src: Path, outdir: Path) -> Path:
    outdir.mkdir(parents=True, exist_ok=True)
    prof = Path(tempfile.mkdtemp(prefix="lo_prof_"))
    cmd = ["soffice", f"-env:UserInstallation={prof.as_uri()}", "--headless", "--calc", "--convert-to", "xlsx",
           "--outdir", str(outdir), str(src)]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    shutil.rmtree(prof, ignore_errors=True)
    return outdir / src.name


FEILTEKSTER = ("#REF!", "#VALUE!", "#DIV/0!", "#NAME?", "#N/A", "#NUM!", "#NULL!", "Err:", "#ERR")


def scan_errors(wb):
    """Teller feilverdier i alle ark i en omregnet arbeidsbok (data_only)."""
    out = {}
    for ws in wb.worksheets:
        n = 0
        for row in ws.iter_rows(values_only=True):
            for v in row:
                if isinstance(v, str) and v.startswith(FEILTEKSTER):
                    n += 1
        out[ws.title] = n
    return out


def read_results(path: Path, model: "Model"):
    wb = load_workbook(path, data_only=True)
    A = wb[S_A]
    res = {}

    def av(key, year):
        return A.cell(model.arow[key], 3 + YEARS.index(year)).value

    res["annual"] = []
    for y in YEARS:
        res["annual"].append(dict(
            year=y, clinics_open_eoy=av("open", y), popup_months=av("popm", y), scans=av("tot", y),
            revenue_mnok=av("rev", y), clinic_ebitda_mnok=av("kebitda", y), hq_mnok=av("hk", y), rnd_mnok=av("fou", y),
            hq_and_rnd_mnok=av("hkfou", y), group_ebitda_mnok=av("ebitda", y), capex_mnok=av("capex", y),
            equity_raised_mnok=av("eq", y), cash_eoy_mnok=av("cash", y), fte_eoy=av("fte", y),
            fte_kl_eoy=av("fte_kl", y), fte_hk_eoy=av("fte_hk", y), util=av("util", y), rps=av("rps", y),
            repsh=av("repsh", y), cf_pre=av("cf_pre", y), net=av("net", y), kmargin=av("kmargin", y),
            vd=av("vd", y), sb=av("sb", y), cashmin=av("cashmin", y), lease=av("cf_lease", y), cf_in=av("cf_in", y),
            fin=av("fin", y), tax=av("tax", y), da=av("da", y)))
    res["per_clinic"] = {cid: {k: [A.cell(model.arow[f"{k}_{cid}"], 3 + j).value for j in range(NY)]
                               for k in ("keb", "tot", "rev")} for cid in CLINICS}
    M = wb[S_M]
    cash = [M.cell(model.mrow["cash"], c).value for c in range(M_FIRST, M_LAST + 1)]
    dates = [M.cell(2, c).value for c in range(M_FIRST, M_LAST + 1)]
    mn = min(cash)
    idx = cash.index(mn)
    res["min_cash"] = mn
    res["min_cash_date"] = dates[idx]
    res["burn6_at_min"] = M.cell(model.mrow["burn6"], M_FIRST + idx).value
    runway = [M.cell(model.mrow["runway"], c).value for c in range(M_FIRST, M_LAST + 1)]
    ri = runway.index(min(runway))
    res["runway_min"] = runway[ri]
    res["runway_date"] = dates[ri]
    res["runway_cash"] = cash[ri]
    res["runway_burn"] = M.cell(model.mrow["burn6"], M_FIRST + ri).value
    adate = wb[S_INP].cell(model.names["inp_ADato"][1], 7).value
    pre_a = [cash[k] for k in range(len(cash)) if dates[k] < adate]
    res["min_cash_pre_a"] = min(pre_a)
    res["min_cash_pre_a_date"] = dates[cash.index(min(pre_a))]
    res["eq_total"] = sum((M.cell(model.mrow["eq_tot"], c).value or 0) for c in range(M_FIRST, M_LAST + 1))
    res["cash_2031"] = cash[dates.index(D(2031, 12, 1))]
    res["cash_2033"] = cash[-1]
    res["vd"] = sum((M.cell(model.mrow["vd_draw"], c).value or 0) for c in range(M_FIRST, M_LAST + 1))
    res["sb"] = sum((M.cell(model.mrow["sb_draw"], c).value or 0) for c in range(M_FIRST, M_LAST + 1))
    sbd = [(dates[k], M.cell(model.mrow["sb_draw"], M_FIRST + k).value) for k in range(len(dates))]
    res["sb_draws"] = [(d, v) for d, v in sbd if v and v > 1e-9]
    vdd = [(dates[k], M.cell(model.mrow["vd_draw"], M_FIRST + k).value) for k in range(len(dates))]
    res["vd_draws"] = [(d, v) for d, v in vdd if v and v > 1e-9]
    res["lease_total"] = sum((M.cell(model.mrow["l_new"], c).value or 0) for c in range(M_FIRST, M_LAST + 1))
    cum = [M.cell(model.mrow["cumpre"], c).value for c in range(M_FIRST, M_LAST + 1)]
    res["trough"] = min(cum)
    res["trough_date"] = dates[cum.index(min(cum))]
    res["cumpre_end"] = cum[-1]
    res["cumpre_2031"] = cum[dates.index(D(2031, 12, 1))]
    res["cash_series"] = cash
    E = wb[S_ET]
    ra = [r for r in range(1, 60) if E.cell(r, 1).value and str(E.cell(r, 1).value).startswith("A. Kontant")][0]
    res["need_open"] = -E.cell(ra, 3).value
    res["need_p90"] = -E.cell(ra, 4).value
    res["etablering"] = [[E.cell(r, c).value for c in range(1, 7)] for r in range(8, ra + 12)
                         if E.cell(r, 1).value]
    OE = wb[S_OE]
    res["oe"] = {k: OE.cell(r, 3).value for k, r in model.oe.items()}
    ur, sr, er = model.oe_util_rows
    res["oe_util_table"] = {lab: [OE.cell(rr, 3 + j).value for j in range(5)]
                            for lab, rr in [("util", ur), ("scans", sr), ("ebitda", er), ("margin", er + 1),
                                            ("fte", er + 2), ("ebitda_s5", model.oe_s5_row)]}
    res["oslo_open"] = wb[S_KL].cell(model.krow["open"], K_FIRST).value
    res["status"] = wb[S_KTR].cell(int(model.ktr_status.split("$")[-1]), 4).value
    for r in range(1, 220):
        if OE.cell(r, 1).value == "Break-even målinger per år (klinikk-EBITDA = 0)":
            res["oe_be"] = OE.cell(r, 3).value
            res["oe_be_pct"] = OE.cell(r + 1, 3).value
            res["oe_be_month"] = OE.cell(r + 2, 3).value
    F = wb[S_FOR]
    res["forside"] = {lab: F.cell(rr, 3).value for lab, rr in model.fs_cells.items()}
    KL = wb[S_KL]
    gates = []
    for gname, gdate, g, mrows, labs, krav in model.gate_info:
        gates.append(dict(port=gname, dato=gdate, status=KL.cell(g, 7).value,
                          deler=[dict(del_=KL.cell(rr, 1).value.strip(), verdi=KL.cell(rr, 5).value,
                                      krav=KL.cell(rr, 6).value, status=KL.cell(rr, 7).value) for rr in mrows],
                          operasjonelt=KL.cell(g, 12).value))
    res["gates"] = gates
    res["gates_fail"] = KL.cell(model.gate_fail_row, 5).value
    res["pb_inkl"] = KL.cell(model.pb_sum_rows[0], 3).value
    res["payback"] = {cid: dict(aapning=KL.cell(rr, 2).value, capex=KL.cell(rr, 3).value,
                                da3_mnd=KL.cell(rr, 4).value, da3_ebitda=KL.cell(rr, 5).value,
                                enkel_mnd=KL.cell(rr, 6).value, enkel_status=KL.cell(rr, 7).value,
                                mnd_tilgjengelig=KL.cell(rr, 8).value, akk_2033=KL.cell(rr, 9).value,
                                mnd=KL.cell(rr, 10).value, maaned=KL.cell(rr, 11).value,
                                status=KL.cell(rr, 12).value, anslag=KL.cell(rr, 13).value,
                                merknad=KL.cell(rr, 14).value)
                      for cid, rr in model.pb_rows.items()}
    K = wb[S_KTR]
    res["kontroller"] = [[K.cell(r, c).value for c in range(1, 6)] for r in range(4, K.max_row + 1)
                         if K.cell(r, 1).value or K.cell(r, 4).value]
    KP = wb[S_KAP]
    res["kapital"] = [[KP.cell(r, c).value for c in range(1, 8)] for r in range(4, KP.max_row + 1)
                      if KP.cell(r, 1).value]
    S = wb[S_SEN]
    res["sens"] = {nm: [[S.cell(r, c).value for c in range(1, 8)] for r in rows]
                   for nm, rows in [("t1", model.sens_t1), ("t2", model.sens_t2), ("t3", model.sens_t3),
                                    ("t4", model.sens_t4), ("t5", model.sens_t5)]}
    res["errors"] = scan_errors(wb)
    return res, wb


def static_from(res):
    a = {x["year"]: x for x in res["annual"]}
    fs = res["forside"]
    oe = res["oe"]
    return dict(
        oslo_open=res["oslo_open"], open_eoy=a[Y1]["clinics_open_eoy"],
        tot_2028=a[2028]["scans"], tot_2031=a[2031]["scans"], tot_2033=a[Y1]["scans"],
        rev_2028=a[2028]["revenue_mnok"], rev_2031=a[2031]["revenue_mnok"], rev_2033=a[Y1]["revenue_mnok"],
        kebitda_2029=a[2029]["clinic_ebitda_mnok"], kebitda_2031=a[2031]["clinic_ebitda_mnok"],
        kebitda_2033=a[Y1]["clinic_ebitda_mnok"],
        ebitda_2031=a[2031]["group_ebitda_mnok"], ebitda_2032=a[2032]["group_ebitda_mnok"],
        ebitda_2033=a[Y1]["group_ebitda_mnok"],
        first_pos_month=fs["Første måned med positiv konsern-EBITDA"],
        sust_pos_month=fs["Konsern-EBITDA positiv i alle måneder fra og med"],
        first_pos_year=fs["Første år med positiv konsern-EBITDA"],
        first_pos_kl_year=fs["Første år med positiv klinikk-EBITDA (sum klinikker)"],
        oe_ebitda=oe["ebitda"], oe_margin=oe["margin"], oe_be=res.get("oe_be"), oe_pb_simple=oe["pb_simple"],
        oe_pb_da3=oe["pb_da3"], oe_pb_model=oe["pb_model"], oe_pb_month=oe["pb_month"],
        pb_counts=f'{fs["Faste klinikker som oppfyller tilbakebetalingsregel (a) ≤ 36 mnd"]} / '
                  f'{fs["Faste klinikker som oppfyller tilbakebetalingsregel (b) ≤ 60 mnd (faktisk eller lineært anslag)"]} / '
                  f'{fs["Faste klinikker som oppfyller begge reglene (av inkluderte)"]} av {res["pb_inkl"]}',
        need_open=res["need_open"], need_p90=res["need_p90"], min_cash=res["min_cash"],
        min_cash_date=res["min_cash_date"], min_cash_pre_a=res["min_cash_pre_a"],
        min_cash_pre_a_date=res["min_cash_pre_a_date"], runway_min=res["runway_min"],
        runway_date=res["runway_date"], trough=res["trough"], trough_date=res["trough_date"],
        eq_total=res["eq_total"], vd=res["vd"], sb=res["sb"], cash_2031=res["cash_2031"], cash_2033=res["cash_2033"],
        gates_fail=res["gates_fail"], status=res["status"],
        popup_min=fs["Pop-up-krets: laveste klinikk-EBITDA i et kalenderår 2029-2033 (tak −1,5 MNOK, se Kontroller)"])


def set_scenario(src: Path, dst: Path, scen: str, model: "Model", overrides=None):
    wb = load_workbook(src)
    r, c = model.sel_cell
    wb[S_FOR].cell(r, c).value = scen
    for key, val in (overrides or {}).items():
        if key[0] == "inp":
            wb[S_INP].cell(model.names[key[1]][1], 4 + SCEN.index(scen)).value = val
        elif key[0] == "kl":
            wb[S_KL].cell(model.krow[key[2]], K_FIRST + CLINICS.index(key[1])).value = val
        elif key[0] == "hk":
            hr = model.hk_rows[[h[0] for h in HK].index(key[1])]
            wb[S_INP].cell(hr, 5 + YEARS.index(key[2])).value = val
    wb.save(dst)


def _json_default(o):
    return o.isoformat() if hasattr(o, "isoformat") else str(o)


def _parse_dates(obj):
    if isinstance(obj, dict):
        return {k: _parse_dates(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_parse_dates(v) for v in obj]
    if isinstance(obj, str) and len(obj) >= 10 and obj[4] == "-" and obj[7] == "-" and obj[:4].isdigit():
        try:
            return dt.datetime.fromisoformat(obj)
        except ValueError:
            return obj
    return obj


def export_csv(wb_vals, model: "Model", results=None):
    CSV_DIR.mkdir(exist_ok=True)

    def fmtv(v):
        if isinstance(v, (dt.datetime, dt.date)):
            return v.strftime("%Y-%m-%d")
        if isinstance(v, float):
            return f"{v:.4f}".rstrip("0").rstrip(".")
        return "" if v is None else v

    def dump(sheet, fname, max_col=None, min_row=1):
        ws = wb_vals[sheet]
        with open(CSV_DIR / fname, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, delimiter=";")
            for row in ws.iter_rows(min_row=min_row, max_col=max_col or ws.max_column, values_only=True):
                if all(v is None for v in row):
                    continue
                w.writerow([fmtv(v) for v in row])

    dump(S_A, "aarlig_sammendrag.csv", max_col=4 + NY)
    dump(S_OE, "oslo_enhetsokonomi.csv", max_col=7)
    dump(S_ET, "etablering_oslo.csv", max_col=6)
    dump(S_KAP, "kapital_og_eiertabell.csv", max_col=7)
    dump(S_SEN, "sensitivitet.csv", max_col=11)
    dump(S_KL, "klinikker.csv", max_col=14)
    dump(S_KTR, "kontroller.csv", max_col=5)
    dump(S_FOR, "forside_sammendrag.csv", max_col=3 + NY)
    # Månedlig konsern (utvalg)
    ws = wb_vals[S_M]
    hdr = [ws.cell(2, c).value.strftime("%Y-%m") if hasattr(ws.cell(2, c).value, "strftime") else ws.cell(2, c).value
           for c in range(M_FIRST, M_LAST + 1)]
    keys = ["g_open", "g_tot", "g_new", "g_rep", "g_rev", "g_kebitda", "hk_tot", "fou_tot", "g_ebitda", "g_da",
            "net", "cf_capex", "cf_pre", "cumpre", "eq_tot", "cf_lease", "vd_draw", "vd_bal", "sb_draw", "sb_bal",
            "cash", "runway",
            "g_fte"]
    with open(CSV_DIR / "maanedlig_konsern.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["post", "enhet"] + hdr)
        for k in keys:
            r = model.mrow[k]
            vals = [ws.cell(r, c).value for c in range(M_FIRST, M_LAST + 1)]
            w.writerow([ws.cell(r, 1).value, ws.cell(r, 2).value] +
                       [("" if v is None else (round(v, 4) if isinstance(v, float) else v)) for v in vals])
    # Månedlig per klinikk (utnyttelse, målinger, omsetning, EBITDA, FTE)
    with open(CSV_DIR / "maanedlig_klinikker.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["klinikk", "post"] + hdr)
        for cid in CLINICS:
            for k in ["util", "tot", "rev", "ebitda", "fte"]:
                r = model.mrow[(cid, k)]
                vals = [ws.cell(r, c).value for c in range(M_FIRST, M_LAST + 1)]
                w.writerow([cid, ws.cell(r, 1).value] +
                           [("" if v is None else (round(v, 4) if isinstance(v, float) else v)) for v in vals])
    # Porter per scenario
    if results:
        with open(CSV_DIR / "porter_alle_scenarioer.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, delimiter=";")
            w.writerow(["port", "beslutningsdato", "modellert del", "krav"] +
                       [f"verdi {sc}" for sc in SCEN] + [f"status {sc}" for sc in SCEN] + ["operasjonelle deler"])
            for gi, g in enumerate(results[SCEN[0]]["gates"]):
                w.writerow([g["port"], fmtv(g["dato"]), "(samlet)", ""] + [""] * len(SCEN) +
                           [results[sc]["gates"][gi]["status"] for sc in SCEN] + [g["operasjonelt"]])
                for di, d in enumerate(g["deler"]):
                    w.writerow([g["port"], fmtv(g["dato"]), d["del_"], fmtv(d["krav"])] +
                               [fmtv(results[sc]["gates"][gi]["deler"][di]["verdi"]) for sc in SCEN] +
                               [results[sc]["gates"][gi]["deler"][di]["status"] for sc in SCEN] + [""])
        with open(CSV_DIR / "aarlig_alle_scenarioer.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, delimiter=";")
            keys = ["clinics_open_eoy", "scans", "util", "revenue_mnok", "clinic_ebitda_mnok", "hq_and_rnd_mnok",
                    "group_ebitda_mnok", "net", "capex_mnok", "cf_pre", "equity_raised_mnok", "vd", "sb", "cash_eoy_mnok",
                    "fte_eoy"]
            w.writerow(["scenario", "post"] + YEARS)
            for sc in SCEN:
                for k in keys:
                    w.writerow([sc, k] + [fmtv(x[k]) for x in results[sc]["annual"]])


def run_variant(m, src_ut, tmp, scen, overrides, tag):
    src = tmp / f"krino_{tag}.xlsx"
    set_scenario(src_ut, src, scen, m, overrides)
    out = lo_recalc(src, tmp / f"out_{tag}")
    res, wbv = read_results(out, m)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kun-bygg", action="store_true", help="Bygg bare arbeidsboken")
    ap.add_argument("--recalc-skript", default=os.environ.get("KRINO_RECALC", ""),
                    help="Valgfritt: sti til recalc.py som skriver bufrede verdier inn i filen")
    args = ap.parse_args()

    static = _parse_dates(json.loads(STATISK_JSON.read_text())) if STATISK_JSON.exists() else None
    m = Model(static)
    m.build().save(UT)
    print(f"Skrev {UT}")
    if args.kun_bygg:
        return

    if not shutil.which("soffice"):
        print("soffice ikke funnet - hopper over scenariokjøring og CSV")
        return
    tmp = Path(tempfile.mkdtemp(prefix="krino_"))
    results = {}
    for sc in SCEN:
        res = run_variant(m, UT, tmp, sc, None, sc)
        results[sc] = res
        print(f"{sc}: min kontant {res['min_cash']:.1f} MNOK ({res['min_cash_date']:%Y-%m}), "
              f"trangest {res['runway_min']:.2f} mnd ({res['runway_date']:%Y-%m}), kontroll {res['status']}, "
              f"porter ikke OK {res['gates_fail']}, feilverdier {sum(res['errors'].values())}")
    statics = {sc: static_from(results[sc]) for sc in SCEN}
    var_res = {}
    for vkey, vlab, sc, ov in VARIANTS:
        var_res[vkey] = results[sc] if ov is None else run_variant(m, UT, tmp, sc, ov, vkey)
        print(f"Variant {vkey}: konsern-EBITDA {Y1} {var_res[vkey]['annual'][-1]['group_ebitda_mnok']:.1f}, "
              f"feilverdier {sum(var_res[vkey]['errors'].values())}")
    statics["varianter"] = {k: static_from(v) for k, v in var_res.items()}
    # Fjern gamle uttrekk slik at csv/ bare har filer som gjelder denne versjonen
    if CSV_DIR.exists():
        for f in CSV_DIR.iterdir():
            if f.is_file():
                f.unlink()
    CSV_DIR.mkdir(exist_ok=True)
    STATISK_JSON.write_text(json.dumps(statics, default=_json_default, indent=1, ensure_ascii=False))
    # Bygg på nytt med statiske tabeller (Base valgt)
    m2 = Model(statics)
    m2.build().save(UT)
    out = lo_recalc(UT, tmp / "final")
    res, wbv = read_results(out, m2)
    print(f"Endelig (Base): kontroll {res['status']}, feilverdier per ark {res['errors']}")
    export_csv(wbv, m2, results)
    (CSV_DIR / "resultater_base.json").write_text(json.dumps(
        {k: v for k, v in res.items() if k not in ("cash_series",)}, default=_json_default, indent=1,
        ensure_ascii=False))
    (CSV_DIR / "resultater_alle_scenarioer.json").write_text(json.dumps(
        {sc: {k: v for k, v in results[sc].items() if k not in ("cash_series",)} for sc in SCEN},
        default=_json_default, indent=1, ensure_ascii=False))
    (CSV_DIR / "varianter_prissteg.json").write_text(json.dumps(
        {k: {kk: vv for kk, vv in v.items() if kk not in ("cash_series",)} for k, v in var_res.items()
         if k not in ("base_med", "opp_med")}, default=_json_default, indent=1, ensure_ascii=False))
    if args.recalc_skript and Path(args.recalc_skript).exists():
        subprocess.run([sys.executable, args.recalc_skript, str(UT), "180"], check=False)
    print("Ferdig. CSV i", CSV_DIR)


if __name__ == "__main__":
    main()
