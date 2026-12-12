# 08 – Oppfølging 1: avstemt enhetsøkonomi, blodpanel, mva-posisjon og go-to-market

*Status 12.12.2026. Metode: Denne kjøringens kvote for websøk var allerede brukt opp av andre agenter da arbeidet startet, så vi kunne ikke søke selv. I stedet hentet vi primærkilder direkte: Lovdata, Skatteetatens merverdiavgiftshåndbok, Helfos regelverk og laboratoriekodeverk (CSV, 23.11.2026), FHIs* Cancer in Norway 2025 *(PDF), Brønnøysundregistrenes åpne regnskaps-API, Fürst og Unilabs. Resten bygger på teamets notater 01–07 og 10–12. Alle beløp er i NOK, så ingen valutakurs er brukt. Tall merket «estimat» er vår egen vurdering. Modellen er kjørt som et Python-skript med månedlige drivere fra jan. 2027 til des. 2030. Skriptet er en arbeidsfil og ikke en del av leveransen.*

---

## 1. Sammendrag

- **Med notatenes egne tall går klinikken ikke i null, selv ikke ved full drift.** Det gjelder 05s variable kostnad, 06s bemanning, 07s prisstige og 03s husleie. Variabel kostnad er 1 902 kr per skann (2027-nivå), ikke 1 000 kr som i 07 og 12. Bidraget etter variabel kost og CAC blir ca. 1 500 kr per skann. Klinikkens EBITDA blir **−13,9 MNOK i 2030** ved 10 284 skann. Break-even krever ca. 1 630 skann i måneden, men kapasiteten er ca. 1 006. Påstanden i notat 12 om break-even ved 7 000–7 300 skann og 25–28 % EBITDA er feil.
- **Høyere utnyttelse redder ikke regnestykket.** Over minstebemanningen koster hver ekstra skann 750–1 350 kr i lønn (06 §9.1). Det spiser nesten hele bidraget. Spakene som virker, er pris, laboratoriekost, legetid og gjennomstrømning per rom.
- **Founder-case (anbefalt design):** listepris 4 490 kr, labpanel ≤ 600 kr, POC bare for HbA1c og lipider, 25 min legetid og 50-minutters slots. Klinikk-EBITDA blir da +1 til +3 MNOK ved 10 400–12 000 skann, og break-even ligger på ca. **9 700 skann i året (≈ 810 i måneden)**. Med 20 min legetid, 45-minutters slots og lab til 500 kr når klinikken +8 til +10,5 MNOK (14–16 %) ved 12 000–13 700 skann.
- **Én klinikk kan ikke bære et hovedkontor.** HK koster 14,7–19,5 MNOK i året i 2028–30. Med founder-case-marginer trengs 3–4 modne klinikker før konsernet går i null.
- **Kapitalbehov:** Fra jan. 2027 til sep. 2028 brenner vi **69–76 MNOK** (founder/base), og 74–83 MNOK fram til des. 2028. Ca. 44 MNOK er brukt før ordinær åpning. Seed bør være ca. 90 MNOK i samlet kapasitet, ikke 65 + 15 MNOK.
- **Lab:** Helfos refusjonssatser for et panel med 33 markører summerer seg til **372 kr**. Det er et objektivt anker som tilsier at 05s midtanslag på 900 kr er høyt. Refusjon krever «sykdom eller mistanke om sykdom» (FOR-2003-06-27-959 § 1). Screening av friske skal derfor kjøpes til full pris som oppdragsanalyse. **Unilabs Norge tilbyr ikke laboratoriemedisin** (bekreftet 12.12.2026). Fürst er reelt eneste private leverandør, og sykehuslaboratoriene er alternativet.
- **Eget laboratorium:** En analysator for 30–50 markører gjør laboratoriet til en vesentlig del av tjenesten. Da kreves godkjenning fra Helsedirektoratet og en ansatt legespesialist (FOR-1276 §§ 2, 5 og 6). Vi bygger ikke eget lab i Oslo 1.
- **Mva:** Merverdiavgiftshåndboken sier uttrykkelig at «allmenne helseundersøkelser» er unntatt. Det er altså riktig hovedscenario at vi betaler **5,5 MNOK** i mva vi ikke får fradrag for i 2027. Tilleggstjenester under 5 % av omsetningen endrer lite. Hvis hele tjenesten skulle bli avgiftspliktig, svekkes EBITDA med ca. 7 MNOK i året. En bindende forhåndsuttalelse koster 10 760 kr og besvares normalt innen 3 måneder.
- **Go-to-market:** Lanserings- og ventelistebudsjettet for 2027 er 1,45 / 2,8 / 5,0 MNOK (lav/mid/høy). Med CAC på 600 kr fra 2028 blir blandet CAC ca. 970 kr for de første ca. 6 200 kundene. For 60 % utnyttelse i måned 6 trengs ca. 15 000 på ventelisten og minst 10 % konvertering.

---

## 2. Gap 1: Avstemt enhetsøkonomi og kontantstrøm for Oslo-klinikk 1

### 2.1 Låste forutsetninger (én kilde per driver)

| Driver | Verdi i base | Kilde |
|---|---|---|
| Åpning | **1.11.2027 (P50).** Leiekontrakt signeres 15.2.2027, og det tar 34–38 uker til åpning. Pilot i okt. med 400 skann à 2 490 kr. P80 er jan. 2028 | 04 §10, 07 §7.5 |
| Gjennomstrømning | 60 min per suite: 5 min omkledning, 38 min sykepleier inkl. rengjøring, 7 min påkledning og 10 min buffer. Legesamtalen skjer i eget rom. Det gir **1,0 kunde per rom-time** | 06 §2 |
| Teoretisk kapasitet | 4 suiter × 61 oppstarter i uka (åpningstid etter aml. §§ 10-10/10-11) × 49,5 uker = **12 078 skann i året** | 06 §2 |
| Avtalt kapasitet | 90 % av teoretisk, dvs. 10 870 skann (fratrukket uteblivelser og planleggingstap) | estimat |
| Opptrapping | 45 / 80 / 95 % av avtalt kapasitet i driftsår 1 / 2 / 3+. Det tilsvarer 40 / 72 / 86 % av teoretisk. Sesongfaktor 0,70 i juli | oppdraget, 12 §5.2 |
| Pris | Liste 3 990 kr, medlem 3 390 kr, grunnleggerpris 3 290 kr for de 2 000 første. Nye kunder fordeles slik: liste 60 %, B2B 20 % (snitt 3 200), Sammen 12 % (3 595) og forsikring 8 % (3 400). KPI +3 % fra 2029 | 07 §§ 7.2 og 7.4 |
| Andre tjenester | 100 kr per skann i år 1 og 200 kr fra år 2, med 40 % varekost | 07 §7.4, estimat |
| Gjentak | 45 % av førstegangskundene og 80 % av medlemmene kommer tilbake etter 12 måneder | utledet av 01 §9 (se 7) |
| Klinikklønn | Minimum 14,5 FTE = 17,07 MNOK (2027-lønn). Tillegg på 0,75 MNOK per 1 000 skann mellom 8 000 og 10 000, og 1,35 MNOK per 1 000 over 10 000. Lønnsvekst +4 % i året. Tillegg for vikarer (3 %), kurs (0,2 MNOK) og rekruttering (1,2 MNOK i 2027, deretter 0,6) | 06 §§ 9.1, 10.2 og 10.5 |
| Bemanning før åpning | Tidsplanen i 06 §10.4 er flyttet til åpning i november. Medisinsk direktør starter i mai, markedssjef i mars, klinikksjef i juni, ledende sykepleier i august og klinisk stab 15.9. Sum jan.–okt.: **12,1 MNOK** | 06 §10.4, omregnet |
| HK-lønn (én klinikk) | Teamet i 06 §10.2. B2B-selger fra mars 2028, 0,5 FTE kvalitet fra 2028, CFO/COO fra 2029 og growth fra 2030. Sum: 9,2 / 12,7 / 15,3 / 17,4 MNOK | 06 §§ 10.2–10.3 |
| Husleie | Bogstadveien 54: 500 m² × (3 800 + 525) = 2,16 MNOK, pluss 7,5 % mva-effekt. Leieforholdet starter 1.3.2027 med 5 måneder leiefritt, og leien KPI-reguleres med 3 % | 03 §§ 6, 7 og 9 |
| Bankgaranti | 6 måneders leie = 1,16 MNOK, bundet som kontanter | 03 §7 |
| Ombygging | 13,93 MNOK eks. mva, pluss 25 % = 17,42 MNOK. Minus TI på 0,92 gir **16,50 MNOK** | 04 §5, anbefalt kolonne |
| Utstyr | Standard-oppsettet i 05 for 4 rom: rom 3,82 + felles 0,55 + IT 0,65 + installasjon 0,35 + buffer 10 % = **5,91 MNOK eks. mva og 7,38 MNOK inkl. mva** | 05 §§ 4–5 |
| App | Utvikles i HK-lønn, og 1,0 MNOK eks. mva kjøpes eksternt. Linjen på 4,5 MNOK i 05 er tatt ut fordi den dobbelttelte utviklerlønnen i 06 | 05 §5, 06 §10.4 |
| Service og drift | 1,30 MNOK eks. mva (05 §6 skalert til 4 rom), som blir 1,63 MNOK inkl. mva og snudd avregning | 05 §6 |
| Compliance | Etablering 1,2 MNOK eks. mva (1,5 inkl. mva) og løpende 0,81 MNOK i året. Dubletter mot 05 §6 er fjernet | 02 §3 |
| Annen drift | Klinikk 1,15 MNOK (renhold, strøm, vedlikehold). HK 1,94 MNOK (revisjon, verktøy, juridisk, reiser) | estimat |
| Mva | Fullt unntatt uten fradragsrett (mval. § 3-2) | 02, 04, kap. 4 |

