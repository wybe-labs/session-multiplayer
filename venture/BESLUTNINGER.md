# Krino – founder-beslutninger v1.0

*Dato: 12.12.2026. Forfatter: founder & CEO. Dette dokumentet er styrende for alle andre leveranser (finansmodell, forretningsplan, nettside, app, brandbook, klinikkonsept, pitch). Der research-notatene (`research/01–12`) spriker, gjelder tallene her. Grunnlaget for hvert valg står i notatene; de viktigste korreksjonene kommer fra `research/08-oppfolging-1.md` og `research/09-oppfolging-2.md`.*

---

## 0. Kort fortalt

**Krino** er en legeledet kroppsmåling: en time der vi kartlegger hud, hjerte, blodårer, kropp, øyne og blod. Samme dag går en lege gjennom svarene med deg, og du får maks tre ting å følge opp og ett hovedråd for året. Første klinikk åpner i **Oslo (Majorstuen/Homansbyen) 1. november 2027**. Planen er åtte faste klinikker i fem land innen utgangen av 2031. Slagordet er **«Mer signal. Mindre støy.»**

Vi kopierer formatet til Neko Health: én time, én pris, lege samme dag og en app. Vi vinner på det Neko får kritikk for:

1. **Vi tar selv ansvar for funnene våre.** Oppfølging i 12 måneder er inkludert, med egen lege og hudlege. Fastlegen får et ryddig brev, men ingen jobb.
2. **Vi er ærlige om usikkerhet.** Vi publiserer andelen henvisninger og falske positive hvert år, og vi måler bare det som kan endre en beslutning.
3. **Vi er nordisk-medisinske.** Vi bruker NORRISK 2 (ikke amerikanske risikomodeller), et nordisk blodpanel, BankID, data i EØS og Helsenett-integrasjon.
4. **Bedriftskanalen.** Neko har ingen B2B-avtaler. Vi bygger Krino Bedrift fra dag én.

---

## 1. Selskap og struktur

| Selskap | Rolle | Stiftes |
|---|---|---|
| **Krino Group AS** | Toppholding. Investorer og opsjonsprogram (skatteloven § 5-14). Fritaksmetoden gjelder for datterselskapene | Des. 2026 |
| **Krino Tech AS** | Eier IP, merkevare, app og dataplattform, og skal få kvalitetssystem etter ISO 13485 fra 2027. Blir senere MDR-produsent av egen KI-modul (mål: klasse IIa i 2029). Lisensierer plattformen til driftsselskapene | Des. 2026, før IP har verdi |
| **Krino Helse AS** | Driftsselskap for klinikkene i Norge. Behandlingsansvarlig for journal og data, og arbeidsgiver for klinisk personell. Melder seg til NPE, er medlem av Norsk helsenett og har medisinsk direktør | Jan. 2027 |
| Krino Danmark ApS, Krino Suomi Oy, Krino Ireland Ltd … | Ett driftsselskap per land, som er behandlingsansvarlig i sitt land | Når et land får grønt lys |

- **Varemerke:** KRINO søkes hos Patentstyret i klasse 44, 9, 42 og 10 i januar 2027. Innen seks måneder følger en Madrid-søknad for EU, UK og CH. Formell klarering hos varemerkefullmektig gjøres **før** noe trykkes. **Lenge** er reservenavnet og registreres defensivt.
- **Domener (registreres nå):** krino.no, krino.health, krinohelse.no, krino.clinic, krino.fi, krino.is og lenge.no. Krino.com forsøkes kjøpt via megler.
- **I år 1 er det ingen egen diagnostisk programvare.** All diagnostikk i Oslo skjer med tredjeparts CE-merket utstyr og KI. Krino-appen viser og forklarer bare det legen har godkjent. Den regnes derfor ikke som medisinsk utstyr, men vi gjør en vurdering etter MDCG 2019-11.

---

## 2. Produktet: Krino Kroppsmåling

**Kunden opplever ca. 70 minutter:** ca. 45 minutter med målinger og 20 minutter med lege i Signalrommet. Vi tar ikke imot kunder under 30 år, og vi bruker ikke ioniserende stråling, ultralyd eller genetikk i versjon 1.

