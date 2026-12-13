# Bemanning – Krino Majorstuen og hovedkontoret, 2027–2029 (HK-årsverk til 2033)

*Versjon 1.2, 13.12.2026. Oppdatert til BESLUTNINGER v1.3 og finansmodell v1.3 (Base). Eier: founder & CEO, med medisinsk direktør (faglig linje) og klinikksjef (driftslinje). Styrende kilder er `BESLUTNINGER.md` (§§ 2, 4, 6 og 7) og finansmodellen (`finans/README.md` og `finans/csv/`). Der research-notatene spriker, gjelder BESLUTNINGER. Bakgrunnstall kommer fra notat 06 (personale), notat 08 (avstemt økonomi) og notat 02 (regulering). Alle beløp er i 2027-kroner med mindre annet står.*

**Ingen personer er navngitt i dette dokumentet.** Stillinger beskrives som roller. Navn settes inn når avtaler er signert.

---

## 1. Prinsipper

1. **Forsvarlighet først (hpl. §§ 4 og 16).** Når klinikken er åpen, har vi alltid minst 1 lege, 2 sykepleiere, 1 bioingeniør eller helsesekretær på stasjonen og 1,3 verter i snitt (notat 06 §2). Bookingen låses mot bemanningen. Vi selger aldri en time vi ikke har folk til.
2. **Ingen fastleger trekkes ut av ordningen.** Leger rekrutteres i deltid og bistilling. Vikarbyrå brukes bare ved fravær (aml. § 14-12, BESLUTNINGER §4).
3. **Dobbel linje.** Daglig drift rapporterer til klinikksjef. Alt klinisk personell rapporterer faglig til medisinsk direktør. Dette står skriftlig i styringssystemet (notat 06 §3, se `KLINISK-STYRING.md`).
4. **Bemanningen følger bookingene, ikke kalenderen.** Nye stillinger utløses av triggere på booket utnyttelse (kap. 5.3).
5. **Minimum ved åpning er 13,5 FTE i klinikken pluss medisinsk direktør, til sammen 14,5 FTE.** Moden drift med 4 suiter ved 85 % er ca. 17,5 FTE. Med suite nr. 5 (fra sep. 2029) er det ca. 21,3 FTE (BESLUTNINGER §4, finansmodellen).

---

## 2. Organisasjonskart ved åpning (1.11.2027)

```mermaid
flowchart TD
    STY["Styret – Krino Group AS"] --> CEO["Founder & CEO<br/>(Krino Group AS)"]
    CEO --> MD["Medisinsk direktør<br/>(Krino Helse AS)"]
    CEO --> KS["Klinikksjef Majorstuen<br/>(Krino Helse AS)"]
    CEO --> CTO["CTO<br/>(Krino Tech AS)"]
    CEO --> MS["Markedssjef"]
    MD -. "direkte tilgang til styret i faglige saker" .-> STY
    MD --> LEG["Leger, 2,5 FTE<br/>5–6 personer i deltid/bistilling"]
    MD --> HUD["Hudlegepanel<br/>2–3 konsulenter, 350 kr per sak"]
    MD --> OYE["Øyelege-partner<br/>(tolkning av netthinnefoto)"]
    KS --> LSP["Ledende sykepleier"]
    LSP --> SPL["Sykepleiere, 4 FTE"]
    KS --> BIO["Bioingeniører/helsesekretærer, 2 FTE"]
    KS --> VERT["Verter, 3 FTE (ca. 5 personer)"]
    KS --> KSV["Kundeservice, 1 FTE"]
    CTO --> DEV["Utviklere, 3"]
    CTO --> DES["Produktdesigner, 1"]
    MS --> BYRA["PR-byrå og frilans (innkjøpt)"]
    MD -. "faglig linje (hpl. § 16)" .-> LSP
    MD -. "faglig linje" .-> BIO
    MFR["Medisinsk faglig råd<br/>(uavhengig, rådgivende)"] -. "råd og årlig gjennomgang" .-> MD
```

**Tekstversjon:**

```
Styret (Krino Group AS)
└── Founder & CEO
    ├── Medisinsk direktør (faglig linje for alt klinisk personell)
    │   ├── Leger 2,5 FTE (5–6 personer)
    │   ├── Hudlegepanel (2–3 konsulenter)
    │   └── Øyelege-partner (fundustolkning)
    ├── Klinikksjef (driftslinje)
    │   ├── Ledende sykepleier → sykepleiere 4 FTE
    │   ├── Bioingeniører/helsesekretærer 2 FTE
    │   ├── Verter 3 FTE
    │   └── Kundeservice 1 FTE
    ├── CTO → utviklere 3, produktdesigner 1
    └── Markedssjef → byrå og frilans
Medisinsk faglig råd (uavhengig) gir råd til medisinsk direktør og rapporterer årlig til styret.
```

**Ansettelsesforhold (forslag, verifiseres med revisor):**
- Kliniske roller, klinikksjef, kundeservice og markedssjef ansettes i Krino Helse AS. Helse AS er behandlingsansvarlig, NPE-meldt og medlem av Norsk helsenett (BESLUTNINGER §1).
- CTO, utviklere og designer ansettes i Krino Tech AS, som eier IP og plattform.
- CEO ansettes i Krino Group AS.
- Opsjoner gis i Krino Group AS (se 8.5).

**Antall ved åpning:** 14,5 FTE i klinikken (13,5 + medisinsk direktør) og 8 FTE på hovedkontoret, til sammen 22,5 FTE. Det er ca. 29 personer, fordi leger og verter jobber deltid (notat 06 §10.2). Finansmodellen fører medisinsk direktør som HK-rolle (9,0 i HK og 13,5 i klinikken). Totalen er den samme.

---

## 3. Organisasjonskart 2029

I 2029 kommer CFO/COO, landssjef Danmark (mai 2029) og landssjef Finland (nov. 2029), 12 måneder før første klinikk i hvert land. Samme år kommer suite nr. 5 i Majorstuen (sep. 2029) og to nye klinikker: Oslo Vika (2029 Q2) og Bergen fast (2029 Q4). Begge åpner bare hvis portene passeres (BESLUTNINGER §§ 6 og 8). Ved utgangen av 2029 har konsernet ca. 67 FTE i Base. Det er 18,9 i HK, 21,3 i Majorstuen og 13,5 i hver av Vika og Bergen, som starter på minimumsbemanning (finansmodellen). Pop-up-kretsen har ingen aktiv periode i desember 2029.

```mermaid
flowchart TD
    STY["Styret – Krino Group AS"] --> CEO["CEO"]
    MFR["Medisinsk faglig råd"] -. "årlig rapport" .-> STY
    CEO --> MD["Medisinsk direktør (konsern og Norge)"]
    CEO --> COO["CFO/COO (2029)"]
    CEO --> CTO["CTO"]
    CEO --> MS["Markedssjef"]
    CEO --> CMDK["Landssjef Danmark (mai 2029)"]
    CEO --> CMFI["Landssjef Finland (nov. 2029)"]
    MD --> LEG["Leger Majorstuen, ca. 4,2 FTE (5 suiter)"]
    MD --> HUB["Hudlege-hub Oslo (telemedisin), 0,4 FTE"]
    MD --> KVA["Kvalitet og regulatorisk, 1,0 FTE"]
    MD --> ACA["Krino Academy (opplæring), 0,5 FTE"]
    COO --> KSM["Klinikksjef Majorstuen"]
    COO --> KSV2["Klinikksjef Vika<br/>(hvis porten passeres, 2029 Q2)"]
    COO --> KSB["Klinikksjef Bergen<br/>(hvis porten passeres, 2029 Q4)"]
    COO --> POP["Pop-up-krets (Bergen 2028, deretter Stavanger og Trondheim)"]
    COO --> UPL["Utrulling og etablering, prosjektleder 1,0 FTE"]
    COO --> HR["HR/People, 0,5 FTE"]
    COO --> KSERV["Kundeservice, 2 FTE"]
    KSM --> TLS["Teamleder sykepleie"]
    TLS --> SPL["Sykepleiere inkl. teamleder, ca. 9,8 FTE (5 suiter)"]
    KSM --> BIO["Bioingeniører/helsesekretærer, ca. 3,3 FTE<br/>(ekstra stasjonsplass fra sep. 2029)"]
    KSM --> VERT["Verter, 3,0 FTE"]
    CTO --> DEV["Utviklere, 4 (inkl. data/KI), 5 fra 2030"]
    CTO --> DES["Produktdesigner, 1 (1,5 fra 2030)"]
    CTO --> QMS["ISO 13485 / MDR IIa-løp (Krino Tech AS)"]
    MS --> GRO["Growth (fra 2030)"]
    MS --> B2B["B2B-salg, 1,5 FTE"]
    MD -. "faglig linje" .-> TLS
    MD -. "faglig linje" .-> BIO
```

