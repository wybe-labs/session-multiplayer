# 06 – Personale og lønn: bemanning for klinikken i Oslo (Krino)

*Research-notat, 12.12.2026. Alle beløp er i NOK. Lønn er årslønn for heltid med mindre noe annet står. Kildene er norske, så ingen valutaomregning var nødvendig. Tall fra Neko i Storbritannia er hentet fra notat 01, som har egne omregningskurser. Tall merket «estimat (egen vurdering)» kommer ikke fra en kilde.*

*Metode: Søkekvoten for økten var brukt opp da dette notatet ble skrevet, så nettsøk ga ingen resultater. Tallene er derfor hentet direkte fra primærkildene. Lønnstallene kommer fra SSBs API (tabell 11418). Satser og regler er lest hos Skatteetaten, NAV og Lovdata. Avtaletall er lest hos NSF og Legeforeningen, i tillegg til stillingsannonser på Finn.no og prislister hos Askin og Dr.Dropin. Det vi ikke fant i en kilde, er merket som estimat. Viktigst blant disse er timeprisene for vikarleger og B2B-prisen for hudlegevurdering.*

---

## 1. Sammendrag

- **Lønnsnivå (SSB, nov. 2025, privat sektor, heltid, gjennomsnitt):** Allmennpraktiserende leger tjener 96 270 kr/mnd (1,16 MNOK/år) og legespesialister 114 140 kr/mnd (1,37 MNOK). Sykepleiere ligger på 60 030 kr/mnd (720 000) og bioingeniører på 60 060 kr/mnd (721 000). Programvareutviklere tjener 81 660 kr/mnd (980 000), og ledere av IKT-enheter har en median på 100 000 kr/mnd (1,2 MNOK) [1].
- **Arbeidsgiverkostnader:** Arbeidsgiveravgiften i sone I (Oslo) er 14,1 % i 2026, og det er ingen ekstra avgift på høye lønninger [4]. Feriepengene er 10,2 % etter loven og 12 % når de ansatte har fem ukers ferie [9]. OTP er minst 2 % av lønn opp til 12 G, og 12 G er 1 638 588 kr med G = 136 549 fra 1.5.2026 [6][8]. Arbeidsgiver betaler sykepenger de første 16 kalenderdagene [7]. Yrkesskadeforsikring er lovpålagt [11].
- **Overheadfaktor (egen modell):** Total kostnad for fastlønnede er **1,24–1,28 × årslønn**. Faktoren inkluderer netto feriekostnad på ca. 2 %, AGA, OTP på 5 % + 10 % over 7,1 G og forsikring. For timelønnede er faktoren **1,36** fordi de 12 % i feriepenger kommer fullt på toppen. Skiftroller får i tillegg **ca. 7 % i kvelds- og lørdagstillegg**.
- **Ingen tariffavtale binder oss automatisk.** Vi bruker NHO Geneos pleie- og omsorgsoverenskomst med NSF som referanse for sykepleierne. Der er minstelønnen fra 1.5.2026 542 520 kr ved oppstart og 643 500 kr etter 16 år. Kveldstillegget er 60 kr/t, og lørdag/søndag gir 22 % (minst 65 kr) [15].
- **Arbeidsmiljøloven bestemmer åpningstidene.** Søndagsfri starter lørdag kl. 18 (aml. § 10-10), og nattarbeid regnes fra kl. 21 (§ 10-11). Vi holder derfor åpent **man–fre 08–20 og lørdag 09–16** og har søndagsstengt [13][14].
- **Innleie av vikarleger fra byrå er bare lovlig ved vikariat og lignende** (aml. § 14-12 viser til § 14-9 annet ledd bokstav b–e) [12]. Vi kan altså ikke bemanne fast kapasitet med byråleger. Basisen må være ansatte leger i deltid og bistillinger.
- **Bemanning år 1** (4 skannerom, 8 000 skann, 66 % utnyttelse): **22,5 årsverk / ca. 29 personer.** Av dem jobber 14,5 årsverk i klinikken og 8 i hovedkontoret. **Lønnskostnaden er ca. 27,8 MNOK** fullt lastet, og i tillegg kommer ca. 8,5 MNOK i lønn før åpning i 2027.
- **Bemanning år 3** (5 rom, 14 000 skann, 84 % utnyttelse): **37,3 årsverk / ca. 45 personer**, og **lønnskostnaden er ca. 49,7 MNOK.**
- **Lønnskostnaden per skann i klinikken er høy:** ca. 2 130 kr i år 1 og 1 950 kr i år 3. Til en pris på 3 990 kr går 49–53 % av inntekten til klinikkpersonell, før hovedkontor, lab og husleie. Lønn er den største enkeltkostnaden, og legetiden per skann er den viktigste spaken: hvert minutt koster ca. 20 kr per skann.
- **Rekruttering av leger er den største personalrisikoen.** Vi tilbyr deltid og bistilling (20–60 %), ingen legevakt, forutsigbare vakter, 30 minutter per kunde, forskningstid, opsjoner og pensjon over markedsnivå. Vi skal ikke rekruttere bort fastleger på heltid.

---

## 2. Forutsetninger for bemanningsmodellen

| Parameter | År 1 | År 3 | Grunnlag |
|---|---|---|---|
| Skannerom | 4 | 5 | Notat 03: 500 m², mulighet for rom 5 ved 530–550 m² |
| Åpningstid | Man–fre 08–20, lør 09–16 (67 t/uke) | Man–fre 07:30–20:30, lør 09–17 (73 t/uke) | Aml. §§ 10-10 og 10-11 [13][14] |
| Åpne uker per år | 49,5 | 49,5 | Stengt på helligdager. Estimat |
| Kapasitet (1 kunde per rom per time, siste time uten oppstart) | 12 078 skann | 16 582 skann | Egen modell. Stemmer med 12 000 i notat 01 |
| Volum | 8 000 skann (66 %) | 14 000 skann (84 %) | Notat 03: realistisk 8 000–12 000 i år 1 |
| Legetid per skann | 30 min (20 samtale + 7 forberedelse/journal + 3 oppfølging av labsvar og meldinger) | 30 min | Neko bruker 20–30 min samtale (notat 01) |
| Sykepleiertid per skann | 38 min (mottak i suite, målinger, EKG, BT, blodprøve, rengjøring) | 38 min | Estimat (egen vurdering) |
| Produktive timer per årsverk | 1 500 t | 1 500 t | 37,5 t × 52 uker = 1 950 t, minus 5 ukers ferie, helligdager, 8 % sykefravær [3] og 4 % opplæring |
| Planleggingstap (topper og hull) | +10 % leger, +15 % sykepleiere | Samme | Estimat |
| Minstebemanning når klinikken er åpen | 1 lege, 2 sykepleiere, 1 bioingeniør, 1,3 kundeverter | Samme | Forsvarlighet (hpl. §§ 4 og 16, notat 02) |
| Lønnsvekst | +4 %/år 2026–2029 | | Legeforeningen oppgir 4,3–5,1 % lønnsvekst i 2025 i de store områdene og 3,1 % prisvekst [18]. Selve anslaget er et estimat |

