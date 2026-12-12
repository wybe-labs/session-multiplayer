# 01 – Teardown av Neko Health: modellen vi kopierer og forbedrer

*Research-notat, versjon 1. Dato: 12.12.2026. Forfatter: founder-teamet (research-spor 01).*
*Valutakurser (Norges Bank, 11.12.2026 [47]): 1 USD = 9,91 NOK · 1 GBP = 12,84 NOK · 1 EUR = 10,73 NOK · 1 SEK = 0,951 NOK. Alle NOK-tall er omregnet med disse kursene med mindre annet er oppgitt.*

---

## 1. Sammendrag

- **Konseptet:** Neko selger én standardisert time (ca. 30 min målinger + ca. 30 min legesamtale). Den er strålingsfri og ikke-invasiv bortsett fra blodprøven, og svaret kommer i samme besøk. Prisen er 2 750 SEK (2 615 NOK) i Sverige, £299 (3 841 NOK) i UK og $499 (4 947 NOK) i USA [9][11]. Det er ingen abonnementsmodell. 75 % forhåndsbetaler neste års skann før de går [9][11].
- **Maskinvaren er egenutviklet og nå FDA-klarert (2026):** *Derma-2* har 9 høyoppløselige bildemoduler med ToF-dybdekamera, 24 LED-lysmoduler og 12 FLIR A50-termokameraer [3]. *Spectrum-2* er SFDI-vevsoksygenering med 8 maskinsynkameraer og DMD-projektor (500–1000 nm) [4]. *Echo-2* er en kontaktløs laser-Doppler-vibrometer (633 nm, klasse 2) for puls [5].
- **Måler bredt, men overfladisk på organnivå:** Målingene omfatter hud/føflekker, 4-lemmers blodtrykk med ABI og estimert pulsbølgehastighet, EKG, SpO₂, respirasjonsfrekvens, øyetrykk, gripestyrke, kroppssammensetning med visceralt fett, og et blodpanel på ca. 50+ markører på eget laboratorium med svar på ~30 min [2][6][8]. Det er ingen MR, CT eller ultralyd.
- **Skala per des. 2026:** Neko har 8 klinikker i Europa og 1 i New York (åpnet 24.09.2026). 92 002 skann var utført på 80 858 medlemmer per 30.06.2026 [6]. Neko oppgir selv «100 000+ medlemmer» og «350 000+» på venteliste [11]. NYC-ventelisten gikk fra 25 000 til ~50 000 på to uker [10].
- **Kapasitet:** Spitalfields i London har 6 skannesuiter, ca. 690–740 m² og en kapasitet på inntil 30 000 skann/år, som tilsvarer ~5 000 per suite per år eller ~80 per dag for klinikken [2][22]. Manchester er dimensjonert for 20 000/år og Birmingham for 25 000/år [51].
- **Økonomi:** Konsernet omsatte 157 MSEK (149 MNOK) i 2025, opp >280 %. Nettotapet ble 677 MSEK (644 MNOK), mot 215 MSEK i 2024 [16]. Konsernet hadde 2,5 mrd. SEK i kontanter ved årsskiftet [16]. Total egenkapitalfinansiering er ca. $1,03 mrd. (Series A €60m, B $260m, C $700m), pluss et konvertibelt lån på €150m [13][14][15][17]. Verdsettelsen er ~$7 mrd. (69 mrd. NOK) per juli 2026 [15].
- **Klinisk utbytte:** I svensk 2025-kohort (8 668 skannede) ble 1 736 henvist videre (≈20 %). Ca. 1 % hadde alvorlige funn, hvorav ~2/3 melanom, ~4 % «betydelige» funn og ~2 % «reversible» funn [6]. En uavhengig analyse anslår positiv prediktiv verdi for henvisninger til ~52 %, det vil si «myntkast» [28].
- **Kritikk:** Kritikerne peker på overdiagnostikk, falske positive funn, ingen kontrollgruppe, belastning på NHS-fastleger og uklare sykdomsdefinisjoner [28][29][30][32]. Neko svarer med egen oppfølging: i Sverige eier selskapet en vårdcentral (Atrium), og i NYC har det partnernettverk [9][33].
- **Estimert enhetsøkonomi (egen vurdering):** Ved 80 % utnyttelse anslår vi et klinikkbidrag før HK/FoU på ca. 1 250 NOK per £299-skann (≈34 %, spenn 3–56 %). Selskapet totalt taper likevel ~15 000 SEK per skann på grunn av FoU, ekspansjon og hovedkontor.
- **Vår mulighet i Norge:** Vi kan konkurrere på lukket oppfølgingssløyfe (egen lege og hudlege, ikke dumping på fastlegen), åpen publisering av falske positive funn, NORRISK 2 i stedet for QRISK3, et utvidet nordisk panel (vitamin D, B12, TSH, ApoB/Lp(a)), Android og BankID fra dag én, og en B2B-/bedriftskanal. Vi kan ikke konkurrere på egenutviklet maskinvare i år 1.

---

## 2. Konsept og posisjonering

Neko ble grunnlagt i 2018 av Hjalmar Nilsonne (CEO) og Daniel Ek (Spotify), og første klinikk åpnet i Stockholm i februar 2023 [12][14]. Selskapet brukte om lag fem år på prototyper før åpning [1]. Posisjoneringen er tredelt:

1. **«Forebyggende helse som forbrukerprodukt»:** Fokuset er kroniske, forebyggbare tilstander som hjerte- og karsykdom, type 2-diabetes og hudkreft. Neko argumenterer for at disse utgjør 80–90 % av helseutgiftene [6].
2. **Midt i markedet på pris:** Neko ligger langt under helkropps-MR (Prenuvo $2 499) og over rene blodprøveabonnement (Function $365/år, Superpower $199/år) [35][37][40].
3. **Design og opplevelse som merkevare:** Interiøret minner mer om Apple Store og Aesop enn om et legekontor (se kap. 7). Neko kaller timen «the most valuable hour in healthcare» [9].

Neko posisjonerer skannet eksplisitt som et *supplement* til primær- og spesialisthelsetjenesten, ikke en erstatning. Selskapet forskriver ikke legemidler [6].

---

## 3. Kundereisen minutt for minutt

Rekonstruert fra Wallpaper (Marylebone), TechCrunch, PureWow, Nekos amerikanske pressemelding og Data Story Year Three [1][2][6][9][53]. Minuttangivelsene er **estimat (egen vurdering)** basert på at Neko selv oppgir ~30 min måling og ~30 min samtale [9].