### 2.2 Variabel kostnad per skann (2027-kroner)

| Post | Base (05/06/07) | Founder-case | Merknad |
|---|---|---|---|
| Laboratoriepanel (mva-fritt) | 900 | **600** | Helfo-takst 372 kr (kap. 3.1) |
| POC (Afinion) inkl. 25 % mva | 413 (330 eks.) | 250 (200 eks.) | Founder-case: bare HbA1c og lipider. CRP tas i panelet |
| Forbruk, fundus, AI og sky inkl. mva | 311 (249 eks.) | 311 | 05 §7. Ikke-fradragsberettiget mva var ikke tatt med |
| Betalingsgebyr | 70 | 70 | 05 §7 |
| Hudlege (25 % × 350 kr) | 88 | 88 | 06 §10.5 |
| Inkludert oppfølging i 12 mnd. | 120 | 120 | 07 §7.1 (nedre del av 120–200) |
| **Sum** | **1 902** | **1 439** | 07 og 12 brukte ca. 1 000 kr. Kritikeren foreslo 1 640 kr, uten mva og oppfølging |

### 2.3 Rom og legetid

Legen har 20 min samtale per kunde. Ved 4 kunder i timen gir det 80 legeminutter i timen, altså 1,3 samtidige samtaler. Ved 4,8 kunder i timen (50-minutters slot) blir det 1,6. **Vi trenger derfor 3 konsultasjonsrom + 1 fleksrom** (hudlege, B2B, gjentak). Romprogrammet med 6 rom i 04 kan krympes med ca. 30 m². Det matcher 03 og 05.

### 2.4 Resultat og kontantstrøm per år (MNOK)

**Base, med notatenes input:**

| Post | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|
| Skann (inkl. pilot) / herav gjentak | 982 / 0 | 5 613 / 442 | 9 060 / 2 681 | 10 284 / 5 015 |
| Omsetning | 3,0 | 20,9 | 35,8 | 41,1 |
| Variable kostnader | −1,9 | −11,3 | −19,0 | −22,2 |
| Markedsføring (lansering + CAC) | −2,8 | −3,2 | −4,1 | −3,5 |
| Lønn klinikk inkl. andre personalkostnader | −7,7 | −19,1 | −20,8 | −22,8 |
| Husleie inkl. mva-effekt | −1,0 | −2,4 | −2,5 | −2,5 |
| Lønn HK | −9,2 | −12,7 | −15,3 | −17,4 |
| Service, compliance og drift (klinikk og HK) | −3,8 | −5,7 | −5,9 | −6,0 |
| **EBITDA** | **−23,4** | **−33,5** | **−31,7** | **−33,4** |
| Capex inkl. mva / bankgaranti | −25,1 / −1,2 | 0 | 0 | 0 |
| **Kumulativ kontantbeholdning (før finansiering)** | **−49,6** | **−83,1** | **−114,8** | **−148,2** |

**Founder-case** (4 490 kr, lab 600, POC 200, lege 25 min, 50-min slot, kapasitet 14 494, lønnsfaktor 0,95, volum −16 % etter elastisiteten i 07):

| Post | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|
| Skann | 986 | 5 658 | 9 132 | 10 366 |
| Omsetning | 3,5 | 24,4 | 41,6 | 48,8 |
| Variable kostnader / markedsføring | −1,4 / −2,8 | −8,7 / −3,2 | −14,7 / −4,1 | −17,2 / −3,5 |
| Lønn klinikk / HK | −7,3 / −9,2 | −17,5 / −12,7 | −18,8 / −15,3 | −20,6 / −17,4 |
| Husleie / annen drift | −1,0 / −3,8 | −2,4 / −5,7 | −2,5 / −5,9 | −2,5 / −6,0 |
| **EBITDA** | **−22,0** | **−25,7** | **−19,6** | **−18,5** |
| **Kumulativ kontantbeholdning** | **−48,3** | **−74,0** | **−93,6** | **−112,1** |

Avskrivninger er utelatt: ombygging over 7 år ≈ 2,4 MNOK i året, og utstyr og app over 5 år ≈ 1,7 MNOK. Det kommer ingen skatt i perioden (fremførbart underskudd). Forhåndsbetalt medlemskap kan forbedre kontantbeholdningen med ca. 30 MNOK innen 2030, men det er en forpliktelse og er ikke tatt med i basen.

### 2.5 Månedsutdrag (MNOK)

| Måned | Skann (base) | Omsetning (base) | EBITDA base | Kum. kontant base | EBITDA founder | Kum. kontant founder |
|---|---|---|---|---|---|---|
| Okt. 2027 (pilot) | 400 | 1,0 | −3,1 | −43,6 | −2,9 | −43,3 |
| Nov. 2027 (åpning) | 285 | 1,0 | −3,0 | −46,6 | −2,5 | −45,8 |
| Mar. 2028 | 389 | 1,3 | −3,0 | −58,6 | −2,4 | −55,4 |
| Jun. 2028 | 445 | 1,7 | −2,8 | −67,2 | −2,2 | −62,3 |
| Jul. 2028 | 329 | 1,3 | −2,9 | −70,2 | −2,5 | −64,8 |
| Okt. 2028 | 571 | 2,1 | −2,6 | −78,2 | −1,8 | −70,9 |
| Des. 2028 | 665 | 2,6 | −2,5 | −83,1 | −1,6 | −74,0 |
| Jun. 2029 | 744 | 2,9 | −2,6 | −99,0 | −1,7 | −84,1 |
| Nov. 2029 | 904 | 3,5 | −2,5 | −112,2 | −1,3 | −92,2 |
| Okt. 2030 | 904 | 3,6 | −2,7 | −142,8 | −1,4 | −109,3 |

I founder-case er klinikk-EBITDA før HK positiv fra **okt. 2029**. I base blir den aldri positiv.

### 2.6 Break-even og kapitalbehov

| Nøkkeltall | Base | Founder-case | Måldesign* |
|---|---|---|---|
| Bidrag per skann etter variabel kost og CAC (2030) | 1 499 kr | 2 713 kr | 2 890 kr |
| Break-even for klinikken, før HK | Ikke mulig innen kapasiteten (krever ca. 1 630 i mnd.) | **9 700 i året ≈ 810 i mnd.** (67 % av 14 494) | 8 000 i året ≈ 670 i mnd. |
| Klinikk-EBITDA 2030 | −13,9 MNOK | +1,0 MNOK (10 366 skann), +3,2 MNOK ved 12 000 | +7,8 ved 12 000, +10,5 ved 13 700 |
| Kontantbehov fram til åpning (31.10.2027) | 43,6 MNOK | 43,3 MNOK | – |
| Kumulativt behov til sep. 2028 (Series A) / des. 2028 | 75,6 / 83,1 | 69,0 / 74,0 | – |
| Laveste kontantpunkt | Ikke nådd innen des. 2030 (−148) | Ikke nådd (−112) | – |
| Modne klinikker som trengs for å bære HK (≈ 19,5 MNOK) | – | 3–4 (ved 5,8 MNOK per klinikk ved kapasitet) | 2–3 |