**Formel for årsverk per rolle (egen modell):**
`FTE = max(minstebemanning, skann per åpningstime × minutter per skann / 60 × planleggingstap) × åpningstimer per år / 1 500`

---

## 3. Roller, oppgaver og krav

| Rolle | Hovedoppgaver | Krav | Lov og regelverk |
|---|---|---|---|
| **Medisinsk direktør** (medisinsk ansvarlig lege) | Faglig forsvarlighet, protokoller, internkontroll og avvik. Godkjenner all markedsføring. Rekrutterer og veileder legene. Har ansvar for Noklus, NPE og epikrisepolicy. Gjør selv konsultasjoner i 50 % av stillingen | Spesialist i allmennmedisin eller indremedisin, minst 10 års erfaring, helst ph.d. og ledererfaring | Hpl. § 16 og forskrift om ledelse og kvalitetsforbedring § 3. Hpl. § 13 om markedsføring (notat 02) |
| **Leger (konsultasjon)** | Går gjennom dashboardet og gjør dermatoskopi og auskultasjon ved behov. Har samtalen, skriver epikrise til fastlegen og signerer labsvar i appen. Tar oppfølgingssamtaler | Autorisert lege. Helst spesialist i allmennmedisin, eller en erfaren lege med minst 5 år i klinikk | Hpl. §§ 4, 10, 26 og 48 (HPR-sjekk) |
| **Hudlegepanel** (eksternt) | Fjernvurdering av lesjoner som er flagget, innen 48 timer. Er med og utformer hudprotokollen | Spesialist i hud- og veneriske sykdommer | Hpl. § 4. Avtale med fast pris per kasus |
| **Klinikksjef** | Drift, vaktplaner, bemanning, kundeopplevelse, innkjøp, HMS og budsjett | Driftsledelse fra helse, hotell eller premium retail. Gjerne sykepleierbakgrunn | Aml. kap. 3 og internkontrollforskriften |
| **Sykepleiere** | Tar imot kunden i suiten, gjør målinger, EKG, blodtrykk og venøs blodprøve, og hjelper til ved skanner og kabin. Håndterer akutte hendelser | Autorisert sykepleier | Hpl. §§ 4–5 (delegering med dokumentert opplæring) |
| **Bioingeniør** | Håndterer prøver, sentrifugerer og sender til Fürst/Unilabs. Har ansvar for hurtigtester (HbA1c, CRP, lipider) og intern og ekstern kvalitetskontroll. Tar blodprøver ved topper | Autorisert bioingeniør | FOR-2000-12-01-1276 § 2 (unntaket når lab er en lite vesentlig del), Noklus (notat 02) |
| **Kundevert (host)** | Tar imot kunden, viser vei, tar betaling og forhåndssalg av neste skann. Tar telefon og chat når det er rolig | Service på hotell- eller premium retail-nivå. Norsk og engelsk | Taushetsplikt (hpl. § 21, gjelder også medhjelpere) |
| **CEO** | Strategi, kapital, partnerskap og myndighetsdialog | Founder | – |
| **CTO** | App, legedashboard, integrasjoner (EPJ, HelseID, lab, BankID) og sikkerhet | Erfaring fra helse-IT og personvern | Normen (notat 02) |
| **Utviklere (3 → 5)** | Mobil (iOS og Android), backend/integrasjon og data | Seniornivå | – |
| **Produktdesigner** | App, booking og klinikkskjermer | Senior UX/UI | – |
| **Markedssjef** | Lansering, venteliste, PR og innhold. All markedsføring forhåndsgodkjennes medisinsk | Erfaring fra forbrukermerkevarer | Hpl. § 13 og markedsføringsloven |
| **Kundeservice** | Booking, ombooking og spørsmål før og etter skann (ikke medisinske råd) | Erfaring fra kundeservice | Taushetsplikt |

**Rapportering:** Sykepleiere, bioingeniører og kundeverter rapporterer i den daglige driften til klinikksjefen. Faglig rapporterer alt klinisk personell til medisinsk direktør. Denne doble linjen må stå skriftlig i internkontrollen, slik at det er tydelig hvem som har ansvaret etter hpl. § 16.

---

## 4. Lønnsnivå 2025–2027

### 4.1 SSB: månedslønn for heltidsansatte, nov. 2025 (tabell 11418) [1]

*SSB definerer månedslønn som avtalt lønn pluss uregelmessige tillegg og bonus. Overtid er ikke med. Årslønnen er månedslønn × 12.*

| Yrke (STYRK) | Privat sektor, gjennomsnitt | Privat, median | Privat, nedre–øvre kvartil | Alle sektorer, gjennomsnitt | Årslønn (privat, gj.snitt) |
|---|---|---|---|---|---|
| Allmennpraktiserende leger (2211) | 96 270 | 87 790 | 71 500–116 670 | 91 590 | 1 155 000 |
| Legespesialister (2212) | 114 140 | 111 510 | 82 860–138 030 | 110 460 | 1 370 000 |
| Ledere av helsetjenester (1342) | 76 450 | 70 470 | 63 000–82 950 | 79 720 | 917 000 |
| Sykepleiere (2223) | 60 030 | 57 740 | 52 260–63 750 | 56 720 | 720 000 |
| Spesialsykepleiere (2221) | 65 490 | 65 040 | 60 260–70 020 | 63 870 | 786 000 |
| Bioingeniører (3212) | 60 060 | 58 330 | 52 000–66 240 | 56 810 | 721 000 |
| Helsesekretærer (3256) | 45 810 | 45 730 | 42 700–48 500 | 45 640 | 550 000 |
| Helsefagarbeidere (5321) | 47 730 | 48 500 | 43 500–52 280 | 48 720 | 573 000 |
| Resepsjonister, ikke hotell (4226) | 50 020 | 49 580 | 43 480–55 740 | 49 980 | 600 000 |
| Kundesentermedarbeidere (4222) | 50 730 | 47 740 | 42 500–55 790 | 50 770 | 609 000 |
| Administrerende direktører (1120) | 112 290 | 86 600 | 64 950–129 680 | 112 360 | 1 347 000 |
| Ledere av IKT-enheter (1330) | 110 060 | 100 000 | 79 170–125 000 | 109 190 | 1 321 000 |
| Programvareutviklere (2512) | 81 660 | 78 080 | 64 060–94 350 | 81 620 | 980 000 |
| Applikasjonsprogrammerere (2514) | 74 920 | 71 150 | 61 330–85 740 | 74 260 | 899 000 |
| Grafiske og multimediadesignere (2166) | 64 490 | 61 650 | 51 940–74 110 | 64 320 | 774 000 |
| Reklame- og markedsføringsrådgivere (2431) | 66 480 | 61 860 | 52 920–74 840 | 66 380 | 798 000 |
| *Alle yrker* | *66 020* | *57 510* | | *64 650* | *792 000* |

