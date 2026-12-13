# Krino – founder-beslutninger v1.3

*Dato: 13.12.2026 (v1.1 og v1.2 12.12.2026 etter første og andre kjøring av finansmodellen og revisjonen av den; v1.3 13.12.2026 etter konsistenskontrollen av v1.2, med punkt 35–40 etter kontrollen av v1.3; se §12). Forfatter: founder & CEO. Dette dokumentet er styrende for alle andre leveranser (finansmodell, forretningsplan, nettside, app, brandbook, klinikkonsept, pitch). Der research-notatene (`research/01–12`) spriker, gjelder tallene her. Grunnlaget for hvert valg står i notatene; de viktigste korreksjonene kommer fra `research/08-oppfolging-1.md` og `research/09-oppfolging-2.md`.*

---

## 0. Kort fortalt

**Krino** er en legeledet kroppsmåling: en time der vi kartlegger hud, hjerte, blodårer, kropp, øyne og blod. Samme dag går en lege gjennom svarene med deg, og du får maks tre ting å følge opp og ett hovedråd for året. Første klinikk åpner i **Oslo (Majorstuen/Homansbyen) 1. november 2027**. Planen er sju faste klinikker og en pop-up-krets i tre land (Norge, Danmark og Finland) innen utgangen av 2031. Neste bølge (Dublin, Stockholm og Zürich eller Hamburg) vurderes fra 2032. Slagordet er **«Mer signal. Mindre støy.»**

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
| Krino Danmark ApS, Krino Suomi Oy … | Ett driftsselskap per land, som er behandlingsansvarlig i sitt land | Når et land får grønt lys |

- **Varemerke:** KRINO søkes hos Patentstyret i klasse 44, 9, 42, 10 og 35 i januar 2027 (klasse 35 dekker medlemsprogrammet og administrasjonen av Krino Bedrift). Navnene «Krino Group» og «Krino Tech» søkes opp i Brønnøysundregistrene før stiftelsen. Innen seks måneder følger en Madrid-søknad for EU, UK og CH. Formell klarering hos varemerkefullmektig gjøres **før** noe trykkes. **Lenge** er reservenavnet og registreres defensivt.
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
| **Inkludert i 12 måneder** | Hudlegevurdering av flaggede føflekker, ny kontroll av endrede lesjoner, legesamtale på telefon eller video ved avvik, og fastlegebrev (epikrise) via Norsk helsenett. Brevet sendes som standard, og kunden kan reservere seg (hpl. §§ 26 og 29) | Eksterne hudleger (ca. 350 kr per sak, svar innen 48 t) | Vi rydder opp etter våre egne funn |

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
| **Grunnleggerpris** | **3 690 kr** | For de 2 000 første private kundene, og bare til 31.01.2028 – det som inntreffer først. Base venter ca. 800 private kunder innen datoen, så det er datoen som i praksis avslutter tilbudet. Målingen må være gjennomført innen 31.01.2028. En kunde som har betalt før fristen, men ikke får time før den fordi vi er fullbooket, beholder prisen til første ledige time. Forsinket åpning: sluttdatoen kommuniseres først i uke 35 (2027). Kommer forsinkelsen før det, flytter styret sluttdatoen like mye som åpningen. Kommer den etter, regnes den som fullbooket |
| **Pilot** | 2 490 kr | 400 inviterte fra ventelisten i oktober 2027. Brukes til tidsstudie og kalibrering |
| **Krino Sammen** | 8 290 kr for to | To personer samme dag |
| **Krino Bedrift** | 3 890 / 3 590 / 3 290 kr per ansatt | For 10–49, 50–249 og 250+ ansatte. Brukes helst på hverdager kl. 07.30–11. Arbeidsgiver får aldri individdata, bare anonymisert aggregat ved 20 eller flere |
| **Forsikringspartner** | 3 590 kr | Mål: pilot med Oona Health (If) på 500 målinger i 2028 |
| Krino Hud (ekstra kontroll) | 1 290 kr | Bare etter legens anbefaling, og når kontrollen ikke allerede er inkludert |
| Hudlegetime / fjerning av føflekk med histologi | 1 490 / 1 690 kr | Bare når legen anbefaler det |
| Gavekort | 4 490 kr | Fullpris. Ingen Black Friday og ingen «gratis test». Gavekortet gjelder én Kroppsmåling uansett senere prisendring, også etter prissteget, og er gyldig i 3 år fra kjøpet |
| **Ordinær pris fra 1.1.2029** | **4 990 kr** | Prissteg for nye kjøp. Alle segmentpriser over følger listeprisen (+11,1 %). Deretter KPI (3 %) fra 2030. Gjelder i Base; utløses bare hvis porten under er nådd |

