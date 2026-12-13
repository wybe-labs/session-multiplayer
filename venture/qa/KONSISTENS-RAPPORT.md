# Konsistensrapport v1.2 – KRINO

**Dato:** 13.12.2026
**Rolle:** Kritisk konsistensrevisjon etter at tre skribenter oppdaterte de avledede dokumentene til BESLUTNINGER v1.2 og finansmodell v1.2. Utgangspunktet er at det finnes feil.
**Rangorden:** `BESLUTNINGER.md` v1.2 (med endringsloggen i §12) gjelder først. Deretter kommer `finans/README.md` og `finans/csv/*` (Base med mindre et scenario er nevnt). Research-notatene 01–12 er historiske og er ikke endret. Der de spriker, gjelder BESLUTNINGER.
**Ikke endret:** `BESLUTNINGER.md`, `research/` og `finans/`. Avvik der er ført opp som punkter for founder (kap. 4).

---

## 1. Metode

1. **Faktaark.** Vi bygde `qa/FAKTAARK-v1.2.md` med 140 nummererte fakta (selskap, produkt, priser, drift, lokaler og capex, tidslinje, porter med modellverdier, tilbakebetaling per klinikk, kapital og eiertabell, årstall 2027–2033, scenarioer og merkevare). Hvert faktum har kilde i BESLUTNINGER eller i modellen.
2. **Søk etter utdaterte uttrykk** i alle avledede filer: Dublin, Irland, irsk, «4 land», «fire land», «åtte», 650, 320 MNOK, €30, €60, 1 011, 110 mnd., 75 MNOK, 25 legeminutter, 20 min per kunde for verter, 550 kr for lab, trappetrinn, Krino Holding, «med samtykke» om fastlegebrevet, «fritatt» om mva, DKK 3 450, Statsforvalteren og «virkedager». Treff i historikk, research-sitater og forbudslister er vurdert og latt stå.
3. **Tallseksjoner lest i sin helhet og regnet på nytt:**
   - `FORRETNINGSPLAN.md`: nøkkeltabell, årstabell med radsummer, FTE (30,0 = Oslo 14,9 + pop-up 4,6 + HK 10,5), tabell per klinikk, tilbakebetaling, etablering, scenarioer, sensitiviteter, eiertabell og bruk av midler (15.3).
   - `pitch/PITCH.md`, `TEASER.md` og `INVESTOR-FAQ.md`: bruk av midler (25,2 + 30,1 + 16,0 + 5,0 + 5,0 + 3,2 = 84,5), kassekurven mot `maanedlig_konsern.csv`, slide 12–15 og vedlegg, eksitregnestykket og eierandeler.
   - `drift/*.md`: FTE per måned mot `maanedlig_klinikker.csv` (alle måneder 2027–2029 stemmer), HK-årsverk per år (summene 9,0 / 10,5 / 18,9 / 23,8 / 25,5 stemmer), lønnskost ved åpning (28,34 MNOK, regnet på nytt), pensjon, vikarbuffer, legeminutter (117 og 147 per time), kapasitet (16 104 og ca. 20 100 med suite nr. 5), trakten for driftsmåned 1–6 (2 745 målinger), driftsår 1 (7 030), CAC (7 574 nye kunder × 700 kr = 5,3 MNOK, blandet ca. 980 kr), budsjettet for 2027 (rader og kolonner summerer til 2,80), porter og P90-forskyvning.
   - `app/APP-SPEC.md`, `brand/brandplattform.md`, `brand/assets/README.md` og `klinikk/KONSEPTBOK.md`: priser, tider, selskapsnavn, land og klinikker, varemerkeplan, capex, ombyggingsrammen (13 934 kNOK eks. mva, netto 16 284 kNOK inkl. mva etter TI) og reinvestering.
4. **Synlig tekst i HTML.** Tekst i `nettside/index.html` (JavaScript-strenger, nb og en), `app/index.html`, `brand/brandbook.html` og `klinikk/plantegning.html` er hentet ut og sjekket for priser, datoer, minutter, mva («unntatt»), fastlegebrevet (standard med reservasjonsrett), tidslinje, selskapsnavn og forbudte ord.
5. **Røyktest.** Etter endringene i HTML kjørte vi Playwright på 1280 og 390 px: ingen konsollfeil og ingen horisontal overflyt (kap. 5).

---

## 2. Rettelser i denne runden

Linjenummer gjelder filen etter rettelsen.