**Lønnsvekst 2024→2025 (privat, gjennomsnitt) [1]:** Allmennleger økte med 3,4 % (93 150 → 96 270), legespesialister med 4,9 %, sykepleiere med 2,1 % og bioingeniører med 5,5 %. Programvareutviklere økte med 6,4 %. For sykepleiere i privat sektor består månedslønnen av 56 810 i avtalt lønn, 2 720 i uregelmessige tillegg og 500 i bonus. Overtid kommer i tillegg med 2 290.

*Merk:* SSB-tallet for allmennleger gjelder bare **ansatte** leger. Selvstendige fastleger er ikke med. Hos Spekter, Virke og KS var oppgjørene for leger i 2025–2026 lokale eller ga ikke sentrale minstesatser i kronebeløp på Legeforeningens sider [18][20][21]. Derfor er SSB det beste offentlige referansepunktet.

### 4.2 Sykepleiere: avtaler og annonser

| Kilde | Tall | Dato |
|---|---|---|
| NHO Geneo–NSF (avtale 527), minstelønn sykepleier | 542 520 (0 år), 560 000 (6 år), 622 100 (10 år), 643 500 (16 år) | Fra 1.5.2026 [15] |
| Samme avtale, spesialsykepleier / master | 583 320–677 000 / 620 790–732 000 | Fra 1.5.2026 [15] |
| Spekter (helseforetak), sykepleier | Avtalt lønn 582 744, inkl. tillegg 675 636 | 1.1.2026 [16] |
| KS, sykepleier | Grunnlønn 620 830, inkl. tillegg 714 144 | 1.12.2025 [16] |
| Oslo kommune, sykepleier | Grunnlønn 674 939, inkl. tillegg 858 768 | 1.1.2026 [16] |
| Finn.no: Oslo kommune, sykepleier (Grefsen-Kjelsås) | 606 200–752 700 | Annonse des. 2026 [23] |
| Finn.no: Oslo kommune, FACT-team | 614 600–782 700 | Annonse des. 2026 [23] |

### 4.3 Hva vi tilbyr ved oppstart (2027-nivå)

Vi legger oss over medianen i privat sektor for de rollene som er kritiske og knappe. Det gjelder leger, sykepleiere og bioingeniører. For de øvrige rollene ligger vi på medianen.

| Rolle | Lav | **Mid (budsjett)** | Høy | Begrunnelse |
|---|---|---|---|---|
| Medisinsk direktør | 1 550 000 | **1 750 000** | 1 950 000 | Rundt øvre kvartil for spesialister (1,66 MNOK i 2025) + 2 års vekst |
| Lege, konsultasjon | 1 200 000 | **1 350 000** | 1 550 000 | Ca. +8 % over privat allmennlege-snitt fremskrevet til 2027 (1,25 MNOK) |
| Klinikksjef | 850 000 | **950 000** | 1 100 000 | Median for ledere av helsetjenester (846 000) + vekst og ansvar for flaggskipet |
| Teamleder sykepleie (år 3) | 740 000 | **790 000** | 850 000 | Spesialsykepleiernivå |
| Sykepleier | 670 000 | **720 000** | 780 000 | Over grunnlønnen i Oslo kommune (675 000) og godt over minstesatsene hos NHO Geneo |
| Bioingeniør | 670 000 | **720 000** | 780 000 | Avtalt lønn i privat sektor: 689 000 (2025) |
| Kundevert | 540 000 | **590 000** | 640 000 | Mellom nedre kvartil og median for resepsjonister |
| CEO | 1 200 000 | **1 400 000** | 1 700 000 | Adm. dir.-median 1,04 MNOK, øvre kvartil 1,56 MNOK. I tillegg aksjer |
| CTO | 1 250 000 | **1 400 000** | 1 600 000 | IKT-ledere: median 1,2 MNOK, øvre kvartil 1,5 MNOK. I tillegg opsjoner |
| Utvikler (senior) | 950 000 | **1 050 000** | 1 200 000 | Gjennomsnitt 980 000, øvre kvartil 1,13 MNOK |
| Produktdesigner | 800 000 | **900 000** | 1 000 000 | Over snittet for grafiske designere (774 000), fordi rollen krever senior UX |
| Markedssjef | 900 000 | **1 000 000** | 1 150 000 | Mellom rådgiver (798 000) og administrativ leder (1,06 MNOK) |
| Kundeservice | 580 000 | **620 000** | 660 000 | Kundesenter-median 573 000 + vekst |

*Alle tall i tabellen er estimat (egen vurdering) basert på [1], [15] og [16].*

---

## 5. Arbeidsgiverkostnader i Oslo

| Element | Sats og regel 2026 | Kilde |
|---|---|---|
| Arbeidsgiveravgift | **14,1 %** i sone I, der Oslo ligger. Grunnlaget omfatter lønn, feriepenger og arbeidsgivers pensjonsinnskudd («lønn, pensjon, ytelser og annen godtgjørelse»). Satsoversikten for 2026 viser ingen ekstra avgift på høye lønninger. Tillegget for 2023–2024 er altså borte. Vi antar uendret sats i 2027 | [4][5] |
| Feriepenger | 10,2 % etter loven (§ 10). Med fem ukers ferie, som er markedsstandard og vår policy, blir det 12 %. Over 60 år kommer +2,3 prosentpoeng, beregnet av grunnlag opp til 6 G | [9] |
| *Netto feriekostnad for fastlønnede* | Feriepengene erstatter lønnen i ferien (ferietrekk). Netto merkostnad blir derfor bare **ca. 1,5–2,5 %** av årslønnen. For timelønnede er 12 % et rent tillegg | Egen beregning |
| OTP | Minst **2 % av lønn opp til 12 G** fra første krone (§ 4, endret med virkning fra 1.1.2022). Plikten inntrer blant annet ved én ansatt uten eierinteresse i minst 75 % stilling (§ 1). Det skattefavoriserte maksimum er 7 % av 0–12 G + 18,1 % av 7,1–12 G. **Vår policy er 5 % av 0–12 G + 10 % av 7,1–12 G** (7,1 G = 969 498 kr) | [8][10], maks-satser fra innskuddspensjonsforskriften (bør verifiseres) |
| Sykepenger | Arbeidsgiver betaler **16 kalenderdager** per sykefraværsperiode (ftrl. § 8-19). Deretter betaler NAV, med et tak på 6 G (819 294 kr). Sykefraværet i helse- og sosialtjenester var **8,0 %** i 3. kv. 2026, hvorav 7,0 % legemeldt | [7][3] |
| Yrkesskadeforsikring | Lovpålagt (§ 3). Brudd kan straffes med bøter eller fengsel i inntil 3 måneder (§ 19). Kostnad ca. 500–1 500 kr per ansatt per år | [11], pris er estimat |
| Øvrig | Gruppeliv og behandlingsforsikring (valgfritt), bedriftshelsetjeneste, kurs og velferd. Vi budsjetterer 1,6 % av lønn + 2 500 kr per ansatt | Estimat |