- **Snittpris i modellen:** ca. 4 040 kr per måling i 2028, pluss 200 kr i følgetjenester fra år 2. Realisert snittpris etter prissteget står i finansmodellen.
- **Prisport:** En betalingsvilje-studie (n ≈ 1 000) og en A/B-test av depositum på ventelisten gjennomføres før prisen låses 1.6.2027. Testen har tre armer: 3 990 / 4 490 / 4 990 kr. Hvis konverteringen på 4 490 kr er under 80 % av konverteringen på 3 990 kr, går vi tilbake til 3 990 kr og strammer inn driften.
- **Prissteget 2029 (Base):** Listeprisen løftes til 4 990 kr 1.1.2029 når etterspørselen er større enn kapasiteten. Porten måles i november 2028: konverteringen i 4 990-armen i 2027-testen var ≥ 85 % av 4 490-armen, Oslo har ≥ 60 % utnyttelse i oktober–november 2028, og NPS er ≥ 70. Medlemmer som allerede har betalt, beholder sin pris til fornyelse. Uten prissteget faller moden Oslo-EBITDA til omtrent halvparten (4,7 mot 9,35 MNOK med 4 suiter i finansmodell v1.3, se §12), og utrullingen etter København settes da på vent.

---

## 4. Drift og kapasitet (styrende for finansmodellen)

| Driver | Beslutning |
|---|---|
| Rom | 4 målesuiter med hver sin garderobe, en felles målestasjon (kropp og øye), 2 prøvetakingsplasser, 3 Signalrom (konsultasjon) og 1 fleksrom. Lokalet er forberedt for suite nr. 5 i 2029. Når suite nr. 5 åpner (sep. 2029), får felles målestasjon en ekstra plass i fleksrommet |
| Slot | **45 min per suite**: 5 min omkledning, 30 min målinger (sykepleier), 5 min påkledning og rengjøring, 5 min buffer. Kropp, øye og blodprøve tas parallelt på felles stasjon (bioingeniør eller helsesekretær, ca. 15 min). Legen bruker 20 min samtale og 2 min forberedelse og godkjenning, totalt **22 legeminutter**. Forberedelsen er kort fordi legen ser de flaggede verdiene fortløpende under målingen, og plattformen ferdigstrukturerer signalrapporten (legen godkjenner alt) |
| Åpningstid | Man–fre 07.30–20.00 og lør 09.00–16.00, søndag stengt (aml. §§ 10-10 og 10-11) |
| Teoretisk kapasitet | ≈ **16 100 målinger/år** (4 suiter, 45-min slots, 49,5 uker) |
| Opptrapping | Lineær månedlig opptrapping: 25 % av teoretisk i driftsmåned 1, 65 % i måned 12 og 85 % fra måned 24. Det gir snitt 45 % / 75 % / 85 % i driftsår 1 / 2 / 3+. Juli har sesongfaktor 0,7 |
| Gjenkjøp | 45 % av førstegangskundene og 80 % av medlemmene kommer tilbake etter 12 måneder (vi bruker ikke Nekos PR-tall på 75 %) |
| Kundemiks (nye) | 62 % privat liste/grunnlegger, 15 % Sammen, 15 % Bedrift (2027–28: 8 %), 8 % forsikring |
| Variabel kost | **1 300 kr per måling** (1 299): lab 500 (Fürst-mål; fallback 650), POC 250 (inkl. mva), forbruk/KI/sky 311, betaling 50 (Adyen), hudlege 88, inkludert oppfølging 100 |
| Kundevert | Digital innsjekk med BankID i appen, betaling på forhånd og selvbetjente garderobeskap. Verten bruker **12 min per kunde** (velkomst, omvisning, te, utsjekk) |
| Bemanning (Oslo, moden drift) | Ca. 17,5 FTE i klinikken med 4 suiter ved 85 %: ca. 7,7 sykepleiere, 3,3 leger (deltid og bistillinger), 3,0 verter, 2,6 bioingeniører/helsesekretærer og 1 klinikksjef (eksakte tall i finansmodellen). Minimumsbemanning ved åpning er 13,5 FTE i klinikken pluss medisinsk direktør (14,5). Bemanningen skaleres med bookingene |
| Lønn (2027) | Lege 1,35 MNOK, medisinsk direktør 1,75 MNOK + opsjoner, sykepleier og bioingeniør 720 k, ledende sykepleier 790 k (ett tillegg på 70 k per klinikk), vert 520 k og klinikksjef 900 k. Sosiale kostnader og pensjon gir en faktor på 1,28 (5 % OTP + 10 % over 7,1G), og lønnsveksten er 4 % per år |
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
| Reinvestering | Medisinsk utstyr og IT byttes etter 5 år til samme kostnad som ved åpning (Oslo nov. 2032, pop-up-settet aug. 2033). Ombyggingen avskrives over leietiden og reinvesteres ikke før ny leieperiode |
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

