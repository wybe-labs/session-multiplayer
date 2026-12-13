# Krino – logo og designtokens (v1.1, 13.12.2026)

Dette er de endelige merkevarefilene for Krino. `brand/brandplattform.md` (kapittel 7) er styrende. Logoen beskrives slik i BESLUTNINGER v1.3 §10 og §12 #34: **60 posisjoner: 59 målestreker og én signalstrek klokka 12**. Slik er filene tegnet siden v1.0. Versjon 1.1 endrer bare teksten. Står det noe annet her, gjelder brandplattformen. Det som ikke står i brandplattformen, er merket **(forslag)** og må godkjennes av designansvarlig.

> **Før trykk:** Brandplattformen sier at vi ikke trykker noe før varemerkeklareringen av KRINO er ferdig (11.2). Filene kan brukes i digitale prototyper nå. Skilt, kort, uniformer og kampanjer venter.

Skissene `brand/krino-symbol-maaleringen.svg` og `brand/krino-symbol-liten.svg` (v0.2) er erstattet av filene i denne mappen.

---

## 1. Filer

| Fil | Hva det er | Når den brukes |
|---|---|---|
| `krino-symbol.svg` | Måleringen: 60 posisjoner, 59 målestreker i Polarnatt og nullpunktstreken i Krino Signal klokka 12. Transparent bunn, viewBox 120 × 120. | Symbol alene på lys bunn, **fra 48 px** |
| `krino-symbol-inverse.svg` | Samme symbol med målestreker i Isbre. | Symbol alene på mørk bunn, fra 48 px |
| `krino-symbol-small.svg` | Liten versjon med 12 posisjoner (11 streker og nullpunktstreken). | Symbol **under 48 px**, ned til 16 px |
| `krino-wordmark.svg` | Ordmerket «krino» som kurver (ingen fontavhengighet). | Når symbolet allerede står i nærheten, eller der det er trangt i bredden |
| `krino-logo-horizontal.svg` | Liggende logo: symbolet til venstre og ordmerket til høyre. | **Hovedlogo.** Nettside, app-topp, dokumenter |
| `krino-logo-horizontal-inverse.svg` | Liggende logo i Isbre, med nullpunktstreken i Krino Signal. | Mørk bunn (Polarnatt) |
| `krino-logo-stacked.svg` | Stående logo: symbolet over ordmerket. | Kvadratiske flater, profilbilder, fasade og innendørs skilting, Nullpunktkortet |
| `krino-app-icon.svg` | App-ikon 1024 × 1024: Polarnatt-flate, symbolet i Isbre fyller 70 %. | App Store, Google Play, nettside og presentasjoner |
| `favicon.svg` | Liten symbolversjon, beskåret. Bytter selv til Isbre-streker i mørk nettleser. | Nettleserfane |
| `tokens.css` | CSS-variabler: palett med lys og mørk modus (`light-dark()`), typografiskala, 8 pt-avstand, radius, bevegelse og logomål. | All web (nettside, booking, intern visning) |
| `preview/` | PNG-forhåndsvisninger av alle filene, testark for små størrelser, `oversikt.png`, `tokens-specimen.html` med skjermbilder i lys og mørk modus, og `ring-animasjon.html` (tegneanimasjonen). | Kontroll og deling |

Alle SVG-ene er håndskrevne, uten skjulte lag, og validert som XML. Strekantall og plasseringen av nullpunktstreken er kontrollert maskinelt i gjengitte bilder: 59 + 1 i alle 60-versjoner og 11 + 1 i små versjoner, med signalstreken på 0°. Avviket fra 6°-rutenettet er under 0,1°.

---

## 2. Konstruksjon

### Måleringen (`krino-symbol.svg`)
- `viewBox 0 0 120 120`, sentrum (60, 60). Det er 8 enheter luft rundt ringen i filen.
- Ringen har 60 posisjoner, én per 6°: 59 målestreker og nullpunktstreken klokka 12. Målestrekene ligger fra r 44 til r 52 og er 1,6 enheter brede med rette ender. Teknisk er de et dash-mønster på r 48: `stroke-width 8`, `stroke-dasharray "1.6 3.42655"` (perioden er 2π · 48 / 60).
- Nullpunktstreken er `rect x 58.25 y 8 w 3.5 h 26` i `#19B3A1`. Den går fra r 52 inn til r 26.
- Sentrum er tomt.

### Liten versjon (`krino-symbol-small.svg`, `favicon.svg`)
- Har 12 posisjoner: 11 streker fra r 41 til r 53 (`r 47`, `stroke-width 12`, `dasharray "7 17.60914"`) og nullpunktstreken.
- Nullpunktstreken er 9 × 32 (`x 55.5 y 7`). Toppen flukter med ringens ytterkant, slik som i den store versjonen.

