# QA-rapport: nettside, app, merkevarebok og plantegning

*Dato: 13.12.2026. Utført av QA-ansvarlig og designdirektør. Grunnlag: founder-beslutninger v1.1 (`BESLUTNINGER.md`) og brandplattform v1.0. Testet i en ekte nettleser (Playwright, Chromium).*

Filer i testen:

- `nettside/index.html`: alle ti hash-visninger, bestillingsflyten, ventelisten, bedriftsskjemaet og bryteren NO/EN
- `app/index.html`: alle 21 skjermer, på norsk og engelsk
- `brand/brandbook.html`: alle seksjoner
- `klinikk/plantegning.html`: alle seksjoner og forstørrelsen av tegningen

## Konklusjon

Alle fire filene er rene etter rettingene. Matrisen på 936 kjøringer gir 0 konsollfeil, 0 sidefeil, 0 horisontal rulling og 0 kontrastbrudd. Det er ingen tekst under 13 px og ingen felt uten etikett. Alle priser og fakta stemmer med v1.1. Det står ingen oppdiktede leger, attester, priser eller resultater i filene. Ingen kundevendt tekst bruker forbudte ord. **Åpne feil: ingen.** Fem punkter er bevisste valg; de står nederst.

## 1. Hva som er testet

### Automatisk matrise (alle fire filer)

Hver visning er lastet i tre visningsporter (1280×900, 720×900 og 390×844) og i fire temaer:

- `data-theme="light"`
- `data-theme="dark"`
- uten attributt, med systemet i lys modus
- uten attributt, med systemet i mørk modus

Nettsiden og appen er i tillegg kjørt på norsk og engelsk.

| Fil | Visninger | Kjøringer | Funn etter retting |
|---|---|---|---|
| Nettside | 10 hash-ruter × 2 språk | 240 | 0 |
| App | 21 skjermer × 2 språk | 504 | 0 (se trykkflater under «Akseptert») |
| Merkevarebok | 10 anker | 120 | 0 |
| Plantegning | 6 anker | 72 | 0 |

For hver kjøring ble dette målt:

- konsollfeil og sidefeil
- om ruten faktisk rendret (`rendered == hash`)
- `scrollWidth > clientWidth`, med hvilke elementer som stikker ut
- WCAG-kontrast for all synlig tekst, mot den bakgrunnen som faktisk ligger under (blandet med bakgrunnene i forfedrene)
- tekst under 13 px
- trykkflater under 44 px
- felt under 16 px og felt uten etikett

### Statisk gjennomgang (kildekoden)

- `<!DOCTYPE html>`, viewport-meta og `<title>` står først, og `claude:search`-meta kommer rett etter tittelen. Lengdene er 359, 422, 339 og 583 tegn, alle under 600.
- Ingen eksterne skript eller bilder. Den eneste eksterne adressen er Google Fonts. Ingen `alert`, `confirm`, `prompt`, `window.open`, `fetch`, `iframe` eller nedlastinger. Alle skjemaer har `preventDefault`. `localStorage` står alltid i `try/catch`.
- Bare rene hash-ruter. Ingen forbudte hasher (`#settings`, `#sidebar`, `#customize`, `#upgrade`, `#downloads`, `#comment-*`). Ingen relative lenker til andre filer.
- Skriptet står sist i `<body>` og er pakket i `{ }`. Brukertekst escapes. Det er testet med `<b>` i navnefeltet, og taggen vises som tekst.
- Ingen røde eller rødlige farger. «Følg med» bruker Rav #8A5E17.
- Tema settes med `light-dark()` og `:root[data-theme]`. Ingen fil har en temaknapp.
- Logoen «Måleringen» følger spesifikasjonen: r 48, strek 8, dasharray `1.6 3.42655`, dashoffset 0.8, rotert −90°, og signalstrek 3,5 × 26 i #19B3A1. Under 48 px brukes versjonen med 12 streker.
- Tegneanimasjonen går med klokka på 600 ms, med signalstreken sist, og slås av ved `prefers-reduced-motion`. Logoen spinner aldri.
- Ingen sperret versaltekst og ingen nummerering med 01/02/03. Ingen gradienter, aksentstriper, emoji eller karuseller.

### Flyttester på nettsiden

Flytene er kjørt tre ganger: norsk 1280 lys, engelsk 390 mørk og norsk 720 uten tema.

- **Bestilling:** hvert steg viser feilmelding når noe mangler.
  - Svarer man «nei» på 30 år eller eldre, stopper bestillingen. Det er riktig oppførsel.
  - Første ledige time er mandag 1. november 2027.
  - Skjemaet ber ikke om kortnummer, passord eller fødselsnummer.
  - Betalingssteget viser nøyaktig «Betaling med Vipps eller kort skjer her (prototype – ingen betaling)».
  - Vilkårene må krysses av før man kan gå videre, og bekreftelsen vises til slutt.