**Ved åpning (des. 2027):** ca. 22,5 FTE, hvorav 14,5 i klinikken (inkl. medisinsk direktør) og 8 på hovedkontoret. Deretter følger antallet utrullingen; konsernets FTE per år står i finansmodellen (Base).

---

## 7. Tidslinje til åpning (P50 1.11.2027, P90 feb. 2028, kapital dimensjonert til P90)

| Når | Hva |
|---|---|
| Des. 2026 | Stifte Krino Group AS og Krino Tech AS. Registrere domener. Signere medisinsk direktør. Bro-finansiering 10 MNOK (konvertibel) |
| 15.01.2027 | Ventelisten åpner (krino.no), med vervemekanikk. Budsjett 2,8 MNOK for forhåndslansering og lansering i 2027 |
| Jan. 2027 | Stifte Krino Helse AS. Søke varemerke. Avklaringsbrev til Helsedirektoratet om laboratorium. Anbud på utstyr og EPJ |
| Feb. 2027 | Signere leie (15.02). **Seed tranche 1: 45 MNOK.** Be om bindende forhåndsuttalelse om mva og om skatt for B2B (BFU) |
| Mars–apr. 2027 | Arkitektkonkurranse og konseptbok. Byggesak/tiltak. Starte appen. Betalingsvilje-studie |
| Mai 2027 | **Seed tranche 2: 36 MNOK** (utløses av tillatelse og 10 000 på ventelisten). Byggestart med betalt sommerarbeid |
| 01.06.2027 | Prisen låses |
| Sep. 2027 | Installere og teste utstyr. NPE, Helsenett-medlemskap, DPIA, Normen, pen-test og opplæring |
| Okt. 2027 | Pilot med 400 målinger à 2 490 kr. Tidsstudien validerer 45-minutters slot |
| **01.11.2027** | **Åpning, Krino Majorstuen** |

---

## 8. Europa – utrullingsplan med go/no-go-porter