### Ordmerket (`krino-wordmark.svg`)
- Bygget på **Instrument Sans SemiBold 600** (SIL OFL 1.1, © 2022 The Instrument Sans Project Authors), med sporing +1 % og kerning fra fonten (r–i). Det er gjort om til kurver og overlappene er slått sammen.
- **«o»** er en geometrisk sirkel som gjentar ringen (ytre r 79,5, indre r 44,7).
- **«k»** har armer som er kuttet vinkelrett på strekretningen, slik som målestrekene. Armen står i 43° og beinet i −46°. De ytterste hjørnene går 1,8 enheter over x-høyden og under grunnlinjen som optisk overheng. «k» er spacet om etter de kortere armene.
- **«i»** har kvadratisk prikk, slik den er i Instrument Sans.
- Mål i filens enheter: grunnlinje y 220, x-høyde 153, topp av «k» y 2 (**ordmerkehøyden H = 218**), stammebredde 38, og «n» er 145,5 bred.
- Ordmerket er alltid Polarnatt eller Isbre, aldri Krino Signal.

### Liggende logo (brandplattform 7.3)
- Symbolets diameter er 1,35 × H = **294,3**.
- Avstanden fra ringen til «k» er lik bredden på «n» = **145,5**.
- Symbolet er sentrert vertikalt på ordmerkehøyden (grunnlinjen til toppen av «k»). **(forslag:** brandplattformen sier ikke hvordan symbolet skal stå vertikalt.)
- Filen er 1125,3 × 294,3 enheter og tett rundt figuren.

### Stående logo (forslag, ikke spesifisert i brandplattformen)
- Symbolets diameter er 2 × H = **436**. Det er sentrert over ordmerket.
- Avstanden fra ringen ned til toppen av «k» er halve bredden på «n» = **72,75**.
- Filen er 685,5 × 729,75 enheter.

### App-ikon
- Ringens ytre diameter er 70 % av 1024 = 716,8 px. Symbolet står sentrert, i Isbre på Polarnatt.
- Hjørneradius `rx 229` (≈ 22,4 %) er bare for visning. **Til App Store og Google Play** eksporteres flaten uten avrunding (fjern `rx`), fordi operativsystemet legger på sin egen maske.
- Når ringen blir mindre enn 48 px (ikon under ca. 70 px), lages ikonet med 12-posisjonsversjonen i stedet.

---

## 3. Frisone og minstestørrelser

Frisonen måles fra figurens ytterkant (ringen og bokstavene), ikke fra filkanten. Ingen tekst, bildekant eller annen grafikk skal stå innenfor.

| Oppsett | Frisone | Minste størrelse |
|---|---|---|
| Liggende logo | **Symbolets radius** (brandplattform 7.3) = 0,675 × H ≈ **13 % av logoens bredde** | **96 px** bred på skjerm, **24 mm** på trykk. Ringen er under 48 px når logoen er smalere enn **184 px**. Det fungerer på skjermer med høy oppløsning, men bruk helst ≥ 184 px på vanlige skjermer |
| Stående logo | Samme absolutte mål som liggende ved samme ordmerkestørrelse: 0,675 × H ≈ **21 % av logoens bredde** (forslag) | **76 px** bred, slik at ringen er 48 px (forslag) |
| Ordmerket alene | Høyden til «n» (x-høyden) på alle sider (forslag) | 64 px bred (forslag) |
| Symbol, 60 posisjoner | ¼ av diameteren på alle sider (forslag). Filen har allerede 8/120 luft innebygd | **48 px** |
| Symbol, 12 posisjoner | ¼ av diameteren (forslag) | **16 px** |
| App-ikon og favicon | Flaten er gitt, så det er ingen ekstra frisone | – |

---

## 4. Farger og bakgrunner

| Bakgrunn | Bruk |
|---|---|
| Isbre `#F4F6F5`, hvit eller Sand `#E9E1D8` | Standardfilene med Polarnatt-streker og Polarnatt-ordmerke (13,6:1 på Sand) |
| Polarnatt `#0E1A24` eller rolig, mørk fotoflate | `-inverse`-filene med Isbre. Nullpunktstreken er Krino Signal (6,7:1 på Polarnatt) |
| Krino Signal, Signal dyp, Rav eller urolige bilder | **Ikke bruk logoen her.** Nullpunktstreken forsvinner, eller signalet mister betydningen |

- Nullpunktstreken er **alltid** `#19B3A1`, og signalfargen brukes **bare** der. Ved enfarget gjengivelse (preging, graving, faks) får nullpunktstreken samme farge som resten. Den beholder da posisjon og lengde, slik at den fortsatt leses som signalet.
- Logoen bruker ingen rødfarge, gradienter, glød eller skygger.