**Endringer fra 2027 til 2029:**
- Medisinsk direktør blir en konsernrolle med ansvar for felles protokoller. Hver ny klinikk får en egen faglig ansvarlig lege.
- Klinikksjefene rapporterer til CFO/COO.
- Kvalitet og regulatorisk vokser fra 0,5 FTE (2028) til 1,0 FTE. Rollen rapporterer til medisinsk direktør, slik at uavhengigheten fra salg og drift er tydelig.
- B2B-salg vokser fra 1 FTE (mars 2028) til 1,5 FTE (notat 06 §10.3).

---

## 4. Rollebeskrivelser

| Rolle | Selskap | Rapporterer til | Hovedansvar | Krav | Måles på |
|---|---|---|---|---|---|
| **Founder & CEO** | Group | Styret | Strategi, kapital, partnerskap (B2B, forsikring) og myndighetsdialog. Eier BESLUTNINGER | – | Seed-milepæler, Series A-porter (BESLUTNINGER §9) |
| **Medisinsk direktør** | Helse | CEO, med direkte tilgang til styret i faglige saker | Eier protokoller, terskelverdier og henvisningsrutiner (BESLUTNINGER §2). Har ansvar for styringssystemet etter forskrift om ledelse og kvalitetsforbedring. Godkjenner all ekstern tekst (hpl. § 13). Rekrutterer og veileder legene. Eier Noklus-, NPE- og epikrisepolicy. Har konsultasjoner i ca. 50 % av stillingen (notat 06 §3) | Spesialist i allmennmedisin, gjerne med ph.d. Minst 10 års klinisk erfaring og ledererfaring (BESLUTNINGER §6, notat 06 §3) | Publiserte kvalitetsindikatorer, avviksrate, revisjonsfunn |
| **Lege (konsultasjon)** | Helse | Medisinsk direktør | Ser de flaggede verdiene fortløpende under målingen. Bruker 2 min på å gå gjennom og godkjenne signalrapporten som plattformen har ferdigstrukturert (legen godkjenner alt), og har samtalen i Signalrommet (20 min), til sammen 22 legeminutter (BESLUTNINGER §4). Godkjenner maks tre signaler og signerer Nullpunktkortet. Godkjenner Fastlegebrevet, som sendes som standard med mindre kunden har reservert seg (hpl. §§ 26 og 29, BESLUTNINGER §2). Godkjenner panelsvar i appen og tar oppfølgingssamtaler i 12 måneder | Autorisert lege, helst spesialist i allmennmedisin eller minst 5 års klinisk erfaring (notat 06 §3). HPR-sjekk ved ansettelse og årlig | Henvisningsrate, PPV, journalrevisjon, NPS |
| **Klinikksjef** | Helse | CEO (fra 2029: CFO/COO) | Drift, vaktplan, bemanning, kundeopplevelse, innkjøp, HMS, budsjett og utnyttelse. Eier leverandøravtalene for drift | Driftsledelse fra helse, hotell eller premium retail, gjerne med sykepleierbakgrunn (notat 06 §3) | Utnyttelse, NPS, sykefravær, budsjett |
| **Ledende sykepleier** (fra 2029: teamleder sykepleie) | Helse | Klinikksjef (drift), medisinsk direktør (fag) | Opplæring og kompetanseplaner etter håndteringsforskriften § 8. Daglig fagansvar i suitene og vakthavende ved sene skift. Hygiene og smittevern | Autorisert sykepleier, minst 5 års erfaring, gjerne med veiledererfaring | Kvalitetskontroller, avvik, opplæringslogg |
| **Sykepleier** | Helse | Ledende sykepleier | Eier målesuiten gjennom hele sloten på 45 min: tar imot, gjør hudfoto og dermatoskopi, 12-avlednings EKG og MESI (BT i fire lemmer, ABI, PWV, TBI og SpO₂). Rengjør og dokumenterer. Håndterer akutte hendelser | Autorisert sykepleier (hpl. §§ 4–5) | Datakomplettering, tidsbruk, avvik |
| **Bioingeniør / helsesekretær** | Helse | Klinikksjef (drift), medisinsk direktør (fag) | Felles stasjon: venøs prøve og Afinion (HbA1c og lipider), høyde, vekt, midjemål, kroppssammensetning, gripestyrke, netthinnefoto og øyetrykk. Spirometri ved indikasjon. Intern og ekstern kvalitetskontroll (Noklus), prøvehåndtering og forsendelse til Fürst | Autorisert bioingeniør eller helsesekretær. Helsesekretær gjør målinger etter delegering og med dokumentert opplæring (hpl. § 5, notat 06 §9.3) | Noklus-resultater, prøvefeil, tidsbruk |
| **Vert (kundevert)** | Helse | Klinikksjef | Tar imot kunden med navn. Innsjekk med BankID, samtykker og «Før du kjøper»-bekreftelsen er gjort digitalt i appen, og betalingen er tatt på forhånd. Verten viser garderoben og de selvbetjente skapene, serverer te og kaffe, viser vei og sjekker ut, ca. 12 min per kunde (BESLUTNINGER §4). Hjelper kunder som ikke har fått sjekket inn digitalt. Foreslår Bursdagstimen. Tar telefon og chat når det er rolig. Gir aldri medisinske råd | Service på hotell- eller premium retail-nivå. Norsk og engelsk. Taushetsplikt (hpl. § 21) | NPS, punktlighet, uteblivelser |
| **Kundeservice** | Helse | Klinikksjef | Booking, ombooking, angrerett og gavekort. Svarer på spørsmål før og etter besøket, men gir ikke medisinske råd | Kundeserviceerfaring. Taushetsplikt | Svartid, løsningsgrad |
| **CTO** | Tech | CEO | App, legedashboard og integrasjoner (WebMed, HelseID, Fürst, BankID og Adyen). Informasjonssikkerhet (Normen), DPIA sammen med personvernombudet, og MDCG 2019-11-vurderingen. ISO 13485-løpet fra 2027 | Erfaring fra helse-IT og personvern (notat 06 §3) | Oppetid, sikkerhetsavvik, leveranseplan |
| **Fullstack-utvikler** (3 fra feb. 2027, 4 i 2029 og 5 fra 2030) | Tech | CTO | React Native-app, backend og integrasjoner på Azure Norway East/West (BESLUTNINGER §5) | Senior. Erfaring med sikkerhet og personvern | Leveranser, kvalitet |
| **Produktdesigner** | Tech | CTO | App, booking, klinikkskjermer og Måleringen i Signalrommet (brandplattform §§ 9–10) | Senior UX/UI, universell utforming (WCAG 2.1) | Brukertester, UU-revisjon |
| **Markedssjef** | Helse | CEO | Venteliste, PR, innhold og B2B-materiell. All tekst forhåndsgodkjennes av medisinsk direktør (hpl. § 13) | Erfaring med forbrukermerkevare | Venteliste, CAC, konvertering |
| **B2B-selger** (mars 2028) | Helse | Markedssjef (fra 2029: CEO/COO) | Krino Bedrift og forsikringsavtaler (Oona-piloten) | B2B-salg av tjenester til HR/HMS | Antall avtaler (mål ≥ 10, BESLUTNINGER §9) |
| **Kvalitet og regulatorisk** (0,5 FTE i 2028) | Helse/Tech | Medisinsk direktør | Avvikssystem, internrevisjon, indikatorrapport, NPE- og DMP-meldinger, MDR/KI-overvåking | Erfaring med kvalitetssystem i helse | Revisjonsplan, lukkede avvik |
| **Hudlegepanel** (eksternt) | Avtale | Medisinsk direktør | Fjernvurdering av flaggede lesjoner innen 48 t, 350 kr per sak (BESLUTNINGER §2) | Spesialist i hud- og veneriske sykdommer | Svartid, samsvar ved revisjon |

---

## 5. FTE-plan per måned, januar 2027–desember 2029

Tallene er finansmodellens månedlige FTE i Base. September 2027 er et månedssnitt, fordi klinisk stab starter 15.09.2027 (BESLUTNINGER §6). Der v1.0 av dette dokumentet hadde andre ansettelsesmåneder, følger vi nå modellen. Avvikene er notert under tabellen.

### 5.1 Hovedkontor

