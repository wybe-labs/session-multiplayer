# Krino finansmodell 2027–2033 (v1.3)

Arbeidsboken `Krino_finansmodell.xlsx` er en månedlig drifts-, kontantstrøm- og kapitalmodell for Krino Group. Den dekker klinikker, hovedkontor, FoU og finansiering fra januar 2027 til desember 2033 (84 måneder). Alle tall i modellen er levende formler. Forutsetningene sporer til `BESLUTNINGER.md` v1.3 (13.12.2026) eller research-notatene 01–12 (se kolonnen «Kilde» i arkene Forutsetninger og Klinikker). Planen har sju faste klinikker i tre land (Norge, Danmark og Finland) og én pop-up-krets. Modellen går til og med 2033 uten nye åpninger etter Stavanger (aug. 2031), slik at modenheten til de sju klinikkene vises (BESLUTNINGER v1.3 §8 og §12 #14–15).

Tallene i denne filen er hentet fra Base-scenariet etter omregning i LibreOffice 24.2. Beløp er i MNOK og løpende kroner med mindre noe annet står. Kostnader og utbetalinger er negative.

## Filer

| Fil | Innhold |
|---|---|
| `Krino_finansmodell.xlsx` | Modellen. Ti ark: Forside, Forutsetninger, Klinikker, Månedlig, Årlig, Oslo_enhet, Etablering_Oslo, Kapital, Sensitivitet og Kontroller |
| `bygg_modell.py` | Generatoren. Bygger arbeidsboken på nytt, kjører alle tre scenarioer og åtte ekstra varianter i LibreOffice, fyller de statiske tabellene og eksporterer CSV |
| `csv/` | Uttrekk fra omregnede kopier: årlig sammendrag (Base og alle scenarioer), månedlig konsern, månedlig per klinikk, Oslo-enhetsøkonomi, etableringsbudsjett, kapital og eiertabell, sensitivitet, klinikkplan med porter og tilbakebetaling, porter for alle scenarioer, kontroller, Forside-sammendrag og resultater i JSON (`resultater_base.json`, `resultater_alle_scenarioer.json`, `scenarioresultater.json` og `varianter_prissteg.json`, som tross navnet holder alle variantene i tabell 6). Mappen tømmes og skrives på nytt ved hver kjøring |

## Slik bruker du modellen

1. Åpne `Krino_finansmodell.xlsx` og velg scenario i den gule cellen på Forside (Base, Nedside eller Oppside). Alle ark regnes om.
2. Globale forutsetninger ligger i Forutsetninger. Kolonne D–F holder verdiene per scenario, og kolonne G er aktiv verdi. Formlene bruker navngitte celler (for eksempel `inp_Listepris`, `inp_NyListe2029`, `inp_BBelop`, `inp_BPre`, `inp_ReinvMnd`, `inp_LedSplTillegg` og `inp_PopupTak`). Hovedkontor- og FoU-tabellen har ett scenarioflagg per rolle (kolonne M–O, aktivt flagg i P), slik at utrullingsrollene kan slås av i Nedside.
3. Klinikkplanen (åpningsdato, suiter, capex, reinvestering, lokal pris, lønns- og leieindeks, areal, bemanning før åpning, antall ledende sykepleiere med tillegg og scenarioflagg) ligger i Klinikker, med én kolonne per klinikk. Pop-up-oppholdene, porttabellen og tilbakebetaling per klinikk ligger nederst i samme ark.
4. Månedlig er motoren. Den har én blokk per klinikk som ender i klinikk-EBITDA, og deretter konsern, finansiering (inkludert venturelån og standby-fasilitet), skatt, kontantstrøm og balanse. Blokkene kan foldes sammen.
5. Kontroller skal vise «ALT OK».
6. Slik bygger du modellen på nytt: `python3 bygg_modell.py`. Det krever `openpyxl` og LibreOffice (`soffice`). Valget `--kun-bygg` hopper over LibreOffice, og `--recalc-skript <sti>` peker på et valgfritt skript som skriver bufrede verdier inn i filen. Uten det lagres filen uten bufrede verdier og regnes om når den åpnes (`fullCalcOnLoad`).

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
| 8 | Series B | €30 m ≈ 320 MNOK, pre-money 2 250 (beløpet endret i v1.2, pre-money i v1.3) |
| 9 | København | Lokal listepris DKK 3 950 inkl. moms (endret i v1.3) |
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
| 19 | København-pris | DKK 3 950 er prisnivå 2027 og følger prisstigen. Det er slik modellen allerede regnet. Varianten med DKK 3 950 som pris ved åpning er beholdt som sensitivitet (erstattet i v1.3) |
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

## Endringer fra v1.2 til v1.3

**Forutsetninger (BESLUTNINGER v1.3 §8, §9, §4 og §12 #23–29):**

| # | Endring | I modellen |
|---|---|---|
| 23–24 | København: DKK 4 250 inkl. moms i 2027-prisnivå, format «Standard», 450 m² og 26,2 MNOK inkl. moms | Lokalpris DKK 4 250 (fra 3 950), format «Standard» (fra «Flaggskip DK»), 450 m² (fra 567), ombygging 18,1 + utstyr 8,1 = 26,2 MNOK inkl. moms (fra 20,7 + 9,3 = 30,0). Etter fradrag for inngående moms er capex 20,96 MNOK (§8: ca. 21,0). Prisen følger prisstigen og blir ca. DKK 4 865 ved åpning i mai 2030 (4 250 × 1,1447; §8: ca. DKK 4 870). Moms 25 %, lønnsindeks 1,30, leieindeks 0,85, lansering 2,8, compliance 0,5 og landssjef er uendret |
| 25 | Helsinki: EUR 399 i 2027-prisnivå | Lokalpris EUR 399 (fra 359). Ved åpning i nov. 2030 blir prisen 456,7 (399 × 1,1447; §8: ca. EUR 455) |
| 26 | Lokal pristest i portene for København og Helsinki | Lagt inn som operasjonelle deler i porttabellen: DKK 4 250 mot 3 750 og EUR 399 mot 349, konvertering ≥ 80 %. De er ikke modellert |
| 27 | Pop-up er et test- og anskaffelsesverktøy med tak −1,5 MNOK per år, utenfor tilbakebetalingsregelen | Ny kontroll i Kontroller og ny linje på Forside: laveste klinikk-EBITDA for pop-up-kretsen i et kalenderår 2029–2033 skal være ≥ `inp_PopupTak` (−1,5 MNOK). Første kontrollår er `inp_PopupTakFraAar` = 2029. 2028 vises som opplysning. I tilbakebetalingstabellen står pop-up som «ikke relevant (test- og anskaffelsesverktøy)», og den telles ikke. Ingenting er justert for å passere |
| 28 | Series B pre-money 1 500 | `inp_BPre` = 1 500 (fra 2 250). Beløpet er uendret (215 MNOK i mai 2030). Det endrer bare eiertabellen |
| 29 | Ledende sykepleier 790 k (ett tillegg på 70 k per klinikk, §4) | Ny input `inp_LedSplTillegg` = 70 000 kr/år i 2027-kroner. Raden «Antall ledende sykepleiere med tillegg» i Klinikker er 1 for hver fast klinikk og 0 for pop-up. Hver klinikkblokk i Månedlig har en egen rad med sosiale kostnader (1,28), lønnsvekst og klinikkens lønnsindeks. Raden starter i samme måned som klinikkbemanningen før åpning (`klead`). Tillegget er med i Oslo_enhet (−0,10 MNOK i 2030) og i Etablering_Oslo |
| §8 | Regel (b) for klinikker som ikke har hatt 60 måneder innen des. 2033 | Vurderes på modellens lineære anslag (kolonne M). Status er «OK (anslag N mnd)» når anslaget er ≤ 60 og «IKKE OK (anslag N mnd)» ellers. Tellingene på Forside og i Klinikker bruker dette. Målene er uendret |

Punkt 30–34 endrer ikke tallene. Grunnleggerprisen gjelder til 31.01.2028, og modellen har ca. 796 kunder på grunnleggerpris innen den datoen. Grensen på 2 000 nås altså ikke, og det stemmer med «ca. 800» i §3. CAC i Series A-porten er input i modellen (700 kr i Base), og den løpende CAC-målingen etter §9 er en operasjonell del. Gavekort, varemerke og logo-tekst har ingen økonomisk effekt i modellen.

**Nytt i modellen:**
- En rad for tillegget til ledende sykepleier i hver klinikkblokk, og «herav tillegg ledende sykepleier» i konsernet og i Årlig.
- Kontrollen for pop-up-taket i Kontroller, med verdier per år, og nøkkeltallet på Forside.
- Den nye statusen for regel (b) med anslag. Kolonnen «(a) / (b) / begge» i tabell 6.
- To nye varianter i tabell 6. De erstatter «Base, København DKK 3 950 som pris ved åpning».
- Variantene kan nå overstyre årsverk for en HK-rolle.
- Merknaden om capex i København følger nå inputene og er ikke lenger fast tekst.

**Effekt i Base:**

| Nøkkeltall (Base) | v1.2 | v1.3 |
|---|---|---|
| København: pris (2027-nivå) / format / capex inkl. moms | DKK 3 950 / Flaggskip DK, 567 m² / 30,0 | DKK 4 250 / Standard, 450 m² / 26,2 |
| Helsinki: pris (2027-nivå) | EUR 359 | EUR 399 |
| København, klinikk-EBITDA 2031 / 2033 | 1,2 / 6,7 | 5,8 / 12,6 |
| Helsinki, klinikk-EBITDA 2031 / 2033 | −4,1 / 5,8 | −0,4 / 12,3 |
| København (a) / (b) | 44,8 IKKE OK / anslag 89 | 20,6 OK / OK (anslag 48 mnd) |
| Helsinki (a) / (b) | 46,9 IKKE OK / anslag 90 | 21,8 OK / OK (anslag 47 mnd) |
| Faste klinikker som når (a) / (b) / begge | 5 / 3 / 3 av 7 | **7 / 7 / 7 av 7** |
| Omsetning 2031 / 2033 | 347,6 / 501,6 | 355,6 / 513,6 |
| Klinikk-EBITDA 2031 / 2033 | 14,7 / 72,4 | 22,6 / 84,1 |
| Tillegg ledende sykepleier 2030 / 2033 (sum klinikker) | – | −0,45 / −0,81 |
| Konsern-EBITDA 2031 / 2032 / 2033 | −42,1 / −4,1 / 8,9 | **−34,3 / 6,7 / 20,4** |
| Første måned / første år med positiv konsern-EBITDA | juni 2032 / 2033 | **feb. 2032 / 2032** |
| Kontanter des. 2031 / des. 2033 | 234,2 / 232,3 | 246,9 / 268,3 |
| Dypeste akk. kontantstrøm før finansiering | −377,5 (nov. 2032) | −355,0 (nov. 2032) |
| Oslo moden EBITDA (4 suiter) | 9,45 (14,6 %) | 9,35 (14,5 %) |
| Oslo (a) / (b) | 22,4 mnd. / 52 mnd. (feb. 2032) | 22,6 mnd. / 53 mnd. (mars 2032) |
| Series B pre-money / B-andel / gründere etter B | 2 250 / 8,7 % / 29,4 % | 1 500 / 12,5 % / 28,2 % |
| Gründerandelen verdsatt på pre-money for B | 724,5 | 483,0 |
| Færrest måneder brenning (nov. 2028) | 3,4 | 3,3 |
| Pop-up: laveste klinikk-EBITDA 2029–2033 | −1,49 (ingen kontroll) | −1,49 (tak −1,5, OK) |
| Nedside: standby trukket | 28,7 | 29,5 |

**Founderens hurtigtest (punkt 1–3, uten tillegget for ledende sykepleier):**
- Founderens anslag var:
  - konsern-EBITDA ca. −33,6 / +7,5 / +21,2 MNOK i 2031–2033
  - klinikk-EBITDA ca. 85,0 og omsetning ca. 513,6 MNOK i 2033
  - ca. 271,6 MNOK i kassen i des. 2033
  - København (a) 20,3 måneder og anslag (b) 47, Helsinki 21,6 og 46
  - alle sju klinikker når (a).
- Med `inp_LedSplTillegg` = 0 gir modellen nøyaktig de samme tallene: −33,61 / 7,51 / 21,21, 84,96, 513,64 og 271,56, København 20,3 / 47, Helsinki 21,6 / 46 og 7 av 7.
- **Med tillegget (v1.3) blir tallene litt lavere:**
  - konsern-EBITDA −34,32 / 6,73 / 20,40, altså 0,71 / 0,78 / 0,81 MNOK lavere
  - klinikk-EBITDA 2033 84,15
  - kassen 268,35 i des. 2033, altså 3,2 MNOK lavere. Tillegget summerer til 3,08 MNOK i 2027–2033, og resten er tapt innskuddsrente.
  - København 20,6 / 48 og Helsinki 21,8 / 47.
- Omsetningen er uendret.
- Ingen av forskjellene er vesentlige. Alle sju faste klinikker når fortsatt begge reglene, og 2032 er fortsatt første år med positiv konsern-EBITDA.

## Tillegg etter kontrollen av v1.3 (BESLUTNINGER v1.3 §12 #35–40)

Tillegget endrer ingen tall i Base, Nedside eller Oppside. Alle uttrekkene for scenarioene i `csv/` er byte for byte like før og etter, blant dem `aarlig_sammendrag.csv`, `aarlig_alle_scenarioer.csv`, `klinikker.csv` og `resultater_alle_scenarioer.json`. Bare tabell 6 i Sensitivitet har nye rader, og dermed `sensitivitet.csv`, `scenarioresultater.json` og `varianter_prissteg.json`. Punkt 39 og 40 kom etter kjøringen for punkt 35–38 og endrer heller ingen tall. Samtidig er én tekst i tilbakebetalingstabellen rettet: klinikker som ikke er med, viser nå «ikke med» i stedet for «for tidlig». Merknaden under tabell 6 og kilden til `inp_GrunnleggerSlutt` viser nå til #40 og #39. Det endrer bare tekst i to JSON-filer og i én merknad i `sensitivitet.csv` (se Verifisering).

| # | Beslutning | I modellen |
|---|---|---|
| 35 | §3: moden Oslo-EBITDA uten prissteg er «4,7 mot 9,35 MNOK» | Ingen endring. Oslo_enhet gir 4,70 mot 9,35 MNOK med 4 suiter. Avvik 7 er dermed løst |
| 36 | Pop-up-taket måles per kalenderår fra 2029, og oppstartsåret 2028 er unntatt. Brytes taket i prognosen, nedskaleres eller avvikles kretsen | Kontrollen målte allerede slik (`inp_PopupTakFraAar` = 2029, og 2028 står som opplysning). Kilden for inputen viser nå §8 og §12 #36. Nedskaleringen er testet utenfor modellen (se Pop-up-taket) |
| 37 | Grunnleggerprisen krever at målingen er gjennomført innen 31.01.2028. En kunde som har betalt før fristen, men ikke får time fordi vi er fullbooket, beholder prisen til første ledige time | Base følger regelen: grunnleggerpris gis bare på målinger i måneder til og med sluttdatoen, 795,5 kunder i nov. 2027–jan. 2028. Regelen om fullbooket har ingen effekt, fordi Oslo har 25–32 % utnyttelse i de tre månedene. Nedside flytter sluttdatoen med åpningen (avvik 20) |
| 38 | En by som ikke består pristesten, får egne varianter | To nye varianter i tabell 6: «Helsinki til neste bølge» og «København og Helsinki til neste bølge» (under) |
| 39 | Grunnleggerprisen ved forsinket åpning: sluttdatoen kommuniseres først i uke 35 (2027). Kommer forsinkelsen før det, flytter styret sluttdatoen like mye som åpningen. Kommer den etter, regnes den som fullbooket, og den som har betalt, beholder prisen til første ledige time | Ingen endring. Modellen flytter sluttdatoen like mye som Oslo-åpningen, og Nedside tilsvarer det første tilfellet. Avvik 20 er dermed løst. I Base og Oppside er forsinkelsen 0 |
| 40 | Series B-porten uten København: består ikke København pristesten, erstattes «København-lokalet signert» av en signert intensjonsavtale om lokale i Trondheim og et styrevedtak om neste marked. Resten av porten er uendret | Ingen endring. Delen er operasjonell og ikke modellert. Varianten «København og Helsinki til neste bølge» beholder Series B, og det stemmer nå med §9 |

**Variantene for neste bølge** (Base med prissteg 2029; byen åpnes ikke, og ingen by tar plassen):

| Nøkkeltall | Base | Helsinki til neste bølge | København og Helsinki til neste bølge |
|---|---|---|---|
| Faste klinikker / land i 2033 | 7 / 3 | 6 / 2 | 5 / 1 |
| Konsern-EBITDA 2031 / 2032 / 2033 | −34,3 / 6,7 / 20,4 | −31,4 / 0,2 / 11,4 | −33,4 / −7,3 / 3,2 |
| Første år / første måned med positiv konsern-EBITDA | 2032 / feb. 2032 | 2032 / mai 2032 | 2033 / aug. 2032 |
| Klinikk-EBITDA 2033 | 84,1 | 71,9 | 59,3 |
| Omsetning 2033 | 513,6 | 446,7 | 370,7 |
| Hovedkontor 2033 (HK-årsverk) | 60,7 (25,5) | 57,5 (24,5) | 53,1 (23,5) |
| Kontanter des. 2031 / des. 2033 | 246,9 / 268,3 | 282,0 / 290,0 | 319,5 / 313,7 |
| Dypeste akk. kontantstrøm før finansiering | −355,0 (nov. 2032) | −325,4 (nov. 2032) | −298,9 (aug. 2033) |
| Færrest måneder brenning | 3,3 (nov. 2028) | 3,3 (nov. 2028) | 3,3 (nov. 2028) |
| Faste klinikker som når (a) / (b) / begge | 7 / 7 / 7 av 7 | 6 / 6 / 6 av 6 | 5 / 5 / 5 av 5 |
| Modellerte portdeler som ikke er oppfylt | 0 av 17 | 0 av 17 | 0 av 17 |
| Kontroller | ALT OK | ALT OK | ALT OK |

- **Slik er variantene laget:** Bare scenarioflagget for Base i Klinikker er satt til 0 (`inc_b` for Helsinki, eller for København og Helsinki).
  - Alt som tilhører klinikken, er bundet til flagget og faller bort av seg selv: bemanning før åpning, rekruttering, husleie og garanti, compliance-etablering, lansering, capex, reinvestering, leasing og avskrivning. Compliance-etableringen er 0,5 MNOK per nytt land, og etter notat 11 §9 dekker den bindende momssvar i Danmark og lisens fra LVV i Finland.
  - Landssjefen i landet er også bundet til flagget (raden «Nytt land» i Klinikker), og HK-drift følger HK-årsverkene.
  - Modellen har ingen andre danske eller finske kostnader i hovedkontor, FoU eller compliance. Variantene trenger derfor ingen overstyring av HK-roller. Det er kontrollert i de omregnede kopiene: radene for landssjef og compliance-etablering er 0 i alle måneder for de klinikkene som ikke åpnes.
- **Hovedkontoret 2033:** Landssjefen for Finland (1,65 MNOK) faller bort i begge variantene, og landssjefen for Danmark (2,53) i den andre. HK-drift blir 0,29 / 0,58 MNOK lavere, og sentral merkevare (2 % av omsetningen) 1,34 / 2,86 lavere. Lønnen til de andre HK-rollene er uendret (38,9 MNOK). Det gjelder også prosjektlederen for utrulling, fordi Trondheim og Stavanger fortsatt åpnes i 2031, og rollene som betjener alle klinikker. Det er konservativt, som i Base (avvik 11).
- **Effekt:** Helsinki gir 12,3 MNOK i klinikk-EBITDA i 2033 i Base. Hovedkontoret sparer 3,3 MNOK, så konsern-EBITDA blir 9,0 MNOK lavere. Uten begge byene er tapet 17,2 MNOK (klinikk-EBITDA 24,8 minus 7,6 spart i hovedkontoret). I 2031 er variantene 2,9 og 0,9 MNOK bedre enn Base. Helsinki har fortsatt underskudd det året (−0,4), og hovedkontoret sparer 2,6 og 6,4 MNOK. København går i pluss i 2031 (5,8), så den andre varianten tjener mindre på å vente. Helsinki-varianten når 2032 som første positive år med bare 0,2 MNOK.
- **Kassen** er høyere enn i Base, fordi capex (22,0 og 21,0 MNOK) og oppstartstapene faller bort, mens egenkapitalen er den samme (576 MNOK).
- **Series B er beholdt** i begge variantene (215 MNOK i mai 2030, pre-money 1 500).
  - I Helsinki-varianten er porten uendret. København-lokalet signeres i sep. 2029, før porten i mars 2030.
  - I varianten uten København erstattes portdelen «København-lokalet signert» (§9) av en signert intensjonsavtale om lokale i Trondheim og et styrevedtak om neste marked (§12 #40). Delen er operasjonell og ikke modellert, så porttabellen er den samme. Series B i varianten følger dermed beslutningen.
  - Test utenfor tabell 6, med samme overstyring som «Base uten Series B»: Helsinki-varianten har laveste kasse 51,9 MNOK (nov. 2032) og 59,1 i des. 2033. Uten begge byene er tallene 80,3 (aug. 2033) og 82,8. Venturelånet trekkes ikke, og Kontroller viser ALT OK. Bare Stavanger-delen «Series B lukket» er da ikke nådd.
- **Ikke modellert:** §11 sier at en norsk by eller pop-up-opphold tar plassen når en by flyttes. Variantene har ingen erstatning, slik §12 #38 angir. De viser hva det koster å la byen vente.

## Årstabell (Base)

| MNOK | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 |
|---|---|---|---|---|---|---|---|
| Faste klinikker i drift ved årsslutt | 1 | 1 | 3 | 5 | 7 | 7 | 7 |
| Pop-up, aktive måneder | 0 | 5 | 7 | 6 | 6 | 6 | 6 |
| Målinger | 1 120 | 9 112 | 19 492 | 41 223 | 70 419 | 91 021 | 97 487 |
| Utnyttelse av teoretisk kapasitet (ekskl. pilot) | 27 % | 52 % | 59 % | 61 % | 65 % | 77 % | 82 % |
| Andel gjentak av målinger | 0 % | 6 % | 20 % | 23 % | 30 % | 42 % | 55 % |
| Omsetning | 3,7 | 39,0 | 92,9 | 202,6 | 355,6 | 470,9 | 513,6 |
| Omsetning per måling (kr) | 3 295 | 4 279 | 4 766 | 4 916 | 5 049 | 5 174 | 5 269 |
| Klinikk-EBITDA (sum klinikker) | −9,9 | −6,3 | −10,3 | −7,7 | 22,6 | 67,8 | 84,1 |
| herav tillegg ledende sykepleier | −0,04 | −0,09 | −0,21 | −0,45 | −0,71 | −0,78 | −0,81 |
| Hovedkontor + FoU | −13,2 | −22,0 | −36,8 | −49,7 | −56,9 | −61,0 | −63,7 |
| **Konsern-EBITDA** | **−23,1** | **−28,3** | **−47,1** | **−57,4** | **−34,3** | **6,7** | **20,4** |
| Årsresultat | −22,8 | −32,1 | −50,4 | −67,3 | −52,9 | −14,1 | −0,1 |
| Capex | −25,1 | −10,8 | −43,5 | −54,9 | −24,2 | −7,4 | −5,0 |
| herav reinvestering utstyr (etter 5 år) | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | −7,4 | −5,0 |
| Kontantstrøm før finansiering | −49,4 | −40,1 | −91,6 | −113,6 | −58,2 | −0,3 | 15,8 |
| Egenkapital hentet | 91 | 270 | 0 | 215 | 0 | 0 | 0 |
| **Kontanter ved årsslutt** | **46,3** | **277,4** | **192,9** | **301,0** | **246,9** | **249,5** | **268,3** |
| FTE ved årsslutt (klinikk + HK) | 22,5 | 30,0 | 67,2 | 117,1 | 141,7 | 151,5 | 153,8 |
| herav hovedkontor | 9,0 | 10,5 | 18,9 | 23,8 | 25,5 | 25,5 | 25,5 |

**Klinikk-EBITDA per klinikk (Base):**

| MNOK | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 |
|---|---|---|---|---|---|---|---|
| Oslo Majorstuen | −9,9 | −4,7 | 8,8 | 14,4 | 15,3 | 15,7 | 16,0 |
| Pop-up-krets | – | −1,6 | −1,5 | −1,2 | −1,3 | −1,3 | −1,3 |
| Oslo Vika | – | – | −10,8 | 3,8 | 9,2 | 10,1 | 10,4 |
| Bergen | – | – | −6,8 | −0,9 | 9,2 | 11,7 | 12,2 |
| København | – | – | – | −12,7 | 5,8 | 11,7 | 12,6 |
| Helsinki | – | – | – | −7,8 | −0,4 | 9,6 | 12,3 |
| Trondheim | – | – | – | −3,2 | −6,2 | 7,8 | 11,7 |
| Stavanger | – | – | – | – | −9,0 | 2,5 | 10,4 |
| **Sum** | **−9,9** | **−6,3** | **−10,3** | **−7,7** | **22,6** | **67,8** | **84,1** |

Hovedkontoret består av lønn, landssjefer, annen drift og sentral merkevare. Det koster 13,2 / 18,5 / 32,8 / 46,7 / 53,9 / 58,0 / 60,7 MNOK i 2027–2033. Fra 2030 er det litt mer enn i v1.2, fordi sentral merkevare er 2 % av en høyere omsetning. FoU og regulatorisk program koster 0 / 3,5 / 4,0 / 3,0 / 3,0 / 3,0 / 3,0 MNOK. Oslo Majorstuen har suite nr. 5 fra september 2029. Derfor er klinikk-EBITDA 14,4 MNOK i 2030, mot 9,4 MNOK i enhetsanalysen med 4 suiter. Tillegget for ledende sykepleier er med i klinikk-EBITDA for de sju faste klinikkene, ikke for pop-up-kretsen. Reinvesteringen påvirker ikke klinikk-EBITDA, bare avskrivninger, renter og kontantstrøm.

### Break-even

| | Base | Nedside | Oppside |
|---|---|---|---|
| Første måned med positiv konsern-EBITDA | feb. 2032 | ikke innen 2033 | mars 2031 |
| Positiv konsern-EBITDA i alle måneder fra og med | aug. 2033 | ikke innen 2033 | aug. 2032 |
| Første år med positiv konsern-EBITDA | **2032** | ikke innen 2033 | 2031 |
| Første år med positiv klinikk-EBITDA (sum klinikker) | 2031 | ikke innen 2033 | 2029 |
| Konsern-EBITDA 2032 / 2033 | 6,7 / 20,4 | −38,9 / −40,3 | 47,3 / 60,2 |

Base går i pluss for et helt år i 2032, med 6,7 MNOK. I 2033 er konsern-EBITDA 20,4 MNOK: klinikkene gir 84,1 MNOK, og hovedkontor og FoU koster 63,7 MNOK. Første positive måned er februar 2032 (0,10 MNOK). Fra februar 2032 er konsern-EBITDA positiv i alle måneder unntatt juli 2032 (−2,9 MNOK) og juli 2033 (−1,9 MNOK), da sesongfaktoren er 0,7. Etter avskrivninger på 25,5 MNOK er årsresultatet −14,1 MNOK i 2032 og −0,1 MNOK i 2033.

## Oslo Majorstuen: enhetsøkonomi ved moden drift

Arket Oslo_enhet regner på Oslo-standarden fra BESLUTNINGER v1.3 §4: 4 suiter med 45-minutters slot, 16 104 målinger i teoretisk kapasitet og 85 % utnyttelse. Med sesongfaktor 0,975 (juli 0,7) gir det 13 346 målinger i året. Pris-, lønns- og kostnadsnivået er 2030 (driftsår 3), med prisnivå 1,1447 (prissteget til 4 990 kr og KPI). Andelen gjentak er 44,2 % og hentes fra modellens Oslo-klinikk i 2030.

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
| Klinikklønn etter roller (17,5 FTE) | −1 685 |
| Tillegg ledende sykepleier (ny i v1.3) | −8 |
| Kurs for leger | −8 |
| Husleie inkl. mva-effekt | −216 |
| Annen drift (service, renhold, compliance) | −294 |
| **Klinikk-EBITDA per måling** | **701** |

| Moden drift, 4 suiter (MNOK/år) | Beløp |
|---|---|
| Omsetning (målinger + følgetjenester) | 64,7 |
| Variable kostnader inkl. varekost følgetjenester | −20,2 |
| Markedsføring (CAC) | −5,7 |
| Klinikklønn etter roller | −22,5 |
| Tillegg ledende sykepleier (70 000 kr × 1,28 × lønnsnivå 1,1249) | −0,10 |
| Kurs (leger) | −0,1 |
| Husleie inkl. mva-effekt | −2,9 |
| Annen klinikkdrift | −3,9 |
| **Klinikk-EBITDA** | **9,4 (14,5 %)** |

Klinikk-EBITDA er 9,35 MNOK, mot 9,45 i v1.2. Forskjellen på 0,10 MNOK er tillegget for ledende sykepleier, slik §12 #29 anslår («ca. 0,1 MNOK per klinikk per år»).

**Bemanning ved moden drift:** 7,7 sykepleiere, 3,3 leger, 3,0 verter, 2,6 bioingeniører/helsesekretærer og 1 klinikksjef, til sammen 17,5 FTE (17,49). Det stemmer med «ca. 17,5 FTE» i BESLUTNINGER v1.3 §4. Tillegget er ikke et eget årsverk: én av sykepleierne får 790 k i stedet for 720 k. Kontrollraden i Forutsetninger viser samme tall som årssnitt etter sesong.

| Moden drift (MNOK/år) | 60 % | 70 % | 80 % | 85 % (Base) | 90 % |
|---|---|---|---|---|---|
| Målinger per år | 9 421 | 10 991 | 12 561 | 13 346 | 14 131 |
| Klinikk-EBITDA, 4 suiter | 2,8 | 5,8 | 8,2 | **9,4** | 10,5 |
| Klinikk-EBITDA-margin | 6,1 % | 10,9 % | 13,4 % | 14,5 % | 15,4 % |
| FTE i klinikken | 13,9 | 15,1 | 16,7 | 17,5 | 18,3 |
| Klinikk-EBITDA med suite nr. 5 | 6,5 | 9,5 | 12,4 | 13,9 | 15,4 |

- **Break-even for klinikken (før HK):** 8 295 målinger i året, ca. 691 i måneden. Det er 51,5 % av teoretisk kapasitet (v1.2: 8 261).
- **Enkel tilbakebetaling, enhetsanalysen:** Capex for 4 suiter er 25,15 MNOK. På moden EBITDA (9,35 MNOK) tar tilbakebetalingen 32,3 måneder.
- **(a) Enkel tilbakebetaling i modellen (§8, mål ≤ 36 mnd.):** Capex inkludert suite nr. 5 er 26,65 MNOK. Klinikk-EBITDA i driftsår 3 (nov. 2029–okt. 2030, med suite nr. 5) er 14,16 MNOK. Det gir **22,6 måneder** (OK).
- **(b) Akkumulert tilbakebetaling fra åpning (§8, mål ≤ 60 mnd.):** Akkumulert klinikk-EBITDA fra januar 2027 (inkludert kostnader før åpning) minus capex blir positiv i måned 53, det vil si **mars 2032** (OK). I v1.2 var det måned 52 (februar 2032).
- **Nedside:** Moden Oslo-EBITDA er −8,4 MNOK (−17,4 %), og klinikken når ikke break-even innen kapasiteten. Ingen av reglene nås.
- **Oppside:** Moden Oslo-EBITDA er 14,5 MNOK (20,5 %), og break-even er 7 475 målinger. Enkel tilbakebetaling er 20,8 måneder i enhetsanalysen og 15,5 måneder på driftsår 3. Akkumulert tilbakebetaling tar 39 måneder (januar 2031).

## Etableringsbudsjett Oslo (arket Etablering_Oslo, Base)

| Post (MNOK) | Til åpning 1.11.2027 | Til P90 (t.o.m. feb. 2028) | Referanse |
|---|---|---|---|
| Ombygging netto etter TI | −16,50 | −16,50 | 16,5 (BESLUTNINGER v1.3 §5) |
| Medisinsk utstyr og IT (4 suiter) | −7,40 | −7,40 | 7,4 (BESLUTNINGER v1.3 §5) |
| App og plattform, eksternt kjøp | −1,25 | −1,25 | 1,25 (BESLUTNINGER v1.3 §5) |
| Bankgaranti (6 mnd. husleie) | −1,20 | −1,20 | 1,2 (BESLUTNINGER v1.3 §8) |
| Lønn før åpning (til åpning: HK 9,11 + klinikk 2,40; til P90: HK 13,66 + klinikk 7,62; klinikklønnen inkluderer tillegget for ledende sykepleier) | −11,52 | −21,28 | 12,1 (notat 08 §2.1) |
| Rekruttering og kurs | −1,21 | −1,23 | 1,2 (notat 06 §10.5) |
| Markedsføring (venteliste og lansering) | −2,33 | −3,53 | 2,8 for hele 2027 (BESLUTNINGER v1.3 §7) |
| Compliance-etablering | −1,50 | −1,50 | 1,5 (notat 08 §2.1) |
| Husleie etter 5 mnd. leiefritt | −0,66 | −1,55 | |
| Annen klinikkdrift | 0,00 | −1,21 | |
| HK annen drift | −1,50 | −2,25 | |
| FoU og regulatorisk program | 0,00 | −0,58 | |
| Omsetning (pilot: 400 x 2 490 kr, deretter drift) | 1,00 | 7,38 | 1,0 (BESLUTNINGER v1.3 §3) |
| Variable kostnader | −0,52 | −2,68 | |
| **A. Kontantbehov før finansiering** | **−44,59** | **−54,80** | |
| Leasing netto og renter | 2,62 | 2,79 | |
| **B. Netto behov som må dekkes med egenkapital og lån** | **−41,97** | **−52,01** | |
| Bro, seed og IN-lån hentet i perioden | 93,0 | 93,0 | |
| Kontanter ved periodens slutt | 51,03 | 40,99 | |

Etableringsbudsjettet er som i v1.2, bortsett fra tillegget for ledende sykepleier fra august 2027: 0,02 MNOK til åpning og 0,05 MNOK til P90. Til P90 er omsetningen lavere enn i v1.0 (7,38 mot 10,37 MNOK), fordi den lineære opptrappingen starter på 25 % i første driftsmåned. I Nedside åpner Oslo 1.2.2028 (P90), og kontantbehovet blir 49,6 MNOK til åpning og 52,7 MNOK til P90. I Oppside er tallene 44,6 og 53,3 MNOK.

## Finansiering og laveste kontantbeholdning

| Kilde | Dato | MNOK | Pre-money (forutsetning) | Post-money |
|---|---|---|---|---|
| Bro (konvertibel, 20 % rabatt) | jan. 2027 | 10 | – | – |
| Seed transje 1 / transje 2 | feb. / mai 2027 | 45 / 36 | 130 | 223,5 |
| Innovasjon Norge oppstartslån | apr. 2027 | 2 | – | – |
| Leasing, IT og felles utstyr (60 mnd., 9 %), inkl. reinvestering | ved hver utstyrsleveranse | 15,7 i sum 2027–33 | – | – |
| Series A (€25 m) | des. 2028 | 270 | 700 | 970 |
| Series B (€20 m) | mai 2030 | 215 | 1 500 | 1 715 |
| **Sum egenkapital** | | **576** | | |
| Venturelån (ramme 80, trekkes fra 2029 når kassen ellers < 20) | – | 0 trukket | – | – |
| Standby-fasilitet (30, fra feb. 2027, siste skanse under 5) | – | 0 trukket | – | – |

- **Laveste kontantbeholdning:** 9,3 MNOK i januar 2027, da bare broen er kommet inn. Det er også laveste punkt før Series A.
- **Trangeste punkt målt i brenning:** **november 2028**, rett før Series A. Kontantene er da 12,4 MNOK og brenningen 3,7 MNOK i måneden (snitt siste 6 mnd.). Det gir **3,3 måneder** i kassen (3,34). Kravet i BESLUTNINGER v1.3 §9 er minst 3 måneder.
- **Series B:** Kassen er 158,8 MNOK i april 2030, rett før runden, og 366,5 MNOK i mai 2030. Etter runden er den aldri under 246,5 MNOK (juli 2032).
- **Største finansieringsbehov:** Akkumulert kontantstrøm før finansiering er på sitt dypeste i november 2032, med −355,0 MNOK. Den er −352,9 MNOK ved utgangen av 2031 og −337,3 MNOK ved utgangen av 2033.
- **Kontanter:** 246,9 MNOK ved utgangen av 2031 og 268,3 MNOK ved utgangen av 2033. Verken venturelånet eller standby-fasiliteten trekkes i Base. Gjeld ved utgangen av 2033 (leasing og IN-lån) er 5,8 MNOK.

| Laveste kontanter og brenning | Base | Nedside | Oppside |
|---|---|---|---|
| Laveste kontantbeholdning (MNOK) | 9,3 (jan. 2027) | 5,0 (fra juni 2033) | 9,3 (jan. 2027) |
| Laveste kontanter før Series A / forlengelse | 9,3 (jan. 2027) | 9,7 (jan. 2027) | 9,3 (jan. 2027) |
| Færrest måneder brenning | 3,3 (nov. 2028) | **1,1 (juli 2033)** | 4,9 (nov. 2028) |
| Kontanter / brenning i den måneden | 12,4 / −3,7 | 5,0 / −4,6 | 16,7 / −3,4 |
| Dypeste akk. kontantstrøm før finansiering | −355,0 (nov. 2032) | −278,9 (des. 2033) | −282,6 (juli 2031) |
| Venturelån / standby trukket | 0 / 0 | 80,0 / 29,5 | 0 / 0 |

**Eiertabell (fullt utvannet, indikativ, Base):**

| Eier | Etter seed | Etter Series A | Etter Series B |
|---|---|---|---|
| Gründere | 48,2 % | 32,2 % | 28,2 % |
| ESOP (10 % etter seed, fylt opp til 12 % i A) | 10,0 % | 12,0 % | 10,5 % |
| Bro-investorer | 5,6 % | 3,7 % | 3,3 % |
| Seed-investorer | 36,2 % | 24,2 % | 21,2 % |
| Series A | – | 27,8 % | 24,3 % |
| Series B | – | – | 12,5 % |

Series B er €20 m (215 MNOK) på pre-money 1 500 og post-money 1 715 (BESLUTNINGER v1.3 §9 og §12 #28). B-investorene tar 12,5 %, og gründerne eier 28,2 % etter B. Gründerandelen er verdt 483,0 MNOK på post-money (indikativt), mot 724,5 i v1.2. Verdien er gründerandelen etter A ganger pre-money for B (32,2 % × 1 500). Den følger altså pre-money og avhenger ikke av B-beløpet. Endringen påvirker ingen andre tall i modellen.

**Nedside:**
- **Forlengelse:** Innsideforlengelsen på 100 MNOK i juni 2029 tas inn på pre-money 250 og post-money 350, altså 28,6 % til investorene i forlengelsen. Etter den eier gründerne 31,8 %, ESOP 12,0 %, bro-investorene 3,7 % og seed-investorene 23,9 %. Egenkapitalen blir 191 MNOK.
- **Venturelån:** Lånet trekkes med 23,0 MNOK i januar–mai 2029, 0,8 i desember 2031, 44,5 i 2032 og 11,7 i januar–februar 2033. Rammen på 80 MNOK er brukt opp i februar 2033, samme måned som utstyret i Oslo byttes (7,4 MNOK; Oslo åpnet feb. 2028 i Nedside).
- **Standby:** Fasiliteten trekkes deretter med 29,5 MNOK i juni–desember 2033. Det er 0,5 MNOK under rammen på 30.
- **Gjeld:** 111,0 MNOK ved utgangen av 2033.
- **Styrevedtak:** Etter BESLUTNINGER v1.3 §11 og §12 #21 skal styret vedta restrukturering, salg eller avvikling innen 31.03.2029 hvis porten for Series A ikke nås. Modellen viser «ingen handling»-banen og er ikke en plan.

## Scenarioer

Scenariotabellen ligger som statisk tabell 7 i Sensitivitet, beregnet i Python/LibreOffice.

| Nøkkeltall | Base | Nedside | Oppside |
|---|---|---|---|
| Åpning Oslo | nov. 2027 | feb. 2028 | nov. 2027 |
| Faste klinikker ved utgangen av 2033 | 7 | 1 | 7 |
| Målinger 2028 / 2031 / 2033 | 9 112 / 70 419 / 97 487 | 5 981 / 12 012 / 12 012 | 10 676 / 77 072 / 101 182 |
| Omsetning 2028 / 2031 / 2033 | 39,0 / 355,6 / 513,6 | 21,8 / 49,0 / 51,6 | 45,6 / 408,6 / 561,7 |
| Klinikk-EBITDA 2029 / 2031 / 2033 | −10,3 / 22,6 / 84,1 | −10,7 / −7,3 / −7,4 | 2,5 / 63,2 / 124,9 |
| Konsern-EBITDA 2031 / 2032 / 2033 | −34,3 / 6,7 / 20,4 | −38,0 / −38,9 / −40,3 | 5,3 / 47,3 / 60,2 |
| Første måned med positiv konsern-EBITDA | feb. 2032 | ikke innen 2033 | mars 2031 |
| Første år med positiv konsern-EBITDA | 2032 | ikke innen 2033 | 2031 |
| Oslo klinikk-EBITDA, moden drift | 9,4 (14,5 %) | −8,4 (−17,4 %) | 14,5 (20,5 %) |
| Oslo break-even (målinger per år) | 8 295 | ikke innen kapasiteten | 7 475 |
| Oslo tilbakebetaling: enhetsanalyse / (a) driftsår 3 / (b) akkumulert | 32,3 / 22,6 mnd. / 53 mnd. (mars 2032) | ingen / ingen / ikke innen des. 2033 | 20,8 / 15,5 mnd. / 39 mnd. (jan. 2031) |
| Faste klinikker som når (a) / (b) / begge | 7 / 7 / 7 av 7 | 0 / 0 / 0 av 1 | 7 / 7 / 7 av 7 |
| Pop-up: laveste klinikk-EBITDA i et kalenderår 2029–2033 (tak −1,5) | −1,49 (2029) | ikke med | −0,49 (2029) |
| Kontantbehov til åpning / til P90 | 44,6 / 54,8 | 49,6 / 52,7 | 44,6 / 53,3 |
| Færrest måneder brenning | 3,3 (nov. 2028) | **1,1 (juli 2033)** | 4,9 (nov. 2028) |
| Dypeste akk. kontantstrøm før finansiering | −355,0 (nov. 2032) | −278,9 (des. 2033) | −282,6 (juli 2031) |
| Egenkapital / venturelån / standby | 576 / 0 / 0 | 191 / 80,0 / 29,5 | 576 / 0 / 0 |
| Kontanter des. 2031 / des. 2033 | 246,9 / 268,3 | 20,0 / 5,0 | 331,0 / 437,9 |
| Modellerte portdeler som ikke er nådd | 0 | 17 av 17 | 0 |
| Kontrollstatus | ALT OK | SJEKK (bare kravet om 3 mnd. brenning) | ALT OK |

| Nedside / Oppside (MNOK) | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 |
|---|---|---|---|---|---|---|---|
| Nedside: omsetning | 0,0 | 21,8 | 41,1 | 48,3 | 49,0 | 50,2 | 51,6 |
| Nedside: konsern-EBITDA | −20,0 | −37,2 | −36,3 | −36,9 | −38,0 | −38,9 | −40,3 |
| Nedside: kontanter ved årsslutt | 52,5 | 13,0 | 98,6 | 59,9 | 20,0 | 20,0 | 5,0 |
| Oppside: omsetning | 5,0 | 45,6 | 109,5 | 237,1 | 408,6 | 522,0 | 561,7 |
| Oppside: konsern-EBITDA | −22,3 | −24,6 | −34,6 | −31,8 | 5,3 | 47,3 | 60,2 |
| Oppside: kontanter ved årsslutt | 47,1 | 282,0 | 210,1 | 344,4 | 331,0 | 376,2 | 437,9 |

- **Base:** BESLUTNINGER v1.3 slik den står. Det betyr:
  - prissteg til 4 990 kr fra 1.1.2029 og lineær opptrapping 25 → 65 → 85 %
  - alle åpninger på datoene i §8, med Stavanger fast i aug. 2031
  - København på DKK 4 250 (Standard, 450 m²) og Helsinki på EUR 399
  - Series B på 215 MNOK (pre-money 1 500), ledende sykepleier på 790 k og reinvestering av utstyr etter 5 år.
- **Nedside (portstyrt, §12 #13):**
  - Priser: 3 990 kr (fallback ved prisporten) og ingen prissteg, bare KPI. De øvrige prisene følger notat 08 §2.1: medlem 3 390, grunnlegger 3 290, Sammen 7 190, B2B 3 200 og forsikring 3 400.
  - Volum −10 % (lineær opptrapping 22,5 → 58,5 → 76,5 %).
  - Kostnader: lab 700 kr og CAC 1 200 kr. Tillegget for ledende sykepleier gjelder også Oslo i Nedside.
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

## Porter (BESLUTNINGER v1.3 §3, §8 og §9)

Porttabellen ligger nederst i Klinikker. Hver port måles på beslutningsdatoen i BESLUTNINGER v1.3. Der teksten ikke angir en snittperiode (Vika og København), måles beslutningsmåneden alene. Utnyttelse er målraden før sesong i Månedlig («Utnyttelse (mål, andel av teoretisk)»), altså den lineære opptrappingen per driftsmåned. Pop-up-belegg er samme rad for pop-up-oppholdene før beslutningsdatoen. Portene er informative: Base og Oppside følger datoene i §8 og §9, og Nedside er portstyrt ved konstruksjon. Ingen terskel er endret.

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
| | Oslo klinikk-EBITDA, sep. 2028 (MNOK) | ≥ −0,1 | −0,09 OK | −1,24 IKKE OK | 0,12 OK |
| | Oslo klinikk-EBITDA, okt. 2028 (MNOK) | ≥ −0,1 | 0,02 OK | −1,19 IKKE OK | 0,19 OK |
| | CAC (input i modellen) | ≤ 800 kr | 700 OK | 1 200 IKKE OK | 600 OK |
| Series B (term sheet mars 2030, §9) | Oslo klinikk-EBITDA, feb. / mars 2030 (MNOK) | > 0 | 1,22 / 1,22 OK | −0,77 / −0,75 IKKE OK | 1,78 / 1,78 OK |
| | Vika klinikk-EBITDA, feb. / mars 2030 (MNOK) | > 0 | 0,03 / 0,13 OK | 0 / 0 IKKE OK | 0,53 / 0,60 OK |

Base og Oppside passerer alle 17 modellerte portdeler. Nedside passerer ingen. Marginene i Base er små, slik §8 sier:
- Oslo-EBITDA i september 2028 er −0,090 MNOK mot kravet −0,1. Marginen er ca. 10 000 kr, mot ca. 17 000 kr i v1.2, fordi tillegget for ledende sykepleier kommer fra august 2027.
- Pop-up-porten gir 46,8 % mot kravet på 45 %.
- Vika har 0,03 MNOK i februar 2030.

Pop-up-belegget er `inp_PopupUtn` (70 % i Base), så Stavanger-porten er oppfylt ved konstruksjon. Det er de faktiske oppholdene i Stavanger i 2028–2030 som avgjør.

**Operasjonelle deler (operasjonell – ikke modellert):**
- Prisport (§3): betalingsvilje-studie (n ≈ 1 000) og A/B-test 3 990 / 4 490 / 4 990 kr. Konverteringen på 4 490 må være ≥ 80 % av 3 990, ellers 3 990 kr (Nedside).
- Prissteg (§3): konverteringen i 4 990-armen ≥ 85 % av 4 490-armen og NPS ≥ 70.
- Pop-up (§8): ≥ 1 500 på venteliste i Bergen.
- Vika (§8): ≥ 5 signerte B2B-avtaler. Leien signeres med forbehold om Series A.
- Bergen fast (§8): ventelisteforhold ≥ 3:1.
- København (§8): Series B-prosess startet, bindende momsafgørelse (prisen holdes også ved 25 % moms) og lokal pristest: konverteringen på DKK 4 250 er ≥ 80 % av konverteringen på DKK 3 750 (ny i v1.3, §12 #26).
- Helsinki (§8): lisens fra LVV/Valvira, pilotavtale med forsikringsselskap og lokal pristest: konverteringen på EUR 399 er ≥ 80 % av konverteringen på EUR 349 (ny i v1.3, §12 #26).
- Stavanger fast (§8): ingen operasjonelle deler i tillegg. Begge delene er modellert.
- Series A (§9): NPS ≥ 70, ≥ 40 % av de første kundene har forhåndsbetalt medlemskap eller ny time, og ≥ 10 B2B-avtaler. CAC måles som løpende betalt CAC, glidende 3 måneder (§12 #31). Modellen bruker CAC-inputen.
- Series B (§9): Bergen åpnet på plan (følger av tidsplanen) og København-lokalet signert. Består ikke København pristesten, erstattes den siste delen av en signert intensjonsavtale om lokale i Trondheim og et styrevedtak om neste marked (§12 #40).

## Tilbakebetaling per klinikk (BESLUTNINGER v1.3 §8 og §12 #18 og #27)

§8 sier at vi styrer på tilbakebetaling per klinikk og capex, med to krav. En by som ikke kan nå begge i modellen, tas ikke inn i Base. For klinikker som ikke har hatt 60 måneder innen modellhorisonten (des. 2033), brukes modellens lineære anslag for regel (b). Pop-up-kretsen er et test- og kundeanskaffelsesverktøy og er utenfor regelen. Tabellen nederst i Klinikker regner begge reglene for hver klinikk. Det er en styringsregel, ikke en port, og målene er ikke endret.

- **(a) Enkel tilbakebetaling** = capex effektivt / klinikk-EBITDA i driftsår 3 (driftsmåned 25–36), mot ≤ 36 måneder. Er driftsår 3 ikke fullt innen desember 2033, annualiseres de tilgjengelige månedene (sum × 12 / antall måneder). Uten slike måneder står «for tidlig». En klinikk som ikke er med i scenarioet (i Nedside og i variantene), står som «ikke med», og statuskolonnene viser «-». Annualiseringen er ikke sesongjustert. For Stavanger (5 måneder, aug.–des. 2033) er juli ikke med, så tallet er litt for gunstig.
- **(b) Akkumulert tilbakebetaling** = første måned fra åpning der akkumulert klinikk-EBITDA fra januar 2027, inkludert kostnader før åpning, minus capex er ≥ 0. Kravet er ≤ 60 måneder.
  - Er klinikken tilbakebetalt innen desember 2033, er det faktiske tallet status.
  - Har klinikken hatt 60 måneder uten å bli tilbakebetalt, er status IKKE OK.
  - Har den hatt færre enn 60 måneder, avgjør anslaget i kolonne M. Anslaget er måneder i modellen + gjenstående underskudd i des. 2033 / (klinikk-EBITDA i 2033 / 12), rundet opp og uten videre vekst. Status er da «OK (anslag N mnd)» eller «IKKE OK (anslag N mnd)», og merknaden viser hvor mange av de 60 månedene som ligger i modellen.
  - Tellingene på Forside og i Klinikker teller begge OK-formene.
- **Pop-up-kretsen** står som «ikke relevant (test- og anskaffelsesverktøy)» i begge kolonnene og telles ikke. Taket på −1,5 MNOK i klinikk-EBITDA per år kontrolleres i Kontroller (se under).
- **Driftsmåneder og capex:** Driftsmånedene telles fra åpning. Capex er effektiv capex ved åpning inkludert suite nr. 5, uten garanti. Reinvesteringen er ikke med, fordi den kommer i driftsmåned 61, etter 60-månedersgrensen.

| Klinikk (Base) | Åpning | Capex effektivt | Driftsår 3: mnd. i modellen | Klinikk-EBITDA driftsår 3 (MNOK/år) | (a) enkel, mnd. (≤ 36) | Mnd. fra åpning til des. 2033 | Akk. EBITDA minus capex des. 2033 | (b) akkumulert, mnd. (≤ 60) |
|---|---|---|---|---|---|---|---|---|
| Oslo Majorstuen | nov. 2027 | 26,65 | 12 | 14,16 | 22,6 OK | 74 | 28,7 | 53 (mars 2032) OK |
| Pop-up-krets | aug. 2028 | 5,0 | 12 | −1,24 | ikke relevant | 65 | −13,2 | ikke relevant |
| Oslo Vika | mai 2029 | 21,0 | 12 | 9,70 | 26,0 OK | 56 | 1,7 | 55 (nov. 2033) OK |
| Bergen | nov. 2029 | 21,0 | 12 | 11,53 | 21,9 OK | 50 | 4,3 | 46 (aug. 2033) OK |
| København | mai 2030 | 20,96 | 12 | 12,23 | 20,6 OK | 44 | −3,5 | OK (anslag 48 mnd) |
| Helsinki | nov. 2030 | 22,0 | 12 | 12,10 | 21,8 OK | 38 | −8,3 | OK (anslag 47 mnd) |
| Trondheim | feb. 2031 | 21,0 | 11 (annualisert) | 11,66 | 21,6 OK | 35 | −11,0 | OK (anslag 47 mnd) |
| Stavanger | aug. 2031 | 21,0 | 5 (annualisert) | 12,03 | 21,0 OK | 29 | −17,1 | OK (anslag 49 mnd) |

**Status i Base:**
- Alle sju faste klinikker når regel (a), med 20,6–26,0 måneder.
- Alle sju når regel (b). Tre er tilbakebetalt innen desember 2033: Oslo Majorstuen (53 måneder), Vika (55) og Bergen (46). Fire når regelen på anslaget: København (48), Helsinki (47), Trondheim (47) og Stavanger (49).
- Tellingen er **7 / 7 / 7 av 7**.

**København og Helsinki** brøt regel (a) i v1.2 (44,8 og 46,9 måneder, anslag for (b) ca. 89–90). Med prisene og formatet i v1.3 er tallene 20,6 og 21,8 måneder, og avviket mot §8 i v1.2 er borte. Capex i København er 26,2 MNOK inkl. moms, 20,96 etter fradrag for inngående moms.

**Svakhetene i tallene:**
- Vika har minst margin på (b): 55 av 60 måneder (nov. 2033).
- Anslagene er lineære uten vekst etter 2033, og de er derfor indikative. For de fire klinikkene som vurderes på anslag, er akkumulert EBITDA minus capex fortsatt −3,5 til −17,1 MNOK i des. 2033.

**Oppside og Nedside:**
- I Oppside når alle sju faste klinikker regel (a), med 13,9–16,8 måneder. Regel (b) er nådd for Oslo (39), Vika (35), Bergen (31), København (31), Helsinki (31) og Trondheim (31). Stavanger når den på anslaget (31). Tellingen er 7 / 7 / 7.
- I Nedside når Oslo ingen av reglene (0 / 0 / 0 av 1).

**Pop-up-taket (Kontroller, BESLUTNINGER v1.3 §8 og §12 #27):**

| Pop-up, klinikk-EBITDA (MNOK) | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | Kontroll (laveste 2029–2033 ≥ −1,5) |
|---|---|---|---|---|---|---|---|
| Base | −1,57 (oppstartsår, opplysning) | −1,49 | −1,22 | −1,26 | −1,30 | −1,35 | −1,49 OK |
| Oppside | −1,20 (opplysning) | −0,49 | −0,31 | −0,33 | −0,35 | −0,36 | −0,49 OK |
| Nedside | ikke med | – | – | – | – | – | 0 OK |
| Base uten prissteg (variant) | −1,57 (opplysning) | −1,99 | −1,67 | −1,72 | −1,78 | −1,84 | −1,99 FEIL |

Taket måles per kalenderår fra 2029, som er første hele driftsår. Oppstartsåret 2028 er unntatt (§8 og §12 #36). §8 budsjetterer 2028 til ca. −1,6 MNOK, og modellen gir −1,57. Taket er ikke justert for å passere. Base ligger 0,014 MNOK innenfor taket i 2029. Telles 2028 med, bryter Base taket med 0,07 MNOK. Uten prissteget bryter pop-up-kretsen taket i alle år 2029–2033. Pop-up-tallene er de samme i variantene for neste bølge som i Base.

**Nedskalering av kretsen (§12 #36), testet utenfor modellen:** Inputen er kolonnen «Mnd» i tabellen over pop-up-oppholdene i Klinikker (blå, én per opphold). Testen kjørte kopier av generatoren med kortere opphold i «Base uten prissteg». Belegget (`inp_PopupUtn`) og alt annet er uendret.

| Pop-up, klinikk-EBITDA (MNOK) | Aktive mnd. 2029–2033 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | Kontroll (laveste 2029–2033) |
|---|---|---|---|---|---|---|---|---|
| Uten prissteg, som i modellen: 3 mnd. per opphold | 7 / 6 / 6 / 6 / 6 | −1,57 | −1,99 | −1,67 | −1,72 | −1,78 | −1,84 | −1,99 FEIL |
| Uten prissteg, 3 + 2 mnd. per år (opphold 2, 4, 6, 8, 10 og 12 på 2 mnd.) | 5 / 5 / 5 / 5 / 5 | −1,57 | −1,43 | −1,39 | −1,44 | −1,49 | −1,54 | −1,54 FEIL (2033) |
| Uten prissteg, 2 mnd. per opphold fra 2029 (opphold 3–12) | 5 / 4 / 4 / 4 / 4 | −1,57 | −1,43 | −1,11 | −1,15 | −1,19 | −1,23 | −1,43 OK |
| Uten prissteg, 2 mnd. per opphold fra nov. 2028 (opphold 2–12) | 4 / 4 / 4 / 4 / 4 | −1,57 | −1,13 | −1,11 | −1,15 | −1,19 | −1,23 | −1,23 OK |
| Base med prissteg, 2 mnd. per opphold fra nov. 2028 | 4 / 4 / 4 / 4 / 4 | −1,57 | −0,84 | −0,81 | −0,84 | −0,87 | −0,90 | −0,90 OK |

- Kretsen taper ca. 0,28–0,31 MNOK per aktiv måned uten prissteg, og tapet vokser med lønnen. Med 4 aktive måneder i året (to opphold à 2 måneder) holder taket i alle år 2029–2033. Med 5 måneder brytes det i 2033.
- Med 2 måneder per opphold gir kretsen ca. 410 målinger per opphold i stedet for ca. 620. Det er en tredjedel færre målinger som grunnlag for portene i Trondheim og Stavanger. I modellen er portene for pop-up-belegg uendret, fordi belegget er input.
- Konsern-EBITDA bedres med ca. 0,6 MNOK per år i banen uten prissteg (−15,1 mot −15,7 MNOK i 2033), og Kontroller viser da ALT OK i den banen, fordi pop-up-taket var det eneste som ga SJEKK.
- Modellen er ikke endret. For å gjenta testen: sett «Mnd» til 2 for opphold 2–12 i Klinikker, velg Base og sett `inp_NyListe2029` til 0 i kolonne D.

## Sensitivitet (arket Sensitivitet, Base)

Tabell 1–5 er formelbaserte og bygger på Oslo-enhetsøkonomien og Series A. Alle EBITDA-tall er ca. 0,1 MNOK lavere enn i v1.2 på grunn av tillegget for ledende sykepleier. Tabell 6 og 7 er statiske kjøringer (brun tekst).

**1. Oslo klinikk-EBITDA, moden drift (MNOK), listepris 2029 x utnyttelse:**

| Listepris 2029 (kr) | 60 % | 70 % | 80 % | 85 % | 90 % | Merknad |
|---|---|---|---|---|---|---|
| 3 990 | −6,2 | −4,7 | −3,8 | −3,4 | −2,9 | Prisport-fallback (Nedside-pris) |
| 4 490 | −1,7 | 0,6 | 2,2 | 3,0 | 3,8 | Uten prissteg og uten KPI i 2029 |
| 4 624,7 | −0,5 | 2,0 | 3,8 | 4,7 | 5,6 | Uten prissteg (4 490 + KPI fra 2029) |
| 4 990 | 2,8 | 5,8 | 8,2 | **9,4** | 10,5 | Med prissteg (Base) |
| 5 290 | 5,5 | 9,0 | 11,8 | 13,2 | 14,6 | Oppside |

**2. Oslo klinikk-EBITDA, moden drift (MNOK), labkost x legeminutter:**

| Lab (kr) | 20 min | 22 min | 25 min | 30 min | 35 min |
|---|---|---|---|---|---|
| 450 | 10,7 | 10,1 | 9,1 | 7,5 | 5,9 |
| 500 | 10,0 | **9,4** | 8,4 | 6,8 | 5,2 |
| 650 | 7,8 | 7,2 | 6,2 | 4,6 | 3,0 |
| 700 | 7,1 | 6,4 | 5,5 | 3,9 | 2,2 |
| 900 | 4,2 | 3,5 | 2,6 | 0,9 | −0,7 |

**3. Oslo klinikk-EBITDA, moden drift (MNOK), med og uten prissteget x labkost:**

| Lab (kr) | Uten prissteg (4 624,7) | Med prissteg (4 990) | Effekt av prissteget | Margin uten | Margin med |
|---|---|---|---|---|---|
| 450 | 5,4 | 10,1 | 4,6 | 9,1 % | 15,6 % |
| 500 | 4,7 | **9,4** | 4,6 | 7,8 % | 14,5 % |
| 650 | 2,5 | 7,2 | 4,6 | 4,2 % | 11,1 % |
| 700 | 1,8 | 6,4 | 4,6 | 3,0 % | 9,9 % |

**4. Forsinket Series A, med driften uendret (laveste kontanter, MNOK):**

| Forsinkelse | Laveste kontanter | Måned |
|---|---|---|
| 0 mnd. | 9,3 | jan. 2027 |
| 3 mnd. | **−4,0** | feb. 2029 |
| 6 mnd. | **−27,2** | mai 2029 |

Gapet ved 6 måneders forsinkelse (27,2 MNOK) er mindre enn standby-fasiliteten på 30 MNOK. Tabellen regner uten standby og uten renteeffekt.

**5. Enkeltvariabler (Oslo klinikk-EBITDA ved moden drift, Base 9,4 MNOK):**

| Variabel | Lav / høy | EBITDA lav / høy |
|---|---|---|
| Listepris 2029 (uten prissteg / Oppside) | 4 624,7 / 5 290 kr | 4,7 / 13,2 |
| Labkost per panel | 450 / 900 kr | 10,1 / 3,5 |
| Legeminutter per måling | 20 / 30 | 10,0 / 6,8 |
| CAC per ny kunde | 400 / 1 200 kr | 11,8 / 5,3 |
| Utnyttelse moden drift | 70 / 90 % | 5,8 / 10,5 |

**6. Statiske varianter for konsernet (prissteg, pris og format i København og Helsinki, pause i utrullingen, by til neste bølge, reinvestering og Series B):**

| Variant | Konsern-EBITDA 2031 / 2032 / 2033 | Første år positiv konsern-EBITDA | Klinikk-EBITDA 2033 | Kontanter des. 2033 | Oslo moden EBITDA | Færrest mnd. brenning | Dypeste akk. kontantstrøm før fin. | Faste klinikker (a) / (b) / begge |
|---|---|---|---|---|---|---|---|---|
| Base med prissteg (4 990) | −34,3 / 6,7 / 20,4 | 2032 | 84,1 | 268,3 | 9,4 | 3,3 | −355,0 | 7 / 7 / 7 av 7 |
| Base uten prissteg (4 490 + KPI) | −59,5 / −26,4 / −15,7 | ikke innen 2033 | 47,3 | 148,8 | 4,7 | 3,3 | −452,7 | 0 / 0 / 0 av 7 |
| Oppside med prissteg (5 290) | 5,3 / 47,3 / 60,2 | 2031 | 124,9 | 437,9 | 14,5 | 4,9 | −282,6 | 7 / 7 / 7 av 7 |
| Oppside uten prissteg (4 490 + KPI) | −44,4 / −15,9 / −7,6 | ikke innen 2033 | 55,7 | 206,8 | 5,8 | 4,9 | −397,7 | 6 / 3 / 3 av 7 |
| Base med v1.2-pris og -format i København og Helsinki (DKK 3 950 flaggskip / EUR 359) | −42,8 / −4,9 / 8,1 | 2033 | 71,6 | 229,0 | 9,4 | 3,3 | −380,1 | 5 / 5 / 5 av 7 |
| Base uten prissteg, utrulling pauset etter København | −32,8 / −27,0 / −27,4 | ikke innen 2033 | 27,8 | 247,0 | 4,7 | 3,3 | −359,3 | 0 / 0 / 0 av 4 |
| Base, Helsinki til neste bølge (pristesten holder ikke; ingen erstatning) | −31,4 / 0,2 / 11,4 | 2032 | 71,9 | 290,0 | 9,4 | 3,3 | −325,4 | 6 / 6 / 6 av 6 |
| Base, København og Helsinki til neste bølge (begge pristestene holder ikke; ingen erstatning) | −33,4 / −7,3 / 3,2 | 2033 | 59,3 | 313,7 | 9,4 | 3,3 | −298,9 | 5 / 5 / 5 av 5 |
| Base uten reinvestering av utstyr | −34,3 / 6,7 / 20,4 | 2032 | 84,1 | 278,5 | 9,4 | 3,3 | −353,9 | 7 / 7 / 7 av 7 |
| Base uten Series B | −34,3 / 6,7 / 20,4 | 2032 | 84,1 | 37,4 | 9,4 | 3,3 | −355,0 | 7 / 7 / 7 av 7 |

**Slik er variantene definert:**
- **Uten prissteg:** `inp_NyListe2029` = 0, med alt annet likt, også full utrulling.
- **v1.2-pris og -format:** Varianten setter tilbake v1.2-verdiene for København og Helsinki og beholder resten av v1.3, også tillegget for ledende sykepleier.
  - København: DKK 3 950, Flaggskip DK, 567 m², ombygging 20,7 + utstyr 9,3 = 30,0 MNOK inkl. moms (24,0 etter fradrag).
  - Helsinki: EUR 359.
  - Effekten av beslutningene i §12 #23–25 er dermed 12,3 MNOK i konsern-EBITDA 2033 (20,4 mot 8,1) og 39,3 MNOK i kassen i des. 2033 (268,3 mot 229,0).
  - I varianten bryter København og Helsinki regel (a): 45,8 og 47,8 måneder, anslag (b) 91 og 91. Klinikk-EBITDA 2033 er 6,6 og 5,7 MNOK.
  - Første positive måned er juni 2032, som i v1.2. Konsern-EBITDA er 0,7–0,8 MNOK lavere enn v1.2 Base (−42,1 / −4,1 / 8,9), og forskjellen er tillegget for ledende sykepleier.
- **Pause etter København** (BESLUTNINGER v1.3 §3 og §11: uten prissteget settes utrullingen etter København på vent):
  - Prissteg: `inp_NyListe2029` = 0.
  - Klinikker: Helsinki, Trondheim og Stavanger åpnes ikke som faste klinikker (scenarioflagget i Klinikker er 0). Pop-up-kretsen fortsetter med alle opphold.
  - Hovedkontor: Landssjefen for Finland faller bort av seg selv, fordi Helsinki ikke er med. Prosjektlederen for utrulling har ingen åpninger etter København (mai 2030) og er satt til 0 FTE fra 2031. Roller som betjener alle klinikker (kundeservice, B2B, hudlege-hub, Academy og growth) er beholdt. Hovedkontoret har 23,5 FTE i 2033 mot 25,5 og koster 52,2 MNOK mot 60,0 i «Base uten prissteg». Forskjellen er landssjefen, prosjektlederen med HK-drift per årsverk og lavere sentral merkevare (2 % av omsetningen).
  - Series B (215 MNOK) er beholdt.
  - Resultat: Omsetningen i 2033 er 285,0 MNOK. Konsern-EBITDA er lavere enn i «Base uten prissteg» (−27,4 mot −15,7 i 2033), fordi de tre klinikkene som ikke åpnes, ville gitt 19,5 MNOK i klinikk-EBITDA i 2033. Men kassen i des. 2033 er 247,0 mot 148,8 MNOK, og det dypeste finansieringsbehovet er −359,3 mot −452,7 MNOK.
  - Ingen av de fire faste klinikkene når tilbakebetalingsregelen. København har (a) 36,9 måneder og anslag (b) 78.
  - Kontroller viser SJEKK fordi pop-up-taket brytes (−1,99 MNOK i 2029). To portdeler er ikke nådd (Vika i feb. og mars 2030).
- **Til neste bølge** (§8, §11 og §12 #38): Base med prissteg. Helsinki, eller København og Helsinki, åpnes ikke fordi den lokale pristesten ikke holder, og ingen by tar plassen. Bare scenarioflagget i Klinikker er 0. Klinikkens kostnader, compliance-etableringen og landssjefen i landet faller bort med flagget. De andre HK-rollene og Series B er som i Base. Tall og forklaring står under Tillegg etter kontrollen av v1.3.
- **Uten reinvestering:** `inp_ReinvAndel` = 0, som i v1.1.
- **Uten Series B:** `inp_BBelop` = 0 med driften uendret.
  - Kassen faller til 21,5 MNOK i 2032 og er 37,4 MNOK i desember 2033. Den går aldri under 20 MNOK, så venturelånet trekkes ikke.
  - Trangeste punkt er fortsatt 3,3 måneders brenning (nov. 2028), og Kontroller viser ALT OK. Egenkapitalen blir 361 MNOK.
  - Stavanger-porten («Series B lukket») er da ikke nådd.
  - I v1.2 trakk samme variant 25,8 MNOK i venturelån og kom ned i 2,9 måneders brenning.
- **Kontrollstatus:**
  - ALT OK: Base, Oppside, v1.2-pris og -format, de to variantene for neste bølge, uten reinvestering og uten Series B.
  - SJEKK: Base uten prissteg, Oppside uten prissteg og pausevarianten, fordi pop-up-kretsen bryter taket. Laveste år er −1,99, −1,52 og −1,99 MNOK, alle i 2029. Alle andre kontroller er OK i disse variantene.
  - Portdeler som ikke nås: Uten prissteg har Vika negativ klinikk-EBITDA i Series B-porten, i februar og mars 2030 i Base (og i pausevarianten) og i februar 2030 i Oppside. Uten Series B nås ikke Stavanger-delen «Series B lukket». De andre variantene passerer alle 17 delene. I varianten uten København erstattes den operasjonelle delen «København-lokalet signert» i Series B-porten av intensjonsavtalen om lokale i Trondheim og styrevedtaket om neste marked (§12 #40, ikke modellert).

## Nøkkelrisikoer i tall

1. **Prissteget bærer planen.**
   - Uten prissteget faller moden Oslo-EBITDA fra 9,4 til 4,7 MNOK. Konsern-EBITDA i 2033 blir −15,7 MNOK i stedet for 20,4, og kontantene ved utgangen av 2033 blir 148,8 MNOK i stedet for 268,3.
   - Det dypeste finansieringsbehovet øker fra 355,0 til 452,7 MNOK.
   - Ingen faste klinikker når tilbakebetalingsregelen, og pop-up-kretsen bryter taket.
   - Pauses utrullingen etter København, slik §3 og §11 sier, blir kassen 247,0 MNOK i 2033, men konsern-EBITDA blir −27,4 MNOK, og ingen av de fire klinikkene når regelen.
2. **Break-even er tynn.** Base går i pluss for et helt år i 2032, med 6,7 MNOK, og i 2033 er tallet 20,4 MNOK. Klinikkene (84,1 MNOK) dekker hovedkontor og FoU (63,7 MNOK). Juli gir fortsatt minus (−2,9 MNOK i 2032 og −1,9 i 2033), og årsresultatet er −14,1 MNOK i 2032 og −0,1 i 2033 etter avskrivninger.
3. **Små marginer i portene.** Oslo-EBITDA i september 2028 er −0,09 MNOK mot kravet −0,1, med ca. 10 000 kr i margin. Vika har 0,03 MNOK i februar 2030. En litt tregere opptrapping flytter Series A, Vika og København.
4. **Series A er kritisk.** Tre måneders forsinkelse gir et gap på 4,0 MNOK, og seks måneders forsinkelse gir 27,2 MNOK. Standby-fasiliteten på 30 MNOK dekker begge.
5. **Nedside.** Én klinikk på 3 990 kr bærer ikke hovedkontoret. Konsern-EBITDA ligger på −36 til −40 MNOK hvert år fra 2028. Venturelånet er brukt opp i februar 2033. Standby-fasiliteten trekkes med 29,5 av 30 MNOK, og kassen er 5,0 MNOK fra juni 2033 (1,1 måneders brenning i juli). Derfor krever §11 et styrevedtak innen 31.03.2029.
6. **Prisen i København og Helsinki.** v1.3 hever prisene til DKK 4 250 og EUR 399 i 2027-nivå, ca. DKK 4 865 og EUR 457 ved åpning.
   - Begge prisene er forutsetninger. Pristestene i §8 er ikke gjennomført [resultat av lokal pristest].
   - Holder ikke betalingsviljen og byene åpnes likevel med v1.2-pris og -format, faller konsern-EBITDA i 2033 til 8,1 MNOK og kassen til 229,0 MNOK. Begge byene bryter da regel (a).
   - Etter §8 flyttes byen i så fall til neste bølge i stedet. Det er modellert som to varianter (§12 #38). Med Helsinki til neste bølge blir konsern-EBITDA 11,4 MNOK i 2033 (9,0 lavere enn Base), og første positive år er fortsatt 2032, med 0,2 MNOK. Med København og Helsinki til neste bølge blir tallet 3,2 MNOK, og første positive år blir 2033. Kassen blir høyere (290,0 og 313,7 MNOK i des. 2033), fordi capex og oppstartstap faller bort. Alle gjenværende faste klinikker når begge reglene.
   - Uten København erstattes portdelen «København-lokalet signert» i Series B-porten (§9) av en signert intensjonsavtale om lokale i Trondheim og et styrevedtak om neste marked (§12 #40). Resten av porten er uendret, og Series B beholdes.
7. **Lab og legetid.** Lab på 700 kr gir 6,4 MNOK, og 900 kr gir 3,5 MNOK. Med 30 legeminutter blir resultatet 6,8 MNOK.
8. **Tilbakebetalingsregelen hviler på anslag.** Fire av sju klinikker (København, Helsinki, Trondheim og Stavanger) når regel (b) bare på det lineære anslaget (47–49 måneder). I desember 2033 har de fortsatt −3,5 til −17,1 MNOK igjen. Vika er tilbakebetalt i måned 55 av 60. Oppnås ikke klinikk-EBITDA på 2033-nivå videre, flytter anslagene seg.
9. **Utrullingen.** Hver ny klinikk taper penger det første året: Vika −10,8 MNOK (2029), København −12,7 MNOK (2030) og Stavanger −9,0 MNOK (2031). I 2033 ligger de sju faste klinikkene på 10,4–16,0 MNOK. København (12,6) og Helsinki (12,3) er på nivå med de norske klinikkene med 4 suiter.
10. **Series B er i hovedsak buffer.** Kassen er 158,8 MNOK rett før Series B (april 2030), og etter runden er den aldri under 246,5 MNOK (juli 2032). Uten Series B faller kassen til 21,5 MNOK i 2032 uten at venturelånet trekkes, og trangeste punkt er fortsatt 3,3 måneder. Stavanger-porten («Series B lukket») nås da ikke. Det stemmer med §9: beløpet dekker utrullingen og en buffer for forsinkelser og reinvestering. I variantene for neste bølge er runden enda mer buffer: uten Series B er laveste kasse etter mai 2030 51,9 og 80,3 MNOK (testet utenfor tabell 6).
11. **Reinvestering etter horisonten.** Innen 2033 byttes bare utstyret i Oslo (7,4 MNOK) og pop-up-settet (5,0). De andre seks klinikkene bytter utstyr i 2034–2036 for 39,3 MNOK til sammen: Vika mai 2034, Bergen nov. 2034, København mai 2035, Helsinki nov. 2035, Trondheim feb. 2036 og Stavanger aug. 2036. København er 6,5 MNOK etter fradrag, mot 7,4 i v1.2. Utstyret i suite nr. 5 (1,5 MNOK) byttes først i september 2034. Reinvesteringen er i nominelle kroner til samme kostnad som ved åpning (§5), uten prisstigning.
12. **Pop-up-taket er nesten nådd.** I Base er pop-up-kretsen 0,014 MNOK innenfor taket i 2029 (−1,49 mot −1,5), og i oppstartsåret 2028 er tallet −1,57. Uten prissteget bryter kretsen taket i alle år (−1,67 til −1,99). Litt lavere belegg eller høyere drift i pop-up gir brudd. Med to opphold à 2 måneder i året holder taket også uten prissteget (laveste år −1,23; se Pop-up-taket).

## Avvik og tillegg mot BESLUTNINGER v1.3

1. **Standby-fasiliteten er modellert** som en ramme på 30 MNOK fra februar 2027 (avtalt med seed, §9). Den trekkes bare når kassen etter venturelånet ellers ville falt under 5 MNOK, og har 12 % rente uten avdrag. §9 angir ikke vilkårene. Fasiliteten brukes bare i Nedside (29,5 MNOK i juni–desember 2033). Uten den ville Nedside gått tom for penger i 2033.
2. **Venturelånet** er en ramme på 80 MNOK som trekkes automatisk når kassen ellers ville falt under 20 MNOK fra 2029. Det har 12 % rente og ingen avdrag til og med 2033. Rammen brukes ikke i Base og Oppside, men trekkes fullt (80 MNOK) i Nedside.
3. **København og Helsinki** (§8 og §12 #23–25):
   - Lokalprisene DKK 4 250 og EUR 399 er prisnivå 2027–28 og følger prissteget og KPI. Ved åpning gir modellen DKK 4 865 og EUR 456,7. §8 sier ca. DKK 4 870 og ca. EUR 455, og avviket er avrunding i §8.
   - Ombygging og utstyr i København er satt til 18,1 + 8,1 = 26,2 MNOK inkl. moms. §8 oppgir bare summen.
   - Leieindeksen 0,85 brukes nå på 450 m².
   - Driftsdelen av annen klinikkdrift (1,15 MNOK i året) skaleres med arealet mot Oslos 567 m², som for de andre klinikkene.
   - Pristestene i portene er operasjonelle og ikke modellert.
4. **Tilbakebetalingsregelen** (§8 og §12 #18) er tolket slik:
   - (a) bruker effektiv capex ved åpning inkludert suite nr. 5 og klinikk-EBITDA i driftsmåned 25–36, annualisert uten sesongjustering når året ikke er fullt innen 2033.
   - (b) teller fra åpningsmåneden med akkumulert klinikk-EBITDA fra januar 2027. For klinikker uten 60 måneder i modellen er anslaget i kolonne M det som gjelder (§8, v1.3). Anslaget er lineært på klinikk-EBITDA i 2033, uten vekst.
   - Reinvesteringen er ikke med i noen av reglene.
5. **Pop-up-taket** (§8 og §12 #27 og #36): Kontrollen gjelder kalenderårene 2029–2033 (`inp_PopupTakFraAar` = 2029). Det er nå beslutningen i §8 og §12 #36: taket måles per kalenderår fra 2029, og oppstartsåret 2028 er unntatt. Det er ikke lenger et avvik. Oppstartsåret (−1,57 MNOK i Base, ca. −1,6 i §8) vises som opplysning. Tas 2028 med, viser Base SJEKK.
6. **Tillegget for ledende sykepleier** (§4 og §12 #29):
   - Satsen er 70 000 kr i året (2027) per fast klinikk, med sosiale kostnader, lønnsvekst og klinikkens lønnsindeks, fra samme måned som klinikkbemanningen før åpning.
   - Skifttillegg (7 %) og vikarbuffer (3 %) er ikke lagt på tillegget, fordi det gjelder én navngitt rolle og ikke bemanningen etter volum. Med dem ville tillegget vært ca. 0,08 MNOK høyere i 2033 for alle klinikkene samlet.
   - Pop-up har ikke tillegget.
   - Modellen gir 0,10 MNOK i Oslo i 2030 og 0,14 MNOK i København (lønnsindeks 1,30). §12 #29 sier «ca. 0,1 MNOK per klinikk per år».
7. **§3-teksten** (§12 #35): §3 sier nå at moden Oslo-EBITDA uten prissteget faller til omtrent halvparten, «4,7 mot 9,35 MNOK». Modellen gir 4,70 og 9,35. Avviket fra v1.3 er løst.
8. **Reinvesteringen** (§5 og §12 #17) er effektiv utstyrscapex ved åpning × `inp_ReinvAndel` (100 %), kjøpt i driftsmåned 61 til nominelt samme kostnad. Den har samme mva-behandling og leasingandel (24 %) som ved åpning og avskrives over 60 måneder. Ombyggingen reinvesteres ikke, slik §5 sier. Utstyret i suite nr. 5 byttes først i 2034 og er utenfor horisonten.
9. **Stavanger:** leieindeksen 0,55 er samme grunnlag som Bergen (notat 09 §5.1). Notatet har ikke leietall for Stavanger, så tallet må hentes fra meglere. Lønnsindeksen er 1,00, og Stavanger har ingen landssjef, fordi Norge allerede har ledelse.
10. **Bemanningskontrollen** for Oslo er årssnittet etter sesong ved 85 % (17,49 FTE). Det stemmer med «ca. 17,5 FTE» i §4. Den ekstra plassen på felles målestasjon i fleksrommet når suite nr. 5 åpner (§4), er ikke modellert som egen kostnad. Den dekkes av capex for suite nr. 5 (1,5 MNOK), og bemanningen følger volumet.
11. **Hovedkontoret i 2032–33** har samme FTE som i 2031, inkludert utrullingsrollene, selv om det ikke åpnes flere klinikker. Lønnsveksten på 4 % gjelder fortsatt. Det er en konservativ forutsetning. Pausevarianten setter prosjektlederen for utrulling til 0 fra 2031.
12. **B2B-salg er delt i to rader:** første selger fra 2028 i alle scenarioer, og øvrige selgere fra 2029 som følger utrullingen og er slått av i Nedside.
13. **Portene** måles på de faste beslutningsdatoene i §8 og §9 også i Nedside, der åpningene er forsinket. Der §8 ikke angir en snittperiode (Vika og København), måles beslutningsmåneden alene. Utnyttelse er målraden før sesong, CAC er input, og pop-up-belegg er `inp_PopupUtn` (konstant per opphold). Operasjonelle deler, også de nye pristestene og den løpende CAC-målingen, er ikke modellert (se Porter).
14. **Nedside** beholder de negative forutsetningene fra v1.0: pris 3 990 kr, −10 % volum, lab 700 kr, CAC 1 200 kr, Oslo-åpning 1.2.2028 og ingen suite nr. 5. Pop-up-kretsen er også utelatt, fordi pop-up-porten ikke nås. Kundeservice og utviklerteamet i hovedkontoret beholdes, slik at hovedkontoret koster 31,9 MNOK i 2033 for én klinikk. Styrevedtaket innen 31.03.2029 (§11 og §12 #21) er ikke modellert, og Nedside viser «ingen handling»-banen.
15. **Innsideforlengelsen** i Nedside (100 MNOK i juni 2029, pre-money 250) og **Oppside-prisen** på 5 290 kr fra 2029 er forutsetninger fra oppdraget og står ikke i BESLUTNINGER.
16. **Variantene** i tabell 6:
    - Prisstegvariantene beholder full utrulling og viser effekten av prisen, ikke et styringsscenario.
    - Pausevarianten viser styringssvaret i §3 og §11 med de valgene for hovedkontoret som er beskrevet under tabell 6.
    - Varianten uten Series B viser hvor mye av runden som er buffer.
    - Variantene for neste bølge (§12 #38) viser hva det koster å la Helsinki, eller København og Helsinki, vente uten erstatning. De beholder Series B og HK-rollene som betjener alle klinikker.
17. **Pop-up etter Stavanger:** opphold i Kristiansand i september 2031, 2032 og 2033 og i Tromsø i mars 2032 og 2033 (§12 #22), med samme økonomi og belegg (`inp_PopupUtn`) som de andre oppholdene. Ingen av byene er tatt inn som fast klinikk.
18. **FoU 2032–33:** ISO/MDR 1,0 MNOK og sensorprogram 2,0 MNOK per år. Sensorprogrammet er slått av i Nedside.
19. **Videreført fra v1.0–v1.2:**
    - Suite nr. 5 i Oslo fra september 2029 i Base og Oppside (§8), med capex på 1,5 MNOK.
    - Leasing av IT og felles utstyr (24 % av utstyret, 60 mnd., 9 %), til sammen 15,7 MNOK i 2027–2033 inkludert reinvesteringen.
    - Lønnsindekser Danmark 1,30 og Finland 0,85 (notat 10 §3.5). Leieindekser fra notat 03, notat 09 §5.1 og notat 10 §3.5.
    - Skifttillegg 7 % og vikarbuffer 3 %. Medisinsk direktør ligger i hovedkontoret. Prosjektleder for utrulling, sentral hudlege-hub, Krino Academy og landssjefer er lagt til fra 2029 som estimater.
    - KPI +3 % per år fra 2029. Grunnleggerprisens sluttdato flyttes like mye som åpningen. Inntekten i Danmark føres netto etter 25 % moms.
    - Pop-up: åpningstid 44 % av Oslos, husleie 0,35 MNOK per år og drift 1,7 MNOK per år i aktive måneder, to opphold à 3 måneder i året.
    - Sentralt merkevarebudsjett 2 % av omsetningen fra 2028, CAC 700 kr i Base, regulatorisk program fra 2028 (notat 11 §2.2), 2 % rente på innskudd.
    - Pre-money for Series A (700) og Series B (1 500) er forutsetninger, ikke avtalte vilkår.
20. **Grunnleggerprisen i Nedside** (§3 og §12 #37 og #39): Sluttdatoen flyttes like mye som Oslo-åpningen (`inp_GrunnleggerSlutt` = 31.01.2028 + `inp_ForsinkelseOslo`). I Nedside åpner Oslo 1.2.2028, og modellen gir grunnleggerpris på 716 målinger i feb.–apr. 2028. Det følger nå §3 og §12 #39: sluttdatoen kommuniseres først i uke 35 (2027), og kommer forsinkelsen før det, flytter styret sluttdatoen like mye som åpningen. Nedside forutsetter at forsinkelsen er kjent før uke 35, og det er det første tilfellet. Kommer forsinkelsen etter uke 35, regnes den som fullbooket, og den som har betalt, beholder prisen til første ledige time. Det tilfellet er ikke modellert. I Base og Oppside er forsinkelsen 0, og sluttdatoen er 31.01.2028. Avviket er løst, og modellen er ikke endret.

## Verifisering

- **Omregning:** Arbeidsboken er omregnet i LibreOffice 24.2 (headless) for Base, Nedside og Oppside og åtte ekstra varianter.
  - 51 638 formler gir 0 feilverdier i alle ark i alle kjøringer.
  - Ingen formler mangler beregnet verdi i de omregnede kopiene.
  - Filen som ligger her, er skrevet av openpyxl uten bufrede verdier. Den har `fullCalcOnLoad`, slik at Excel og LibreOffice regner om når den åpnes. Tallene i denne filen og i `csv/` er lest fra de omregnede kopiene.
  - Ingen tall er hardkodet i modellområdet i Månedlig.
- **Arket Kontroller (Base)** viser «ALT OK» på alle punkter:
  - Antall feilverdier er 0.
  - Kontantavstemmingen er 0: inngående kontanter + alle strømmer = utgående i 84 måneder, regnet uavhengig.
  - Balansen er 0: kontanter + driftsmidler + garantier = gjeld + egenkapital.
  - Årlig = Månedlig for omsetning, EBITDA, netto kontantstrøm og målinger.
  - Kapasiteten overskrides aldri: minste ledige kapasitet er 88,6 målinger i en klinikkmåned.
  - Etableringsbudsjettet stemmer med Månedlig.
  - Eiertabellen summerer til 100 %.
  - Reinvesteringen i Månedlig er lik summen per klinikk i Klinikker.
  - Kontantene er aldri negative (laveste 9,3 MNOK).
  - Trangeste punkt er 3,3 måneders brenning (3,34), over kravet på 3.
  - Pop-up-taket (ny i v1.3): laveste klinikk-EBITDA i et kalenderår 2029–2033 er −1,49 MNOK, innenfor taket på −1,5.
- **Scenariovelgeren** er testet ved at Forside-cellen ble satt til hvert scenario og regnet om.
  - Base og Oppside gir «ALT OK».
  - Nedside gir «SJEKK» bare fordi kassen har 1,1 måneders brenning i juli 2033 (kontanter 5,0 MNOK, som er bufferen for standby-fasiliteten). Pop-up-kontrollen er OK i Nedside, fordi kretsen ikke er med.
  - Alle andre kontroller er OK i alle scenarioer, og avstemmingsrestene er under 1e-12.
  - Resultatene står i tabellene over og i `csv/resultater_alle_scenarioer.json`.
- **Variantene i tabell 6** gir 0 feilverdier. Kontrollstatus står under tabell 6.
- **Tillegget etter kontrollen av v1.3 (§12 #35–38)** er sjekket mot commit e2d67f1:
  - 13 av 16 filer i `csv/` er byte for byte like. De tre som er endret (`sensitivitet.csv`, `scenarioresultater.json` og `varianter_prissteg.json`), har bare nye rader og nøkler for de to variantene og ny tekst i tabell 6. Alle eksisterende verdier i JSON-filene er uendret.
  - I arbeidsboken er alle celler i Forside, Klinikker, Månedlig, Årlig, Oslo_enhet, Etablering_Oslo og Kapital like. Forutsetninger har én ny kildetekst (`inp_PopupTakFraAar`). Feilsjekken i Kontroller dekker tre rader mer i Sensitivitet. Antall formler er fortsatt 51 638, og navnene er like.
  - Base og Oppside gir ALT OK, og Nedside gir SJEKK bare på kravet om 3 måneders brenning, som før.
- **Rettelsen i tilbakebetalingstabellen** (sammen med §12 #39–40) er sjekket mot commit bd1ff51. Kolonnen «Klinikk-EBITDA driftsår 3» i tilbakebetalingstabellen viste «for tidlig» for klinikker som ikke er med i scenarioet. Den viser nå «ikke med», som kolonnene for (a) og (b).
  - 13 av 16 filer i `csv/` er byte for byte like. I `sensitivitet.csv` er bare merknaden om variantene for neste bølge under tabell 6 endret (linje 50), slik at den viser til §12 #40 og ikke lenger sier at runden krever en endret port. I `resultater_alle_scenarioer.json` og `varianter_prissteg.json` er bare `da3_ebitda` endret fra «for tidlig» til «ikke med» for klinikkene som ikke er med: sju i Nedside (alle unntatt Oslo Majorstuen) og seks i variantene (Helsinki, Trondheim og Stavanger i pausevarianten, Helsinki i `base_hel_nb` og København og Helsinki i `base_dkfi_nb`). En rekursiv sammenligning finner ingen andre forskjeller.
  - I arbeidsboken er bare de åtte formlene i kolonne E i tabellen endret (Klinikker E140–E147), i tillegg til to tekster: merknaden under tabell 6 (Sensitivitet A56) og kilden til `inp_GrunnleggerSlutt` (Forutsetninger H68), som nå viser til §3 og §12 #39. Antall formler er fortsatt 51 638, og navnene er like.
  - Alle kjøringer gir 0 feilverdier. Base og Oppside gir ALT OK, og Nedside gir SJEKK bare på kravet om 3 måneders brenning, som før.
- **Håndkontroller v1.3** (regnet utenfor arbeidsboken og sammenlignet med cellene, avvik under 1e-12):
  - **København, oktober 2032** (driftsmåned 30):
    - Grunnlag: prisindeks 4 250 × 1,44 / 4 490, moms 25 %, variabel kost 738 + 561 / 1,25 = 1 186,8 kr (2027), lønnsindeks 1,30, husleie 450 × 4 325 × 0,85 = 1,654 MNOK i året (2027), og annen drift med arealskalering og fradrag for inngående moms.
    - Volum og omsetning: utnyttelse 85 %, 1 140,7 målinger (538,7 gjentak og 602,0 nye), omsetning 6,379 MNOK (målinger 6,077 + følgetjenester 0,302).
    - Kostnader: variable kostnader −1,690, 17,84 FTE, lønn −2,691, tillegg ledende sykepleier −0,0118, husleie −0,160, annen drift −0,259 og markedsføring −0,489.
    - Klinikk-EBITDA er 1,068 MNOK.
  - **Helsinki, mars 2032** (driftsmåned 17):
    - Volum og omsetning: utnyttelse 72,3 %, 969,9 målinger, omsetning 4,855 MNOK (4,630 + 0,225).
    - Kostnader: variable kostnader −1,550, 15,77 FTE, lønn −1,540, tillegg −0,0077, husleie −0,121, annen drift −0,324 og markedsføring −0,593.
    - Klinikk-EBITDA er 0,710 MNOK.
  - **Tillegget for ledende sykepleier i Oslo:**
    - 2027 har fem måneder (aug.–des.) og gir −0,0373 MNOK.
    - 2028 gir −0,0932 MNOK, det vil si −0,00777 per måned (70 000 × 1,28 × 1,04 / 12).
  - **Eiertabellen etter Series B:** B-andelen er 215 / 1 715 = 12,54 %. Gründerne har 32,2 % × (1 − 12,54 %) = 28,2 %, og verdien er 32,2 % × 1 500 = 483,0 MNOK. Egenkapitalen er 10 + 45 + 36 + 270 + 215 = 576 MNOK.
  - **Håndkontrollene fra v1.2** av reinvesteringen (Oslo nov. 2032 og pop-up-settet aug. 2033) gjelder uendret. Kontrollen av Stavanger gjelder for alle poster unntatt klinikk-EBITDA, som nå har tillegget for ledende sykepleier (−0,009 MNOK per måned i 2032).
- **Founderens hurtigtest (v1.3):** Med `inp_LedSplTillegg` = 0 gjenskaper modellen founderens tall nøyaktig (se Endringer fra v1.2 til v1.3). Tillegget senker konsern-EBITDA med 0,71–0,81 MNOK per år i 2031–2033 og kassen i des. 2033 med 3,2 MNOK.
- **Uavhengig revisjon (13.12.2026):** se `../qa/MODELL-REVISJON-v1.1.md`, med egne avsnitt for v1.2 og v1.3. Revisjonen av v1.1 endret København-porten til beslutningsmåneden (sep. 2029), lot følgetjenestene følge listeprisen i sensitivitetene (tabell 1, 3 og 5), rettet merknaden til tabell 4 og la til tilbakebetaling per klinikk i Klinikker.