**Prinsipp:**
- Neko-tette markeder (Stockholm, London, Tyskland) venter til 2030 eller senere. Nederland venter på grunn av WBO, og Tyskland på grunn av GOÄ.
- Vi går dit Neko har skapt etterspørsel men ikke har klinikk.
- Hver ny by må passere sin port, og vi styrer på tilbakebetaling per klinikk og capex. Kravet er **enkel tilbakebetaling ≤ 36 måneder** på moden klinikk-EBITDA (driftsår 3) og **akkumulert tilbakebetaling ≤ 60 måneder** fra åpning, inkludert kostnader før åpning. En by som ikke kan nå begge i modellen, tas ikke inn i Base. For klinikker som ikke har hatt 60 måneder innen modellhorisonten (des. 2033), brukes modellens lineære anslag for regel (b).
- **Pop-up-kretsen** er et test- og kundeanskaffelsesverktøy, ikke en klinikk, og tilbakebetalingsregelen gjelder ikke for den. Den har et tak på −1,5 MNOK i klinikk-EBITDA per kalenderår fra 2029, som er første hele driftsår. Oppstartsåret 2028 er unntatt og budsjettert til ca. −1,6 MNOK. Viser prognosen at taket brytes, for eksempel i banen uten prissteg, nedskaleres kretsen eller avvikles etter pågående opphold. Det vedtas på styremøtet hvert kvartal. Kretsen måles på det den skal avgjøre: belegg og venteliste i byene som vurderes for fast klinikk.
- **Pris i nye land** settes slik at klinikken når tilbakebetalingsregelen med lokale lønninger, husleie og moms, og prisen testes lokalt før leien signeres (samme metode som prisporten i Oslo). Holder ikke betalingsviljen, flyttes byen til neste bølge i stedet for å åpnes med tap.

Portene måles på **beslutningsdatoen**, det vil si når leien må signeres (8 måneder før åpning) eller når en runde signeres. Tersklene er satt slik at Base passerer med liten margin og Nedside ikke passerer. Hvis en port ikke er nådd, utsettes klinikken eller runden. Datoene flyttes da, ikke tersklene.

| År | Klinikk | Format | Capex inkl. mva | Port (måles på beslutningsdatoen) |
|---|---|---|---|---|
| **2027 Q4** | **Oslo Majorstuen** | Flaggskip, 4 suiter, suite nr. 5 fra sep. 2029 | 25,1 MNOK + garanti 1,2 | – |
| 2028 H2 | Pop-up-krets: Bergen (aug.–okt. 2028), Stavanger og Trondheim til 2031, deretter Kristiansand og Tromsø som test for neste bølge | Pop-up, 3 mnd. per opphold, 2 suiter, gjenbrukbart sett | 5 | Juni 2028: Oslo ≥ 45 % utnyttelse i snitt april–juni og ≥ 1 500 på venteliste i Bergen |
| 2029 Q2 | Oslo Vika/Aker Brygge (B2B-tung) | Standard, 4 suiter | 21 | Aug. 2028 (leien signeres): Oslo ≥ 55 % utnyttelse og ≥ 5 signerte B2B-avtaler. Leien signeres med forbehold om Series A |
| 2029 Q4 | Bergen (fast) | Standard | 21 | Mars 2029: pop-upen i Bergen hadde ≥ 65 % belegg og ventelisteforhold ≥ 3:1 |
| 2030 Q2 | **København** | Standard, 4 suiter, ca. 450 m². Pris **DKK 4 250 inkl. moms i 2027-prisnivå**, som følger samme prisstige som Norge, altså ca. DKK 4 870 inkl. moms ved åpning i 2030. Netto etter 25 % moms er det ca. 9 % over Oslo, mot danske lønninger ×1,30 | 26,2 inkl. moms (ca. 21,0 etter fradrag) | Sep. 2029: Oslo ≥ 80 % og Vika ≥ 35 % utnyttelse, Series B-prosess startet, bindende momsafgørelse foreligger (prisen holdes også ved 25 % moms) og pristest i København: konverteringen på DKK 4 250 er ≥ 80 % av konverteringen på DKK 3 750 |
| 2030 Q4 | Helsinki | Standard. Pris **EUR 399 i 2027-prisnivå** (mva-unntatt), ca. EUR 455 ved åpning i 2030 | 22 | Mars 2030: lisens fra LVV/Valvira, pilotavtale med forsikringsselskap og pristest i Helsingfors: konverteringen på EUR 399 er ≥ 80 % av konverteringen på EUR 349 |
| 2031 Q1 | Trondheim | Standard | 21 | Juni 2030: pop-up-oppholdene i Trondheim hadde ≥ 65 % belegg |
| 2031 Q3 | Stavanger (fast) | Standard | 21 | Des. 2030: pop-up-oppholdene i Stavanger hadde ≥ 65 % belegg, og Series B er lukket |

**Kapitalportene** står i §9.