Finansmodellen fører medisinsk direktør i HK. Kolonnen er derfor med her og ikke i klinikktabellen i 5.2.

| Måned | CEO | Med. dir. | CTO | Utviklere | Designer | Markedssjef | Kundeservice | B2B | Kvalitet | **Sum HK** | Endring |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Jan 27 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **2,0** | CTO starter |
| Feb 27 | 1 | 0 | 1 | 3 | 1 | 0 | 0 | 0 | 0 | **6,0** | 3 utviklere og designer |
| Mar 27 | 1 | 0 | 1 | 3 | 1 | 1 | 0 | 0 | 0 | **7,0** | Markedssjef |
| Apr 27 | 1 | 0 | 1 | 3 | 1 | 1 | 0 | 0 | 0 | **7,0** | |
| Mai 27 | 1 | 1 | 1 | 3 | 1 | 1 | 0 | 0 | 0 | **8,0** | Medisinsk direktør starter (senest mai) |
| Jun 27 | 1 | 1 | 1 | 3 | 1 | 1 | 0 | 0 | 0 | **8,0** | |
| Jul 27 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 | 0 | **9,0** | Kundeservice (venteliste og pilotbooking) |
| Aug 27 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 | 0 | **9,0** | |
| Sep 27 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 | 0 | **9,0** | |
| Okt 27 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 | 0 | **9,0** | Pilot |
| Nov 27 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 | 0 | **9,0** | Åpning |
| Des 27 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 | 0 | **9,0** | |
| Jan 28 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 | 0,5 | **9,5** | Kvalitet og regulatorisk 0,5 |
| Feb 28 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 | 0,5 | **9,5** | |
| Mar 28 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 0,5 | **10,5** | B2B-selger (BESLUTNINGER §6) |
| Apr–des 28 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 0,5 | **10,5** | |
| Jan 29 | | | | | | | | | | **16,9** | CFO/COO, utvikler nr. 4, kundeservice 2, B2B 1,5, kvalitet 1,0, People/HR 0,5, prosjektleder utrulling, hudlege-hub 0,4 og Academy 0,5 (se 5.4) |
| Mai 29 | | | | | | | | | | **17,9** | Landssjef Danmark (12 mnd før København) |
| Nov 29 | | | | | | | | | | **18,9** | Landssjef Finland (12 mnd før Helsinki) |

**Avvik fra v1.0 (vi følger modellens HK-tabell):** Alle tre utviklerne starter i februar 2027. I v1.0 startet 2 i februar og 1 i mars. Designeren starter i februar (v1.0: mars), og kundeservice starter i juli 2027 (v1.0: september). Medisinsk direktør føres i HK, slik modellen gjør, men har fortsatt ca. 50 % konsultasjoner (kap. 4). Rekrutteringsplanen i kap. 10 er justert tilsvarende.

### 5.2 Klinikk (Krino Helse AS)

Utnyttelsen er finansmodellens lineære opptrapping (BESLUTNINGER §4). Den er 25 % i driftsmåned 1 (nov. 2027), 65 % i måned 12 (okt. 2028) og 85 % fra måned 24 (okt. 2029), og juli har sesongfaktor 0,7 på volumet. Salgsmålene i `LANSERINGSPLAN.md` følger samme opptrapping.

Rollene viser modellens behov, beregnet slik: FTE = maks(minimum, målinger per måned × minutter per måling × (1 + tap) / 60 / 125 timer per FTE-måned). Satsene per rolle er:

| Rolle | Minutter per måling | Tap | Minimum (FTE) |
|---|---|---|---|
| Lege | 22 | ingen | 2,5 |
| Sykepleier | 45 | 15 % | 5,0 |
| Stasjon | 15 | 15 % | 2,0 |
| Vert | 12 | 15 % | 3,0 |

I praksis ansetter vi i hele og halve stillinger, utløst av triggerne i 5.3. Modellens FTE er budsjettet.

| Måned | Utnyttelse (modell) | Målinger | Klinikksjef | Sykepleiere (inkl. ledende) | Leger | Bioing./helsesekr. | Verter | **Sum klinikk** | **Oslo + HK** | Endring |
|---|---|---|---|---|---|---|---|---|---|---|
| Jan–mai 27 | – | – | 0 | 0 | 0 | 0 | 0 | **0** | 2,0–8,0 | Medisinsk direktør er signert og starter senest mai (i HK). Tekstgodkjenning kjøpes på timebasis til da (notat 08 §5.4: 0,08 MNOK) |
| Jun 27 | – | – | 1 | 0 | 0 | 0 | 0 | **1,0** | 9,0 | Klinikksjef |
| Jul 27 | – | – | 1 | 0 | 0 | 0 | 0 | **1,0** | 10,0 | |
| Aug 27 | – | – | 1 | 1 | 0 | 0 | 0 | **2,0** | 11,0 | Ledende sykepleier |
| Sep 27 | – | – | 1 | 5 | 2,5 | 2,0 | 3,0 | **7,75 (snitt)** | 16,75 | Klinisk stab 15.9 (13,5 fra da): opplæring og pilot på ansatte |
| Okt 27 | pilot | 400 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 22,5 | Pilot med 400 målinger |
| Nov 27 | 25,0 % | 336 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 22,5 | Åpning 1.11. Med medisinsk direktør: 14,5 i klinikken |
| Des 27 | 28,6 % | 384 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 22,5 | |
| Jan 28 | 32,3 % | 433 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 23,0 | |
| Feb 28 | 35,9 % | 482 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 23,0 | |
| Mar 28 | 39,6 % | 531 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 24,0 | |
| Apr 28 | 43,2 % | 580 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 24,0 | |
| Mai 28 | 46,8 % | 628 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 24,0 | Beslutning om sykepleier nr. 6 (oppsigelsestid) |
| Jun 28 | 50,5 % | 677 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 24,0 | |
| Jul 28 | 54,1 % | 508 | 1 | 5 | 2,5 | 2,0 | 3,0 | **13,5** | 24,0 | Ferieavvikling. Vikarpool |
| Aug 28 | 57,7 % | 775 | 1 | 5,3 | 2,5 | 2,0 | 3,0 | **13,8** | 24,3 | Sykepleier nr. 6 starter (behov over 5,0) |
| Sep 28 | 61,4 % | 824 | 1 | 5,7 | 2,5 | 2,0 | 3,0 | **14,2** | 24,7 | |
| Okt 28 | 65,0 % | 872 | 1 | 6,0 | 2,6 | 2,0 | 3,0 | **14,6** | 25,1 | Legebehovet passerer 2,5 (ny bistilling) |
| Nov 28 | 65,0 % | 872 | 1 | 6,0 | 2,6 | 2,0 | 3,0 | **14,6** | 25,1 | Driftsår 2 (75 % i snitt) |
| Des 28 | 66,8 % | 897 | 1 | 6,2 | 2,6 | 2,1 | 3,0 | **14,9** | 25,4 | |
| Jan 29 | 68,6 % | 921 | 1 | 6,4 | 2,7 | 2,1 | 3,0 | **15,2** | 32,1 | |
| Feb 29 | 70,5 % | 946 | 1 | 6,5 | 2,8 | 2,2 | 3,0 | **15,5** | 32,4 | |
| Mar 29 | 72,3 % | 970 | 1 | 6,7 | 2,8 | 2,2 | 3,0 | **15,8** | 32,7 | |
| Apr 29 | 74,1 % | 994 | 1 | 6,9 | 2,9 | 2,3 | 3,0 | **16,1** | 33,0 | Stasjon +0,5 (se 5.3) |
| Mai 29 | 75,9 % | 1 019 | 1 | 7,0 | 3,0 | 2,3 | 3,0 | **16,4** | 34,3 | Sykepleier nr. 7 |
| Jun 29 | 77,7 % | 1 043 | 1 | 7,2 | 3,1 | 2,4 | 3,0 | **16,7** | 34,6 | |
| Jul 29 | 79,5 % | 747 | 1 | 5,2 | 2,5 | 2,0 | 3,0 | **13,7** | 31,6 | Modellen skalerer FTE med juli-volumet. I praksis er dette ferieavvikling, ikke færre ansatte |
| Aug 29 | 81,4 % | 1 092 | 1 | 7,5 | 3,2 | 2,5 | 3,0 | **17,2** | 35,1 | Sykepleier nr. 8 (deltid først) |
| Sep 29 | 83,2 % | 1 395 | 1 | 9,6 | 4,1 | 3,2 | 3,0 | **20,9** | 38,8 | Suite nr. 5 og ekstra stasjonsplass i fleksrommet |
| Okt–des 29 | 85,0 % | 1 426 | 1 | 9,8 | 4,2 | 3,3 | 3,0 | **21,3** | 39,2–40,2 | Moden drift med 5 suiter |