*Måldesign: 20 min legetid, 45-minutters slot (1,33 kunder per rom-time og 16 104 i kapasitet), lab 500, POC 150, lønnsfaktor 0,90. Med listepris 4 990 kr blir klinikk-EBITDA 15 MNOK (25 %) ved 11 000 skann, og break-even ligger på 6 400 skann.

### 2.7 Sensitivitet (klinikk-EBITDA 2030 og kumulativ kontant per des. 2030, MNOK)

| Variabel | Verdi | Base: klinikk-EBITDA | Base: kum. kontant | Founder-case: klinikk-EBITDA ved 12 000 skann |
|---|---|---|---|---|
| Listepris | 3 490 (+15 % volum) | −21,6 | −164,6 | −13,4 |
| | **3 990** | **−13,9** | **−148,2** | −5,5 |
| | 4 490 (−16 % volum) | −8,4 | −137,1 | **+3,2** |
| Labpanel | 500 | −9,4 | −137,2 | +4,5 |
| | 900 | −13,9 | −148,2 | −0,8 |
| | 1 500 | −20,6 | −164,8 | −8,6 |
| Legeminutter | 25 / 30 / 35 | −12,6 / −13,9 / −15,2 | −145,1 / −148,2 / −151,4 | +3,2 (25) / +1,6 (30) / ≈ 0 (35) |
| Utnyttelse ved moden drift (av teoretisk kapasitet) | 50 / 60 / 70 / 80 / 90 % | −17,5 / −15,8 / −14,6 / −14,0 / −14,0 | −152,5 til −148,3 | −5,5 / −2,0 / +0,8 / +2,7 / +4,5 |
| CAC | 300 / 600 / 1 500 | −12,1 / −13,9 / −19,0 | −142,9 / −148,2 / −164,3 | +5,2 / +3,2 / −2,8 |
| Utstyr | Kjøp / leasing (60 mnd., 7,5 %) | Kontant des. 2027: −49,6 / −42,7. EBITDA 2030: −33,4 / −35,2 | −148,2 / −146,6 | Leasing frigjør 7 MNOK i 2027 og koster ca. 1,5 MNOK mer over 5 år |
| Åpning | sep. 2027 / **nov. 2027** / jan. 2028 | −13,8 / −13,9 / −14,0 | −146,2 / −148,2 / −150,1 | – |
| HK-modell | Én klinikk / utrulling (06 §10.3) | Uendret | −148,2 / −161,8 | – |

**Tolkning:** Pris og lab er de største spakene. Én krone i pris eller lab påvirker resultatet med én krone per skann. Utnyttelse betyr lite så lenge legen bruker 30 min, sykepleieren 38 min og prisen er 3 990 kr. Grunnen er at hver ekstra skann over minstebemanningen koster ca. 1 100–1 350 kr i lønn. Leasing bør brukes, fordi det demper toppen av kapitalbehovet i 2027.

### 2.8 Tall som må rettes i notatene

| Notat | Står i dag | Korrigert | Grunnlag |
|---|---|---|---|
| 01 §8 | 12 000 skann, 1 050 kr i bidrag (28 %) | 12 000 skann = 99 % av kapasiteten. Klinikk-EBITDA er −13,9 MNOK (base) eller +1 til +3 MNOK (founder) | Denne modellen |
| 01 §8 | Lege 1,6 MNOK fullt lastet | 1,85 MNOK (medisinsk direktør 2,24) | 06 §5.1 |
| 01 §8 | Hyllevare 10–15 MNOK | 7,4 MNOK inkl. mva + app 1,25 | 05 × 4 rom |
| 01 §8 | Husleie 5 000 kr/m² for 450 m² | 4 325 kr/m² for 500 m² + 7,5 % = 2,33 MNOK | 03 §9 |
| 01 §11.1 | Laboratorium på stedet, svar i samme besøk | POC (HbA1c, lipider) + eksternt panel med svar innen 24–48 t | Kap. 3 |
| 01 §11.2 | Kapasitet 12 000–16 000 | 12 078 ved 60-minutters slot, 14 494 ved 50-minutters (testes i pilot) | 06 §2 |
| 01 §11.5 | 15 000 på ventelisten fyller år 1 med 60 % | Krever minst 10 % konvertering og gir bare 60 % i måned 6 sammen med B2B og betalt markedsføring | Kap. 5.5 |
| 01 §11.3 | 3 990 / 3 490 | 4 490 / 3 790, med forbehold om testen av betalingsvilje | 2.7, kap. 5 |
| 01 §11.5 (melanom) | 2 682 (2024), 3 250, 297 dødsfall | 2 686 (2024, revidert 14.4.2026) og 3 097 (2025), invasivt C43. Dødsfall ca. 330 (se kap. 6) | [17][18] |
| 07 §§ 7.1/7.3 | Variabel kost ca. 1 000 kr, DB 2 990 kr | 1 902 kr. DB ved 3 990 kr er 2 088 kr | 2.2 |
| 07 §7.3 | «3 990 er best i alle tre scenarier» | DB-indeks: 2 990 → 68, 3 490 → 87, **3 990 → 100, 4 490 → 104**, 4 990 → 96. Etter marginal lønn (ca. 1 100 kr per skann) gir 4 490 kr 27 % høyere bidrag. Konklusjonen snus | 2.2 |
| 07 §7.4 | Realisert snitt 3 620 + 200 | Base: ca. 3 720 kr per skann inkl. andre tjenester i 2028 (med grunnleggerpris). Founder-case: ca. 4 040 + 200 | Modellen |
| 07 §8.2 | Mål ≥ 60 % forhåndsbetalt (Neko 75 %) | Planlegg med 45 % faktisk gjentak. Forhåndsbetaling er et KPI, ikke et inntektsgrunnlag | 01 §9 |
| 07 §4.1 | 300 dødsfall, «GLOBOCAN 2024», «høyest av 13 europeiske land» | Ca. 330 (FHI). GLOBOCAN 2022 er siste utgave. Teksten må si «i vårt utvalg av 13 land» eller strykes | [18][21] |
| 07 §6 | Oura: 5,5 mill. ringer, 5,7 mill. betalende | Medlemstallet er ikke konsistent med ringtallet og må strykes | Internt |
| 12 §5.1 | Capex for flaggskip 23–37 MNOK med hurtiglab og designsystem | 2027: ombygging 16,5 + utstyr 7,4 + app 1,25 = **25,1 MNOK inkl. mva**, pluss garanti 1,2. Hurtiglab og designsystem tas ut | 2.1 |
| 12 §5.2 | Variabel kost 1 000, faste kostnader 20–22, EBITDA 11–12 MNOK, break-even 7 000–7 300, tilbakebetaling 42–50 mnd. | Variabel kost 1 902. Faste kostnader 2030: klinikk 29,2 MNOK og HK 19,5. EBITDA og break-even som i 2.6. Ingen tilbakebetaling innen modellperioden (des. 2030) | 2.4–2.6 |
| 12 §5.2 | 11 000 = 69 % av 16 000 | 11 000 = 91 % av 12 078 | 06 §2 |
| 12 §6.2 | HK 32 MNOK i 2027, omsetning 5 MNOK | HK 10,6 MNOK (9,2 lønn + 1,4 drift) i 2027. Omsetning 3,0–3,5 MNOK. Tallet på 32 MNOK må spesifiseres eller strykes | 2.4 |
| 12 §6.1 | Seed 65 + 15 MNOK | Ca. 90 MNOK i samlet kapasitet (se kap. 8) | 2.6 |
| 12 §4.4 | Hurtiglab blir mer attraktivt pga. forslag om refusjon fra 1.5.2026 | Forslaget ble trukket 27.3.2026. Screening gir uansett ikke rett til refusjon (FOR-959 § 1) | Kap. 3 |
| 05 §§ 5/7 | 3 rom. App 4,5 MNOK i capex. Unilabs «trolig ikke aktuelt» | 4 rom. Appen dekkes av HK-lønn. Unilabs er bekreftet uten laboratoriemedisin | 2.1, [7] |
| 06 §10.4 | Åpning 1.9.2027, 8,5 MNOK i lønn før åpning | Åpning 1.11.2027 og 12,1 MNOK før åpning (jan.–okt.) | 2.1 |
| 02 §2.10 | Ikke-fradragsberettiget mva ca. 2,75 MNOK | 5,5 MNOK i 2027, pluss ca. 1,7–2,0 MNOK i året i drift | Kap. 4 |

