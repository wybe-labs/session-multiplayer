# Faktasjekk: «Hva gjør Neko som ikke vi gjør?» (per 13.12.2026)

**Kort svar.** Hovedkonklusjonen står seg. De fem viktigste tingene Neko gjør som Krino ikke gjør, er bekreftet eller delvis bekreftet:
1. Blodsvar i samme besøk.
2. Intern kardiolog- og hudlegevei, med ekko ved funn.
3. FDA-klarert egen maskinvare.
4. Salg av neste skann i besøket.
5. Fagfellevurdert validering og registrerte studier.

Analysen har likevel 22 feil eller unøyaktigheter. De viktigste:
- **Echo-2** er FDA-klarert for puls og respirasjonsfrekvens, ikke for LVET.
- **Lista over de 33 analysene finnes allerede.** Den ligger i `research/08-oppfolging-1.md:179–194`.
- **FoU-budsjettet på 3,5 MNOK i 2028 er allerede brukt opp** på ISO/MDR og sensorer. For 2027 er det 0.
- **Tilbakebetalingen på 48 mnd. for WB360 i alle suiter** regner ikke med service. Med service blir det ca. 55 mnd.
- **«Neko har ingen B2B-kanal» er for sterkt.** Neko bygger en B2B-funksjon fra juni 2026.
- **Med 30 min legetid** brytes 36-månedersregelen (ca. 44 mnd.).

Verdiene som brukes: **B** = bekreftet, **D** = delvis, **IF** = ikke funnet, **F** = feil. Kildene står sist. Alle filer ligger under `/home/user/session-multiplayer/venture/`.

---

## (a) Korrigert gap-tabell

