# Krino finansmodell 2027–2031

Arbeidsboken `Krino_finansmodell.xlsx` er en månedlig drifts-, kontantstrøm- og kapitalmodell for Krino Group. Den dekker klinikker, hovedkontor, FoU og finansiering fra januar 2027 til desember 2031. Alle tall i modellen er levende formler, og forutsetningene sporer til `BESLUTNINGER.md` eller research-notatene 01–12 (se kolonnen «Kilde» i arkene Forutsetninger og Klinikker).

Tallene i denne filen er hentet fra Base-scenariet etter omregning i LibreOffice 24.2. Beløp er i MNOK og løpende kroner med mindre noe annet står. Kostnader og utbetalinger er negative.

## Filer

| Fil | Innhold |
|---|---|
| `Krino_finansmodell.xlsx` | Modellen. Ti ark: Forside, Forutsetninger, Klinikker, Månedlig, Årlig, Oslo_enhet, Etablering_Oslo, Kapital, Sensitivitet og Kontroller |
| `bygg_modell.py` | Generatoren. Bygger arbeidsboken på nytt, kjører alle tre scenarioer i LibreOffice, fyller den statiske scenariotabellen og eksporterer CSV |
| `csv/` | Uttrekk fra en omregnet kopi: årlig sammendrag, månedlig konsern, månedlig per klinikk, Oslo-enhetsøkonomi, etableringsbudsjett, kapital og eiertabell, sensitivitet, klinikkplan, kontroller og scenarioresultater (JSON) |

## Slik bruker du modellen

1. Åpne `Krino_finansmodell.xlsx` og velg scenario i den gule cellen på Forside (Base, Nedside eller Oppside). Alle ark regnes om.
2. Globale forutsetninger ligger i Forutsetninger. Kolonne D–F holder verdiene per scenario, og kolonne G er aktiv verdi. Formlene bruker navngitte celler (for eksempel `inp_Listepris` og `inp_ABelop`).
3. Klinikkplanen (åpningsdato, suiter, capex, lokal pris, lønns- og leieindeks, areal og bemanning før åpning) ligger i Klinikker, med én kolonne per klinikk.
4. Månedlig er motoren. Den har én blokk per klinikk som ender i klinikk-EBITDA, og deretter konsern, finansiering, skatt, kontantstrøm og balanse. Blokkene kan foldes sammen.
5. Kontroller skal vise «ALT OK».
6. Slik bygger du modellen på nytt: `python3 bygg_modell.py`. Det krever `openpyxl` og LibreOffice (`soffice`). Valget `--kun-bygg` hopper over LibreOffice, og `--recalc-skript <sti>` skriver bufrede verdier inn i filen.

Fargekoder: blå tekst er input, svart er formel, gul celle er scenariovelgeren, og brun tekst er statiske tall fra Python (scenariotabellen i Sensitivitet).

## Årstabell (Base)

| MNOK | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|
| Faste klinikker i drift ved årsslutt | 1 | 1 | 3 | 5 | 7 |
| Pop-up, aktive måneder | 0 | 5 | 7 | 6 | 6 |
| Målinger | 1 608 | 8 904 | 20 423 | 41 817 | 70 294 |
| Utnyttelse av teoretisk kapasitet (ekskl. pilot) | 45 % | 51 % | 62 % | 62 % | 65 % |
| Andel gjentak av målinger | 0 % | 8 % | 19 % | 24 % | 31 % |
| Omsetning | 5,5 | 37,9 | 90,1 | 185,8 | 314,7 |
| Omsetning per måling (kr) | 3 431 | 4 261 | 4 412 | 4 443 | 4 477 |
| Klinikk-EBITDA (sum klinikker) | −8,8 | −7,5 | −16,0 | −30,3 | −28,8 |
| Hovedkontor + FoU | −13,2 | −22,0 | −36,8 | −50,2 | −58,3 |
| **Konsern-EBITDA** | **−21,9** | **−29,5** | **−52,8** | **−80,6** | **−87,1** |
| Årsresultat | −21,6 | −33,2 | −56,2 | −86,1 | −98,7 |
| Capex | −25,2 | −10,8 | −44,3 | −57,1 | −27,3 |
| Kontantstrøm før finansiering | −48,3 | −41,2 | −98,3 | −140,0 | −113,9 |
| Egenkapital hentet | 91 | 270 | 0 | 650 | 0 |
| **Kontanter ved årsslutt** | **47,4** | **277,4** | **186,1** | **707,8** | **605,7** |
| FTE ved årsslutt (klinikk + HK) | 22,5 | 31,9 | 69,1 | 121,9 | 147,7 |