---

## 3. Gap 2: Blodpanel – pris, leverandør og om vi skal ha eget laboratorium

### 3.1 Objektivt prisanker: Helfos refusjonssatser per analyse (kodeverk 23.11.2026)

Helfo publiserer refusjonen per NLK-kode for private laboratorier [4]. Kategoriene MB1–MB10 tilsvarer 4,68–121,79 kr per analyse. Vårt foreslåtte panel består av 33 resultater:

| Gruppe | Markører (refusjon per analyse) | Sum |
|---|---|---|
| Lipider | Kolesterol, LDL og HDL (8,65 hver), triglyserid (6,33), ApoB (15,45), Lp(a) (21,10) | 68,83 |
| Glukose | HbA1c (21,10), glukose (4,68) | 25,78 |
| Nyre og elektrolytter | Kreatinin med beregnet eGFR, natrium, kalium, kalsium og urat (4,68 hver) | 23,40 |
| Lever | ALAT, ASAT, GT, ALP og bilirubin (4,68 hver), albumin (8,65) | 32,05 |
| Jern | Ferritin (15,45), jern (4,68), transferrin (21,10) | 41,23 |
| Thyreoidea | TSH (21,10), T4 (21,10) | 42,20 |
| Vitaminer | 25-OH vitamin D, B12 og folat (21,10 hver) | 63,30 |
| Inflammasjon | CRP (8,65) | 8,65 |
| Blodstatus | Hb, leukocytter, trombocytter og erytrocytter (8,65 hver), maskinell differensialtelling (31,95) | 66,55 |
| **Sum, 33 resultater** | | **≈ 372 kr** |

Pasientens egenandel for prøvetaking (takst 701a) er 64 kr [2]. **Tolkning (estimat):** Statens takst er ikke en markedspris. Et laboratorium som selger dette uten refusjon, må dekke kostnad og margin. Vi regner med at en forhandlet pris for 8 000–12 000 paneler i året ender på **450–700 kr**. Modellen bruker 900 kr i base og 600 kr i founder-case. Aminos forbrukerpris på 1 499–2 499 kr for ca. 30 markører, inkludert legeanalyse og app (07 §2.3), er forenlig med et slikt nivå.

### 3.2 Utløser rekvisisjonen vår refusjon?

- **FOR-2003-06-27-959 § 1:** «Det er et vilkår for stønad at lege er søkt for sykdom eller mistanke om sykdom» [2]. Forskriften ble sist endret ved FOR-2026-07-03-1510.
- **Helfo 2026:** Kun **medisinsk nødvendige analyser** kan kreves refundert. NLK-koden må samsvare med rekvisisjonen [3]. Rekvirenten må være lege, tannlege eller jordmor. Det stilles ikke krav om at rekvirenten har driftsavtale.
- **Konklusjon:** HOD lot refusjonen for helprivate rekvirenter bestå 27.3.2026 [8]. Den gjelder likevel bare når vilkårene i § 1 er oppfylt. En screeningpakke for symptomfrie kunder oppfyller dem normalt ikke. **Vi skal ikke la laboratoriet kreve refusjon for pakkeanalysene.** Det er heller ingen regel som hindrer at laboratoriet fakturerer klinikken direkte. Fürst selger allerede analyser som «ikke betales av det offentlige» (oppdragsanalyser) [5]. Kunden betaler oss, vi betaler laboratoriet, og kunden betaler ingen egenandel. Kontrollprøver ved klinisk mistanke etter et funn kan i prinsippet gi rett til refusjon. Vi anbefaler likevel at alt inngår i pakkeprisen, både av omdømmehensyn (jf. «Blodpris» [28]) og for å slippe det administrative skillet.

### 3.3 Leverandører og svartid

| Leverandør | Status per 12.12.2026 | Pris per panel | Svartid | Kilde |
|---|---|---|---|---|
| **Fürst Medisinsk Laboratorium** (Alnabru, Oslo) | Selger oppdragsanalyser via søknadsskjema (post@furst.no, 22 90 95 00). Nevner bedriftshelsetjeneste, legemiddelindustri og forskning, men ikke private klinikker eksplisitt. Prisene øker 3,6 % fra 1.1.2027 | Ikke publisert. 450–700 (estimat) | 1–2 døgn med henteservice (05) | [5][6] |
| Sykehuslaboratoriene (OUS, Ahus, Diakonhjemmet, Lovisenberg) | Analyserer for eksterne rekvirenter. Fakturering uten refusjon må avtales særskilt | Ikke publisert. 450–800 (estimat) | Samme dag til 1 døgn (estimat) | – |
| **Unilabs Norge** | Tilbyr radiologi, mammografi og miljølab, **ikke laboratoriemedisin** | Ikke aktuelt | – | [7] |
| Synlab Norge | Vi fant ingen norsk enhet for klinisk lab (søk var ikke mulig) | – | – | uverifisert |
| Svenske laboratorier (Unilabs eller Synlab Sverige) | Mulig med 24-timers transport | 500–900 + frakt (estimat) | 2–3 døgn | – |
| POC: Abbott Afinion 2 (2 stk.) | HbA1c, lipider og CRP på 3–8 min | Kassett 90–180 kr eks. mva (estimat i 05), pluss 25 % mva | Under besøket | 05 §3.7 |

**Kassettpriser fra Abbott-distributøren har vi ikke fått.** Det er det viktigste tallet å be om, sammen med en skriftlig pris fra Fürst (se 8.3).

### 3.4 FOR-1276: når krever eget lab godkjenning?

- **§ 2:** Forskriften gjelder ikke når laboratorievirksomheten er «en lite vesentlig del» av de samlede tjenestene *og* den ikke bygger på henvisning fra en annen lege [1]. Det andre vilkåret oppfyller vi, fordi vi rekvirerer selv.
- **§ 3:** Laboratorievirksomhet er definert som arbeid som krever spesialistkompetanse i laboratoriefaget. POC som drives av sykepleier eller bioingeniør under Noklus-kontroll, krever det ikke. Dette er samme modell som legekontorlaboratoriene bruker.
- **§§ 5–6:** Ved godkjenningsplikt må en legespesialist i faget være ansatt, og Helsedirektoratet må godkjenne virksomheten **før** den starter.
- **Vurdering:** To Afinion-apparater for HbA1c og lipider faller trolig utenfor forskriften. En klinisk-kjemisk analysator og en hematologianalysator for 30–50 markører, markedsført som en kjernedel av produktet, gjør laboratoriet vesentlig. Da kreves godkjenning og spesialist i medisinsk biokjemi (0,2–0,5 FTE, estimat 0,5–1,0 MNOK i året), 1–2 bioingeniører til, ekstern kvalitetskontroll og trolig ISO 15189. Det gir 6–12 måneders forsinkelse (estimat). **Det lønner seg ikke for én klinikk.**

### 3.5 Utkast til avklaringsbrev til Helsedirektoratet

> *Til Helsedirektoratet, avd. for spesialisthelsetjenester. Spørsmål om forskrift om medisinsk laboratorie- og røntgenvirksomhet (FOR-2000-12-01-1276) § 2.*
> [Selskap AS] etablerer en legeledet klinikk for forebyggende helseundersøkelser i Oslo med planlagt åpning høsten 2027. Hver undersøkelse varer ca. 60 minutter og består av hudkartlegging, EKG, blodtrykk/ABI, kroppssammensetning, øyeundersøkelse og en 20-minutters samtale med lege. Venøse prøver sendes til et akkreditert eksternt laboratorium. I klinikken vil sykepleier eller bioingeniør bare analysere HbA1c og lipidstatus på to CE-merkede pasientnære instrumenter (Afinion 2), under ekstern kvalitetskontroll i Noklus. Rekvisisjonene kommer fra våre egne leger, ikke fra andre leger. Vi ber om direktoratets vurdering av om (1) denne pasientnære analyseringen er en «lite vesentlig del» av tjenestene etter § 2, slik at virksomheten ikke krever godkjenning etter § 6, og (2) hvilke kriterier direktoratet vil legge vekt på dersom vi senere vurderer å utvide til flere analyser på stedet. Vi legger ved beskrivelse av tjenesten, instrumentliste og kvalitetsrutiner. Kontakt: [medisinsk direktør].