### 5.1 Overheadfaktor (egen modell)

| Eksempel | Årslønn | Netto ferie (2 % / 12 %) | OTP | AGA 14,1 % | Forsikring og øvrig | **Total kostnad** | **Faktor** |
|---|---|---|---|---|---|---|---|
| Kundevert, fastlønn | 590 000 | 11 800 | 29 500 | 89 000 | 12 000 | **732 000** | **1,24** |
| Sykepleier | 720 000 | 14 400 | 36 000 | 108 600 | 14 000 | **893 000** | **1,24** |
| Utvikler | 1 050 000 | 21 000 | 60 600 | 159 600 | 19 300 | **1 310 000** | **1,25** |
| Lege | 1 350 000 | 27 000 | 105 600 | 209 000 | 24 100 | **1 716 000** | **1,27** |
| Timelønnet ekstrahjelp | 590 000 (303 kr/t) | 70 800 | 29 500 | 97 300 | 12 000 | **800 000** | **1,36** |

*I bemanningstabellene i kapittel 10 kommer skifttilleggene på ca. 7 % i tillegg (se 6.3). En lege koster da ca. **1,85 MNOK**, som er **1 230 kr per produktiv time**. En sykepleier koster ca. **956 000 kr**, som er **638 kr per produktiv time**.*

**Tommelfingerregel for økonomimodellen:** Bruk **1,27 × årslønn** for fastlønnede, **× 1,07** for skiftroller og **1,36** for timelønnede.

---

## 6. Tariffavtaler, arbeidstid og tillegg

### 6.1 Er vi bundet av tariff?

- Et nytt AS blir bare bundet av en tariffavtale hvis det melder seg inn i en arbeidsgiverforening (NHO Geneo, Virke eller Spekter), eller hvis en fagforening med medlemmer hos oss krever tariffavtale. Et slikt krav kan i siste instans følges opp med streik etter mekling. Ingen allmenngjort tariff gjelder for helsetjenester (egen vurdering).
- **Sykepleiere:** NSF har hatt hovedavtale med NHO siden 2010. Den relevante avtalen for private helsevirksomheter er avtale 527, Pleie- og omsorgsoverenskomsten, med NHO Geneo. I 2025 ga den et generelt tillegg på minst 9 750 kr. I 2026 endte oppgjøret i mekling, og de nye satsene gjelder fra 1.5.2026 [15].
- **Leger:** I Virke-området kom en ny særavtale for leger i ideelle sykehus på plass 18.3.2025. Den tilsvarer A2 i helseforetakene og legger opp til lokale regler for helgekompensasjon [19]. Hovedoppgjøret i Virke 2026 dekket ikke flertallet av legene. Spesialistoverenskomsten skulle forhandles i uke 37 [20]. I sykehusene (Spekter) var oppgjøret i 2026 i hovedsak lokalt [21].
- **Konsekvens:** Vi står fritt det første året. Men lønnen må ligge over nivået i NHO Geneo-avtalen, ellers taper vi kampen om sykepleierne.

### 6.2 Arbeidsmiljøloven setter rammen for åpningstidene

| Regel | Innhold | Konsekvens for oss |
|---|---|---|
| § 10-10 (1) og (2) | Søn- og helgedagsfri gjelder fra kl. 18 dagen før. Arbeid på søn- og helgedager er bare tillatt når «arbeidets art gjør det nødvendig» [13] | En forebyggende helseundersøkelse er neppe «nødvendig» på søndag (egen vurdering). Vi holder **søndagsstengt** og avslutter lørdagsskiftet før kl. 18 |
| § 10-11 | Nattarbeid (kl. 21–06) er bare tillatt når arbeidets art gjør det nødvendig [14] | Siste kunde starter ca. kl. 19, og personalet er ute innen kl. 21 |
| § 10-4 | Alminnelig arbeidstid er inntil 9 t per døgn og 40 t per uke [14] | Vi bruker to skift à 8 t: 07:30–15:30 og 12:30–20:30. Uken er 37,5 t (vår policy) |
| § 10-6 | Overtid gir minst 40 % tillegg [14] | Overtid skal være unntaket. Vi budsjetterer en buffer på 3 % |
| § 10-8 | 11 timers daglig hvile og 35 timers ukentlig hvile [14] | Vaktplanen må tillate dette. Ingen sen vakt etterfulgt av tidlig vakt |
| §§ 6-1 og 7-1 | Verneombud fra 10 ansatte, arbeidsmiljøutvalg fra 50 ansatte [14] | Verneombud fra oppstart. AMU blir aktuelt rundt år 3–4 |
| § 15-6 | Prøvetid på inntil 6 måneder [14] | Avtales i alle kontrakter |

### 6.3 Kvelds- og lørdagstillegg: vår policy

| | NHO Geneo–NSF 2026 [15] | NHO Geneo fra 1.1.2027 [15] | **Vår policy (alle i skift)** |
|---|---|---|---|
| Kveld (17–21) | 60 kr/t | 20 % av timelønn, minst 60 kr | **20 %** |
| Lørdag | 22 %, minst 65 kr | 23 % | **25 %** |
| Søndag og helligdag | 22 % / 133,33 % | 23 % / 133,33 % | Stengt |
| Dagarbeidere, kveld | 56 kr/t | – | – |

Med åpningstidene i år 1 ligger 15 av 67 ukentlige timer på kveld og 7 på lørdag. Det gir et **vektet tillegg på ca. 7,1 % av grunnlønnen** for skiftroller. Med åpningstidene i år 3 blir tillegget ca. 7,5 %.

---

## 7. Timepriser: vikarleger, konsulenter og teledermatologi