**Klinikk-EBITDA per klinikk:**

| MNOK | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|
| Oslo Majorstuen | −8,8 | −5,8 | 2,0 | 5,5 | 6,2 |
| Pop-up-krets | – | −1,7 | −2,2 | −1,8 | −1,9 |
| Oslo Vika | – | – | −10,3 | −2,0 | 2,2 |
| Bergen | – | – | −5,6 | −4,8 | 2,9 |
| København | – | – | – | −16,8 | −11,3 |
| Helsinki | – | – | – | −7,2 | −7,6 |
| Trondheim | – | – | – | −3,2 | −7,6 |
| Dublin | – | – | – | – | −11,6 |

Hovedkontoret består av lønn, landssjefer, annen drift og sentral merkevare. Det koster 13,2 / 18,5 / 32,8 / 47,2 / 55,3 MNOK i 2027–2031. FoU og regulatorisk program koster 0 / 3,5 / 4,0 / 3,0 / 3,0 MNOK. Konsernet når ikke break-even innen 2031. Det skyldes to ting: en moden Oslo-klinikk gir bare ca. 5 % klinikk-EBITDA, og hver ny klinikk bruker to driftsår på opptrappingen (45 / 75 / 85 %).

## Oslo Majorstuen: enhetsøkonomi ved moden drift

Arket Oslo_enhet regner på Oslo-standarden fra BESLUTNINGER §4: 4 suiter med 45-minutters slot, 16 104 målinger i teoretisk kapasitet og 85 % utnyttelse. Pris-, lønns- og kostnadsnivået er 2030 (driftsår 3). Andelen gjentak er 43 % og hentes fra modellens Oslo-klinikk i 2030.

| Per måling (kr, 2030-nivå) | Beløp |
|---|---|
| Realisert snittpris | 4 286 |
| Følgetjenester netto (200 kr minus 40 % varekost) | 127 |
| Variabel kostnad (1 350 kr i 2027 + KPI) | −1 474 |
| **Dekningsbidrag** | **2 939** |
| CAC (700 kr x 57 % nye kunder) | −433 |
| Klinikklønn (18,4 FTE) | −1 782 |
| Husleie inkl. mva-effekt | −216 |
| Annen drift (service, renhold, compliance) | −294 |
| **Klinikk-EBITDA per måling** | **205** |

| Moden drift (MNOK/år) | 60 % | 70 % | 80 % | 85 % (Base) | 90 % |
|---|---|---|---|---|---|
| Målinger per år | 9 421 | 10 991 | 12 561 | 13 346 | 14 131 |
| Klinikk-EBITDA, 4 suiter | −1,2 | 0,7 | 2,1 | **2,7** (4,6 %) | 3,4 |
| Klinikk-EBITDA med suite nr. 5 | 1,0 | 2,6 | 4,2 | 5,0 | 5,8 |

- **Break-even for klinikken (før HK):** 10 377 målinger i året, ca. 865 i måneden. Det er 64 % av teoretisk kapasitet, på linje med founder-caset i notat 08 §2.6 (9 700, eller 67 % av 14 494).
- **Tilbakebetaling:** Capex er 25,15 MNOK. Enkel tilbakebetaling på moden EBITDA tar 110 måneder. I modellen er akkumulert klinikk-EBITDA fratrukket capex ikke tilbakebetalt innen desember 2031. Målet i BESLUTNINGER §8 er ≤ 36 måneder.
- I modellen har Oslo suite nr. 5 fra september 2029. Det gir en klinikk-EBITDA på 5,5 MNOK i 2030 og 6,2 MNOK i 2031.