Utnyttelsen fra september 2029 er regnet mot 4 suiter i modellen. Målingene inkluderer suite nr. 5.

**Avstemming:**
- Ved åpning er det 13,5 FTE i klinikken pluss medisinsk direktør (14,5) og 8 andre i HK, til sammen 22,5. Det stemmer med BESLUTNINGER §6.
- Snittet for Oslo og HK i 2028 er ca. 24 FTE. Fra august 2028 kommer pop-up-kretsen i tillegg, med 4,6 FTE i aktive måneder. Konsernet har derfor 30,0 FTE ved utgangen av 2028. Tallene for Vika og Bergen fra 2029 står i 5.4.
- Minimumsbemanningen dekker volumet lenge. For sykepleiere holder den opp til ca. 54 % utnyttelse, for leger til ca. 63 % og for stasjonen til ca. 65 %. Vertene trenger aldri mer enn 3,0 FTE i modellen. Bemanningen over minimum i 2028 er derfor i snitt bare ca. 0,4 FTE, nesten bare sykepleiere fra august.
- Med 4 suiter ved 85 % er behovet ca. 17,5 FTE i årssnitt (BESLUTNINGER §4):

  | Rolle | FTE |
  |---|---|
  | Sykepleiere | ca. 7,7 |
  | Leger | ca. 3,3 |
  | Verter | 3,0 |
  | Bioingeniører/helsesekretærer | ca. 2,6 |
  | Klinikksjef | 1 |

  Toppmåneden er 17,8. Suite nr. 5 gir 21,3 FTE fra oktober 2029: 9,8 sykepleiere, 4,2 leger, 3,3 på stasjonen, 3,0 verter og 1 klinikksjef.

### 5.3 Triggere for nye stillinger

Hver stilling utløses når **booket utnyttelse 6 uker fram** har ligget over terskelen i 4 uker på rad. Klinikksjef foreslår, og CEO og medisinsk direktør godkjenner. Sykepleiere har ofte 3 måneders oppsigelsestid, så rekrutteringen starter ved terskel minus 10 prosentpoeng. Tersklene er der modellens behov passerer bemanningen vi har.

| Stilling | Terskel | Hvorfor | Base (modell) |
|---|---|---|---|
| Sykepleier nr. 6 | ≥ 54 % | 5,0 sykepleiere dekker ca. 725 målinger per måned (45 min + 15 % tap). Med 2 sykepleiere per skift går 2 suiter, som er ca. 50 % av kapasiteten | Aug. 2028 (v1.0: apr. 2028) |
| Lege, bistillinger på +0,2–0,5 | ≥ 63 %, deretter løpende | Legebehovet er målinger × 22 min / 60 / 125 t, uten planleggingstap. 2,5 FTE dekker ca. 850 målinger per måned, som er ca. 63 % av kapasiteten med 4 suiter. Medisinsk direktørs kliniske andel (ca. 0,5) ligger i HK og er reserve for topptimer og oppfølging | Okt. 2028 (2,6). Ca. 3,0 i mai 2029 og 4,2 med suite nr. 5 |
| Bioingeniør/helsesekretær +0,5 | ≥ 74 % | Modellbehovet passerer 2,25 FTE. Stasjonen skal være bemannet i alle åpningstimer, og det krever ca. 2,5 FTE (kap. 7.2). Til da dekker vikarpoolen lørdag og fredag kveld | Apr. 2029 (v1.0: mai 2028) |
| Sykepleier nr. 7 og 8 | ≥ 70 % / ≥ 80 % | 3 sykepleiere per skift + kveldstopp (kap. 7.3). Startes som deltid og økes i takt med behovet | Modellbehov 7,0 i mai 2029 og 7,5 i aug. 2029 |
| Suite nr. 5: +2 sykepleiere, +0,8 lege, +0,7 stasjon | Beslutning i styret våren 2029 | Suite nr. 5 åpner i sep. 2029, og felles målestasjon får da en ekstra plass i fleksrommet (BESLUTNINGER §4). Med 5 suiter kommer det en kunde til stasjonen ca. hvert 9. minutt | Sep. 2029 |
| Vert ut over 3,0 FTE | Tidsstudien viser mer enn 14 min per kunde | 3,0 FTE dekker ca. 17 min per kunde med 4 suiter og ca. 14 min med 5 suiter ved 85 %. Det forutsetter digital innsjekk (12 min) | Ikke i Base |
| Ekstra helsesekretær i topptimene (+1,0) med 4 suiter | Tidsstudien viser > 11 min per kunde på stasjonen | Se kap. 6.3 | Avklares i pilot |

**Nedtrapping:** Hvis utnyttelsen faller under terskelen, stopper vi nyansettelser og bruker naturlig avgang og vikarpoolen. Vi bruker ikke midlertidige ansettelser for å dekke varige behov (aml. § 14-9).

### 5.4 Hovedkontoret og konsernet per år, 2027–2033

Tabellen viser HK-årsverk i finansmodellen (Base). Hver rolle ansettes fra startdatoen og vises som årssnitt. 2032–2033 ligger på 2031-nivå, uten nye roller. Landssjefene ansettes 12 måneder før første klinikk i et nytt land. Stavanger får ingen landssjef. Roller merket * ansettes ikke i Nedside, fordi utrullingen der stopper ved portene.

| Rolle | Start | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 |
|---|---|---|---|---|---|---|---|---|
| CEO (founder) | jan. 2027 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Medisinsk direktør | mai 2027 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| CTO | jan. 2027 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Utviklere (inkl. data/KI) | feb. 2027 | 3 | 3 | 4 | 5 | 5 | 5 | 5 |
| Produktdesigner | feb. 2027 | 1 | 1 | 1 | 1,5 | 1,5 | 1,5 | 1,5 |
| Markedssjef | mar. 2027 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Growth og innhold* | 2030 | – | – | – | 1 | 1 | 1 | 1 |
| Kundeservice | jul. 2027 | 1 | 1 | 2 | 2 | 3 | 3 | 3 |
| B2B-salg (første selger fra mars 2028, øvrige* fra 2029) | mar. 2028 | – | 1 | 1,5 | 2 | 2,5 | 2,5 | 2,5 |
| Kvalitet og regulatorisk (ISO 13485/MDR) | jan. 2028 | – | 0,5 | 1 | 1,5 | 1,5 | 1,5 | 1,5 |
| CFO/COO* | 2029 | – | – | 1 | 1 | 1 | 1 | 1 |
| People/HR* | 2029 | – | – | 0,5 | 1 | 1 | 1 | 1 |
| Utrulling og etablering, prosjektleder* | 2029 | – | – | 1 | 1 | 1 | 1 | 1 |
| Sentral hudlege-hub (telemedisin)* | 2029 | – | – | 0,4 | 0,8 | 1 | 1 | 1 |
| Krino Academy (opplæring)* | 2029 | – | – | 0,5 | 1 | 1 | 1 | 1 |
| Landssjefer (Danmark fra mai 2029, Finland fra nov. 2029) | 2029 | – | – | 2 | 2 | 2 | 2 | 2 |
| **Sum HK ved årsslutt** | | **9,0** | **10,5** | **18,9** | **23,8** | **25,5** | **25,5** | **25,5** |
| Klinikker ved årsslutt | | 13,5 | 19,5 | 48,3 | 93,3 | 116,2 | 126,0 | 128,3 |
| **Konsernet ved årsslutt** | | **22,5** | **30,0** | **67,2** | **117,1** | **141,7** | **151,5** | **153,8** |

Klinikklinjen er differansen mellom konsernet og HK i modellen. Den omfatter Majorstuen og pop-up-kretsen (4,6 FTE i aktive perioder), og fra 2029 også nye klinikker. Disse starter på 13,5 FTE og går mot ca. 17,8 FTE når de er modne. Lønnsbudsjettene står i 8.1.

---

## 6. Kapasitet og regnestykket bak bemanningen

### 6.1 Slot og flyt (BESLUTNINGER §§ 2 og 4)