| Modul | Hva vi måler | Utstyr (CE) | Hvorfor |
|---|---|---|---|
| **Hud** | Helkroppsfoto med automatisk føflekkart, digital dermatoskopi av flaggede lesjoner og endring fra år til år | FotoFinder ATBM master, Medicam 1000s og Moleanalyzer pro (KI, MDR IIa) | Norge har en av verdens høyeste forekomster av føflekkreft: 3 097 nye invasive tilfeller i 2025 (Kreftregisteret) |
| **Hjerte og kar** | 12-avlednings EKG, blodtrykk i fire lemmer, ankel-arm-indeks (ABI), pulsbølgehastighet (karstivhet), TBI, puls og SpO₂ | Welch Allyn ELI 280 og MESI mTABLET (ABI/PWV/TBI) | Rundt en tredjedel av voksne har høyt blodtrykk, og bare en tredjedel av dem er godt regulert |
| **Kropp** | Kroppssammensetning (fett- og muskelmasse, estimert visceralt fett), høyde, vekt, midjemål, gripestyrke og spirometri | seca mBCA Pro, seca 285, Jamar og Vitalograph Micro | Muskelstyrke og visceralt fett er sterke risikomarkører |
| **Øye** | Netthinnefoto (tolkes av øyelege-partner) og øyetrykk | Optomed Aurora IQ og iCare IC200 | Netthinnen viser små blodkar, og trykket gir tidlig signal om grønn stær |
| **Blod (hurtig)** | HbA1c og lipidprofil med svar i samtalen | Abbott Afinion 2 (×2), Noklus-kvalitetssikret | Gir svar samme dag uten eget laboratorium (FOR-2000-12-01-1276) |
| **Blod (panel)** | Ca. 33 analyser: lipider med ApoB og Lp(a), HbA1c, glukose, nyre (kreatinin/eGFR), lever (ALAT, GGT), jern (ferritin), TSH/FT4, vitamin D, B12, folat, CRP og full blodstatus. Svar i appen innen 48 timer | Fürst Medisinsk Laboratorium (oppdragsanalyser til full pris, ingen Helfo-refusjon) | Bare analyser med handlingskonsekvens. PSA tas bare etter samtale. Ingen tumormarkører |
| **Lege** | 20 minutter i Signalrommet: Måleringen, maks tre signaler, ett hovedråd og NORRISK 2. Legen sier også hva målingene ikke kan si | Spesialist eller erfaren allmennlege | Vi er en helseundersøkelse med legesamtale, ikke screening |
| **Inkludert i 12 måneder** | Hudlegevurdering av flaggede føflekker, ny kontroll av endrede lesjoner, legesamtale på telefon eller video ved avvik, og fastlegebrev via Norsk helsenett med samtykke | Eksterne hudleger (ca. 350 kr per sak, svar innen 48 t) | Vi rydder opp etter våre egne funn |

**Kvalitetsløfter som skal måles og publiseres:**
- andel henvist til spesialist
- positiv prediktiv verdi
- andel som får «alt stille»
- belastning på fastlegen per 1 000 målinger
- NPS

**Klinisk styring:** Medisinsk direktør eier protokollene, terskelverdiene og henvisningsrutinene, som følger nasjonale retningslinjer. Austad-vedtaket fra Statens helsetilsyn (24.09.2026) er kravspesifikasjonen vår. Hver måling skal tåle helsepersonelloven §§ 4, 6, 10 og 13.

---

## 3. Pris (alle helsetjenester er mva-unntatt etter mval. § 3-2, så prisene er sluttpriser)