## Etableringsbudsjett Oslo (arket Etablering_Oslo, Base)

| Post (MNOK) | Til åpning 1.11.2027 | Til P90 (t.o.m. feb. 2028) | Referanse |
|---|---|---|---|
| Ombygging netto etter TI | −16,50 | −16,50 | 16,5 (BESLUTNINGER §5) |
| Medisinsk utstyr og IT | −7,40 | −7,40 | 7,4 (BESLUTNINGER §5) |
| App og plattform, eksternt kjøp | −1,25 | −1,25 | 1,25 (BESLUTNINGER §5) |
| Bankgaranti (6 mnd. husleie) | −1,20 | −1,20 | 1,2 (BESLUTNINGER §8) |
| Lønn før åpning (HK 9,11 + klinikk 2,38) | −11,49 | −21,23 | 12,1 (notat 08 §2.1) |
| Rekruttering og kurs | −1,21 | −1,23 | 1,2 (notat 06 §10.5) |
| Markedsføring (venteliste og lansering) | −2,33 | −3,77 | 2,8 for hele 2027 (BESLUTNINGER §7) |
| Compliance-etablering | −1,50 | −1,50 | 1,5 (notat 08 §2.1) |
| Husleie etter 5 mnd. leiefritt | −0,66 | −1,55 | |
| Annen klinikkdrift | 0,00 | −1,21 | |
| HK annen drift | −1,50 | −2,25 | |
| FoU-program | 0,00 | −0,58 | |
| Omsetning (pilot: 400 x 2 490 kr, deretter drift) | 1,00 | 10,37 | |
| Variable kostnader | −0,54 | −3,85 | |
| **A. Kontantbehov før finansiering** | **−44,58** | **−53,16** | 43,6 (notat 08 §2.6) |
| Leasing netto og renter | 2,62 | 2,79 | |
| **B. Netto behov som må dekkes med egenkapital og lån** | **−41,96** | **−50,37** | |
| Bro, seed og IN-lån hentet i perioden | 93,0 | 93,0 | |
| Kontanter ved periodens slutt | 51,0 | 42,6 | |

I Nedside åpner Oslo 1.2.2028 (P90), og kontantbehovet til åpning blir da 49,6 MNOK.

## Finansiering og laveste kontantbeholdning

| Kilde | Dato | MNOK | Pre-money (forutsetning) | Post-money |
|---|---|---|---|---|
| Bro (konvertibel, 20 % rabatt) | jan. 2027 | 10 | – | – |
| Seed transje 1 / transje 2 | feb. / mai 2027 | 45 / **36** | 130 | 223,5 |
| Innovasjon Norge oppstartslån | apr. 2027 | 2 | – | – |
| Leasing, IT og felles utstyr (60 mnd., 9 %) | ved hver utstyrsleveranse | 13,2 i sum 2027–31 | – | – |
| Series A (€25 m) | des. 2028 | 270 | 700 | 970 |
| Series B (€60 m) | mai 2030 | 650 | 2 250 | 2 900 |
| Venturelån (ramme 80, trekkes ved behov fra 2029) | – | 0 trukket | – | – |

- **Laveste kontantbeholdning:** 9,3 MNOK i januar 2027, da bare broen er kommet inn. Det trangeste punktet målt i brenning er **november 2028**, rett før Series A: kontantene er da 12,4 MNOK, brenningen er 4,0 MNOK i måneden (snitt siste 6 mnd.), og det gir **3,1 måneder** i kassen.
- **Justering mot BESLUTNINGER:** Seed transje 2 er økt fra 30 til 36 MNOK, slik at seed blir 81 MNOK i stedet for 75. Med 30 MNOK blir kontantene 6,7 MNOK i november 2028, altså 1,7 måneders brenning. Årsaken er at pop-upen (2028 H2, 5 MNOK utstyr), leiestart og garanti for Oslo Vika, B2B-salg, kvalitetsrolle og FoU kommer før Series A. 36 er det minste hele beløpet som gir minst 3 måneders brenning.
- **Kontanter ved utgangen av 2031:** 605,7 MNOK. Series B dekker mer enn modellperioden, og venturelånet trekkes aldri i Base. Akkumulert kontantstrøm før finansiering 2027–2031 er −441,8 MNOK.