| # | Fil:linje | Gammelt | Nytt | Grunnlag |
|---|---|---|---|---|
| 1 | `FORRETNINGSPLAN.md:656` | «Brandplattformen omtaler «Krino Holding AS». BESLUTNINGER §1 gjelder: konsernet heter Krino Group AS.» | «Brandplattformen bruker selskapsnavnene i BESLUTNINGER §1: Krino Group AS, Krino Tech AS og Krino Helse AS.» | Brandplattformen v1.1 bruker nå Krino Group AS (§0, §11.3–11.4). Setningen var utdatert |
| 2 | `FORRETNINGSPLAN.md:659` | «Madrid-søknaden for Norden, EU, Storbritannia og Sveits» | «Madrid-søknaden for EU, Storbritannia og Sveits» | B §1 |
| 3 | `FORRETNINGSPLAN.md:660` | «Formell klarering er gjort før noe trykkes.» | «Formell klarering hos varemerkefullmektig gjøres før noe trykkes.» | B §1. Klareringen er ikke gjort |
| 4 | `FORRETNINGSPLAN.md:661` | «krino.com kjøpes via megler» | «krino.com forsøkes kjøpt via megler» | B §1 |
| 5 | `FORRETNINGSPLAN.md:1228` | «Bankgarantier og annet \| ca. −2,2» | «ca. −2,1» | Modellen: −84,469 + 49,273 + 33,05 = −2,146. Med −2,2 ble summen −84,6, ikke −84,5 |
| 6 | `pitch/PITCH.md:25` | «Brandplattformen §0 og §11 bruker fortsatt Krino Holding AS. Decket bruker BESLUTNINGER §1 …» | «Brandplattformen §0 og §11 og decket bruker nå navnene i BESLUTNINGER §1 … Det som står åpent, er at «Krino Group» og «Krino Tech» ennå ikke er søkt opp i Brreg. Det gjøres før stiftelsen (brandplattform §11.3).» | Brandplattformen v1.1. Det åpne punktet er Brreg-søket |
| 7 | `pitch/INVESTOR-FAQ.md:210` | «(egen omregning, effektene er ikke kjørt samlet i modellen)» | «(Sensitivitet tabell 2 kjører kombinasjonen med Base-prisen: 10,8 mot 9,5 MNOK. Det er en ren kostnadseffekt, så den blir omtrent den samme ved 3 990 kr, men det er ikke kjørt i modellen)» | `sensitivitet.csv` tabell 2: 450 kr × 20 min = 10,83, Base 9,45 |
| 8 | `brand/brandplattform.md:415` | «Klassene er 44, 9, 42, 10 og 35» | «Klassene i søknaden er 44, 9, 42 og 10 (BESLUTNINGER §1). Klasse 35 … vurderes av fullmektigen.» | B §1. Samme formulering som brandbook |
| 9 | `brand/brandplattform.md:416` | «søk om norsk registrering hos Patentstyret og EU-varemerke hos EUIPO i de samme klassene. EUIPOs offisielle avgift … Norge er ikke med i EU-varemerket, så vi trenger begge.» | «søk om norsk registrering hos Patentstyret i januar 2027 i de fire klassene (BESLUTNINGER §1). Patentstyrets avgift er etter deres gjeldende prisliste (sjekkes).» | B §1: EU dekkes av Madrid-søknaden |
| 10 | `brand/brandplattform.md:417` | «Senere: en Madrid-utvidelse til Storbritannia og Sveits før eventuell lansering der, og egen klarering før USA.» | «Innen seks måneder: en Madrid-søknad for EU, Storbritannia og Sveits, basert på den norske søknaden (BESLUTNINGER §1). Kostnaden står i `drift/COMPLIANCE-SJEKKLISTE.md` C4. Til sammenligning er EUIPOs offisielle avgift for en direkte EU-søknad €850 … Før USA gjør vi egen klarering.» | B §1. EUIPO-avgiften er beholdt som sammenligning, slik at kilden i §12 fortsatt brukes |
| 11 | `klinikk/KONSEPTBOK.md:416` | «Capex inkl. mva … Standard: 21 MNOK» | «21 MNOK (Helsinki 22 MNOK)» | B §8: Helsinki 22 MNOK |
| 12 | `nettside/index.html:1082` | «25 legeminutter per gjest, og ingen salgsmål i rommet.» | «22 legeminutter per gjest: 20 til samtalen og 2 til forberedelse. Ingen salgsmål i rommet.» | B §4, §12 #2 |
| 13 | `nettside/index.html:1563` | «25 doctor minutes per guest, and no sales targets in the room.» | «22 doctor minutes per guest: 20 for the consultation and 2 for preparation. No sales targets in the room.» | B §4, §12 #2 |
| 14 | `brand/brandbook.html:642` | «Brandplattform v1.0 og founder-beslutninger v1.1» | «Brandplattform v1.1 og founder-beslutninger v1.2» | Innholdet er oppdatert til v1.2 (Stavanger, ingen irsk enhet) |
| 15 | `brand/brandbook.html:1705` | «Bygger på brandplattform v1.0 og founder-beslutninger v1.1» | «Bygger på brandplattform v1.1 og founder-beslutninger v1.2» | Som #14 |