- **Innen 2031:** 7 faste klinikker i 3 land (Oslo ×2, Bergen, Trondheim, Stavanger, København og Helsinki) og 1 pop-up-krets. Finansmodellen går til og med 2033 uten flere åpninger, slik at modenheten til de sju klinikkene vises.
- **Neste bølge fra 2032 (ikke i Base):** Dublin (engelsk test; i v1.1 var tilbakebetalingen ca. 75 måneder på grunn av husleie og CAC), Stockholm og Zürich eller Hamburg. Den finansieres med Series C eller egen kontantstrøm og krever samme tilbakebetalingsregel.
- **Tyskland, Zürich, Stockholm og London** vurderes på nytt i 2030 med Neko-data.
- **Ett system for hele Europa:** én konseptbok, én CE-merket utstyrsliste, standard driftsprosedyrer, Krino Academy for opplæring, sentral hudlege-hub i Oslo som ren telemedisin (C-115/24), flerspråklig app (nb/en fra dag én, da/fi/sv klargjort) og EHDS-klar dataeksport.

---

## 9. Kapital

| Runde | Når | Beløp | Grunnlag |
|---|---|---|---|
| Bro (konvertibel) | Des. 2026–jan. 2027 | 10 MNOK | Founder, engler og nordiske helseengler |
| **Seed** | Feb. og mai 2027 | **81 MNOK** (45 + 36) | Leie, tillatelse, medisinsk direktør, venteliste. Tranche 2 er hevet fra 30 til 36 slik at kassen før Series A aldri er under 3 måneders brenning |
| Ikke-utvannende | 2027– | Ca. 2,5 MNOK + leasing | Oppstartslån fra Innovasjon Norge (2 MNOK) og SkatteFUNN for risikomotor (0,3–0,6 MNOK/år). Leasing av IT og felles utstyr (24 % av utstyret, 60 mnd.) |
| **Series A** | Des. 2028 (term sheet okt. 2028) | **€25 m (≈ 270 MNOK)** | Port i okt. 2028: Oslo ≥ 60 % utnyttelse i sep.–okt., klinikk-EBITDA ≥ −0,1 MNOK per måned i sep.–okt., NPS ≥ 70, ≥ 40 % av de første kundene har forhåndsbetalt medlemskap eller ny time, CAC ≤ 800 kr og ≥ 10 B2B-avtaler. CAC måles løpende: betalt markedsføring de siste 3 månedene (uten lanseringsbudsjett, PR og pilot) delt på nye betalende kunder i samme periode |
| **Series B** | Mai 2030 (term sheet mars 2030) | **€20 m (≈ 215 MNOK)** | Port i mars 2030: Oslo og Vika med positiv klinikk-EBITDA i feb.–mars, Bergen åpnet på plan og København-lokalet signert. Består ikke København pristesten, erstattes den siste delen av en signert intensjonsavtale om lokale for Trondheim og et styrevedtak om neste marked. Redusert fra €60 m (v1.0) og €30 m (v1.1): beløpet dekker utrullingen til konsernet går i pluss, pluss en buffer for forsinkelser og reinvestering. Modellen bruker en konservativ pre-money på 1 500 MNOK (ned fra 2 250) |
| Gjeld | 2027– | Standby-fasilitet ≥ 30 MNOK avtales sammen med seed. Venturelån med ramme 80 MNOK fra 2029 trekkes bare hvis kassen ellers faller under 20 MNOK | Forsikring mot at Series A forsinkes 3–6 måneder |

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
| Logo | **Måleringen**: 60 posisjoner rundt ringen, 59 radielle målestreker og én signalstrek klokka 12, med ordmerket «krino» i små bokstaver |
| Signaturopplevelse | **Signalrommet**, Nullpunktkortet, Fastlegebrevet og Bursdagstimen |
| Markedsføring | Helsepersonelloven § 13 gjelder: forsvarlig, nøktern og saklig. Medisinsk direktør godkjenner all ekstern tekst. Vi bruker ingen kundehistorier om «funnet i tide», ingen fryktbudskap og ingen nedtellinger |

---

## 11. De viktigste risikoene og hvordan vi møter dem