### 3.6 Anbefaling om laboratorium

Vi velger **POC for HbA1c og lipider, pluss eksternt panel med 30–33 markører fra Fürst og svar i appen innen 24–48 timer.** Sykehuslaboratoriene brukes som andre leverandør. Vi lover ikke «alle svar samme dag». Brevet til direktoratet sendes i jan. 2027. Eget laboratorium vurderer vi først når vi har 3 klinikker eller flere i Oslo-området.

---

## 4. Gap 3: Bindende mva-posisjon

### 4.1 Rettskilder vi har lest

- **Merverdiavgiftshåndboken (gjeldende utgave er merket 2025), M-3-2.2:** Unntaket omfatter helsetjenester i og utenfor institusjon, og «[d]et samme gjelder allmenne helseundersøkelser samt mammografi». Også «visse former for forebyggende … tjenester» kan omfattes. Kosmetisk behandling som ikke er medisinsk begrunnet, har vært avgiftspliktig siden 1.1.2021. Kurs og opphold «rettet mot befolkningen generelt», som SPA, er ikke omfattet. Figurforming med treningssimulator ble ansett som avgiftspliktig kosmetisk pleie (F 22.5.2003). Borgarting lagmannsrett godtok i Ellipse Klinikken (2009) at en klinikk som kombinerte medisinske og kosmetiske behandlinger, falt inn under unntaket [9].
- **EU-praksis (veiledende i Norge, ikke bindende):** C-307/01 *d'Ambrumenil* avgrenser unntaket til tjenester med hovedformål å beskytte helsen, inkludert forebyggende undersøkelser [14]. Vi fikk ikke hentet svensk HFD 2016 ref. 82 eller dansk SKM2011.48.SR og SKM2008.490.SR i denne runden. Vi har heller ikke funnet norske BFU-er om helsesjekk eller kroppsskanning (søk var ikke mulig).

### 4.2 Grensetilfeller

| Ytelse | Vår vurdering | Risiko |
|---|---|---|
| Kroppsmåling med legesamtale (én pris) | Unntatt, som «allmenne helseundersøkelser» med lege og medisinsk formål | Lav |
| Kroppssammensetning og 3D-hudbilder som del av pakken | Unntatt som del av én sammensatt helseytelse | Lav–middels. Får ikke selges alene eller med estetisk språk |
| Medlemskap (forhåndsbetalt neste måling og oppfølging) | Unntatt, fordi det er forskuddsbetaling for en unntatt tjeneste | Middels. Tas med i BFU |
| App inkludert i pakken | Unntatt som naturlig ledd (§ 3-2 fjerde ledd) | Middels |
| Frittstående app-abonnement eller produkter | Avgiftspliktig | Høy. Holdes adskilt |
| B2B-salg til arbeidsgiver | Unntatt, fordi tjenesten er individuell helsehjelp uansett hvem som betaler | Middels. Tas med i BFU |
| Gavekort | Mva-behandling følger ytelsen ved innløsning, altså unntatt | Lav |
| «Hudanalyse» uten medisinsk indikasjon | Avgiftspliktig (§ 3-2 annet ledd) | Selges ikke |

### 4.3 Tre scenarier (founder-case)

| Scenario | Ikke-fradragsberettiget mva / capex 2027 | EBITDA 2030 | Klinikk-EBITDA 2030 | Kum. kontant des. 2030 |
|---|---|---|---|---|
| **A. Fullt unntatt (base)** | 5,5 MNOK: ombygging 3,48, utstyr 1,48, app 0,25, juridisk 0,30. Capex 25,1 | −18,5 | +1,0 | −112,1 |
| B. Blandet: 5 % avgiftspliktig omsetning, forholdsmessig fradrag (§ 8-2) | Fradrag ca. 0,25 MNOK. Capex 24,9 | −18,9 | +0,6 | −112,8 |
| C. Fullt avgiftspliktig, pris inkl. mva uendret | Fullt fradrag. Capex 19,9 | −25,8 | −6,6 | −122,7 |
| C2. Avgiftspliktig, pris +25 % og volum −20 % | Capex 19,9 | −16,0 | +3,2 | −102,2 |

Løpende ikke-fradragsberettiget mva i scenario A er ca. 1,7–2,0 MNOK i året. Det fordeler seg på mva på variable innkjøp (ca. 112–145 kr per skann), servicekontrakter og snudd avregning (ca. 0,33 MNOK) og utleiers påslag (ca. 0,16 MNOK). **Scenario B gir nesten ingen gevinst.** Avgiftspliktige tilleggstjenester bør derfor ikke bygges for fradragets skyld.

### 4.4 Mva- og justeringsklausuler i leiekontrakten

Når leietaker driver unntatt virksomhet, kan utleier ikke ta arealet inn i den frivillige registreringen (mval. § 2-3). Utleier mister da fradrag for driftskostnader og investeringer i arealet. Ved bruksendring kan utleier også få justeringsplikt for kapitalvarer (mval. kap. 9; justeringsperioden for fast eiendom er 10 år) [10]. Meglerstandarden lar leietaker dekke «merverdiavgift på Felleskostnadene som ikke er fradragsberettiget for Utleier» (03 [26]).

| Element | Typisk kostnad (estimat) | Vårt krav |
|---|---|---|
| Mva på felleskostnader | 25 % av andelen med mva (ca. 70 %) ≈ 92 kr/m², dvs. ca. 46 000 kr i året | Akseptere |
| Utleiers tapte fradrag på egen drift | 2–4 % av leien | Tak på 5 % av årsleien |
| TI og utleiers oppgradering i vårt areal | Utleier får ikke mva-fradrag, så TI blir 25 % dyrere for utleier | Forhandle TI netto, uten mva-påslag |
| Justering for tidligere investeringer | Rehabiliteringen av Bogstadveien 54 fra ca. 2015–16 er trolig ferdig justert innen 2026 | Krav kun for investeringer gjort etter at kontrakten er signert, med beløpstak. Dokumentasjon fra utleier |

### 4.5 Utkast til anmodning om bindende forhåndsuttalelse

Hjemmel: skatteforvaltningsloven kap. 6, jf. forskriften §§ 6-1-4, 6-1-6 og 6-3-1. Anmodningen må være skriftlig og gjelde en **planlagt** disposisjon. Den må beskrive faktum og rettsspørsmål og vedlegge gebyr. **Gebyret er 8 rettsgebyr for små foretak, altså 10 760 kr** (R = 1 345 kr fra 1.1.2026), eller 15 R = 20 175 kr [11][12]. Skattedirektoratet bør normalt svare innen 3 måneder etter at anmodningen er fullstendig [11].

> *Spørsmål:* (1) Er en legeledet forebyggende helseundersøkelse til fast pris én unntatt helsetjeneste etter mval. § 3-2 første ledd? Undersøkelsen omfatter helkropps hudavbildning med dermatoskopi, EKG, blodtrykk/ABI/PWV, kroppssammensetning, øyetrykk og fundus, blodprøver og legesamtale. (2) Er et årlig forhåndsbetalt medlemskap med ny undersøkelse og legeinitiert oppfølging unntatt? (3) Er app-tilgang som bare gis til kunder, og som viser legegodkjente resultater, et naturlig ledd etter § 3-2 fjerde ledd? (4) Er salg av samme undersøkelse til arbeidsgivere for ansatte unntatt? (5) Hvordan behandles gavekort? *Faktum:* tjenestebeskrivelse, protokoller, autorisasjon for personell, prisliste og utkast til vilkår. *Planlagt tidspunkt:* åpning 1.11.2027.

Anmodningen sendes i **feb. 2027**. Kostnaden er gebyret pluss 30 000–80 000 kr til rådgiver (estimat).

---

