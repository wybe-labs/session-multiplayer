# 05 – Maskinvare og IT for skanneklinikken (Oslo, åpning 2027)

*Research-notat, 12.12.2026. Gjelder én klinikk med 3 skannerom i Oslo sentrum. Alle beløp er i NOK **eks. mva** med mindre annet står.*

*Valuta (Norges Bank, 11.12.2026, samme kurser som i notat 01): 1 EUR = 10,73 NOK, 1 USD = 9,91 NOK, 1 GBP = 12,84 NOK og 1 SEK = 0,951 NOK [1].*

*Metode og begrensning: Søkekvoten var brukt opp da dette notatet ble skrevet. Tallene bygger derfor på sider vi har lest direkte (leverandører, nettbutikker med offentlige priser og prislister for EPJ og betaling), hentet 12.12.2026, og på kildebelagte tall fra notat 01–03. Høyprisutstyr som helkroppsfotografering har ingen offentlig pris. Der er tallene merket **«estimat (egen vurdering)»** og gitt med spenn. Britiske nettbutikkpriser (Medisave) er brukt som ankerpris. Norsk distributørpris ligger typisk 10–25 % høyere inkludert frakt (estimat).*

---

## 1. Sammendrag

- **Vi får ikke fradrag for mva, og det gjør utstyret 25 % dyrere.** Helseundersøkelser er unntatt fra mva (mval. § 3-2). Inngående mva på utstyr, IT og oppussing blir dermed en reell kostnad [notat 02, 03]. Alle CAPEX-tall vises derfor både eks. og inkl. mva.
- **Helkroppsfotograferingen (TBP) avgjør nesten hele budsjettet.** FotoFinder ATBM master koster anslagsvis 0,5–0,9 MNOK per rom. Canfield VECTRA WB360 (46 stereokamerapoder, 3D-avatar) koster anslagsvis 2,5–4,0 MNOK per rom. Begge tallene er estimater, fordi ingen av dem har offentlig pris [2][3].
- **AI-hudanalyse finnes CE-merket i tre risikoklasser.** FotoFinders AI (Moleanalyzer pro/AIMEE) er MDR klasse IIa [4]. Canfields DEXI er MDR klasse IIb [2]. Skin Analytics DERM er det eneste CE-merkede AI-utstyret for hudkreft i klasse III, med oppgitt sensitivitet på 98 % og NPV på 99,9 % for melanom [6].
- **Resten av målingene er rimelig hyllevare.** Prisene er kildebelagt:
  - 12-kanals EKG med tolkning: 36–46 kNOK [10]
  - seca mBCA Pro kroppssammensetning: 109 kNOK [12]
  - seca 285 høyde/vekt: 17 kNOK [11]
  - Jamar gripestyrke: 3,7 kNOK [18]
  - Optomed Aurora IQ funduskamera: 88 kNOK [22]
  - Vitalograph spirometer: 10 kNOK [13]
  - Blodprøvestol: 6,5–30 kNOK [14]
- **Blodprøver: hurtigtest på stedet for svar i samme besøk, resten til laboratorium.** Vi bruker POC (Afinion 2) for HbA1c, lipider og CRP, og sender utvidet panel til Fürst. Fürst publiserer ikke priser og øker prisene med 3,6 % fra 1.1.2027 [24]. Unilabs' norske nettsted viser bare radiologi, mammografi og miljølab, ikke laboratoriemedisin [27]. Det gir oss reelt bare én privat leverandør i Oslo, og det er en **leverandørrisiko**.
- **Journalsystem (EPJ) koster 2 600–3 900 kr per lisens og måned.** Pridok koster 2 593 kr per lege og måned, og helsesekretærer er gratis [32]. WebMed koster 2 950–3 900 kr per lisens og måned, med 25 000 kr i oppstart [31]. Medlemskap i Norsk helsenett koster 1 525 kr per måned i 15–40 MNOK-trinnet (forslag 2027) [35].
- **Betaling: Adyen er klart billigst ved vår billettstørrelse.** For et skann til 3 990 kr koster Adyen ca. 15–45 kr per transaksjon (estimat basert på listepris), Stripe 98 kr og en Vipps-betalingslenke 100 kr [36][37][38]. Ved 8 000 skann i året sparer vi ca. 0,5 MNOK.
- **Totale engangskostnader (CAPEX) for 3 rom:**

  | Konfigurasjon | Eks. mva | Inkl. ikke-fradragsberettiget mva |
  |---|---|---|
  | Lean | 4,0 MNOK | 4,5 MNOK |
  | **Standard** | **9,7 MNOK** | **10,8 MNOK** |
  | Premium | 24,9 MNOK | 28,6 MNOK |

  Beløpene inkluderer programvareutvikling og 10 % buffer.
- **Drift:** Årlige service- og driftskontrakter koster ca. 0,65 / 1,2 / 3,0 MNOK. Forbruksmateriell, laboratorium og transaksjonsgebyr koster ca. **1 550 kr per skann** (spenn 630–2 460). Laboratoriepanelet er den største enkeltposten.
- **Founder-beslutning: Standard.**
  - FotoFinder ATBM master i alle tre rom.
  - En felles målestasjon og øyestasjon.
  - To Afinion 2 for blodsvar i samme besøk.
  - Egen app på Azure Norway East.
  - Ingen egen skannekapsel før vi har 3 eller flere klinikker. Et egenutviklet program koster anslagsvis 25–60 MNOK.

---

## 2. Forutsetninger

| Forutsetning | Verdi | Kilde |
|---|---|---|
| Skannerom | 3 rom à ca. 24 m², pluss felles prøvetaking, lab-nisje og 3 legerom | Romprogram i notat 03 (planlagt med 4 rom; vi dimensjonerer utstyr for 3) |
| Tid i rommet per kunde | ca. 45 min (omkledning 5, TBP 10–15, EKG/BT/ABI 10, dermatoskopi 5, rengjøring 5) | Estimat (egen vurdering). Dr.Dropin oppgir ca. 20 min for FotoFinder-konsultasjonen [30] |
| Kapasitet | ca. 1,3 kunder per rom per time × 3 rom × 10 t × 300 dager ≈ 11 700 teoretisk. **8 000 skann/år** ved ca. 70 % utnyttelse | Estimat (egen vurdering) |
| Pris til kunde | 3 990 kr for første skann | Notat 01 |
| Mva | Helsetjenesten er unntatt (mval. § 3-2). Inngående mva er ikke fradragsberettiget | Notat 02 og 03 [41] |
| Avskrivning | 5 år for medisinsk utstyr og 3 år for IT | Estimat (egen vurdering) |

---

## 3. Modul for modul

### 3.1 Helkroppsfotografering (TBP) og AI-hudanalyse

Dette er «wow-øyeblikket» hos Neko. Nekos egen Derma-2 har:
- 9 bildemoduler, hver med 2D-kamera og ToF-dybdekamera
- 24 LED-moduler
- 12 FLIR A50 termokameraer
- 2 000 VA effekt og fast installasjon

Opptaket tar ca. 7 sekunder (FDA K253911, via notat 01) [8]. Vi må kjøpe CE-merket hyllevare.