| Risiko | Tiltak |
|---|---|
| Tilsynet vurderer tjenesten som uforsvarlig, slik det skjedde i Austad-saken | Protokoll godkjent av medisinsk direktør, maks tre signaler, oppfølgingen inkludert, ingen tester uten handlingskonsekvens, og ekstern faglig revisjon før åpning |
| Betalingsviljen for 4 490 kr er for lav, eller prissteget til 4 990 kr i 2029 holder ikke | Prisporten 1.6.2027 med tre armer (fallback 3 990 kr og strammere drift). Prissteget 2029 utløses bare når etterspørselen er større enn kapasiteten (§3). Uten prissteget settes utrullingen etter København på vent |
| Fürst er eneste private laboratorieleverandør | Fastprisavtale med mål ≤ 500 kr for panelet (Helfo-takst for tilsvarende panel er ca. 372 kr), tak 650 kr, sykehuslaboratorium som reserve og kort kontrakt |
| Legerekruttering | Fleksible deltidsstillinger og bistillinger, forskningssamarbeid og opsjoner til nøkkelpersoner |
| Neko kommer til Oslo | Vi skal være først, med B2B-kontrakter, forsikringspartner og lokal tillit. Prisen vår inkluderer oppfølging som Neko ikke har i Norge |
| Oslo bærer seg ikke (Nedside: 3 990 kr, lab 700 kr, CAC 1 200 kr) | Hvis porten for Series A ikke nås i okt. 2028, velger styret innen 31.03.2029 mellom restrukturering (åpningstid, bemanning, pris), salg og avvikling. Nedside i modellen viser «ingen handling»-banen og er ikke en plan |
| Forsinket åpning (P90 feb. 2028) | Lokale med godkjent legekontor, betalt sommerarbeid og kapital dimensjonert til P90 |
| Mva-reglene endres | Bindende forhåndsuttalelse. Basecase er fullt unntak uten fradrag |
| Betalingsviljen i København eller Helsinki er lavere enn prisen som trengs | Lokal pristest før leien signeres (§8). Holder ikke prisen, flyttes byen til neste bølge, og en norsk by eller pop-up-opphold tar plassen |
| Feil i research-grunnlaget | Notat 02 §2.3 sier at alvorlige hendelser meldes innen 5 virkedager til Statsforvalteren. Det er feil: spesialisthelsetjenesteloven § 3-3 a krever melding **straks** til Helsetilsynet og Ukom. Driftsdokumentene følger loven |
| En klinikk bærer ikke hovedkontoret | Det er forventet. Hovedkontoret (inkl. Krino Tech) bæres først når de fleste av de sju klinikkene er modne. Året konsernet når EBITDA-balanse står i finansmodellen (Base). Kapitalen er dimensjonert til det punktet |

---

## 12. Endringslogg v1.1 (12.12.2026)

Første kjøring av finansmodellen (`finans/`, v1.0) viste at planen ikke holdt med v1.0-driverne:
- moden Oslo-klinikk ga bare 2,7 MNOK (4,6 %) i EBITDA, og tilbakebetalingen tok 110 måneder mot målet på ≤ 36
- konsernet var i underskudd i alle scenarioer ut 2031
- portene for pop-up, Series A og Series B ble ikke nådd på datoene, blant annet fordi opptrappingen var modellert som trappetrinn
- Series B på 650 MNOK ga over 600 MNOK ubrukt kasse i 2031

Som founder endrer jeg derfor følgende:

| # | Endring | Fra → til | Hvorfor |
|---|---|---|---|
| 1 | Prisstige | Prissteg 2029 testes → **4 990 kr fra 1.1.2029 i Base**, med port (§3) | Den største enkeltspaken: moden Oslo-EBITDA øker med ca. 6 MNOK |
| 2 | Legeminutter | 25 → **22** (20 samtale + 2 forberedelse) | Plattformen strukturerer rapporten, og legen ser flaggene under målingen. Samtalen er uendret |
| 3 | Vertminutter | 20 → **12** | Digital innsjekk, forhåndsbetaling og selvbetjente skap |
| 4 | Lab | 550 → **500 kr** (tak 650) | Helfo-takst ca. 372 kr for tilsvarende panel. Nedside er fortsatt 700 kr |
| 5 | Opptrapping | Trappetrinn → **lineær per måned** (samme årssnitt) | Gjør portene målbare måned for måned |
| 6 | Porter | Faste terskler → **målt på beslutningsdato, kalibrert mot Base** (§8–9) | En port Base ikke når, er ingen plan |
| 7 | Seed | 75 (45 + 30) → **81 (45 + 36)** + standby ≥ 30 MNOK | Minst 3 måneders brenning før Series A |
| 8 | Series B | €60 m → **€30 m (≈ 320 MNOK)** | Riktig dimensjonert; mindre utvanning |
| 9 | København | Pris ikke satt → **DKK 3 950 inkl. moms** | Med 25 % moms og danske lønninger (×1,30) tapte DKK 3 450 penger varig |
| 10 | Klinikktall | «8 i 5 land» → **7 faste + pop-up-krets i 4 land** | Samme som tabellen i §8 |
| 11 | Fastlegebrev | «med samtykke» → **standard, med reservasjonsrett** | Hpl. § 26 (epikrise) og § 29 (pasienten kan motsette seg) |
| 12 | Modellhorisont | 2027–2031 → **2027–2033** (ingen nye åpninger etter 2031) | Investorer må se når konsernet går i pluss |
| 13 | Nedside | Utrulling uansett → **utrulling stopper når portene ikke nås** | Slik ville vi faktisk styrt |

### v1.2 (12.12.2026, etter revisjonen av modellen v1.1, `qa/MODELL-REVISJON-v1.1.md`)

| # | Endring | Fra → til | Hvorfor |
|---|---|---|---|
| 14 | Klinikk nr. 7 | Dublin 2031 Q3 → **Stavanger (fast) 2031 Q3** | Dublin hadde enkel tilbakebetaling på ca. 75 måneder (husleie ×1,47, høy CAC). Stavanger har pop-up-data og norsk prisnivå. Dublin flyttes til neste bølge |
| 15 | Land innen 2031 | 4 → **3** (Norge, Danmark, Finland) | Følger av #14 |
| 16 | Series B | €30 m → **€20 m (≈ 215 MNOK)** | Revisjonen viste at kassen aldri var under ca. 320 MNOK etter runden |
| 17 | Reinvestering | Ingen → **utstyr byttes etter 5 år** | Kontantstrømmen i 2032–33 var for høy uten |
| 18 | Tilbakebetalingsregel | ≤ 36 mnd. (udefinert) → **enkel ≤ 36 mnd. og akkumulert ≤ 60 mnd.** | Den gamle regelen kunne ingen klinikk nå målt akkumulert fra åpning |
| 19 | København-pris | DKK 3 950 (uklart) → **DKK 3 950 i 2027-prisnivå, følger prisstigen** | Revisjonen ba om avklaring |
| 20 | §3-tekst | «omtrent en tredjedel» → **«omtrent halvparten»** | Modellen gir 4,8 mot 9,5 MNOK |
| 21 | Nedside | Uavklart → **styrevedtak innen 31.03.2029** om restrukturering, salg eller avvikling | Venturelån i Nedside er urealistisk; scenariet viser behovet for å handle |
| 22 | Pop-up etter 2031 | Stavanger → **Kristiansand og Tromsø** | Stavanger blir fast klinikk |

### v1.3 (13.12.2026, etter konsistenskontrollen av v1.2, `qa/KONSISTENS-RAPPORT.md` i commit 2073910)

Kontrollen viste at København og Helsinki brøt min egen regel i §8: enkel tilbakebetaling 44,8 og 46,9 måneder mot ≤ 36, og akkumulert anslått til ca. 90 måneder mot ≤ 60. Jeg bøyer ikke regelen. Jeg endrer pris og format, og legger en lokal pristest inn i portene.