| Tid | Steg | Hva skjer | Kilde |
|---|---|---|---|
| Uker før | Venteliste | Påmelding på nett. Verver du fem venner, får du prioritert tilgang (viral loop). | [48] |
| Dager før | Booking og betaling | Kunden får invitasjon, betaler på forhånd og fyller ut et helseskjema (diagnoser, medisiner, røyk, trening). ID-en verifiseres digitalt. | [2][6] |
| 00:00 | Ankomst | En host tar imot. Det er ikke noe venterom. | [2][53] |
| 00:02–00:07 | Omkledning | Kunden kler seg om i en bås ved siden av sin egen skannesuite, får morgenkåpe og tøfler og blir veid (høyde og vekt måles av en assistent). | [1][2] |
| 00:07–00:10 | Kroppsskann (Derma-2) | Kunden står i et sylindrisk kammer. Selve opptaket tar ca. 7 sekunder. 9 kameraer og 24 lys tar «et par tusen» bilder (Wallpaper 2025). Den amerikanske versjonen tar ca. 6 000 bilder inkludert termografi. | [2][3][9] |
| 00:10–00:15 | Blodprøve | Venøs prøve sendes med rørpost til laboratoriet på stedet, som gir svar på ~30 min. | [2] |
| 00:15–00:18 | Øyetrykk og grep | Øyetrykket måles med luftpuff-tonometer, og gripestyrken med dynamometer. | [2][6] |
| 00:18–00:30 | Undersøkelsesbenk | Blodtrykksmansjetter går på fingre, armer og ankler. Laserbasert måling av blodstrøm og mikrosirkulasjon (Spectrum, på føttene), en radar- eller lasersensor over brystet (Echo), EKG, SpO₂ og respirasjon. | [2][5][8] |
| 00:30–00:35 | Påkledning | Imens analyseres dataene, og legen får et samlet dashboard. | [2] |
| 00:35–00:55 | Legesamtale | En lege (ofte tidligere fastlege) eller annen kliniker går gjennom dashboardet i ca. 20 min (Wallpaper) til ~30 min (Neko US). Ved behov lytter klinikeren på hjertet eller ser på føflekker med dermatoskop. Kunden får råd om livsstil og eventuelt henvisning. | [2][6][9] |
| 00:55–01:00 | Avslutning | 75 % forhåndsbetaler neste års skann til redusert pris (den eksakte rabatten er ikke offentlig), og 80 % booker skann nr. 3 etter skann nr. 2. | [9][12] |
| Etterpå | App | iOS og Android viser full resultathistorikk, en 3D-avatar av kroppen, sammenligning med jevnaldrende og synkronisering med Apple Health, Oura og Whoop. Spesialister følger opp i appen ved funn. Appen er *ikke* medisinsk utstyr. | [9][27] |
| Etterpå | Oppfølging | Sverige: gratis intern oppfølging og henvisning til Nekos egen vårdcentral Atrium (Neko dekker kostnaden). NYC: partnere som Columbia, Mount Sinai og Schweiger Dermatology. | [7][9][33] |

**Læringspunkter:** (a) Svaret kommer i samme besøk, uten ventetid. Laboratoriet på stedet er kanskje den viktigste enkeltinvesteringen for opplevelsen. (b) Hver kunde har sin egen suite med omkledning, slik at ingen ser andre kunder. (c) Forhåndssalg av neste år er innebygd i avslutningen av samtalen.

---

## 4. Nøyaktig hva som måles

### 4.1 Målinger

| Område | Måling | Teknologi / merknad | Kilde |
|---|---|---|---|
| Hud | 3D helkroppsbilder, kartlegging av føflekker og «markings» (en anmelder fikk 1 740 merker registrert) | Derma-2: synlig lys, termografi og ToF-dybde | [3][53] |
| Hud | Dermatoskopi | Gjøres manuelt av kliniker ved behov, og flaggede lesjoner vurderes av hudlege | [6][8] |
| Hud/sirkulasjon | Relativ hudtemperatur (termografi) | 12 × FLIR A50 (464×348, <35 mK) | [3] |
| Hjerte | EKG | Konvensjonelt EKG | [6][53] |
| Hjerte | Puls (kontaktløs) | Echo-2, laser-Doppler-vibrometer (LDV), ±5 slag/min | [5] |
| Hjerte | «Hjertealder» | QRISK3-basert risikomodell | [6] |
| Sirkulasjon | Blodtrykk i begge armer og begge ankler | 4-lemmers oscillometri | [2][8] |
| Sirkulasjon | Ankel-arm-indeks (ABI) | Avledet av 4-lemmers trykk | [8] |
| Sirkulasjon | Arteriell stivhet | Estimert aortal pulsbølgehastighet (PWV) | [8] |
| Sirkulasjon | Vevsoksygenering (StO₂, HbO₂, HbR) og blodvolumkart | Spectrum-2, SFDI, på føttene | [4][8] |
| Sirkulasjon | Mikrosirkulasjon og «pulse at multiple locations» | Laser- og lysbasert | [53] |
| Lunge | Respirasjonsfrekvens, SpO₂ | Sensor/oksymetri | [8] |
| Øye | Intraokulært trykk (luftpuff) | Glaukomrisiko. Ingen retina-fotografering er dokumentert. | [2][6] |
| Muskel | Gripestyrke | Dynamometer. Neko har endret målemetoden, noe som påvirker trend-data. | [6] |
| Kropp | Vekt, høyde, BMI, midje/høyde-ratio | Vekt og høyde måles av assistent | [1][6] |
| Kropp | Fettprosent og visceralt fett | Estimert fra 3D-kroppsform uten røntgen, lansert juni 2026 | [8][26] |
| Livsstil | Wearables (søvn, skritt, HRV) | Apple Health → Neko-appen | [9][26] |

### 4.2 Blodpanelet («50+ markører i ni helseområder»)

Neko publiserer ikke panelet på en lett tilgjengelig side. Tabellen under bygger på en sekundærkilde som gjengir Nekos amerikanske FAQ («53-biomarker panel») [8]. Én annen anmeldelse hevder at ApoB og Lp(a) *ikke* inngår [8], så panelet kan variere mellom markeder og versjoner. **Dette må verifiseres.**

| Kategori | Markører |
|---|---|
| Lipider | ApoA1, ApoB, Lp(a), HDL, direkte LDL, total- og non-HDL-kolesterol, triglyserider |
| Glukose | Fastende glukose, HbA1c |
| Inflammasjon | hs-CRP |
| Nyre | Cystatin C, urea (BUN), kreatinin, 2 × eGFR, urinsyre |
| Lever/protein | Albumin, ALAT, ASAT, GGT, ALP, total og direkte bilirubin |
| Jern | Jern, ferritin, transferrin, TIBC/UIBC, transferrinmetning |
| Mineraler | Kalsium, fosfat, magnesium |
| Blodceller | Full blodtelling med hemoglobin, røde indekser, differensialtelling, trombocytter og Ret-He |
| **Mangler** | TSH, vitamin D, B12, testosteron, østradiol [8] |