**Eiertabell (fullt utvannet, indikativ):**

| Eier | Etter seed | Etter Series A | Etter Series B |
|---|---|---|---|
| Gründere | 48,2 % | 32,2 % | 25,0 % |
| ESOP (10 % etter seed, fylt opp til 12 % i A) | 10,0 % | 12,0 % | 9,3 % |
| Bro-investorer | 5,6 % | 3,7 % | 2,9 % |
| Seed-investorer | 36,2 % | 24,2 % | 18,8 % |
| Series A | – | 27,8 % | 21,6 % |
| Series B | – | – | 22,4 % |

## Scenarioer

Scenariotabellen ligger som statisk tabell i Sensitivitet, beregnet i Python/LibreOffice.

| Nøkkeltall | Base | Nedside | Oppside |
|---|---|---|---|
| Åpning Oslo | nov. 2027 | feb. 2028 | nov. 2027 |
| Faste klinikker ved utgangen av 2031 | 7 | 5 | 7 |
| Målinger 2028 / 2031 | 8 904 / 70 294 | 6 588 / 48 497 | 10 488 / 76 966 |
| Omsetning 2028 / 2031 | 37,9 / 314,7 | 23,9 / 194,4 | 44,6 / 367,8 |
| Klinikk-EBITDA 2029 / 2031 | −16,0 / −28,8 | −30,4 / −73,5 | −3,2 / 11,4 |
| Konsern-EBITDA 2031 | −87,1 | −127,2 | −47,9 |
| Oslo klinikk-EBITDA, moden drift | 2,7 | −9,2 | 8,5 |
| Oslo break-even (målinger per år) | 10 377 | ikke innen kapasiteten | 8 318 |
| Kontantbehov til åpning / til P90 | 44,6 / 53,2 | 49,6 / 52,5 | 44,6 / 51,9 |
| Trangeste punkt (mnd. brenning, nov. 2028) | 3,1 | **2,7** | 4,6 |
| Kontanter des. 2031 | 605,7 | 561,1 | 689,3 |
| Kontrollstatus | ALT OK | SJEKK (bare kravet om 3 mnd. brenning) | ALT OK |

- **Nedside:**
  - Priser: 3 990 kr (fallback ved prisporten). De øvrige prisene følger notat 08 §2.1: medlem 3 390, grunnlegger 3 290, Sammen 7 190, B2B 3 200 og forsikring 3 400.
  - **Volum −10 %** gjennom opptrappingen (40,5 / 67,5 / 76,5 %) og pop-up-utnyttelsen (63 %).
  - Kostnader: lab 700 kr og CAC 1 200 kr.
  - Tidsplan: 3 måneders forsinkelse på alle åpninger og pop-up-opphold.
  - Utrulling: Trondheim og Dublin utgår, og suite nr. 5 bygges ikke.
- **Oppside:**
  - Opptrapping 55 / 80 / 88 % og pop-up-utnyttelse 80 %.
  - B2B 20 % av nye kunder fra 2029.
  - Listepris 4 990 kr fra 2029, med alle segmentpriser skalert +11,1 %, deretter KPI.
  - CAC 600 kr.

## Sensitivitet (formelbaserte tabeller i arket Sensitivitet)

**Oslo klinikk-EBITDA, moden drift (MNOK), listepris x utnyttelse:**

| Listepris | 60 % | 70 % | 80 % | 85 % | 90 % |
|---|---|---|---|---|---|
| 3 990 | −5,7 | −4,6 | −3,9 | −3,6 | −3,4 |
| 4 490 | −1,2 | 0,7 | 2,1 | 2,7 | 3,4 |
| 4 990 | 3,3 | 5,9 | 8,1 | 9,1 | 10,1 |

**Oslo klinikk-EBITDA, moden drift (MNOK), labkost x legeminutter:**