---

## 3. Kontrollert uten avvik

- **FORRETNINGSPLAN.md:** Alle tall i nøkkeltabellen, årstabellen, tabellen per klinikk (13.7), tilbakebetalingstabellen, etableringen, scenarioene, sensitivitetene og eiertabellen stemmer med modellen. Stavanger 2033 har 12 834 målinger. Irland nevnes bare som research og neste bølge.
- **PITCH.md og TEASER.md:** Bruk av midler summerer til 84,5 MNOK. Pop-up, Vika og garantier summerer til 10,0. Kassekurven stemmer med `maanedlig_konsern.csv` (kasse 12,5 MNOK og 3,4 måneders brenning i nov. 2028).
- **INVESTOR-FAQ.md:** Legekost 2,14 MNOK, 520/470 kr, Q10, Q18, HK 60,5 mot 62,8 og eksitregnestykket stemmer. Investorandelen på 59,7 % er riktig med uavrundet 0,5966. Trinntabellen i Q8 (4,8 + 4,6 = 9,4 mot 9,5) har samme avrunding som README tabell 3 og er latt stå.
- **drift/:** FTE per måned for Oslo stemmer i alle måneder jun. 2027–des. 2029 (13,5 ved åpning, 14,9 i des. 2028, 21,3 fra okt. 2029). HK-tabellen summerer riktig hvert år. Lønnskost ved åpning (15,26 + 2,24 + 10,84 = 28,34 MNOK), pensjon (105 550 kr for lege, 148 838 kr for medisinsk direktør), skifttillegg (6,8 %), vikarbuffer (0,44 mot ca. 0,35 MNOK), lønn før åpning (9,1 + 2,4 = 11,5 MNOK), sensitiviteten for 30 legeminutter (6,9 MNOK), Series A-porten (61,4 / 65,0 %, snitt 63,2 %), P90-forskyvningen (ca. 50 / 54 % i sep.–okt. 2028), forsinkelse av Series A (3,8 og 27,0 MNOK), utstyrsbudsjettet (5,91 MNOK eks. mva, 7,4 inkl. mva) og § 3-3 a («straks» til Helsetilsynet og Ukom) stemmer.
- **APP-SPEC.md:** Priser, 12 vertsminutter, 45 min og 20 min, tre land innen 2031 og neste bølge fra 2032 (ikke i Base) stemmer. Prisene for Norsk helsenett avviker i form fra COMPLIANCE-SJEKKLISTE E5, men begge gjengir tabellen i notat 02 riktig.
- **brandplattform.md:** Krino Group AS, Krino Tech AS og Krino Helse AS, Krino Danmark ApS og Krino Suomi Oy, fastlegebrevet som standard med reservasjonsrett, 7 faste klinikker i 3 land og 20 minutter lege stemmer. Dublin nevnes bare i uttaletesten og som mulig neste bølge.
- **KONSEPTBOK.md:** 567 m², ombyggingsrammen, utstyret (7 383 kNOK), capex 25,1 + 1,2, København 30 MNOK, reinvestering (Oslo nov. 2032 7,4 MNOK, pop-up aug. 2033 5,0 MNOK), 22 legeminutter og rekkefølgen i utrullingen stemmer.
- **HTML:** Nettsiden har riktige priser (4 490, 3 690 for de 2 000 første til 31.01.2028, 3 790, 8 290, 3 890 / 3 590 / 3 290, 1 290 / 1 490 / 1 690 kr), «unntatt fra mva», fastlegebrev «med mindre du reserverer deg», tidslinjen med Stavanger i 2031 og 70 / 45 / 20 minutter. Appen har fastlegebrevet på som standard med mulighet til å si nei, og 12 vertsminutter i flyten. Plantegningen har 22 legeminutter, 12 vertsminutter og 5,33 kunder i timen. Forbudte ord finnes bare i forbudslister.

---

## 4. Punkter for founder

**Fra skribentene (kontrollert der det var mulig):**