| Løsning | Pris | Kilde / status | Kommentar |
|---|---|---|---|
| Ansatt lege (vår modell) | **1 230 kr per produktiv time** (1,85 MNOK / 1 500 t) | Egen modell | Referansen for alle andre alternativer |
| Lege som selvstendig næringsdrivende (eget AS) | 1 200–1 700 kr/t | Estimat (egen vurdering) | Vi betaler bare for faktiske timer. Risikoen er at legen kan anses som arbeidstaker etter aml. § 1-8, og da følger AGA, ferie og OTP med. Mva-behandlingen må avklares med revisor |
| Vikarlege via byrå (Dedicare, Randstad Care og lignende) | 1 500–2 200 kr/t + reise | Estimat. Dedicare oppgir ingen priser [28] | **Lovlig bare ved vikariat** og lignende (aml. § 14-12 første ledd, jf. § 14-9 annet ledd b–e). Departementet kan gi egen forskrift for helsepersonell (§ 14-12, siste ledd) [12] |
| Vikarsykepleier via byrå | 700–1 000 kr/t | Estimat | Brukes til ferie og langtidssykefravær. Egen kostnad er 638 kr/t |
| Teledermatologi, forbrukerpris (Askin) | 795 kr for bildekonsultasjon med svar innen 24 t, 1 095 kr for video | [25] | Prisen viser hva kundene er vant til å betale |
| Teledermatologi, forbrukerpris (Dr.Dropin) | 595 kr for bildekonsultasjon innen 24 t, 1 195 kr for video (15 min), 1 595 kr i klinikk (20 min). FotoFinder koster 1 995 kr første gang og 1 795 kr ved kontroll | [26] | Allmennlege i klinikk koster 795 kr (+100 kr i helg), og video koster 375 kr [27] |
| **Hudlegevurdering B2B (vår avtale)** | **250–450 kr per kasus**, med 350 kr som budsjett | Estimat (egen vurdering) | En vurdering tar 3–5 minutter med strukturerte bilder. Hvis 25 % av kundene har en flagget lesjon, blir kostnaden ca. **90 kr per skann** |

**Valg for hudlege:** Det første året inngår vi en avtale med 2–3 navngitte hudleger som selvstendige konsulenter. De får fast pris per kasus og har en svarfrist på 48 timer. Askin eller Dr.Dropin brukes som reserve ved høy pågang. Fra 10 000–12 000 skann per år blir det billigere å ansette en hudlege i 20–40 %. En 20 %-stilling koster ca. 0,45 MNOK og gir kapasitet til ca. 3 600 kasus (estimat).

---

## 8. Rekruttering: legemangel og hvordan vi vinner legene

**Situasjonen:**
- Konkurransen om leger i Oslo er sterk. Et søk på Finn.no etter «lege oslo» 12.12.2026 ga **173 ledige stillinger i 114 annonser**. Blant dem var mange vikarstillinger i distriktene fra Dedicare, men også stillinger ved OUS, Lovisenberg og Ahus. Dedicare annonserer egne oppdrag for **pensjonerte leger**, og Ahus lyser ut stillinger for «Lege uten LIS 1» [23]. Begge deler er potensielle rekrutteringskilder for oss.
- Fastlegeordningen er fortsatt et politisk hovedtema, og regjeringen rapporterer månedlig om innbyggere uten fast lege [30]. Notat 02 viser at departementet nå har hjemmel i shtjl. § 4-1 til å innføre godkjenningskrav for private, blant annet for å «sikre nødvendige helsepersonellressurser» til det offentlige. Hvis vi rekrutterer bort fastleger på heltid, blir det både et omdømmeproblem og en regulatorisk risiko.
- Legeforeningen og Rådet for legeetikk er skeptiske til kommersiell helsesjekk (notat 01 og 02). Mange leger vil spørre om tilbudet er faglig forsvarlig før de spør om lønnen.

**Hvem vi rekrutterer (i prioritert rekkefølge):**
1. **Erfarne allmennleger (50–67 år) som vil trappe ned fra fastlegelisten.** De får 20–60 % stilling hos oss med forutsigbare dagvakter uten legevakt og uten listeansvar.
2. **Sykehusleger og LIS i bistilling** (1–2 kvelder eller en lørdag i måneden). Det gir variasjon og ekstra inntekt uten at det offentlige mister årsverk.
3. **Pensjonerte leger (67–75 år)** med full autorisasjon, i lave stillingsandeler.
4. **Leger med autorisasjon som venter på LIS1.** De tar oppfølging, signerer labsvar under supervisjon og forbereder dashboardet, men har ikke egne samtaler før de har fått tilstrekkelig opplæring. Dette må vurderes etter hpl. § 4.
5. **Norske leger som har studert eller jobbet i Sverige eller Danmark.** Arbeidsgiver må sikre at språkkompetansen er god nok (hpl. § 4). Helsedirektoratets språkkrav for autorisasjon må verifiseres.

**Verdiforslaget til legene (vår policy):**

| Element | Innhold | Kostnad |
|---|---|---|
| Tid per kunde | 20 minutter samtale med alle data klare, mot 15–20 min hos en fastlege med uforberedt pasient | Innebygd i modellen |
| Fleksibilitet | Stillinger på 20–100 %. Vaktene velges selv i en app innenfor en ramme | – |
| Ingen legevakt, ingen liste | Ingen nattarbeid og ingen helg utover lørdag | – |
| Forskning | Inntil 10 % forskningstid for ph.d.-kandidater og leger som vil forske. Samarbeid med UiO/OUS om et anonymisert datasett for forebygging | ca. 0,3–0,5 MNOK/år (estimat) |
| Pensjon over minstekravet | 5 % + 10 % over 7,1 G. Det gir en lege med 1,35 MNOK i lønn 7,8 % av lønnen, mot 2 % som er minstekravet. Delvis kompensasjon for KLP- eller SPK-ordningen de forlater | Med i overheadfaktoren |
| Opsjoner | Program for alle leger og nøkkelpersonell, under de særskilte reglene for oppstartsselskaper (skatteloven § 5-14). Vilkårene må verifiseres med revisor | Ikke kontant |
| Faglig utvikling | 30 000 kr per år per lege til kurs. Ukentlig fagmøte med hudlege og kardiolog | ca. 0,2–0,3 MNOK/år |
| Rekrutteringskanaler | Headhunter for medisinsk direktør og klinikksjef. Annonser på Finn, Tidsskriftet og LinkedIn. Rekruttering via nettverket til medisinsk direktør | 1,2 MNOK i år 0 (estimat) |

---

## 9. Bemanning som funksjon av volum

### 9.1 Lønnskost i klinikken ved ulik utnyttelse (4 rom, åpningstid som i år 1, 2027-lønn)