| Lab (kr) | 20 min | 25 min | 30 min | 35 min |
|---|---|---|---|---|
| 450 | 5,8 | 4,2 | 2,6 | 1,0 |
| 550 | 4,4 | 2,7 | 1,1 | −0,5 |
| 650 | 2,9 | 1,3 | −0,3 | −2,0 |
| 700 | 2,2 | 0,6 | −1,1 | −2,7 |
| 900 | −0,8 | −2,4 | −4,0 | −5,6 |

**Forsinket Series A, med driften uendret:**

| Forsinkelse | Laveste kontanter (MNOK) | Måned |
|---|---|---|
| 0 mnd. | 9,3 | jan. 2027 |
| 3 mnd. | **−4,8** | feb. 2029 |
| 6 mnd. | **−29,0** | mai 2029 |

**Enkeltvariabler (Oslo klinikk-EBITDA ved moden drift, Base 2,7 MNOK):** CAC 400 / 1 200 kr gir 5,2 / −1,4 MNOK, og utnyttelse 70 / 90 % gir 0,7 / 3,4 MNOK.

## Nøkkelrisikoer i tall

1. **Tynn klinikkmargin.** En moden Oslo-klinikk gir 2,7 MNOK (4,6 %) med 4 suiter. Hver krone per måling utgjør ca. 13 000 kr i året. Prisen er den største spaken: 3 990 kr gir −3,6 MNOK og 4 990 kr gir +9,1 MNOK.
2. **Lab og legetid.** Lab på 900 kr gir −2,4 MNOK, og 35 legeminutter gir −0,5 MNOK. Med 20 legeminutter og lab på 450 kr blir resultatet +5,8 MNOK.
3. **Porter som ikke nås med trappetrinns-opptrapping:**
   - Pop-up-porten (Oslo ≥ 60 % i 3 mnd.) gir 41 % i mai–juli 2028.
   - Series A-KPI-ene gir 55 % utnyttelse mot kravet på 65 %, og Oslo-EBITDA i kvartalet før runden er −0,9 MNOK.
   - Series B-porten (3 klinikker med positiv EBITDA) gir 1 klinikk i februar–april 2030.
   - Modellen følger datoene i BESLUTNINGER §8 og §9, ikke portene. Portene vises i Klinikker.
4. **Series A er kritisk.** Tre måneders forsinkelse gir et finansieringsgap på 4,8 MNOK, og seks måneders forsinkelse gir 29,0 MNOK. Venturelån forutsetter i praksis at Series A er hentet (notat 12 §6.4).
5. **Nedside.** Oslo går ikke i null innen kapasiteten (−9,2 MNOK ved moden drift). Kassen har 2,7 måneders brenning i november 2028, og konsern-EBITDA i 2031 blir −127 MNOK.
6. **Utrullingen er dyr.** København (25 % moms på tjenesten og lønnsindeks 1,30) har −16,8 / −11,3 MNOK i klinikk-EBITDA de to første årene. Nye klinikker gir samlet negativ klinikk-EBITDA i hele perioden. Det trengs 442 MNOK før finansiering i 2027–2031.
7. **Bemanning.** FTE ved årsslutt er 147,7 i 2031. BESLUTNINGER §6 («år 3 ca. 37 FTE») gjelder én klinikk og stemmer ikke med utrullingsplanen i §8.

## Avvik og presiseringer mot BESLUTNINGER