Dette er relevant for Norge. Vitamin D-mangel er vanlig på våre breddegrader, og TSH og B12 er markører kundene forventer. Her har vi en enkel differensiering.

### 4.3 Hva Neko *ikke* gjør
Neko tar ikke MR, CT eller ultralyd og avbilder ikke koronart plakk. Selskapet screener heller ikke for de fleste indre kreftformer [8][53]. Det er en svakhet ved «helkropps»-narrativet som kritikere peker på, og vi bør være ærlige om samme begrensning.

---

## 5. Maskinvare og sensorer (det Neko har bygget selv)

Neko bygger «mesteparten av egen skannehardware, software og kliniske protokoller in-house» [6]. Tre enheter fikk FDA 510(k)-klarering i 2026, og sammendragene gir de beste offentlige tekniske detaljene vi har funnet:

| Enhet | FDA-nr. / dato | Teknologi | Nøkkelspesifikasjoner | Predikat |
|---|---|---|---|---|
| **Derma-2** | K253911 / 20.05.2026 | Telethermografisk helkroppsavbildning | 9 bildemoduler. Hver har et 2D-kamera med styrbar linse og speil (FoV) og et ToF-dybdekamera. 24 LED-lysmoduler. 12 IR-kameraer (FLIR A50, 7,5–14 µm, 30 Hz). 2 000 VA effekt. Levetid 10 år. Fast installert, kan ikke flyttes. | Thermidas IR System [3] |
| **Spectrum-2** | K254129 / 22.05.2026 | Spatial Frequency Domain Imaging (SFDI) | LED-lysmotor med DMD-projektor (~500–1000 nm). 8 maskinsynkameraer med båndpassfilter, ett per bølgelengde. 655 nm laseravstandssensor. Gir kart over StO₂, HbO₂ og HbR. | Clarifi Imaging System [4] |
| **Echo-2** | K254240 / 22.09.2026 | Laser-Doppler-vibrometri | 633 nm, 1 mW, klasse 2-laser. Måler hudvibrasjon fra hjerteslag. Måleområde 25–220 slag/min, ±5 slag/min. Validert mot EKG. Ikke for pasienter med arytmi. Ethernet over fiber. | Gili Pro Biosensor [5] |

Fra pressen vet vi i tillegg at Derma-1 (2023–24) var et sylindrisk kammer med «70 sensorer» som ga «50 millioner datapunkter» [1]. 2025-oppgraderingen ga 50 % flere bilder og 60 % høyere oppløsning [21]. Wallpaper omtaler også en «radar»-sensor for blodstrøm i brystet [2], men den er ikke dokumentert i FDA-materialet. Echo-2 er laserbasert.

**Konsekvens for oss:** Nekos fordel ligger i maskinvaren. Vi bør *ikke* forsøke å bygge tilsvarende i år 1. Vi bør kjøpe CE-merket hyllevare: helkroppsfotografering (f.eks. FotoFinder ATBM eller Canfield VECTRA), 4-lemmers BP/ABI/PWV-apparater, EKG, tonometer, dynamometer, 3D-kroppsskanner og analysatorer for point-of-care-lab. Konkrete leverandører og priser dekkes i maskinvarenotatet. Vi konkurrerer på oppfølging, panel og opplevelse, ikke på sensorer.

---

## 6. Prising per marked og over tid

| Marked | Tidspunkt | Pris lokal valuta | NOK (11.12.2026) | Merknad | Kilde |
|---|---|---|---|---|---|
| Sverige | Feb. 2023 (lansering) | 1 500 SEK (tidsbegrenset) | 1 427 | Introduksjonspris | [49] |
| Sverige | 2023 | 2 000 SEK «full pris» | 1 902 | Rapportert i presse | [49] |
| Sverige | 2026 | 2 750 SEK | 2 615 | Gjeldende | [11][27] |
| UK | Sep. 2024 → 2026 | £299 | 3 841 | Uendret i over 2 år | [1][11] |
| USA | 24.09.2026 | $499 | 4 947 | HSA/FSA, ikke forsikring | [9] |
| Gjentak | Alle markeder | «Redusert pris» ved forhåndsbetaling | ukjent | Eksakt rabatt ikke funnet | [12] |
| Abonnement | — | Finnes ikke | — | Ingen «Plus»-variant funnet | [12] |

**Observasjoner:** (1) Prisen i Sverige har steget ca. 83 % fra introduksjonsprisen på to–tre år. (2) Prisen er justert etter kjøpekraft: USA ligger ~29 % over UK, og Sverige ~32 % under UK. (3) Neko holder seg til ett produkt og én pris. Det finnes ingen pakker eller tillegg, og det gjør salget enkelt.

---

## 7. Klinikker: størrelse, design og kapasitet

| Klinikk | Åpnet | Størrelse | Skannerom | Kapasitet/år | Kilde |
|---|---|---|---|---|---|
| Stockholm (første) | Feb. 2023 | n/a | n/a | n/a | [14] |
| Stockholm (nr. 2 og ny klinikk juni 2026, ny generasjon skanner) | 2023/24 og 06.2026 | n/a | n/a | n/a | [1][11][26] |
| London Marylebone | Sep. 2024 | n/a (skann i underetasje) | n/a | n/a | [1][2] |
| London Spitalfields | Apr. 2025 | ~7 500–8 000 sq ft (≈690–740 m²) | 6 suiter | 30 000 | [2][22] |
| Manchester | Sep. 2025 | n/a | n/a | 20 000 | [50][51] |
| Birmingham | Jan. 2026 | n/a | n/a | 25 000 | [23][51] |
| London Covent Garden og Victoria | 2026 | n/a | n/a | n/a | [11] |
| New York SoHo, 300 Lafayette | 24.09.2026 | ~11 000 sq ft (≈1 020 m²), 2 etasjer | 7 | n/a | [10][55] |
| NYC Brookfield Place (planlagt) | Jan. 2027 | — | — | — | [10] |
| Miami, Washington DC, San Francisco | Planlagt | — | — | — | [9] |

**Kapasitetsmatematikk (estimat, egen vurdering):** Spitalfields gir 30 000 / 6 suiter = 5 000 skann per suite per år. Ved 360 dager tilsvarer det ~14 skann per suite per dag, altså ca. ett per time over en åpningstid på 12–14 timer. Det tilsvarer **~80 skann per dag** for klinikken, eller **~24 m² per 1 000 årlige skann**. NYC har ~145 m² per skannerom, Spitalfields ~120 m².