| # | Område | Hva Neko gjør (verdi, kilde, dato) | Krino i dag (verdi, fil:linje) | Valgt bort eller hull | Hva det ville kreve | Founder-anbefaling |
|---|---|---|---|---|---|---|
| 1 | Blodsvar samme dag | **B.** Laboratoriet er på stedet. Nekos sider sier at svarene er klare før legesamtalen. Ifølge US-siden er det «50+ biomarkers» med svar i samme besøk (utdrag). Miami-pressemeldingen 09.12.26 sier bare «50+ … on-site», ikke når svarene kommer. WaPo-anmeldelsen sier at svarene var klare «before I left» [P]. | **B.** POC-svar på HbA1c og lipider (BESLUTNINGER.md:45). Ca. 33 analyser hos Fürst med svar innen 48 t (BESLUTNINGER.md:46, FP:288–293). | Valgt bort (FP:146–157, R02:11, :55) | Godkjenning etter FOR-1276 og en legespesialist (R02:55). 1,37 MNOK er SSB-snittet for legespesialister, ikke spesifikt for medisinsk biokjemi (R06:11). I tillegg kommer bioingeniører, analysatorer og akkreditering, som ikke er kostnadsberegnet. Fürst koster ca. 500 kr × 13 346 = 6,7 MNOK/år **i 2027-kroner** (FIN:35). | **Ta inn senere** (felles lab når Oslo har to klinikker, etter skriftlig svar fra Helsedirektoratet, R02:246). **Nå:** si presist hva som kommer i samtalen og hva som kommer innen 48 t. |
| 2 | Antall markører | **D.** «50+» er bekreftet [N]. Hvilke markører som inngår, er bare [P], og panelet varierer mellom markeder. | **F (rettet).** Det finnes en liste over alle 33 som forslag med Helfo-takster (research/08-oppfolging-1.md:179–194). B §2 er bare et sammendrag (BESLUTNINGER.md:46). | Valgt bort. Lista er ikke låst. | 0 MNOK. Medisinsk direktør låser lista. | **Ta inn nå:** lås og publiser lista. Ikke jag antallet (MP:131–141). |
| 3 | Kardiolog på EKG | **D/B.** En intern kardiolog vurderte EKG etter ca. 1 døgn og henviste videre (WaPo via Internewscast) [P]. Stillingsannonser sier at alle unormale hjerte- og karfunn vurderes av kardiolog [N, annonser]. | **B.** ELI 280-algoritmen er bare et forslag, og legen tolker (MALEPROTOKOLL.md:100). Ukentlig fagmøte med kardiolog (KLINISK-STYRING.md:253). **Tillegg:** Oslo-huben skal gi annen vurdering av EKG innen 48 t (FP:815, FP:876). B nevner bare en hudlege-hub (BESLUTNINGER.md:183), så B og FP spriker. | Hull. Planlagt for Europa, men ikke for Oslo-åpningen. | 10–15 % × 13 346 × ca. 300 kr gir 0,4–0,6 MNOK/år (egen vurdering). Dette ligger ikke i variabel kost (BESLUTNINGER.md:94). Tilbakebetalingen går fra 32,3 til ca. 34–35 mnd. | **Ta inn nå (før Oslo).** Framskynd EKG-huben og lukk motstriden mellom B §8 og FP 13. MP 6.2 står fast (MALEPROTOKOLL.md:192). |
| 4 | Ekko og ultralyd ved funn | **B (Nekos egen tekst, utdrag).** UK-siden: «in-house cardiologists and dermatologists perform certain follow-ups – free of charge». US-siden: ultralyd og ekko «where possible». Det er ikke sagt at det er gratis i alle markeder. | **B.** Ingen ultralyd (BESLUTNINGER.md:37). Hjertefunn går via fastlegen (MALEPROTOKOLL.md:192). | Valgt bort (FOR-1276, Austad) | Godkjenning, spesialist og utstyr (R02:55). | **Aldri i egen klinikk.** Vurder en betalt kardiologpartner ved revisjonen i mai 2028 (KLINISK-STYRING.md:142). |
| 5 | Svartid fra hudlege | **D.** Ca. 24 t [P]. Nekos US-side sier at flaggede føflekker vurderes av en Neko-hudlege [N, utdrag]. | **B.** Eksternt panel med svar innen 48 t, 350 kr per sak (BESLUTNINGER.md:48, MALEPROTOKOLL.md:174–188). | Valgt bort (kostnad og volum) | En 20 %-stilling koster ca. 0,45 MNOK og dekker ca. 3 600 kasus. Lønner seg fra 10–12 000 skann/år (R06:207). | **Ta inn senere** (ca. 2029). |
| 6 | Helkroppsbilde og 3D-avatar | **B.** Derma-2 er FDA-klarert (K253911, 20.05.2026, termografi og kamera). Avataren er [N] i App Store. ~6 000 bilder og 0,1 mm er [P]. | **B.** FotoFinder ATBM i 2D (BESLUTNINGER.md:41). WB360 er en opsjon i 2029 (BESLUTNINGER.md:115). | Valgt bort | Én WB360 koster 4,2 MNOK inkl. mva og 0,3 MNOK/år i service (R05:338). Det gir ca. 39 mnd. WB360 i alle fire suiter (+12,5 MNOK) gir **ca. 48 mnd. uten service og ca. 55 mnd. med service (rettet)**. | **Ta inn senere** med kravet om mer enn 10 % økt konvertering. |
| 7 | Egen sensorplattform | **D (rettet).** Tre 510(k)-klareringer: Derma-2 K253911 (20.05.26), Spectrum-2 K254129 (22.05.26, vevsoksygenering) og Echo-2 K254240 (22.09.26). Echo-2 er klassifisert som **kamerabasert måling av puls og respirasjonsfrekvens** (QOK/DXR), ikke LVET. Ingen klarering gjelder diagnose. Egen produksjon er [N, stillinger]. | **B.** Alt er kjøpt CE-utstyr. FoU er 1–2 MNOK/år fra 2028 (BESLUTNINGER.md:115). | Valgt bort | 25–60 MNOK (R05:190–211). **Tid (rettet):** 18–24 mnd. utvikling pluss 18–30 mnd. for MDR (R05:207–208), altså lengre enn 18–30 mnd. totalt. Det tilsvarer 12–28 % av Series B på 215 MNOK (FIN:71). | **Ta inn senere** (port: 3 klinikker og lukket Series B). |
| 8 | Fagfellevurdert validering | **B/D.** Artikkelen i Sci Rep 2026 (DOI 10.1038/s41598-026-51677-7) finnes. n = 238 er ikke selvstendig verifisert. MIND (NCT06989190) er bekreftet: sponsor HJN Sverige AB/Neko, rekrutterer, n≈400 (est.), slutt des. 2026 (est.). Karolinska-studien NCT07145567 er ikke sjekket på nytt. | **D.** PPV-definisjonen finnes allerede (KLINISK-STYRING.md:90). Første publiserte tall kommer nov. 2028. Ingen registrert studie. Dialogen med HUNT, Tromsø og OUS/UiO gjelder anonymiserte datasett, ikke validering (LANSERINGSPLAN.md:159). | Hull | **Rettet:** 3,5 MNOK i 2028 er allerede fordelt med 2,5 til ISO/MDR og 1,0 til sensorer (FP:589). 2027 har 0, og arbeidet i 2027 bæres av HK (FP:593). Registrering før piloten i okt. 2027 må derfor dekkes av HK- eller compliance-budsjettet. | **Ta inn nå:** forhåndsregistrer protokoll og analyseplan med PPV fra KS 5, og finn en forskningspartner. |
| 9 | Salg av neste skann i besøket | **B/D.** 75 % booker og forhåndsbetaler, og 80 % booker skann nr. 3 [N, PR 09.12.26]. £249 mot £299 er **bare [P]**, og Nekos UK-sider viser bare £299. En Trustpilot-anmelder opplevde press for å rebooke. | **B.** Medlem koster 3 790 kr mot 4 490 kr (BESLUTNINGER.md:66). Forbudet gjelder **tilleggstester** i rommet og salgsbonus (BESLUTNINGER.md:65, MALEPROTOKOLL.md:269), ikke neste måling. **Motstrid:** FP 9.1 har «kjøp av neste måling» i MVP (FP:566), mens APP har Bursdagstimen og fornyelse i v1.1 (APP-SPEC.md:116, :121). | Hull ved utsjekk. Krever ingen endring i B. | Ca. 0 MNOK: en ny utsjekkflyt hos verten. | **Ta inn nå:** verten tilbyr Medlem eller Bursdagstimen med uttrykkelig samtykke og angrerett. Lukk motstriden mellom FP og APP. |
| 10 | Hjertealder og fremskrivning | **D.** Heart Age, Benchmarks og Projections er [N] i App Store. Hjertealder er bekreftet av WaPo [P]. | **B.** Ingen score i appen. NORRISK 2 beregnes av legen (APP-SPEC.md:32, :310). | Valgt bort (MDR regel 11) | CE-krav. | **Aldri i appen.** |
| 11 | Wearables | **B.** Apple Health inn siden 22.06.2026 (skritt, søvn, HRV) [N, PR]. At Oura og Whoop går via Apple Health, er ikke bekreftet i pressemeldingen. | **B.** Kommer i v2 (APP-SPEC.md:132), ikke i MVP (APP-SPEC.md:116). FP 9.1 sier MVP (FP:566), så FP og APP spriker. | Valgt bort (tidspunkt) | Lite | **Ta inn senere.** Lukk motstriden. |
| 12 | Sirkulasjon og respirasjon | **B (rettet).** Respirasjonsfrekvens er dekket av Echo-2-klareringen [N, FDA]. Spectrum-2 er FDA-klarert. SFDI ved diabetes er fortsatt i forskning (MIND). | **B.** ABI, TBI, PWV og SpO₂ (MALEPROTOKOLL.md:100). | Valgt bort | Ingen CE-hyllevare for SFDI. | **Aldri i v1.** |
| 13 | Kroppssammensetning | **B/D.** Fett og visceralt fett fra eget bildeutstyr, «without X-ray» [N, PR 22.06.26]. «Uten kontraindikasjoner» er utledet [U]. | **B.** BIA tas ikke ved pacemaker/ICD eller graviditet (MALEPROTOKOLL.md:26). | Valgt bort | Se #7 | **Aldri som eget prosjekt.** |
| 14 | KI i kjeden | **D.** [P]. Stillinger innen ML er [N via aggregator]. | **B.** Kjøpt KI. Signalforslag i dashbordet. MDCG-vurderingen omtaler bare appen (APP-SPEC.md:305). | Valgt bort (rekkefølge) | ISO 13485, CE IIa i 2029 | **Ta inn senere.** Nå: ta med dashbordet i MDCG-vurderingen. |
| 15 | Premiumnivå «Signature» | **D/U.** Stillinger finnes: Concierge (Miami og US), Coordinator (US) og Lead EMEA. Sidene /gb/en/signature og /se/en/signature finnes, men kunne ikke leses (HTTP 429). Innhold og pris er ukjent. | **B.** Én totalpris, ingen Pluss-variant. | Valgt bort | – | **Aldri (i Norden).** |
| 16 | Eget primærhelsetilbud og sykehuspartnere | **B.** Atrium eies av Neko og er en del av svensk offentlig helsetjeneste. Neko dekker kostnaden ved henvisning dit (Nekos side). Partnere i NYC: Columbia, Mount Sinai, Schweiger og General Medicine. I Miami: UHealth, General Medicine og Schweiger [N]. | **B.** Ingen leverandør er valgt og ingen tilbud er mottatt (LEVERANDORER.md:3). **Rettet:** LEV har ingen RFQ-kategori for hudlegepanelet eller fjerningspartneren. For øyelege står det bare «formidle en partner» (LEVERANDORER.md:121). | Valgt bort (eie). Hull (avtaler). | Eget fastlegekontor er i strid med B §4. | **Aldri eie.** **Ta inn nå:** legg hudlegepanel og fjerningspartner inn i LEV, og signer før piloten. |
| 17 | Legetid | **D.** 20–30 min [N, tidligere kilder]. Miami-pressemeldingen sier bare «unrushed time», og en anmelder rapporterte 15 min [P]. | **B.** 20 + 2 min (FP:390). | Valgt bort | **Tillegg:** 30 min gir EBITDA 6,8 MNOK (MALEPROTOKOLL.md:247–258, FIN:669). Det gir ca. 44 mnd. og **bryter 36-månedersregelen**. | **Aldri som standard.** |
| 18 | Åpningstid | **B (supplert).** Covent Garden: man–tor 08:15–21:00 **og fre–lør 08:15–17:00** (Nekos side). Ca. 68,5 t i uka. | **B.** Ca. 69,5 t i uka (BESLUTNINGER.md:89). | Valgt bort (aml. § 10-11, R06:175) | – | **Aldri.** Krino har omtrent samme antall timer. |
| 19 | Skala | **B/D.** Mer enn 100 000 skannet, 75 % forhåndsbetaler, og New York Brookfield Place åpner i januar 2027 (PR 09.12.26). Series C $700m 15.07.26 (flere kilder). Venteliste 350 000+. «Profitable at clinic level» (Sifted). 11 klinikker: Manchester Mount Street er bare bekreftet via X og presse. 20–30 000 per klinikk er kapasitet, ikke volum. | **B.** 7 klinikker innen 2031 (BESLUTNINGER.md:180). | Valgt bort | – | **Aldri jage.** |
| 20 | Merkevare og sosialt bevis | **D.** [N/P], ikke sjekket på nytt. | **B.** Ingen kundehistorier (MALEPROTOKOLL.md:271, APP-SPEC.md:202). | Valgt bort | – | **Aldri.** |
| 21 (ny) | Årlig utfallsrapport | **B.** Data Story Year Three (14.09.2026) bygger på over 80 000 medlemmer. Den er observasjonell, uten kontrollgruppe og uten PPV. | **D.** Første rapport kommer nov. 2028 (KLINISK-STYRING.md:83–114). | Hull i tid | 0 MNOK før åpning | **Ta inn nå:** publiser indikatordefinisjoner og metode før åpning. Tallene kommer i 2028. |
| 22 (ny) | Nye sensorer under utvikling | **D [P].** Inflammasjon, eksem, «cell nourishment» og hjernehelse (Fitt Insider 23.06.26, gjengir Nekos pressemelding). | Nei | Valgt bort | – | **Aldri jage.** Følg med. |
| 23 (ny) | B2B under oppbygging | **D [N, stilling].** «B2B Sales Lead, UK» (juni 2026) skal «generate Neko's first employer deals» og har ansvar for gruppebooking. Ingen avtaler er kunngjort. | Krino Bedrift fra dag én (BESLUTNINGER.md:70) | Krinos fortrinn, men det krymper | – | Lås 5–10 B2B-avtaler raskt. Bruk ikke «Neko har ingen B2B». |