| Ledd | Minutter | Hvem |
|---|---|---|
| Suite-slot | 45: 5 omkledning, 30 målinger, 5 påkledning og rengjøring, 5 buffer | Én sykepleier per suite i drift |
| Felles stasjon | ca. 15 per kunde: ca. 12 med kunden, resten til prøvehåndtering | Bioingeniør eller helsesekretær |
| Lege | 22: 2 forberedelse og godkjenning av signalrapporten som plattformen har ferdigstrukturert (legen godkjenner alt), 20 samtale. Legen ser de flaggede verdiene fortløpende under målingen | Lege i Signalrommet |
| Vert | 12 per kunde: velkomst, omvisning, te og utsjekk. Innsjekk med BankID, samtykker og betaling er gjort i appen på forhånd, og garderobeskapene er selvbetjente | Vert |
| Teoretisk kapasitet | 4 suiter × 15 oppstarter per hverdag og 7 på lørdag = 82 per suite per uke, 328 per uke, ca. 16 200 per år over 49,5 uker. BESLUTNINGER bruker ≈ 16 100 (avrundet for helligdager). Med suite nr. 5 (fra sep. 2029) er kapasiteten ca. 20 100 | – |

Suitestartene forskyves med ca. 11 minutter (:00, :11, :22, :34), slik at stasjonen og Signalrommene får jevn belastning. Med 5 suiter er forskyvningen ca. 9 minutter.

### 6.2 Legen er den første flaskehalsen

- En lege kan ta 60 / 22 = **2,7 kunder per time**.
- To suiter i 45-minutters takt gir 2,67 kunder per time. Én lege på vakt kan derfor betjene 2 suiter i full takt, men med bare ca. 1 minutt slakk i timen. Forsinkelser tas igjen i neste time eller av lege nr. 2 i topptimene.
- Med én lege i alle åpningstimer er maks ca. 58 % av den teoretiske kapasiteten (2,7 × 69,5 t × 49,5 uker ≈ 9 400 målinger).
- Ved full drift med 4 suiter trengs ca. 117 legeminutter i timen (5,3 oppstarter × 22), altså ca. 2 leger samtidig. Med 5 suiter trengs ca. 147 minutter, altså ca. 2,5 leger. Begge deler passer med 3 Signalrom (BESLUTNINGER §4).
- Legetiden er den viktigste driveren for lønnsomheten. Med 30 legeminutter i stedet for 22 faller klinikk-EBITDA for Oslo i moden drift fra 9,35 til 6,8 MNOK (finansmodellen, sensitivitet 2). Tidsstudien i piloten måler derfor legetiden separat (`MALEPROTOKOLL.md` §8).
- Oppfølgingen i 12 måneder (telefon eller video, alvorlige funn og panelsvar) er ikke med i de 22 minuttene. Den finansieres av posten «inkludert oppfølging» på 100 kr per måling (BESLUTNINGER §4). Det tilsvarer ca. 5 legeminutter (1 230 kr per produktiv time, notat 06 §5.1).

### 6.3 Stasjonen er en mulig flaskehals over ca. 70 %

Med 4 suiter i full drift kommer det en kunde til stasjonen ca. hvert 11. minutt. Hvis stasjonstiden med kunden er mer enn ca. 11 minutter, trengs det 2 personer i topptimene. 2,5–2,6 FTE dekker 1 person i alle åpningstimer, men ikke 2 i topptimene. Når suite nr. 5 åpner (sep. 2029), kommer det en kunde ca. hvert 9. minutt. Felles målestasjon får da en ekstra plass i fleksrommet (BESLUTNINGER §4), og modellen gir 3,2–3,3 FTE på stasjonen. Det dekker 2 personer i topptimene. **Tidsstudien i piloten (okt. 2027) skal derfor måle stasjonstiden separat** (se `MALEPROTOKOLL.md` §8). Hvis den er mer enn 11 minutter, legger vi inn en helsesekretær i topptimene fra ca. 70 % utnyttelse. Det tilsvarer ca. 1,0 FTE eller ca. 0,7 MNOK med helsesekretærlønn på 550 000 kr (notat 06 §4.1) × 1,28.

---

## 7. Vaktplan for en typisk uke

### 7.1 Skifttyper og arbeidstidsregler

| Skift | Tid | Lengde | Bruk |
|---|---|---|---|
| **T** (tidlig) | 07:15–14:00 | 6 t 45 min | Oppstart og morgenkontroller kl. 07:15–07:30. Første kunde kommer kl. 07:30 |
| **S** (sen) | 13:30–20:15 | 6 t 45 min | Overlevering kl. 13:30–14:00. Siste kunde går før kl. 20:00, og lukking skjer kl. 20:00–20:15 |
| **L** (lørdag) | 08:45–16:15 | 7 t 30 min | Åpent kl. 09–16 |
| **P** (topp) | 07:15–11:15 eller 16:00–20:15 | 4 t / 4 t 15 min | Bedriftsmorgener og kveldstopp. Typisk for deltid og bistilling |

- **Ukesnorm:** 37,5 timer (vår policy, notat 06 §6.2). En heltidsstilling er for eksempel 4 T/S-skift + 1 L-skift + 3 timer fag, opplæring og administrasjon, eller 5 T/S-skift + 3,75 timer fag. Lørdag går annenhver uke for heltidsansatte. Deltidsansatte og bistillinger kan ha faste lørdager.
- **Pauser:** 30 minutter per skift. Pausen regnes som arbeidstid fordi de ansatte ikke kan forlate klinikken fritt (aml. § 10-9 (1)). Pausene legges som sperrede slots i bookingen, slik at minimumsbemanningen holdes.
- **Hvile:** Vi setter aldri opp S-skift etterfulgt av T-skift. Det sikrer minst 11 timers døgnhvile og 35 timers ukehvile (aml. § 10-8, notat 06 §6.2).
- **Ingen nattarbeid:** Alle er ute før kl. 21 (aml. § 10-11). Søndag er stengt (aml. § 10-10).
- **Overtid:** Overtid er unntaket. Det gir 40 % tillegg (aml. § 10-6), og vi budsjetterer en buffer på 3 % (notat 06 §10.5).
- **Vakthavende:** Ledende sykepleier eller en erfaren sykepleier er vakthavende på S- og L-skift. Klinikksjef jobber kl. 08–16 på hverdager. Medisinsk direktør eller en utpekt lege er faglig bakvakt på telefon i åpningstiden.

### 7.2 Nivå A: åpning, november 2027–juli 2028 (13,5 FTE + medisinsk direktør, 2 suiter i drift)

**Bemanning per tidsrom, hverdager:**

| Tidsrom | Suiter i drift | Sykepleiere (1 per suite) | Leger i Signalrom | Stasjon | Verter |
|---|---|---|---|---|---|
| 07:15–07:30 | Oppstart og kontroller | 2 | 1 | 1 | 1 |
| 07:30–11:15 | 2 | 2 | 1 (tir–tor: 2, medisinsk direktør) | 1 | 1 |
| 11:15–13:30 | 2 | 2 | 1 | 1 | 1 |
| 13:30–14:00 | 2 + overlevering | 4 | 2 | 2 | 2 |
| 14:00–16:00 | 2 | 2 | 1 | 1 | 1 |
| 16:00–20:00 | 2 | 2 | 1 (ons: 2, bistilling) | 1 | 2 (man–tor), 1 (fre) |
| 20:00–20:15 | Lukking | 2 | 1 | 1 | 1 |

**Lørdag kl. 08:45–16:15:** 2 suiter, 2 sykepleiere, 1 lege, 1 på stasjonen og 1 vert.

**Ukeplan, antall skift per rolle:**

| Rolle | Man | Tir | Ons | Tor | Fre | Lør | Timer per uke | FTE-behov (× 49,5 / 1 500) | Planlagt FTE |
|---|---|---|---|---|---|---|---|---|---|
| Sykepleiere | 2T + 2S | 2T + 2S | 2T + 2S | 2T + 2S | 2T + 2S | 2L | 150 | 4,95 | 5,0 |
| Leger | 1T + 1S | 1T + 1S + P (med. dir.) | 1T + 1S + P (med. dir.) + P kveld | 1T + 1S + P (med. dir.) | 1T + 1S | 1L | 91 | 3,0 | 2,5 + 0,5 (med. dir.) |
| Stasjon | 1T + 1S | 1T + 1S | 1T + 1S | 1T + 1S | 1T + 1S | 1L | 75 | 2,5 | 2,0 + vikarpool (se under) |
| Verter | 1T + 1S + P | 1T + 1S + P | 1T + 1S + P | 1T + 1S + P | 1T + 1S | 1L | 92 | 3,0 | 3,0 |
| Klinikksjef | 08–16 | 08–16 | 08–16 | 08–16 | 08–16 | – | 37,5 | – | 1,0 |