**Design:**
- **Stockholm (2023):** Note Design Studio. Mørkegrønne høyglans-flater, børstet metall, riflet diffust glass og blek gul. Målet er å være «futuristisk, men menneskelig» [24].
- **London Spitalfields:** En stålpaviljong av Foster & Partners. Interiøret er ledet av Nekos egen sjefsarkitekt Franquibel Lima (tidligere Foster & Partners og WeWork). Inngangen har en 8 m høy og 100 m² innvendig belyst 3D-printet vegg i resirkulert, gjennomskinnelig materiale («The Monolith», laget med Acrylicize). Ellers trapper i stål, tekstilvegger som demper lyd, tepper, nettgardiner, pastellfarger og en sitrustone i skanneområdet [2][25].

**Læringspunkt:** Neko har en egen intern arkitektfunksjon og gjenbruker et designspråk på tvers av klinikker. Det gjør utrullingen raskere. For oss betyr det at vi bør utvikle et klinikk-konsept som kan skaleres, ikke et engangsprosjekt.

---

## 8. Bemanning per klinikk

Neko publiserer ikke bemanning per klinikk. Vi vet følgende:
- Modellen er legeledet med sykepleiere og assistenter. Tidligere fastleger trekkes frem som en god match [2].
- Bemanningen i hvert besøk (London 2024): én assistent noterer, én måler høyde og vekt, en kliniker tar blodprøven og en lege gjennomgår resultatene [1].
- Antall ansatte i konsernet: Revelio anslår 614 (des. 2025), Dealroom 680 [54]. Et investorark oppgir et gjennomsnitt på 433 i konsernet i FY2025 og «1 000+» i 2026 [20], men dette er en sekundærkilde. Den britiske enheten har <10 ansatte (driften ligger i andre selskaper) [20].

**Estimat (egen vurdering) for en Spitalfields-klinikk på full kapasitet (~80 skann/dag, 7 dager):**

| Rolle | Tid per skann | Timer/dag | FTE (inkl. ferie og fravær) |
|---|---|---|---|
| Lege (samtale ~25 min + dokumentasjon ~7 min) | ~32 min | ~43 | 9–11 |
| Sykepleier/helsesekretær (eskorte, målinger, blodprøve) | ~40 min | ~53 | 11–13 |
| Bioingeniør/laboratorium | — | 2 skift | 3–4 |
| Host/resepsjon | — | 2–3 per skift | 5–6 |
| Klinikksjef og drift | — | — | 1–2 |
| **Sum** | | | **≈30–36 FTE** |

Spennet er **lav 26 / middels 32 / høy 38 FTE**. Lønnskost per skann (estimert i kap. 11) er derfor den største variable kostnaden.

---

## 9. Etterspørsel, venteliste og retensjon

| Måltall | Verdi | Tidspunkt | Kilde |
|---|---|---|---|
| Utsolgt ved lansering i Stockholm | Alle tider borte på <2 timer | Feb. 2023 | [60] |
| Skannede i Sverige første år | 2 707 | 2023/24 | [1] |
| Venteliste | 22 000 | Sep. 2024 | [1] |
| Kumulative skann | >15 000 | Apr. 2025 | [21] |
| Venteliste UK | ~100 000 | 2025 | [2] |
| Medlemmer og skann (offisiell datastory) | 80 858 medlemmer / 92 002 skann | Per 30.06.2026 | [6] |
| «Medlemmer» (markedsføring) | 100 000+ | Jul.–sep. 2026 | [9][11] |
| Venteliste totalt | 350 000+ | Jul. 2026 | [11] |
| Venteliste NYC | 25 000 → ~50 000 | Sep.–okt. 2026 | [10] |
| Forhåndsbetaler neste skann | 75 % (80 % i 2025-tall) | 2025–2026 | [9][21] |
| Booker 3. skann etter 2. skann | 80 % | 2026 | [9] |
| Medlemmer med ≥2 skann | 9 138 (11,3 % av 80 858) | 30.06.2026 | [6][28] |
| Medlemmer med 3 skann | 1 754 | 30.06.2026 | [6] |

**Tolkning:** Andelen som har kommet tilbake (11 %) er lav sammenlignet med 75 % forhåndsbetaling. En stor del av forklaringen er at mange medlemmer ennå ikke har hatt 12 måneder siden første skann, siden volumet vokser raskt. Forhåndsbetaling er likevel ikke det samme som faktisk retur [12][28]. Differansen mellom «100 000+» og 80 858 tyder på avrunding i markedsføringen eller ulike tellemetoder.

---

## 10. Finansiering og regnskap

### 10.1 Kapitalinnhenting

| Runde | Dato | Beløp | NOK | Verdsettelse | Ledet av | Kilde |
|---|---|---|---|---|---|---|
| Egenfinansiert (Prima Materia / Ek) | 2018–2023 | n/a | — | — | — | [14] |
| Series A | Jul. 2023 | €60m (~$65m) | 644 MNOK | n/a | Lakestar (+ Atomico, General Catalyst) | [14] |
| Series B | Jan. 2025 | $260m | 2,58 mrd. | $1,7–1,8 mrd. (17,8 mrd. NOK) | Lightspeed | [13] |
| Konvertibelt lån fra eksisterende eier | Vår 2026 | €150m (~1,7 mrd. SEK) | 1,61 mrd. | — | Ikke navngitt (trolig Ek) | [16][17] |
| Series C | 15.07.2026 | $700m | 6,94 mrd. | ~$7 mrd. (≈69 mrd. NOK), ikke bekreftet | Lightspeed, O.G. Venture Partners | [11][15] |

Daniel Ek eier «drøyt 40 %» av kapitalen ifølge Breakit [16].

### 10.2 Regnskap (Sverige og UK)

| Enhet / år | Omsetning | Resultat | NOK (omsetning / resultat) | Kilde |
|---|---|---|---|---|
| Konsern 2024 | ~41 MSEK (avledet av «+280 %») | −215 MSEK | ~39 / −204 MNOK | [16] |
| Konsern 2025 | 157 MSEK | −677 MSEK (EBITDA ca. −552 MSEK, sekundærkilde) | 149 / −644 MNOK | [16][20] |
| Morselskap Neko Health AB (559170-5396) 2025 | 105,9 MSEK | −503,0 MSEK, egenkapital 2,98 mrd. SEK | 101 / −478 MNOK | [18] |
| Kontanter konsern 31.12.2025 | — | 2,5 mrd. SEK | 2,38 mrd. NOK | [16] |
| Neko Health UK Ltd (15233974) | Small-company accounts for 2024 og 2025 (levert 29.09.2026). Resultatregnskap publiseres normalt ikke for «small companies». | — | — | [19] |