**Merknad til regnestykket:**
- Tallene 2,9 MNOK, 32,3 og 22,6 mnd. stemmer (FIN:312–313).
- 100 kr i 2027-kroner er ca. 115 kr på 2030-nivå (FIN:268, prisnivå 1,1447). Det gir ca. 1,53 MNOK/år og **ca. 38,4 mnd.** i stedet for 37,6. Konklusjonen står.
- Nekos tap i 2025 på 677 MSEK er usikkert. En sekundærkilde oppgir et driftsunderskudd på 536 MSEK, og det er uklart om tallene gjelder netto- eller driftsresultat.

---

## (b) Rettelser

1. **#7 og #12, Echo-2:** FDA-klareringen gjelder puls og respirasjonsfrekvens (K254240, 22.09.2026), ikke LVET. LVET er bare forskningsartikkelen. Respirasjonsfrekvens endres fra [P] til [N].
2. **#1:** At svarene kommer i samme besøk, står ikke i Miami-pressemeldingen (S1). Det bygger på Nekos egne sider (utdrag) og anmeldelser.
3. **#2:** Lista over de 33 analysene finnes (research/08-oppfolging-1.md:179–194). **Følgefeil i Krino-rapporten §15:** ASAT, ALP, bilirubin, albumin, kalsium og jern/transferrin står allerede i Krinos forslag. Det Neko har i tillegg [P], er bare ApoA1, cystatin C, urea, fosfat, magnesium, TIBC og Ret-He.
4. **#3:** EKG-huben er planlagt (FP:815, :876), men står ikke i B §8 (BESLUTNINGER.md:183). Telekardiologen er derfor en framskynding av noe som allerede er planlagt. Kostnaden ligger ikke i variabel kost.
5. **#6:** Tilbakebetalingen på 48 mnd. er uten service. Med service blir den ca. 55 mnd.
6. **#7:** 18–30 mnd. gjelder bare MDR-delen. Utviklingen tar i tillegg 18–24 mnd.
7. **#8:** FoU-budsjettet for 2028 er allerede brukt opp, og 2027 har ingen FoU-post. PPV-definisjonen finnes. HUNT-dialogen er ikke en valideringsstudie. n = 238 er ikke verifisert.
8. **#9:** B og MP forbyr bare tilleggstester i rommet. Salg ved utsjekk krever ikke endring i B. Det er en ny motstrid mellom FP:566 og APP:121. £249 finnes bare i sekundærkilder.
9. **#13:** «Uten kontraindikasjoner» merkes [U].
10. **#15:** Signature-sider og flere stillinger finnes. Produktet er fortsatt ukjent.
11. **#16:** «General Medicine» er partner i NYC og Miami. LEV mangler RFQ for hudlegepanel og fjerningspartner. Atrium er bekreftet.
12. **#17:** Legetiden hos Neko er usikker (15–30 min). 30 min hos Krino bryter 36-månedersregelen.
13. **#18:** Neko har også åpent fredag og lørdag. Samlet ukentlig åpningstid er omtrent lik.
14. **#19:** 11 klinikker er delvis bekreftet (Manchester Mount Street via X og presse). 20–30 000 er kapasitet, ikke volum.
15. **§3 «Neko har ingen B2B-kanal»:** Feil i sterk form. Neko har en B2B-stilling fra juni 2026, men ingen kunngjorte avtaler. Dette bekrefter FP:275 delvis: stillingen er utlyst, men ansettelsen er ikke bekreftet.
16. **§3 «ca. $100m per klinikk» (FP:272):** Tallet tilsvarer kapital hentet (ca. $1,03 mrd. / 11 ≈ $94m), ikke capex. Det skal ikke brukes som en capex-sammenligning.
17. **§3 «Publiserte kvalitetstall»:** Dette er planlagt fra 2028. Neko publiserer allerede årlig (Data Story). Fortrinnet er PPV og falske positive, ikke at vi publiserer i det hele tatt.
18. **§3 Spirometri:** Tas bare ved indikasjon (MALEPROTOKOLL.md:27). Det strider mot B §2.
19. **§3 Fjerning av føflekk hos partner:** Ikke unikt i USA, der Neko har Schweiger som partner. Det som er unikt, er fritt valg mellom offentlig og betalt vei, med fastpris.
20. **Regnestykket:** 100 kr gir 38,4 mnd. på 2030-nivå. Fürst på 6,7 MNOK er i 2027-kroner.
21. **Nekos tap i 2025:** 677 MSEK merkes som usikkert (en annen kilde sier 536 MSEK i driftsunderskudd).
22. **#11:** Oura og Whoop via Apple Health er ikke bekreftet i pressemeldingen.