## 5. Gap 4: Go-to-market – betalingsvilje, lanseringsbudsjett og CAC

### 5.1 Regnskapsdata (Brreg, regnskapsregisteret)

| Selskap (org.nr.) | Periode | Driftsinntekter | Lønn | Driftsresultat |
|---|---|---|---|---|
| Dr.Dropin AS, konsern (919149795) | 2025 / 2024 / 2023 | 435,3 / 310,7 / 212,9 | 211,1 / 222,1 / 203,9 | −29,0 / −92,9 / −157,5 |
| Amino AS (931858068) | 2025 / 2024 | 1,97 / 0,31 | 2,09 / 1,43 | −3,18 / −3,11 |
| Volvat Medisinske Senter AS (953164701) | 1.7.2024–30.6.2025 | 1 251,2 | 847,5 | −56,5 |
| Aleris Helse AS (943545634) | 2025 | 1 852,1 | 424,9 | +253,8 |

API-et skiller ikke ut markedsføringskostnader, så CAC kan ikke regnes ut av disse tallene. Til det trengs noteopplysninger fra de fullstendige årsregnskapene, som kan bestilles hos Brreg. Kry Norge fant vi ikke i Enhetsregisteret. **Det viktigste signalet er at Amino hadde ca. 2 MNOK i omsetning i 2025.** Det tilsvarer grovt 800–1 300 betalende kunder (egen beregning). Selvbetalte blodprøver er altså et lite marked i Norge, og venteliste-ambisjonen må testes, ikke antas. Neko-data (01 §9) viser at ventelisten ikke har vært flaskehalsen for Neko: 22 000 på venteliste og 2 707 skannet i Sverige første år, begrenset av kapasitet. Det sier lite om oss uten «Ek-effekten».

### 5.2 Mediepriser og trakt (estimat, ikke verifisert i denne kjøringen)

| Kanal | Antatt nivå i Norge 2026 | Kostnad per booking (trakt) |
|---|---|---|
| Meta/Instagram | CPM 70–140 kr, CTR 0,7–1,2 % | 10 kr per klikk × 15 % påmelding = ca. 67 kr per påmeldt. Med 8 % booking blir det **ca. 830 kr** |
| Google Søk | CPC 8–30 kr på kategoriord | Med 3 % booking: 250–1 000 kr |
| TikTok | CPM 40–90 kr | Usikker konvertering |
| LinkedIn (B2B) | CPM 250–450 kr | Måles per avtale, ikke per skann |
| Verving og PR | Belønning er prioritet, ikke penger | 0–100 kr |

Tallene skal verifiseres gratis i jan. 2027 med Meta Ads Managers rekkeviddeprognose og Google Keyword Planner. **CAC på 600 kr er bare realistisk hvis minst halvparten av nye kunder kommer via verving, PR, B2B og forsikring.**

### 5.3 Studie av betalingsvilje og depositum-test

- **Spesifikasjon:** Webpanel med n ≈ 1 000 i Oslo og Akershus, 30–65 år, med kvoter på kjønn, alder, utdanning og inntekt. Helsepersonell screenes ut. Konseptet beskrives i ca. 12 minutter. Studien kombinerer Van Westendorp (4 spørsmål) med Gabor-Granger på 3 490 / 3 990 / 4 490 / 4 990 / 5 490 kr, pluss spørsmål om medlemskap og B2B.
- **Byråer som forespørres:** Norstat, YouGov, Opinion, Respons Analyse og Ipsos. Vi har ikke fått tilbud. Estimert pris er 120 000–250 000 kr, dvs. 80–200 kr per gjennomført intervju pluss oppsett og analyse.
- **Depositum-test:** Landingsside med tre tilfeldige prisarmer. Kunden betaler 500 kr i depositum via Stripe eller Vipps, og beløpet refunderes fullt. Det trengs 1 500–3 000 besøk per arm og 60 000–100 000 kr i annonser. Hver kunde skal få nøyaktig den prisen som ble vist. Testen må ikke presenteres som et tidsbegrenset tilbud (markedsføringsloven § 7).
- **Beslutningsregel:** Vi velger 4 490 kr hvis konverteringen der er minst 80 % av konverteringen ved 3 990 kr. Da er DB × volum høyere (2.8).

### 5.4 Budsjett for forhåndslansering og lansering, jan.–des. 2027 (MNOK inkl. mva)

| Post | Lav | Mid | Høy |
|---|---|---|---|
| PR-byrå og lansering (fagpressemøte med medisinsk direktør) | 0,30 | 0,55 | 1,00 |
| Innhold og kreativ produksjon (film, foto, tekst) | 0,25 | 0,45 | 0,80 |
| Betalt sosial (Meta, TikTok) for ventelisten | 0,40 | 0,80 | 1,50 |
| Søk (Google) | 0,10 | 0,25 | 0,40 |
| LinkedIn og B2B-arrangementer (HR-frokoster, næringsforeninger) | 0,15 | 0,30 | 0,55 |
| Verveprogram (drift, gaver) | 0,05 | 0,10 | 0,20 |
| Betalingsvilje-studie og depositum-test | 0,13 | 0,22 | 0,35 |
| Juridisk og medisinsk forhåndsgodkjenning av markedsføring | 0,04 | 0,08 | 0,10 |
| Verktøy for venteliste, CRM og analyse | 0,03 | 0,05 | 0,10 |
| **Sum** | **1,45** | **2,80** | **5,00** |

Fra 2028 budsjetteres CAC på 600 kr per ny kunde. Samlet gir det **ca. 970 kr i blandet CAC** for de første ca. 6 200 kundene, fram til des. 2028.

### 5.5 Hva som trengs for 60 % utnyttelse i måned 6 (april 2028)

Kapasiteten er 1 006 skann i måneden, så 60 % er 604 skann i måned 6. Med lineær opptrapping fra 30 % blir det ca. 2 700 nye kunder i måned 1–6. Basen gir bare 395 skann i måned 6, altså 39 %. Vi antar at B2B gir 15 % (ca. 405) og verving 10 % (ca. 270). Da gjenstår ca. 2 025 kunder. Hvis ventelisten skal dekke 75 % av dem (ca. 1 520), trengs:

| Konvertering fra venteliste til booking innen 6 mnd. | 5 % | 10 % | 15 % | 20 % |
|---|---|---|---|---|
| Nødvendig venteliste | 30 400 | **15 200** | 10 100 | 7 600 |
| Rest via betalt markedsføring (ca. 505 kunder à 830 kr) | 0,42 MNOK | 0,42 | 0,42 | 0,42 |

Personer som har betalt depositum, konverterer trolig 50–60 % (estimat). Målet kan derfor også uttrykkes som **2 500–3 000 depositum**.

### 5.6 Sjekkliste for lovlig markedsføring

1. **Hpl. § 13:** Markedsføringen skal være forsvarlig, nøktern og saklig [25]. Vi bruker ikke fryktappeller og lover ikke flere leveår. Medisinsk direktør godkjenner alt innhold skriftlig.
2. **Markedsføringsloven §§ 6–7:** Ingen villedende påstander om hva vi oppdager. Vi skriver tydelig hva vi *ikke* måler (ingen MR, CT eller ultralyd; jf. Austad-saken [27]). Vi bruker ikke før/nå-priser uten reell førpris.
3. **Tall:** Bare Kreftregisteret, med år og definisjon. For eksempel: «3 097 nye tilfeller av føflekkreft i 2025 (invasiv)».
4. **Markedsføringsloven § 15:** Samtykke før e-post og SMS til ventelisten. Påmeldingsskjemaet spør ikke om helseopplysninger.
5. **Angrerettloven:** § 2 har ikke noe unntak for helsetjenester, så 14 dagers angrerett gjelder. Ved time innen 14 dager kreves uttrykkelig samtykke etter § 22 c [15]. Vilkårene for medlemskap, gavekort og gebyr ved uteblivelse skrives ut fra dette.
6. **Legeforeningens etiske regler:** Gjelder legene våre. Kritikken mot Amino (07) brukes som negativ mal.
7. **Påstander fra leverandører:** Vi siterer ikke leverandørtall (for eksempel DERM: 98 % sensitivitet) uten uavhengig, fagfellevurdert validering.

---

## 6. Avklaring av motstridende tall