**Avvik fra minimumsbemanningen:** Stasjonen trenger ca. 2,5 FTE for å være bemannet i alle åpningstimer, men minimumsbemanningen gir 2,0. Lørdag og fredag kveld (ca. 14 timer i uka) dekkes derfor av timelønnede bioingeniører eller helsesekretærer i vikarpoolen. Det varer til stasjonen får +0,5 (Base: apr. 2029, kap. 5.3).

Vikarpoolen finansieres av bufferen for vikar og overtid på 3 % av klinikklønnen. I modellen er bufferen ca. 0,44 MNOK per år ved åpning. Kostnaden er ca. 690 timer per år (49,5 uker × 14 t) × 369 kr/t (720 000 kr / 1 950 t) × 1,36 (timelønnet, notat 06 §5.1) ≈ 0,35 MNOK per år. Det bruker det meste av bufferen. Klinikksjef følger derfor fravær og vikarbruk hver måned. Holder ikke bufferen, ansetter vi +0,5 tidligere. Det koster ca. 0,5 MNOK per år.

### 7.3 Nivå C: moden drift med 4 suiter, 2029 (ca. 17,5 FTE, 3–4 suiter i drift)

| Tidsrom (hverdager) | Suiter i drift | Sykepleiere | Leger i Signalrom | Stasjon | Verter |
|---|---|---|---|---|---|
| 07:15–11:15 (bedriftsmorgen) | 3 | 3 | 2 (tir–tor: medisinsk direktør), 1 (man, fre) | 1 (+1 hvis tidsstudien krever det) | 1 |
| 11:15–16:00 | 2 | 3 (pauser, rengjøring og kontroller) | 1 | 1 | 1 |
| 16:00–20:00 (kveldstopp) | 4 (man–tor), 3 (fre) | 4 / 3 | 2 | 1 (+1) | 2 (man–tor), 1 (fre) |
| Lørdag 08:45–16:15 | 3 | 3 | 2 | 1 | 1 |

| Rolle | Skift per uke | Timer per uke | FTE-behov | BESLUTNINGER §4 / modell |
|---|---|---|---|---|
| Sykepleiere | 3T + 3S per hverdag, P kveld man–tor, 3L | 242 | 8,0 | ca. 7,7 |
| Leger | 1T + 1S per hverdag, P kveld man–tor, 2L. P morgen tir–tor tas av medisinsk direktør | 99,5 | 3,3 | ca. 3,3 + medisinsk direktør (ca. 0,5 klinisk, i HK) |
| Stasjon | 1T + 1S per hverdag, 1L | 75 | 2,5 | ca. 2,6 |
| Verter | 1T + 1S per hverdag, P kveld man–tor, 1L | 92 | 3,0 | 3,0 |
| Klinikksjef | hverdager | 37,5 | 1,0 | 1 |

Med denne planen er ca. 80–85 % av den teoretiske suitekapasiteten bemannet. Det matcher 85 % fra driftsår 3. Summen er ca. 17,8 FTE. Modellen har 17,5 FTE i årssnitt, fordi juli trekker snittet ned. Verter trenger ikke flere skift enn ved åpning, fordi innsjekk og betaling er digitale (12 min per kunde).

Suite nr. 5 (sep. 2029) gir 21,3 FTE i modellen (BESLUTNINGER §4):
- ca. +2 sykepleiere (til 9,8)
- ca. +0,8 lege (til 4,2)
- ca. +0,7 på stasjonen (til 3,3), med en ekstra stasjonsplass i fleksrommet
- ingen nye verter

### 7.4 Signalrommene

- **Nivå A:** Signalrom 1 brukes av legen på vakt. Signalrom 2 brukes av lege nr. 2 i topptimene og ellers til oppfølging på video. Signalrom 3 er fleks: hudlegetime, Bedrift og samtale om PSA.
- **Nivå C:** 2 Signalrom er i drift i topptimene. Det tredje brukes til oppfølging og hudlegetimer. Med suite nr. 5 trengs ca. 2,5 leger i kveldstoppen, og da brukes alle 3 rommene.
- Rommene bookes som ressurs. En time kan ikke bookes uten ledig lege og ledig Signalrom 50 minutter etter suitestart.

---

## 8. Lønnsbånd og goder

### 8.1 Lønnsbånd 2027 (grunnlønn ved 100 %, før tillegg)

Budsjettet er BESLUTNINGER §4 der det finnes. Spennet følger ellers notat 06 §4.3. **Toppen av båndet er det høyeste vi kan tilby uten godkjenning fra CEO og styret. Stillingsannonser lover aldri mer enn båndet.** Lønnsveksten er 4 % i året (BESLUTNINGER §4).

| Rolle | Bånd (kr) | Budsjett (kr) | Kilde | Merknad |
|---|---|---|---|---|
| Medisinsk direktør | 1 550 000–1 950 000 | **1 750 000** + opsjoner | BESLUTNINGER §4, notat 06 §4.3 | |
| Lege (100 %, deltid pro rata) | 1 200 000–1 550 000 | **1 350 000** | BESLUTNINGER §4, notat 06 §4.3 | Bistilling på timebasis: 1 350 000 / 1 950 t ≈ 692 kr/t + tillegg og feriepenger |
| Klinikksjef | 850 000–950 000 | **900 000** | BESLUTNINGER §4 | Notat 06 anbefalte 950 000. Smalere bånd gir rekrutteringsrisiko, se kap. 11 |
| Ledende sykepleier | 740 000–850 000 | **790 000** | BESLUTNINGER §4, notat 06 §4.3 (teamleder) | Ett tillegg på 70 000 kr per klinikk over sykepleierlønnen (720 000). Tillegget ligger i finansmodellen fra v1.3, ca. 0,1 MNOK per klinikk per år, se kap. 9 |
| Sykepleier | 670 000–780 000 | **720 000** | BESLUTNINGER §4, notat 06 §4.3 | Over minstesatsene i NHO Geneo–NSF (542 520–643 500 kr fra 1.5.2026, notat 06 §4.2) |
| Bioingeniør | 670 000–780 000 | **720 000** | BESLUTNINGER §4 | |
| Helsesekretær | 550 000–620 000 | (innenfor 720 000) | SSB-snitt 550 000 (notat 06 §4.1) | Under budsjettet per stilling |
| Vert | 490 000–550 000 | **520 000** | BESLUTNINGER §4 | Notat 06 hadde 590 000. Ligger under SSB-snittet for resepsjonister (50 020 kr/mnd), se kap. 11 |
| Kundeservice | 580 000–660 000 | 620 000 | notat 06 §4.3 | |
| CEO | 1 200 000–1 700 000 | 1 400 000 | notat 06 §4.3 | Eier aksjer |
| CTO | 1 250 000–1 600 000 | 1 400 000 + opsjoner | notat 06 §4.3 | |
| Fullstack-utvikler (senior) | 950 000–1 200 000 | 1 050 000 + opsjoner | notat 06 §4.3 | |
| Produktdesigner | 800 000–1 000 000 | 900 000 | notat 06 §4.3 | |
| Markedssjef | 900 000–1 150 000 | 1 000 000 | notat 06 §4.3 | |
| B2B-selger (2028) | settes før utlysning | ca. 850 000 (2027-nivå) | notat 06 §10.3 (919 000 i 2029 / 1,08) | Provisjon vurderes. Ingen provisjon per måling hos klinisk personell |
| Kvalitet og regulatorisk (2028) | settes før utlysning | ca. 900 000 (2027-nivå) | notat 06 §10.3 (973 000 / 1,08) | 0,5 FTE |
| CFO/COO (2029) | settes før utlysning | 1 250 000 (2027-nivå) | finansmodellen | |
| Landssjef Danmark og Finland (2029) | settes før utlysning | 1 200 000 (Norge-nivå, justert med lønnsindeks per land) | finansmodellen | Ansettes 12 mnd før første klinikk i landet |
| People/HR, prosjektleder utrulling, Growth (2029–2030) | settes før utlysning | 850 000 / 1 100 000 / 1 000 000 | finansmodellen | |
| Hudlege-hub og Krino Academy (2029) | settes før utlysning | 1 550 000 / 790 000 | finansmodellen | |

### 8.2 Sosiale kostnader og overhead

- I budsjettet bruker vi **faktor 1,28** på grunnlønn (BESLUTNINGER §4). Den dekker AGA 14,1 %, netto feriekostnad, pensjon, forsikring og øvrig.
- Skiftroller får i tillegg ca. 7 % i kvelds- og lørdagstillegg (notat 06 §6.3). Med åpningstidene i BESLUTNINGER blir det (15 kveldstimer × 20 % + 7 lørdagstimer × 25 %) / 69,5 = 6,8 %. Finansmodellen bruker 7 % for skiftroller (ikke klinikksjef). I tillegg kommer en buffer for vikar og overtid på 3 % av klinikklønnen.
- G er 136 549 kr fra 1.5.2026. 7,1 G = 969 498 kr og 12 G = 1 638 588 kr (notat 06 §5).

