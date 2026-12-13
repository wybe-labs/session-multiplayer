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