---

## (c) Nye punkter

- **#21 Årlig utfallsrapport (Data Story)** [N]. Neko publiserer allerede. Krino starter i 2028.
- **#22 Nye sensorer** for inflammasjon, eksem og hjernehelse [P], annonsert juni 2026.
- **#23 Neko bygger B2B** [N, stilling, juni 2026]. Krinos fortrinn krymper.
- **Oppfølging i appen og «Action Plan»** [N, App Store]. Krino har meldinger i MVP, men video først i v1.1 (APP-SPEC.md:116). B lover video eller telefon fra dag én (BESLUTNINGER.md:48), så telefon må dekke dette fram til v1.1. Ingen egen rad, men det må stemme i kommunikasjonen.
- **Ingen tegn til at Neko planlegger Norge.** Søk fant bare Sverige, UK, USA og Tyskland under forberedelse.

---

## (d) Topp 5 etter sjekken

1. **Blodsvar samme dag (#1).** Bekreftet. Tettes ikke før Oslo, men kommuniseres presist.
2. **Intern spesialistvei med kardiolog på EKG (#3, med #4 som kontekst).** Bekreftet. Billig å framskynde via den planlagte EKG-huben.
3. **Salg av neste skann ved utsjekk (#9).** 75 % er bekreftet [N]. Krever ingen endring i B, men motstriden mellom FP og APP må lukkes.
4. **Validering og utfallsdata (#8 og #21).** Bekreftet. Forhåndsregistrering før piloten, finansiert av HK og ikke av FoU.
5. **Signerte partneravtaler (#16).** Krinos egen risiko. LEV mangler i dag RFQ for hudlegepanel og fjerningspartner.

Nr. 6 er egen FDA-klarert maskinvare (#7), som investorer vil spørre om.

**Før åpningen 1.11.2027** (fra den opprinnelige lista, med tillegg):
- Telekardiolog eller tidlig EKG-hub, med lukket motstrid mellom B §8 og FP 13.
- Bursdagstimen ved utsjekk, med lukket motstrid mellom FP 9.1 og APP 3.2.
- Registrert protokoll.
- Hudlegepanel og fjerningspartner lagt inn i LEV, og signerte avtaler.
- Låst og publisert panelliste.
- Avklart motstrid om wearables.
- MDCG-vurdering av dashbordet.
- Publiserte indikatordefinisjoner.

---

## (e) Det Krino gjør som Neko ikke gjør, etter sjekken

- **Netthinnefoto tolket av øyelege.** Bekreftet for Krino (MALEPROTOKOLL.md:28). At Neko ikke har det, er [P].
- **Spirometri.** Delvis, fordi den bare tas ved indikasjon (MALEPROTOKOLL.md:27).
- **TSH/FT4, D, B12 og folat i panelet.** Bekreftet for Krino (BESLUTNINGER.md:46). At Neko ikke har dem, er [P] og varierer mellom markeder.
- **TBI.** Bekreftet (MALEPROTOKOLL.md:100). Ikke nevnt for Neko.
- **NORRISK 2 forklart av legen, ingen score i appen.** Bekreftet (APP-SPEC.md:310).
- **Fastlegebrev som standard med reservasjonsrett.** Bekreftet (BESLUTNINGER.md:48, :257). Neko sender henvisningsbrev bare med samtykke [P].
- **Definert 12-måneders oppfølging i prisen.** Bekreftet (BESLUTNINGER.md:48). Neko har «certain follow-ups» gratis, men oppfølgingen deres er mer omfattende enn antatt: intern kardiolog, hudlege og ekko. Fortrinnet er at omfanget er **definert**, ikke at Neko mangler oppfølging.
- **PPV, falske positive og fastlegebelastning publisert.** Planlagt fra 2028 (KLINISK-STYRING.md:83–114). Neko publiserer bare observasjonelle data.
- **Bedriftsprodukt fra dag én.** Bekreftet, men Neko bygger B2B (rettet).
- **Forsikringspilot.** Planlagt. Neko har ingen forsikringsavtaler og sier at forsikring «may» komme.
- **Medlemskap med fornyelse, Sammen og gavekort.** Bekreftet for Krino. For Neko er dette ikke funnet, utover Signature-medlemmer [U].
- **Eksport (PDF/FHIR), innsynslogg, BankID og data i EØS.** Bekreftet (APP-SPEC.md:112). At Neko ikke har eksport, er [P].
- **Aldersgrense på 30 år, indikasjon per test, og at legen ringer før «bør undersøkes» vises i appen.** Bekreftet (BESLUTNINGER.md:37, MALEPROTOKOLL.md:268). Nekos aldersgrense er ikke sjekket.
- **Fjerning av føflekk med fritt valg mellom offentlig og betalt vei.** Delvis. Ikke unikt i USA.
- **Pop-up-format.** Bekreftet (KONSEPTBOK §12).
- **Capex 25,15 MNOK per Oslo-klinikk.** Bekreftet (FIN:312). Sammenligningen med «$100m per klinikk» skal ikke brukes, fordi det er kapital hentet og ikke capex.

---

**Kilder:**
- FDA 510(k): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254240 , ...ID=K253911 , ...ID=K254129
- PR Newswire Miami (09.12.2026): https://www.prnewswire.com/news-releases/neko-health-opens-in-the-miami-area-bringing-the-most-valuable-hour-in-healthcare-to-south-florida-302961366.html
- Series C: https://tech.eu/2026/07/15/neko-health-raises-700m-as-demand-grows-for-preventive-health-scans/ , https://www.axios.com/pro/health-tech-deals/2026/07/15/neko-health-raises-700m-series-c
- Sifted: https://sifted.eu/articles/neko-health-raises-700m-interview
- Nekos pressemelding 22.06.2026: https://www.nekohealth.com/us/en/press/neko-health-announces-advancements-to-its-health-scan-experience-fueling-the-future-of-proactive
- Nye sensorer: https://insider.fitt.co/neko-health-upgrades-scan-clinics/
- Sci Rep (EMJ-omtale): https://www.emjreviews.com/cardiology/news/contactless-flow-time-measurement-enables-automated-cardiac-screening/
- MIND: https://clinicaltrials.gov/study/NCT06989190
- WaPo-gjengivelse: https://internewscast.com/news/us/i-tried-a-499-full-body-health-scan-was-it-worth-it/
- Covent Garden: https://www.nekohealth.com/gb/en/locations/london/covent-garden
- Oppfølging, utdrag: https://www.nekohealth.com/us/en/health-scan , https://www.nekohealth.com/se/en/health-scan
- £249: https://www.getthegloss.com/health/neko-health-review/ , https://oxsci.org/neko-health-and-the-future-of-preventative-healthcare/
- B2B: https://jobs.generalcatalyst.com/companies/neko-health/jobs/84432327-b2b-sales-lead-uk
- Signature: https://jobs.generalcatalyst.com/companies/neko-health/jobs/88787914-signature-coordinator-us
- Atrium: https://nekohealth.com/se/en/about , https://lakartidningen.se/nyheter/neko-de-flesta-upplever-att-det-finns-valdigt-lite-tid-i-primarvarden/
- Data Story Year Three: https://www.nekohealth.com/gb/en/press/neko-data-story-year-three