| Produkt | Pris | Merknad |
|---|---|---|
| **Krino Kroppsmåling** | **4 490 kr** | Én totalpris med alt i tabellen over, inkludert oppfølging i 12 måneder. Vi selger ingen tilleggstester i rommet |
| **Krino Medlem** | **3 790 kr/år** | Ny måling hvert år, med Bursdagstimen. Fornyes bare med uttrykkelig samtykke |
| **Grunnleggerpris** | **3 690 kr** | For de 2 000 første, med fast sluttdato 31.01.2028 |
| **Pilot** | 2 490 kr | 400 inviterte fra ventelisten i oktober 2027. Brukes til tidsstudie og kalibrering |
| **Krino Sammen** | 8 290 kr for to | To personer samme dag |
| **Krino Bedrift** | 3 890 / 3 590 / 3 290 kr per ansatt | For 10–49, 50–249 og 250+ ansatte. Brukes helst på hverdager kl. 07.30–11. Arbeidsgiver får aldri individdata, bare anonymisert aggregat ved 20 eller flere |
| **Forsikringspartner** | 3 590 kr | Mål: pilot med Oona Health (If) på 500 målinger i 2028 |
| Krino Hud (ekstra kontroll) | 1 290 kr | Bare etter legens anbefaling, og når kontrollen ikke allerede er inkludert |
| Hudlegetime / fjerning av føflekk med histologi | 1 490 / 1 690 kr | Bare når legen anbefaler det |
| Gavekort | 4 490 kr | Fullpris. Ingen Black Friday og ingen «gratis test» |

- **Snittpris i modellen:** ca. 4 040 kr per måling, pluss 200 kr i følgetjenester fra år 2.
- **Prisport:** En betalingsvilje-studie (n ≈ 1 000) og en A/B-test av depositum på ventelisten gjennomføres før prisen låses 1.6.2027. Hvis konverteringen på 4 490 kr er under 80 % av konverteringen på 3 990 kr, går vi tilbake til 3 990 kr og strammer inn driften. Neste prissteg testes mot 4 990 kr i 2029.

---

## 4. Drift og kapasitet (styrende for finansmodellen)

| Driver | Beslutning |
|---|---|
| Rom | 4 målesuiter med hver sin garderobe, en felles målestasjon (kropp og øye), 2 prøvetakingsplasser, 3 Signalrom (konsultasjon) og 1 fleksrom. Lokalet er forberedt for suite nr. 5 i 2029 |
| Slot | **45 min per suite**: 5 min omkledning, 30 min målinger (sykepleier), 5 min påkledning og rengjøring, 5 min buffer. Kropp, øye og blodprøve tas parallelt på felles stasjon (bioingeniør eller helsesekretær, ca. 15 min). Legen bruker 20 min samtale og 5 min forberedelse og godkjenning, totalt **25 legeminutter** |
| Åpningstid | Man–fre 07.30–20.00 og lør 09.00–16.00, søndag stengt (aml. §§ 10-10 og 10-11) |
| Teoretisk kapasitet | ≈ **16 100 målinger/år** (4 suiter, 45-min slots, 49,5 uker) |
| Opptrapping | 45 % / 75 % / 85 % av teoretisk i driftsår 1 / 2 / 3+. Juli har sesongfaktor 0,7 |
| Gjenkjøp | 45 % av førstegangskundene og 80 % av medlemmene kommer tilbake etter 12 måneder (vi bruker ikke Nekos PR-tall på 75 %) |
| Kundemiks (nye) | 62 % privat liste/grunnlegger, 15 % Sammen, 15 % Bedrift (2027–28: 8 %), 8 % forsikring |
| Variabel kost | **1 350 kr per måling**: lab 550, POC 250 (inkl. mva), forbruk/KI/sky 311, betaling 50 (Adyen), hudlege 88, inkludert oppfølging 100 |
| Bemanning (Oslo, moden drift) | Ca. 19 FTE i klinikken: 8 sykepleiere, 3,6 leger (deltid og bistillinger), 3,6 verter, 2,5 bioingeniører/helsesekretærer og 1 klinikksjef. Minimumsbemanning ved åpning er 14,5 FTE. Bemanningen skaleres med bookingene |
| Lønn (2027) | Lege 1,35 MNOK, medisinsk direktør 1,75 MNOK + opsjoner, sykepleier og bioingeniør 720 k, vert 520 k og klinikksjef 900 k. Sosiale kostnader og pensjon gir en faktor på 1,28 (5 % OTP + 10 % over 7,1G), og lønnsveksten er 4 % per år |
| Leger | Ingen fastleger trekkes ut av ordningen. Vi bruker deltid og bistillinger, og vikarbyrå bare ved fravær (aml. § 14-12) |