1. **Seed transje 2 er 36 MNOK, ikke 30** (seed 81 MNOK). Begrunnelsen står under Finansiering.
2. **Suite nr. 5 i Oslo fra september 2029** gjelder i Base og Oppside, i tråd med «flaggskip 4→5 suiter» i §8. Capex er 1,5 MNOK (estimat: notat 05 §4 pluss ombygging).
3. **Antall klinikker.** Innledningen sier «åtte faste klinikker i fem land», og §8 sier «8 faste klinikker i 4 land og 1 pop-up-krets». Selve tabellen i §8 har 7 faste klinikker og en pop-up-krets i 4 land (Norge, Danmark, Finland og Irland). Modellen følger tabellen.
4. **Leasing.** Bare IT og felles utstyr leases (§5), dvs. 24 % av utstyrskostnaden: 1,8 MNOK for Oslo og 13,2 MNOK i sum 2027–2031. §9 bruker «leasing 5,2 MNOK netto» (notat 09).
5. **Venturelån** er modellert som en ramme på 80 MNOK som trekkes automatisk når kassen ellers ville falt under 20 MNOK fra 2029. Rammen brukes ikke i Base, mot «ca. 90 MNOK» i §9.
6. **Lønnsindekser:** Danmark 1,30, Finland 0,85 og Irland 1,05, fra sykepleier- og legelønnen i notat 10 §3.5. Leieindeksene kommer fra notat 03, notat 09 §5.1 og notat 10 §3.5.
7. **Bemanning:**
   - Skifttillegg på 7 % (notat 06 §5.1) og vikarbuffer på 3 % (notat 08) er lagt til.
   - Medisinsk direktør ligger i HK. Minimumsbemanningen i klinikken er 13,5 FTE, og 13,5 + medisinsk direktør gir 14,5 som i §4.
   - HK koster 13,2 MNOK i 2027, mot referansen på 10,6 i notat 08. Differansen er medisinsk direktør (1,5) og HK-drift per årsverk.
   - Disse rollene er lagt til fra 2029 som estimater: prosjektleder for utrulling, sentral hudlege-hub, Krino Academy og landssjefer.
8. **Priser:**
   - KPI +3 % per år fra 2029 (notat 08 §2.1).
   - Grunnleggerprisens sluttdato flyttes like mye som åpningen (30.04.2028 i Nedside).
   - Danmark, Finland og Irland prises med DKK 3 450, €359 og €399. Inntekten i Danmark føres netto etter 25 % moms, med fradrag for inngående moms.
9. **Pop-up:**
   - Åpningstiden er 44 % av Oslos, som tilsvarer 3 dager i uka i leid legekontor.
   - Husleien er 0,35 MNOK per år i aktive måneder og driften 1,7 MNOK per år, etter notat 09 §5.2 variant F.
   - Det er to opphold à 3 måneder i året.
10. **Estimater som ikke står i BESLUTNINGER:**
    - Sentralt merkevarebudsjett på 2 % av omsetningen fra 2028.
    - CAC på 700 kr i Base (midtpunktet i 600–800).
    - Regulatorisk program (ISO 13485 / MDR) på 2,5 / 2,5 / 1,0 / 1,0 MNOK fra 2028 (notat 11 §2.2).
    - Renter: 2 % på innskudd og 12 % på venturelån.
11. **Series B på 650 MNOK** gir 606 MNOK i kassen ved utgangen av 2031. Beløpet er ikke endret, men runden kan bli mindre eller komme senere hvis portene ikke nås.

## Verifisering

- Arbeidsboken er omregnet i LibreOffice 24.2 (headless): 35 110 formler gir 0 feilverdier. Filen inneholder bufrede verdier og `fullCalcOnLoad`, slik at Excel regner om når den åpnes.
- Arket Kontroller (Base) viser «ALT OK» på alle punkter:
  - Antall feilverdier er 0.
  - Kontantavstemmingen er 0: inngående kontanter + alle strømmer = utgående i 60 måneder, regnet uavhengig.
  - Balansen er 0: kontanter + driftsmidler + garantier = gjeld + egenkapital.
  - Årlig = Månedlig for omsetning, EBITDA, netto kontantstrøm og målinger.
  - Kapasiteten overskrides aldri: minste ledige kapasitet er 88,6 målinger i en klinikkmåned.
  - Etableringsbudsjettet stemmer med Månedlig.
  - Eiertabellen summerer til 100 %.
  - Kontantene er aldri negative.
  - Trangeste punkt er 3,1 måneders brenning, over kravet på 3.
- Scenariovelgeren er testet ved at Forside-cellen ble satt til hvert scenario og regnet om. Resultatene står i tabellen over og i `csv/resultater_alle_scenarioer.json`. Nedside gir «SJEKK» bare fordi kassen har 2,7 måneders brenning, under kravet på 3.