| Produkt | Hva det er | Regulatorisk | Pris (kjøp) | Leasing 60 mnd* | Nordisk kanal |
|---|---|---|---|---|---|
| **Canfield VECTRA WB360** | 46 stereokamerapoder gir én 3D-modell av hele huden i ett opptak. Kryss-polarisert og upolarisert LED-blits. Programvaren DermaGraphix gir føflekkart og oppfølging. Krav: Windows 11 Pro-arbeidsstasjon, kablet 1 Gbps (ikke Wi-Fi) og ca. 1,5 GB per opptak [2] | AI-modulen **DEXI** er CE/MDR klasse IIb i EU [2] | 2,5–4,0 MNOK (mid 3,2). Estimat (egen vurdering), tilsvarer USD 250–400k | ca. 64 000–100 000 kr/mnd | Canfield selger direkte. Ingen norsk distributør er bekreftet |
| Canfield VECTRA WB180 / IntelliStudio | Enklere 3D-variant med færre poder, og et automatisert 2D-fotostudio | Som over (DEXI). Verifiseres | WB180 1,2–2,0 MNOK. IntelliStudio 0,5–0,9 MNOK. Estimat (egen vurdering) | ca. 12 000–50 000 kr/mnd | Som over |
| **FotoFinder ATBM master** | «AI-støttet total body dermoscopy». Totobservasjon i to trinn med oversiktsbilder og dermatoskopi. Bodyscan fargekoder nye, endrede og uendrede lesjoner. AIMEE og Moleanalyzer pro er integrert [3] | Firmaet er MDR-sertifisert (TÜV SÜD, 2023) og har ISO 13485. AI-programvaren for dermatoskopi og helkroppskartlegging er **klasse IIa** [4] | 0,48–0,86 MNOK (mid 0,65) inkl. Medicam 1000s. Estimat (egen vurdering), tilsvarer EUR 45–80k | ca. 12 000–22 000 kr/mnd | FotoFinder (Tyskland) via distributør. **Norsk referanse:** Dr.Dropin bruker FotoFinder i Oslo, Bergen og Stavanger (1 995 kr per første konsultasjon) [30] |
| FotoFinder vexia | Kompakt videodermatoskop og mobil arbeidsstasjon (4K). «Guided Dermoscopy» gir standardiserte oversiktsbilder av hele kroppen. AIMEE gir sanntidsskår per lesjon [5] | MDR-sertifisert. Klassen er ikke oppgitt for produktet [5] | 0,22–0,32 MNOK. Estimat (egen vurdering) | ca. 5 500–8 000 kr/mnd | Som over |
| Miravex (Antera 3D) | 3D-kamera for små hudområder (pigment og tekstur). **Ikke** helkropp | CE (klasse ikke verifisert) | ca. 0,1–0,15 MNOK. Estimat (egen vurdering) | – | Irland. Ikke relevant for hovedflyten |

\*Leasing: 60 måneder, ca. 7,5 % rente, gir en månedsfaktor på ca. 2,0 % av kjøpesummen (estimat, egen vurdering). Mva på leien kommer i tillegg og er ikke fradragsberettiget.

**AI-hudanalyse (programvare):**

| Produkt | Funksjon | CE/MDR | Prismodell |
|---|---|---|---|
| **Skin Analytics DERM** (UK) | Autonom triage av lesjoner med dermatoskop. Brukes hos 40+ NHS-partnere, Bupa og Vitality. Oppgir 98 % sensitivitet for alle hudkreftformer og 99,9 % NPV for melanom [6] | «Only Class III CE-marked AI medical device for skin cancer» [6] | Ikke offentlig. Avtale per partner. Vi anslår 50–150 kr per vurdert lesjon (estimat) |
| FotoFinder Moleanalyzer pro / AIMEE | Skår per lesjon i dermatoskopibildet, integrert i ATBM og vexia [3][5] | Klasse IIa [4] | Lisens sammen med system. Vi anslår 15–30 kNOK per rom per år (estimat) |
| Canfield DEXI | Dermatoskopibasert AI i DermaGraphix [2] | Klasse IIb (EU) [2] | Med i WB360-avtalen (verifiseres) |
| DermTech (USA) | Genomisk «tape-strip»-test | Ikke CE-merket så vidt vi kjenner til. Selskapet begjærte Chapter 11 i 2024 (egen kunnskap, ikke verifisert i denne runden) | Ikke aktuelt |

### 3.2 Digitale og analoge dermatoskop

| Produkt | Type | Klasse (typisk) | Pris |
|---|---|---|---|
| FotoFinder Medicam 1000s | Digitalt videodermatoskop, del av ATBM | Del av MDR-sertifisert system [3][4] | Med i ATBM-prisen. Separat 0,1–0,2 MNOK (estimat, egen vurdering) |
| Heine DELTA 30 / NC2 | Analoge, polarisert og upolarisert | Klasse I (typisk) | DELTA 30 ca. 14 kNOK, NC2 ca. 8–11 kNOK. Estimat (egen vurdering) |
| DermLite DL5 / handyscope (iPhone) | Håndholdt. Kan kobles til telefon for teledermatologi. Selges også av FotoFinder [7] | Klasse I (typisk) | DL5 ca. 13 kNOK, handyscope ca. 12–15 kNOK. Estimat (egen vurdering) |

### 3.3 12-kanals hvile-EKG og AI-tolkning

| Produkt | Tolkning | Pris (UK-listepris omregnet) | Kilde |
|---|---|---|---|
| seca CardioPad-2 (berøringsskjerm, Wi-Fi) | «Advanced interpretation» | £2 838 = **36 440 kr** | [10] |
| seca CT8000p-2 | «Advanced interpretation» | £3 216 = 41 290 kr | [10] |
| Welch Allyn ELI 280 | Ikke oppgitt i listen (VERITAS-algoritme, egen kunnskap) | £3 550 = **45 580 kr** | [10] |
| Welch Allyn ELI 230 | Ikke oppgitt | £1 407 = 18 070 kr | [10] |
| GE MAC 2000 / MAC 5 (12SL) | Ja | 50–140 kNOK. Estimat (egen vurdering) | – |
| Philips PageWriter TC35/TC50 (DXL) | Ja | 70–120 kNOK. Estimat (egen vurdering) | – |
| Schiller CARDIOVIT FT-1 / Cardioline touchECG | Ja | 25–65 kNOK. Estimat (egen vurdering) | – |
| MESI mTABLET 12-kanals EKG (trådløs modul) | Modul på samme nettbrett som ABI/PWV [19] | Inngår i MESI-pakken (se 3.4) | [19] |

Tolkende EKG er normalt MDR klasse IIa (egen vurdering, verifiseres mot samsvarserklæringen).

Sky-baserte AI-EKG-tjenester er Philips Cardiologs, Idoven og PMcardio. De er CE-merket, men klassen må verifiseres før kjøp. Vi trenger dem ikke i år 1. Innebygd algoritme og legevurdering er nok.

### 3.4 Blodtrykk på fire lemmer (ABI) og arteriell stivhet (PWV)