### 8.3 Pensjon (OTP)

**5 % av lønn fra 0 til 12 G, + 10 % av lønn mellom 7,1 G og 12 G** (BESLUTNINGER §4, notat 06 §5). Minstekravet er 2 %.

| Lønn | Innskudd per år | Andel av lønn |
|---|---|---|
| Sykepleier/bioingeniør 720 000 | 36 000 | 5,0 % |
| Vert 520 000 | 26 000 | 5,0 % |
| Utvikler 1 050 000 | 60 550 | 5,8 % |
| Lege 1 350 000 | 105 550 | 7,8 % |
| Medisinsk direktør 1 750 000 | 148 838 | 8,5 % |

Maksimalsatsene i innskuddspensjonsforskriften verifiseres med pensjonsleverandør før avtale (notat 06 §12).

### 8.4 Tillegg

| Tillegg | Sats | Gjelder | Kilde |
|---|---|---|---|
| Kveld (kl. 17–21) | **+20 %** av timelønn (minst 60 kr/t) | Alle i skift | notat 06 §6.3 |
| Lørdag | **+25 %** av timelønn | Alle i skift | notat 06 §6.3 |
| Overtid | +40 % | Pålagt overtid | aml. § 10-6 |
| Søndag og helligdag | – | Stengt | BESLUTNINGER §4 |

Prisen til kunden er den samme på kveld og lørdag (notat 07 §7.5). Tillegget er en personalkostnad, ikke en pris.

### 8.5 Opsjoner (sktl. § 5-14)

- **Hvem:** Medisinsk direktør, CTO, klinikksjef, markedssjef, ledende sykepleier, de første utviklerne og designeren, og alle leger (notat 06 §8). Vi tildeler bredt og tidlig, før selskapet passerer grensene (notat 11 §7.4).
- **Hvor:** Krino Group AS. At ordningen kan brukes for ansatte i datterselskapene, verifiseres med revisor.
- **Vilkår vi må holde oss innenfor (notat 11 §7.4):** maks 150 årsverk, balansesum maks 200 MNOK, driftsinntekter maks 80 MNOK og selskapet yngre enn 12 år. Tildelingen er maks 3 MNOK per ansatt og 60 MNOK per selskap. Den ansatte må jobbe minst 25 t/uke og eie maks 5 %. Driftsinntektsgrensen kan nås med 2–3 klinikker (notat 11 §7.4).
- **Struktur (forslag):** 4 års opptjening med 1 års cliff. Størrelsen på poolen fastsettes av styret ved seed tranche 1. Vilkårene står skriftlig i hver avtale.
- Leger i deltid under 25 t/uke faller utenfor § 5-14. For dem vurderer vi en ordinær ordning eller et annet incitament med revisor.

### 8.6 Andre goder

| Gode | Innhold | Kilde |
|---|---|---|
| Ferie | 5 uker (feriepenger 12 %) | notat 06 §5 |
| Forsikring | Lovpålagt yrkesskadeforsikring (500–1 500 kr per ansatt). Gruppeliv vurderes | notat 06 §5 |
| Bedriftshelsetjeneste | Påkrevd for helse og sosial (forskrift § 13-1), 20 000–50 000 kr per år | notat 02 §2.12 |
| Hepatitt B-vaksine | Tilbys alle som tar blodprøver | notat 02 §2.7 |
| Kurs for leger | 30 000 kr per år per lege. Ukentlig fagmøte med hudlege og kardiolog | notat 06 §8 |
| Forskningstid | Inntil 10 % for leger som vil forske (UiO/OUS) | notat 06 §8 |
| Fleksibilitet for leger | 20–100 % stilling. Vaktene velges i app innenfor rammen. Ingen legevakt, ingen liste | notat 06 §8 |
| Uniform | Polarnatt i strikk og bomull, gravert navneskilt | brandplattform §10 |
| Følgeperson og kroppsmåling | Ansatte kan *frivillig* delta i piloten på ansatte (opplæring). Journalen deres er sperret for kolleger (hpl. § 21 om snoking). Den skattemessige behandlingen avklares med revisor | notat 02 §3 #12 |

---

## 9. Lønnskost ved åpning (14,5 + 8 FTE, 2027-lønn)

Beregningen følger finansmodellen. For skiftrollene er den grunnlønn × 1,07 (skifttillegg) × 1,28. Klinikksjef har ikke skifttillegg. I tillegg kommer 3 % buffer for vikar og overtid på klinikklønnen. For HK og medisinsk direktør er den grunnlønn × 1,28.

| Rolle | FTE | Grunnlønn | Kostnad (MNOK/år) |
|---|---|---|---|
| Leger | 2,5 | 1 350 000 | 4,62 |
| Klinikksjef | 1,0 | 900 000 | 1,15 |
| Sykepleiere (inkl. ledende) | 5,0 | 720 000 | 4,93 |
| Bioingeniører/helsesekretærer | 2,0 | 720 000 | 1,97 |
| Verter | 3,0 | 520 000 | 2,14 |
| Buffer for vikar og overtid (3 %) | | | 0,44 |
| Tillegg ledende sykepleier (790 000 mot 720 000, ikke eget årsverk) | | 70 000 | 0,09 |
| **Sum klinikk (finansmodellen)** | **13,5** | | **15,35** |
| Medisinsk direktør (HK i modellen) | 1,0 | 1 750 000 | 2,24 |
| **Sum klinikk inkl. medisinsk direktør** | **14,5** | | **17,59** |
| CEO, CTO | 2,0 | 1 400 000 | 3,58 |
| Utviklere | 3,0 | 1 050 000 | 4,03 |
| Produktdesigner | 1,0 | 900 000 | 1,15 |
| Markedssjef | 1,0 | 1 000 000 | 1,28 |
| Kundeservice | 1,0 | 620 000 | 0,79 |
| **Sum HK ekskl. medisinsk direktør** | **8,0** | | **10,84** |
| **Totalt** | **22,5** | | **28,43** |