| # | Endring | Fra → til | Hvorfor |
|---|---|---|---|
| 23 | København-pris | DKK 3 950 → **DKK 4 250 inkl. moms i 2027-prisnivå** (ca. DKK 4 870 ved åpning) | Med 25 % moms og lønn ×1,30 ga DKK 3 950 bare 6,4 MNOK i driftsår 3 |
| 24 | København-format | Flaggskip DK, 567 m², 30 MNOK → **Standard, 450 m², 26,2 MNOK inkl. moms** | Oslo er flaggskipet. Nytt land skal bevise økonomien, ikke arkitekturen |
| 25 | Helsinki-pris | EUR 359 → **EUR 399 i 2027-prisnivå** (ca. EUR 455 ved åpning) | EUR 359 var 86 % av Oslo-prisen, mens lønningene bare er 15 % lavere |
| 26 | Porter København og Helsinki | + **lokal pristest** (≥ 80 % av konverteringen på et 500 DKK / 50 EUR lavere prispunkt) | Prisen må bevises før leien signeres |
| 27 | Pop-up | Uavklart → **test- og anskaffelsesverktøy med tak −1,5 MNOK/år**, utenfor tilbakebetalingsregelen | Den taper ca. 1,3 MNOK i året og gir portdata for tre byer |
| 28 | Series B pre-money (modell) | 2 250 → **1 500 MNOK** | Konservativt mot verdien i 2033. Endrer bare eiertabellen |
| 29 | Ledende sykepleier | 720 k i modellen → **790 k** (lønnsbåndet) | Ca. 0,1 MNOK per klinikk per år |
| 30 | Grunnleggerpris | «de 2 000 første, sluttdato 31.01.2028» → **det som inntreffer først** | Base venter ca. 800 innen datoen |
| 31 | CAC i Series A-porten | Udefinert → **løpende betalt CAC, glidende 3 måneder** | Investorene må kunne etterprøve tallet |
| 32 | Gavekort | Uavklart ved prissteg → **gjelder én måling, gyldig i 3 år** | Kunden skal ikke tape på prissteget |
| 33 | Varemerke | 4 klasser → **5 (+ klasse 35)** | Medlemskap og bedriftsprogram |
| 34 | Logo-tekst | «60 streker og én signalstrek» → **«60 posisjoner: 59 streker og én signalstrek»** | Slik er filene tegnet siden v1.0 |

**Tillegg etter kontrollen av v1.3** (`qa/KONSISTENS-RAPPORT.md`, v1.3):

| # | Endring | Fra → til | Hvorfor |
|---|---|---|---|
| 35 | §3-tall for prissteget | «4,8 mot 9,5 MNOK» → **«4,7 mot 9,35 MNOK»** | Tillegget for ledende sykepleier er nå med i modellen. «Omtrent halvparten» gjelder fortsatt |
| 36 | Pop-up-tak, måleperiode | Uavklart → **per kalenderår fra 2029**, oppstartsåret 2028 unntatt. Brytes taket i prognosen, nedskaleres eller avvikles kretsen | Base ligger 0,014 MNOK innenfor taket i 2029. Uten prissteg brytes det (ca. −2,0 MNOK) |
| 37 | Grunnleggerpris, gjennomføring | Uavklart → **målingen gjennomført innen 31.01.2028**. Betalt før fristen, men fullbooket: prisen gjelder til første ledige time | Vilkåret må stå før tilbudet åpner. Base-tallet på ca. 800 forutsetter det |
| 38 | By som ikke består pristesten | Ikke regnet → **egne varianter i modellen** («Helsinki til neste bølge» og «København og Helsinki til neste bølge») | Styret skal se hva det koster å la en by vente, før porten måles |
| 39 | Grunnleggerpris ved forsinket åpning | Uavklart → **før sluttdatoen er kommunisert (uke 35): styret flytter datoen like mye som åpningen. Etter: regnes som fullbooket**, og den som har betalt, beholder prisen til første ledige time | En flyttet frist etter lansering kan være villedende (markedsføringsloven § 7). Modellens Nedside flytter datoen, som tilsvarer det første tilfellet |
| 40 | Series B-port uten København | «København-lokalet signert» → **erstattes av intensjonsavtale om lokale i Trondheim og styrevedtak om neste marked** hvis København ikke består pristesten | En mislykket pristest skal ikke stoppe hele runden. Resten av porten er uendret. Ingen tall endres |

