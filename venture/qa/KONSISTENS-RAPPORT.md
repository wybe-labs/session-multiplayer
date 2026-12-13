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

---

## Tillegg: kontroll av §12 #35–38

**Dato:** 13.12.2026
**Rolle:** Uavhengig og kritisk kontroll av to trinn i arbeidsflyten: modellørens to nye varianter i finansmodellen og skribentenes oppdatering av de avledede dokumentene til BESLUTNINGER v1.3 §12 #35–38. Rapportene fra begge trinnene er ikke tatt for god fisk. Alt under er kontrollert i filene, mot `git diff HEAD` (commit e2d67f1).
**Grunnlag:** BESLUTNINGER v1.3 §3, §8, §9, §11 og §12, særlig rad 35–38 («Tillegg etter kontrollen av v1.3»).
**Ikke endret:** `BESLUTNINGER.md`, `research/`, modellen (`bygg_modell.py`, xlsx og `csv/`). I `finans/README.md` er bare én tekstfeil rettet.

### T1. Metode

1. **Base, Nedside og Oppside er uendret.**
   - `git diff --quiet HEAD` og `git hash-object` gir samme blob for 13 av 16 filer i `finans/csv/`.
   - De fem filene i oppdraget er også sammenlignet tall for tall mot HEAD, og ingen verdier avviker:

     | Fil | Celler | Tallverdier | Avvik |
     |---|---|---|---|
     | `aarlig_sammendrag.csv` | 1 067 | 658 | 0 |
     | `aarlig_alle_scenarioer.csv` | 414 | 322 | 0 |
     | `klinikker.csv` | 2 016 | 591 | 0 |
     | `resultater_alle_scenarioer.json` | 4 182 | 2 657 | 0 |
     | `kontroller.csv` | 125 | 35 | 0 |

   - Tre filer er endret:
     - I `scenarioresultater.json` og `varianter_prissteg.json` er alle eksisterende nøkler sammenlignet rekursivt, med 0 avvik. De eneste nye nøklene er `base_hel_nb` og `base_dkfi_nb`.
     - I `sensitivitet.csv` er bare tittelen på tabell 6 endret, og det er lagt til to rader og én merknad.
   - **Arbeidsboken celle for celle mot HEAD:**
     - Forside, Klinikker, Månedlig, Årlig, Oslo_enhet, Etablering_Oslo og Kapital har 0 endrede celler.
     - Forutsetninger har én endret celle (H161, kildeteksten for `inp_PopupTakFraAar`). Kontroller har også én (B4, feilsjekken dekker nå Sensitivitet til rad 105).
     - Sensitivitet er endret bare fra rad 43.
     - Det er fortsatt 51 638 formler, og de navngitte områdene er like.
2. **Egen omregning av modellen.** Kopier av den leverte generatoren er regnet om i LibreOffice i scratch-mappen, for Base, Nedside, `base_hel_nb` og `base_dkfi_nb`.
   - **Variantene:** Konsern-EBITDA 2027–2033, kasse des. 2033 og dypeste akkumulerte kontantstrøm er like med `varianter_prissteg.json`.
   - **Grunnleggerprisen:**
     - Raden «herav grunnleggerpris» for Oslo gir 795,5 målinger i Base (231,5 / 265,2 / 298,8 i nov. 2027–jan. 2028) og 715,95 i Nedside (feb.–apr. 2028).
     - Utnyttelsen i Oslo er 25,0 / 28,6 / 32,3 % i nov.–jan.
   - **Testen uten Series B** er kjørt på nytt for begge variantene. Begge gir ALT OK, og venturelånet trekkes ikke. Bare Stavanger-delen «Series B lukket» er ikke nådd.

     | Variant | Laveste kasse etter mai 2030 (MNOK) | Kasse des. 2033 (MNOK) |
     |---|---|---|
     | Helsinki til neste bølge | 51,9 (nov. 2032) | 59,1 |
     | København og Helsinki til neste bølge | 80,3 (aug. 2033) | 82,8 |

   - **Pop-up-testen** er lest i resultatfilene fra modellørens scratch-kjøring (`popup_out/E0–E5`), og alle tall i tabellen i README stemmer.
     - Med 3 måneder per opphold gir hvert opphold 1 240 / 2 = 620 målinger. Med 2 måneder er tallet 827 / 2 ≈ 410.
     - Konsern-EBITDA uten prissteg blir −15,07 mot −15,73 i 2033, altså ca. 0,6 MNOK bedre.
     - Kretsen taper 0,28–0,31 MNOK per aktiv måned.