**Inntekt per skann (estimat):** Volumet i 2025 var anslagsvis 40 000–50 000 skann. Det er utledet av >15 000 kumulativt i april 2025 og 92 002 per 30.06.2026 [6][21]. Det gir ~3 100–3 900 SEK (~3 000–3 700 NOK) i inntekt per skann. Tallet stemmer med en miks av £299 og 2 750 SEK. **Kostnad per skann totalt i konsernet** var ~(157 + 677) / 45 000 ≈ **18 500 SEK**. Det viser at Neko i 2025 i hovedsak var et FoU- og ekspansjonsselskap, ikke en lønnsom klinikkdrift.

---

## 11. Estimert enhetsøkonomi per skann

**Alle tall i tabellen er estimat (egen vurdering).** Grunnlaget er en klinikk av Spitalfields-type i London (25 000 kapasitet, 80 % utnyttelse = 20 000 skann/år, pris £299 = 3 841 NOK). Kun lønnsnivået er justert til britisk nivå.

| Post (NOK per skann) | Lav | Middels | Høy | Forutsetning |
|---|---|---|---|---|
| Brutto pris | 3 841 | 3 841 | 3 841 | £299. Helsetjenester er mva-fritatt i UK. |
| − Betalingsgebyr og gjentaksrabatt | −120 | −190 | −290 | Kortgebyr 1,5 % + rabatt på forhåndsbetalt år 2 |
| **Netto inntekt** | **3 720** | **3 650** | **3 550** | |
| Lab-reagenser (50+ markører) | 150 | 220 | 300 | Analysatorer på stedet |
| Øvrig forbruk (vask, kanyler, elektroder) | 40 | 60 | 80 | |
| Lege (~30 min inkl. dok.) | 350 | 450 | 600 | ~£110k/år fullt lastet |
| Sykepleier/assistent (~40 min) | 180 | 240 | 320 | ~£45k/år fullt lastet |
| Host, lab, ledelse (overhead) | 100 | 150 | 220 | |
| Hudlegevurdering av flaggede lesjoner | 30 | 50 | 80 | |
| Husleie inkl. felleskost og business rates | 350 | 550 | 800 | ~700 m² i London |
| Avskrivning av innredning (£2–4m / 10 år) | 130 | 190 | 260 | |
| Avskrivning av maskinvare (15–24 MNOK / 5 år) | 150 | 200 | 240 | Kostpris for egenutviklet utstyr |
| Kundeanskaffelse (venteliste, verving) | 50 | 120 | 250 | Lav takket være ventelisten |
| IT, sky og app | 30 | 50 | 80 | |
| Intern oppfølging av ~20 % henviste | 60 | 120 | 200 | |
| **Sum kostnad** | **1 620** | **2 400** | **3 430** | |
| **Klinikkbidrag før HK/FoU** | **2 100 (56 %)** | **1 250 (34 %)** | **120 (3 %)** | |

Ved **50 % utnyttelse** stiger faste kostnader (husleie, innredning og maskinvare) per skann fra ~940 til ~1 500 NOK i middelsscenarioet, og bidraget faller til ~700 NOK (~19 %). **Utnyttelsesgraden er den viktigste driveren i hele modellen.** Ventelisten er det som gjør høy utnyttelse mulig.

**Overført til oss i Oslo (grovt estimat, egen vurdering; detaljert modell i økonomi-notatet):** Vi antar en klinikk med 4 skannerom, 12 000 skann/år og pris 3 990 NOK. Med norske lønninger (lege ~1,6 MNOK og sykepleier ~0,95 MNOK fullt lastet), husleie ~5 000 NOK/m²/år på 450 m², innkjøpt hyllevare til 10–15 MNOK og høyere CAC fordi vi ikke har Eks navn, blir middels kostnad ~2 650 NOK. Det gir et **klinikkbidrag på ~1 050 NOK per skann (~28 %)**, med spenn 10–40 %.

---

## 12. Kritikk og regulatoriske synspunkter

| Kritikk | Innhold | Kilde |
|---|---|---|
| Falske positive funn og overdiagnostikk | Svensk 2025-kohort: ~20 % henvist. Av disse var 6,9 % bekreftet diagnose, 6,4 % «friske» (falske positive) og 6,7 % uavklart. PPV ≈ 52 %. ~2/3 av «livstruende» funn er melanom inkludert in situ, som har nær 100 % overlevelse. | [6][28] |
| Ingen kontrollgruppe | Data Story er observasjonell, og Neko innrømmer det selv. Biomarkørforbedringene kan skyldes seleksjon (bare 11 % har kommet tilbake) og regresjon mot gjennomsnittet. | [6][28] |
| Manglende evidens for helsekontroller | Cochrane (17 RCT-er, ~250 000 personer) finner ingen reduksjon i dødelighet av generelle helsekontroller. | [28][59] |
| Belastning på fastlegen og NHS | McCartney og Cohen (UnHerd) viser til at 90 % av GP-er har hatt pasienter som vil diskutere private screeningresultater. RCGP støtter ikke screening som ikke er godkjent av UK NSC eller NICE, og krever at private aktører betaler for oppfølgingen. NSC har bedt om strengere regulering av «uetiske private MOTs». | [29][30][31] |
| Akademisk | St Andrews (feb. 2026) og Frontiers (2025) advarer om tilfeldige funn og overbehandling, og om at kommersielle aktører overlater oppfølgingen til fastlegen. | [32][61] |
| Brukeranmeldelser | Blandede. Mange roser legesamtalen, men noen sier «it's just a skin check» eller klager på oppfølgingslogistikken. Ventelistens «verv 5 venner» oppleves av noen som pågående. | [48] |
| Norsk kontekst | Tidsskriftet (leder sep. 2026) beskriver hvordan kommersielle blodprøvepakker velter oppfølgingen over på fastlegen. Rådet for legeetikk har konkludert med at Aminos virksomhet og markedsføring bryter etiske regler for leger. Regjeringen valgte våren 2026 å *videreføre* laboratorierefusjon for analyser rekvirert av helprivate. | [44][52][58] |

**Nekos svar:** Selskapet tilbyr gratis intern oppfølging. I Sverige eier det Atrium vårdcentral, som er rangert blant topp 10 av ~1 200 vårdcentraler i Nationell patientenkät 2023. I UK og USA bruker det partnernettverk, og det publiserer årlige «Data Stories» [7][9][33]. Dette er den riktige retningen, og vi bør gå lenger.

---

## 13. Konkurrenter globalt

