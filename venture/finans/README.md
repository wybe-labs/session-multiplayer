# Krino finansmodell 2027–2033 (v1.2)

Arbeidsboken `Krino_finansmodell.xlsx` er en månedlig drifts-, kontantstrøm- og kapitalmodell for Krino Group. Den dekker klinikker, hovedkontor, FoU og finansiering fra januar 2027 til desember 2033 (84 måneder). Alle tall i modellen er levende formler. Forutsetningene sporer til `BESLUTNINGER.md` v1.2 (12.12.2026) eller research-notatene 01–12 (se kolonnen «Kilde» i arkene Forutsetninger og Klinikker). Planen har sju faste klinikker i tre land (Norge, Danmark og Finland) og én pop-up-krets. Modellen går til og med 2033 uten nye åpninger etter Stavanger (aug. 2031), slik at modenheten til de sju klinikkene vises (BESLUTNINGER v1.2 §8 og §12 #14–15).

Tallene i denne filen er hentet fra Base-scenariet etter omregning i LibreOffice 24.2. Beløp er i MNOK og løpende kroner med mindre noe annet står. Kostnader og utbetalinger er negative.

## Filer

| Fil | Innhold |
|---|---|
| `Krino_finansmodell.xlsx` | Modellen. Ti ark: Forside, Forutsetninger, Klinikker, Månedlig, Årlig, Oslo_enhet, Etablering_Oslo, Kapital, Sensitivitet og Kontroller |
| `bygg_modell.py` | Generatoren. Bygger arbeidsboken på nytt, kjører alle tre scenarioer og fem ekstra varianter i LibreOffice, fyller de statiske tabellene og eksporterer CSV |
| `csv/` | Uttrekk fra omregnede kopier: årlig sammendrag (Base og alle scenarioer), månedlig konsern, månedlig per klinikk, Oslo-enhetsøkonomi, etableringsbudsjett, kapital og eiertabell, sensitivitet, klinikkplan med porter og tilbakebetaling, porter for alle scenarioer, kontroller, Forside-sammendrag og resultater i JSON (`resultater_base.json`, `resultater_alle_scenarioer.json`, `scenarioresultater.json` og `varianter_prissteg.json`, som tross navnet holder alle variantene i tabell 6). Mappen tømmes og skrives på nytt ved hver kjøring |

## Slik bruker du modellen

1. Åpne `Krino_finansmodell.xlsx` og velg scenario i den gule cellen på Forside (Base, Nedside eller Oppside). Alle ark regnes om.
2. Globale forutsetninger ligger i Forutsetninger. Kolonne D–F holder verdiene per scenario, og kolonne G er aktiv verdi. Formlene bruker navngitte celler (for eksempel `inp_Listepris`, `inp_NyListe2029`, `inp_BBelop` og `inp_ReinvMnd`). Hovedkontor- og FoU-tabellen har ett scenarioflagg per rolle (kolonne M–O, aktivt flagg i P), slik at utrullingsrollene kan slås av i Nedside.
3. Klinikkplanen (åpningsdato, suiter, capex, reinvestering, lokal pris, lønns- og leieindeks, areal, bemanning før åpning og scenarioflagg) ligger i Klinikker, med én kolonne per klinikk. Pop-up-oppholdene, porttabellen og tilbakebetaling per klinikk ligger nederst i samme ark.
4. Månedlig er motoren. Den har én blokk per klinikk som ender i klinikk-EBITDA, og deretter konsern, finansiering (inkludert venturelån og standby-fasilitet), skatt, kontantstrøm og balanse. Blokkene kan foldes sammen.
5. Kontroller skal vise «ALT OK».
6. Slik bygger du modellen på nytt: `python3 bygg_modell.py`. Det krever `openpyxl` og LibreOffice (`soffice`). Valget `--kun-bygg` hopper over LibreOffice, og `--recalc-skript <sti>` skriver bufrede verdier inn i filen.

Fargekoder: blå tekst er input, svart er formel, gul celle er scenariovelgeren, og brun tekst er statiske tall fra Python (tabell 6 og 7 i Sensitivitet).

## Endringer fra v1.0 til v1.1

**Forutsetninger (BESLUTNINGER v1.1 §12):**

| # | Endring | I modellen |
|---|---|---|
| 1 | Prissteg | `inp_NyListe2029` = 4 990 kr fra 1.1.2029 i Base, 5 290 i Oppside og 0 i Nedside (bare KPI). Alle segmentpriser skaleres med listeprisen |
| 2 | Legeminutter | 22 (20 samtale + 2 forberedelse) |
| 3 | Vertminutter | 12 per kunde |
| 4 | Lab | 500 kr i Base og Oppside, 700 kr i Nedside. Variabel kost 1 299 kr per måling i 2027-kroner |
| 5 | Opptrapping | Lineær per driftsmåned. `inp_Ramp12` = 2 × snitt år 2 − år 3 og `inp_RampStart` = 2 × snitt år 1 − `inp_Ramp12`. Base: 25 % i driftsmåned 1, 65 % i måned 12 og 85 % fra måned 24 (snitt 45 / 75 / 85 %). Nedside: 22,5 / 58,5 / 76,5 %. Oppside: 38 / 72 / 88 %. Pop-up bruker fortsatt `inp_PopupUtn` |
| 6 | Porter | Porttabellen er bygget på nytt etter §3, §8 og §9, målt på beslutningsdatoen (se Porter) |
| 7 | Seed og standby | Seed 81 (45 + 36) er nå besluttet. Standby-fasiliteten på 30 MNOK er modellert som siste skanse |
| 8 | Series B | €30 m ≈ 320 MNOK, pre-money 2 250 (endret igjen i v1.2) |
| 9 | København | Lokal listepris DKK 3 950 inkl. moms |
| 12 | Horisont | 84 måneder til og med des. 2033. Hovedkontoret har 2031-nivå i 2032–33. FoU 2032–33: ISO/MDR 1,0 og sensor 2,0 MNOK per år. Pop-up-opphold i Stavanger i 2032 og 2033 (endret i v1.2) |
| 13 | Nedside | Portstyrt: bare Oslo Majorstuen (heller ikke pop-up), utrullingsrollene i HK og sensor-FoU slått av, innsideforlengelse på 100 MNOK i juni 2029 (pre-money 250) og ingen Series B. Venturelånet kan trekkes |

Punkt 10 (klinikktall) var allerede fulgt i v1.0, og punkt 11 (fastlegebrev) har ingen økonomisk effekt i modellen.

**Nytt i modellen:** standby-fasilitet i Månedlig og Kapital, dypeste akkumulerte kontantstrøm før finansiering, første måned og første år med positiv konsern-EBITDA, Oslo-tilbakebetaling som måned, nye nøkkeltall for 2032–33 på Forside og i scenariotabellen, sensitivitet for prissteget (tabell 3 og 6), porttabell for alle scenarioer i `csv/porter_alle_scenarioer.csv` og tilbakebetaling per klinikk nederst i Klinikker (lagt til i revisjonen, se `../qa/MODELL-REVISJON-v1.1.md`).

**Effekt i Base:**

| Nøkkeltall (Base) | v1.0 | v1.1 |
|---|---|---|
| Oslo klinikk-EBITDA ved moden drift | 2,7 (4,6 %) | **9,5 (14,6 %)** |
| Oslo break-even (målinger per år) | 10 377 | 8 261 |
| Oslo enkel tilbakebetaling | 110 mnd. | 31,9 mnd. |
| Omsetning 2031 | 314,7 | 347,1 |
| Klinikk-EBITDA 2031 | −28,8 | 10,7 |
| Konsern-EBITDA 2031 | −87,1 | −48,2 |
| Akkumulert kontantstrøm før finansiering 2027–2031 | −441,8 | −376,4 |
| Egenkapital hentet | 1 011 | 681 |
| Kontanter des. 2031 | 605,7 | 331,7 |
| Trangeste punkt i måneder brenning (nov. 2028) | 3,1 | 3,4 |
| Modellerte portdeler som ikke er nådd | pop-up, Series A og Series B | 0 av 16 |

## Endringer fra v1.1 til v1.2

**Forutsetninger (BESLUTNINGER v1.2 §12):**

| # | Endring | I modellen |
|---|---|---|
| 14–15 | Klinikk nr. 7: Dublin → Stavanger (fast), aug. 2031. Tre land | Kolonnen DUB heter nå STV i alle ark. NOK, pris = `inp_RefListe`, valutakurs 1, ingen dansk moms og ingen fradrag for inngående moms, mva på husleie som i Norge, lønnsindeks 1,00 og leieindeks 0,55. Leieindeksen er samme grunnlag som Bergen (notat 09 §5.1). Notatet har ikke leietall for Stavanger, så dette er et estimat. 450 m², ombygging 14,5 + utstyr 6,5 = 21 MNOK, compliance 0,3, lansering 1,5, rekruttering 0,6, ingen landssjef og formatet «Standard». Med i Base og Oppside, ikke i Nedside |
| 16 | Series B €20 m | `inp_BBelop` = 215 MNOK i mai 2030 («Series B - beløp (EUR 20 m)»), pre-money 2 250. Nedside har fortsatt ingen Series B |
| 17 | Reinvestering | `inp_ReinvMnd` = 60 og `inp_ReinvAndel` = 100 %. Hver klinikk og pop-up-settet kjøper det effektive utstyret på nytt i driftsmåned 61, med samme mva-behandling og leasingandel (24 %). Innen horisonten gjelder det Oslo Majorstuen i nov. 2032 (7,4 MNOK) og pop-up-settet i aug. 2033 (5,0). Det gir egne rader for capex, avskrivning over 60 mnd. og ny leasing i hver klinikkblokk, og en egen rad «herav reinvestering utstyr» i konsernet, i Årlig og på Forside |
| 18 | Tilbakebetalingsregel | (a) enkel tilbakebetaling på klinikk-EBITDA i driftsår 3 mot ≤ 36 mnd. og (b) akkumulert tilbakebetaling fra åpning mot ≤ 60 mnd. Begge vises i tabellen nederst i Klinikker og i Oslo_enhet. Nye inputs: `inp_PBDriftsaar` = 3, `inp_PBEnkelMaal` = 36 og `inp_PBAkkMaal` = 60 (se Tilbakebetaling per klinikk) |
| 19 | København-pris | DKK 3 950 er prisnivå 2027 og følger prisstigen. Det er slik modellen allerede regnet. Varianten med DKK 3 950 som pris ved åpning er beholdt som sensitivitet |
| 20 | §3-tekst | «Omtrent halvparten» stemmer med modellen (4,8 mot 9,5 MNOK). Avviket fra v1.1 er borte |
| 21 | Nedside | Styrevedtak innen 31.03.2029 om restrukturering, salg eller avvikling. Det er ikke modellert. Nedside er fortsatt «ingen handling»-banen, slik §11 beskriver den |
| 22 | Pop-up etter 2031 | Oppholdene til og med Stavanger mars 2031 er uendret. Deretter Kristiansand sep. 2031, Tromsø mars 2032, Kristiansand sep. 2032, Tromsø mars 2033 og Kristiansand sep. 2033 |

**Port for klinikk nr. 7** (des. 2030): pop-up-oppholdene i Stavanger har ≥ 65 % belegg, og Series B er lukket. Den erstatter Dublin-porten. Porttabellen har nå 17 modellerte deler.

**Nytt i modellen:** reinvesteringsrader og en kontroll for at reinvesteringen i Månedlig er lik summen per klinikk i Klinikker, tilbakebetalingstabellen med begge reglene og telling av faste klinikker som når (a), (b) og begge (Klinikker og Forside), og to nye statiske varianter i tabell 6: Base uten reinvestering og Base uten Series B.

**Effekt i Base:**

| Nøkkeltall (Base) | v1.1 | v1.2 |
|---|---|---|
| Faste klinikker i drift ved utgangen av 2033 | 7 i fire land (med Dublin) | 7 i tre land (med Stavanger) |
| Omsetning 2031 / 2033 | 347,1 / 498,4 | 347,6 / 501,6 |
| Klinikk-EBITDA 2031 / 2033 | 10,7 / 65,7 | 14,7 / 72,4 |
| Klinikk nr. 7, klinikk-EBITDA 2031 / 2033 | Dublin −12,9 / 3,8 | Stavanger −8,9 / 10,5 |
| Hovedkontor + FoU 2033 | −65,8 | −63,5 (én landssjef mindre) |
| Konsern-EBITDA 2031 / 2032 / 2033 | −48,2 / −11,8 / −0,05 | **−42,1 / −4,1 / 8,9** |
| Første måned / første år med positiv konsern-EBITDA | des. 2032 / ikke innen 2033 | **juni 2032 / 2033** |
| Capex 2032 / 2033 (reinvestering) | 0 / 0 | −7,4 / −5,0 |
| Egenkapital hentet | 681 | 576 |
| Kontanter des. 2031 / des. 2033 | 331,7 / 326,9 | 234,2 / 232,3 |
| Dypeste akk. kontantstrøm før finansiering | −389,9 (juli 2033) | −377,5 (nov. 2032) |
| Leasing i sum 2027–33 / gjeld ved utgangen av 2033 | 13,2 / 3,4 | 16,0 / 5,9 |
| Oslo enkel tilbakebetaling / akkumulert | 31,9 mnd. / 52 mnd. mot mål 36 (IKKE OK) | 22,4 mnd. på driftsår 3 (OK) / 52 mnd. mot mål 60 (OK) |
| Modellerte portdeler som ikke er nådd | 0 av 16 | 0 av 17 |
| Nedside: færrest måneder brenning | 1,5 (juli 2033) | 1,1 (juli 2033) |

Oslo-enhetsøkonomien, etableringsbudsjettet og sensitivitetstabell 1–5 er uendret. Founderens hurtigtest (punkt 1 og 4, uten reinvestering) ga konsern-EBITDA på ca. −42,1 / −4,1 / +8,9 MNOK i 2031–2033 og ca. 242 MNOK i kassen i des. 2033. Varianten «Base uten reinvestering» i tabell 6 gir −42,08 / −4,13 / 8,87 og 242,4 MNOK, altså samme tall. Med reinvestering er kassen 232,3 MNOK, 10,2 MNOK lavere og ikke 12,4. Forskjellen er leasingen: 24 % av utstyret leases. Regnestykket er capex −12,40, ny leasing +2,98, avdrag −0,39, leasingrente −0,19 og tapt innskuddsrente −0,15, til sammen −10,15 MNOK. Skatten er 0 i begge.

## Årstabell (Base)

| MNOK | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 |
|---|---|---|---|---|---|---|---|
| Faste klinikker i drift ved årsslutt | 1 | 1 | 3 | 5 | 7 | 7 | 7 |
| Pop-up, aktive måneder | 0 | 5 | 7 | 6 | 6 | 6 | 6 |
| Målinger | 1 120 | 9 112 | 19 492 | 41 223 | 70 419 | 91 021 | 97 487 |
| Utnyttelse av teoretisk kapasitet (ekskl. pilot) | 27 % | 52 % | 59 % | 61 % | 65 % | 77 % | 82 % |
| Andel gjentak av målinger | 0 % | 6 % | 20 % | 23 % | 30 % | 42 % | 55 % |
| Omsetning | 3,7 | 39,0 | 92,9 | 200,8 | 347,6 | 459,6 | 501,6 |
| Omsetning per måling (kr) | 3 295 | 4 279 | 4 766 | 4 872 | 4 936 | 5 049 | 5 145 |
| Klinikk-EBITDA (sum klinikker) | −9,9 | −6,2 | −10,0 | −9,6 | 14,7 | 56,7 | 72,4 |
| Hovedkontor + FoU | −13,2 | −22,0 | −36,8 | −49,7 | −56,8 | −60,8 | −63,5 |
| **Konsern-EBITDA** | **−23,1** | **−28,2** | **−46,9** | **−59,3** | **−42,1** | **−4,1** | **8,9** |
| Årsresultat | −22,8 | −32,0 | −50,2 | −69,5 | −61,3 | −25,8 | −12,7 |
| Capex | −25,1 | −10,8 | −44,3 | −57,1 | −24,2 | −7,4 | −5,0 |
| herav reinvestering utstyr (etter 5 år) | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | −7,4 | −5,0 |
| Kontantstrøm før finansiering | −49,4 | −40,0 | −92,4 | −117,7 | −65,9 | −11,1 | 4,3 |
| Egenkapital hentet | 91 | 270 | 0 | 215 | 0 | 0 | 0 |
| **Kontanter ved årsslutt** | **46,3** | **277,6** | **192,2** | **296,4** | **234,2** | **225,6** | **232,3** |
| FTE ved årsslutt (klinikk + HK) | 22,5 | 30,0 | 67,2 | 117,1 | 141,7 | 151,5 | 153,8 |
| herav hovedkontor | 9,0 | 10,5 | 18,9 | 23,8 | 25,5 | 25,5 | 25,5 |

**Klinikk-EBITDA per klinikk (Base):**

| MNOK | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 |
|---|---|---|---|---|---|---|---|
| Oslo Majorstuen | −9,9 | −4,6 | 8,9 | 14,5 | 15,4 | 15,8 | 16,1 |
| Pop-up-krets | – | −1,6 | −1,5 | −1,2 | −1,3 | −1,3 | −1,3 |
| Oslo Vika | – | – | −10,7 | 3,9 | 9,3 | 10,2 | 10,5 |
| Bergen | – | – | −6,7 | −0,8 | 9,3 | 11,8 | 12,3 |
| København | – | – | – | −14,6 | 1,2 | 6,0 | 6,7 |
| Helsinki | – | – | – | −8,1 | −4,1 | 3,7 | 5,8 |
| Trondheim | – | – | – | −3,2 | −6,1 | 7,9 | 11,8 |
| Stavanger | – | – | – | – | −8,9 | 2,6 | 10,5 |
| **Sum** | **−9,9** | **−6,2** | **−10,0** | **−9,6** | **14,7** | **56,7** | **72,4** |

Hovedkontoret består av lønn, landssjefer, annen drift og sentral merkevare. Det koster 13,2 / 18,5 / 32,8 / 46,7 / 53,8 / 57,8 / 60,5 MNOK i 2027–2033. Det er mindre enn i v1.1 fra 2030, fordi Stavanger ikke trenger landssjef. FoU og regulatorisk program koster 0 / 3,5 / 4,0 / 3,0 / 3,0 / 3,0 / 3,0 MNOK. Oslo Majorstuen har suite nr. 5 fra september 2029, og derfor er klinikk-EBITDA 14,5 MNOK i 2030, mot 9,5 MNOK i enhetsanalysen med 4 suiter. Reinvesteringen påvirker ikke klinikk-EBITDA, bare avskrivninger, renter og kontantstrøm.

### Break-even

| | Base | Nedside | Oppside |
|---|---|---|---|
| Første måned med positiv konsern-EBITDA | juni 2032 | ikke innen 2033 | aug. 2031 |
| Positiv konsern-EBITDA i alle måneder fra og med | aug. 2033 | ikke innen 2033 | aug. 2033 |
| Første år med positiv konsern-EBITDA | **2033** | ikke innen 2033 | 2032 |
| Første år med positiv klinikk-EBITDA (sum klinikker) | 2031 | ikke innen 2033 | 2029 |
| Konsern-EBITDA 2032 / 2033 | −4,1 / 8,9 | −38,8 / −40,2 | 35,3 / 47,7 |

Base går i pluss for et helt år i 2033, med 8,9 MNOK. Klinikk-EBITDA er da 72,4 MNOK, og hovedkontor og FoU koster 63,5 MNOK. Første positive måned er juni 2032 (0,08 MNOK). Fra august 2032 er konsern-EBITDA positiv i alle måneder unntatt juli 2033 (−2,6 MNOK, sesongfaktor 0,7). Årsresultatet er fortsatt negativt i 2033 (−12,7 MNOK) etter avskrivninger på 26,0 MNOK.

## Oslo Majorstuen: enhetsøkonomi ved moden drift

Arket Oslo_enhet regner på Oslo-standarden fra BESLUTNINGER v1.2 §4: 4 suiter med 45-minutters slot, 16 104 målinger i teoretisk kapasitet og 85 % utnyttelse. Med sesongfaktor 0,975 (juli 0,7) gir det 13 346 målinger i året. Pris-, lønns- og kostnadsnivået er 2030 (driftsår 3), med prisnivå 1,1447 (prissteget til 4 990 kr og KPI). Andelen gjentak er 44,2 % og hentes fra modellens Oslo-klinikk i 2030.

| Per måling (kr, 2030-nivå) | Beløp |
|---|---|
| Snittpris ny betalende kunde (miks) | 4 844 |
| Medlemspris (gjentak) | 4 338 |
| Realisert snittpris per måling | 4 620 |
| Følgetjenester netto etter 40 % varekost | 137 |
| Variabel kostnad (1 299 kr i 2027 + KPI) | −1 419 |
| **Dekningsbidrag** | **3 338** |
| CAC (700 kr + KPI, 55,8 % nye kunder) | −427 |
| **Bidrag etter CAC** | **2 911** |
| Klinikklønn (17,5 FTE) | −1 685 |
| Kurs for leger | −8 |
| Husleie inkl. mva-effekt | −216 |
| Annen drift (service, renhold, compliance) | −294 |
| **Klinikk-EBITDA per måling** | **708** |

| Moden drift, 4 suiter (MNOK/år) | Beløp |
|---|---|
| Omsetning (målinger + følgetjenester) | 64,7 |
| Variable kostnader inkl. varekost følgetjenester | −20,2 |
| Markedsføring (CAC) | −5,7 |
| Klinikklønn | −22,5 |
| Kurs (leger) | −0,1 |
| Husleie inkl. mva-effekt | −2,9 |
| Annen klinikkdrift | −3,9 |
| **Klinikk-EBITDA** | **9,5 (14,6 %)** |

**Bemanning ved moden drift:** 7,7 sykepleiere, 3,3 leger, 3,0 verter, 2,6 bioingeniører/helsesekretærer og 1 klinikksjef, til sammen 17,5 FTE (17,49). Det stemmer med «ca. 17,5 FTE» i BESLUTNINGER v1.2 §4. Kontrollraden i Forutsetninger viser samme tall som årssnitt etter sesong.

| Moden drift (MNOK/år) | 60 % | 70 % | 80 % | 85 % (Base) | 90 % |
|---|---|---|---|---|---|
| Målinger per år | 9 421 | 10 991 | 12 561 | 13 346 | 14 131 |
| Klinikk-EBITDA, 4 suiter | 2,9 | 5,9 | 8,3 | **9,5** | 10,6 |
| Klinikk-EBITDA-margin | 6,4 % | 11,1 % | 13,6 % | 14,6 % | 15,5 % |
| FTE i klinikken | 13,9 | 15,1 | 16,7 | 17,5 | 18,3 |
| Klinikk-EBITDA med suite nr. 5 | 6,6 | 9,6 | 12,6 | 14,0 | 15,5 |

- **Break-even for klinikken (før HK):** 8 261 målinger i året, ca. 688 i måneden. Det er 51,3 % av teoretisk kapasitet.
- **Enkel tilbakebetaling, enhetsanalysen:** Capex for 4 suiter er 25,15 MNOK. På moden EBITDA (9,5 MNOK) tar tilbakebetalingen 31,9 måneder.
- **(a) Enkel tilbakebetaling i modellen (§8, mål ≤ 36 mnd.):** Capex inkludert suite nr. 5 er 26,65 MNOK. Klinikk-EBITDA i driftsår 3 (nov. 2029–okt. 2030, med suite nr. 5) er 14,26 MNOK. Det gir **22,4 måneder** (OK).
- **(b) Akkumulert tilbakebetaling fra åpning (§8, mål ≤ 60 mnd.):** Akkumulert klinikk-EBITDA fra januar 2027 (inkludert kostnader før åpning) minus capex blir positiv i måned 52, det vil si **februar 2032** (OK). I v1.1 ble samme tall målt mot 36 måneder og var IKKE OK.
- I Nedside er moden Oslo-EBITDA −8,3 MNOK (−17,2 %), og klinikken når ikke break-even innen kapasiteten. Ingen av reglene nås. I Oppside er den 14,6 MNOK (20,7 %), break-even er 7 443 målinger, enkel tilbakebetaling er 20,7 måneder i enhetsanalysen og 15,4 måneder på driftsår 3, og akkumulert tilbakebetaling er 39 måneder (januar 2031).

## Etableringsbudsjett Oslo (arket Etablering_Oslo, Base)

| Post (MNOK) | Til åpning 1.11.2027 | Til P90 (t.o.m. feb. 2028) | Referanse |
|---|---|---|---|
| Ombygging netto etter TI | −16,50 | −16,50 | 16,5 (BESLUTNINGER v1.2 §5) |
| Medisinsk utstyr og IT (4 suiter) | −7,40 | −7,40 | 7,4 (BESLUTNINGER v1.2 §5) |
| App og plattform, eksternt kjøp | −1,25 | −1,25 | 1,25 (BESLUTNINGER v1.2 §5) |
| Bankgaranti (6 mnd. husleie) | −1,20 | −1,20 | 1,2 (BESLUTNINGER v1.2 §8) |
| Lønn før åpning (til åpning: HK 9,11 + klinikk 2,38; til P90: HK 13,66 + klinikk 7,57) | −11,49 | −21,23 | 12,1 (notat 08 §2.1) |
| Rekruttering og kurs | −1,21 | −1,23 | 1,2 (notat 06 §10.5) |
| Markedsføring (venteliste og lansering) | −2,33 | −3,53 | 2,8 for hele 2027 (BESLUTNINGER v1.2 §7) |
| Compliance-etablering | −1,50 | −1,50 | 1,5 (notat 08 §2.1) |
| Husleie etter 5 mnd. leiefritt | −0,66 | −1,55 | |
| Annen klinikkdrift | 0,00 | −1,21 | |
| HK annen drift | −1,50 | −2,25 | |
| FoU og regulatorisk program | 0,00 | −0,58 | |
| Omsetning (pilot: 400 x 2 490 kr, deretter drift) | 1,00 | 7,38 | 1,0 (BESLUTNINGER v1.2 §3) |
| Variable kostnader | −0,52 | −2,68 | |
| **A. Kontantbehov før finansiering** | **−44,56** | **−54,75** | |
| Leasing netto og renter | 2,62 | 2,79 | |
| **B. Netto behov som må dekkes med egenkapital og lån** | **−41,94** | **−51,96** | |
| Bro, seed og IN-lån hentet i perioden | 93,0 | 93,0 | |
| Kontanter ved periodens slutt | 51,06 | 41,04 | |

Etableringsbudsjettet er uendret fra v1.1. Til P90 er omsetningen lavere enn i v1.0 (7,38 mot 10,37 MNOK), fordi den lineære opptrappingen starter på 25 % i første driftsmåned. I Nedside åpner Oslo 1.2.2028 (P90), og kontantbehovet blir 49,5 MNOK til åpning og 52,7 MNOK til P90. I Oppside er tallene 44,6 og 53,2 MNOK.

## Finansiering og laveste kontantbeholdning

| Kilde | Dato | MNOK | Pre-money (forutsetning) | Post-money |
|---|---|---|---|---|
| Bro (konvertibel, 20 % rabatt) | jan. 2027 | 10 | – | – |
| Seed transje 1 / transje 2 | feb. / mai 2027 | 45 / 36 | 130 | 223,5 |
| Innovasjon Norge oppstartslån | apr. 2027 | 2 | – | – |
| Leasing, IT og felles utstyr (60 mnd., 9 %), inkl. reinvestering | ved hver utstyrsleveranse | 16,0 i sum 2027–33 | – | – |
| Series A (€25 m) | des. 2028 | 270 | 700 | 970 |
| Series B (€20 m) | mai 2030 | 215 | 2 250 | 2 465 |
| **Sum egenkapital** | | **576** | | |
| Venturelån (ramme 80, trekkes fra 2029 når kassen ellers < 20) | – | 0 trukket | – | – |
| Standby-fasilitet (30, fra feb. 2027, siste skanse under 5) | – | 0 trukket | – | – |

- **Laveste kontantbeholdning:** 9,3 MNOK i januar 2027, da bare broen er kommet inn. Det er også laveste punkt før Series A.
- **Trangeste punkt målt i brenning:** **november 2028**, rett før Series A. Kontantene er da 12,5 MNOK og brenningen 3,7 MNOK i måneden (snitt siste 6 mnd.), som gir **3,4 måneder** i kassen. Kravet i BESLUTNINGER v1.2 §9 er minst 3 måneder.
- **Series B:** Kassen er 156,1 MNOK i april 2030, rett før runden, og 363,6 MNOK i mai 2030. Etter runden er den aldri under 224,6 MNOK (november 2032, måneden for reinvesteringen i Oslo).
- **Største finansieringsbehov:** Akkumulert kontantstrøm før finansiering er på sitt dypeste i november 2032 med −377,5 MNOK. Den er −365,4 MNOK ved utgangen av 2031 og −372,3 MNOK ved utgangen av 2033.
- **Kontanter:** 234,2 MNOK ved utgangen av 2031 og 232,3 MNOK ved utgangen av 2033. Verken venturelånet eller standby-fasiliteten trekkes i Base. Gjeld ved utgangen av 2033 (leasing og IN-lån) er 5,9 MNOK.

| Laveste kontanter og brenning | Base | Nedside | Oppside |
|---|---|---|---|
| Laveste kontantbeholdning (MNOK) | 9,3 (jan. 2027) | 5,0 (fra juni 2033) | 9,3 (jan. 2027) |
| Laveste kontanter før Series A / forlengelse | 9,3 (jan. 2027) | 9,7 (jan. 2027) | 9,3 (jan. 2027) |
| Færrest måneder brenning | 3,4 (nov. 2028) | **1,1 (juli 2033)** | 4,9 (nov. 2028) |
| Kontanter / brenning i den måneden | 12,5 / −3,7 | 5,0 / −4,6 | 16,8 / −3,4 |
| Dypeste akk. kontantstrøm før finansiering | −377,5 (nov. 2032) | −278,3 (des. 2033) | −292,9 (juli 2031) |
| Venturelån / standby trukket | 0 / 0 | 80,0 / 28,7 | 0 / 0 |

**Eiertabell (fullt utvannet, indikativ, Base):**

| Eier | Etter seed | Etter Series A | Etter Series B |
|---|---|---|---|
| Gründere | 48,2 % | 32,2 % | 29,4 % |
| ESOP (10 % etter seed, fylt opp til 12 % i A) | 10,0 % | 12,0 % | 11,0 % |
| Bro-investorer | 5,6 % | 3,7 % | 3,4 % |
| Seed-investorer | 36,2 % | 24,2 % | 22,1 % |
| Series A | – | 27,8 % | 25,4 % |
| Series B | – | – | 8,7 % |

Med Series B på €20 m (215 MNOK på pre-money 2 250, post-money 2 465) tar B-investorene 8,7 %, og gründerne eier 29,4 % etter B. Gründerandelen er verdt 724,5 MNOK på post-money (indikativt). Det er samme beløp som i v1.1, fordi verdien er gründerandelen etter A ganger pre-money for B, og den avhenger ikke av B-beløpet.

**Nedside:** Innsideforlengelsen på 100 MNOK i juni 2029 tas inn på pre-money 250 og post-money 350, altså 28,6 % til investorene i forlengelsen. Etter den eier gründerne 31,8 %, ESOP 12,0 %, bro-investorene 3,7 % og seed-investorene 23,9 %. Egenkapitalen blir 191 MNOK. Venturelånet trekkes med 22,8 MNOK i 2029, 0,5 i 2031, 44,4 i 2032 og 12,3 i januar–februar 2033, og rammen på 80 MNOK er brukt opp i februar 2033. Det er to måneder før v1.1, fordi utstyret i Oslo byttes i februar 2033 (7,4 MNOK, Oslo åpnet feb. 2028 i Nedside). Standby-fasiliteten trekkes deretter med 28,7 MNOK i juni–desember 2033. Gjelden ved utgangen av 2033 er 110,2 MNOK. Etter BESLUTNINGER v1.2 §11 og §12 #21 skal styret vedta restrukturering, salg eller avvikling innen 31.03.2029 hvis porten for Series A ikke nås. Modellen viser «ingen handling»-banen og er ikke en plan.

## Scenarioer

Scenariotabellen ligger som statisk tabell 7 i Sensitivitet, beregnet i Python/LibreOffice.

| Nøkkeltall | Base | Nedside | Oppside |
|---|---|---|---|
| Åpning Oslo | nov. 2027 | feb. 2028 | nov. 2027 |
| Faste klinikker ved utgangen av 2033 | 7 | 1 | 7 |
| Målinger 2028 / 2031 / 2033 | 9 112 / 70 419 / 97 487 | 5 981 / 12 012 / 12 012 | 10 676 / 77 072 / 101 182 |
| Omsetning 2028 / 2031 / 2033 | 39,0 / 347,6 / 501,6 | 21,8 / 49,0 / 51,6 | 45,6 / 399,1 / 548,5 |
| Klinikk-EBITDA 2029 / 2031 / 2033 | −10,0 / 14,7 / 72,4 | −10,6 / −7,2 / −7,3 | 2,7 / 53,8 / 112,1 |
| Konsern-EBITDA 2031 / 2032 / 2033 | −42,1 / −4,1 / 8,9 | −37,9 / −38,8 / −40,2 | −4,0 / 35,3 / 47,7 |
| Første måned med positiv konsern-EBITDA | juni 2032 | ikke innen 2033 | aug. 2031 |
| Første år med positiv konsern-EBITDA | 2033 | ikke innen 2033 | 2032 |
| Oslo klinikk-EBITDA, moden drift | 9,5 (14,6 %) | −8,3 (−17,2 %) | 14,6 (20,7 %) |
| Oslo break-even (målinger per år) | 8 261 | ikke innen kapasiteten | 7 443 |
| Oslo tilbakebetaling: enhetsanalyse / (a) driftsår 3 / (b) akkumulert | 31,9 / 22,4 mnd. / 52 mnd. (feb. 2032) | ingen / ingen / ikke innen des. 2033 | 20,7 / 15,4 mnd. / 39 mnd. (jan. 2031) |
| Faste klinikker som når (a) / (b) / begge | 5 / 3 / 3 av 7 | 0 / 0 / 0 av 1 | 7 / 4 / 4 av 7 |
| Kontantbehov til åpning / til P90 | 44,6 / 54,7 | 49,5 / 52,7 | 44,6 / 53,2 |
| Færrest måneder brenning | 3,4 (nov. 2028) | **1,1 (juli 2033)** | 4,9 (nov. 2028) |
| Dypeste akk. kontantstrøm før finansiering | −377,5 (nov. 2032) | −278,3 (des. 2033) | −292,9 (juli 2031) |
| Egenkapital / venturelån / standby | 576 / 0 / 0 | 191 / 80,0 / 28,7 | 576 / 0 / 0 |
| Kontanter des. 2031 / des. 2033 | 234,2 / 232,3 | 20,0 / 5,0 | 316,2 / 397,3 |
| Modellerte portdeler som ikke er nådd | 0 | 17 av 17 | 0 |
| Kontrollstatus | ALT OK | SJEKK (bare kravet om 3 mnd. brenning) | ALT OK |

| Nedside / Oppside (MNOK) | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 |
|---|---|---|---|---|---|---|---|
| Nedside: omsetning | 0,0 | 21,8 | 41,1 | 48,3 | 49,0 | 50,2 | 51,6 |
| Nedside: konsern-EBITDA | −20,0 | −37,1 | −36,2 | −36,8 | −37,9 | −38,8 | −40,2 |
| Nedside: kontanter ved årsslutt | 52,6 | 13,1 | 98,7 | 60,1 | 20,0 | 20,0 | 5,0 |
| Oppside: omsetning | 5,0 | 45,6 | 109,5 | 234,6 | 399,1 | 509,5 | 548,5 |
| Oppside: konsern-EBITDA | −22,2 | −24,6 | −34,4 | −34,4 | −4,0 | 35,3 | 47,7 |
| Oppside: kontanter ved årsslutt | 47,1 | 282,1 | 209,4 | 339,0 | 316,2 | 349,0 | 397,3 |

- **Base:** BESLUTNINGER v1.2 slik den står, med prissteg til 4 990 kr fra 1.1.2029, lineær opptrapping 25 → 65 → 85 %, alle åpninger på datoene i §8 (Stavanger fast i aug. 2031), Series B på 215 MNOK og reinvestering av utstyr etter 5 år.
- **Nedside (portstyrt, §12 #13):**
  - Priser: 3 990 kr (fallback ved prisporten) og ingen prissteg, bare KPI. De øvrige prisene følger notat 08 §2.1: medlem 3 390, grunnlegger 3 290, Sammen 7 190, B2B 3 200 og forsikring 3 400.
  - Volum −10 % (lineær opptrapping 22,5 → 58,5 → 76,5 %).
  - Kostnader: lab 700 kr og CAC 1 200 kr.
  - Tidsplan: Oslo åpner 1.2.2028 (P90), og suite nr. 5 bygges ikke. Utstyret i Oslo byttes i februar 2033.
  - Utrulling: Portene nås ikke (se Porter), så bare Oslo Majorstuen er med. Pop-up, Vika, Bergen, København, Helsinki, Trondheim og Stavanger utgår.
  - Hovedkontor: Growth, B2B ut over første selger, CFO/COO, People/HR, utrullingsleder, hudlege-hub og Krino Academy er slått av. Sensor-FoU er slått av, mens ISO/MDR beholdes.
  - Kapital: innsideforlengelse på 100 MNOK i juni 2029 i stedet for Series A, og ingen Series B. Venturelånet og deretter standby-fasiliteten trekkes.
  - Styrevedtaket innen 31.03.2029 (§11) er ikke modellert.
- **Oppside:**
  - Opptrapping 55 / 80 / 88 % i snitt (lineær 38 → 72 → 88 %) og pop-up-utnyttelse 80 %.
  - B2B 20 % av nye kunder fra 2029.
  - Listepris 5 290 kr fra 1.1.2029, med alle segmentpriser skalert likt, deretter KPI.
  - CAC 600 kr.

## Porter (BESLUTNINGER v1.2 §3, §8 og §9)

Porttabellen ligger nederst i Klinikker. Hver port måles på beslutningsdatoen i BESLUTNINGER v1.2. Der teksten ikke angir en snittperiode (Vika og København), måles beslutningsmåneden alene. Utnyttelse er målraden før sesong i Månedlig («Utnyttelse (mål, andel av teoretisk)»), altså den lineære opptrappingen per driftsmåned. Pop-up-belegg er samme rad for pop-up-oppholdene før beslutningsdatoen. Portene er informative: Base og Oppside følger datoene i §8 og §9, og Nedside er portstyrt ved konstruksjon. Ingen terskel er endret.

| Port (beslutningsdato) | Modellert del | Krav | Base | Nedside | Oppside |
|---|---|---|---|---|---|
| Prisport før prislås (juni 2027, §3) | – | – | ikke modellert | ikke modellert | ikke modellert |
| Prissteg 4 990 kr (nov. 2028, §3) | Oslo utnyttelse, snitt okt.–nov. 2028 | ≥ 60 % | 65,0 % OK | 50,3 % IKKE OK | 72,0 % OK |
| Pop-up-krets 2028 H2 (juni 2028, §8) | Oslo utnyttelse, snitt apr.–juni 2028 | ≥ 45 % | 46,8 % OK | 32,3 % IKKE OK | 56,5 % OK |
| Oslo Vika (aug. 2028, §8) | Oslo utnyttelse, aug. 2028 | ≥ 55 % | 57,7 % OK | 42,1 % IKKE OK | 65,8 % OK |
| Bergen fast (mars 2029, §8) | Pop-up Bergen, belegg | ≥ 65 % | 70 % OK | 0 IKKE OK | 80 % OK |
| København (sep. 2029, §8) | Oslo utnyttelse, sep. 2029 | ≥ 80 % | 83,2 % OK | 70,0 % IKKE OK | 86,5 % OK |
| | Vika utnyttelse, sep. 2029 | ≥ 35 % | 39,5 % OK | 0 IKKE OK | 50,4 % OK |
| Helsinki (mars 2030, §8) | – | – | ikke modellert | ikke modellert | ikke modellert |
| Trondheim fast (juni 2030, §8) | Pop-up Trondheim, belegg | ≥ 65 % | 70 % OK | 0 IKKE OK | 80 % OK |
| Stavanger fast (des. 2030, §8) | Pop-up Stavanger, belegg (opphold før beslutningsdatoen) | ≥ 65 % | 70 % OK | 0 IKKE OK | 80 % OK |
| | Series B lukket | ja | ja OK | nei IKKE OK | ja OK |
| Series A (term sheet okt. 2028, §9) | Oslo utnyttelse, snitt sep.–okt. 2028 | ≥ 60 % | 63,2 % OK | 47,0 % IKKE OK | 70,5 % OK |
| | Oslo klinikk-EBITDA, sep. 2028 (MNOK) | ≥ −0,1 | −0,08 OK | −1,23 IKKE OK | 0,13 OK |
| | Oslo klinikk-EBITDA, okt. 2028 (MNOK) | ≥ −0,1 | 0,03 OK | −1,18 IKKE OK | 0,19 OK |
| | CAC (input i modellen) | ≤ 800 kr | 700 OK | 1 200 IKKE OK | 600 OK |
| Series B (term sheet mars 2030, §9) | Oslo klinikk-EBITDA, feb. / mars 2030 (MNOK) | > 0 | 1,23 / 1,23 OK | −0,76 / −0,74 IKKE OK | 1,79 / 1,79 OK |
| | Vika klinikk-EBITDA, feb. / mars 2030 (MNOK) | > 0 | 0,04 / 0,13 OK | 0 / 0 IKKE OK | 0,54 / 0,61 OK |

Base og Oppside passerer alle 17 modellerte portdeler. Nedside passerer ingen. Marginene i Base er små, slik §8 sier: Oslo-EBITDA i september 2028 er −0,08 MNOK mot kravet −0,1, pop-up-porten gir 46,8 % mot 45 %, og Vika har 0,04 MNOK i februar 2030. Pop-up-belegget er `inp_PopupUtn` (70 % i Base), så Stavanger-porten er oppfylt ved konstruksjon. Det er de faktiske oppholdene i Stavanger i 2028–2030 som avgjør.

**Operasjonelle deler (operasjonell – ikke modellert):**
- Prisport (§3): betalingsvilje-studie (n ≈ 1 000) og A/B-test 3 990 / 4 490 / 4 990 kr. Konverteringen på 4 490 må være ≥ 80 % av 3 990, ellers 3 990 kr (Nedside).
- Prissteg (§3): konverteringen i 4 990-armen ≥ 85 % av 4 490-armen og NPS ≥ 70.
- Pop-up (§8): ≥ 1 500 på venteliste i Bergen.
- Vika (§8): ≥ 5 signerte B2B-avtaler. Leien signeres med forbehold om Series A.
- Bergen fast (§8): ventelisteforhold ≥ 3:1.
- København (§8): Series B-prosess startet og bindende momsafgørelse (prisen holdes på DKK 3 950 også ved 25 % moms).
- Helsinki (§8): lisens fra LVV/Valvira og pilotavtale med forsikringsselskap.
- Stavanger fast (§8): ingen operasjonelle deler i tillegg. Begge delene er modellert.
- Series A (§9): NPS ≥ 70, ≥ 40 % av de første kundene har forhåndsbetalt medlemskap eller ny time, og ≥ 10 B2B-avtaler.
- Series B (§9): Bergen åpnet på plan (følger av tidsplanen) og København-lokalet signert.

## Tilbakebetaling per klinikk (BESLUTNINGER v1.2 §8 og §12 #18)

§8 sier at vi styrer på tilbakebetaling per klinikk og capex, med to krav. En by som ikke kan nå begge i modellen, tas ikke inn i Base. Tabellen nederst i Klinikker regner begge for hver klinikk. Det er en styringsregel, ikke en port, og målene er ikke endret.

- **(a) Enkel tilbakebetaling** = capex effektivt / klinikk-EBITDA i driftsår 3 (driftsmåned 25–36), mot ≤ 36 måneder. Er driftsår 3 ikke fullt innen desember 2033, annualiseres de tilgjengelige månedene (sum × 12 / antall måneder). Uten slike måneder står «for tidlig». Annualiseringen er ikke sesongjustert. For Stavanger (5 måneder, aug.–des. 2033) er juli ikke med, så tallet er litt for gunstig.
- **(b) Akkumulert tilbakebetaling** = første måned fra åpning der akkumulert klinikk-EBITDA fra januar 2027, inkludert kostnader før åpning, minus capex er ≥ 0. Kravet er ≤ 60 måneder. Er klinikken ikke tilbakebetalt innen desember 2033, står «ikke innen des. 2033». Status er «åpen» når 60-månedersgrensen ligger etter horisonten. Kolonne M gir et indikativt anslag: gjenstående underskudd i des. 2033 delt på klinikk-EBITDA i 2033 per måned, uten videre vekst.
- Driftsmånedene telles fra åpning (pop-up: fra første opphold, også måneder uten opphold). Capex er effektiv capex ved åpning inkludert suite nr. 5, uten garanti. Reinvesteringen er ikke med, fordi den kommer i driftsmåned 61, etter 60-månedersgrensen.

| Klinikk (Base) | Åpning | Capex effektivt | Driftsår 3: mnd. i modellen | Klinikk-EBITDA driftsår 3 (MNOK/år) | (a) enkel, mnd. (≤ 36) | Mnd. fra åpning til des. 2033 | Akk. EBITDA minus capex des. 2033 | (b) akkumulert, mnd. (≤ 60) | Indikativt anslag (b) |
|---|---|---|---|---|---|---|---|---|---|
| Oslo Majorstuen | nov. 2027 | 26,65 | 12 | 14,26 | 22,4 OK | 74 | 29,4 | 52 (feb. 2032) OK | 52 |
| Pop-up-krets | aug. 2028 | 5,0 | 12 | −1,24 | ingen (EBITDA ≤ 0) IKKE OK | 65 | −13,2 | ikke innen des. 2033, IKKE OK | ingen |
| Oslo Vika | mai 2029 | 21,0 | 12 | 9,80 | 25,7 OK | 56 | 2,2 | 54 (okt. 2033) OK | 54 |
| Bergen | nov. 2029 | 21,0 | 12 | 11,63 | 21,7 OK | 50 | 4,8 | 46 (aug. 2033) OK | 46 |
| København | mai 2030 | 24,0 | 12 | 6,43 | **44,8 IKKE OK** | 44 | −24,7 | åpen (44 av 60) | **89** |
| Helsinki | nov. 2030 | 22,0 | 12 | 5,62 | **46,9 IKKE OK** | 38 | −24,7 | åpen (38 av 60) | **90** |
| Trondheim | feb. 2031 | 21,0 | 11 (annualisert) | 11,78 | 21,4 OK | 35 | −10,6 | åpen (35 av 60) | 46 |
| Stavanger | aug. 2031 | 21,0 | 5 (annualisert) | 12,14 | 20,8 OK | 29 | −16,8 | åpen (29 av 60) | 49 |

Av de sju faste klinikkene når fem regel (a), og tre har nådd regel (b) innen desember 2033 (Oslo Majorstuen, Vika og Bergen). Trondheim og Stavanger ligger an til å nå (b) på ca. 46 og 49 måneder. **København og Helsinki når ikke regel (a)**, og anslaget for (b) er ca. 89–90 måneder. Etter §8 skulle de da ikke vært i Base. Modellen følger likevel tidsplanen i §8, og det er ikke endret (se risiko 8). Capex i København er 30 MNOK inkl. moms, 24,0 etter fradrag for inngående moms. Pop-up-kretsen er et markedsverktøy og taper penger hvert år, og den telles ikke blant de faste klinikkene.

I Oppside når alle sju faste klinikker regel (a) (14,0–25,3 måneder). Regel (b) er nådd for Oslo (39), Vika (35), Bergen (31) og Trondheim (31). København (anslag 48), Helsinki (48) og Stavanger (30) er åpne. I Nedside når Oslo ingen av reglene.

## Sensitivitet (arket Sensitivitet, Base)

Tabell 1–5 er formelbaserte og uendret fra v1.1, fordi de bare bygger på Oslo-enhetsøkonomien og Series A. Tabell 6 og 7 er statiske kjøringer (brun tekst).

**1. Oslo klinikk-EBITDA, moden drift (MNOK), listepris 2029 x utnyttelse:**

| Listepris 2029 (kr) | 60 % | 70 % | 80 % | 85 % | 90 % | Merknad |
|---|---|---|---|---|---|---|
| 3 990 | −6,1 | −4,6 | −3,7 | −3,3 | −2,8 | Prisport-fallback (Nedside-pris) |
| 4 490 | −1,6 | 0,7 | 2,3 | 3,1 | 3,9 | Uten prissteg og uten KPI i 2029 |
| 4 624,7 | −0,4 | 2,1 | 3,9 | 4,8 | 5,7 | Uten prissteg (4 490 + KPI fra 2029) |
| 4 990 | 2,9 | 5,9 | 8,3 | **9,5** | 10,6 | Med prissteg (Base) |
| 5 290 | 5,6 | 9,1 | 11,9 | 13,3 | 14,7 | Oppside |

**2. Oslo klinikk-EBITDA, moden drift (MNOK), labkost x legeminutter:**

| Lab (kr) | 20 min | 22 min | 25 min | 30 min | 35 min |
|---|---|---|---|---|---|
| 450 | 10,8 | 10,2 | 9,2 | 7,6 | 6,0 |
| 500 | 10,1 | **9,5** | 8,5 | 6,9 | 5,3 |
| 650 | 7,9 | 7,3 | 6,3 | 4,7 | 3,1 |
| 700 | 7,2 | 6,5 | 5,6 | 4,0 | 2,3 |
| 900 | 4,3 | 3,6 | 2,7 | 1,0 | −0,6 |

**3. Oslo klinikk-EBITDA, moden drift (MNOK), med og uten prissteget x labkost:**

| Lab (kr) | Uten prissteg (4 624,7) | Med prissteg (4 990) | Effekt av prissteget | Margin uten | Margin med |
|---|---|---|---|---|---|
| 450 | 5,5 | 10,2 | 4,6 | 9,2 % | 15,7 % |
| 500 | 4,8 | **9,5** | 4,6 | 8,0 % | 14,6 % |
| 650 | 2,6 | 7,3 | 4,6 | 4,4 % | 11,2 % |
| 700 | 1,9 | 6,5 | 4,6 | 3,1 % | 10,1 % |

**4. Forsinket Series A, med driften uendret (laveste kontanter, MNOK):**

| Forsinkelse | Laveste kontanter | Måned |
|---|---|---|
| 0 mnd. | 9,3 | jan. 2027 |
| 3 mnd. | **−3,8** | feb. 2029 |
| 6 mnd. | **−27,0** | mai 2029 |

Gapet ved 6 måneders forsinkelse (27,0 MNOK) er mindre enn standby-fasiliteten på 30 MNOK. Tabellen regner uten standby og uten renteeffekt.

**5. Enkeltvariabler (Oslo klinikk-EBITDA ved moden drift, Base 9,5 MNOK):**

| Variabel | Lav / høy | EBITDA lav / høy |
|---|---|---|
| Listepris 2029 (uten prissteg / Oppside) | 4 624,7 / 5 290 kr | 4,8 / 13,3 |
| Labkost per panel | 450 / 900 kr | 10,2 / 3,6 |
| Legeminutter per måling | 20 / 30 | 10,1 / 6,9 |
| CAC per ny kunde | 400 / 1 200 kr | 11,9 / 5,4 |
| Utnyttelse moden drift | 70 / 90 % | 5,9 / 10,6 |

**6. Statiske varianter for konsernet (prissteg, København-pris, reinvestering og Series B):**

| Variant | Konsern-EBITDA 2031 / 2032 / 2033 | Første år positiv konsern-EBITDA | Klinikk-EBITDA 2033 | Kontanter des. 2033 | Oslo moden EBITDA | Færrest mnd. brenning | Dypeste akk. kontantstrøm før fin. |
|---|---|---|---|---|---|---|---|
| Base med prissteg (4 990) | −42,1 / −4,1 / 8,9 | 2033 | 72,4 | 232,3 | 9,5 | 3,4 | −377,5 |
| Base uten prissteg (4 490 + KPI) | −66,7 / −36,5 / −26,4 | ikke innen 2033 | 36,4 | 115,1 | 4,8 | 3,4 | −485,3 |
| Oppside med prissteg (5 290) | −4,0 / 35,3 / 47,7 | 2032 | 112,1 | 397,3 | 14,6 | 4,9 | −292,9 |
| Oppside uten prissteg (4 490 + KPI) | −52,5 / −26,3 / −18,6 | ikke innen 2033 | 44,4 | 171,0 | 5,9 | 4,9 | −432,4 |
| Base, København DKK 3 950 som pris ved åpning | −48,7 / −12,5 / 0,3 | 2033 | 63,6 | 205,5 | 9,5 | 3,4 | −400,4 |
| Base uten reinvestering av utstyr | −42,1 / −4,1 / 8,9 | 2033 | 72,4 | 242,4 | 9,5 | 3,4 | −372,5 |
| Base uten Series B | −42,1 / −4,1 / 8,9 | 2033 | 72,4 | 23,1 | 9,5 | **2,9** | −377,5 |

«Uten prissteg» betyr `inp_NyListe2029` = 0, med alt annet likt, også full utrulling. I København-varianten er lokalprisen satt til ca. DKK 3 453, slik at prisen ved åpning i mai 2030 blir DKK 3 950. Etter §12 #19 er DKK 3 950 prisnivå 2027, så varianten er bare en sensitivitet. «Uten reinvestering» er `inp_ReinvAndel` = 0, som i v1.1 og founderens hurtigtest. «Uten Series B» er `inp_BBelop` = 0 med driften uendret. Da trekkes venturelånet med 25,8 MNOK fra september 2031 til august 2033, kassen holdes på 20 MNOK, og trangeste punkt blir 2,9 måneders brenning i august 2031 (kontroll SJEKK). Egenkapitalen blir 361 MNOK.

## Nøkkelrisikoer i tall

1. **Prissteget bærer planen.** Uten prissteget faller moden Oslo-EBITDA fra 9,5 til 4,8 MNOK. Konsern-EBITDA i 2033 blir −26,4 MNOK i stedet for 8,9, kontantene ved utgangen av 2033 blir 115,1 MNOK i stedet for 232,3, og det dypeste finansieringsbehovet øker fra 377,5 til 485,3 MNOK.
2. **Break-even er tynn.** Base går i pluss for et helt år først i 2033, med 8,9 MNOK. Klinikkene (72,4 MNOK) dekker hovedkontor og FoU (63,5 MNOK) med 8,9 MNOK. Juli gir fortsatt minus (−2,6 MNOK i 2033), og årsresultatet er −12,7 MNOK etter avskrivninger. Med DKK 3 950 som pris ved åpning i København blir 2033 bare 0,3 MNOK.
3. **Små marginer i portene.** Oslo-EBITDA i september 2028 er −0,08 MNOK mot kravet −0,1, og Vika har 0,04 MNOK i februar 2030. En litt tregere opptrapping flytter Series A, Vika og København.
4. **Series A er kritisk.** Tre måneders forsinkelse gir et gap på 3,8 MNOK, og seks måneders forsinkelse gir 27,0 MNOK. Standby-fasiliteten på 30 MNOK dekker begge.
5. **Nedside.** Én klinikk på 3 990 kr bærer ikke hovedkontoret. Konsern-EBITDA ligger på −36 til −40 MNOK hvert år fra 2028. Venturelånet er brukt opp i februar 2033, standby-fasiliteten trekkes med 28,7 MNOK, og kassen er 5,0 MNOK fra juni 2033 (1,1 måneders brenning i juli). Derfor krever §11 et styrevedtak innen 31.03.2029.
6. **København-prisen.** DKK 3 950 er prisnivå 2027 (§12 #19) og følger prissteget og KPI, så prisen ved åpning blir ca. DKK 4 522. Hvis markedet bare tåler DKK 3 950 ved åpning, faller konsern-EBITDA i 2033 til 0,3 MNOK og kassen ved utgangen av 2033 til 205,5 MNOK.
7. **Lab og legetid.** Lab på 700 kr gir 6,5 MNOK og 900 kr gir 3,6 MNOK. Med 30 legeminutter blir resultatet 6,9 MNOK.
8. **Tilbakebetalingsregelen og København/Helsinki.** Med den nye regelen i §8 når Oslo begge kravene: (a) 22,4 måneder og (b) 52 måneder. København (44,8 måneder) og Helsinki (46,9) når ikke regel (a), og (b) ligger an til ca. 89–90 måneder. Etter §8 skulle de to byene ikke vært i Base, men de ligger i tidsplanen i §8. Founderen må avgjøre hvilket av de to som gjelder. Modellen er ikke endret. Trondheim og Stavanger har bare 35 og 29 måneder i modellen, så (b) er åpen for dem.
9. **Utrullingen.** Hver ny klinikk taper penger det første året: Vika −10,7 MNOK (2029), København −14,6 MNOK (2030) og Stavanger −8,9 MNOK (2031). København (6,7 MNOK) og Helsinki (5,8) har klart lavest klinikk-EBITDA i 2033, mot 10,5–12,3 MNOK for de andre klinikkene med 4 suiter. Pop-up-kretsen taper ca. 1,3 MNOK i året.
10. **Series B er i hovedsak buffer.** Kassen er 156,1 MNOK rett før Series B (april 2030), og etter runden er den aldri under 224,6 MNOK (november 2032). Uten Series B går Base med 25,8 MNOK i venturelån fra september 2031 og 23,1 MNOK i kassen i desember 2033, men trangeste punkt blir 2,9 måneders brenning, under kravet på 3. Det stemmer med §9: beløpet dekker utrullingen, og resten er buffer for forsinkelser og reinvestering.
11. **Reinvestering etter horisonten.** Innen 2033 byttes bare utstyret i Oslo (7,4 MNOK) og pop-up-settet (5,0). De andre seks klinikkene bytter utstyr i 2034–2036 for 40,2 MNOK til sammen: Vika mai 2034, Bergen nov. 2034, København mai 2035, Helsinki nov. 2035, Trondheim feb. 2036 og Stavanger aug. 2036. Utstyret i suite nr. 5 (1,5 MNOK) byttes først i september 2034. Reinvesteringen er i nominelle kroner til samme kostnad som ved åpning (§5), uten prisstigning.

## Avvik og tillegg mot BESLUTNINGER v1.2

1. **Standby-fasiliteten er modellert** som en ramme på 30 MNOK fra februar 2027 (avtalt med seed, §9). Den trekkes bare når kassen etter venturelånet ellers ville falt under 5 MNOK, og har 12 % rente uten avdrag. §9 angir ikke vilkårene. Fasiliteten brukes bare i Nedside (28,7 MNOK i juni–desember 2033). Uten den ville Nedside gått tom for penger i 2033.
2. **Venturelånet** er en ramme på 80 MNOK som trekkes automatisk når kassen ellers ville falt under 20 MNOK fra 2029. Det har 12 % rente og ingen avdrag til og med 2033. Rammen brukes ikke i Base og Oppside, men trekkes fullt (80 MNOK) i Nedside.
3. **København DKK 3 950** er lokal listepris på prisnivå 2027–28, slik §12 #19 nå sier. Den følger prissteget og KPI, og prisen ved åpning i mai 2030 blir ca. DKK 4 522 (3 950 x prisnivå 1,1447). Varianten med DKK 3 950 som pris ved åpning (lokalpris ca. DKK 3 453) er beholdt som sensitivitet i tabell 6.
4. **Tilbakebetalingsregelen** (§8 og §12 #18) er tolket slik: (a) bruker effektiv capex ved åpning inkludert suite nr. 5 og klinikk-EBITDA i driftsmåned 25–36, annualisert uten sesongjustering når året ikke er fullt innen 2033. (b) teller fra åpningsmåneden med akkumulert klinikk-EBITDA fra januar 2027. Reinvesteringen er ikke med i noen av dem. København og Helsinki når ikke (a) i Base, men er beholdt etter tidsplanen i §8 (se risiko 8).
5. **Reinvesteringen** (§5 og §12 #17) er effektiv utstyrscapex ved åpning × `inp_ReinvAndel` (100 %), kjøpt i driftsmåned 61 til nominelt samme kostnad. Den har samme mva-behandling og leasingandel (24 %) som ved åpning og avskrives over 60 måneder. Ombyggingen reinvesteres ikke, slik §5 sier. Utstyret i suite nr. 5 byttes først i 2034 og er utenfor horisonten.
6. **Stavanger:** leieindeksen 0,55 er samme grunnlag som Bergen (notat 09 §5.1). Notatet har ikke leietall for Stavanger, så tallet må hentes fra meglere. Lønnsindeksen er 1,00, og Stavanger har ingen landssjef, fordi Norge allerede har ledelse.
7. **Bemanningskontrollen** for Oslo er årssnittet etter sesong ved 85 % (17,49 FTE). Det stemmer med «ca. 17,5 FTE» i §4. Den ekstra plassen på felles målestasjon i fleksrommet når suite nr. 5 åpner (§4), er ikke modellert som egen kostnad. Den dekkes av capex for suite nr. 5 (1,5 MNOK), og bemanningen følger volumet.
8. **Hovedkontoret i 2032–33** har samme FTE som i 2031, inkludert utrullingsrollene, selv om det ikke åpnes flere klinikker. Lønnsveksten på 4 % gjelder fortsatt. Det er en konservativ forutsetning.
9. **B2B-salg er delt i to rader:** første selger fra 2028 i alle scenarioer, og øvrige selgere fra 2029 som følger utrullingen og er slått av i Nedside.
10. **Portene** måles på de faste beslutningsdatoene i §8 og §9 også i Nedside, der åpningene er forsinket. Der §8 ikke angir en snittperiode (Vika og København), måles beslutningsmåneden alene. Utnyttelse er målraden før sesong, CAC er input, og pop-up-belegg er `inp_PopupUtn` (konstant per opphold). Operasjonelle deler er ikke modellert (se Porter).
11. **Nedside** beholder de negative forutsetningene fra v1.0: pris 3 990 kr, −10 % volum, lab 700 kr, CAC 1 200 kr, Oslo-åpning 1.2.2028 og ingen suite nr. 5. Pop-up-kretsen er også utelatt, fordi pop-up-porten ikke nås. Kundeservice og utviklerteamet i hovedkontoret beholdes, slik at hovedkontoret koster 31,9 MNOK i 2033 for én klinikk. Styrevedtaket innen 31.03.2029 (§11 og §12 #21) er ikke modellert, og Nedside viser «ingen handling»-banen.
12. **Innsideforlengelsen** i Nedside (100 MNOK i juni 2029, pre-money 250) og **Oppside-prisen** på 5 290 kr fra 2029 er forutsetninger fra oppdraget og står ikke i BESLUTNINGER.
13. **Variantene** i tabell 6 beholder full utrulling. Ifølge §3 og §11 settes utrullingen etter København på vent uten prissteget, så prisstegvariantene viser effekten av prisen, ikke et styringsscenario. Varianten uten Series B er heller ikke et styringsscenario. Den viser hvor mye av runden som er buffer.
14. **Pop-up etter Stavanger:** opphold i Kristiansand i september 2031, 2032 og 2033 og i Tromsø i mars 2032 og 2033 (§12 #22), med samme økonomi og belegg (`inp_PopupUtn`) som de andre oppholdene. Ingen av byene er tatt inn som fast klinikk.
15. **FoU 2032–33:** ISO/MDR 1,0 MNOK og sensorprogram 2,0 MNOK per år. Sensorprogrammet er slått av i Nedside.
16. **Videreført fra v1.0 og v1.1:**
    - Suite nr. 5 i Oslo fra september 2029 i Base og Oppside (§8), med capex på 1,5 MNOK.
    - Leasing av IT og felles utstyr (24 % av utstyret, 60 mnd., 9 %), til sammen 16,0 MNOK i 2027–2033 inkludert reinvesteringen.
    - Lønnsindekser Danmark 1,30 og Finland 0,85 (notat 10 §3.5). Leieindekser fra notat 03, notat 09 §5.1 og notat 10 §3.5.
    - Skifttillegg 7 % og vikarbuffer 3 %. Medisinsk direktør ligger i hovedkontoret. Prosjektleder for utrulling, sentral hudlege-hub, Krino Academy og landssjefer er lagt til fra 2029 som estimater.
    - KPI +3 % per år fra 2029. Grunnleggerprisens sluttdato flyttes like mye som åpningen. Finland prises med €359 på prisnivå 2027–28. Inntekten i Danmark føres netto etter 25 % moms.
    - Pop-up: åpningstid 44 % av Oslos, husleie 0,35 MNOK per år og drift 1,7 MNOK per år i aktive måneder, to opphold à 3 måneder i året.
    - Sentralt merkevarebudsjett 2 % av omsetningen fra 2028, CAC 700 kr i Base, regulatorisk program fra 2028 (notat 11 §2.2), 2 % rente på innskudd.
    - Pre-money for Series A (700) og Series B (2 250) er forutsetninger, ikke avtalte vilkår.

## Verifisering

- Arbeidsboken er omregnet i LibreOffice 24.2 (headless) for Base, Nedside og Oppside og fem ekstra varianter. 50 844 formler gir 0 feilverdier i alle ark i alle kjøringer, og alle formler har bufrede verdier. Filen har `fullCalcOnLoad`, slik at Excel regner om når den åpnes. Ingen tall er hardkodet i modellområdet i Månedlig.
- Arket Kontroller (Base) viser «ALT OK» på alle punkter:
  - Antall feilverdier er 0.
  - Kontantavstemmingen er 0: inngående kontanter + alle strømmer = utgående i 84 måneder, regnet uavhengig.
  - Balansen er 0: kontanter + driftsmidler + garantier = gjeld + egenkapital.
  - Årlig = Månedlig for omsetning, EBITDA, netto kontantstrøm og målinger.
  - Kapasiteten overskrides aldri: minste ledige kapasitet er 88,6 målinger i en klinikkmåned.
  - Etableringsbudsjettet stemmer med Månedlig.
  - Eiertabellen summerer til 100 %.
  - Reinvesteringen i Månedlig er lik summen per klinikk i Klinikker (ny i v1.2).
  - Kontantene er aldri negative (laveste 9,3 MNOK).
  - Trangeste punkt er 3,4 måneders brenning, over kravet på 3.
- Scenariovelgeren er testet ved at Forside-cellen ble satt til hvert scenario og regnet om. Base og Oppside gir «ALT OK». Nedside gir «SJEKK» bare fordi kassen har 1,1 måneders brenning i juli 2033 (kontanter 5,0 MNOK, som er bufferen for standby-fasiliteten). Alle andre kontroller er OK i alle scenarioer, og avstemmingsrestene er under 1e-12. Resultatene står i tabellene over og i `csv/resultater_alle_scenarioer.json`.
- Variantene i tabell 6 gir 0 feilverdier. Alle gir «ALT OK» unntatt «Base uten Series B», som gir «SJEKK» på kravet om 3 måneders brenning (2,9).
- **Håndkontroller v1.2** (regnet utenfor arbeidsboken og sammenlignet med cellene):
  - Stavanger i mars 2032 (driftsmåned 8) og oktober 2032 (driftsmåned 15): utnyttelse, målinger, omsetning, variable kostnader, FTE, lønn, husleie (450 m² × 4 325 kr × 0,55 × 1,075), drift, markedsføring og klinikk-EBITDA stemmer. I oktober 2032 er omsetningen 4,63 MNOK og klinikk-EBITDA 0,61 MNOK.
  - Oslo i november 2032: capex for reinvesteringen −7,4, ny leasing 1,776 (24 %), avskrivning 0,1233 per måned i 60 måneder. Den opprinnelige utstyrsavskrivningen slutter i oktober 2032, og leasingbetalingen øker med 0,0369 MNOK per måned fra desember 2032. Pop-up-settet i august 2033: capex −5,0, leasing 1,2 og avskrivning 0,0833 per måned.
  - Series B: 215 MNOK i mai 2030 i Base og Oppside, ingen i Nedside. Egenkapital 10 + 45 + 36 + 270 + 215 = 576 MNOK.
  - Eiertabellen: B-andel 215 / 2 465 = 8,7 %, gründere 32,2 % × (1 − 8,7 %) = 29,4 %.
- **Founderens hurtigtest (v1.2):** Varianten uten reinvestering gjenskaper founderens tall: konsern-EBITDA 2031 / 2032 / 2033 = −42,08 / −4,13 / 8,87 MNOK og kontanter i des. 2033 = 242,4 MNOK. Med reinvestering er kassen 232,3 MNOK, 10,2 MNOK lavere. Founderen anslo ca. 12, men 24 % av utstyret leases (se Endringer fra v1.1 til v1.2).
- **Uavhengig revisjon (13.12.2026):** se `../qa/MODELL-REVISJON-v1.1.md`, med et eget avsnitt for v1.2. Revisjonen av v1.1 endret København-porten til beslutningsmåneden (sep. 2029), lot følgetjenestene følge listeprisen i sensitivitetene (tabell 1, 3 og 5), rettet merknaden til tabell 4 og la til tilbakebetaling per klinikk i Klinikker.
