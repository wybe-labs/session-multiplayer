# Konsistensrapport v1.3 – KRINO

**Dato:** 13.12.2026
**Rolle:** Kritisk konsistensrevisjon etter at tre skribenter oppdaterte de avledede dokumentene fra v1.2 til BESLUTNINGER v1.3 og finansmodell v1.3. Utgangspunktet er at det finnes feil.
**Rangorden:** `BESLUTNINGER.md` v1.3 gjelder først, særlig §8, §9 og endringsloggen i §12 (rad 23–34). Deretter kommer `finans/README.md` og `finans/csv/*` (Base med mindre et scenario er nevnt). Research-notatene 01–12 er historiske og er ikke endret. Der de spriker, gjelder BESLUTNINGER.
**Ikke endret:** `BESLUTNINGER.md`, `research/` og `finans/`. Avvik der er ført opp som punkter for founder (kap. 5).
**Forrige kontroll:** Rapporten for v1.2 ligger i commit 2073910. Den viste at København og Helsinki brøt tilbakebetalingsregelen i §8, og det førte til v1.3 (overskriften for v1.3 i BESLUTNINGER §12 viser til den). Oppfølgingen av punktene står i kap. 4.

---

## 1. Metode

1. **Faktaark.** `qa/FAKTAARK-v1.2.md` er flyttet med `git mv` til `qa/FAKTAARK-v1.3.md` og oppdatert. Det har nå 164 nummererte fakta: de 140 fra v1.2, oppdatert til v1.3 (med v1.2-verdien i parentes der tallet er endret), og 24 nye v1.3-fakta i del N (pris i nye land, lokal pristest, pop-up-taket, lineært anslag for regel (b), CAC-definisjonen, tillegget for ledende sykepleier, grunnleggerkunder, gavekort, feilen i notat 02, logo-teksten, variantene i tabell 6 og eiertabellen med pre-money 1 500). Hvert faktum har kilde i BESLUTNINGER eller i modellen.
2. **Søk etter utdaterte v1.2-verdier** i alle avledede filer: «3 950», «359», «Flaggskip DK», «30 MNOK» for København, «2 250», «29,4 %», «−42,1», «−4,1», «8,9» for konsern-EBITDA, «232,3», «234,2», første år 2033, «5 av 7», «3 av 7», «44,8», «46,9», «[founder]», «BESLUTNINGER v1.2», «60 radielle målestreker» og «klasse 44, 9, 42 og 10». I tillegg alle v1.2-tall fra faktaarket som endres i v1.3: −0,08, 1,23, 8 261, 688, 51,3 %, 14,6 %, 708 kr, 22,4 mnd., 14,26, 31,9, 25,7, 21,4, 156,1, 363,6, 224,6, −377,5, −365,4, −372,3, 16,0 MNOK leasing, 40,2, 4 522, 5 145, 724,5, 8,7 %, 200,8, 347,6, 459,6, 501,6, 72,4, −59,3, −69,5, −61,3, −25,8, −44,3, −57,1, −117,7, −65,9, 277,6, 192,2, 296,4, 225,6, 399,1, 548,5, −37,9, −38,8, −40,2, 35,3, 47,7, −17,2 %, 20,7 %, 316,2, 397,3, 115,1, −485,3, 54,7, 41,9, 51,1, 49,5, 53,2, −27,0, 6,9 MNOK, «4,8 mot», 12,5 MNOK, «juni 2032» og «9,5 MNOK». Alle treff er lest i sammenheng. Treff i v1.2-historikk, i varianten «v1.2-pris og -format», i forbudslister, i SVG-koordinater og i CSS er vurdert og latt stå.
3. **Tallseksjoner lest i sin helhet og regnet på nytt** mot README og CSV-ene (`aarlig_sammendrag`, `forside_sammendrag`, `maanedlig_konsern`, `oslo_enhetsokonomi`, `sensitivitet`, `kapital_og_eiertabell` og `varianter_prissteg.json`):
   - `FORRETNINGSPLAN.md` (hele filen): nøkkeltabellen, årstabellen med radsummer (for eksempel annen klinikkdrift −3,3 / −5,0 / −9,9 / −18,2 / −26,1 / −28,5 / −29,4 = −120,4), FTE 2028 (30,0 = Oslo 14,9 + pop-up 4,6 + HK 10,5), tabellen per klinikk, tilbakebetalingstabellen (7 / 7 / 7 av 7), etableringen (−44,59 / −54,80, netto −41,97 / −52,01), scenarioene, sensitivitetene, tabell 6, eiertabellen (28,2 + 10,5 + 3,3 + 21,2 + 24,3 + 12,5 = 100,0 %) og bruk av midler i 15.3 (klinikk og HK −49,4, capex −33,05, garantier og annet ca. −2,1, sum −84,6; omsetning 37,8 mot 37,847 i `maanedlig_konsern.csv`).
   - `pitch/PITCH.md`, `TEASER.md` og `INVESTOR-FAQ.md` (hele filene): bruk av midler (25,2 + 30,1 + 16,1 + 5,0 + 5,0 + 3,2 = 84,6 i decket og 25,2 + 30,1 + 16,1 + 10,0 + 3,2 = 84,6 i teaseren, andelene regnet på uavrundede tall), komponentene (klinikk-EBITDA −16,1, HK −30,1, FoU −3,2) og kassekurven mot `maanedlig_konsern.csv` (9,3 … 12,4), FAQ sp. 8 (2,7 + 0,7 + 1,0 + 0,4 − 0,10 = 4,70, pluss prissteget 4,65 = 9,35), sp. 9 (kombinasjonen 10,7 mot 9,35, ca. +1,4), sp. 10 og eksitregnestykket i sp. 26 (seed 21,2 % gir 273–491 MNOK og 3,4–6,1×; alle investorer 61,3 % gir 0,79–1,42 mrd. og 1,4–2,5×; seed-andelen 24,2 % × 1 500 = 363 MNOK og 4,5×; B-investorene 215 / 1 715 = 12,5 %; gründerandelen 32,2 % × 1 500 = 483,0).
   - `drift/*.md` (diffen mot v1.2 lest linje for linje, tallseksjonene regnet på nytt): lønnskost ved åpning i BEMANNING kap. 9 (15,26 + 0,09 = 15,35, + 2,24 = 17,59, + 10,84 = 28,43; tillegget 70 000 × 1,28 = 0,0896 MNOK), lønn før åpning (9,11 + 2,40 = 11,52), legetid 30 min (6,77 i `sensitivitet.csv`), grunnleggerkundene (796 i modellen), markedsføring 2028 (−6,5581 i `aarlig_sammendrag.csv`), Series A-porten (61,4 / 65,0 %, snitt 63,2 %, EBITDA −0,09 / +0,02), kontantbehov 44,6 / 54,8, forsinket Series A 4,0 / 27,2, CAC-definisjonen, gavekortet, varemerkeklassene, Brønnøysund-søket og meldeplikten (straks, § 3-3 a).
   - `app/APP-SPEC.md`, `brand/brandplattform.md`, `brand/assets/README.md`, `klinikk/KONSEPTBOK.md` og `LENKER.md`: grunnleggerpris og gavekort, logo-teksten (60 posisjoner: 59 målestreker og nullpunktstreken), varemerkeplanen (fem klasser), København som Standard (ca. 450 m², 26,2 MNOK inkl. moms, ca. 21,0 etter fradrag; modellen 20,96) og versjonslinjene. Påstanden i brandplattform §7 og assets README om at filene tegner en bue fra 3° til 357° er kontrollert i SVG-filene (path fra 62,51 / 12,07 til 57,49 / 12,07 på r 48).