| Tema | Riktig tall eller beslutning | Grunnlag |
|---|---|---|
| Variabel kost per skann | **1 902 kr** (base), 1 439 kr (founder) | 2.2 |
| Kapasitet | **12 078** (60-minutters slot). 14 494 ved 50-minutters slot må verifiseres i pilot før vi bruker det | 06 §2, 2.1 |
| Romprogram | 4 suiter, 3 konsultasjonsrom + 1 fleksrom. 05 skaleres til 4 rom (+0,96 MNOK eks. mva) | 2.3 |
| Bemanning | 14,5 FTE i klinikken (17,07 MNOK) og 8 FTE i HK (10,68 MNOK). Lege 1,85 MNOK | 06 §10.2 |
| Pris | Én prisliste. Founder-case: 4 490 / 3 790 / grunnleggerpris 3 690, endelig etter test av betalingsvilje | 2.7, 5.3 |
| Lab-modell | POC + eksternt panel. Hurtiglab og løfte om samme besøk tas ut | 3.4–3.6 |
| Lab-leverandører | Fürst og sykehuslaboratoriene. Unilabs har ingen laboratoriemedisin i Norge | [5][7] |
| Capex | **25,1 MNOK inkl. mva** + 1,2 MNOK garanti. 04 og 05 er eneste kilder | 2.1 |
| Åpning | P50 1.11.2027 (signering 15.2.2027), P80 jan. 2028 | 04 §10 |
| Seed-milepæl | Ventelisten åpner jan. 2027. Seed-kriterier: LOI på lokalet, navngitt medisinsk direktør og ≥ 4 000 på ventelisten etter 8 uker. Lukkes i to transjer | Kap. 8 |
| Merkenavn | **Krino** låses etter varemerkesøk i klasse 44, 9 og 42. Signaturveggen i 04 tegnes på nytt | 11 §8 |
| Legetid | 25 min (20 samtale + 5 forberedelse og oppfølging). Kundeløftet er «20 minutter med lege» | 06 §9.3 |
| Neko og ultralyd | Uavklart. Nekos side svarte HTTP 429. FDA-summarene viser laser-Doppler, ikke ultralyd («Echo-2»). Vår versjon 1 har ingen ultralyd uansett | [22][23] |
| Utrulling utenfor Oslo | Ingen ny by før Oslo-klinikken har ≥ 5 MNOK EBITDA i løpende takt. Oslo 2 kommer før København. København regnes med 25 % mva som base | 2.6 |
| Melanom | **3 097** nye tilfeller i 2025 (1 573 menn, 1 524 kvinner). 2024: 2 686 (revidert). C43 er invasivt; in situ (D03) er ikke inkludert. Dødsfall: 327 i FHIs nøkkeltall (året er ikke angitt, sjekk tabell 6.1) | [17][18] |
| Lokasjon | Bogstadveien 54 (03), én etasje over gateplan. 04s poster for vindusfasade og folie reduseres. B2B i Vika ligger 6 min unna med T-bane | 03 §10 |

## 7. Tvilsomme påstander: konklusjon

| Påstand (notat) | Konklusjon |
|---|---|
| Break-even 7 000–7 300 og 25–28 % EBITDA (12) | **Feil.** Se 2.6 |
| Variabel kost 1 000 kr, og 3 990 best (07) | **Feil.** 4 490 gir høyest DB |
| 1 050 kr bidrag ved 12 000 skann (01) | **Feil.** 99 % utnyttelse og gamle kostnadstall |
| Hurtiglab blir mer attraktivt pga. refusjonsforslaget (12) | **Utdatert og irrelevant** (FOR-959 § 1) |
| Unilabs har ikke laboratoriemedisin i Norge (05) | **Bekreftet** på unilabs.no 12.12.2026 |
| «GLOBOCAN 2024» (07, 10) | **Feil etikett.** GLOBOCAN 2022 er siste utgave |
| 2 682 (2024) mot 3 097 (2025) (01/07) | **Begge stemmer** (Kreftregisteret, invasivt). Økningen er reell, men 2025-tallet kan revideres |
| Neko: «4D-ultralyd, klasse IIa» (11) | **Uverifisert.** Påvirker ikke vårt design |
| Innleie av leger bare ved vikariat (06) | **Hovedregelen stemmer** (aml. § 14-12 første ledd, jf. § 14-9 annet ledd b–e). Sjette ledd gir hjemmel for egen forskrift om tidsbegrenset innleie av helsepersonell. Advokat må sjekke om den er gitt [16] |
| Angrerettloven har ikke unntak for helsetjenester (02) | **Bekreftet.** § 2 har ikke noe slikt unntak, i motsetning til forbrukerrettighetsdirektivet art. 3(3)(b) |
| CAC 600 kr, venteliste 15 000, 8–15 % kjøper (07) | **Udokumentert.** Erstattes av kap. 5 og testes |
| 75 % forhåndsbetaling gir ≥ 60 % medlemskap (07) | **Overdrevet.** Justert for kohortenes alder har ca. 40–55 % av Neko-medlemmene som har passert 12 måneder, tatt skann nr. 2. Grunnlaget er 9 138 med ≥ 2 skann mot ca. 17 000–23 000 skannet før juli 2025 (egen beregning) |
| ≥ 10 000 på ventelisten i Q1 2027 (12) | **Urealistisk** når ventelisten åpner i Q1–Q3. Endres som i kap. 6 |
| DERM: 98 % sensitivitet, eneste klasse III (05) | **Leverandørtall.** Brukes ikke før vi har uavhengig validering |
| 2,75 MNOK i ikke-fradragsberettiget mva (02) | **For lavt.** Riktig tall er 5,5 MNOK |
| Oura 5,5 mill. ringer og 5,7 mill. betalende (07) | **Inkonsistent.** Strykes |

---

## 8. Anbefaling til founder

1. **Vi går videre, men bare med founder-case som mål og med harde stopp-punkter før leiekontrakten signeres (15.2.2027).** (a) Fürst gir skriftlig pris på ≤ 650 kr for panelet med 33 markører. (b) Testen av betalingsvilje viser at 4 490 kr gir minst 80 % av konverteringen ved 3 990 kr. (c) En tidsstudie i mock-up-suite (jan. 2027) viser at en 50-minutters slot er forsvarlig. (d) Medisinsk direktør godkjenner en 20-minutters samtaleprotokoll. Faller to eller flere punkter, går vi over til et kompaktformat med 3 suiter, kortere åpningstid og pris 4 990 kr.
2. **Prisliste:** Kroppsmåling 4 490 kr, medlemskap 3 790 kr i året, grunnleggerpris 3 690 kr for de 2 000 første og pilot 2 490 kr. B2B: 3 890 / 3 590 / 3 290 kr (gulv). Til finansmodellen bruker vi et realisert snitt på ca. 4 040 kr + 200 kr i andre tjenester i driftsår 2.
3. **Lab:** Fürst som hovedleverandør med fastprisavtale og eksplisitt beskjed om at det ikke skal kreves refusjon. Ett sykehuslaboratorium som reserve. To Afinion-apparater for HbA1c og lipider. Brevet til Helsedirektoratet sendes i jan. 2027.
4. **Mva:** Hele tjenesten bygges som én unntatt helseundersøkelse. Anmodning om bindende forhåndsuttalelse sendes i feb. 2027 (10 760 kr). Ingen frittstående app eller produkter før 2029. Leiekontrakten skal ha tak på mva- og justeringskrav.
5. **Utstyr leases** (5,9 MNOK, 60 måneder). Det frigjør ca. 7 MNOK i 2027. Ombyggingen holdes på 13,9 MNOK eks. mva, og vi forhandler TI netto.
6. **Ventelisten åpner 15.1.2027.** Mål: 4 000 etter 8 uker, 15 000 og 2 500 depositum før åpning. Budsjett 2,8 MNOK (mid) i 2027.
7. **Kapital:** Vi henter ca. **90 MNOK i samlet kapasitet**. Det fordeles på 75 MNOK i egenkapital i to transjer (45 MNOK ved lukking i Q1 2027 og 30 MNOK når kontrakten er signert og Fürst-avtalen er på plass), 7 MNOK i leasing og 8–10 MNOK i lån eller TI. Det dekker 69–76 MNOK fram til Series A i Q3 2028 og 6 måneders buffer.
8. **Series A forutsetter bevis på klinikknivå:** ≥ 2 400 kr i DB per skann, ≥ 650 skann i måneden og NPS ≥ 70. Klinikk nr. 2 (Oslo) er det første som skal finansieres, fordi HK først bæres av 3–4 klinikker.
9. **Alle notater oppdateres** etter tabellene i 2.8 og kap. 6, før noe vises til investorer.