| Skann/år | Utnyttelse | Lege-FTE (inkl. med. dir.) | Sykepleier-FTE | Kundevert-FTE | Klinikklønn (MNOK) | **Per skann** |
|---|---|---|---|---|---|---|
| 6 000 | 50 % | 2,7 | 4,9 | 2,9 | 15,4 | **2 561** |
| 8 000 | 66 % | 3,4 | 4,9 | 2,9 | 16,7 | **2 090** |
| 10 000 | 83 % | 4,2 | 4,9 | 3,0 | 18,2 | **1 820** |
| 12 000 | 99 % | 4,9 | 5,8 | 3,6 | 20,9 | **1 746** |

*Forenklet modell (egen vurdering). Bioingeniører (2,0 årsverk), klinikksjef og medisinsk direktør er faste kostnader. Hovedkontoret er ikke med.* Minstebemanningen bestemmer kostnaden opp til ca. 9 000 skann. Over det nivået vokser kostnaden med volumet.

### 9.2 Legetid er den viktigste spaken

| Legetid per skann | Legekostnad per skann | Klinikklønn per skann ved 8 000 / 10 000 skann |
|---|---|---|
| 25 min | 513 kr | 1 977 / 1 707 kr |
| **30 min (basis)** | **615 kr** | **2 090 / 1 820 kr** |
| 35 min | 718 kr | 2 203 / 1 932 kr |

Til sammenligning anslår notat 01 Nekos legekostnad i London til ca. 450 kr per skann. Legekostnaden per skann blir altså 35–60 % høyere i Norge.

### 9.3 Grep som senker kostnaden per skann

- **Ferdigbehandlet dashboard:** En strukturert oppsummering og et utkast til epikrise lages før samtalen, og legen godkjenner og redigerer. Det kan redusere forberedelsestiden fra 7 til 4 minutter (estimat). Klinikken sparer da ca. 60 kr per skann.
- **Kompetansemiks:** En helsesekretær eller helsefagarbeider kan gjøre målingene, mens sykepleieren tar blodprøven og har det faglige ansvaret. Det sparer 5–10 % av sykepleierkostnaden. Delegeringen må følge hpl. § 5 og være dokumentert.
- **B2B i lavtrafikk:** Bedriftsavtaler kan fylle tidene kl. 10–15 på hverdager, som ellers blir dyre fordi minstebemanningen uansett må være på plass.
- **Kundeverter som tar kundeservice:** Telefon og chat besvares fra klinikken når det er rolig. Vi trenger da bare 1 årsverk i kundeservice i år 1, i stedet for 2.

---

## 10. Organisasjonskart og bemanning

### 10.1 Organisasjonskart ved åpning (høsten 2027)

```
                         CEO (founder)
                              |
     +------------------+-----+-----------+---------------+
     |                  |                 |               |
Medisinsk direktør  Klinikksjef         CTO          Markedssjef
 (faglig linje)     (driftslinje)         |               |
     |                  |            Utviklere (3)   (byrå + frilans)
 Leger 2,5 FTE      Sykepleiere 5     Produktdesigner (1)
 (5–6 personer)     Bioingeniører 2
 Hudlegepanel       Kundeverter 3 (5 pers.)
 (konsulenter)      Kundeservice 1
     \______ faglig ansvar for alt klinisk personell ______/
```

Medisinsk direktør rapporterer til CEO og har direkte tilgang til styret i faglige spørsmål. Det skal stå skriftlig i internkontrollen.

### 10.2 Bemanning og lønnskost år 1 (2027/28, 8 000 skann, 2027-lønn)

| Rolle | FTE | Grunnlønn (1 000 kr) | Skifttillegg | Total kostnad per FTE (1 000 kr) | **Sum (MNOK)** |
|---|---|---|---|---|---|
| Medisinsk direktør | 1,0 | 1 750 | – | 2 237 | **2,24** |
| Leger, konsultasjon | 2,5 | 1 350 | 7,1 % | 1 845 | **4,61** |
| Klinikksjef | 1,0 | 950 | – | 1 178 | **1,18** |
| Sykepleiere | 5,0 | 720 | 7,1 % | 956 | **4,78** |
| Bioingeniører | 2,0 | 720 | 7,1 % | 956 | **1,91** |
| Kundeverter | 3,0 | 590 | 7,1 % | 784 | **2,35** |
| **Sum klinikk** | **14,5** | | | | **17,07** |
| CEO | 1,0 | 1 400 | – | 1 783 | **1,78** |
| CTO | 1,0 | 1 400 | – | 1 783 | **1,78** |
| Utviklere | 3,0 | 1 050 | – | 1 310 | **3,93** |
| Produktdesigner | 1,0 | 900 | – | 1 116 | **1,12** |
| Markedssjef | 1,0 | 1 000 | – | 1 243 | **1,24** |
| Kundeservice | 1,0 | 620 | 7,1 % | 824 | **0,82** |
| **Sum hovedkontor** | **8,0** | | | | **10,68** |
| **TOTALT år 1** | **22,5 FTE (ca. 29 personer)** | | | | **27,75** |

Det gir **2 134 kr per skann i klinikken** og 3 469 kr per skann totalt.

### 10.3 Bemanning og lønnskost år 3 (2029/30, 5 rom, 14 000 skann, +8 % lønnsvekst)

| Rolle | FTE | Grunnlønn (1 000 kr) | Skifttillegg | Total kostnad per FTE (1 000 kr) | **Sum (MNOK)** |
|---|---|---|---|---|---|
| Medisinsk direktør | 1,0 | 1 893 | – | 2 405 | **2,41** |
| Leger, konsultasjon | 4,8 | 1 460 | 7,5 % | 2 012 | **9,66** |
| Klinikksjef | 1,0 | 1 028 | – | 1 280 | **1,28** |
| Teamleder sykepleie / fagutvikler | 1,0 | 854 | 7,5 % | 1 139 | **1,14** |
| Sykepleiere | 6,5 | 779 | 7,5 % | 1 038 | **6,75** |
| Bioingeniører | 2,5 | 779 | 7,5 % | 1 038 | **2,59** |
| Kundeverter | 4,0 | 638 | 7,5 % | 851 | **3,40** |
| **Sum klinikk** | **20,8** | | | | **27,23** |
| CEO | 1,0 | 1 514 | – | 1 938 | **1,94** |
| CTO | 1,0 | 1 514 | – | 1 938 | **1,94** |
| Økonomi- og driftssjef (CFO/COO) | 1,0 | 1 352 | – | 1 718 | **1,72** |
| Utviklere (inkl. 1 data) | 5,0 | 1 136 | – | 1 426 | **7,13** |
| Produktdesignere | 1,5 | 973 | – | 1 207 | **1,81** |
| Markedsføring (sjef + growth) | 2,0 | 1 082 | – | 1 353 | **2,71** |
| B2B-salg | 1,5 | 919 | – | 1 140 | **1,71** |
| Kundeservice | 2,0 | 671 | 7,5 % | 894 | **1,79** |
| Kvalitet, personvern og compliance | 1,0 | 973 | – | 1 207 | **1,21** |
| HR/People | 0,5 | 919 | – | 1 140 | **0,57** |
| **Sum hovedkontor** | **16,5** | | | | **22,52** |
| **TOTALT år 3** | **37,3 FTE (ca. 45 personer)** | | | | **49,74** |