4. **Synlig tekst i HTML.** Tekst i `nettside/index.html` (JavaScript-strenger, nb og en), `app/index.html`, `brand/brandbook.html` og `klinikk/plantegning.html` er hentet ut og sjekket for grunnleggerpris (alle forekomster per språk har «private kunder» og «det som kommer først»), gavekort (én måling, 3 år), logo-tekst og aria-etiketter (60 posisjoner), varemerkeklasser, versjonslinjer og forbudte ord. Skribentenes HTML-diff er lest ord for ord: bare tekst er endret, ikke markup, stil eller skript.
5. **Røyktest.** Playwright på 1280 og 390 px for alle fire HTML-filene (nettsiden med 10 ruter × nb og en, brandbook, plantegning og app): 46 sidevisninger, ingen konsollfeil og ingen horisontal overflyt (kap. 6). Testen er kjørt på skribentenes endringer. Denne revisjonen har ikke endret HTML.

---

## 2. Rettelser i denne runden

Linjenummer gjelder filen etter rettelsen.

| # | Fil:linje | Gammelt | Nytt | Grunnlag |
|---|---|---|---|---|
| 1 | `FORRETNINGSPLAN.md:943` | «v1.3 kom etter konsistenskontrollen av v1.2 (`qa/KONSISTENS-RAPPORT.md`), som viste …» | «v1.3 kom etter konsistenskontrollen av v1.2 (`qa/KONSISTENS-RAPPORT.md` i commit 2073910, nå erstattet av kontrollen av v1.3), som viste …» | Rapporten erstattes i denne runden. Henvisningen peker nå til utgaven som faktisk viste bruddet |
| 2 | `FORRETNINGSPLAN.md:1429` | «Konsistenskontrollen av v1.2: `venture/qa/KONSISTENS-RAPPORT.md`» | «Konsistenskontrollen av v1.3: `venture/qa/KONSISTENS-RAPPORT.md`, med faktaarket `venture/qa/FAKTAARK-v1.3.md`» | Kildelisten skal vise gjeldende kontroll og faktaark |
| 3 | `qa/FAKTAARK-v1.2.md` → `qa/FAKTAARK-v1.3.md` | Faktaark v1.2 (140 fakta, BESLUTNINGER v1.2, modell v1.2) | Faktaark v1.3 (164 fakta, BESLUTNINGER v1.3, modell v1.3) | Oppdraget. Flyttet med `git mv` |
| 4 | `qa/KONSISTENS-RAPPORT.md` | Rapport v1.2 | Denne rapporten | Oppdraget |