1. **Grunnleggerprisen.** Modellen gir ca. 1 150 målinger i Oslo fra nov. 2027 til jan. 2028. Med kundemiksen for 2027–28 (ca. 69 % privat når Bedrift er 8 %) er ca. 800 av dem private kunder. Tilbudet gjelder «de 2 000 første» med fast sluttdato 31.01.2028 (B §3). Taket på 2 000 nås altså ikke innen sluttdatoen i Base.
2. **P90-åpning.** Ved åpning i feb. 2028 forskyves Series A-, pop-up- og Vika-portene ca. 3 måneder (Oslo ca. 52 % i sep.–okt. 2028). Standby-fasiliteten på 30 MNOK dekker gapet (sensitivitet 4: 3,8 og 27,0 MNOK).
3. **Notat 02 §2.3 er feil om varslingsplikten.** Notatet sier 5 virkedager og Statsforvalteren. Loven (spesialisthelsetjenesteloven § 3-3 a) krever varsel **straks** til Helsetilsynet og Ukom. Driftsdokumentene følger loven. Research endres ikke, så notatet bør merkes av founder.
4. **Ledende sykepleier.** Lønnsbåndet er 790 000 kr, mens modellen budsjetterer 720 000 kr. Merkostnaden er ca. 0,1 MNOK per år (70 000 × 1,07 × 1,28 = 0,096 MNOK).
5. **Vikarpoolen på stasjonen** bruker ca. 0,35 av bufferen på 0,44 MNOK per år fram til stasjonen får +0,5 FTE i apr. 2029.
6. **CAC i Series A-porten er ikke definert.** BESLUTNINGER sier ikke om kravet ≤ 800 kr gjelder løpende CAC i 2028 (700 kr i modellen) eller blandet CAC med lanseringsbudsjettet (ca. 980 kr).
7. **Gavekort ved prissteget.** Vilkåret for gavekort kjøpt før 1.1.2029 og innløst etter prissteget står som åpen plassholder (COMPLIANCE-SJEKKLISTE I4).
8. **Brreg.** «Krino Group» og «Krino Tech» er ikke søkt opp før stiftelsen (brandplattform §11.3).
9. **København og Helsinki bryter tilbakebetalingsregelen (a)** (44,8 og 46,9 mnd. mot ≤ 36), men ligger i Base fordi tidsplanen i B §8 har dem med (finans/README, risiko 8).

**Fra denne revisjonen:**

10. **Klasse 35 for varemerket.** B §1 nevner fire klasser (44, 9, 42 og 10). Brandbook og nå brandplattformen sier at klasse 35 vurderes av fullmektigen. Founder bør avgjøre om klasse 35 skal med i søknaden.
11. **Markedsføring for alle klinikker i 2028.** LANSERINGSPLAN kap. 7 oppgir ca. 6,6 MNOK. Tallet kan ikke kontrolleres fra CSV-eksporten, fordi markedsføring ikke er en egen linje per klinikk. Modellagenten kan legge den inn.
12. **Måleringen i logofilene.** B §10 og brandplattform §7.3 sier «60 målestreker og én signalstrek». Filene i `brand/assets` har 60 posisjoner: 59 målestreker og signalstreken klokka 12 (assets README). Det har vært slik siden v1.0. Founder bør bekrefte hvilken formulering som gjelder.
13. **Versjonsmerking.** Brandbook står fortsatt som v1.0 (12.12.2026), selv om innholdet ble oppdatert 13.12.2026. Plantegningen står som «Klinikkonsept · versjon 1.0», mens KONSEPTBOK er v1.1. Teksten ellers stemmer. Versjonsnumrene er ikke endret, fordi det er founders valg.

---

## 5. HTML-filer endret i denne arbeidsflyten

| Fil | Endret av skribentene | Endret i denne revisjonen | Røyktest |
|---|---|---|---|
| `venture/nettside/index.html` | Ja: tidslinjen for 2031, «Trondheim og Dublin» ble «Trondheim og Stavanger» (nb og en) | Ja: 25 ble 22 legeminutter (nb linje 1082 og en linje 1563) | 1280 og 390 px: ingen konsollfeil, ingen overflyt. Siden «karriere» viser ny tekst både på nb og en |
| `venture/brand/brandbook.html` | Ja: produktraden (Trondheim og Stavanger), «British spelling in all English copy», og Krino Ireland Ltd er fjernet | Ja: «Bygger på» viser nå brandplattform v1.1 og founder-beslutninger v1.2 (linje 642 og 1705) | 1280 og 390 px: ingen konsollfeil, ingen overflyt |
| `venture/app/index.html` | Nei | Nei | – |
| `venture/klinikk/plantegning.html` | Nei | Nei | – |

Bare tekst er endret i HTML-filene. Markup, stil og skript er uendret (kontrollert med diff mot kopien fra før rettelsen).