| Produkt | Måler | Pris | Merknad |
|---|---|---|---|
| **MESI mTABLET ABI (+PWV, TBI)** (Slovenia) | Automatisk ABI, tå-arm-indeks (TBI), PWV/«arteriealder», SpO₂, BT og 12-kanals EKG, alt på samme plattform [19] | ABI+PWV 64–97 kNOK. Estimat (egen vurdering) | Modulært, trådløst og skybasert. Én dataflyt |
| **boso ABI-system 100 PWV** (Tyskland) | Samtidig oscillometrisk BT på fire lemmer, ABI og PWV | 43–64 kNOK. Estimat (egen vurdering) | Ligner Nekos benk mest (mansjetter på armer og ankler) |
| Huntleigh Dopplex ABIlity (UK) | Automatisk ABI | 64–90 kNOK. Estimat (egen vurdering). Huntleigh-doppler-prober koster £365 = 4 690 kr [16] | Alternativ |
| SphygmoCor XCEL (CardieX) | Karotis-femoral PWV (gullstandard) og sentralt BT | 200–300 kNOK. Estimat (egen vurdering) | Bare Premium |
| Arteriograph (TensioMed) / Mobil-O-Graph (I.E.M.) | Mansjettbasert PWV og AIx / 24-t BT med PWA | 64–97 / 38–54 kNOK. Estimat (egen vurdering) | Alternativer |

Blodtrykksapparater er normalt MDR klasse IIa (typisk, verifiseres). De skal kontrolleres og vedlikeholdes etter produsentens anvisning, jf. håndteringsforskriften §§ 7–17 [42].

### 3.5 Kroppssammensetning, høyde/vekt, gripestyrke og spirometri

| Produkt | Pris | Kilde / merknad |
|---|---|---|
| **seca mBCA Pro** (medisinsk BIA, toppmodell) | fra £8 502 = **109 160 kr** | [12] |
| seca mBCA Alpha | £6 475 = 83 140 kr | [12] |
| seca mBCA Go (bærbar) | £2 716 = 34 870 kr | [12] |
| InBody 970 / 770 / 570 | 250–350 / 150–220 / 80–120 kNOK. Estimat (egen vurdering) | Segmental analyse og visceralt fett. Pris ikke offentlig |
| **seca 285** målestasjon (trådløs vekt klasse III og høydemåler) | £1 338 = **17 180 kr** | [11] |
| seca 287 (ultralyd-høydemåling) | £1 540 = 19 770 kr | [11] |
| seca 213 høydemåler | £88 = 1 130 kr | [17] |
| **Jamar hydraulisk dynamometer** | $370 = **3 670 kr** | [18] |
| KERN MAP / Jamar Smart (digital) | 3–9 kNOK. Estimat (egen vurdering) | Digital overføring |
| **Vitalograph Micro** spirometer | £808 = **10 370 kr** | [13] |
| MIR Spirobank / Vitalograph Pneumotrac | 13–32 kNOK. Estimat (egen vurdering). En MIR-turbin koster £300 = 3 850 kr [13] | |

Vekter som brukes til medisinske formål, må være ikke-automatiske vekter i nøyaktighetsklasse III etter NAWI-direktivet 2014/31/EU. Intervallet for kontroll må avklares med Justervesenet.

Spirometri tar 5–10 minutter, og Neko har det ikke i sin flyt [notat 01]. Vi tilbyr det bare til utvalgte kunder (røykere og personer med symptomer).

### 3.6 Øye

| Produkt | Funksjon | Regulatorisk | Pris |
|---|---|---|---|
| **Optomed Aurora IQ** (Finland) | Håndholdt funduskamera, ikke-mydriatisk | CE i EU, FDA-klarert og lisensiert i Canada (klasse ikke oppgitt) [20] | Fullt sett **$8 895 = 88 150 kr**. Retinasett $8 595 = 85 180 kr [22] |
| Optomed Aurora AEYE | Samme kamera med AI for diabetisk retinopati. Sensitivitet 92–93 %, spesifisitet 89–94 %, svar på <60 s. FDA K240058 [21] | CE-status for AI-delen er ikke oppgitt [21] | «Ingen oppstartskostnad, fast månedspris». Pris ikke oppgitt [21][22] |
| Topcon NW500 / Maestro2 | Helautomatisk fundus / OCT og fundus | CE | 190–270 / 375–480 kNOK. Estimat (egen vurdering) |
| Eyenuk EyeArt, RetinaLyze, Thirona | AI-tolkning av fundusbilder | CE (klasse verifiseres) | Per undersøkelse, 30–100 kr. Estimat (egen vurdering) |
| **iCare IC200 / IC100** (Finland) | Rebound-tonometer. Smertefritt, minimal opplæring [23] | CE (klasse IIa, typisk) | IC100 ca. 32 kNOK, IC200 ca. 54 kNOK. Estimat (egen vurdering). Pris oppgis via distributør [23] |
| Luftpuff-tonometer (NIDEK, Topcon, Reichert) | Det Neko bruker [notat 01] | CE | 75–110 kNOK. Estimat (egen vurdering) |

Neko har ikke retinafoto [notat 01]. Det er en mulig differensiering for oss, men den krever en avtale med en øyelege om tolkning av bildene.

### 3.7 Blod: hurtigtest på stedet (POC) eller laboratorium

**Regulatorisk ramme (fra notat 02):**
- Et eget laboratorium krever godkjenning fra Helsedirektoratet (FOR-2000-12-01-1276 § 6) og en legespesialist i faget (§ 5). Unntaket er hvis laboratoriet er en «lite vesentlig del» av tjenesten (§ 2) [43].
- POC holdes derfor lite, med ekstern kvalitetskontroll hos Noklus (10–30 kNOK per år).

| Løsning | Analyser | Utstyrspris | Pris per test |
|---|---|---|---|
| **Abbott Afinion 2** | HbA1c, lipidpanel og CRP på 3–8 min per kassett. Opprinnelig utviklet av Axis-Shield i Oslo (egen kunnskap) | 60–80 kNOK per stk. Estimat (egen vurdering) | HbA1c 90–130, lipid 120–180, CRP 60–90 kr. Estimat (egen vurdering) |
| HemoCue Hb 301 / HbA1c 501 (Sverige) | Hemoglobin / HbA1c | ca. 5 / 25 kNOK. Estimat (egen vurdering) | 10–60 kr. Estimat (egen vurdering) |
| Cholestech LDX (Abbott) | Lipider og glukose | 20–30 kNOK. Estimat (egen vurdering) | 150–200 kr. Estimat (egen vurdering) |
| **Fürst Medisinsk Laboratorium** | Fullt panel (35–50 markører). Svar 1–2 dager. Henteservice finnes [26] | – | Ikke publisert. **500 / 900 / 1 500 kr per panel** (lav/mid/høy) til full pris uten refusjon. Estimat (egen vurdering). +3,6 % fra 1.1.2027 [24] |
| Sykehuslaboratorier (OUS, Diakonhjemmet, Lovisenberg) | Reserveleverandør via oppdragsanalyser | – | Må forespørres |
| Unilabs Norge | Nettstedet viser radiologi, mammografi og miljølab, ikke laboratoriemedisin [27] | – | Trolig ikke aktuelt |