---

## 5. Lokaler, oppussing og utstyr

| Tema | Beslutning |
|---|---|
| **Lokale, 1. valg** | **Oscars gate 20 (Homansbyen/Majorstuen), ca. 567 m²** i et helsehus med parkering. Bygget har allerede godkjent bruk som legekontor, så vi slipper trolig bruksendring. Det er raskeste vei til åpning og gir plass til suite nr. 5 |
| Reserve | Hegdehaugsveien 31 (413 m², godkjent legekontor, klar 2. kvartal 2027). Bogstadveien 54 bare hvis PBE i forhåndskonferanse bekrefter at det ikke trengs dispensasjon |
| Leie | Mål 3 800 kr/m² + felleskost 525 kr/m², som gir **ca. 2,45 MNOK/år** pluss ca. 7,5 % mva-effekt. 7 år fast med 5 års opsjon, 100 % KPI, 5 måneder leiefritt, TI ≥ 2 000 kr/m² og bankgaranti for 6 måneder |
| Signering | **15.02.2027**, med forbehold om godkjent bruk eller tiltak og TI |
| **Oppussing** | **16,5 MNOK inkl. mva netto etter TI** (styringsramme 13,9 MNOK eks. mva). Totalentreprise etter NS 8407 med målpris. Minikonkurranse mellom tre arkitektkontorer i Oslo, 40 000 kr i honorar per skisse. Leveransen er en skalerbar **konseptbok** («klinikk i boks»). Vi bruker ikke Note Design Studio |
| Teknisk krav | R′w ≥ 52 dB mellom Signalrommene og lyddører på 40 dB. Ra ≥ 95 og 4000 K i målesuitene. Lokal kjøling, UPS og servant i alle kliniske rom. Ett UU-WC og to WC |
| **Utstyr** | Standardoppsett for 4 suiter: **7,4 MNOK inkl. mva**. Utstyret i målesuitene kjøpes med lån og egenkapital. IT og felles utstyr leases (60 mnd.), fordi leasing gir mer ikke-fradragsberettiget mva |
| App og plattform | Utvikles internt av HK-teamet (React Native + Azure Norway East/West), og 1,25 MNOK inkl. mva kjøpes eksternt. EPJ er WebMed (API er et krav, med anbud). Betaling går via Adyen (kort, Vipps og terminal) |
| Egen skannekapsel | Bygges ikke før vi har minst 3 klinikker. Fra 2028 settes 1–2 MNOK per år av til FoU på termografi og radar. En VECTRA WB360 er en opsjon i 2029 hvis den løfter konverteringen med mer enn 10 % |

---

## 6. Organisasjon

| Rolle | Start |
|---|---|
| Founder & CEO | Nå |
| **Medisinsk direktør** (spesialist i allmennmedisin, gjerne med doktorgrad) | Signeres des. 2026–jan. 2027, starter senest mai 2027 |
| CTO + 3 utviklere + designer | Jan.–mars 2027 |
| Markedssjef | Mars 2027 |
| Klinikksjef | Juni 2027 |
| Ledende sykepleier | Aug. 2027 |
| Klinisk stab (sykepleiere, verter, bioingeniører, leger) | 15.09.2027 |
| B2B-selger | Mars 2028 |
| Kvalitet og regulatorisk (0,5 FTE) | 2028 |
| CFO/COO | 2029 |
| Country manager Danmark | 2029 |

**År 1 (2028):** ca. 22,5 FTE, hvorav 14,5 i klinikken og 8 på hovedkontoret. **År 3:** ca. 37 FTE.

---

## 7. Tidslinje til åpning (P50 1.11.2027, P90 feb. 2028, kapital dimensjonert til P90)