| Aktør | Modell | Pris (lokal) | NOK | Status | Kilde |
|---|---|---|---|---|---|
| **Prenuvo** (USA, Canada, AU, London) | Helkropps-MR, 45–60 min | $2 499 / £2 499; medlemskap fra $1 199/år | 24 773 / 32 099; 11 886 | ~29 klinikker, ~$190m innhentet, ~$100m omsetning (2024), 110 000+ medlemmer | [34][35][36] |
| **Function Health + Ezra** (USA) | 160+ blodprøver 2×/år + 22-min MR | $365/år (intro $295); MR $499 for medlemmer | 3 618; 4 947 | Kjøpte Ezra mai 2025. Ezras laveste pris før oppkjøpet var $1 495. | [37][38] |
| **Hims & Hers Labs** (USA) | Blodprøveabonnement (Quest) | $199/år (≈50 markører) / $499/år (120+, 2 trekk) | 1 973 / 4 947 | Lansert nov. 2025, deretter MCED-kreftblodprøve 2026 | [39] |
| **Superpower** (USA) | Blodprøve, 100+ markører + AI og omsorgsteam | $199/år | 1 973 | Lavpris | [40] |
| **Aware** (Tyskland, med dm) | Blodanalyse i butikk | €9,95–69,95 per test; €99/år | 107–750; 1 062 | **Insolvens begjært juni 2026** | [41] |
| **Zoi** (Paris) | Premium check-up | Tilbudsbasert (pris ikke offentlig) | n/a | Kritisert for overdiagnostikk | [42] |
| **Dr.Dropin** (Norge) | FotoFinder helkroppsfoto + hudlege | 1 995 kr (første), 1 795 kr (kontroll) | 1 995 | Oslo, Bergen, Stavanger | [43] |
| **Amino** m.fl. (Norge) | Blodprøvepakker/abonnement | ~2 499 kr per pakke | 2 499 | Kritisert av Rådet for legeetikk 2026 | [44][52] |
| «Lumos» | Ikke funnet i søk | — | — | Krever verifisering | — |

**Posisjonering:** I NOK ligger Neko på 2 600–4 900, mens MR-aktørene ligger på 25 000–32 000 og blodprøveabonnementene på 2 000–5 000. Neko vinner fordi kunden *får se kroppen sin* (avatar og hudkart) og *møter en lege*. Det klarer ingen blodprøveaktør, og prisen er en tiendedel av MR. I Norge finnes det i dag ingen aktør som kombinerer alt i én time. Tilbudet er fragmentert mellom føflekkskanning, blodprøvepakker og legesjekk hos Volvat, Aleris, Dr.Dropin og lignende.

---

## 14. Hva vi kan gjøre bedre i Norge

1. **Lukket oppfølgingssløyfe som løfte.** Prisen bør inkludere oppfølging hos egen lege og en samarbeidende hudlege. Vi sender epikrise til fastlegen (med samtykke) og belaster ham bare når det er medisinsk indisert og avklart. Dette svarer direkte på kritikken fra Tidsskriftet og Rådet for legeetikk [44][52] og kopierer Nekos Atrium-grep [33].
2. **Radikal åpenhet.** Vi publiserer kvartalsvis henvisningsrate, PPV og andel falske positive, slik den uavhengige analysen gjorde for Neko [28], og ikke bare «liv reddet». Markedsføringen må være «forsvarlig, nøktern og saklig» (helsepersonelloven § 13). Vi bruker ikke Nekos «saved my life»-retorikk i annonser.
3. **Norske retningslinjer i motoren.** Vi bruker NORRISK 2 i stedet for QRISK3 til «hjertealder», og Helsedirektoratets retningslinje for forebygging av hjerte- og karsykdom til grenseverdier.
4. **Utvidet nordisk panel.** Vi legger til vitamin D, B12/folat, TSH og ApoB/Lp(a) i alle skann. Neko mangler flere av disse [8]. Pakken bør kunne utvides for kvinnehelse (ferritin, hormoner ved perimenopause).
5. **Hud som spydspiss.** Norge har høy forekomst av melanom: 2 682 nye tilfeller i 2024 (Kreftregisteret) eller 3 250 (Melanomregisteret), og 297 dødsfall i 2023 [45]. Hudlegevurdering av *alle* flaggede lesjoner innen 48 timer er et konkret løfte.
6. **Appen fra dag én:** BankID-innlogging, iOS *og* Android, integrasjon med Garmin, Oura, Polar og Apple Health, norsk språk, og strukturert eksport til fastlegen.
7. **B2B-kanal.** Vi selger til bedrifter (lederhelse og helseforsikringstillegg) for å fylle formiddagstimer og øke utnyttelsesgraden, som er den viktigste driveren (kap. 11). Neko har ikke en tydelig B2B-kanal.
8. **Forskningspartner tidlig.** Neko har SCAPIS- og MIND-studier i Sverige [12]. Vi bør inngå samarbeid med f.eks. HUNT, Tromsøundersøkelsen eller OUS/UiO om validering. Det gir troverdighet hos fagmiljøet.
9. **Ventelistemekanikken uten pågåenhet.** Vi kopierer «verv venner for prioritet» [48], men gir belønning (f.eks. gratis hudkontroll) i stedet for kø-utpressing.
10. **Kapitaleffektivitet.** Vi kjøper CE-merket hyllevare og bygger heller programvare (dashboard, risikomotor og app) selv. Neko har en totalkostnad på ~18 500 SEK og et tap på ~15 000 SEK per skann [16]. Vi må være lønnsomme per klinikk innen 18–24 måneder.

---

## 15. Anbefaling til founder

1. **Kopier formatet nøyaktig:** én time (30 + 30 min), én pris, svar i samme besøk med laboratorium på stedet, egen omkledningsbås per suite og samtale med lege hver gang. Det er kjernen i Nekos produkt-markedstilpasning.
2. **Start med 4 skannerom på ~450–550 m² i Oslo sentrum.** Kapasiteten blir ~12 000–16 000 skann/år. Bruk Nekos tetthet (~120–145 m² per rom inkludert fellesareal) som øvre ramme.
3. **Pris ved lansering: 3 990 NOK for første skann og 3 490 NOK forhåndsbetalt år 2.** Begrunnelse: Neko UK ligger på 3 841 NOK, Dr.Dropin FotoFinder alene på 1 995 NOK [43] og en blodprøvepakke på ~2 499 NOK [44]. Vi gir mer enn summen av de to. Senere kan vi legge til en «Pluss»-variant (5 990 NOK) med utvidet panel og hudlegetime. Kjernen holdes enkel.
4. **Inkluder oppfølging i prisen** (intern legekonsultasjon og hudlege for flaggede lesjoner). Budsjetter 120–200 NOK per skann til dette.
5. **Bygg ventelisten 6–9 måneder før åpning** med vervemekanikk. Mål: 15 000 påmeldte før første skann, nok til å fylle år 1 på ~60 % utnyttelse.
6. **Mål og publiser PPV og andel falske positive fra dag én.** Det gjør kritikken til et konkurransefortrinn.
7. **Ikke bygg egen sensorplattform før vi har 3+ klinikker.** Programvaren og datamodellen er det vi eier.