**Om Fürst:** Oppdragsanalyser er analyser «som ikke betales av det offentlige». Fürst nevner bedriftshelsetjeneste, legemiddelfirma og forskning, men ikke private klinikker eksplisitt [25]. Vi må få bekreftet skriftlig at vi kan kjøpe til full pris uten refusjon.

**Refusjon er politisk usikker.** Staten utbetaler ca. 319 MNOK i året i laboratorierefusjon for prøver rekvirert av helprivate [28]. Vi budsjetterer uten refusjon (notat 02).

**Kapasitet på POC:** Med ca. 4 kunder i timen og 3 kassetter à ca. 5 min trengs ca. 60 analyseminutter i timen. Vi trenger derfor **2 Afinion 2** (estimat, egen vurdering).

**Utstyr til prøvetaking:**

| Utstyr | Valg | Pris | Kilde |
|---|---|---|---|
| Prøvetakingsstol | Medisave Select / Seers Medicare elektrisk / Plinth 2000 med tilt | £507 / £1 533 / £2 377 = **6 510 / 19 680 / 30 520 kr** | [14] |
| Medisinkjøleskap med logging | Haier 130 L / CoolMed 144 L / CoolMed 300 L | £1 300 / £1 460 / £2 090 = **16 690 / 18 750 / 26 840 kr** | [15] |
| Sentrifuge (Hettich EBA 200-klasse) | 1 stk (Premium 2) | 13–21 kNOK. Estimat (egen vurdering) | – |
| Undersøkelsesbenk (skannerom) | Seers Medicare 2-seksjon med elektrisk rygg | fra £1 200 = **15 410 kr** | [16] |

### 3.8 Egen skannekapsel à la Neko: grovt kostnadsoverslag

Komponentene er modellert etter Derma-2, Spectrum-2 og Echo-2 slik de er beskrevet i FDA-sammendragene (notat 01) [8]. Alle priser er **estimat (egen vurdering)**.

| Komponent | Antall | Enhetspris | Sum |
|---|---|---|---|
| Maskinsynkameraer 20–45 MP med objektiv (Basler, Lucid, Teledyne FLIR) | 24 | 25 000 | 600 000 |
| ToF-dybdekameraer | 9 | 20 000 | 180 000 |
| Termokameraer i FLIR A50-klassen (Neko bruker 12) | 12 | 45 000 | 540 000 |
| LED-moduler, kryss-polarisert og synkronisert blits | 24 | 8 000 | 192 000 |
| mm-bølge-radar 60 GHz (TI/Infineon) for puls og respirasjon | 4 | 10 000 | 40 000 |
| Laser-Doppler-vibrometer (som Echo-2) | 1 | 150 000 | 150 000 |
| Kabin og mekanikk (glass/aluminium, ventilasjon, universell utforming) | 1 | 900 000 | 900 000 |
| GPU-servere (2) og 100 TB lagring | – | – | 450 000 |
| Kabling, synkronisering, nettverk og UPS | – | – | 150 000 |
| **Maskinvare per prototyp** | | | **ca. 3,2 MNOK (spenn 2–5)** |
| Utvikling: 8–12 ingeniører i 18–24 mnd (rekonstruksjon, kalibrering, lesjonsdeteksjon) | | | 20–45 MNOK |
| MDR: ISO 13485, klinisk evaluering, IEC 60601-testing og teknisk fil hos teknisk kontrollorgan | | | 3–8 MNOK, 18–30 mnd (notat 02 anslår 1,5–4 MNOK bare for programvaren) |
| **Totalt program til første CE-merkede kapsel** | | | **ca. 25–60 MNOK** |
| Seriepris ved 10 eller flere kapsler | | | 1,2–2,0 MNOK per stk |

**Konklusjon:** Programmet koster like mye som 8–20 VECTRA WB360. Det gir mening først når vi har flere klinikker og egne data å trene på. Det samsvarer med notat 01.

### 3.9 IT

#### 3.9.1 Journalsystem (EPJ) og helsenettet

| System | Målgruppe | Pris | Oppstart | Integrasjoner | Kilde |
|---|---|---|---|---|---|
| **WebMed** | Fastleger og spesialister | Per lisens og mnd: 2 950 (12 mnd forskudd) til 3 350 for fastlege, 3 500 til 3 900 for avtalespesialist. Lisensen dekker også vikarer og assistenter | 25 000 kr (1–7 brukere) / 50 000 kr (8–14) | Timebok med timebestilling, e-resept, dialog via Helsenorge, lab-integrasjoner, kjernejournal, HELFO-oppgjør og drift i Norge. HelseID er ikke nevnt eksplisitt | [31] |
| **Pridok** | Leger, spesialister og fysioterapeuter | 2 593 per lege og mnd, 3 383 for avtalespesialist. Helsesekretærer og vikarer er gratis | Konvertering 16 970, oppstart 11 320–16 970 | Nettleserbasert, ingen serverkostnad. **Krever** eget abonnement på Norsk helsenett og virksomhetssertifikat fra Buypass | [32] |
| Aidn | Kommunal helse og omsorg (startet 2021) | Ikke oppgitt | – | Pasient- og pårørendeinnsyn, skjema før time | [33] |
| EG Infodoc (Plenario) | Private spesialister og klinikker | Ikke oppgitt | – | Produktside hos EG | [34] |
| CGM | Fastleger | Ikke oppgitt. Indikativt 1 500–3 500 kr per bruker og mnd | – | – | Notat 02 |
| DIPS Arena | Sykehus | Ikke relevant | – | – | – |

**Norsk helsenett (via EPJ og HelseID):**
- Prismodellen for 2027 gir **1 525 kr/mnd** i omsetningstrinnet 15–40 MNOK.
- Over 40 MNOK stiger prisen til **9 003 kr/mnd** [35].

#### 3.9.2 Timebestilling og betaling

Regnestykket gjelder én transaksjon på 3 990 kr. Gebyrene er listepriser hentet 12.12.2026.

| Løsning | Listepris | Kostnad per skann | Kilde |
|---|---|---|---|
| Stripe nett (norske/EU-kort) | 2,4 % + 2 kr. UK/internasjonale kort 3,25 % + 2 kr | **97,76 kr** | [37] |
| Stripe Terminal (EØS/UK) | 1,4 % + 1 kr. Leser fra 590 kr | 56,86 kr | [37] |
| Vipps betalingslenke | 2,49 % + 1 kr | **100,35 kr** | [36] |
| Vippskassa (på stedet) | 1,75 % | 69,83 kr | [36] |
| Adyen kort | $0,13 + IC++ + 0,60 %. Ingen månedsavgift, men minstefaktura etter bransje | ca. 35–45 kr. Estimat: IC++ ca. 0,3–0,5 % | [38] |
| **Adyen Vipps** | $0,13 + 1,40 kr + IC++ | ca. 15–25 kr. Estimat | [38] |

Ved 8 000 skann i året koster Stripe ca. 0,78 MNOK, mens Adyen koster ca. 0,2–0,35 MNOK.

#### 3.9.3 Sky og dataplattform