| Når | Hva |
|---|---|
| Des. 2026 | Stifte Krino Group AS og Krino Tech AS. Registrere domener. Signere medisinsk direktør. Bro-finansiering 10 MNOK (konvertibel) |
| 15.01.2027 | Ventelisten åpner (krino.no), med vervemekanikk. Budsjett 2,8 MNOK for forhåndslansering og lansering i 2027 |
| Jan. 2027 | Stifte Krino Helse AS. Søke varemerke. Avklaringsbrev til Helsedirektoratet om laboratorium. Anbud på utstyr og EPJ |
| Feb. 2027 | Signere leie (15.02). **Seed tranche 1: 45 MNOK.** Be om bindende forhåndsuttalelse om mva og om skatt for B2B (BFU) |
| Mars–apr. 2027 | Arkitektkonkurranse og konseptbok. Byggesak/tiltak. Starte appen. Betalingsvilje-studie |
| Mai 2027 | **Seed tranche 2: 30 MNOK** (utløses av tillatelse og 10 000 på ventelisten). Byggestart med betalt sommerarbeid |
| 01.06.2027 | Prisen låses |
| Sep. 2027 | Installere og teste utstyr. NPE, Helsenett-medlemskap, DPIA, Normen, pen-test og opplæring |
| Okt. 2027 | Pilot med 400 målinger à 2 490 kr. Tidsstudien validerer 45-minutters slot |
| **01.11.2027** | **Åpning, Krino Majorstuen** |

---

## 8. Europa – utrullingsplan med go/no-go-porter

**Prinsipp:**
- Neko-tette markeder (Stockholm, London, Tyskland) venter til 2030 eller senere. Nederland venter på grunn av WBO, og Tyskland på grunn av GOÄ.
- Vi går dit Neko har skapt etterspørsel men ikke har klinikk.
- Hver ny by må passere sin port, og vi styrer på tilbakebetaling per klinikk (≤ 36 mnd.) og capex.

| År | Klinikk | Format | Capex inkl. mva | Port (må være oppfylt) |
|---|---|---|---|---|
| **2027 Q4** | **Oslo Majorstuen** | Flaggskip, 4→5 suiter | 25,1 MNOK + garanti | – |
| 2028 H2 | Bergen og Stavanger | Pop-up, 3 mnd. hver, 2 suiter, gjenbrukbart sett | 5 | Oslo ≥ 60 % utnyttelse i 3 mnd. |
| 2029 Q2 | Oslo Vika/Aker Brygge (B2B-tung) | Standard, 4 suiter | 21 | Oslo klinikk-EBITDA positiv i 2 kvartaler, ≥ 10 B2B-avtaler |
| 2029 Q4 | Bergen (fast) | Standard | 21 | Pop-up ≥ 70 % belegg og ventelisteforhold ≥ 3:1 |
| 2030 Q2 | **København** | Flaggskip DK | 30 | Bindende momsafgørelse. Basecase er 25 % moms, og prisen settes etter det |
| 2030 Q4 | Helsinki | Standard | 22 | Lisens fra LVV/Valvira. Pilotavtale med forsikringsselskap |
| 2031 Q1 | Trondheim | Standard | 21 | Pop-up-data |
| 2031 Q3 | Dublin (engelsk test) | Standard | 24 | Ingen Neko-klinikk annonsert der, eller bedre B2B-avtaler enn Neko |

- **Innen 2031:** 8 faste klinikker i 4 land og 1 pop-up-krets. Stavanger blir fast klinikk i 2032.
- **Tyskland, Zürich, Stockholm og London** vurderes på nytt i 2030 med Neko-data.
- **Ett system for hele Europa:** én konseptbok, én CE-merket utstyrsliste, standard driftsprosedyrer, Krino Academy for opplæring, sentral hudlege-hub i Oslo som ren telemedisin (C-115/24), flerspråklig app (nb/en fra dag én, da/fi/sv klargjort) og EHDS-klar dataeksport.

---

## 9. Kapital