Det gir **1 945 kr per skann i klinikken**. Hovedkontoret i år 3 er dimensjonert for å bygge klinikk nr. 2. En ny klinikk av år 1-typen legger til ca. 14,5 årsverk og ca. 17–18 MNOK.

### 10.4 Lønn før åpning i 2027 (åpning 1.9.2027)

| Rolle | Start | Kostnad (MNOK) |
|---|---|---|
| CEO og CTO | Jan. 2027 | 2,38 |
| Utviklere (2 fra feb., 1 fra mai) | Feb./mai | 1,97 |
| Produktdesigner | Feb. | 0,65 |
| Medisinsk direktør | Mars | 1,12 |
| Markedssjef og klinikksjef | April | 1,01 |
| Ledende sykepleier | Juni | 0,22 |
| Leger, sykepleiere, bioingeniører, kundeverter (4–6 ukers opplæring og pilot på ansatte, jf. notat 02) | Aug. | 1,06 |
| Kundeservice | Juli | 0,13 |
| **Sum** | | **ca. 8,5** |

### 10.5 Andre personalkostnader (ikke med i lønnstabellene)

| Post | År 1 (MNOK) | År 3 (MNOK) | Grunnlag |
|---|---|---|---|
| Hudlegevurderinger (25 % × 350 kr) | 0,70 | 1,23 | Estimat, se kap. 7 |
| Buffer for vikar og overtid (3 % av klinikklønn) | 0,51 | 0,82 | Estimat |
| Kurs og fagutvikling for leger utover modellen | 0,20 | 0,30 | 30 000 kr per lege |
| Rekruttering (headhunter, annonser, employer branding) | 1,2 (år 0) | 0,6 | Estimat |
| **Sum** | **ca. 2,6** | **ca. 3,0** | |

---

## 11. Anbefaling til founder

1. **Bygg legekorpset rundt én sterk medisinsk direktør som ansettes i mars 2027,** seks måneder før åpning. Rollen krever spesialist i allmennmedisin, gjerne med ph.d. og troverdighet i fagmiljøet. Lønnen er 1,75 MNOK pluss opsjoner. Personen skal skrive protokollene, godkjenne markedsføringen og rekruttere de 5–6 andre legene.
2. **Legene skal ha deltid og bistilling, ikke fulltid hentet fra fastlegeordningen.** Målet er 2,5 årsverk fordelt på 5–6 personer. Prioriter seniorer som trapper ned, sykehusleger i bistilling og pensjonerte leger. Vi publiserer selv hvor mange fastlegeårsverk vi har tatt. Det skal være null.
3. **Betal over markedet for de knappe gruppene og på medianen for resten.** Leger får 1,35 MNOK, sykepleiere og bioingeniører 720 000, kundeverter 590 000 og utviklere 1,05 MNOK. Pensjonen er 5 % + 10 % over 7,1 G. Alle skiftroller får 20 % kveldstillegg og 25 % lørdagstillegg.
4. **Ikke meld oss inn i NHO Geneo eller Virke i år 1.** Arbeidskontraktene garanterer i stedet minst NHO Geneo-nivå pluss 10 % for sykepleiere. Vi vurderer medlemskap på nytt ved ca. 30 ansatte, eller hvis NSF eller Legeforeningen fremmer tariffkrav.
5. **Åpningstiden er man–fre 08–20 og lørdag 09–16, søndag stengt.** Det følger av aml. §§ 10-10 og 10-11. Vi bruker to åtte timers skift.
6. **Hudlegene er eksterne konsulenter med fast pris per kasus (350 kr) og svarfrist på 48 timer** de første 18 månedene. Deretter ansetter vi en hudlege i 20–40 %.
7. **Byråvikarer brukes bare til vikariater** (aml. § 14-12). Basisen er egne ansatte, og vi har en intern vikarpool med 2–3 leger og 2–3 sykepleiere i små stillinger.
8. **Gi pristeamet beskjed om at klinikkpersonellet koster ca. 2 100 kr per skann i år 1 og 1 950 kr i år 3.** Med 3 990 kr i pris er marginen for tynn når lab, husleie, utstyr og CAC skal dekkes. Anbefalingen fra personalsiden er en pris på **minst 4 490 kr**. Samtidig må legetiden ned til **25–28 minutter** med ferdigbehandlede dashboard, og utnyttelsen må opp i **over 80 %** med B2B på dagtid.
9. **Total lønn i budsjettet:** ca. 8,5 MNOK før åpning i 2027, ca. 27,8 MNOK i lønn pluss 2,6 MNOK i andre personalkostnader i år 1, og ca. 49,7 MNOK pluss 3,0 MNOK i år 3.

---

## 12. Risikoer og åpne spørsmål

| Risiko | Sannsynlighet | Konsekvens | Tiltak |
|---|---|---|---|
| Vi får ikke tak i nok erfarne leger, eller rekrutteringen tar mer enn 6 måneder | Middels | Åpningen utsettes eller kapasiteten blir lavere | Tidlig ansettelse av medisinsk direktør, headhunter og nettverk. Bistillinger. Åpne med 3 rom hvis det er nødvendig |
| Legeforeningen eller fagmiljøet stempler oss som «villscreening», og leger takker nei av omdømmegrunner | Middels | Rekrutteringen svikter | Faglig råd, åpen publisering av falske positive funn og egen oppfølging (notat 02) |
| Godkjenningskrav etter shtjl. § 4-1 begrenser rekrutteringen av helsepersonell | Lav–middels | Høy | Høringssvar og dokumentasjon på at vi ikke tar årsverk fra det offentlige |
| Tariffkrav fra NSF eller Legeforeningen, eller streik | Lav i år 1–2 | Kostnaden øker med 3–8 % | Lønn over NHO Geneo-nivå og god dialog med tillitsvalgte |
| Leger i eget AS blir omklassifisert som arbeidstakere (aml. § 1-8) | Middels hvis vi bruker modellen | Etterberegning av AGA, ferie og OTP | Hovedmodellen er ansettelse. Konsulentmodellen brukes bare for hudlegepanelet |
| Legetiden blir 35 minutter, ikke 30 | Middels | +110 kr per skann | Mål tiden fra første dag og bygg verktøy for forberedelsen |
| Sykefraværet blir høyere enn 8 % | Middels | Høyere kostnad til vikar og overtid | Godt arbeidsmiljø, forutsigbare vaktplaner og ingen nattarbeid |
| Lønnsveksten blir over 4 % per år | Middels | +0,3 MNOK per prosentpoeng i år 1 | Indeksering i budsjettet |