- **Region:** Azure har både **Norway East** og **Norway West**. Norway East har tilgjengelighetssoner (GA) [39]. Primærdrift legges i Norway East og katastrofegjenoppretting (DR) i Norway West.
- **Arkitektur:**
  - EPJ er den juridiske journalen (pasientjournalforskriften [44], hpl. §§ 39–40).
  - Utstyret leverer PDF, XML eller DICOM til en integrasjonsmotor, for eksempel NextGen Connect/Mirth eller Azure Integration Services.
  - Data lagres i en FHIR-database og i Postgres.
  - Legen får et eget dashbord for gjennomgang.
  - Appen viser bare resultater legen har godkjent. Den regner ikke ut egne risikoskårer, slik at den holdes utenfor MDR regel 11. Dashbordet for egne ansatte kan vurderes under unntaket for helseinstitusjoner i MDR art. 5(5) (notat 02).
- **Datavolum:**
  - WB360 gir ca. 1,5 GB per opptak [2]. Ved 8 000 skann blir det ca. 12 TB i året.
  - ATBM gir anslagsvis 0,2–0,5 GB per kunde (estimat).
  - Lagring og beregning koster 20–40 kNOK/mnd ved Standard (estimat, egen vurdering).
- **Kontraktskrav til alle utstyrsleverandører:** dokumentert eksport (DICOM, HL7 eller FHIR) eller API. Vi skal ikke låses til proprietære bildeformater.

#### 3.9.4 Egen pasientapp

| Element | Innhold |
|---|---|
| Funksjoner i MVP | Pålogging med BankID (via Criipto eller Signicat), timebestilling og forhåndsbetaling (Adyen/Vipps), helseskjema og samtykke, resultater med legens kommentar, trendgrafer, meldinger, forhåndskjøp av neste års skann og deling med fastlegen via EPJ |
| Teknologi | React Native eller Flutter med backend på Azure Norway East |
| Team (estimat, egen vurdering) | 1 produktleder, 1 designer, 2 mobil/frontend, 2 backend, 0,5 QA og 0,5 sikkerhet/DevOps, til sammen ca. 7 årsverk |
| Kostnad til MVP (estimat, egen vurdering) | 6–8 mnd. Internt: 7 × ca. 1,1 MNOK (inkl. sosiale kostnader) × 0,6 år ≈ **4,5 MNOK**. Byrå: 3 000–4 500 t × 1 200–1 600 kr ≈ 3,6–7,2 MNOK |
| Videre drift | 3–6 MNOK i året (personell, se bemanningsnotatet) |

#### 3.9.5 Enheter, nettverk og sikkerhet

| Post | Valg | Pris |
|---|---|---|
| Nettbrett (innsjekk, samtykke, personale) | iPad Air 11", 128 GB: 9 990 kr inkl. mva = **7 992 kr eks.** | [40] |
| Kiosk og stativ | Gulv- eller veggstativ | 4–25 kNOK. Estimat (egen vurdering) |
| Legerom (3) | Bærbar PC, 55–65" skjerm og kamera | ca. 35 kNOK per rom. Estimat (egen vurdering) |
| Nettverk | Brannmur (FortiGate-klassen), switcher, Wi-Fi 6E, rack og UPS. Egne VLAN for medisinsk utstyr, kliniske maskiner og gjester. 1 Gbps kablet til TBP [2] | 120–300 kNOK. Estimat (egen vurdering) |
| Linje | 1 Gbit symmetrisk fiber med 5G-reserve | 5–8 kNOK/mnd. Estimat (egen vurdering) |
| Sikkerhet | M365 Business Premium/E3, Intune, Defender og SIEM. DPIA, gap-analyse mot Normen v7.1 og pen-test før første pasient | Lisenser 80–250 kNOK/år (estimat). DPIA, gap og pen-test 150–600 kNOK (notat 02) [45] |

---

## 4. Tre konfigurasjoner per skannerom

Beløp i NOK eks. mva per rom. **(k)** = kildebelagt pris, **(e)** = estimat (egen vurdering).

| Post | **Lean** | **Standard** | **Premium** |
|---|---|---|---|
| Helkroppsfoto | FotoFinder vexia med Guided Dermoscopy og AIMEE: 268 000 (e) | **FotoFinder ATBM master med Medicam 1000s og Moleanalyzer pro: 700 000 (e)** | Canfield VECTRA WB360 med DermaGraphix og DEXI: 3 200 000 (e) |
| Dermatoskop | DermLite DL5: 12 900 (e) | Heine DELTA 30: 13 950 (e) | Digitalt dermatoskop eller handyscope: 25 000 (e) |
| EKG | seca CardioPad-2: 36 440 (k) | Welch Allyn ELI 280: 45 580 (k) | GE MAC 5 med 12SL: 120 000 (e) |
| BT, ABI og PWV | boso ABI 100 PWV: 54 000 (e) | MESI mTABLET ABI, PWV og TBI: 80 000 (e) | boso ABI 100: 54 000 (e) og SphygmoCor XCEL: 250 000 (e) |
| SpO₂ og vitale tegn | 5 000 (e) | 8 000 (e) | 10 000 (e) |
| Benk | Seers Medicare: 15 410 (k) | Elektrisk benk: 30 000 (e) | Premium-benk: 50 000 (e) |
| Arbeidsstasjon og skjerm | 25 000 (e) | 35 000 og 55" veggskjerm 15 000 (e) | Win 11 Pro-arbeidsstasjon 45 000 og 65" veggskjerm 20 000 (e) |
| iPad Air | 7 992 (k) | 7 992 (k) | 7 992 (k) |
| Romtilpasning og diverse | 15 000 (e) | 20 000 (e) | 100 000 (e). Strøm, kjøling og 1 Gbps for WB360 |
| **Sum per rom** | **≈ 440 000** | **≈ 956 000** | **≈ 3 882 000** |
| Kundeopplevelse | Manuelle oversiktsbilder. Sykepleier bruker ca. 10 min mer | Automatisk kart over hele kroppen, AI i klasse IIa og sporing av endringer over tid | 3D-avatar av hele kroppen på sekunder, «Neko-følelse» |

**Felles stasjoner for hele klinikken:**

| Post | Lean | Standard | Premium |
|---|---|---|---|
| Kroppssammensetning | seca mBCA Alpha: 83 140 (k) | seca mBCA Pro: 109 160 (k) | 2 × mBCA Pro: 218 320 (k) |
| Høyde og vekt | seca 285: 17 180 (k) | seca 285: 17 180 (k) | 2 × seca 287: 39 540 (k) |
| Gripestyrke | 2 × Jamar: 7 340 (k) | 2 × Jamar: 7 340 (k) | 2 × Jamar og Jamar Smart: 15 340 (k/e) |
| Øye | iCare IC100: 32 200 (e) | iCare IC200: 53 650 (e) og **Optomed Aurora IQ: 88 150 (k)** | Luftpuff-tonometer: 90 000 (e) og Topcon NW500: 220 000 (e) |
| Spirometri | – | Vitalograph Micro: 10 370 (k) | Pneumotrac eller MIR: 32 100 (e) |
| POC-blod | 1 × Afinion 2: 70 000 (e) og HemoCue: 5 140 (e) | 2 × Afinion 2: 140 000 (e) og HemoCue: 5 140 (e) | 3 × Afinion 2: 210 000 (e) og HemoCue: 5 140 (e) |
| Prøvetakingsstoler (2) | Select: 13 020 (k) | Seers el.: 39 360 (k) | Plinth 2000: 61 040 (k) |
| Sentrifuge | 16 100 (e) | 16 100 (e) | 32 200 (e) |
| Kjøleskap | Haier 130 L: 16 690 (k) | CoolMed 144 L: 18 750 (k) | CoolMed 300 L: 26 840 (k) |
| Labbenk, stikkavfall og diverse | 30 000 (e) | 40 000 (e) | 60 000 (e) |
| **Sum felles** | **≈ 291 000** | **≈ 545 000** | **≈ 1 011 000** |