| Runde | Når | Beløp | Grunnlag |
|---|---|---|---|
| Bro (konvertibel) | Des. 2026–jan. 2027 | 10 MNOK | Founder, engler og nordiske helseengler |
| **Seed** | Feb. og mai 2027 | **75 MNOK** (45 + 30) | Leie, tillatelse, medisinsk direktør, venteliste |
| Ikke-utvannende | 2027 | Ca. 7 MNOK | Oppstartslån fra Innovasjon Norge (2 MNOK), SkatteFUNN for risikomotor (0,3–0,6 MNOK/år) og leasing (5,2 MNOK netto) |
| **Series A** | Des. 2028 | **€25 m (≈ 270 MNOK)** | 9–12 måneder med Oslo-data: utnyttelse ≥ 65 %, NPS ≥ 70, gjenkjøp/forhåndsbetaling ≥ 50 %, CAC ≤ 800 kr, ≥ 10 B2B-avtaler, klinikk-EBITDA positiv |
| **Series B** | 2030 Q2 | **€60 m (≈ 650 MNOK)** | 3 klinikker i drift med positiv klinikk-EBITDA, København signert |
| Gjeld | 2029– | Venturelån og leasing ≈ 90 MNOK | Kontantstrømsbasert |

- **Investorer vi foretrekker:** Northzone, Kinnevik, EQT Ventures, Creandum, Alliance Venture, Investinor/Aleap og nordiske helseengler.
- **Investorer vi unngår:** Nekos investorer (Lakestar, General Catalyst, Atomico, Lightspeed, O.G. Venture Partners) og Prima Materia.

---

## 10. Merkevare (låst – se `brand/brandplattform.md`)

| Element | Beslutning |
|---|---|
| Navn og slagord | **Krino** – «Mer signal. Mindre støy.» / *More signal. Less noise.* |
| Kategori | **Kroppsmåling**. Vi sier aldri «skanning», «screening», «biohacking» eller «superhelse» |
| Farger | Polarnatt #0E1A24, Isbre #F4F6F5, Krino Signal #19B3A1 (kun grafisk), Signal dyp #0A7A6E (tekst og knapper), Grafitt #56626C, Hårlinje #D7DDE0, Sand #E9E1D8 og Rav #8A5E17 (status «følg med»). **Ingen rødfarge** |
| Typografi | Instrument Sans (overskrifter, brødtekst og UI), IBM Plex Mono (måleverdier) og Newsreader (redaksjonell aksent). Alle fonter selvhostes |
| Logo | **Måleringen**: 60 radielle målestreker og én signalstrek klokka 12, med ordmerket «krino» i små bokstaver |
| Signaturopplevelse | **Signalrommet**, Nullpunktkortet, Fastlegebrevet og Bursdagstimen |
| Markedsføring | Helsepersonelloven § 13 gjelder: forsvarlig, nøktern og saklig. Medisinsk direktør godkjenner all ekstern tekst. Vi bruker ingen kundehistorier om «funnet i tide», ingen fryktbudskap og ingen nedtellinger |

---

## 11. De viktigste risikoene og hvordan vi møter dem

| Risiko | Tiltak |
|---|---|
| Tilsynet vurderer tjenesten som uforsvarlig, slik det skjedde i Austad-saken | Protokoll godkjent av medisinsk direktør, maks tre signaler, oppfølgingen inkludert, ingen tester uten handlingskonsekvens, og ekstern faglig revisjon før åpning |
| Betalingsviljen for 4 490 kr er for lav | Prisporten 1.6.2027, med fallback til 3 990 kr og strammere drift |
| Fürst er eneste private laboratorieleverandør | Fastprisavtale med mål ≤ 650 kr for panelet, sykehuslaboratorium som reserve og kort kontrakt |
| Legerekruttering | Fleksible deltidsstillinger og bistillinger, forskningssamarbeid og opsjoner til nøkkelpersoner |
| Neko kommer til Oslo | Vi skal være først, med B2B-kontrakter, forsikringspartner og lokal tillit. Prisen vår inkluderer oppfølging som Neko ikke har i Norge |
| Forsinket åpning (P90 feb. 2028) | Lokale med godkjent legekontor, betalt sommerarbeid og kapital dimensjonert til P90 |
| Mva-reglene endres | Bindende forhåndsuttalelse. Basecase er fullt unntak uten fradrag |
| En klinikk bærer ikke hovedkontoret | Det er forventet: HK bæres av 3–4 modne klinikker, og derfor er utrullingsplanen og kapitalen dimensjonert slik |