3. **Nøkkeltallene for variantene** er regnet på nytt fra `varianter_prissteg.json`. Hver forekomst er kontrollert:
   - FORRETNINGSPLAN kap. 13.7, 14.6 (tabell og lesning), 14.8 punkt 6, risiko 14 og vedlegg C rad 17–18
   - PITCH vedlegg A1 og A2
   - INVESTOR-FAQ sp. 10, 21 og 23
   - FAKTAARK punkt 165–189
   - `finans/README.md`

   **Avstemming 2033 (MNOK):**

   | | Helsinki til neste bølge | København og Helsinki til neste bølge |
   |---|---|---|
   | Konsern-EBITDA, fall mot Base (20,40) | 20,40 − 11,42 = 8,98 | 20,40 − 3,18 = 17,22 |
   | Klinikk-EBITDA, fall mot Base (84,15) | 84,15 − 71,89 = 12,26 | 84,15 − 59,31 = 24,84 |
   | HK-kostnad, besparelse mot Base (60,75) | 60,75 − 57,47 = 3,28 | 60,75 − 53,13 = 7,62 |
   | Kontroll: klinikk-EBITDA minus HK-besparelse | 12,26 − 3,28 = 8,98 | 24,84 − 7,62 = 17,22 |

   HK-besparelsen i 2033 består av:
   - landssjef: 1,65 og 4,18
   - HK-drift: 0,29 og 0,58
   - sentral merkevare: 1,34 og 2,86

   **2031:** Variantene er 2,93 og 0,90 MNOK bedre enn Base. Helsinki har −0,35 i klinikk-EBITDA og København +5,81, og hovedkontoret sparer 2,57 og 6,35.

   **Øvrige tall:** Disse stemmer med JSON-filen.

   | | Helsinki til neste bølge | København og Helsinki til neste bølge |
   |---|---|---|
   | Kasse des. 2031 / 2033 | 282,0 / 290,0 | 319,5 / 313,7 |
   | Dypeste akkumulerte kontantstrøm | −325,4 (nov. 2032) | −298,9 (aug. 2033) |
   | Første positive måned | mai 2032 | aug. 2032 |
   | Klinikker som når (a) / (b) / begge | 6 / 6 / 6 av 6 | 5 / 5 / 5 av 5 |
   | Faste klinikker / land i 2033 | 6 / 2 | 5 / 1 |
   | Laveste år for pop-up | −1,49 (2029) | −1,49 (2029) |

   - I begge variantene er pop-up-tallene de samme som i Base, og 0 av 17 modellerte portdeler er ikke nådd.
4. **Ordlyden mot BESLUTNINGER:** Hver avledet fil er lest mot ordlyden i §3, §8 og §12 #35–38:
   - pop-up-taket per kalenderår fra 2029, med 2028 unntatt, og at kretsen nedskaleres eller avvikles etter pågående opphold med kvartalsvis styrevedtak
   - at målingen må være gjennomført innen 31.01.2028, og regelen om fullbooket
   - 4,7 mot 9,35 MNOK
   - de to variantene
5. **Søk etter utdatert tekst** i alle md- og html-filer i `venture/`, uten `research/` og historikkradene i BESLUTNINGER:
   - Søkeord: «ikke regnet», «ikke modellert», «ikke beregnet», «not modelled», «uavklart», «ikke avklart», «ikke avgjort», «startår», «avklares», «4,8 mot 9,5», «4,8 og 9,5», «9,5 MNOK», «egen variant», «ingen variant», «pop-up fortsetter», «bør bekrefte», «sier uttrykkelig om», «vilkårene skal si» og alle forekomster av «−1,5», «31.01.2028» og «31 January 2028».
   - Hvert treff er lest i sammenheng.