---

## 5. Ikke gjør

- Ikke roter ringen. Nullpunktstreken står alltid klokka 12.
- Ikke animer ringen som en lastesirkel. Den skal ikke spinne, pulsere eller gå i loop.
- Ikke endre antall posisjoner. Bruk 60 (59 målestreker og nullpunktstreken) fra 48 px og 12 (11 streker og nullpunktstreken) under 48 px. Andre varianter finnes ikke.
- Ikke sett ordmerket med levende tekst eller en annen font. Bruk alltid kurvene.
- Ikke strekk, forvreng eller endre avstanden mellom symbol og ordmerke.
- Ikke fyll sentrum eller legg noe inni ringen (tall, ikon, bilde). Sentrum er plassen til mennesket.
- Ikke legg til kors, hjerter, EKG-kurver, stetoskop, DNA-spiraler eller dyr.
- Ikke gi logoen Krino Signal-farge, Rav eller noen annen farge enn Polarnatt eller Isbre (bortsett fra nullpunktstreken).
- Ikke plasser logoen i en boks med kant eller bakgrunnsform, bortsett fra i app-ikonet.

---

## 6. Bevegelse: Måleringen tegnes

Strekene tegnes med klokka fra kl. 12 på **600 ms** med en rolig ease-out, og nullpunktstreken kommer sist. Animasjonen kjøres én gang og aldri i loop, og den er slått av ved `prefers-reduced-motion`. Et komplett, testet eksempel ligger i `preview/ring-animasjon.html`, og bildene i `preview/ring-animasjon_bilder.png` viser forløpet. Prinsippet:

```html
<svg class="krino-ring" viewBox="0 0 120 120" role="img" aria-label="Krino">
  <mask id="krino-ring-draw"><!-- id må være unik på siden -->
    <path class="reveal" d="M60 12A48 48 0 1 1 59.999 12" fill="none" stroke="#fff" stroke-width="12" pathLength="1"/>
  </mask>
  <path class="ticks" mask="url(#krino-ring-draw)" d="M62.5121 12.0658A48 48 0 1 1 57.4879 12.0658"
        fill="none" stroke="#0E1A24" stroke-width="8" stroke-dasharray="1.6 3.42655" stroke-dashoffset="3.31327"/>
  <rect class="signal" x="58.25" y="8" width="3.5" height="26" fill="#19B3A1"/>
</svg>
```
```css
.krino-ring .reveal { stroke-dasharray: 1 1; stroke-dashoffset: 1; animation: krino-draw var(--duration-ring-draw) var(--ease-out) forwards; }
.krino-ring .signal { transform-box: fill-box; transform-origin: 50% 0; transform: scaleY(0);
                      animation: krino-signal 200ms var(--ease-out) var(--duration-ring-draw) forwards; }
@keyframes krino-draw   { to { stroke-dashoffset: 0; } }
@keyframes krino-signal { to { transform: scaleY(1); } }
@media (prefers-reduced-motion: reduce) { .krino-ring .reveal, .krino-ring .signal { animation: none; stroke-dashoffset: 0; transform: none; } }
```

**Ikke** animer `stroke-dashoffset` på selve strekene. Da vandrer mønsteret rundt, og ringen blir en lastesirkel.

---

## 7. Bruk på web

```html
<!-- Favicon og fargetema -->
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">   <!-- PNG eksportert fra favicon.svg, for Safari og eldre nettlesere -->
<link rel="apple-touch-icon" href="/apple-touch-icon.png">              <!-- 180 × 180 fra krino-app-icon.svg uten rx -->
<meta name="theme-color" content="#F4F6F5" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E1A24" media="(prefers-color-scheme: dark)">

<!-- Logo som følger lys/mørk modus -->
<a href="/" aria-label="Krino – til forsiden">
  <picture>
    <source srcset="/brand/krino-logo-horizontal-inverse.svg" media="(prefers-color-scheme: dark)">
    <img src="/brand/krino-logo-horizontal.svg" alt="Krino" width="184" height="48">
  </picture>
</a>

<!-- Tokens -->
<link rel="stylesheet" href="/brand/tokens.css">
```