Ingen tall i de avledede filene måtte rettes. Skribentene hadde fått med alle v1.3-endringene som kontrollen fant.

---

## 3. Kontrollert uten avvik

- **FORRETNINGSPLAN.md:** Alle tall i nøkkeltabellen, årstabellen, tabellen per klinikk, tilbakebetalingen (Oslo 22,6 / 53 mnd., Vika 26,0 / 55, Bergen 21,9 / 46, København 20,6 / anslag 48, Helsinki 21,8 / 47, Trondheim 21,6 / 47, Stavanger 21,0 / 49), etableringen, scenarioene, sensitivitetene (tabell 1–5, 9,35 brukt der tabellen viser 9,4), tabell 6 (med og uten prissteg, v1.2-pris og -format, pause, uten reinvestering og uten Series B), eiertabellen og bruk av midler stemmer med modellen. v1.2-tallene (44,8 og 46,9 mnd., DKK 3 950 flaggskip, EUR 359, pre-money 2 250, 724,5) står bare som historikk eller variant. Vedlegg C viser avviket mellom §3 («4,8 mot 9,5») og modellen (4,7 mot 9,35).
- **PITCH.md og TEASER.md:** Bruk av midler summerer til 84,6 MNOK. Første positive måned feb. 2032 (+0,10) og første år 2032 (+6,7) står likt i manus, slide og vedlegg. Kassekurven stemmer med `maanedlig_konsern.csv` (12,4 MNOK og 3,3 måneders brenning i nov. 2028). Pristestene står som plassholder [resultat av lokal pristest].
- **INVESTOR-FAQ.md:** Broen i sp. 8, kombinasjonen i sp. 9, tabellen i sp. 10, marginene i sp. 20 (ca. 10 000 kr, −0,090 mot −0,1), tilbakebetalingen i sp. 21, CPH/HEL-tabellen og tillegget for ledende sykepleier i sp. 23 (0,10 i Oslo og 0,14 i København, README avvik 6) og eksitregnestykket i sp. 26 stemmer.
- **drift/:** Alle åtte filer har versjonslinje mot BESLUTNINGER v1.3 (og modell v1.3 der tall brukes). Lønnskosten ved åpning summerer til 28,43 MNOK. Grunnleggerprisen («det som inntreffer først», ca. 800, modell 796), gavekortet (én måling, 3 år), CAC-definisjonen (løpende betalt CAC, glidende 3 måneder, ny I6 i COMPLIANCE-SJEKKLISTE), fem varemerkeklasser, Brønnøysund-søket, meldeplikten og sensitivitetene (6,8 MNOK ved 30 legeminutter, 4,0 og 27,2 MNOK ved forsinket Series A) stemmer. Raden om ledende sykepleier som åpent punkt er fjernet fra risikotabellen i BEMANNING, siden §12 #29 har avgjort den.
- **APP-SPEC.md:** Grunnleggerprisen, gavekortet (løses inn som én måling, gyldig i 3 år) og at grense og sluttdato ligger som konfigurasjon stemmer med B §3.
- **brandplattform.md og brand/assets/README.md:** Logo-teksten (60 posisjoner: 59 målestreker og én signalstrek klokka 12), den lille versjonen (12 posisjoner: 11 streker og nullpunktstreken), fem klasser og Brønnøysund-søket stemmer med B §1, §10 og §12 #33–34. Den personlige ringen med 60 nøkkelmål og lysringen i Målerommet er andre ting enn logoen og er riktig latt stå.
- **KONSEPTBOK.md:** Oslo er eneste flaggskip. København er Standard med ca. 450 m² og 26,2 MNOK inkl. moms (ca. 21,0 etter fradrag). Helsinki 22 MNOK og Standard 21 MNOK stemmer. «Flaggskip DK» og «30 MNOK» for København finnes ikke lenger.
- **LENKER.md:** Ingen versjonsavhengige tall. «18 lysbilder» = 16 + 2 i reserve.
- **HTML:** Nettsiden har grunnleggerprisen med «private kunder» og «til og med 31.01.2028 – det som kommer først» (nb) / «whichever comes first» (en) på alle steder, gavekortraden med én måling og 3 års gyldighet, og logoens aria-etikett med 60 posisjoner. Brandbook er v1.1 (13.12.2026), bygger på brandplattform v1.2 og BESLUTNINGER v1.3, og har fem klasser og Brønnøysund-søket. Plantegningen er «Klinikkonsept · versjon 1.2», som KONSEPTBOK. Appen har ingen tekst som v1.3 endrer. Forbudte ord finnes bare i forbudslister og i tekst som omtaler forbudet.