6. **HTML:**
   - Den innebygde JavaScript-koden i `nettside/index.html` er syntakssjekket med `node --check`.
   - Siden er røyktestet med et eget Playwright-skript: 10 ruter × nb og en × 1280 og 390 px gir 40 sidevisninger. Det var ingen konsollfeil, ingen horisontal overflyt, riktig `lang` overalt, og den nye teksten om grunnleggerprisen ble funnet på Forside, Priser, Bestill og Venteliste i begge språk.
   - Denne kontrollen har ikke endret HTML.
7. **Tabellsjekk:** Kolonnetallet i alle markdown-tabeller i de ti endrede md-filene er sjekket. Det ga ett gammelt avvik (rettelse T2.7).

### T2. Rettelser

Linjenummer gjelder filen etter rettelsen.

| # | Fil:linje | Gammelt | Nytt | Grunnlag |
|---|---|---|---|---|
| T2.1 | `pitch/INVESTOR-FAQ.md:237` | «Pop-up-kretsen bryter da taket på −1,5 MNOK per år, så den nedskaleres …» | «… taket på −1,5 MNOK per kalenderår, så den nedskaleres …» | B §8, §12 #36. Måleperioden skal stå riktig i investorsvaret |
| T2.2 | `pitch/INVESTOR-FAQ.md:239` | «*Kilder: BESLUTNINGER §3, §8, §11 og §12 #32;» | «*Kilder: BESLUTNINGER §3, §8, §11 og §12 #32 og #36;» | Svaret i sp. 10 viser til #36, men kildelinjen gjorde det ikke |
| T2.3 | `FORRETNINGSPLAN.md:1503` | «De andre er tolkninger, tillegg eller estimater som planen bruker.» | «De andre er løst eller er tolkninger, tillegg eller estimater som planen bruker.» | Rad 2 og 15 i vedlegg C har status «Løst», og rad 16 «Følger beslutningen». Innledningen stemte ikke med tabellen |
| T2.4 | `FORRETNINGSPLAN.md:1387` | «… (BESLUTNINGER §§ 8 og 11, kap. 13.7) \|» (risiko 14) | «… (BESLUTNINGER §§ 8 og 11, kap. 13.7 og 14.6) \|» | Raden har nå tallene for variantene, og de står i kap. 14.6 |
| T2.5 | `finans/README.md:748` | «Feilskannet i Kontroller dekker …» | «Feilsjekken i Kontroller dekker …» | Tekstfeil i ny tekst. Stammen er det samme som i et forbudt kategoriord (B §10) |
| T2.6 | `qa/MODELL-REVISJON-v1.1.md:319` | «… der feilskannet nå dekker …» | «… der feilsjekken nå dekker …» | Samme som T2.5 |
| T2.7 | `qa/FAKTAARK-v1.3.md:118–119` | Punkt 75–80 sto med 3 celler i tabellen med 7 kolonner i del G | Ny tabellhode «\| # \| Fakta \| Kilde \|» foran punkt 75 | Gammel tabellfeil som skribentene meldte. Fakta og nummer er uendret |

**Ordbudsjettet i planen:** 25 519 → 26 019 ord (+1,96 %), fortsatt under +2 %.

**Ingen tall** i de avledede filene måtte rettes.

### T3. Kontrollert uten avvik