---

## 5. Total CAPEX for klinikk med 3 skannerom

| Post | Lean | **Standard** | Premium |
|---|---|---|---|
| 3 skannerom | 1 319 000 | **2 867 000** | 11 646 000 |
| Felles stasjoner | 291 000 | **545 000** | 1 011 000 |
| IT, nettverk og publikumsflater (e) | 400 000 | **650 000** | 1 000 000 |
| Installasjon, frakt og opplæring, 8 % av utstyr (e) | 129 000 | **273 000** | 1 013 000 |
| App og dataplattform, MVP (e) | 1 500 000 (web-portal og EPJ-booking) | **4 500 000** (egen app) | 8 000 000 (app, 3D-visning og dataplattform) |
| Buffer 10 % | 364 000 | **883 000** | 2 267 000 |
| **Sum eks. mva** | **≈ 4,0 MNOK** | **≈ 9,7 MNOK** | **≈ 24,9 MNOK** |
| Ikke-fradragsberettiget mva, 25 % av innkjøpt utstyr, IT og installasjon* | +0,53 | **+1,08** | +3,67 |
| **Sum inkl. mva (reell kostnad)** | **≈ 4,5 MNOK** | **≈ 10,8 MNOK** | **≈ 28,6 MNOK** |
| Spenn (lav–høy, estimat) | 3,2–5,5 | 8,0–13,0 | 20–34 |
| Leasing av maskinvare og IT, 60 mnd, ca. 7,5 % (e) | ca. 54 000/mnd | **ca. 109 000/mnd** (1,3 MNOK/år) | ca. 367 000/mnd (4,4 MNOK/år) |
| Kapitalkostnad for maskinvare per skann (5 år, 8 000 skann/år, inkl. mva) | ca. 67 kr | **ca. 135 kr** | ca. 460 kr |

\*Programvaren er forutsatt utviklet av egne ansatte, og lønn har ikke mva. Kjøper vi fra byrå, kommer det 25 % i tillegg.

**Tillegg til Standard (opsjon i år 2):** Én felles VECTRA WB360 som «signaturkapsel» koster ca. 3,3 MNOK eks. mva, ca. 4,2 MNOK inkl. mva, og ca. 0,3 MNOK i året i service (estimat).

---

## 6. Årlige servicekontrakter og drift (eks. mva)

| Post | Lean | **Standard** | Premium | Grunnlag |
|---|---|---|---|---|
| TBP: service og programvare | 60 000 | **150 000** | 900 000 | ca. 7–9 % av kjøpesum. Estimat (egen vurdering) |
| AI-hudanalyse (Moleanalyzer, DEXI, DERM-pilot) | 0 | **75 000** | 225 000 | Estimat (egen vurdering) |
| EKG, BT, ABI og PWV: service, programvare og kalibrering | 30 000 | **45 000** | 120 000 | Estimat. Håndteringsforskriften §§ 7–17 [42] |
| Måle- og øyestasjon: kalibrering og kontroll av vekt | 15 000 | **30 000** | 60 000 | Estimat (egen vurdering) |
| Noklus og POC-service | 15 000 | **25 000** | 35 000 | Notat 02: 10–30 kNOK |
| EPJ (4–6 lisenser) | 125 000 (Pridok) | **150 000** | 250 000 | [31][32] |
| Norsk helsenett | 18 300 | **18 300** | 108 000 | [35]. Premium-volum kan passere 40 MNOK i omsetning |
| Azure (Norway East/West) | 120 000 | **300 000** | 600 000 | Estimat (egen vurdering) |
| M365, MDM, EDR og SIEM | 80 000 | **150 000** | 250 000 | Estimat (egen vurdering) |
| Årlig pen-test og revisjon | 100 000 | **150 000** | 250 000 | Estimat. Notat 02 |
| BankID-pålogging | 30 000 | **60 000** | 100 000 | Estimat (egen vurdering) |
| Fiber og 5G-reserve | 60 000 | **80 000** | 100 000 | Estimat (egen vurdering) |
| **Sum** | **≈ 0,65 MNOK** | **≈ 1,23 MNOK** | **≈ 3,0 MNOK** | |

**Merknader:**
- Programvaretjenester kjøpt fra utlandet, som Azure, kan utløse snudd avregning (mval. § 3-30). For oss blir kostnaden da reelt 25 % høyere. Dette må verifiseres med revisor.
- Betalingsgebyrer er unntatt fra mva.

---

## 7. Forbruksmateriell og variable kostnader per skann

| Post | Lav | Mid | Høy | Merknad |
|---|---|---|---|---|
| Dermatoskopi (væske, desinfeksjon, hette) | 5 | 8 | 10 | Estimat (egen vurdering) |
| EKG (10 elektroder og hudpreparat) | 15 | 20 | 25 | Estimat (egen vurdering) |
| BT- og ABI-mansjetter (trekk og desinfeksjon) | 5 | 8 | 10 | Estimat (egen vurdering) |
| Kroppssammensetning og vekt (våtservietter) | 2 | 3 | 5 | Estimat (egen vurdering) |
| Tonometer (iCare-probe, 1 per kunde) | 0 | 10 | 20 | Luftpuff = 0. Estimat (egen vurdering) |
| Lesing av fundusbilder (AI eller øyelege) | 0 | 50 | 100 | Estimat (egen vurdering) |
| POC: HbA1c, lipider og CRP | 0 | 330 | 400 | Lav = uten POC. Estimat (egen vurdering) |
| Venøs prøvetaking (nål, 3–4 rør, holder, plaster, hansker) | 40 | 55 | 70 | Estimat (egen vurdering) |
| **Laboratoriepanel (Fürst, full pris)** | 500 | 900 | 1 500 | Estimat. Må forhandles [24][25] |
| Laken, kappe og vask | 15 | 25 | 40 | Estimat (egen vurdering) |
| Generell desinfeksjon | 5 | 10 | 15 | Estimat (egen vurdering) |
| AI-hudanalyse per lesjon (DERM) | 0 | 50 | 150 | Estimat (egen vurdering) |
| Lagring og beregning i skyen | 5 | 10 | 15 | Estimat (egen vurdering) |
| Betalingsgebyr | 35 | 70 | 100 | [36][37][38] |
| **Sum per skann** | **≈ 630 kr** | **≈ 1 550 kr** | **≈ 2 460 kr** | |