**Fonter:** I produksjon skal fontene være **selvhostet** (brandplattform 7.2, GDPR). Prototyper og HTML-leveranser kan bruke Google Fonts:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Instrument+Sans:wght@400;500;600&family=Newsreader:opsz,wght@6..72,300;6..72,400&display=swap" rel="stylesheet">
```

---

## 8. tokens.css i korte trekk

- **Palett:** de åtte låste fargene ligger som `--krino-*`. Semantiske variabler (`--color-bg`, `--color-text`, `--color-link`, `--color-status-watch` …) bruker `light-dark()` og følger systemvalget. `data-theme="light|dark"` på `<html>` tvinger et tema. Det finnes en reserve for nettlesere uten `light-dark()`.
- **Mørk modus** trenger noen toner som ikke står i paletten. De er **blandet av paletten**, ikke nye merkefarger, og må godkjennes:

  | Tone | Verdi | Kontrast |
  |---|---|---|
  | Polarnatt hevet (kort) | `#1C2731` | – |
  | Referansefelt i grafer | `#253039` | – |
  | Hårlinje | `#37424A` | – |
  | Feltkant | `#6A7278` | 3,6:1 |
  | Sekundærtekst | `#A6ABAE` | 7,6:1 |
  | Rav lys («følg med») | `#B49B70` | 6,6:1 |

  Rav (3,1:1) og Grafitt (2,8:1) er for svake som tekst på Polarnatt. Derfor finnes de lyse variantene.
- **Kontraster i lys modus:**

  | Kombinasjon | Kontrast |
  |---|---|
  | Polarnatt på Isbre | 16,2:1 |
  | Signal dyp på Isbre | 4,8:1 |
  | Hvit på Signal dyp | 5,2:1 |
  | Grafitt på Isbre | 5,8:1 |
  | Rav på Isbre | 5,2:1 |
  | Krino Signal på Isbre | 2,4:1, **bare grafikk** |

- **Typografi:**
  - H1 56/60 og H2 36/42, Instrument Sans 600 med −1 % sporing
  - H3 24/30
  - Brødtekst 17/26
  - Etikett 13/18 i IBM Plex Mono
  - Måleverdi 48/52 i IBM Plex Mono 500 med `tabular-nums` og enheten i Grafitt

  Plex Mono brukes til tall, enheter, datoer og dataetiketter ved måleverdier. Den brukes **ikke** som sperret versal-«eyebrow» over overskrifter.
- **Avstand:** 8 pt-rutenett (`--space-1` = 8 px … `--space-16` = 128 px), med `--space-0-5` = 4 px som halvsteg i tett UI.
- **Radius:** 4 / 8 / 16 px, pluss `--radius-full` for statusprikker.
- **Bevegelse:** `--duration-ring-draw: 600ms`. Alle varigheter settes til 0 ved `prefers-reduced-motion`.
- **Appen** (React Native) kan ikke lese CSS. Verdiene speiles i appens tema med de samme navnene.

---

## 9. Produksjon og eksport

- **PNG:** Eksporter fra SVG med en nettleserbasert renderer (Chromium) eller Figma/Illustrator. Kontroller etterpå at det er 60 posisjoner og at signalstreken står klokka 12.
- **Skilt, graving, preging, vinylskjæring og Android VectorDrawable:** Konverter strek til flate (*Outline stroke* / *Object → Path → Outline Stroke*) først. VectorDrawable og mange skjæreprogrammer støtter ikke `stroke-dasharray`.
- **CMYK, Pantone og RAL** er ikke fastsatt ennå. De avtales med trykkeri og skiltleverandør etter varemerkeklareringen. Ikke anslå dem.

---

## 10. Tekniske avvik og åpne punkter

1. **Ringen er en åpen bue, ikke en lukket sirkel.** Brandplattform 7.3 beskriver strekene som en `circle` med `rotate(-90)` og `dashoffset 0.8`. Da ligger det en skjult målestrek under nullpunktstreken. Den ga synlig kantstøy på toppen av signalstreken ved antialiasing (målt i app-ikonet på 1024 px), og den ville blitt skåret eller gravert med på skilt. Filene bruker derfor samme radius, strekbredde og dash-mønster på en bue fra 3° til 357°. Resultatet er visuelt identisk, men uten skjult geometri. Andre leveranser (nettside, app) bør bruke `path`-varianten fra denne mappen.
2. **Nullpunktstreken i små versjoner** står på `y 7` (flukter med ringens ytterkant r 53), ikke på `y 6` som i skissen.
3. **Stående logo, vertikal plassering av symbolet i liggende logo og frisoner for symbol og ordmerke alene** er forslag. Brandplattformen spesifiserer dem ikke.
4. **12-posisjonsversjonen kan minne om en lastesirkel** i 16–32 px, særlig i grensesnitt der den står ved siden av innhold som lastes. Den skal aldri stå alene som «venter»-indikator. Uttrykket bør vurderes i språk- og brukertesten (brandplattform 11.2, punkt 5).
5. **Mørk modus-tonene** i `tokens.css` er avledet og må godkjennes.