---

## 16. Risikoer og åpne spørsmål

- **Neko kan komme til Norge.** Med $700m og 350 000 på venteliste er Oslo et naturlig neste marked etter Stockholm. Vi fant ingen kunngjøring om dette [søk des. 2026]. Konsekvensen er at vi må etablere merkevaren og fagtilliten før de eventuelt kommer.
- **Det faglige etablissementet i Norge** (Legeforeningen, Rådet for legeetikk og Tidsskriftet) er tydelig skeptisk til kommersiell «villscreening» [44][52]. Vi risikerer negativ omtale og etiske klager hvis vi markedsfører aggressivt.
- **Evidensen er svak.** Cochrane finner ingen effekt på dødelighet av helsekontroller [59]. Vi selger trygghet og innsikt, og vi må ikke love leveår.
- **Utnyttelsesrisiko.** Uten en «Ek-effekt» kan CAC bli 3–5 ganger Nekos, og bidraget faller raskt under 50 % utnyttelse (kap. 11).
- **Regulering:** Det må avklares om analysene på stedet og risikomotoren/dashboardet regnes som medisinsk utstyr (MDR, programvare i klasse IIa?), og hvordan laboratorie- og journalkrav håndteres. Dette dekkes i reguleringsnotatet.
- **Åpne datapunkter vi ikke fikk bekreftet:**
  - Nekos eksakte pris på gjentaksskann.
  - Endelig blodpanel per marked (ApoB/Lp(a) er omstridt [8]).
  - Bemanning og dagsvolum per klinikk.
  - Kvadratmeter for Stockholm og Marylebone.
  - Om «radar» faktisk er i bruk [2].
  - Konsernregnskapet for 2025 i detalj (kun pressegjengivelse og aggregatorer er tilgjengelig) [16][18][20].
  - Om «Lumos» finnes som relevant konkurrent.
- **Tall fra sekundærkilder** (Sacra, investorark, bloodtestcomparison) må behandles som veiledende til de er bekreftet mot primærkilder.

---

## 17. Kilder