Ved mid-nivå er variabel kostnad ca. 39 % av en pris på 3 990 kr. Ved 8 000 skann i året blir det ca. 12,4 MNOK. **Laboratoriepanelet utgjør 58 % av den variable kostnaden.** Et presist og evidensbasert panel med 25–35 markører i stedet for 50 eller flere er derfor den viktigste økonomiske beslutningen i dette domenet.

---

## 8. Anbefaling til founder

1. **Vi velger Standard.** Det koster 9,7 MNOK eks. mva og ca. 10,8 MNOK inkl. mva, med 10 % buffer.
   - FotoFinder ATBM master i alle tre rom. Den er godt utprøvd i Norge (Dr.Dropin), har AI i MDR klasse IIa og gir dermatoskopisk oppfølging over tid, som er det klinisk mest verdifulle.
   - Prisen er ca. 1/5 av VECTRA WB360 per rom.
   - 3D-«wow» lager vi som ikke-diagnostisk visualisering i appen, bygget på målingene våre.
2. **Utstyr per rom:**
   - Welch Allyn ELI 280 (eller GE MAC 2000) med innebygd tolkning.
   - MESI mTABLET med ABI, PWV og TBI. Den gir én trådløs dataflyt, og EKG-modulen er en mulig erstatning for ELI 280 hvis integrasjonen er bedre.
   - Elektrisk benk, DELTA 30 og en 55" skjerm for gjennomgang.
3. **Felles stasjon** med seca mBCA Pro, seca 285, Jamar, iCare IC200 og Optomed Aurora IQ. Fundusbildene tolkes av en øyelegepartner. Vi velger to nordiske leverandører (iCare og Optomed) for kort vei til support.
4. **Blodprøver:**
   - **2 × Afinion 2** for HbA1c, lipider og CRP i samme besøk, med Noklus.
   - Utvidet panel med 25–35 markører fra Fürst, med svar i appen innen 48 timer.
   - Vi forhandler en fastpris per panel med mål om **≤ 800 kr**.
   - Vi henter parallelt tilbud fra OUS, Diakonhjemmet og Lovisenberg om oppdragsanalyser som reserve.
5. **Vi bygger ikke egen skannekapsel** før vi har 3 eller flere klinikker. Fra år 2 setter vi av 1–2 MNOK til FoU på termografi og radar, så vi bygger datagrunnlaget.
6. **Opsjon i år 2:** Én felles VECTRA WB360, hvis kundeundersøkelser viser at 3D-avataren øker konverteringen med mer enn 10 %. Den koster ca. 4,2 MNOK inkl. mva.
7. **EPJ:** WebMed er standardvalget, fordi timebok, e-resept, Helsenorge, lab og kjernejournal er inkludert og driften skjer i Norge. Pridok er priskonkurrent. **API for appen er et absolutt krav** i et anbud på fire uker.
8. **Betaling:** Adyen, med kort, Vipps og terminal, for de laveste gebyrene. Stripe er reserve hvis minstefakturaen til Adyen er for høy.
9. **Sky og app:**
   - Azure Norway East som primærdrift og Norway West som DR.
   - Egen app (React Native) med et team på 7 og MVP klar til åpning. Den viser bare resultater legen har godkjent.
   - DPIA, gap-analyse mot Normen og pen-test er ferdig før første pasient.
10. **Finansiering:** Maskinvare og IT finansieres med 60 måneders leasing (ca. 109 000 kr/mnd), og appen med egenkapital. Vi ber om demo, referanser og tilbud fra FotoFinder, Canfield, MESI, boso, seca, Abbott, iCare og Optomed innen utgangen av januar 2027. Leveringstiden er 8–16 uker (estimat).

---

## 9. Risikoer og åpne spørsmål

| Risiko / spørsmål | Konsekvens | Tiltak |
|---|---|---|
| **TBP-prisene er ikke offentlige** (FotoFinder og Canfield) | ±40 % usikkerhet på den største posten | Tilbud fra begge innen januar 2027. Be om leasing fra leverandøren |
| **Laboratoriepris og leverandørrisiko.** Fürst publiserer ikke priser, og Unilabs ser ikke ut til å tilby laboratoriemedisin i Norge [25][27] | Den variable kostnaden kan svinge med ±600 kr per skann | Fastprisavtale, reserve hos sykehuslaboratorium, trimmet panel |
| Laboratorierefusjonen kan fjernes igjen [28] | Analysekostnaden kan øke for konkurrenter, ikke for oss (vi budsjetterer full pris) | Overvåkes (notat 02) |
| POC vokser til «laboratorievirksomhet» (FOR-2000-12-01-1276 §§ 2, 5, 6) [43] | Krav om godkjenning og spesialist | Hold POC til 3 analyser. Juridisk vurdering |
| Egen programvare blir medisinsk utstyr (MDR regel 11) | 1,5–4 MNOK og 18–30 mnd (notat 02) | Appen viser bare det legen har godkjent. Vurder unntaket i art. 5(5) for dashbordet |
| EPJ uten åpent API | Dobbeltregistrering, dårligere app | API er krav i anbudet. FHIR- eller HL7-eksport |
| Leverandørlåsing til proprietære bildeformater (DermaGraphix, FotoFinder) | Det blir dyrt å bytte system | Kontraktskrav om eksport. Egen kopi i Azure |
| Valuta: EUR og USD utgjør ca. 70 % av utstyret | ±5–10 % på CAPEX | Fastpris i NOK eller sikring ved bestilling |
| Mva og snudd avregning (mval. §§ 3-2 og 3-30) | +25 % på utstyr og utenlandske tjenester | Avklares med revisor. Vurder skille ut mva-pliktig virksomhet |
| Cybersikkerhet i medisinsk utstyr på Windows | Brudd på Normen eller GDPR | Segmentert VLAN, MDM, EDR og pen-test |
| Leverandørers levedyktighet (Aware gikk konkurs i 2026 [notat 01], DermTech Chapter 11) | Utstyr uten support | Velg etablerte leverandører. Krav om escrow eller eksport |
| EUs KI-forordning gjelder MDR-produkter fra 2.8.2028 (notat 02) | Nye krav til AI-hudanalyse | Krev at leverandøren dokumenterer etterlevelse |
| Neko etablerer seg i Norge (notat 01) | Press på «wow»-faktoren | Opsjonen på WB360 og en sterk app |
| **Åpne spørsmål** | | – Hva koster FotoFinder ATBM master og VECTRA WB360 med service i Norge?<br>– Kan Fürst fakturere en helprivat klinikk direkte uten refusjon?<br>– Hva er nøyaktig CE- og IVDR-klasse for Afinion-kassetter, iCare og seca mBCA? Verifiseres mot samsvarserklæringene.<br>– Hva er DERM-prisen per lesjon?<br>– Er Azure Health Data Services (FHIR) tilgjengelig i Norway East?<br>– Hva er intervallet for kontroll av vekter hos Justervesenet? |

---

## 10. Kilder