- **Venteliste:** feltene valideres, og bekreftelsen viser «Invitasjonsbølge (vi viser ingen køplass)».
- **Bedrift:** et tomt skjema gir fire feilmeldinger.
- **NO/EN:** bryteren setter `html lang` og bytter all tekst. Valget huskes.

### Fakta og priser (lest fra den rendrede teksten i alle visninger, ikke fra kildekoden)

| Fakta | v1.1 | Funnet | Status |
|---|---|---|---|
| Kroppsmåling | 4 490 kr | 4 490 | OK |
| Medlemskap | 3 790 kr/år | 3 790 | OK |
| Grunnleggerpris | 3 690 kr (2 000 første, til 31.01.2028) | 3 690 | OK |
| Krino Sammen | 8 290 kr | 8 290 | OK |
| Bedrift 10–49 / 50–249 / 250+ | 3 890 / 3 590 / 3 290 kr | likt | OK |
| Hud tillegg / hudlege / fjerning | 1 290 / 1 490 / 1 690 kr | likt | OK |
| Gavekort | 4 490 kr | 4 490 | OK |
| Åpning | 1. november 2027 | overalt (to steder rettet) | OK |
| Sted | Majorstuen / Homansbyen | Oscars gate 20, Majorstuen | OK |
| Moduler | Hud, Hjerte og kar, Kropp, Øye, Blod hurtig og panel (~33), lege 20 min, oppfølging i 12 mnd | alle modulene står på siden «Hva vi måler» | OK |
| Fastlegebrev | sendes som standard, kunden kan reservere seg (hpl. §§ 26 og 29) | nettside OK; merkevarebok rettet | OK |
| Statistikk med kilde | 3 097 (Kreftregisteret), 1 av 3 (FHI/NCD-RisC), ≈68 000 (FHI) | alle har kilde | OK |
| Eksempeldata merket | én gang per fil | nettside, app og merkevarebok | OK |
| Leger og personale | bare roller | roller og «HPR-nummer når de er ansatt» | OK |

Forbudte ord (skanning, screening som vårt tilbud, biohacking, optimalisere, superhelse, revolusjonerende) står bare i merkevarebokens lister over «Vi sier aldri». Der står de med hensikt.

### Visuell gjennomgang

165 skjermbilder ligger i `qa/shots/`, alle tatt med deviceScaleFactor 1, og alle er sett gjennom. De dekker:

- alle visningene på nettsiden i 1280 lys, 390 mørk og 720, på begge språk
- hvert steg i bestillingsflyten
- alle app-skjermene i lys og mørk
- hele merkevareboken i 1280, pluss smale bredder
- plantegningen i alle bredder og temaer, også forstørret

Nivået holder studiokvalitet. Hver første skjerm har ett sterkt bilde: ringen på nettsiden og i merkevareboken, telefonen i appen og tegningen i plantegningen.

## 2. Funn og rettinger

### Plantegning (`klinikk/plantegning.html`)

1. **Temaet var låst og fulgte en egen knapp.** Filen hadde `data-theme="light"` fast i `<html>`, en temaknapp og et eget tema i `localStorage`.
   - Retting: attributtet, knappen og skriptet er fjernet.
   - Alle fargene er nå tokens med `light-dark()`, overstyrt av `:root[data-theme]`, og følger `prefers-color-scheme` når attributtet mangler.
   - `theme-color` følger fargemodus.
2. **Død lenke.** «Åpne SVG-filen» pekte til `plantegning.svg`, en relativ fil som ikke følger med artefakten. Lenken til `KONSEPTBOK.md` hadde samme problem.
   - Retting: SVG-lenken er byttet ut med knappen «Forstørr tegningen» (`aria-pressed`, `aria-controls`). Den gir tegningen en bredde på 2 320 px i et vannrett rulleområde, og knappeteksten bytter til «Tilpass til bredden».
   - Konseptboken er nå nevnt som ren tekst.
   - Forstørret er minste etikett 16 px, og siden ruller ikke vannrett.
3. **Tegningen kom ikke før under folden.** Faktaruten og innledningen sto mellom overskriften og tegningen.
   - Retting: tegningen er flyttet opp i første skjerm, og faktaruten og innledningen står nå under den.
   - Seksjonen har fått en skjult `h2`, så overskriftshierarkiet holder.
4. **Logoen i tittelfeltet var for liten for den fulle versjonen.** Den rendres på omtrent 42 px, men brukte versjonen med 60 streker.
   - Retting: byttet til versjonen med 12 streker (r 47, strek 12, dasharray `7 17.60914`, offset 3.5, signal 9 × 32).