- **#35 (4,7 mot 9,35):**
  - Tallene stemmer i planen (kap. 6.1, 14.1, risiko 3 og vedlegg C rad 15), i FAQ sp. 8 og 10 (4,70), i TEASER (4,7), i FAKTAARK punkt 30 og 165 og i README (avvik 7 og rad 35).
  - «4,8 mot 9,5» står bare igjen som merket historikk: README «Endringer fra v1.1 til v1.2» rad 20, MODELL-REVISJON-seksjonene for v1.1 og v1.3, FAKTAARK punkt 30 og 165 («før §12 #35») og kap. 5 punkt 1 i denne rapporten.
  - Vedlegg C rad 3 har ikke lenger tallene.
- **#36 (pop-up-taket):** Måleperioden og hva som skjer når taket brytes, står likt med B §8:
  - planen: kap. 13.1 punkt 3, 13.2, 13.7, 14.1, risiko 6, ordlisten og vedlegg C rad 16
  - PITCH: slide 12
  - FAQ: sp. 10 og 21
  - FAKTAARK: punkt 68, 143 og 166–169
  - README: avvik 5, Pop-up-taket og risiko 12

  To steder viser ikke måleperioden: pop-up-raden i tabellen på slide 12 («per år») og raden «(tak −1,5)» i planens kap. 14.5. Ingen av dem er feil, og måleperioden står i teksten rett ved. Planens nedskaleringstall er −1,23 for laveste år (to opphold à 2 mnd. fra nov. 2028). Det stemmer med README.
- **#37 (grunnleggerprisen):** Både vilkåret og regelen om fullbooket står i:
  - planen: kap. 6.1, 11.2 og vedlegg C rad 17
  - PITCH: slide 8, mens slide 10 bare har vilkåret
  - LANSERINGSPLAN: fase 3, invitasjonsbølgene, merknaden om kapasitet, rettferdighetsraden og jan. 2028
  - COMPLIANCE-SJEKKLISTE: I4
  - TIDSPLAN-2027 og APP-SPEC §2.1
  - FAKTAARK: punkt 20, 148 og 170–172

  Nettsiden har vilkåret alle fem steder i hvert språk, og regelen om fullbooket i prislisten. Base-tallet 796 (795,5) og «25–32 %» er bekreftet ved omregning.
- **#38 (variantene):**
  - Navnene er brukt likt overalt.
  - Planens tabell 6 har samme tall som README tabell 6 og `sensitivitet.csv`.
  - Ingen fil sier lenger at varianten «ikke er regnet» eller «ikke er modellert». Treffene på «ikke modellert» gjelder nå bare erstatningen i §11, pristestene som operasjonelle portdeler, styrevedtaket i Nedside og portdelen «København-lokalet signert».
- **Historiske punkter:** Disse står med v1.3-merking og følges opp i T4:
  - kap. 5 punkt 2–5 i denne rapporten
  - MODELL-REVISJON v1.3 punkt 6 og 9, fulgt opp i seksjonen «v1.3 tillegg»

### T4. Punkter for founder

1. **Grunnleggerprisen ved forsinket åpning** (README avvik 20, plan vedlegg C rad 17, TIDSPLAN-2027 og FAKTAARK 172). §3 og §12 #37 har bare den faste fristen 31.01.2028, med regelen om fullbooket for kunder som har betalt. Modellen flytter fristen like mye som Oslo-åpningen. Nedside gir derfor 716 målinger på grunnleggerpris i feb.–apr. 2028 (bekreftet ved omregning). To spørsmål må avgjøres før tilbudet åpner:
   - **Forsinkelse kjent før lansering:** `drift/TIDSPLAN-2027.md:120` har fra før en regel om at styret vedtar en ny sluttdato hvis forsinkelsen kommer før uke 35. Det er samme mekanisme som modellen bruker, men §3 har den ikke.
   - **Forsinkelse etter lansering:** Det er ikke avgjort om den regnes som «fullbooket».
   - **Avgjort etter kontrollen (§12 #39):** Sluttdatoen kommuniseres først i uke 35. Kommer forsinkelsen før det, flytter styret sluttdatoen like mye som åpningen. Kommer den etter, regnes den som fullbooket. Modellens Nedside tilsvarer det første tilfellet, og ingen tall endres.
2. **Series B-porten uten København (§9).** I varianten «København og Helsinki til neste bølge» er portdelen «København-lokalet signert» ikke oppfylt. Etter §8 utsettes da runden, og Stavanger-porten krever at Series B er lukket. Modellen beholder runden, og det krever en endret port. Testen uten Series B gir laveste kasse på 80,3 MNOK, så runden er i den varianten mest buffer.
   - **Avgjort etter kontrollen (§12 #40):** Består ikke København pristesten, erstattes portdelen «København-lokalet signert» av en signert intensjonsavtale om lokale i Trondheim og et styrevedtak om neste marked. Resten av porten er uendret, og ingen tall endres.
3. **Erstatning etter §11:** At en norsk by eller et pop-up-opphold tar plassen, er ikke modellert (§12 #38 ber om varianter uten erstatning).
4. **Nedskalering av pop-up er ikke en variant i modellen.** Tabellen i FAQ sp. 10 og tabell 6 viser kretsen i full skala i banene uten prissteg. Dette er forklart i det interne notatet og i README.
5. **Helsinki-varianten er positiv i 2032 med bare 0,2 MNOK.** Det første positive året er derfor skjørt.
6. **Kosmetisk feil i tilbakebetalingstabellen:** Kolonnen «Klinikk-EBITDA driftsår 3» viser «for tidlig» for klinikker som ikke er med. Tellingene er riktige.
   - **Rettet etter kontrollen:** Kolonnen viser nå «ikke med», og ingen tall endres (MODELL-REVISJON, «v1.3 tillegg» punkt 6).
7. **Punktene i kap. 5 i denne rapporten:**
   - punkt 1 er avgjort i #35
   - punkt 2 og 3 er avgjort i #36
   - punkt 4 er avgjort i #37, men punkt 1 over står åpent (avgjort etter kontrollen i #39)
   - punkt 5 er avgjort i #38 for variantene, og regel (b) hviler fortsatt på det lineære anslaget for fire klinikker
   - punkt 6 og 7 er uendret

### T5. Filer endret i denne arbeidsflyten (`git diff --numstat` mot e2d67f1)

| Fil | Linjer + / − | Endret av |
|---|---|---|
| `venture/FORRETNINGSPLAN.md` | 23 / 16 | Skribentene og denne kontrollen (T2.3 og T2.4) |
| `venture/pitch/PITCH.md` | 9 / 9 | Skribentene |
| `venture/nettside/index.html` | 12 / 12 | Skribentene, bare synlig tekst i nb og en. Denne kontrollen har ikke endret filen |
| `venture/pitch/INVESTOR-FAQ.md` | 21 / 9 | Skribentene og denne kontrollen (T2.1 og T2.2) |
| `venture/qa/FAKTAARK-v1.3.md` | 49 / 8 | Skribentene og denne kontrollen (T2.7) |
| `venture/finans/README.md` | 77 / 11 | Modelløren og denne kontrollen (T2.5) |
| `venture/qa/MODELL-REVISJON-v1.1.md` | 69 / 0 | Modelløren og denne kontrollen (T2.6) |
| `venture/finans/bygg_modell.py` | 27 / 4 | Modelløren |
| `venture/finans/Krino_finansmodell.xlsx` | binær (703 658 → 704 210 byte) | Modelløren, regenerert |
| `venture/finans/csv/sensitivitet.csv` | 4 / 1 | Modelløren |
| `venture/finans/csv/scenarioresultater.json` | 92 / 0 | Modelløren |
| `venture/finans/csv/varianter_prissteg.json` | 3 584 / 0 | Modelløren |
| `venture/drift/LANSERINGSPLAN.md` | 6 / 6 | Skribentene |
| `venture/drift/COMPLIANCE-SJEKKLISTE.md` | 2 / 2 | Skribentene |
| `venture/drift/TIDSPLAN-2027.md` | 2 / 2 | Skribentene |
| `venture/app/APP-SPEC.md` | 2 / 2 | Skribentene |
| `venture/qa/KONSISTENS-RAPPORT.md` | dette tillegget | Denne kontrollen |

`pitch/TEASER.md`, `BESLUTNINGER.md` og `research/` er ikke endret. Ingenting er committet.