1. Norges Bank, valutakurser 11.12.2026 (via notat 01): https://data.norges-bank.no/api/data/EXR/B.USD+EUR+GBP+SEK.NOK.SP
2. Canfield Scientific, VECTRA WB360 (hentet 12.12.2026): https://www.canfieldsci.com/imaging-systems/vectra-wb360-imaging-system/
3. FotoFinder, ATBM master (hentet 12.12.2026): https://fotofinder.com/products/atbm-master
4. FotoFinder, MDR-sertifisering (hentet 12.12.2026): https://fotofinder.com/the-company/mdr
5. FotoFinder, vexia (hentet 12.12.2026): https://fotofinder.com/products/vexia
6. Skin Analytics, DERM (hentet 12.12.2026, nyeste nyhet datert 16.06.2026): https://skin-analytics.com/
7. FotoFinder, produktoversikt (hentet 12.12.2026): https://fotofinder.com/
8. FDA 510(k) K253911 Derma-2, sammendrag (20.05.2026, via notat 01): https://www.accessdata.fda.gov/cdrh_docs/pdf25/K253911.pdf
9. Internt notat 01 (Neko-gjennomgang), 02 (regulering) og 03 (lokaler): /home/user/session-multiplayer/venture/research/
10. Medisave UK, EKG-apparater (hentet 12.12.2026): https://www.medisave.co.uk/collections/ecg-machines
11. Medisave UK, seca-vekter (hentet 12.12.2026): https://www.medisave.co.uk/collections/seca-medical-scales
12. Medisave UK, kroppssammensetning (seca mBCA) (hentet 12.12.2026): https://www.medisave.co.uk/collections/body-mass-index-monitors-calculators
13. Medisave UK, spirometri (hentet 12.12.2026): https://www.medisave.co.uk/collections/spirometry
14. Medisave UK, prøvetakingsstoler (hentet 12.12.2026): https://www.medisave.co.uk/collections/phlebotomy-chairs
15. Medisave UK, medisinkjøleskap (hentet 12.12.2026): https://www.medisave.co.uk/collections/pharmacy-vaccine-fridges
16. Medisave UK, behandlingsstoler og benker, og doppler-prober (hentet 12.12.2026): https://www.medisave.co.uk/collections/treatment-room-chairs-stools og https://www.medisave.co.uk/collections/doppler
17. Medisave UK, høydemålere (hentet 12.12.2026): https://www.medisave.co.uk/collections/scales-measurement
18. Performance Health, Jamar hydraulisk dynamometer (hentet 12.12.2026): https://www.performancehealth.com/jamar-hydraulic-hand-dynamometer
19. MESI Medical, målinger (ABI, PWV, TBI, 12-kanals EKG) (hentet 12.12.2026): https://www.mesimedical.com/ og https://mesimedical.com/measurements/ankle-brachial-index
20. Optomed, produkter og regulatorisk status (hentet 12.12.2026): https://www.optomed.com/
21. Optomed, Aurora AEYE (hentet 12.12.2026): https://www.optomed.com/us/auroraaeye
22. Optomed, «Buy now»-priser (hentet 12.12.2026): https://www.optomed.com/us/buy-now
23. Icare Finland, tonometre og fundus (hentet 12.12.2026): https://www.icare-world.com/
24. Fürst, prisregulering 2027 (+3,6 %) (hentet 12.12.2026): https://www.furst.no/om-furst/nyhetsarkiv/prisregulering-i-samsvar-med-konsumprisindeksen-2027
25. Fürst, oppdragsanalyser (hentet 12.12.2026): https://www.furst.no/om-furst/oppdragsanalyser
26. Fürst, forside og henteservice (hentet 12.12.2026): https://www.furst.no/
27. Unilabs Norge, forside (hentet 12.12.2026): https://unilabs.no/
28. HOD, høringsnotat om laboratorierefusjon (5.11.2025): https://www.regjeringen.no/contentassets/666bef39e2ef40b1a558c586ae7c31e3/horingsnotat-laboratorierefusjon.pdf
29. Helfo, regelverk for private laboratorier 2026: https://www.helfo.no/Laboratorium-r%C3%B8ntgeninstitutt/regelverk-og-refusjon-for-private-laboratorium-og-rontgeninstitutt
30. Dr.Dropin, FotoFinder føflekkontroll (hentet 12.12.2026): https://drdropin.no/en/fotofinder
31. WebMed, priser (hentet 12.12.2026): https://webmed.no/priser
32. Pridok, priser (hentet 12.12.2026): https://www.pridok.no/priser
33. Aidn, forside (hentet 12.12.2026): https://aidn.no/
34. EG Infodoc, produktside (videresending fra infodoc.no, 12.12.2026): https://egsoftware.com/no/helse/eg-infodoc
35. NHN/Helsedirektoratet, anbefalt prismodell 2027 (via notat 02): https://www.helsedirektoratet.no/om-oss/rad-og-utvalg/nasjonalt-strategirad-for-digitalisering-i-helse-og-omsorgssektoren/_/attachment/inline/a264ee39-9cc1-424a-8108-425950e3110d:beeb3b8df2e2dbe367734d3d27f2b4e59f762ade/Vedlegg%204A%20Anbefaling%20til%20justert%20prismodell%20-%202027%20v1.2.pdf
36. Vipps MobilePay, priser (hentet 12.12.2026): https://vippsmobilepay.com/no/priser
37. Stripe Norge, priser (hentet 12.12.2026): https://stripe.com/no/pricing
38. Adyen, priser (hentet 12.12.2026): https://www.adyen.com/pricing
39. Microsoft Azure, geografier og regioner (hentet 12.12.2026): https://azure.microsoft.com/en-us/explore/global-infrastructure/geographies/
40. Apple Norge, iPad Air (hentet 12.12.2026): https://www.apple.com/no/shop/buy-ipad/ipad-air
41. Skatteetaten, Merverdiavgiftshåndboken, punkt 3-2.2 (via notat 02): https://www.skatteetaten.no/rettskilder/type/handboker/merverdiavgiftshandboken/merverdiavgiftshandboken-2024/M-3/M-3-2/M-3-2.2/
42. Forskrift om håndtering av medisinsk utstyr (FOR-2013-11-29-1373): https://lovdata.no/dokument/SF/forskrift/2013-11-29-1373
43. Forskrift om medisinsk laboratorie- og røntgenvirksomhet (FOR-2000-12-01-1276): https://lovdata.no/dokument/SF/forskrift/2000-12-01-1276
44. Pasientjournalforskriften (FOR-2019-03-01-168): https://lovdata.no/dokument/SF/forskrift/2019-03-01-168
45. Helsedirektoratet, Normen: https://www.helsedirektoratet.no/normen
46. Lov om medisinsk utstyr (LOV-2020-05-07-37): https://lovdata.no/dokument/NL/lov/2020-05-07-37
47. EU-kommisjonen, MDR/IVDR-oversikt: https://health.ec.europa.eu/medical-devices-new-regulations/overview_en
48. Forskrift om private laboratorier og røntgen (FOR-2003-06-27-959), lenket fra Helfo: https://lovdata.no/dokument/SF/forskrift/2003-06-27-959