---

## 4. Oppfølging av punktene fra kontrollen av v1.2

| # (v1.2) | Punkt | Status i v1.3 |
|---|---|---|
| 1 | Grunnleggerprisen: taket på 2 000 nås ikke innen sluttdatoen | **Avgjort** (§12 #30): «det som inntreffer først», Base ca. 800 (modell 796). Vilkåret om måling innen datoen står igjen, se kap. 5 punkt 4 |
| 2 | P90-åpning forskyver portene ca. 3 måneder | Uendret og dekket av standby (sensitivitet 4 er nå 4,0 og 27,2 MNOK) |
| 3 | Notat 02 §2.3 er feil om varslingsplikten | **Avgjort**: registrert i B §11. Driftsdokumentene viser til §11 |
| 4 | Ledende sykepleier 790 k mot 720 k i modellen | **Avgjort** (§12 #29): tillegget ligger i modellen. Marginen i Series A-porten falt fra ca. 17 000 til ca. 10 000 kr |
| 5 | Vikarpoolen på stasjonen | Uendret, opplysning |
| 6 | CAC i Series A-porten er ikke definert | **Avgjort** (§12 #31): løpende betalt CAC, glidende 3 måneder |
| 7 | Gavekort ved prissteget | **Avgjort** (§12 #32): én måling, gyldig i 3 år |
| 8 | Brreg-søket for «Krino Group» og «Krino Tech» | **Avgjort** (§1): søkes opp i Brønnøysundregistrene før stiftelsen. Selve søket gjenstår (des. 2026) |
| 9 | København og Helsinki bryter regel (a) | **Avgjort** (§12 #23–26) med pris og format. Holder bare hvis de lokale pristestene holder |
| 10 | Klasse 35 for varemerket | **Avgjort** (§12 #33): fem klasser |
| 11 | Markedsføring for alle klinikker i 2028 kunne ikke kontrolleres | **Løst**: `aarlig_sammendrag.csv` har linjen «Markedsføring klinikker» (−6,56 MNOK i 2028), og ca. 6,6 MNOK stemmer |
| 12 | Logo-teksten mot filene | **Avgjort** (§12 #34): «60 posisjoner: 59 streker og én signalstrek» |
| 13 | Versjonsmerking av brandbook og plantegning | **Løst av skribentene**: brandbook v1.1, plantegningen versjon 1.2 |

---

## 5. Punkter for founder

1. **§3-teksten bruker v1.2-tall.** B §3 sier at moden Oslo-EBITDA uten prissteget faller til «omtrent halvparten (4,8 mot 9,5 MNOK)». Modellen v1.3 gir 4,7 mot 9,35 MNOK, fordi tillegget for ledende sykepleier nå er med (finans/README avvik 7, FORRETNINGSPLAN vedlegg C rad 3). «Omtrent halvparten» stemmer fortsatt. Tallene kan rettes i neste versjon av BESLUTNINGER.
2. **Startåret for pop-up-taket.** §8 setter taket på −1,5 MNOK per år uten startår. Modellen kontrollerer 2029–2033 (laveste −1,49 i 2029, 0,014 innenfor). Oppstartsåret 2028 gir −1,57 og bryter taket hvis det regnes med (README avvik 5). Founder bør bekrefte at oppstartsåret er unntatt.
3. **Pop-up-kretsen hvis prissteget ikke kommer.** Uten prissteg bryter kretsen taket i alle år (−1,67 til −1,99 MNOK), også i pausevarianten der utrullingen stanses etter København (README tabell 6 og risiko 12). §3 og §11 sier hva som skjer med utrullingen, men ikke med pop-up-kretsen i den banen.
4. **Grunnleggervilkåret.** B §3 avgjør «det som inntreffer først», men ikke om målingen må være gjennomført innen 31.01.2028. Base-tallet (ca. 800) forutsetter det. Gjelder prisen også for bestillinger innen datoen med måling senere, kan opptil 2 000 få den. Vilkårene skal si dette før tilbudet åpner (LANSERINGSPLAN §3, COMPLIANCE-SJEKKLISTE I4).
5. **De lokale pristestene og regel (b).** DKK 4 250 og EUR 399 er forutsetninger til testene i sep. 2029 og mars 2030 er gjort [resultat av lokal pristest]. Fire av sju klinikker når regel (b) bare på det lineære anslaget (48, 47, 47 og 49 måneder). Ingen modellvariant viser at en by flyttes etter en mislykket pristest (README risiko 6).
6. **Henvisningen i BESLUTNINGER §12.** Overskriften for v1.3 viser til `qa/KONSISTENS-RAPPORT.md`, som nå er rapporten for v1.3. Rapporten for v1.2 ligger i commit 2073910. BESLUTNINGER er ikke endret av revisjonen.
7. **Gammel logo-tekst i SVG-kommentarer.** `brand/assets/krino-logo-horizontal.svg` og `krino-logo-horizontal-inverse.svg` (linje 7) har kommentaren «60 målestreker + nullpunktstreken klokka 12», og `krino-app-icon.svg` (linje 7) sier «12-strekversjonen». `brand/krino-symbol-liten.svg` (det eldre utkastet i `brand/`) har `<title>` «… (12 streker)», som skjermlesere kan lese opp. Tegningen er riktig, bare teksten avviker fra §12 #34. Filene var ikke med i oppdraget og er ikke endret. De kan rettes ved neste revisjon av filene.

---

## 6. HTML-filer endret i denne arbeidsflyten

| Fil | Endret av skribentene | Endret i denne revisjonen | Røyktest (1280 og 390 px) |
|---|---|---|---|
| `venture/nettside/index.html` | Ja: grunnleggerprisen («de 2 000 første private kundene, til og med 31.01.2028 – det som kommer først») på alle steder i nb og en, gavekortraden (én måling også om prisen endres, gyldig i 3 år) og logoens aria-etikett (60 posisjoner, 59 målestreker) | Nei | 20 sidevisninger per bredde (10 ruter × nb og en): ingen konsollfeil, ingen overflyt |
| `venture/brand/brandbook.html` | Ja: v1.0 · 12.12.2026 → v1.1 · 13.12.2026 (tittel, toppfelt, forside og bunntekst), «Bygger på» brandplattform v1.2 og BESLUTNINGER v1.3, 60 posisjoner i beskrivelser og aria-etiketter, «12 posisjoner» for liten versjon og app-ikon, fem varemerkeklasser og Brønnøysund-søket | Nei | Ingen konsollfeil, ingen overflyt |
| `venture/klinikk/plantegning.html` | Ja: «versjon 1.0» → «versjon 1.2» i kicker og bunntekst | Nei | Ingen konsollfeil, ingen overflyt |
| `venture/app/index.html` | Nei | Nei | Ingen konsollfeil, ingen overflyt |

Bare tekst er endret i HTML-filene (ord-diff mot v1.2). Markup, stil og skript er uendret. Skribentene lot lysringen i Målerommet («lysring med 60 streker» og egen signallampe) og den personlige ringen (60 nøkkelmål) stå med vilje. Det er riktig, fordi ingen av dem er logoen.