**Åpne spørsmål som må avklares:**
- Er det nok med ett skann per rom per time? Kunne en separat konsultasjonsfløy gitt 1,3 kunder per time? Det må testes i piloten.
- Hvilke maksimumssatser for innskuddspensjon gjelder etter forskriften (7 % / 18,1 %)? Hvilke vilkår gjelder for opsjonsreglene for oppstartsselskaper? Begge deler må verifiseres med revisor eller pensjonsleverandør.
- Er det plikt til bedriftshelsetjeneste for vår NACE-kode (helsetjenester)? Det må sjekkes mot forskrift om organisering, ledelse og medvirkning.
- Hva blir faktisk B2B-pris for hudlegevurdering? Vi må innhente tilbud fra 2–3 hudleger og fra Askin.
- Hva er markedsprisen for vikarleger og konsulentleger i Oslo? Vi fant ingen offentlige satser, så vi må innhente tilbud fra Dedicare, Randstad Care og Medtalent.
- Hvilke språkkrav har Helsedirektoratet for autorisasjon av leger fra Sverige og Danmark, og hvilke krav må vi selv stille?
- Notatet bygger på 4 % lønnsvekst per år og uendret arbeidsgiveravgift i 2027. Begge antakelsene må oppdateres etter statsbudsjettet for 2027 og TBU-rapporten.

---

## 13. Kilder

1. SSB, tabell 11418 «Yrkesfordelt månedslønn» (2025, publisert feb. 2026), hentet via API: https://data.ssb.no/api/v0/no/table/11418 – Statistikkbanken: https://www.ssb.no/statbank/table/11418/
2. SSB, statistikksiden for lønn (2025, publisert 5.2.2026): https://www.ssb.no/arbeid-og-lonn/lonn-og-arbeidskraftkostnader/statistikk/lonn
3. SSB, sykefravær 3. kvartal 2026 (publisert 26.11.2026): https://www.ssb.no/arbeid-og-lonn/arbeidsmiljo-sykefravaer-og-arbeidskonflikter/statistikk/sykefravaer
4. Skatteetaten, satser for arbeidsgiveravgift 2026: https://www.skatteetaten.no/satser/arbeidsgiveravgift/
5. Skatteetaten, om arbeidsgiveravgift og avgiftsgrunnlag: https://www.skatteetaten.no/bedrift-og-organisasjon/arbeidsgiver/arbeidsgiveravgift/
6. NAV, grunnbeløpet (G 2025: 130 160, G 2026: 136 549): https://www.nav.no/grunnbelopet
7. NAV, sykepenger i arbeidsgiverperioden (oppdatert 2.11.2026): https://www.nav.no/arbeidsgiver/sykepenger-i-arbeidsgiverperioden
8. Lov om obligatorisk tjenestepensjon (§§ 1, 2 og 4): https://lovdata.no/dokument/NL/lov/2005-12-21-124
9. Ferieloven (§§ 5 og 10): https://lovdata.no/dokument/NL/lov/1988-04-29-21
10. Innskuddspensjonsloven (§ 5-2): https://lovdata.no/dokument/NL/lov/2000-11-24-81
11. Yrkesskadeforsikringsloven (§§ 3, 7, 8 og 19): https://lovdata.no/dokument/NL/lov/1989-06-16-65
12. Arbeidsmiljøloven § 14-12 (innleie fra bemanningsforetak): https://lovdata.no/lov/2005-06-17-62/§14-12
13. Arbeidsmiljøloven § 10-10 (søn- og helgedagsarbeid): https://lovdata.no/lov/2005-06-17-62/§10-10
14. Arbeidsmiljøloven (hele loven, kap. 6, 7, 10 og 15): https://lovdata.no/dokument/NL/lov/2005-06-17-62
15. NSF, tariffområde NHO (Pleie- og omsorgsoverenskomsten med NHO Geneo, minstelønn og tillegg 2025/2026): https://www.nsf.no/lonn-og-tariff/nho
16. NSF, lønnsstatistikk (Spekter 1.1.2026, KS 1.12.2025, Oslo kommune 1.1.2026): https://www.nsf.no/lonn-og-tariff/statistikk
17. NSF, oversikt over lønn og tariff: https://www.nsf.no/lonn-og-tariff
18. Legeforeningen, lønnsoppgjøret (lønnsvekst 2025 og status 2026): https://www.legeforeningen.no/jus-og-arbeidsliv/lonnsoppgjoret/
19. Legeforeningen, «Enighet om ny særavtale for legene i Virke» (18.3.2025): https://www.legeforeningen.no/nyheter/2025/enighet-om-ny-saravtale-for-legene-i-virke/
20. Legeforeningen, «Enighet i første del av hovedoppgjøret i Virke» (18.6.2026): https://www.legeforeningen.no/nyheter/2026/enighet-i-forste-del-av-hovedoppgjoret-i-virke-2026/
21. Legeforeningen, «Enighet i lønnsoppgjørene i sykehusene» (23.6.2026): https://www.legeforeningen.no/nyheter/2026/enighet-i-lonnsoppgjorene-i-sykehusene/
22. Legeforeningen, legestatistikk (28.9.2026): https://www.legeforeningen.no/om-oss/legestatistikk/
23. Finn.no, søk etter «lege oslo» (lest 12.12.2026): https://www.finn.no/job/search?q=lege%20oslo
24. Finn.no, søk etter «sykepleier privat klinikk oslo» (lest 12.12.2026): https://www.finn.no/job/search?q=sykepleier%20privat%20klinikk%20oslo
25. Askin, priser for digital hudlege: https://askin.no/
26. Dr.Dropin, priser for hudlege: https://drdropin.no/hudlege/priser
27. Dr.Dropin, priser for allmennlege: https://drdropin.no/allmennlege/priser
28. Dedicare, stillinger for lege og legevikar: https://www.dedicare.no/ledig-jobb/lege/
29. Interne notater: /home/user/session-multiplayer/venture/research/01-neko-teardown.md, 02-regulering-norge.md og 03-lokaler-oslo.md
30. Regjeringen, «18 000 færre innbyggere uten fast lege på en måned» (2026). Bare tittelen er brukt, fordi siden returnerte 403 for oss: https://www.regjeringen.no/no/aktuelt/18-000-farre-innbyggere-uten-fast-lege-pa-en-maned/id3172479/