Summene er regnet før avrunding. Det årlige lønnsnivået ved åpning er dermed ca. 28,4 MNOK. I v1.0 sto det 28,06 MNOK, men da ble faktoren 1,071 brukt også for klinikksjef og kundeservice, og det var ingen vikarbuffer. Ledende sykepleier lønnes etter båndet (790 000 kr, BESLUTNINGER v1.3 §4 og §12 #29). Modellen fører det som et tillegg på 70 000 kr per fast klinikk med faktor 1,28, uten skifttillegg og vikarbuffer, fra august 2027. Det er ca. 0,09 MNOK per år ved åpning og 0,10 MNOK i Oslo i 2030 (finansmodellen v1.3).

Lønn før åpning (jan.–okt. 2027) er 11,5 MNOK i modellen: HK 9,1 MNOK (inkl. medisinsk direktør fra mai) og klinikk 2,4 MNOK. Notat 08 §2.1 hadde 12,1 MNOK.

---

## 10. Rekrutteringsplan

### 10.1 Tidslinje

| Rolle | Søk og kanal | Utlysning | Intervju og case | Signert | Start | Merknad |
|---|---|---|---|---|---|---|
| Medisinsk direktør | Headhunter + CEO-nettverk | Pågår | Des. 2026 | **Des. 2026–jan. 2027** | Senest mai 2027 | BESLUTNINGER §6. Seed T1 krever signert medisinsk direktør (notat 09 §2.5) |
| CTO | LinkedIn, nettverk, eventuelt headhunter | Des. 2026 | Des. 2026 | Des. 2026–jan. 2027 | Jan. 2027 | Modellen har CTO fra jan. 2027 |
| Fullstack-utviklere (3) | LinkedIn, Finn, fagmiljøer og meetups, referanser fra teamet | Des. 2026 | Des.–jan. | Jan. 2027 | Feb. 2027 | Modellen har alle tre fra feb. 2027 (v1.0: feb.–mar.). Kort oppsigelsestid bør prioriteres. Frilans dekker eventuell overgang |
| Produktdesigner | LinkedIn, portefølje | Des. 2026 | Jan. | Jan. 2027 | Feb. 2027 | Modellen har designer fra feb. 2027 (v1.0: mar.) |
| Markedssjef | LinkedIn, Finn | Jan. 2027 | Jan.–feb. | Feb. 2027 | Mar. 2027 | Må være på plass før betalingsvilje-studien |
| Medisinsk faglig råd (4 medlemmer) | Nettverket til medisinsk direktør | – | Feb.–apr. 2027 | Apr. 2027 | Mai 2027 | Allmennlege, kardiolog, dermatolog og etiker (notat 02 §2.9). Honorar avtales |
| Klinikksjef | Headhunter | Feb. 2027 | Mar. | Mar. 2027 | Jun. 2027 | 3 måneders oppsigelse |
| Leger (5–6 personer, 2,5 FTE) | Tidsskriftet, Finn, LinkedIn, medisinsk direktørs nettverk og fagmøter | Apr. 2027 | Apr.–jun. | **≥ 4 signert innen mai 2027** | 15.9.2027 | Notat 09 §2.5 knytter seed T2 til ≥ 4 signerte leger. BESLUTNINGER §7 utløser T2 på tillatelse og 10 000 på ventelisten. Vi holder likevel målet om 4 leger. Bistilling avklares med hovedarbeidsgiver |
| Ledende sykepleier | Finn, Sykepleien, LinkedIn | Mar. 2027 | Apr. | Mai 2027 | Aug. 2027 | |
| Sykepleiere (4) | Finn, Sykepleien, LinkedIn, referanser | Mai 2027 | Mai–jun. | Jun. 2027 | 15.9.2027 | Typisk 3 måneders oppsigelse |
| Bioingeniører/helsesekretærer (2) | Finn, Bioingeniøren, LinkedIn | Mai 2027 | Mai–jun. | Jun. 2027 | 15.9.2027 | |
| Verter (ca. 5 personer, 3 FTE) | Finn, LinkedIn, hotell- og serviceskoler | Jun. 2027 | Jun.–jul. | Aug. 2027 | 15.9.2027 | |
| Kundeservice | Finn | Apr. 2027 | Mai | Mai 2027 | Jul. 2027 | Modellen har kundeservice fra jul. 2027 (v1.0: sep.): venteliste, Grunnlegger-salg og pilotbooking |
| Hudlegepanel (2–3) | Medisinsk direktør | – | Apr.–jun. 2027 | Jul. 2027 | Sep. 2027 (pilot) | Askin/Dr.Dropin som reserve (notat 06 §7) |
| Øyelege-partner | Medisinsk direktør | – | Apr.–jun. 2027 | Jul. 2027 | Sep. 2027 | Tolkning av fundus, ca. 50 kr per måling (notat 05 §7) |
| Vikarpool (2–3 leger, 2–3 sykepleiere, 1–2 bioingeniører/helsesekretærer) | Søkere fra rundene over | – | Aug.–okt. 2027 | Okt. 2027 | Fra åpning | notat 06 §11 |
| Kvalitet og regulatorisk (0,5) | Finn, LinkedIn eller konsulent | Okt. 2027 | Nov. | Nov. 2027 | Jan. 2028 | |
| Sykepleier nr. 6 | Som over | Apr. 2028 | Apr.–mai | Mai 2028 | Aug. 2028 | Trigger, kap. 5.3 (v1.0: apr. 2028) |
| B2B-selger | LinkedIn, nettverk | Des. 2027 | Jan. 2028 | Jan. 2028 | Mar. 2028 | |
| Rollene for 2029 | Egen plan høsten 2028 | | | | 2029 | CFO/COO, People/HR, prosjektleder utrulling, hudlege-hub, Academy og utvikler nr. 4 fra jan. 2029. Landssjef Danmark fra mai 2029 og Finland fra nov. 2029 (kap. 5.4). Rollene som bare trengs for utrullingen, ansettes ikke hvis portene stopper den |

### 10.2 Prosess (alle stillinger)

1. Stillingsannonse fra `STILLINGSANNONSER.md`, kvalitetssikret av CEO. Klinisk tekst godkjennes av medisinsk direktør.
2. Strukturert intervju med samme spørsmål til alle. Klinikere får en case om pasientkommunikasjon («Hvordan forteller du at noe bør undersøkes?»).
3. Referanser (2) og **HPR-sjekk** for helsepersonell. HPR sjekkes igjen hvert år (notat 02 §4).
4. Skriftlig arbeidsavtale med 6 måneders prøvetid (aml. § 15-6), taushetserklæring (hpl. § 21) og stillingsandel.
5. Vi oppgir aldri lønn over båndet i kap. 8.1. Vi lover ikke opsjoner før styret har vedtatt programmet.

### 10.3 Budsjett

**1,2 MNOK i rekruttering i 2027** til headhunter (medisinsk direktør og klinikksjef), annonser og employer branding. Fra 2028 er budsjettet 0,6 MNOK (notat 06 §10.5, notat 08 §2.1).

---

## 11. Opplæring før åpning

| Uke (2027) | Innhold | Ansvar |
|---|---|---|
| Uke 37–38 (fra 15.9) | Introduksjon: Krino, tone of voice (brandplattform §6), taushetsplikt og tilgangsstyring, HMS, brann og akuttberedskap (HLR og hjertestarter) | Klinikksjef, medisinsk direktør |
| Uke 38–39 | Utstyrsopplæring per modul fra leverandør, med dokumentasjon per person (håndteringsforskriften § 8). Protokollen i `MALEPROTOKOLL.md`. Delegering etter hpl. § 5 signeres | Ledende sykepleier, leverandører |
| Uke 39 | Simulering med kolleger som kunder. Signalrommet og Måleringen. Kommunikasjon av «bør undersøkes» | Medisinsk direktør |
| Uke 39–40 | Pilot på ansatte (frivillig). Dette er helsehjelp, så NPE-meldingen må være sendt (notat 02 §3 #12–13) | Medisinsk direktør |
| Uke 40–43 | Kundepilot med 400 målinger og tidsstudie (BESLUTNINGER §7) | Klinikksjef |
| Uke 44 | Åpning 1.11.2027 | Alle |

Opplæringen tar 4–6 uker (notat 06 §10.4). Fra 2029 samles den i Krino Academy (BESLUTNINGER §8).

---

## 12. Åpne punkter og risiko

| Punkt | Konsekvens | Tiltak | Eier | Frist |
|---|---|---|---|---|
| Lønn for vert er 520 000 kr, under SSB-snittet for resepsjonister (ca. 600 000 kr) og notat 06 (590 000 kr) | Rekruttering og turnover | Vi fremhever tillegg (ca. 7 %), pensjon, opplæring og miljø. Turnover måles. Vi vurderer båndet på nytt i jan. 2028 | Klinikksjef | Jan. 2028 |
| Lønn for klinikksjef er 900 000 kr, mot anbefalt 950 000 kr | Færre kvalifiserte søkere | Opsjoner. Headhunteren rapporterer søkergrunnlaget før signering | CEO | Mar. 2027 |
| Stasjonstid over 11 min | +1,0 FTE ved moden drift | Tidsstudie i piloten (`MALEPROTOKOLL.md` §8) | Klinikksjef | Okt. 2027 |
| Legen er flaskehals over ca. 60 % | Utnyttelsen stopper opp | Bistillinger signeres løpende. Vikarpoolen holdes varm | Medisinsk direktør | Løpende |
| Legetiden blir mer enn 22 min (20 + 2) | Med 30 min faller klinikk-EBITDA for Oslo i moden drift fra 9,35 til 6,8 MNOK, og det trengs ca. 1,2 flere lege-FTE | Tidsstudie i piloten. Plattformen ferdigstrukturerer signalrapporten, og legen ser flaggene fortløpende | Medisinsk direktør, CTO | Okt. 2027 |
| Vertstid over 12 min per kunde (digital innsjekk virker ikke som planlagt) | Med 3,0 FTE er det plass til ca. 17 min med 4 suiter og ca. 14 min med 5 | Tidsstudie i piloten. Måle andelen som sjekker inn digitalt | Klinikksjef, CTO | Okt. 2027 |
| Vikarpoolen dekker stasjonen fram til apr. 2029 | Bruker det meste av vikarbufferen på 3 % | Månedlig oppfølging. Ansette +0,5 tidligere ved behov (ca. 0,5 MNOK per år) | Klinikksjef | Løpende |
| Opsjoner for ansatte i datterselskap og deltid under 25 t/uke | Incitament for leger | Revisor vurderer | CEO | Feb. 2027 |
| Tariffkrav fra NSF | Høyere kost, mindre fleksibilitet | Lønn over NHO Geneo-satsene. God dialog (notat 06 §6.1) | CEO | Løpende |