1. TechCrunch, «Neko Health … opens in London» (03.09.2024): https://techcrunch.com/2024/09/03/neko-health-the-body-scanning-ai-health-startup-from-spotifys-daniel-ek-opens-in-london
2. Wallpaper, «Neko Health expands in London with a new Spitalfields site. We take a scan» (2025): https://www.wallpaper.com/tech/neko-health-scan-review
3. FDA 510(k) K253911 Derma-2, sammendrag (20.05.2026): https://www.accessdata.fda.gov/cdrh_docs/pdf25/K253911.pdf
4. FDA 510(k) K254129 Spectrum-2, sammendrag (22.05.2026): https://www.accessdata.fda.gov/cdrh_docs/pdf25/K254129.pdf
5. FDA 510(k) K254240 Echo-2, sammendrag (22.09.2026): https://www.accessdata.fda.gov/cdrh_docs/pdf25/K254240.pdf
6. Neko Health, «Data Story: Year Three» (PDF, 14.09.2026): https://cdn.sanity.io/files/koy54ah1/production/05e9ec1eaeff25b559d9bc65df74edf7a51efe13.pdf
7. Neko Health, «Data Story: Year Two»: https://www.nekohealth.com/neko-data-story-year-two
8. Bloodtestcomparison.com, «Neko Health review: what's included in the $499 U.S. scan?» (2026, sekundærkilde): https://www.bloodtestcomparison.com/neko-health
9. PR Newswire via StockAnalysis, «Neko Health opens its doors in New York» (24.09.2026, korrigert 01.10.2026): https://stockanalysis.com/news/pr/250655-c-o-r-r-e-c-t-i-o-n-neko-health/
10. amNY, «Neko Health doubles NYC waitlist in two weeks» (okt. 2026): https://www.amny.com/lifestyle/health/health-scan-startup-neko-health-doubles-nyc-waitlist/
11. Tech.eu, «Neko Health raises $700M» (15.07.2026): https://tech.eu/2026/07/15/neko-health-raises-700m-as-demand-grows-for-preventive-health-scans/
12. Sacra, selskapsprofil Neko Health (2026, sekundærkilde): https://sacra.com/c/neko-health/
13. TechCrunch, Series B $260m / $1,8 mrd. (22.01.2025): https://techcrunch.com/2025/01/22/neko-the-body-scanning-startup-co-founded-by-spotifys-daniel-ek-snaps-up-260m-at-a-1-8b-valuation
14. TechCrunch, Series A €60m (05.07.2023): https://techcrunch.com/2023/07/05/daniel-eks-neko-health-raises-65m-for-preventative-healthcare-through-full-body-scans
15. Dealroom, «Neko Health raises $700M Series C at ~$7bn valuation» (2026): https://dealroom.co/news/139045-neko-health-raises-700m-series-c-at-7bn-valuation/
16. Placera/Breakit, «Daniel Eks Neko Health säkrar miljardlån från ägare» (10.07.2026): https://www.placera.se/telegram/daniel-eks-neko-health-sakrar-miljardlan-fran-agare-breakit-20260710
17. Dealroom, «Neko Health taps 1.7B SEK debt» (10.07.2026): https://dealroom.co/news/138282-neko-health-taps-1-7b-sek-debt-to-fund-its-global-scan-rollout/
18. Allabolag.se, Neko Health AB 559170-5396 (bokslut 2025-12): https://www.allabolag.se/foretag/neko-health-ab/danderyd/teknikkonsulter/2KH5NHWI5YHXW
19. Companies House, Neko Health UK Limited 15233974, filing history: https://find-and-update.company-information.service.gov.uk/company/15233974/filing-history
20. Silicon Valley Investclub, tear sheet Neko Health (2026, sekundærkilde): https://siliconvalleyinvestclub.com/companies/nekohealth/tear-sheet.pdf
21. Spa Business, «Neko Health announces a UK-wide rollout» (2025): https://www.spabusiness.com/wellness-news/Neko-Health-announces-a-UK-wide-rollout/355590
22. Neko Health, «Neko Health Spitalfields» (apr. 2025): https://www.nekohealth.com/neko-health-spitalfields
23. Neko Health, «Neko Health opens in Birmingham» (jan. 2026): https://www.nekohealth.com/neko-health-opens-in-birmingham
24. Note Design Studio, «Neko Health Center» (2023): https://notedesignstudio.se/index/neko-health-center
25. Acrylicize, «Neko Health London»: https://www.acrylicize.com/projects/neko-health-london
26. Medical Device Network, «Neko Health advances scan technology» (22.06.2026): https://www.medicaldevice-network.com/news/neko-health-advances-scan-technology/
27. App Store, Neko Health (SE): https://apps.apple.com/se/app/neko-health/id6751233363
28. Health Tech Off The Record, «Neko's third annual health report is out» (2026): https://healthtechofftherecord.substack.com/p/nekos-third-annual-health-report
29. UnHerd, McCartney & Cohen, «Private scans are a nightmare for the NHS» (jan. 2025): https://unherd.com/2025/01/the-truth-about-private-health-scans/
30. RCGP, Screening position statement: https://www.rcgp.org.uk/policy/rcgp-policy-areas/screening
31. Pulse, «Screening committee calls for tighter regulation of unethical private MOTs»: https://www.pulsetoday.co.uk/news/politics/screening-committee-calls-for-tighter-regulation-of-unethical-private-mots/
32. University of St Andrews, «Commercial imaging screening test briefing note» (feb. 2026): https://medicine.st-andrews.ac.uk/centreforevidenceandvalues/wp-content/uploads/sites/89/2026/02/Commercial-imaging-screening-test-briefing-note.pdf
33. 1177.se, Atrium Vårdcentral (eid av Neko Health): https://www.1177.se/hitta-vard/kontaktkort/Atrium-Vardcentral/
34. Prenuvo, «Prenuvo opens first European clinic … London» (nov. 2025): https://prenuvo.com/announcements/prenuvo-opens-first-european-clinic-bringing-advanced-whole-body-mri-screening-to-london
35. Prenuvo, prisside: https://prenuvo.com/pricing og AuntMinnie om medlemskap: https://www.auntminnie.com/industry-news/market-analysis/news/15820463/prenuvo-prices-wholebody-mri-scans-with-other-services
36. NBC DFW, «Prenuvo … raises $120 million» (feb. 2025): https://nbcdfw.com/news/business/money-report/prenuvo-adds-new-health-tests-to-flagship-full-body-scan-raises-120-million-in-fresh-funding/3769300
37. Function Health, forside (des. 2026): https://www.functionhealth.com/ og skann: https://functionhealth.com/scan
38. Healthcare IT Today, «Function Health acquires Ezra, introduces $499 full body MRI» (12.05.2025): https://www.healthcareittoday.com/2025/05/12/function-health-acquires-ezra-introduces-499-full-body-mri-scan/
39. Hims & Hers, «Introducing Labs by Hims & Hers» (nov. 2025): https://news.hims.com/newsroom/introducing-labs-by-hims-hers
40. Fitt Insider, «Superpower launches $199 membership»: https://insider.fitt.co/press-release/superpower-launches-199-membership-to-help-democratize-concierge-level-healthcare-nationwide/
41. Apotheke Adhoc, «Blutanalysen: dm-Partner ist pleite» (01.06.2026): https://www.apotheke-adhoc.de/nachrichten/detail/markt/blutanalysen-dm-partner-ist-pleite/print.html
42. Caducée, «Zoï recrute Jérôme Salomon : les check-ups premium relancent le débat sur le surdiagnostic» (2026): https://www.caducee.net/actualite-medicale/16752/zo-recrute-jerome-salomon-les-check-ups-premium-relancent-le-debat-sur-le-surdiagnostic.html
43. Dr.Dropin, FotoFinder føflekkontroll (priser): https://drdropin.no/en/fotofinder
44. Tidsskriftet for Den norske legeforening, leder «Blodpris» (10.09.2026): https://tidsskriftet.no/2026/09/leder/blodpris
45. FHI/Kreftregisteret, nøkkeltall melanom: https://www.fhi.no/en/cancer/key-figures/cancer-types/melanoma/
46. Regjeringen, «18 000 færre innbyggere uten fast lege på en måned» (2026): https://www.regjeringen.no/no/aktuelt/18-000-farre-innbyggere-uten-fast-lege-pa-en-maned/id3172479/
47. Norges Bank, valutakurser (API, 11.12.2026): https://data.norges-bank.no/api/data/EXR/B.USD+EUR+GBP+SEK.NOK.SP
48. Trustpilot, Neko Health (anmeldelser og selskapets svar): https://no.trustpilot.com/review/nekohealth.com
49. gHacks, «New startup from Spotify founder Daniel Ek …» (12.02.2023): https://www.ghacks.net/2023/02/12/new-startup-from-spotify-founder-daniel-ek-aims-to-revolutionize-healthcare-system/
50. Hypebeast, «Neko Health expands to Manchester» (sep. 2025): https://hypebeast.com/2025/9/neko-health-expands-to-manchester
51. Fitt Insider, «Neko Health accelerates UK expansion» (09.09.2025): https://insider.fitt.co/neko-health-accelerates-uk-expansion/
52. Tidsskriftet, debatt «Forebygging er viktig, men debatten må bygge på fakta» (sep. 2026): https://tidsskriftet.no/2026/09/debatt/forebygging-er-viktig-men-debatten-ma-bygge-pa-fakta
53. PureWow, «I Tried the Viral Neko Health Full-Body Scan» (2026): https://www.purewow.com/wellness/neko-health-full-body-scan
54. Revelio Labs, Neko Health employees: https://www.reveliolabs.com/companies/neko-health/employees/
55. Neko Health, «Neko Health is opening in New York City» (18.08.2026): https://www.nekohealth.com/gb/en/press/neko-health-is-opening-in-new-york-city
56. UK Companies House, Neko Health London Limited 15449532: https://find-and-update.company-information.service.gov.uk/company/15449532
57. Fierce Healthcare, «Neko Health scores $700M to break into the U.S. market» (2026): https://www.fiercehealthcare.com/health-tech/full-body-scan-startup-neko-health-scores-700m-break-us-market
58. Regjeringen, «Fortsatt refusjon for lab-analyser rekvirert av helprivate» (2026): https://www.regjeringen.no/no/aktuelt/fortsatt-refusjon-for-lab-analyser-rekvirert-av-helprivate/id3155149/
59. Krogsbøll LT, Jørgensen KJ, Gøtzsche PC. «General health checks in adults for reducing morbidity and mortality from disease». Cochrane Database Syst Rev 2019: https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD009009.pub3/full
60. Athletech News, «Neko Health launches, scans sell out» (2023): https://athletechnews.com/neko-health-launches-scans-sell-out/
61. Frontiers in Health Services, artikkel om kommersielle helsesjekker (2025): https://www.frontiersin.org/journals/health-services/articles/10.3389/frhs.2025.1611746/pdf
