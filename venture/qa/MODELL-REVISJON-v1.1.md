# Revisjon av finansmodellen v1.1

Dato: 13.12.2026. Gjelder `venture/finans/bygg_modell.py`, `Krino_finansmodell.xlsx`, `csv/` og `README.md`, målt mot `BESLUTNINGER.md` v1.1 (§3, §4, §8, §9 og §12).

Revisjonen bygger på arbeidsboken etter omregning, ikke på modellørens sammendrag. Arbeidsboken ble regnet om i LibreOffice 24.2 én gang per scenario (Base, Nedside og Oppside), ved å bytte scenariocellen på Forside. Alle tall nedenfor er hentet fra de omregnede kopiene. Rettelser er gjort i `bygg_modell.py`, og modellen er bygget på nytt med `python3 bygg_modell.py`. xlsx-filen er ikke redigert for hånd.

## 1. Hva er sjekket

### Feilverdier og Kontroller

- Ingen feilverdier (#REF!, #DIV/0!, #NAME?, #VALUE!, #N/A) i noen ark, i noen av de tre scenarioene. Ingen formler mangler beregnet verdi. Arbeidsboken har 49 290 formler.
- **Base: ALT OK.** Kontantene er aldri under 9,28 MNOK (januar 2027). Trangeste punkt målt i brenning er 3,38 måneder (november 2028, kontanter 12,51 MNOK), og kravet i §9 er minst 3. Balansen går i null (avvik ca. 1e-13).
- **Oppside: ALT OK.** Trangeste punkt er 4,90 måneder (november 2028, kontanter 16,81 MNOK).
- **Nedside: SJEKK.** Bare kontrollen på minst 3 måneders brenning feiler: 1,48 måneder i juli 2033, med kontanter 5,0 MNOK. Det er et reelt utslag av scenariet og ikke en formelfeil. Avstemmingene har avvik på ca. 2,5e-13. Kapasitetskontrollen er triviell i Nedside, fordi klinikkene som er utelatt har kapasitet 0.

### Formler kontrollert for hånd (alle stemmer)

1. **Lineær opptrapping.** Utnyttelsen i Oslo Majorstuen, Oslo Vika og Dublin er kontrollert i driftsmåned 1, 6, 12, 13, 24 og 25. Verdiene er 25,0 / 43,2 / 65,0 / 65,0 / 85,0 / 85,0 %. `inp_RampStart` = 2 × 45 − 65 = 25 og `inp_Ramp12` = 2 × 75 − 85 = 65. Nedside gir 22,5 / 58,5 / 76,5 % og Oppside 38 / 72 / 88 %.
2. **Prissteget i 2029 og KPI fra 2030.** Prisindeksen er 4 990 / 4 490 = 1,11136 i 2029 og 1,11136 × 1,03 = 1,14470 i 2030. Lønnsindeksen er 1,1249 og KPI 1,0927 i 2030.
3. **Inntekt og variabel kostnad** er regnet på nytt for Oslo (desember 2028, januar 2029 og mars 2030), København (mai 2030, juni 2031 og mars 2033) og Helsinki (mars 2032). Alle stemmer eksakt.
4. **Legeminutter og vertminutter til FTE.** I Oslo i mars 2030 er det 1 425,9 målinger i måneden. Det gir 4,18 lege-FTE (22 minutter), 9,84 sykepleiere, 3,28 bioingeniører og 3,0 verter. Behovet for verter med 12 minutter er 2,62 FTE, så minimumsbemanningen på 3 slår inn. Lønnskostnaden stemmer.
5. **Lab 500 kr.** Den variable kostnaden i Norge er 1 299 kr per måling i 2027-kroner, og lab er 500 kr.
6. **København.** Pris DKK 3 950 × 1,44 / 4 490 med prisindeks 1,2668, delt på 1,25 for moms. Variabel kost er 1 186,8 kr: lab 500 + 88 + 50 + 100 + (250 + 311) × 0,8. Inngående moms trekkes fra med faktor 0,8 på POC, forbruk, capex, drift og lansering. Husleien har ingen momseffekt.
7. **Egenkapital.** Broen er 10 (januar 2027), seed er 45 (februar 2027) og 36 (mai 2027), Series A er 270 (desember 2028) og Series B er 320 (mai 2030). IN-lånet på 2 kommer i april 2027.
8. **Hovedkontor i 2032 og 2033.** Mai 2032 og november 2033 er kontrollert: 23,5 FTE og 3 landssjefer, med lønn, drift og merkevare. FoU er 0,25 MNOK per måned.
9. **Pop-up i 2032–33.** Oppholdene er aktive i mars–mai og september–november, med 206,7 målinger i måneden og EBITDA −0,217 MNOK per måned.
10. **Avskrivninger.** Avskrivningene per klinikk i juni 2032 og desember 2033 stemmer. Oslo-utstyret er ferdig avskrevet i oktober 2032, og pop-up-settet i juli 2033.
11. **Renter og skatt.** Rentene på leasing, innskudd og IN-lån stemmer. Skatten er 0, fordi det akkumulerte underskuddet er −258,9 MNOK i juni 2032 og −292,1 MNOK i desember 2033. SkatteFUNN gir 0,4 MNOK hver oktober.
12. **SUMIFS i Årlig for 2032 og 2033.** Summene stemmer med Månedlig for omsetning, EBITDA, klinikk-EBITDA, HK, FoU, resultat, kontantstrøm før finansiering, målinger, capex, kontanter og FTE.
13. **Kontanter og balanse.** Kontantene ruller riktig fra måned til måned, og balansekontrollen i desember 2033 er ca. 1e-13.
14. **Ingen hardkodede tall i Månedlig**, utover strukturelle konstanter (0, 1, 2, 11, 12, 13, 60 og 99).

### Nedside

- Bare Oslo Majorstuen er med. Den åpner 1.2.2028, uten suite nr. 5. Pop-up, Vika, Bergen, København, Helsinki, Trondheim og Dublin har flagg 0.
- Utrullingsrollene i hovedkontoret er slått av: Growth, B2B ut over første selger, CFO/COO, People/HR, utrullingsleder, hudlege-hub og Academy. Sensor-FoU er også slått av, mens ISO/MDR beholdes.
- Series A er erstattet av en forlengelse på 100 MNOK i juni 2029, med pre-money 250 og post-money 350 (28,6 %). Det er ingen Series B. Egenkapitalen er 191 MNOK.
- **Venturelånet** trekkes med 10,0 MNOK i januar 2029 og ca. 3,2 MNOK per måned i februar–mai 2029, til sammen 22,8 MNOK i 2029. Deretter trekkes 0,5 i desember 2031, 44,4 i 2032 og 12,3 i januar–april 2033. Rammen på 80 MNOK er da brukt opp. Lånet holder kassen på 20 MNOK gjennom 2031–32.
- Standby-fasiliteten trekkes med 22,3 MNOK i juli–desember 2033. Gjelden ved utgangen av 2033 er 102,3 MNOK.
- **Kassen går aldri i minus.** Laveste kontanter er 5,0 MNOK fra juli 2033. Kontantene ved årsslutt er 52,6 / 13,1 / 98,7 / 60,1 / 20,0 / 20,0 / 5,0 MNOK.

### Porter

Måned, måltall og terskel er sjekket mot §3, §8 og §9 for hver port. Med ett unntak var portene riktige.

- **København (§8):** porten brukte snittet for august–september 2029. §8 angir ingen snittperiode, og porten er nå målt i beslutningsmåneden (se rettelse 1).
- **Base passerer alle 16 modellerte portdeler.** Marginene er små: Oslo-EBITDA i september 2028 er −0,08 MNOK mot kravet −0,1, pop-up-porten gir 46,8 % mot 45 %, og Vika har 0,04 MNOK i februar 2030.
- **Oppside** passerer alle 16. **Nedside** passerer ingen.

### README

- Alle tall er sammenlignet med de omregnede arbeidsbøkene og `csv/`. Det gjelder årstabellene for alle scenarioer, tabellen per klinikk, Oslo_enhet, Etablering_Oslo, Kapital og eiertabellen, scenariotabellen, portene og sensitivitetstabellene.
- Sammenligningstallene for v1.0 er sjekket mot commit fc2c7bb: 2,7 (4,6 %), 10 377, 110 mnd., 314,7, −28,8, −87,1, −441,8, 1 011, 605,7, 3,1 og 10,37.
- Ingen utdaterte påstander fra v1.0 er funnet. «650», «110 mnd.» og trappetrinnsopptrapping står bare i sammenligningstabellen for v1.0. «Ikke innen 2033» brukes bare der det stemmer.

## 2. Hva er rettet

1. **København-porten** (`build_gates`): Oslo ≥ 80 % og Vika ≥ 35 % måles nå i september 2029 alene, ikke som snitt for august–september.
   - Base: 83,2 % / 39,5 % (OK).
   - Nedside: 70,0 % / 0 (IKKE OK).
   - Oppside: 86,5 % / 50,4 % (OK).
2. **Følgetjenestene i sensitivitetene** (tabell 1, 3 og 5) skaleres nå med prisen, slik de gjør i Månedlig. Før rettelsen ga «uten prissteg» 4,94 MNOK i moden Oslo-EBITDA, mens modellen gir 4,81 MNOK med `inp_NyListe2029` = 0 (variant base_uten). Nå er tallene like.
   - Tabell 1 er rettet på radene 3 990, 4 490, 4 624,7 og 5 290.
   - Tabell 3 er rettet i kolonnen «uten» og i effektkolonnen.
   - Tabell 5 viser nå 4,8 / 13,3.
3. **Merknaden til tabell 4** (forsinket Series A) sa at venturelånet var med i grunnlaget. Det er det ikke: tabellen trekker bare rundebeløpet ut av kassen. Merknaden er skrevet om.
4. **Ny tabell: tilbakebetaling per klinikk** nederst i Klinikker. Tabellen svarer på styringsregelen i §8 (≤ 36 måneder per klinikk) og bruker samme definisjon som Oslo_enhet. Den har levende formler og er eksportert til `csv/klinikker.csv`.
5. **README** er oppdatert med punktene over:
   - ny tabell for tilbakebetaling
   - risikopunkt 9 er utvidet
   - nye risikopunkter 10 (Series B er større enn behovet) og 11 (ingen reinvestering)
   - avvikspunkt 4 og 10 er rettet
   - antall formler er 49 290
   - nytt punkt under Verifisering

Endringene i `bygg_modell.py` og de nybygde filene ble tatt med i commit ee0068e av en annen sesjon mens revisjonen pågikk. Revisjonen har ikke laget noen commit, og README.md er fortsatt ikke committet.

## 3. Gjenstående punkter (ikke rettet, krever vurdering)

1. **Ingen klinikk når målet om tilbakebetaling på ≤ 36 måneder i Base.**
   - Oslo bruker 52 måneder, Bergen 46 og Vika 54. Pop-up, København, Helsinki, Trondheim og Dublin er ikke tilbakebetalt innen desember 2033.
   - Enkel tilbakebetaling på moden EBITDA er 31,9 måneder for Oslo med 4 suiter. Det er bare dette tallet som er innenfor målet.
   - Dette er en styringsregel og ikke en port. Ingen terskel er endret.
2. **Lav EBITDA i København, Helsinki og Dublin** (6,7 / 5,8 / 3,8 MNOK i 2033, mot 10,5–12,3 MNOK for de andre klinikkene med 4 suiter).
   - Årsakene er lønnsindeks 1,30 i København, prisindeks 0,858 i Helsinki, og leieindeks 1,47 og høy CAC i Dublin.
   - Enkel tilbakebetaling på EBITDA i 2033 er 42,8, 45,7 og 75,1 måneder.
3. **Base går ikke i pluss for et helt år innen 2033** (−0,05 MNOK i 2033). «Positiv i alle måneder fra august 2033» kommer bare av at juli har sesongfaktor 0,7.
4. **Series B er større enn modellen trenger.**
   - Kassen er 156,1 MNOK rett før runden og er aldri under 321,8 MNOK etter den, med en runde på 320 MNOK.
   - Uten Series B ville kassen ifølge overslaget bunnet ut rundt −13 MNOK før venturelånet trekkes.
   - Dette er en avveining mellom tidspunkt og størrelse på runden, og den bør vurderes av gründerne.
5. **Ingen reinvestering i 2032–33.** Capex er 0, selv om utstyret i Oslo er ferdig avskrevet i oktober 2032. Kontantstrømmen i 2032–33 er derfor for høy.
6. **Pop-up-kretsen taper ca. 1,3 MNOK hvert år.** Oppholdene i Stavanger i 2032–33 fører ikke til noen fast klinikk i modellen.
7. **Portene for Bergen og Trondheim** passerer automatisk, fordi pop-up-belegget er en fast input (`inp_PopupUtn` = 70 %). De tester ikke noe i modellen.
8. **København DKK 3 950.**
   - Prisen er lagt inn på prisnivå 2027–28 og indeksert til ca. DKK 4 522 ved åpning. Det er samme behandling som DKK 3 450 i v1.0.
   - Hvis §8 betyr pris ved åpning, faller konsern-EBITDA i 2033 til −8,6 MNOK (tabell 6).
   - Gründerne bør avklare hvilken tolkning som gjelder.
9. **«Omtrent en tredjedel» i §3.** Uten prissteget gir modellen 4,8 MNOK, omtrent halvparten av 9,5, når prisen følger KPI. En tredjedel (3,1 MNOK) får man bare med flat pris på 4 490 kr. README forklarer dette.
10. **Nedside er lite realistisk på finansieringen.**
    - Et venturelån på 80 MNOK er neppe tilgjengelig når konsern-EBITDA ligger på −36 til −40 MNOK hvert år.
    - Hovedkontoret koster 31,9 MNOK i 2033 for én klinikk, inkludert 3 FTE kundeservice.
    - Scenariet viser derfor behovet for restrukturering, ikke en plan.
11. **Suite nr. 5 i Oslo** kan sprenge kapasiteten i felles målestasjon og signalrom. Det er ikke modellert.
12. **Skatt** beregnes på konsernnivå med fremførbart underskudd på tvers av land. I praksis gjelder underskudd per selskap og land, så skatten kan komme tidligere.
13. **Founderens hurtigtest.** README sier at modellen treffer «founderens hurtigtest» eksakt. Tallene som er sitert (for eksempel omsetning 347,1 og kontanter 331,7 i 2031) stemmer med Base-kjøringen. De står ikke i BESLUTNINGER.md, så det kan ikke etterprøves at de er founderens tall.

## v1.2

Dato: 13.12.2026. Gjelder modellen etter BESLUTNINGER.md v1.2 (§12 #14–22 og endret tekst i §0, §1, §3, §4, §5, §8, §9 og §11). Endringene er gjort i `bygg_modell.py`, og modellen er bygget på nytt med `python3 bygg_modell.py`. xlsx-filen er ikke redigert for hånd. Tallene nedenfor er hentet fra de omregnede kopiene (LibreOffice 24.2, én kjøring per scenario og variant). Dette er modellørens egne kontroller, ikke en ny uavhengig revisjon.

### Hva er endret

1. **Klinikk nr. 7: Dublin → Stavanger (fast), august 2031** (§12 #14–15).
   - Kolonnen DUB heter nå STV i alle ark.
   - Økonomi: NOK, pris = `inp_RefListe`, valutakurs 1, ingen moms på inntekt og ikke fradrag for inngående moms, og mva på husleie som i Norge.
   - Indekser: lønnsindeks 1,00 og leieindeks 0,55. Leieindeksen bygger på samme grunnlag som Bergen (notat 09 §5.1) og er et estimat, fordi notatet ikke har leietall for Stavanger.
   - Lokale og kostnader: 450 m², ombygging 14,5 og utstyr 6,5 (21 MNOK), compliance 0,3, lansering 1,5 og rekruttering 0,6. Ingen landssjef, og formatet er «Standard».
   - Scenarioer: med i Base og Oppside, ikke i Nedside.
2. **Pop-up-opphold:** uendret til og med Stavanger mars 2031. Deretter Kristiansand sep. 2031, Tromsø mars 2032, Kristiansand sep. 2032, Tromsø mars 2033 og Kristiansand sep. 2033 (§12 #22). Navnet på kretsen er oppdatert.
3. **Port for klinikk nr. 7** (des. 2030): pop-up Stavanger ≥ 65 % belegg og Series B lukket. Den erstatter Dublin-porten. Porttabellen har 17 modellerte deler.
4. **Series B:** `inp_BBelop` = 215 MNOK («Series B - beløp (EUR 20 m)»), mai 2030, pre-money 2 250 (§12 #16). Nedside er uendret, uten Series B.
5. **Reinvestering av utstyr** (§5 og §12 #17): `inp_ReinvMnd` = 60 og `inp_ReinvAndel` = 100 %.
   - Hver klinikk og pop-up-settet kjøper effektivt utstyr på nytt i driftsmåned 61, med samme mva-behandling og leasingandel.
   - Nye rader i hver klinikkblokk: capex, avskrivning over 60 måneder og ny leasing. Raden «herav reinvestering» finnes i konsernet, Årlig og på Forside, og det er lagt til en ny kontroll.
   - Innen horisonten gjelder det Oslo i nov. 2032 (7,4 MNOK) og pop-up-settet i aug. 2033 (5,0 MNOK).
6. **Tilbakebetalingsregelen** (§8 og §12 #18): (a) enkel på driftsår 3 mot ≤ 36 måneder og (b) akkumulert fra åpning mot ≤ 60 måneder.
   - Begge vises i tabellen nederst i Klinikker, i Oslo_enhet og på Forside.
   - Det er lagt til tre nye inputs.
   - Den akkumulerte måneden er nå første krysning (MINIFS på datoen), ikke antall negative måneder.
7. **Tabell 6** har to nye varianter: Base uten reinvestering, som er founderens hurtigtest, og Base uten Series B.

### Egne kontroller

- 50 844 formler. 0 feilverdier i alle ark for Base, Nedside, Oppside og de fem variantene, og ingen formler mangler beregnet verdi. Tre merknadsformler i Klinikker returnerte først tom tekst. De gir nå «-».
- **Base: ALT OK.** Avstemming og balanse er 0, og Årlig = Månedlig. Minste ledige kapasitet er 88,6. Etablering og reinvestering avviker med 0, og eiertabellen summerer til 100 %. Laveste kontantbeholdning er 9,28 MNOK, og trangeste punkt er 3,38 måneder (nov. 2028).
- **Oppside: ALT OK.** Trangeste punkt er 4,90 måneder (nov. 2028).
- **Nedside: SJEKK bare på kravet om 3 måneders brenning:** 1,09 måneder i juli 2033, med kontanter 5,0 MNOK. Det var 1,48 i v1.1. Forskjellen er reinvesteringen i Oslo i februar 2033 (7,4 MNOK), som øker snittbrenningen. Venturelånet er brukt opp i februar 2033, og standby trekkes med 28,7 MNOK. Avstemmingsrestene er 1,8e-13 og 2,4e-13.
- **Stavanger regnet for hånd** i mars 2032 (driftsmåned 8) og oktober 2032 (driftsmåned 15). Alle radene stemmer på ca. 1e-15.
  - Oktober 2032: utnyttelse 68,64 %, 194,9 gjentak og 726,2 nye målinger, omsetning 4,629 + følgetjenester 0,224 MNOK, variabel kost −1,477, 15,18 FTE, lønn −1,738 og klinikk-EBITDA 0,606.
  - Indekser: pris 1,21441, lønn 1,21665 og KPI 1,15927.
  - Husleie: 450 × 4 325 × 0,55 × 1,075 = 1,151 MNOK i året.
  - Mars 2032: utnyttelse 50,45 %, omsetning 3,479 og klinikk-EBITDA −0,079.
- **Reinvestering regnet for hånd.** Oslo i november 2032: capex −7,4, ny leasing 1,776 og avskrivning 0,1233 per måned fra november 2032.
  - Den opprinnelige utstyrsavskrivningen slutter i oktober 2032. Etter det står bare suite nr. 5 igjen, med 0,025 per måned.
  - Leasingbetalingen øker med 1,776 × 0,0207584 = 0,0369 per måned fra desember 2032.
  - Pop-up-settet i august 2033: −5,0 / 1,2 / 0,0833.
  - I Nedside byttes Oslo-utstyret i februar 2033, fordi Oslo åpnet i februar 2028.
- **Series B:** 215 i mai 2030 i Base og Oppside, ingen i Nedside. Egenkapitalen er 10 + 45 + 36 + 270 + 215 = 576.
- **Eiertabellen:**
  - Post-money for B er 2 465, så B tar 8,72 %. Etter B eier gründerne 29,4 %, ESOP 11,0 %, broen 3,4 %, seed 22,1 %, A 25,4 % og B 8,7 %.
  - Gründerverdien er 724,5 MNOK, som er gründerandelen etter A × pre-money for B. Den avhenger ikke av B-beløpet.
- **Founderens hurtigtest** (punkt 1 og 4, uten reinvestering) står i oppdraget: −42,1 / −4,1 / +8,9 og ca. 242.
  - Varianten med `inp_ReinvAndel` = 0 gir −42,08 / −4,13 / 8,87 og 242,41, altså samme tall.
  - Med reinvestering er kassen 232,26, som er 10,15 lavere, ikke ca. 12. Det skyldes leasing av 24 %: capex −12,40, leasing +2,98, avdrag −0,39, leasingrente −0,19 og tapt innskuddsrente −0,15.
  - Årsresultatet er −0,27 / −2,22 lavere i 2032 / 2033. Det dypeste punktet flyttes fra −372,5 (juli 2032) til −377,5 (nov. 2032).

### Status for punktene i avsnitt 3

1. Tilbakebetaling: §8 har nå to regler.
   - Oslo når begge: (a) 22,4 måneder og (b) 52 måneder.
   - I Base når 5 av 7 faste klinikker (a), og 3 av 7 har nådd (b) innen des. 2033 (Oslo, Vika og Bergen). Trondheim og Stavanger er åpne, med anslag på ca. 46 og 49 måneder.
   - **Nytt åpent punkt:** København (44,8) og Helsinki (46,9) når ikke (a), og anslaget for (b) er ca. 89–90 måneder. Etter §8 skulle de ikke vært i Base, men de ligger i tidsplanen. Modellen er ikke endret, og gründerne må avgjøre.
2. Dublin er ute. Stavanger gir 10,5 MNOK i 2033. København (6,7) og Helsinki (5,8) er fortsatt lavest.
3. Løst: Base går i pluss for et helt år i 2033 (8,9 MNOK). Første positive måned er juni 2032.
4. Series B er redusert til 215. Kassen er aldri under 224,6 etter runden. Uten Series B blir trangeste punkt 2,9 måneder (aug. 2031), med 25,8 MNOK i venturelån. Runden er altså i hovedsak buffer, slik §9 sier.
5. Løst: reinvesteringen er modellert. De seks andre klinikkene bytter utstyr i 2034–36 (40,2 MNOK), etter horisonten.
6. Pop-up taper fortsatt ca. 1,3 MNOK i året. Kristiansand og Tromsø er tester og ikke faste klinikker.
7. Gjelder også Stavanger-porten. Belegget er input, så den delen tester ikke noe i modellen.
8. Avklart i §12 #19: prisnivå 2027. Varianten med DKK 3 950 som pris ved åpning er beholdt som sensitivitet og gir 0,3 MNOK i 2033.
9. Løst i §12 #20.
10. §11 krever nå styrevedtak innen 31.03.2029. Det er ikke modellert, og Nedside viser «ingen handling».
11. §4 gir felles målestasjon en ekstra plass når suite nr. 5 åpner. Det er ikke modellert som egen kostnad.
12. Uendret.
13. Tallene i hurtigtesten for v1.2 står i oppdraget og ikke i BESLUTNINGER.md. Modellen treffer dem.

## v1.3

Dato: 13.12.2026. Gjelder modellen etter BESLUTNINGER.md v1.3 (§12 #23–34 og endret tekst i §3, §4, §8, §9 og §11). Endringene er gjort i `bygg_modell.py`, og modellen er bygget på nytt med `python3 bygg_modell.py`. xlsx-filen er ikke redigert for hånd. Tallene nedenfor er hentet fra de omregnede kopiene (LibreOffice 24.2, én kjøring per scenario og variant). Dette er modellørens egne kontroller, ikke en ny uavhengig revisjon.

### Hva er endret

1. **København** (§8 og §12 #23–24):
   - Lokalprisen er DKK 4 250 inkl. moms i 2027-prisnivå (fra 3 950). Den følger prisstigen, så prisen ved åpning i mai 2030 er 4 865.
   - Formatet er «Standard» med 450 m² (fra «Flaggskip DK» og 567 m²).
   - Ombygging 18,1 + utstyr 8,1 = 26,2 MNOK inkl. moms (fra 30,0). Etter fradrag for inngående moms er capex 20,96.
   - Moms 25 %, lønnsindeks 1,30, leieindeks 0,85, lansering 2,8, compliance 0,5 og landssjef er uendret. Kilden er «BESLUTNINGER v1.3 §8 og §12 #23-24».
2. **Helsinki** (§8 og §12 #25): EUR 399 i 2027-prisnivå (fra 359), som gir 456,7 ved åpning. §8 sier ca. EUR 455, og kildeteksten i modellen viser begge tallene.
3. **Portene** (§12 #26): Den lokale pristesten (DKK 4 250 mot 3 750 og EUR 399 mot 349, konvertering ≥ 80 %) er lagt inn som operasjonell del i portene for København og Helsinki. Den er ikke modellert.
4. **Pop-up** (§8 og §12 #27):
   - Nye inputs: `inp_PopupTak` = −1,5 og `inp_PopupTakFraAar` = 2029.
   - Ny kontroll i Kontroller: `MINIFS` over pop-up-kretsens klinikk-EBITDA i Årlig for årene fra og med 2029, mot taket. Kontrollen har en underrad per år for 2028–2033, og 2028 er merket som oppstartsår og opplysning. Kontrollen har navnet `KTR_PopupMin`.
   - Nøkkeltallet står på Forside og i de statiske resultattabellene.
   - I tilbakebetalingstabellen står pop-up som «ikke relevant (test- og anskaffelsesverktøy)» i (a) og (b), med ny merknad. Den telles ikke.
   - Taket er ikke brukt til å justere noe.
5. **Series B** (§9 og §12 #28): `inp_BPre` = 1 500 (fra 2 250). Beløpet er fortsatt 215 MNOK i mai 2030.
6. **Ledende sykepleier** (§4 og §12 #29):
   - Ny input `inp_LedSplTillegg` = 70 000 kr/år (2027).
   - Ny rad i Klinikker: `n_lead`, som er 1 for de sju faste klinikkene og 0 for pop-up.
   - Ny rad i hver klinikkblokk i Månedlig: tillegg × sosialfaktor × lønnsvekst × klinikkens lønnsindeks / 12, fra `klead` måneder før åpning. Raden inngår i klinikk-EBITDA.
   - Konsernraden for klinikklønn inkluderer tillegget, og raden «herav tillegg ledende sykepleier» står i Månedlig og Årlig.
   - Oslo_enhet har tillegget per måling og i MNOK, og Etablering_Oslo har det i klinikklønnen før åpning.
7. **Regel (b)** (§8): Klinikker uten 60 måneder innen des. 2033 vurderes på det lineære anslaget i kolonne M.
   - Status er «OK (anslag N mnd)» eller «IKKE OK (anslag N mnd)», og merknaden sier «(b) vurdert på anslag: H av 60 mnd i modellen».
   - Tellingene bruker `LEFT(status;2)="OK"`. Teksten på Forside, i Klinikker og i metodenotatet er oppdatert.
   - Målene er ikke endret.
8. **Tabell 6:**
   - Varianten «Base, CPH DKK 3 950 ved åpning» er erstattet av «Base med v1.2-pris og -format i København og Helsinki (DKK 3 950 flaggskip / EUR 359)».
   - Ny variant: «Base uten prissteg, utrulling pauset etter København». Her åpnes ikke Helsinki, Trondheim og Stavanger som faste klinikker, og pop-up-kretsen fortsetter. Landssjefen for Finland faller bort av seg selv, og prosjektlederen for utrulling er satt til 0 FTE i 2031–2033. Andre HK-roller er beholdt.
   - `set_scenario` kan nå overstyre FTE for en HK-rolle i et år (`("hk", rolle, år)`).
   - Tabellen har en ny kolonne: faste klinikker (a) / (b) / begge.
9. **Kilder:** Alle «BESLUTNINGER v1.2» i generatoren er endret til «BESLUTNINGER v1.3».
10. **Merknaden om capex i København** i tilbakebetalingstabellen er nå en formel på ombygging + utstyr inkl. moms. Før var den fast tekst. Varianten med v1.2-format viser derfor 30,0 og Base 26,2.

### Egne kontroller

- **Omregning:** 51 638 formler (v1.2: 50 844). Det er 0 feilverdier i alle ark for Base, Nedside, Oppside og de seks variantene, og ingen formler mangler beregnet verdi i de omregnede kopiene. Filen er lagret uten bufrede verdier og med `fullCalcOnLoad`. README sa i v1.2 at alle formler hadde bufrede verdier. Det gjaldt bare de omregnede kopiene, og teksten er rettet.
- **Base: ALT OK.**
  - Avstemming og balanse er 0, og Årlig = Månedlig.
  - Minste ledige kapasitet er 88,6. Etablering og reinvestering avviker med 0, og eiertabellen summerer til 100 %.
  - Laveste kontantbeholdning er 9,28 MNOK, og trangeste punkt er 3,34 måneder (nov. 2028; v1.2: 3,38).
  - Pop-up: laveste år er 2029 med −1,486 MNOK, mot taket −1,5. Verdiene per år er −1,568 (2028, opplysning), −1,486, −1,218, −1,259, −1,302 og −1,348.
- **Oppside: ALT OK.** Trangeste punkt er 4,85 måneder (nov. 2028), og pop-up har −0,486 som laveste år (2029).
- **Nedside: SJEKK bare på kravet om 3 måneders brenning.**
  - Det er 1,08 måneder i juli 2033, med kontanter 5,0 MNOK.
  - Pop-up-kontrollen er OK, fordi kretsen ikke er med (0).
  - Avstemmingsrestene er 9,4e-14 og 4,9e-14.
  - Venturelånet er brukt opp i februar 2033, og standby trekkes med 29,5 MNOK (v1.2: 28,7). Forskjellen er tillegget for ledende sykepleier i Oslo.
- **Variantene:**
  - «Base uten prissteg», «Oppside uten prissteg» og pausevarianten gir SJEKK, bare fordi pop-up bryter taket i 2029 (−1,990, −1,524 og −1,990). Alle andre kontroller er OK.
  - «v1.2-pris og -format», «uten reinvestering» og «uten Series B» gir ALT OK.
  - Uten Series B trekkes ikke lenger venturelånet, fordi kassen har laveste punkt 21,5 MNOK i 2032. I v1.2 trakk samme variant 25,8 MNOK og fikk 2,9 måneder. Stavanger-porten («Series B lukket») er ikke nådd i den varianten.
- **Founderens hurtigtest** (punkt 1–3 uten tillegget): Kjøringen med `inp_LedSplTillegg` = 0 gir nøyaktig founderens tall:
  - konsern-EBITDA −33,61 / 7,51 / 21,21
  - klinikk-EBITDA 2033 84,96 og omsetning 2033 513,64
  - kontanter des. 2033 271,56
  - København (a) 20,33 / anslag 47 og Helsinki 21,65 / 46
  - 7 / 7 / 7.
- **Med tillegget (v1.3):**
  - Konsern-EBITDA er −34,32 / 6,73 / 20,40. Forskjellen er −0,71 / −0,78 / −0,81, som er summen av tilleggene i de sju klinikkene.
  - Kassen er 268,35, altså 3,21 lavere: tillegget 3,08 og tapt innskuddsrente ca. 0,13.
  - København er 20,57 / 48 og Helsinki 21,82 / 47.
  - Ingen status endres.
- **København regnet for hånd, oktober 2032** (driftsmåned 30). Alle radene stemmer på ca. 1e-13.
  - Grunnlag: prisindeks 4 250 × 1,44 / 4 490, moms 25 %, variabel kost 738 + 561 / 1,25 = 1 186,8 kr (2027), lønnsindeks 1,30, husleie 450 × 4 325 × 0,85 = 1,654 MNOK i året (2027) og annen drift (1,63 + 1,15 × 450 / 567 + 0,81) / 1,25.
  - Resultat: utnyttelse 85 %, 1 140,7 målinger (538,7 gjentak og 602,0 nye), omsetning 6,077 + 0,302 = 6,379, variabel kost −1,690, 17,84 FTE, lønn −2,691, tillegg −0,0118, personalkost −0,0097, husleie −0,160, annen drift −0,259, markedsføring −0,489 og klinikk-EBITDA 1,068.
- **Helsinki regnet for hånd, mars 2032** (driftsmåned 17): utnyttelse 72,27 %, 969,9 målinger, omsetning 4,630 + 0,225 = 4,855, variabel kost −1,550, 15,77 FTE, lønn −1,540, tillegg −0,0077, husleie −0,121, annen drift −0,324, markedsføring −0,593 og klinikk-EBITDA 0,710.
- **Tillegget i Oslo:**
  - 2027 har fem måneder (aug.–des., `klead` = 3 før åpning i nov.): −0,0373.
  - 2028: −0,0932, det vil si −0,0077653 per måned = 70 000 × 1,28 × 1,04 / 12.
  - Oslo_enhet (2030): −0,1008 MNOK. Moden Oslo-EBITDA er 9,353 (v1.2: 9,454).
- **Eiertabellen etter B:**
  - Post-money er 1 715, så B tar 12,54 %.
  - Gründerne eier 32,20 % × 0,8746 = 28,16 %, ESOP 10,50 %, broen 3,27 %, seed 21,19 %, A 24,35 % og B 12,54 %. Sum 100 %.
  - Gründerverdien er 32,20 % × 1 500 = 483,0 MNOK (v1.2: 724,5).
- **Grunnleggerprisen** (§12 #30): Modellen har 795,5 kunder på grunnleggerpris til og med januar 2028. Grensen på 2 000 binder ikke, og det stemmer med «ca. 800» i §3.

### Status for punktene i avsnitt 3 og v1.2

1. **Løst:** Tilbakebetalingsavviket for København og Helsinki fra v1.2. Med v1.3-pris og -format når begge (a), med 20,6 og 21,8 måneder, og (b) på anslag (48 og 47). Alle sju faste klinikker når begge reglene (7 / 7 / 7). Fire av dem (København, Helsinki, Trondheim og Stavanger) når (b) bare på det lineære anslaget, og Vika er tilbakebetalt i måned 55 av 60.
2. København (12,6) og Helsinki (12,3) er ikke lenger lavest i 2033. Klinikkene ligger på 10,4–16,0 MNOK.
3. Base går i pluss for et helt år i 2032 (6,7 MNOK), og første positive måned er februar 2032. 2033 gir 20,4 MNOK.
4. Kassen er aldri under 246,5 MNOK etter Series B. Uten Series B klarer Base seg uten venturelån, med laveste kasse 21,5 MNOK i 2032.
5. Uendret: reinvesteringen etter horisonten er nå 39,3 MNOK, fordi utstyret i København er 8,1 mot 9,3 MNOK inkl. moms.
6. **Løst i §12 #27:** Pop-up er et verktøy med tak. Base ligger 0,014 MNOK innenfor taket i 2029. **Åpent:** 2028 (−1,57) er over taket, og kontrollen begynner i 2029 etter oppdraget, mens §8 ikke angir noe startår. Uten prissteget bryter kretsen taket i alle år.
7. Uendret. Pop-up-belegget er input, så Stavanger-porten tester ikke noe i modellen.
8. **Løst i §12 #23:** Varianten med DKK 3 950 ved åpning er tatt ut og erstattet av v1.2-varianten. Den gir 8,1 MNOK i 2033, og København og Helsinki bryter da (a) med 45,8 og 47,8 måneder.
9. Ny merknad: Tallene i parentesen i §3 («4,8 mot 9,5 MNOK») er nå 4,7 og 9,35 i modellen, på grunn av tillegget. «Omtrent halvparten» stemmer.
10. Uendret. Styrevedtaket innen 31.03.2029 er ikke modellert.
11. Uendret.
12. Uendret.
13. Tallene i hurtigtesten for v1.3 står i oppdraget og ikke i BESLUTNINGER.md. Modellen treffer dem uten tillegget. Med tillegget er avvikene små og forklart over.
14. Ny merknad: Tillegget for ledende sykepleier har ikke skifttillegg og vikarbuffer (ca. 0,08 MNOK i 2033 for alle klinikkene). Det er dokumentert som avvik i README.

## v1.3 tillegg (§12 #35–38)

Dato: 13.12.2026. Gjelder BESLUTNINGER.md v1.3 med tillegget etter kontrollen av v1.3 (§12 #35–38). Endringene er gjort i `bygg_modell.py`, og modellen er bygget på nytt med `python3 bygg_modell.py`. Den er kjørt to ganger, og den andre kjøringen brukte de nye statiske tallene og ga samme resultat. xlsx-filen er ikke redigert for hånd. Dette er modellørens egne kontroller, ikke en ny uavhengig revisjon.

### Hva er endret

1. **To nye varianter i tabell 6** (§12 #38). Begge er Base med prissteg 2029:
   - `base_hel_nb`, «Base, Helsinki til neste bølge (pristesten i Helsinki holder ikke; ingen erstatning)»: `("kl", "HEL", "inc_b")` = 0.
   - `base_dkfi_nb`, «Base, København og Helsinki til neste bølge (begge pristestene holder ikke; ingen erstatning)»: `inc_b` = 0 for CPH og HEL.
   - Variantene har ingen HK-overstyring. Kommentaren over `VARIANTS` forklarer hvorfor: alle kostnadene til klinikken, compliance-etableringen (0,5 MNOK per nytt land, som etter notat 11 §9 dekker bindende momssvar i DK og lisens fra LVV i FI) og landssjefen er bundet til flagget `incl`. Modellen har ingen andre danske eller finske kostnader i hovedkontor, FoU eller compliance.
   - Tittelen på tabell 6 er utvidet, og en ny merknadsrad under tabellen beskriver variantene og Series B-porten.
2. **Kilden for `inp_PopupTakFraAar`** er nå «BESLUTNINGER v1.3 §8 og §12 #36» (før «Oppdrag v1.3»). Verdien 2029 er uendret.
3. **README:** ny seksjon «Tillegg etter kontrollen av v1.3», to nye rader i tabell 6, nedskaleringstest for pop-up-kretsen, og oppdatert risiko 6, 10 og 12 og avvik 5, 7, 16 og 20 (nytt). Teksten om at neste bølge ikke er modellert, er fjernet.
4. §12 #35 og #37 krever ingen endring i modellen. Oslo_enhet gir 4,70 mot 9,35 MNOK, og Base gir grunnleggerpris bare på målinger til og med januar 2028 (795,5).

### Egne kontroller

- **Omregning:** 0 feilverdier i alle ti ark for Base, Nedside, Oppside og alle åtte variantene. Arbeidsboken har 51 638 formler, som før.
- **Kontroller:** Base ALT OK, Oppside ALT OK og Nedside SJEKK bare på kravet om 3 måneders brenning (1,08 måneder i juli 2033), som før. Begge de nye variantene gir ALT OK, og pop-up har −1,486 som laveste år (2029), som i Base.
- **Kostnadene faller bort**, kontrollert i de omregnede kopiene (MNOK, sum 2027–2033 der ikke annet står):

| Rad i Månedlig | Base | Helsinki til neste bølge | København og Helsinki |
|---|---|---|---|
| Landssjef Helsinki | −6,47 | 0 | 0 |
| Landssjef København | −10,98 | −10,98 | 0 |
| Compliance-etablering Helsinki / København | −0,5 / −0,5 | 0 / −0,5 | 0 / 0 |
| Capex Helsinki / København (ekskl. reinvestering) | −22,0 / −20,96 | 0 / −20,96 | 0 / 0 |
| HK-årsverk landssjefer, snitt 2031–2033 | 2,0 | 1,0 | 0 |
| Prosjektleder for utrulling, årsverk 2029–2033 | 1,0 | 1,0 | 1,0 |
| HK-lønn ekskl. landssjefer 2033 | −38,91 | −38,91 | −38,91 |
| Hovedkontor totalt 2033 | −60,75 | −57,47 | −53,13 |

- **Hovedkontoret 2033:** Forskjellen mot Base er landssjef 1,65 / 4,18, HK-drift 0,29 / 0,58 og sentral merkevare 1,34 / 2,86 MNOK.
- **Avstemming av konsern-EBITDA 2033:** Forskjellen mot Base (−8,98 og −17,22) er lik klinikk-EBITDA i byene som ikke åpnes (12,26 og 12,26 + 12,58 = 24,84) minus besparelsen i hovedkontoret (3,28 og 7,62).
- **Tilbakebetaling:** Byene som ikke åpnes, står som «ikke med» i (a) og (b). Alle gjenværende faste klinikker når begge reglene (6 / 6 / 6 av 6 og 5 / 5 / 5 av 5), med samme tall som i Base.
- **Porter:** 0 av 17 modellerte deler er ikke oppfylt i begge variantene. Operasjonelt er pristesten i Helsinki (og i København) premisset for variantene. I `base_dkfi_nb` er delen «København-lokalet signert» i Series B-porten (§9) ikke oppfylt, så porten må endres. Modellen beholder Series B (215 MNOK, mai 2030). En test utenfor tabell 6 uten Series B gir laveste kasse etter mai 2030 på 51,9 MNOK (Helsinki-varianten) og 80,3 MNOK (begge byene), uten venturelån og med ALT OK.

### Identitetsbevis for Base, Nedside og Oppside

- Arbeidstreet var rent ved commit e2d67f1 før kjøringen, og `csv/` ble kopiert dit først. Etter kjøringen er 13 av 16 filer byte for byte like (`cmp`). Det gjelder blant annet `aarlig_sammendrag.csv`, `aarlig_alle_scenarioer.csv`, `klinikker.csv`, `resultater_alle_scenarioer.json`, `resultater_base.json`, `porter_alle_scenarioer.csv`, `maanedlig_konsern.csv`, `maanedlig_klinikker.csv`, `kontroller.csv` og `forside_sammendrag.csv`. `git diff --quiet HEAD` på de fire første gir ingen forskjell.
- De tre endrede filene er `sensitivitet.csv` (ny tittel, to rader og én merknad i tabell 6), `scenarioresultater.json` og `varianter_prissteg.json`. JSON-filene har bare de nye nøklene `base_hel_nb` og `base_dkfi_nb`. En rekursiv sammenligning av alle eksisterende nøkler gir 0 avvik.
- Arbeidsboken er sammenlignet celle for celle med HEAD:
  - 0 endrede celler i Forside, Klinikker, Månedlig, Årlig, Oslo_enhet, Etablering_Oslo og Kapital.
  - Forutsetninger har én endret celle, kildeteksten i H161.
  - Kontroller har én: B4, der feilsjekken nå dekker Sensitivitet A1:L105 i stedet for A1:L102.
  - Sensitivitet er endret bare fra rad 43, fordi tabell 6 har tre nye rader og tabell 7 er flyttet ned.
  - Navngitte områder er like.

### Pop-up-taket (§12 #36), test utenfor modellen

Kopier av generatoren i scratch-mappen kjørte «Base uten prissteg» med kortere opphold. Inputen er kolonnen «Mnd» i tabellen over pop-up-oppholdene i Klinikker. Belegget og alt annet er uendret.

| Pop-up, klinikk-EBITDA (MNOK) | Aktive mnd. 2029–2033 | 2029 | 2030 | 2031 | 2032 | 2033 |
|---|---|---|---|---|---|---|
| Uten prissteg, 3 mnd. per opphold (modellen) | 7 / 6 / 6 / 6 / 6 | −1,99 | −1,67 | −1,72 | −1,78 | −1,84 |
| Uten prissteg, 3 + 2 mnd. per år | 5 / 5 / 5 / 5 / 5 | −1,43 | −1,39 | −1,44 | −1,49 | −1,54 |
| Uten prissteg, 2 mnd. per opphold fra 2029 | 5 / 4 / 4 / 4 / 4 | −1,43 | −1,11 | −1,15 | −1,19 | −1,23 |
| Uten prissteg, 2 mnd. per opphold fra nov. 2028 | 4 / 4 / 4 / 4 / 4 | −1,13 | −1,11 | −1,15 | −1,19 | −1,23 |

Med fire aktive måneder i året holder taket i alle år uten prissteget, og Kontroller viser da ALT OK i den banen. Med fem måneder brytes taket i 2033. Kretsen gir da ca. 410 målinger per opphold i stedet for ca. 620. Modellen er ikke endret.

### Status for åpne punkter

1. **Løst i §12 #36:** v1.3 punkt 6. Taket måles per kalenderår fra 2029, og 2028 er unntatt. Det er slik kontrollen allerede regnet.
2. **Løst i §12 #35:** v1.3 punkt 9. §3 sier nå 4,7 mot 9,35 MNOK, som i modellen.
3. **Nytt:** Grunnleggerprisen i Nedside. Sluttdatoen flyttes med Oslo-åpningen, og modellen gir grunnleggerpris på 716 målinger i feb.–apr. 2028. §12 #37 har en fast frist, 31.01.2028. Ikke endret, fordi Nedside skal være uendret i dette tillegget (README avvik 20).
4. **Nytt:** Kolonnen «Klinikk-EBITDA driftsår 3» i tilbakebetalingstabellen viser «for tidlig» for klinikker som ikke er med. Det gjelder også pausevarianten og Nedside. Kolonnene (a) og (b) viser «ikke med», så tellingene er riktige. Ikke rettet, fordi det ville endret teksten i resultatene for Nedside.
5. **Nytt:** Variantene for neste bølge har ingen erstatning, slik §12 #38 angir. §11 sier at en norsk by eller pop-up-opphold tar plassen. Det er ikke modellert.
6. **Rettet etter §12 #39–40:** Punkt 4 er rettet i `bygg_modell.py`. Kolonne E i tilbakebetalingstabellen (Klinikker E140–E147) viser nå «ikke med» når klinikken ikke er med, som (a) og (b). Mot HEAD bd1ff51 er 13 av 16 filer i `csv/` byte for byte like. I to av de andre er bare `da3_ebitda` endret fra «for tidlig» til «ikke med» (7 i Nedside i `resultater_alle_scenarioer.json`, 6 i variantene i `varianter_prissteg.json`). I `sensitivitet.csv` er bare merknaden under tabell 6 endret, slik at den viser til §12 #40. I arbeidsboken er bare de 8 formlene og to tekster endret (merknaden i Sensitivitet A56 og kilden til `inp_GrunnleggerSlutt` i Forutsetninger H68). Den har 51 638 formler og 0 feilverdier, og Kontroller er som før. Punkt 3 er løst av §12 #39 og Series B-porten uten København av §12 #40, uten nye tall (README avvik 20 og tabell 6).