5. **Tekst under 13 px.** Etikettene `.tk` på målestokken var 12 px. Retting: økt til 13 px.
6. **Ordet «screen».** «Motorisert screen» (tre steder) ligger for nær det forbudte «screening». Retting: endret til «Motorisert lerret».

### Merkevarebok (`brand/brandbook.html`)

7. **Kontrastbrudd.** De inaktive stegene i `.steps` hadde #6A7278 på Polarnatt, som gir 3,6:1.
   - Retting: fargen er endret til #A6ABAE, som gir 7,6:1.
   - Aktivt steg vises nå også med en strek under, så det ikke er markert med farge alene.
8. **Fastlegebrevet var beskrevet som samtykkebasert.** Dette er i strid med v1.1, endring 11: brevet sendes som standard, og kunden kan reservere seg.
   - Retting: brevmalen sier nå «Du får dette sammendraget som epikrise etter helsepersonelloven § 26. Kari kunne reservere seg, og har ikke gjort det.»
   - Bildeteksten sier nå «Fastlegen får som standard … Kunden kan reservere seg (helsepersonelloven §§ 26 og 29).»
9. **Feil mva-begrep.** Bedriftsarket sa «fritatt for mva». Retting: endret til «unntatt fra merverdiavgift», som er det korrekte begrepet for helsetjenester.
10. **Utdatert versjon.** Boken viste til founder-beslutninger v1.0 på to steder (hero og bunntekst). Retting: endret til v1.1.

### App (`app/index.html`)

11. **Appen fulgte ikke sidetemaet.** Standardvalget «Mørk om kvelden» styrte bare på klokkeslett, så `data-theme="light"` ga mørk app om kvelden.
    - Retting: appen følger nå `data-theme` og `prefers-color-scheme`, og bytter med en gang når de endres. Uten noe valg er den mørk fra kl. 19 til 07.
    - Beskrivelsen i innstillingene er oppdatert på norsk og engelsk.
    - Velkomstskjermen er mørk med hensikt, i alle temaer.
12. **Trykkflater.** Segmentknappene var 40 px høye. Retting: økt til 44 px.

### Nettside (`nettside/index.html`)

13. **Trykkflater.**
    - Språkknappene NO/EN var 38 px høye. Retting: økt til 44 px, og innerkanten er fjernet så toppfeltet beholder høyden.
    - Lenkene i bunnteksten var 40 px høye. Retting: økt til 44 px.
14. **Upresis åpningsdato.** Visningen «Om oss» sa «Åpner november 2027», og den engelske sa «Opening November 2027». Retting: endret til «Åpner 1. november 2027» og «Opening 1 November 2027».

Etter rettingene er hele matrisen kjørt på nytt, og alle fire filene gir 0 funn. Flyttestene, forstørrelsestesten og teksttrekket er også kjørt på nytt. Skjermbildene av de rettede visningene er tatt på nytt og sett gjennom.

## 3. Akseptert, ikke feil

1. **Føflekkpunktene i hudkartet (appen) er 24 × 24 px.** Kartet er for tett til 44 px uten at punktene overlapper. Det oppfyller WCAG 2.5.8 (24 px). Hver føflekk vi følger med på har også en rad i full størrelse i listen rett under kartet.
2. **Bryterne (appen) er 51 × 31 px synlig.** Med `::before` er trykkflaten 55 × 45 px.
3. **Målingen sier 43 px på noen knapper i appen ved 720 og 1280.** Det skyldes at telefonrammen er skalert ned på stor skjerm. I faktisk størrelse (390) er knappene 44 px eller mer.
4. **Heroen i merkevareboken er mørk også i lyst tema.** Det er et bevisst merkevarefelt med Måleringen på Polarnatt, og kontrasten er god.
5. **Etikettene i plantegningen er små ved full bredde.** Dette er en arkitekttegning. Knappen «Forstørr tegningen» og romskjemaet i fulltekst rett under dekker behovet.

Merknader utenfor denne testen:

- Brandplattformen ber om «Legene (navn, ansikt, HPR)». Det strider mot regelen om å ikke vise oppdiktede leger. Leveransene bruker riktig roller til leger er ansatt, og brandplattformen bør presiseres.
- `klinikk/KONSEPTBOK.md` (internt dokument) bruker «screen» om lerretet. Dette er ikke kundevendt.

## 4. Filer

- Rettet: `nettside/index.html`, `app/index.html`, `brand/brandbook.html`, `klinikk/plantegning.html`
- Skjermbilder: `qa/shots/` (165 filer, navngitt `side-språk-visning-bredde-tema.png`)