---

## 9. Risikoer og åpne spørsmål

| Risiko eller spørsmål | Konsekvens | Tiltak |
|---|---|---|
| Fürst-prisen ender over 900 kr | Klinikk-EBITDA faller 2–4 MNOK | Pris fra sykehuslaboratorium som forhandlingskort. Trimme panelet til 25 markører |
| 4 490 kr gir mer enn 20 % lavere volum | Founder-case faller bort | Depositum-test før signering. Kompaktformat som plan B |
| 50-minutters slot er ikke faglig forsvarlig | Kapasiteten blir 12 078, og break-even havner over 80 % utnyttelse | Tidsstudie, kompetansemiks (06 §9.3) |
| HK vokser før klinikk 2 er finansiert | Burn over 20 MNOK i året | HK-ansettelser låses til milepæler |
| Tidsbegrenset innleie av helsepersonell (aml. § 14-12 sjette ledd) | Påvirker fleksibiliteten i legekorpset | Advokatavklaring |
| Om Neko bruker ultralyd | Bare omdømme og sammenligning | Hente scan-facts på nytt |
| Mediepriser og priser fra panelbyråer er ikke verifisert | CAC og budsjett kan bomme med ±50 % | Prognoser fra Ads Manager og Keyword Planner, og 3 tilbud på studien i jan. 2027 |
| Kassettpriser for Afinion mangler | ±150 kr per skann | Tilbud fra Abbott-distributøren |
| Dødstall for melanom er ikke bekreftet i tabell 6.1 | Feil tall i markedsføringen | Bruk bare tall for nye tilfeller inntil det er bekreftet |
| Svensk og dansk mva-praksis er ikke lest | Påvirker bare ekspansjonen | Egen gjennomgang før 2029 |

---

## 10. Kilder

1. Lovdata, FOR-2000-12-01-1276 Forskrift om medisinsk laboratorie- og røntgenvirksomhet (sist endret FOR-2015-12-18-1740; hentet 12.12.2026): https://lovdata.no/dokument/SF/forskrift/2000-12-01-1276
2. Lovdata, FOR-2003-06-27-959, § 1 og kap. II (sist endret FOR-2026-07-03-1510; hentet 12.12.2026): https://lovdata.no/dokument/SF/forskrift/2003-06-27-959 og https://lovdata.no/dokument/SF/forskrift/2003-06-27-959/KAPITTEL_1
3. Helfo, regelverk og refusjon for private laboratorier og røntgeninstitutt 2026 (hentet 12.12.2026): https://www.helfo.no/Laboratorium-r%C3%B8ntgeninstitutt/regelverk-og-refusjon-for-private-laboratorium-og-rontgeninstitutt
4. Helfo, laboratoriekodeverk som gir rett til refusjon, private laboratorier, 23.11.2026 (CSV): https://www.helfo.no/Laboratorium-r%C3%B8ntgeninstitutt/regelverk-og-refusjon-for-private-laboratorium-og-rontgeninstitutt/_/attachment/download/463d708b-8261-4b59-8c48-b19ee679fe03:b01926232fc2c6998511533c8efb04c70faed3e0/Laboratoriekodeverk%20som%20gir%20rett%20til%20refusjon%20-%20private%20laboratorier%2023112026.csv
5. Fürst, oppdragsanalyser (hentet 12.12.2026): https://www.furst.no/om-furst/oppdragsanalyser
6. Fürst, prisregulering 2027 (via notat 05): https://www.furst.no/om-furst/nyhetsarkiv/prisregulering-i-samsvar-med-konsumprisindeksen-2027
7. Unilabs Norge, forside (hentet 12.12.2026): https://unilabs.no/
8. HOD, «Fortsatt refusjon for lab-analyser rekvirert av helprivate» (27.3.2026, via notat 02): https://www.regjeringen.no/no/aktuelt/fortsatt-refusjon-for-lab-analyser-rekvirert-av-helprivate/id3155149/
9. Skatteetaten, Merverdiavgiftshåndboken (gjeldende, 2025-utgave), M-3-2.2 (hentet 12.12.2026): https://www.skatteetaten.no/rettskilder/type/handboker/merverdiavgiftshandboken/gjeldende/M-3/M-3-2/M-3-2.2/
10. Merverdiavgiftsloven (kap. 2, 3, 8 og 9): https://lovdata.no/dokument/NL/lov/2009-06-19-58
11. Skatteforvaltningsforskriften §§ 6-1-4, 6-1-6 og 6-3-1 (hentet 12.12.2026): https://lovdata.no/dokument/SF/forskrift/2016-11-23-1360/KAPITTEL_5-1-1 og https://lovdata.no/dokument/SF/forskrift/2016-11-23-1360/KAPITTEL_5-3
12. Rettsgebyrloven § 1, R = 1 345 kr fra 1.1.2026 (hentet 12.12.2026): https://lovdata.no/dokument/NL/lov/1982-12-17-86/KAPITTEL_1
13. Skatteforvaltningsloven kap. 6: https://lovdata.no/dokument/NL/lov/2016-05-27-14
14. EU-domstolen, C-307/01 d'Ambrumenil (ikke hentet i denne kjøringen): https://curia.europa.eu/juris/liste.jsf?num=C-307/01
15. Angrerettloven §§ 2, 21 og 22 (hentet 12.12.2026): https://lovdata.no/dokument/NL/lov/2014-06-20-27
16. Arbeidsmiljøloven § 14-12 (hentet 12.12.2026): https://lovdata.no/dokument/NL/lov/2005-06-17-62
17. FHI/Kreftregisteret, *Cancer in Norway 2025* (publisert 06.05.2026), s. xii og tabell 2.3 og 2.6: https://www.fhi.no/publ/2026/cancer-in-norway-2025/ (PDF: https://www.fhi.no/Content/cancer-in-norway-2025.pdf)
18. FHI, nøkkeltall om melanom (oppdatert 10.08.2026): https://www.fhi.no/en/cancer/key-figures/cancer-types/melanoma/
19. Brønnøysundregistrene, regnskapsregisteret (API, hentet 12.12.2026): https://data.brreg.no/regnskapsregisteret/regnskap/919149795, …/931858068, …/953164701, …/943545634
20. Brønnøysundregistrene, Enhetsregisteret (API): https://data.brreg.no/enhetsregisteret/api/enheter
21. WCRF, skin cancer statistics (GLOBOCAN 2022, via notat 07): https://www.wcrf.org/preventing-cancer/cancer-statistics/skin-cancer-statistics/
22. FDA 510(k) K254240 Echo-2 (via notat 01): https://www.accessdata.fda.gov/cdrh_docs/pdf25/K254240.pdf
23. Neko Health, Scan Facts (forsøkt hentet 12.12.2026, svarte HTTP 429): https://www.nekohealth.com/scan-facts
24. Interne notater 01–07 og 10–12: /home/user/session-multiplayer/venture/research/
25. Helsedirektoratet, kommentar til hpl. § 13 (via notat 02): https://www.helsedirektoratet.no/rundskriv/helsepersonelloven-med-kommentarer/krav-til-helsepersonells-yrkesutovelse/-13.markedsforing
26. Markedsføringsloven: https://lovdata.no/dokument/NL/lov/2009-01-09-2
27. Helsetilsynet, avgjørelse i tilsynssaken mot Austad Diagnostikk (via notat 02): https://www.helsetilsynet.no/tilsyn/tilsynssaker/2026/avgjoerelse-tilsynssak-austad-diagnostikk-helsesjekk-ultralyd/
28. Tidsskriftet, leder «Blodpris» (sept. 2026, via notat 02): https://tidsskriftet.no/2026/09/leder/blodpris
29. HOD, høringsnotat om laboratorierefusjon (5.11.2025, via notat 05): https://www.regjeringen.no/contentassets/666bef39e2ef40b1a558c586ae7c31e3/horingsnotat-laboratorierefusjon.pdf
