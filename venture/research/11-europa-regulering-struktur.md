# 11 – Europa: regulering og selskapsstruktur for en kjede av helsesjekk-klinikker

*Status: 12.12.2026. Hovedkontor i Norge (EØS, ikke EU). Første klinikk i Oslo i 2027, deretter flere europeiske land. Tall som ikke har kilde, er merket «estimat (egen vurdering)». Dette er research, ikke juridisk rådgivning. Hvert land krever lokal advokat før vi går inn.*

---

## 1. Sammendrag

- **CE-merking følger oss gjennom hele EØS.** MDR (EU) 2017/745 gjelder i Norge gjennom EØS-avtalen og medisinsk utstyrsloven av 7. mai 2020 nr. 37. Utstyr med CE-merke kan selges i alle 30 EØS-land uten ny godkjenning ([DMP](https://www.dmp.no/en/medical-devices/guidance-and-regulations/the-legislation-for-medical-devices)). Storbritannia kunngjorde 21.10.2026 at landet godtar CE-merket utstyr på ubestemt tid ([GOV.UK](https://www.gov.uk/government/news/government-confirms-indefinite-recognition-of-ce-marked-medical-devices)). Sveits godtar også CE-merke, men krever en sveitsisk representant (CH-REP) og registrering i swissdamed (påbudt fra 1.7.2026, overgang til 31.12.2026) ([Swissmedic](https://www.swissmedic.ch/swissmedic/en/home/medical-devices/medizinprodukte-datenbank/swissdamed-informationen/frist-produktregistrierung-in-swissdamed.html)).
- **Vår egen programvare er den største strukturfellen.** Unntaket for «egentilvirkning» (MDR art. 5(5)) gjelder bare utstyr som lages og brukes i *samme* helseinstitusjon ([MDCG 2023-1](https://health.ec.europa.eu/system/files/2023-01/mdcg_2023-1_en.pdf)). Ligger koden i et eget tech-selskap, eller brukes den av datterselskap i andre land, faller unntaket bort. Diagnostisk beslutningsstøtte blir da klasse IIa eller høyere, og det krever et teknisk kontrollorgan (notified body). Det har tatt 13–18 måneder ([MedTech Europe 2022](https://www.medtecheurope.org/wp-content/uploads/2022/07/medtech-europe-survey-report-analysing-the-availability-of-medical-devices-in-2022-in-connection-to-the-medical-device-regulation-mdr-implementation.pdf)).
- **EUs KI-forordning:** Høyrisikokrav for KI i medisinsk utstyr gjelder fra **2.8.2028** (utsatt fra 2.8.2027 av den digitale omnibus-forordningen (EU) 2026/1744, i kraft 27.7.2026, ifølge sekundærkilder). Norge har ikke tatt forordningen inn ennå, og en lovproposisjon er planlagt våren 2027 ([Regjeringen](https://www.regjeringen.no/no/aktuelt/tung-vil-sende-ki-loven-med-endringer-pa-horing/id3169693/)).
- **Å starte klinikk er lett i Norden, Irland og Storbritannia, og vanskelig i Nederland og Tyskland.** Sverige krever bare melding til IVO 1–2 måneder før oppstart. Danmark krever registrering hos STPS. Storbritannia krever CQC-registrering, med et mål om svar innen 10 uker. Nederland krever etter Wet op het bevolkingsonderzoek (WBO) tillatelse for screening etter kreft, og RIVM skriver at det aldri er gitt slik tillatelse for en «total body scan» ([RIVM](https://www.rivm.nl/gezondheidstesten/bodyscans)). Det kan i praksis stoppe føflekkscreening. I Tyskland må legetjenester faktureres etter GOÄ, og en fast pakkepris er ulovlig også når en GmbH selger tjenesten ([BGH III ZR 38/23, 4.4.2024](https://www.beck-aktuell.de/heute-im-recht/rechtsprechung/bgh-iii-zr-38-23-ambulante-versorgung-durch-uniklinik-goae-2024-05-03)).
- **Moms er en reell risiko for marginene.** Fritaket i art. 132(1)(c) krever at tjenesten har et terapeutisk eller forebyggende hovedformål. Danmark har lagt til grunn at generelle helsesjekker uten særlig indikasjon er momspliktige (SKM2011.48.SR; se også SKM2010.218.SR og SKM2008.490.SR) ([tax.dk D.A.5.1.5](https://tax.dk/jv/da/D_A_5_1_5.htm)) (korrigert: SKM2020.260.SR gjelder abonnement på bistand ved kritisk sykdom, ikke helsesjekker). Er tjenesten momsfri, får klinikken heller ikke fradrag for inngående moms, og det gjelder også lisensavgifter som kjøpes fra Norge (snudd avregning).
- **Struktur:** Group AS (toppholding, opsjoner og investorer), Tech AS (IP, plattform og senere MDR-produsent) og ett datterselskap per land. Fritaksmetoden gjør utbytte og gevinster fra datterselskaper i EØS nesten skattefrie. Den norske opsjonsordningen for oppstartsselskaper ble utvidet 13.3.2025 til 150 årsverk og 200 MNOK i balansesum ([Skatteetaten](https://www.skatteetaten.no/en/business-and-organisation/reporting-and-industries/third-part-data/bank-finans-og-forsikring/opsjoner-i-oppstartsselskap/om-ordningen-med-tildelte-opsjoner-i-sma-oppstartsselskaper/)).
- **Varemerke:** Et EU-varemerke dekker ikke Norge, Storbritannia eller Sveits. Vi bør søke i Norge først og deretter bruke Madrid-protokollen med prioritet innen 6 måneder, med EU, Storbritannia og Sveits som utpekte områder.

---

## 2. Medisinsk utstyr, programvare og KI

### 2.1 Hvor gjelder CE-merket?

| Marked | Gjelder CE-merke (MDR)? | Krav i tillegg | Kilde/dato |
|---|---|---|---|
| EU-27 + Norge, Island, Liechtenstein | Ja, fri bevegelse | Produsent eller autorisert representant i EU/EØS; registrering i EUDAMED | [DMP](https://www.dmp.no/en/medical-devices/guidance-and-regulations/the-legislation-for-medical-devices) |
| Storbritannia (GB) | Ja, på ubestemt tid (kunngjort 21.10.2026). Tidligere frist var 30.6.2030 | UK Responsible Person og registrering hos MHRA (egen vurdering) | [GOV.UK 21.10.2026](https://www.gov.uk/government/news/government-confirms-indefinite-recognition-of-ce-marked-medical-devices) |
| Sveits | Ja, ved ensidig anerkjennelse. MRA-avtalen med EU er ikke oppdatert | CH-REP; registrering i swissdamed fra 1.7.2026 (overgang til 31.12.2026) | [Swissmedic](https://www.swissmedic.ch/dam/swissmedic/en/dokumente/medizinprodukte/mep_urr/mu600_00_016d_mb_pflichten_wirtschaftsakteure_ch.pdf.download.pdf/MU600_00_016e_MB_Obligations_Economic_Operators_CH.pdf), [BAG](https://www.bag.admin.ch/en/medical-devices-legislation) |

EU og Sveits signerte en ny avtalepakke 2.3.2026 som kan gjenopprette MRA-avtalen for medisinsk utstyr. Den er ikke ratifisert ([MedTech Europe 25.3.2026](https://www.medtecheurope.org/wp-content/uploads/2026/03/20260325_eu_ch_press-release.pdf)).

**Hva Neko gjør:** Neko Health AB står selv som produsent av sine skannere. Kardiovaskulær 4D-ultralyd og EKG er MDR klasse IIa og vurdert av tredjepart. Helkropps hudavbildning er klasse I og egenerklært ([Neko Scan Facts](https://www.nekohealth.com/scan-facts)). Neko har altså bygget en egen produsentorganisasjon. Vi bør i starten kjøpe ferdig CE-merket utstyr.

### 2.2 Vår egen programvare og KI som medisinsk utstyr

- **Regel 11 i MDR:** Programvare som gir informasjon til diagnostiske eller terapeutiske beslutninger, er minst klasse IIa. Da kreves et teknisk kontrollorgan, et kvalitetssystem etter ISO 13485, klinisk evaluering og overvåking etter markedsføring. Ett eksempel er KI som flagger en føflekk som endret.
- **Unntaket for egentilvirkning (art. 5(5)):** Unntaket gjelder bare når utstyret lages og brukes i samme institusjon. Det faller bort hvis pasienter kan legge inn data i programvaren utenfra ([MDCG 2023-1](https://health.ec.europa.eu/system/files/2023-01/mdcg_2023-1_en.pdf); DMP har en egen [veileder om egentilvirkning](https://www.dmp.no/globalassets/documents/medisinsk-utstyr/legemiddelverkets-veileder---egentilvirkning-av-medisinsk-utstyr.pdf)). **Konsekvens (egen vurdering):** Hvis Tech AS lager programvaren og Klinikk Sverige AB bruker den, er det ikke egentilvirkning. En pasientapp med egenregistrering bryter også unntaket.
- **Tid og kostnad:** Sertifisering hos et kontrollorgan har tatt 13–18 måneder ([MedTech Europe](https://www.medtecheurope.org/wp-content/uploads/2022/07/medtech-europe-survey-report-analysing-the-availability-of-medical-devices-in-2022-in-connection-to-the-medical-device-regulation-mdr-implementation.pdf)). Kvalitetssystem, teknisk dokumentasjon, klinisk evaluering og gebyrer for klasse IIa-programvare koster trolig 3–8 MNOK de to første årene (estimat, egen vurdering).
- **Forslag om forenkling:** Kommisjonen foreslo 16.12.2025 en målrettet revisjon av MDR og IVDR (2025/0404(COD)). Forslaget kan gi lavere klasse for noe programvare ([Baker McKenzie](https://healthcarelifesciences.bakermckenzie.com/2025/12/19/the-eus-2025-proposal-to-simplify-the-medical-and-in-vitro-diagnostic-devices-regulations-mdr-ivdr/)). Vi bør ikke planlegge ut fra at forslaget blir vedtatt.

**Anbefalt arkitektur:** Del programvaren i to. (A) En plattform som *ikke* er medisinsk utstyr: booking, journal, legens egne funn og visning av resultater som legen har godkjent i appen. Den kan ligge i Tech AS og brukes i alle land. (B) Moduler som *er* medisinsk utstyr, som KI-risikoscore og endringsdeteksjon av føflekker. De utvikles fra 2027 i Tech AS under ISO 13485 med mål om CE-merke i klasse IIa før vi åpner i land nummer to.

### 2.3 Tidslinje for KI-forordningen (AI Act)

| Dato | Hva gjelder | Kilde |
|---|---|---|
| 2.8.2026 | Åpenhetsplikter etter art. 50, for eksempel å opplyse om chatbot | [Atta Systems](https://blog.atta.systems/eu-ai-act-omnibus-medical-device-software/) |
| 2.12.2027 | Høyrisiko etter vedlegg III, frittstående systemer | [TrustedTraceMed](https://trustedtracemed.com/resources/eu-ai-act-mdr-2026.html) |
| **2.8.2028** | Høyrisiko etter vedlegg I, det vil si KI i MDR-utstyr. Vurderes sammen med MDR av kontrollorganet | samme kilder (omnibus 2026/1744) |
| Norge | Ikke tatt inn i EØS-avtalen. Proposisjon om KI-lov planlagt våren 2027 | [Regjeringen](https://www.regjeringen.no/no/aktuelt/tung-vil-sende-ki-loven-med-endringer-pa-horing/id3169693/), [EØS-notat](https://www.regjeringen.no/no/sub/eos-notatbasen/notatene/2026/juni/omnibus-vii-regelforenklinger-i-ki-forordningen/id3163842/) |

Klinikkene våre i EU blir omfattet av forordningen direkte, selv om Norge ikke har tatt den inn. Vi bør derfor bygge for EU-kravene fra start.

---

## 3. Drive klinikk i hvert land

### 3.1 Oversikt

| Land | Myndighet og ordning | Melding eller tillatelse? | Tid til oppstart | Offentlige gebyrer | Screening av friske og markedsføring |
|---|---|---|---|---|---|
| **Sverige** | IVO vårdgivarregistret (patientsäkerhetslagen 2 kap. 1–2 §§) | Melding, tidligst 2 og senest 1 måned før start ([IVO](https://www.IVO.se/globalassets/dokument/publikationer/register/instruktioner-vardgivarregistret.pdf)) | 3–5 mnd inkl. selskap og verksamhetschef (estimat) | Ingen kjent (egen vurdering) | Socialstyrelsen anbefaler bare evidensbasert screening. Kritikk fra allmennleger, men Neko har drevet lenge ([Dagens PS](https://www.dagensps.se/foretag/digitalisering-ai/neko-health-daniel-eks-kroppsskanningsforetag-tar-in-nya-pengar-trots-lakarskepsis/)) |
| **Danmark** | STPS Behandlingsstedsregistret (BEK nr. 1206 af 20.11.2024) | Registrering pluss årlig gebyr ([Retsinformation](https://www.retsinformation.dk/api/pdf/246205)) | 2–4 mnd (estimat) | Årlig gebyr som avhenger av type sted og prisjusteres hvert år (sjekk stps.dk) | «Vælg Klogt» anbefaler å unngå helsesjekker ([Altinget](https://www.altinget.dk/sundhed/artikel/medlem-af-vaelg-klogts-styregruppe-anbefalingen-om-at-undgaa-helbredstjek-er-en-milepael-i-sundhedsvaesenet)), og allmennlegene (DSAM) vil at private aktører selv følger opp funn ([DSAM](https://content.dsam.dk/guides/fyam/horingssvar-til-vaelg-klogts-anbefaling-om-sundhedstjek.pdf)) |
| **Finland** | Lupa- ja valvontavirasto (LVV, fra 1.1.2026, slått sammen av Valvira og AVI), registeret Soteri | Registreringsvedtak før oppstart. Midlertidig regel om å starte før vedtak gjelder ut 2026 | 4–9 mnd, kø i Soteri (estimat) | Statsrådets gebyrforskrift for 2026 ([Valtioneuvosto](https://valtioneuvosto.fi/-/10623/valtioneuvosto-vahvisti-lupa-ja-valvontaviraston-maksut-vuodelle-2026)) | Ikke undersøkt nærmere |
| **Tyskland** | Landesärztekammer (yrkesrett); ikke konsesjon etter § 30 GewO for poliklinikk uten senger (egen vurdering) | Ingen klinikktillatelse, men streng yrkesrett og regler om selskapsform | 4–9 mnd, styrt av Approbation (estimat) | Lave | Reklame reguleres av HWG, § 27 MBO-Ä og UWG. Forbud mot «anpreisende» reklame og bøter inntil 50 000 € ([Verbraucherzentrale](https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/aerzte-und-kliniken/wie-aerztinnen-und-aerzte-werben-duerfen-55121)) |
| **Nederland** | CIBG/IGJ: Wtza (meldeplikt; tillatelse for medisinsk spesialisthelsetjeneste), Wkkgz (klageordning) **+ WBO-tillatelse** | Tillatelse | 6–18+ mnd. WBO-tillatelse usikker | Etter Uitvoeringsregeling Wtza | **WBO: screening for kreft krever tillatelse**, og helsetester som krever tillatelse kan ikke selges ([RIVM](https://www.rivm.nl/gezondheidstesten/bodyscans)) |
| **Storbritannia** | CQC: Diagnostic & screening procedures (+ Treatment of disease) | Registrering med vurdering | 3–6 mnd. Mål om 10 uker, og DBS-sjekk tar opptil 60 dager ([RWK Goodman](https://www.rwkgoodman.com/info-hub/sct-hsc-what-does-cqc-registration-look-like-in-2026/)) | Søknad ca. £1 867 (blogg). Årsavgift £313–£193 390 ([Pabau](https://pabau.com/blog/how-to-get-cqc-registered/)) | Markedet er etablert. Neko har flere klinikker |
| **Sveits** | Kanton, f.eks. Zürich § 36 GesG (Betriebsbewilligung) + Berufsausübungsbewilligung (BAB) for fagansvarlig lege | Tillatelse | 3–6 mnd (estimat) | Zürich: CHF 1 000, fornyelse CHF 750 ([zh.ch](https://www.zh.ch/de/gesundheit/gesundheitsberufe/bewilligungen/betriebsbewilligung/arzt-betriebsbewilligung-beantragen.html)) | Utenlandsk selskap må ha registrert filial (Zweigniederlassung) |
| **Irland** | Ingen klinikklisens i dag. Patient Safety (Licensing) Bill er ikke satt i kraft, og HIQA forbereder seg ([HIQA 2026](https://www.hiqa.ie/sites/default/files/2026-04/HIQA-Business-Plan-2026.pdf)) | Lisens kommer | 2–4 mnd i dag (estimat) | Lave | Lov om åpenhet etter hendelser (2023) gjelder fra 2024 ([Law Society](https://www.lawsociety.ie/gazette/top-stories/2024/september/landmark-patient-safety-law-now-in-effect/)) |

### 3.2 Det viktigste i hvert land

**Sverige.** Det er lett å komme i gang, men det kommer strengere regler. Ds 2025:17 foreslår sanksjonsavgift ved manglende melding og at personnummeret til verksamhetschefen skal oppgis ([Ds 2025:17](https://www.regeringen.se/contentassets/c613efd19cde4d97929e9114dcc382bd/ds-2025_17.pdf)). **SOU 2026:61 (9.10.2026)** foreslår at private vårdgivare må ha tillatelse fra IVO fra **1.1.2030**. IVO skal da vurdere eiere, ledelse og økonomi, også når tjenesten er privat finansiert ([SOU 2026:61](https://lagen.nu/sou/2026:61)). Øvrige regler om kontroll og tilsyn foreslås fra 1.1.2028. Overgangsregel: Virksomheter som startet før 2030 *og har meldt seg til IVO*, kan fortsette uten tillatelse til og med 31.12.2032. De som ikke har meldt seg, får frist til 31.3.2030 (korrigert: supplert etter kontroll av utredningen). Å åpne i Sverige før 2030 med korrekt IVO-melding gir altså inntil tre års overgang. Vi bør likevel bygge eier- og ledelsesdokumentasjon som tåler en slik vurdering fra første dag.

**Danmark.** Registrering er enkelt. Hvis selskapet bytter CVR-nummer, regnes det som et nytt behandlingssted ([BEK 1206/2024](https://www.retsinformation.dk/api/pdf/246205)), så vi bør velge riktig selskap fra starten. De største risikoene er moms (se kapittel 6) og den faglige skepsisen til helsesjekker.

**Finland.** LVV overtok oppgavene til Valvira og AVI 1.1.2026. Høringsuttalelser beskriver kø og «urimelig lange» saksbehandlingstider i Soteri ([Kanta/Valvira](https://www.kanta.fi/documents/portlet_file_entry/20143/03.+Valviran+ajankohtaiset+%E2%80%93+Kohti+Lupa-+ja+valvontavirastoa.pdf/cc4e186f-2139-9821-1e81-50f6b45d5a0d), [HE 181/2026](https://www.edilex.fi/he/20260181)). Vi bør planlegge med søknad 6 måneder før åpning.

**Tyskland.**
1. *Selskapsform:* En lege-GmbH er tillatt i de fleste delstater, men Bayern har hatt forbud i Art. 18 HKaG ([Bayerisches Ärzteblatt](https://www.bayerisches-aerzteblatt.de/fileadmin/aerzteblatt/ausgaben/2015/10/einzelpdf/BAB_10_2015_506_508.pdf)). MVZ-modellen er for den offentlige trygden (GKV) og er stengt for finansinvestorer. EU-domstolen bekreftet forbudet 19.12.2024 ([Baker Tilly](https://www.bakertilly.de/en/post/after-ecj-ruling-financial-investors-still-have-no-direct-access-to-medical-care-centers)). Med bare selvbetalende pasienter trenger vi ikke MVZ, men vi må ha en ansvarlig lege.
2. *GOÄ:* BGH slo fast 4.4.2024 (III ZR 38/23) og 13.6.2024 (III ZR 279/23) at GOÄ også gjelder når en juristisk person tilbyr poliklinisk legearbeid, og at **pakkepriser er ugyldige** ([BÄK](https://www.bundesaerztekammer.de/fileadmin/user_upload/BAEK/Themen/Honorar/GOAE/2024-07-10_Gorlas_Urteil_des_BGH_zum_Geltungsbereich_der_GOAE.pdf)). En fast pris i Neko-stil må derfor brytes ned i GOÄ-posisjoner, eller så må de delene som ikke er legearbeid skilles ut juridisk. Ny GOÄ er planlagt fra 1.1.2028, og et utkast ligger hos BMG ([PKV 31.7.2026](https://www.pkv.de/verband/presse/pressemitteilungen/goae-entwurf-erfolgreiche-aktualisierung-als-basis-fuer-ein-zuegiges-verordnungsverfahren/)).
3. *Heilkunde:* Bare leger og Heilpraktiker kan utøve Heilkunde. Sykepleiere og teknikere kan bare gjøre delegerte oppgaver (egen vurdering).

**Nederland.** WBO krever tillatelse for undersøkelser med ioniserende stråling og for undersøkelser etter kreft eller alvorlige eller ubehandlelige sykdommer. MRI og CT kan ikke selges som helsetest ([RIVM](https://www.rivm.nl/gezondheidstesten/bodyscans)), og det er aldri gitt WBO-tillatelse for en total body scan ([Tweede Kamer 2026](https://www.tweedekamer.nl/downloads/document?id=2026D47112)). Hudscreening for melanom er etter vår vurdering «undersøkelse etter kreft» (egen vurdering). I tillegg krever Wtza tillatelse for alle som leverer medisinsk spesialisthelsetjeneste, uavhengig av hvor mange behandlere de har ([Dirkzwager](https://www.dirkzwager.nl/kennis/artikelen/onderaannemers-pgb-aanbieders-aanbieders-van-onverzekerde-zorg-eerstelijns-zorgaanbieders-opgelet-vraag-tijdig-een-wtza-vergunning-aan), [kst 36686-3](https://zoek.officielebekendmakingen.nl/kst-36686-3.html)). **Nederland bør komme sist**, eventuelt med et redusert konsept uten kreftscreening.

**Storbritannia.** Neko har ett selskap per klinikk. Neko Health London Ltd (St Vincent St) ble registrert hos CQC 12.7.2024 som «independent doctor». Neko Health Clinic Ltd (Spitalfields, 1 Lamb St) ble registrert 1.4.2025 som «hospital». Neko Health West End Ltd (Long Acre) ble registrert 15.10.2025 ([CQC](https://www.cqc.org.uk/location/1-22145512784), [CQC](https://www.cqc.org.uk/location/1-25634616864/registration-info), [Companies House](https://find-and-update.company-information.service.gov.uk/company/15449532)). Hver klinikk trenger en Registered Manager. Pris i Storbritannia: £299 ([eWeek](https://www.eweek.com/news/neko-health-us-body-scan/)).

**Sveits.** Det er to nivåer: anerkjennelse av diplom hos MEBEKO/BAG, som er direkte for EU/EFTA-diplomer ([BAG](https://www.bag.admin.ch/de/gesuch-einreichen-fuer-ein-diplom-der-medizinalberufe-aus-einem-eu-efta-staat)), og deretter tillatelse fra kantonen til både institusjonen og den ansvarlige legen. Kantonen kontrollerer også språkferdigheter ([FMH](https://leitfaden.fmh.ch/rechtlicher-leitfaden/2-rahmenbedingungen-des-arztes/23-berufsausuebung-zulassung.pdf?c=76343)).

**Irland.** Det er lav terskel i dag, men vi bør regne med lisensplikt hos HIQA innen 2–3 år (egen vurdering).

---

## 4. Lisens for leger

EUs yrkeskvalifikasjonsdirektiv 2005/36/EF gir **automatisk godkjenning** av grunnutdanning og spesialiteter i vedlegg V. Etter art. 53 kan språk kontrolleres etter godkjenningen, så lenge kontrollen er forholdsmessig. Ordningen med europeisk yrkeskort (EPC) gjelder ikke for leger (egen vurdering).

| Land | Myndighet | Språkkrav for EU/EØS-utdannet lege | Saksbehandling | Kilde |
|---|---|---|---|---|
| Norge | Helsedirektoratet (HPR) | Ingen formell test. Arbeidsgiver har ansvaret. Leger utdannet utenfor EØS må ha B2 | Inntil 3 mnd | [Helsedir.](https://www.helsedirektoratet.no/autorisasjon-og-spesialistutdanning/autorisasjon-og-lisens/sok-om-autorisasjon-og-lisens/gebyr-og-saksbehandlingstid), [Tidsskriftet](https://tidsskriftet.no/sites/default/files/generated_pdfs/48917-lave-spr%C3%A5kkrav-til-leger-fra-utlandet.pdf) |
| Sverige | Socialstyrelsen | Ingen formelle språkkrav. Kunnskapsprøve kan ikke kreves av EU-leger | Om lag 6–12 uker (Läkartidningen; gjelder attester) | [SLF 2025](https://slf.se/app/uploads/2025/11/nytt-nationellt-kunskapsprov-for-lakarlegitimation-final-251126.pdf), [Riksdagen 2026](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svar-pa-skriftlig-fraga/undermalig-lakarutbildning-i-vissa-eu-lander_hd12816/) |
| Danmark | STPS | «Prøve i Dansk 3» kreves for leger utenfor EU. For EU-leger stiller arbeidsgiver kravet. Lege som skal arbeide selvstendig (f.eks. ansvarlig lege i klinikken), trenger i tillegg «tilladelse til selvstændigt virke» (gebyr 3 689 kr, 2026-nivå); spesialisttittel koster 5 463 kr (korrigert: supplert) | Ikke oppgitt | [BEK autorisation](https://www.retsinformation.dk/api/pdf/244627), [BEK 1662/2025 om gebyr](https://www.retsinformation.dk/eli/lta/2025/1662/pdf) |
| Tyskland | Landesbehörde + Ärztekammer | B2 + Fachsprachprüfung C1 (f.eks. 595 € i Niedersachsen) | Lovfestet frist 4 mnd, i praksis lengre | [Hessen](https://hlfgp.hessen.de/sites/hlfgp.hessen.de/files/2025-09/merkblatt_eu_medizin_1.pdf), [Niedersachsen](https://www.nizza.niedersachsen.de/download/221522/Aerztin_Arzt_Informationsblatt_Fachsprachpruefung.pdf) |
| Sveits | MEBEKO + kanton | Kantonen kontrollerer at legen behersker et nasjonalspråk | Ikke oppgitt | [FMH](https://leitfaden.fmh.ch/rechtlicher-leitfaden/2-rahmenbedingungen-des-arztes/23-berufsausuebung-zulassung.pdf?c=76343) |
| Storbritannia | GMC | Registrering med lisens til å praktisere og dokumentasjon på engelsk (egen vurdering) | Ikke undersøkt | – |

**Mulighet:** Pasientrettighetsdirektivet 2011/24/EU sier at telemedisin regnes som levert i landet der tilbyderen er etablert. En sentral legegruppe i Oslo kan derfor kanskje kvalitetssikre funn for andre land (egen vurdering, må avklares). Legesamtalen etter skanningen bør likevel gå på lokalt språk med lokal lisens.

---

## 5. GDPR, skylagring og EHDS

**Roller:**

| Selskap | Rolle | Hvorfor |
|---|---|---|
| Klinikk-selskapet i hvert land | **Behandlingsansvarlig** for pasientjournal og behandling | Lokal journallovgivning (pasientjournalloven, Patientdatalagen, § 630f BGB osv.) og lokalt tilsyn |
| Tech AS | **Databehandler** (avtale etter art. 28) for plattformen | Én standard databehandleravtale per land |
| Tech AS og klinikkene | **Felles behandlingsansvar** (art. 26) for FoU og KI-trening, eller separat behandlingsansvar med eget behandlingsgrunnlag og samtykke | Bruk av data til nye formål |

- Behandlingsgrunnlaget er art. 9(2)(h). En vurdering av personvernkonsekvenser (DPIA, art. 35) er obligatorisk ved helsedata i stor skala.
- **USA og skyleverandører:** EUs General Court opprettholdt EU–US Data Privacy Framework 3.9.2025 (Latombe), men dommen kan ankes ([IAPP](https://iapp.org/news/a/european-general-court-dismisses-latombe-challenge-upholds-eu-us-data-privacy-framework)). Helse Sør-Øst beskriver 2025 som et år med «stor usikkerhet» om overføringer til USA, og Normen krever eget overføringsgrunnlag ([Normen](https://www.helsedirektoratet.no/normen/bruk-av-skytjenester-til-behandling-av-helse-og-personopplysninger/anskaffelser-ved-bruk-av-skytjenester/krav-til-overforingsgrunnlag-ved-bruk-av-databehandler-utenfor-eu-eos)). **Anbefaling:** Lagre data i EØS, med egen nøkkelforvaltning (kundestyrte nøkler eller HSM) og uten å være avhengig av DPF for helsedata.
- **Storbritannia** har adekvansbeslutning til **27.12.2031** (fornyet 19.12.2025) ([Freeths](https://www.freeths.co.uk/insights-events/legal-articles/2026/european-commission-renews-uk-adequacy-decisions-until-27-december-2031/)). Sveits har også adekvansbeslutning.

**EHDS (forordning (EU) 2025/327):**

| Dato | Milepæl |
|---|---|
| 26.3.2025 | Forordningen i kraft |
| 26.3.2027 | Generell anvendelse; styringsstruktur og gjennomføringsrettsakter |
| **26.3.2029** | Pasientsammendrag og e-resept utveksles; krav til EPJ-systemer; sekundærbruk for de fleste datakategorier |
| 26.3.2031 | Bildediagnostikk, laboratoriesvar og epikriser |

Kilder: [Kommisjonen](https://health.ec.europa.eu/ehealth-digital-health-and-care/european-health-data-space-regulation-ehds_en), [Taylor Wessing](https://www.taylorwessing.com/en/international-life-sciences-newsletter/life-sciences-legal-lens-vol-2/ehds-implementation-preparing-for-health-data-access-and-reuse).

**Hva EHDS betyr for oss (egen vurdering):**
1. Pasientene får rett til digital innsyn og eksport. Appen bør støtte formatet for europeisk utveksling av pasientjournaler (EEHRxF).
2. Hvis journalsystemet vårt regnes som et EPJ-system, må det oppfylle krav om interoperabilitet og logging fra 2029.
3. Etter hvert som vi vokser, blir vi «dataholder» og kan bli pålagt å dele data med organer for tilgang til helsedata. Vi kan også selv søke om tilgang til data.
4. EØS-innlemmelse i Norge er ikke avklart.

---

## 6. Moms på helsesjekker

Art. 132(1)(c) i momsdirektivet krever at tjenesten har et **terapeutisk hovedformål**, det vil si å diagnostisere, forebygge eller behandle. Forebyggende tjenester kan være fritatt (Kügler, L.u.p. C-106/05, Peters C-700/17), men «beroligelse» alene er ikke nok ([Makesworth](https://makesworth.co.uk/decisions-of-the-court-of-justice-of-the-european-union-cjeu-regarding-vat-on-medical-services/), [EUs momskomité WP 981](https://circabc.europa.eu/sd/a/bb3e7749-a248-44a3-b57c-d2636d8ac40c/WP%20981%20-%20Combined%20lifestyle%20intervention.pdf)).

| Land | Sats | Hjemmel | Risiko for at skanningen blir momspliktig | Kilde |
|---|---|---|---|---|
| Norge | 25 % | mval. § 3-2 (forebyggende tjenester kan være omfattet) | Lav–middels | [Skatteetaten M-3-2.2](https://www.skatteetaten.no/rettskilder/type/handboker/merverdiavgiftshandboken/2020/M-3/M-3-2/M-3-2.2/) |
| Sverige | 25 % | ML: «medicinskt förebygga, utreda» + legitimert personell (HFD 2016 ref. 82) | Lav–middels | [Skatteverket](https://www.skatteverket.se/download/18.84f6651040cdcb1b480002509/1708608248316/kap26.pdf), [HFD](https://domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2016/hfd-2016-ref.-82.pdf) |
| **Danmark** | 25 % | ML § 13, stk. 1, nr. 1. Generelle helsesjekker uten særlig indikasjon er **ikke** fritatt (SKM2011.48.SR). En samlet pakke med scanninger, blodprøver, andre undersøkelser og velværeelementer ble ikke fritatt som helhet (SKM2008.490.SR), og laboratorieprøver uten henvisning er som utgangspunkt momspliktige (korrigert) | **Høy** | [tax.dk](https://tax.dk/jv/da/D_A_5_1_5.htm) |
| Finland | 25,5 % (egen vurdering) | AVL, Veros veiledning | Middels | [vero.fi](https://www.vero.fi/sv/Detaljerade_skatteanvisningar/anvisningar/48270/mervardesbeskattning-av-halso-och-sjukvard2/) |
| **Tyskland** | 19 % | § 4 Nr. 14 UStG. Tjenesten må ha «therapeutisches Ziel» | Middels–høy | [Ärzte Zeitung](https://www.aerztezeitung.de/Wirtschaft/Umsatzsteuerfalle-Praevention-268799.html) |
| Storbritannia | 20 % | VATA Sch. 9 Gr. 7. Hovedformålet må være å beskytte helse (Window to the Womb 2020) | Lav–middels | [HMRC 701/57](https://www.gov.uk/guidance/health-professionals-pharmaceutical-products-and-vat-notice-70157), [VATHLT2011](https://gov.uk/hmrc-internal-manuals/vat-health/vathlt2011) |
| Nederland / Irland / Sveits | 21 % / 23 % / 8,1 % (satser: egen vurdering) | Nasjonal gjennomføring (CH: MWSTG art. 21) | Middels (egen vurdering) | – |

**To ting påvirker strukturen (egen vurdering):**
1. Når tjenesten er fritatt, får vi ikke fradrag for inngående moms på innredning og utstyr. Investeringene blir da 19–25 % dyrere.
2. Lisensavgifter og konserntjenester fra Tech AS til en momsfritatt klinikk i utlandet utløser snudd avregning, og den momsen kan ikke trekkes fra. Konsernavgiftene blir dermed reelt 25 % dyrere. Mellom hovedkontor og *filial* er tjenester normalt utenfor momsområdet (FCE Bank C-210/04), men det gjelder ikke hvis filialen er i en momsgruppe (Skandia C-7/13). Vi bør derfor holde konsernavgiftene moderate og be om bindende forhåndsuttalelse (förhandsbesked, bindende svar, verbindliche Auskunft) før vi åpner i hvert land.

---

## 7. Selskapsstruktur

### 7.1 Anbefalt struktur

```
Gründer-holding AS ──┐
Investorer ──────────┼──> [Merke] Group AS  (toppholding, opsjonsordning, kapital)
                     │        ├── [Merke] Tech AS  (IP, plattform, ISO 13485, MDR-produsent)
                     │        ├── [Merke] Klinikk Norge AS  (Oslo, behandlingsansvarlig)
                     │        ├── [Merke] Sverige AB / Danmark ApS / Deutschland GmbH …
                     │        └── [Merke] UK Ltd  (evt. ett Ltd per klinikk, slik Neko gjør)
```

- **Fritaksmetoden (sktl. § 2-38):** Gevinster er skattefrie. Bare 3 % av utbytte tas til inntekt, som gir 0,66 % effektiv skatt ([Skatteklagenemnda](https://www.skatteetaten.no/nn/rettskjelder/type/vedtak/skatteklagenemnda/inntektsfort-belop-etter-3-prosentregelen-i-skatteloven-2-38-sjette-ledd-og-fradrag-i-inntekt-pa-grunnlag-av-kildeskatt-pa-aksjeutbytte-betalt-i-utlandet-/)). Datterselskaper i EØS må være «reelt etablert» og drive «reell økonomisk aktivitet» ([Skatteetaten](https://www.skatteetaten.no/en/rettskilder/type/vedtak/skatteklagenemnda/er-holdingselskap-reelt-etablert-innenfor-eos-og-dermed-fritatt-for-kildeskatt-pa-utbytte/)), og det oppfyller en ekte klinikk. For datterselskaper utenfor EØS (Storbritannia og Sveits) må vi eie minst 10 % i minst 2 år, og landet kan ikke være et lavskatteland, det vil si ha under 2/3 av norsk skatt, cirka 14,7 % (egen vurdering). Sveitsiske kantoner med lav skatt, som Zug, kan falle under grensen. Zürich gjør trolig ikke det. Se også [Skatteklagenemnda om Sveits](https://www.skatteetaten.no/en/rettskilder/type/vedtak/skatteklagenemnda/fritaksmetoden-og-efta-avtalen-ved-utbytte-fra-sveitsisk-datterselskap/).
- **IP bør ligge i Tech AS i Norge.** Utviklingsfunksjonene (DEMPE: utvikling, forbedring, vedlikehold, beskyttelse og utnyttelse) sitter i Norge. Vi får SkatteFUNN, og vi unngår uttaksskatt hvis IP flyttes senere (egen vurdering). IP bør overføres til Tech AS **før** verdien vokser, altså nå.

### 7.2 Datterselskap eller filial?

| | Datterselskap (AB, ApS, GmbH, Ltd) | Filial (som NUF, men utenlands) |
|---|---|---|
| Ansvar | Begrenset til datterselskapet | Morselskapet hefter fullt |
| Lisens og tilsyn | Standard. CQC og IVO forventer en lokal juridisk person | Mulig noen steder (Zürich godtar filial i handelsregisteret), men gir mer friksjon |
| Moms på konsernavgifter | Snudd avregning, ikke fradrag | Normalt utenfor momsområdet (FCE Bank) |
| Internprising | Armlengdepris på lisens og tjenester | Fordeling av overskudd etter OECDs AOA-metode |
| Finansiering og exit | Lokale partnere og legeeierskap er mulig, og selskapet kan selges | Vanskelig |

**Anbefaling:** Bruk datterselskap per land. En filial kan bare være aktuell for et kort pilotprosjekt.

### 7.3 Internprising

Armlengdeprinsippet følger av sktl. § 13-1 og OECDs retningslinjer kap. VI om immaterielle verdier ([CMS](https://cms.law/en/int/expert-guides/cms-expert-guide-to-transfer-pricing-documentation/norway)). Konsern med under 250 ansatte og enten salgsinntekt på høyst 400 MNOK eller balanse på høyst 350 MNOK slipper full dokumentasjon. Opplysningsplikten i skattemeldingen gjelder likevel når kontrollerte transaksjoner overstiger 10 MNOK eller mellomværender overstiger 25 MNOK ([Skatteetaten](https://www.skatteetaten.no/bedrift-og-organisasjon/rapportering-og-bransjer/bransjer-med-egne-regler/internprising/rapportere-og-dokumentere/)).

Anbefalt modell (estimat, egen vurdering):
- Lisens for plattformen: 4–8 % av omsetningen.
- Fellestjenester (ledelse, IT, merkevare): kostnad + 5–10 %.

Kildeskatt på royalty fra Tyskland og Storbritannia kan reduseres til 0 etter skatteavtalene, men det krever fritaksattest på forhånd (egen vurdering). EUs rente- og royaltydirektiv gjelder ikke for Norge.

### 7.4 Opsjoner for ansatte

**Norsk ordning for oppstartsselskaper (sktl. § 5-14), utvidet 13.3.2025** ([Skatteetaten](https://www.skatteetaten.no/en/business-and-organisation/reporting-and-industries/third-part-data/bank-finans-og-forsikring/opsjoner-i-oppstartsselskap/om-ordningen-med-tildelte-opsjoner-i-sma-oppstartsselskaper/), [Lavli](https://lavli.no/ressurser/aksjer/opsjoner/skatteregler)):

| Vilkår | Grense |
|---|---|
| Årsverk året før tildeling | ≤ 150 (tidligere 50) |
| Balansesum | ≤ 200 MNOK (tidligere 80) |
| Driftsinntekter | ≤ 80 MNOK |
| Selskapets alder | ≤ 12 år |
| Markedsverdi av aksjene per ansatt | ≤ 3 MNOK |
| Markedsverdi av aksjene per selskap | ≤ 60 MNOK |
| Den ansatte | ≥ 25 t/uke, eier ≤ 5 % |
| Skatt | Ingen skatt ved tildeling eller innløsning. Skatt som aksjegevinst ved salg, og ingen arbeidsgiveravgift |

Driftsinntektene stiger fort med flere klinikker. Grensen på 80 MNOK kan nås allerede med 2–3 klinikker (egen vurdering). **Vi bør derfor tildele bredt og tidlig, før vi går over grensen.** Ansatte i utlandet skattlegges i landet der de bor. Sverige har «kvalificerade personaloptioner», Tyskland har § 19a EStG og Storbritannia har EMI/CSOP. Om disse ordningene kan brukes på opsjoner i et norsk morselskap må avklares land for land. Alternativet er lokale opsjonsplaner eller syntetiske opsjoner.

---

## 8. Varemerke

| Rute | Dekning | Offisielle gebyrer | Kilde |
|---|---|---|---|
| Patentstyret (NO) | Norge | Fra 3 800 kr | [Patentstyret](https://patentstyret.no/en/trademark/prepare-for-the-trademark-application) |
| EUIPO (EUTM) | EU-27 (ikke NO, UK eller CH) | 850 € for én klasse, 50 € for klasse nummer to, 150 € for hver klasse fra nummer tre | [Thaon & Co 2026](https://thaonco.com/?p=58608) (sekundærkilde) |
| Madrid (WIPO) | Utpeking av EU, UK, CH, US | Grunnavgift CHF 653 / 903 (farger) + avgift per land (egen vurdering, sjekk WIPOs kalkulator) | – |
| EUIPO SME Fund 2026 | Refusjon av 75 %, maks 700 € | Bare for SMB-er etablert i EU, så et norsk AS er trolig ikke kvalifisert (egen vurdering) | [EU IP Helpdesk](https://intellectual-property-helpdesk.ec.europa.eu/news-events/news/applications-are-open-2026-sme-fund-2026-02-10_en) |

**Plan:** Søk i Norge nå i klasse 44 (medisinske tjenester), 9 (app og programvare), 42 (SaaS) og eventuelt 10 og 41. Søk deretter via Madrid innen 6 måneder med prioritet, med EU, Storbritannia og Sveits som utpekte områder. Samlet kostnad med fullmektig er om lag 60–120 000 kr (estimat, egen vurdering). Vi bør sjekke navnet mot «Neko» og andre merker i klasse 44 i alle målland.

---

## 9. Sjekkliste per land

| Land | Trinn | Tid til lisens | Kostnad (gebyr + rådgivning, estimat) |
|---|---|---|---|
| **Sverige** | AB → verksamhetschef (lege) → melding til IVO 1–2 mnd før → system for patientsäkerhet og Lex Maria → journal etter Patientdatalagen → förhandsbesked om moms | 3–5 mnd | 150–300 000 SEK |
| **Danmark** | ApS → registrering hos STPS før start → markedsføring etter dansk sundhedslov → **bindende svar om moms** | 2–4 mnd | 150–300 000 DKK |
| **Finland** | Oy → søknad til Soteri hos LVV → ansvarlig leder → finsk og svensk språk | 4–9 mnd | 20–40 000 € |
| **Tyskland** | Velg delstat (unngå Bayern for GmbH) → GmbH med ärztliche Leitung → Approbation og FSP for legene → **prismodell etter GOÄ** → gjennomgang av reklame etter HWG → verbindliche Auskunft om moms | 4–9 mnd | 40–100 000 € |
| **Nederland** | Avklar WBO (kreft og hud) → meldeplikt og eventuell tillatelse etter Wtza → klageordning og tvisteorgan etter Wkkgz → intern tilsynsmann | 6–18+ mnd | 50–150 000 € |
| **Storbritannia** | Ltd per klinikk → CQC (Diagnostic & screening) → Registered Manager + DBS → GMC-registrerte leger → UK Responsible Person for egen programvare | 3–6 mnd | 30–80 000 £ + CQC-avgift |
| **Sveits** | AG eller filial → anerkjennelse hos MEBEKO → BAB for fagansvarlig → Betriebsbewilligung (ZH: CHF 1 000) → CH-REP og swissdamed | 3–6 mnd | 50–100 000 CHF |
| **Irland** | Ltd → leger registrert i Medical Council → opplegg for åpenhet etter hendelser → forbered lisens hos HIQA | 2–4 mnd | 20–50 000 € |

---

## 10. Anbefaling til gründer

1. **Bygg for Europa fra dag én, og gjør det før Oslo åpner (Q1–Q2 2027).** Opprett Group AS og Tech AS, og legg IP og plattform i Tech AS før verdien vokser. Klinikk Norge AS blir behandlingsansvarlig. Tildel opsjoner etter § 5-14 tidlig. Søk varemerke i Norge og via Madrid.
2. **Oslo 2027 skal bare bruke CE-merket utstyr fra leverandører.** Egen programvare begrenses til funksjoner som ikke er medisinsk utstyr. Start arbeidet med ISO 13485 i Tech AS i 2027, med mål om CE klasse IIa for KI-modulen i 2029, i god tid før høyrisikokravene i KI-forordningen gjelder fra 2.8.2028. Unntaket for egentilvirkning holder ikke i en struktur med flere selskaper.
3. **Rekkefølge for landene, basert på regulatorisk friksjon:**
   - (1) **Sverige eller Danmark** i 2028. Begge har bare registrering. Velg Danmark bare hvis bindende svar om moms er positivt. København har ingen Neko-klinikk, mens Stockholm har det.
   - (2) **Sveits (Zürich) og Storbritannia** i 2029. Prosessene er tydelige og betalingsviljen høy. Storbritannia har tung konkurranse fra Neko.
   - (3) **Tyskland** etter ny GOÄ, tidligst 2028–2029, med en prismodell som følger GOÄ.
   - (4) **Nederland sist**, og bare etter at WBO er avklart.
   - **Irland** kan være et engelskspråklig EU-alternativ mens det fortsatt ikke er lisensplikt.
4. **Moms:** Be om bindende forhåndsuttalelse i hvert land før vi setter pris. Bygg inn en buffer på 20–25 % i Danmark og Tyskland. Hold konsernavgiftene lave.
5. **Data:** Lagre i EØS, med egne krypteringsnøkler. Ett behandlingsansvarlig selskap per land. Tech AS er databehandler. Bygg støtte for EHDS-formatet inn i appen.

---

## 11. Risikoer og åpne spørsmål

| Risiko | Sannsynlighet og konsekvens | Tiltak |
|---|---|---|
| WBO stopper hudscreening i Nederland | Høy / høy | Legg Nederland sist, be om juridisk vurdering og vurder en NL-versjon uten kreftscreening |
| Momsplikt i Danmark og Tyskland | Middels–høy / høy (–20–25 % i margin) | Bindende svar, prisbuffer |
| GOÄ-regler gjør pakkepris umulig i Tyskland | Høy / middels | Faktura med GOÄ-posisjoner, følg reformen i 2028 |
| Svensk tillatelsesplikt fra 2030 (SOU 2026:61) | Middels / middels | Dokumenter eierskap og ledelse slik at det tåler IVOs vurdering. Åpner vi før 2030 med IVO-melding, gjelder overgangsregelen til 31.12.2032 (korrigert) |
| CE-merking av egen programvare tar mer enn 18 mnd | Middels / høy | Start QMS i 2027 og del arkitekturen i en MD-del og en ikke-MD-del |
| DPF faller i EU-domstolen («Schrems III») | Middels / middels | Ingen helsedata hos amerikanske leverandører uten EØS-lagring og egne nøkler |
| Faglig motstand mot screening av friske (Vælg Klogt, Socialstyrelsen) | Høy / middels | Tydelige protokoller for oppfølging av funn i egen regi, og publisering av data |

**Åpne spørsmål:** (a) Gjeldende årsgebyr hos STPS for 2026. (b) Gebyr og saksbehandlingstid for Wtza. (c) Gebyrer hos LVV i Finland for 2026 (siden var blokkert). (d) Om Sveriges, Tysklands og Storbritannias opsjonsordninger kan brukes på opsjoner i et norsk morselskap. (e) EØS-innlemmelse av EHDS og KI-forordningen i Norge. (f) Om en fast pris er mulig i Tyskland hvis de delene som ikke er legearbeid skilles ut. (g) Om Neko har fått bindende svar om moms i Sverige og Storbritannia.

---

## 12. Kilder

- DMP, lovverk for medisinsk utstyr: https://www.dmp.no/en/medical-devices/guidance-and-regulations/the-legislation-for-medical-devices
- DMP, veileder om egentilvirkning: https://www.dmp.no/globalassets/documents/medisinsk-utstyr/legemiddelverkets-veileder---egentilvirkning-av-medisinsk-utstyr.pdf
- MDCG 2023-1: https://health.ec.europa.eu/system/files/2023-01/mdcg_2023-1_en.pdf
- GOV.UK, CE-merke godtas på ubestemt tid (21.10.2026): https://www.gov.uk/government/news/government-confirms-indefinite-recognition-of-ce-marked-medical-devices
- Swissmedic, plikter for økonomiske aktører: https://www.swissmedic.ch/dam/swissmedic/en/dokumente/medizinprodukte/mep_urr/mu600_00_016d_mb_pflichten_wirtschaftsakteure_ch.pdf.download.pdf/MU600_00_016e_MB_Obligations_Economic_Operators_CH.pdf
- Swissmedic, frist for swissdamed: https://www.swissmedic.ch/swissmedic/en/home/medical-devices/medizinprodukte-datenbank/swissdamed-informationen/frist-produktregistrierung-in-swissdamed.html
- BAG, regelverk for medisinsk utstyr: https://www.bag.admin.ch/en/medical-devices-legislation
- MedTech Europe, EU–CH (25.3.2026): https://www.medtecheurope.org/wp-content/uploads/2026/03/20260325_eu_ch_press-release.pdf
- MedTech Europe, MDR-undersøkelse 2022: https://www.medtecheurope.org/wp-content/uploads/2022/07/medtech-europe-survey-report-analysing-the-availability-of-medical-devices-in-2022-in-connection-to-the-medical-device-regulation-mdr-implementation.pdf
- Baker McKenzie, forslag om revisjon av MDR: https://healthcarelifesciences.bakermckenzie.com/2025/12/19/the-eus-2025-proposal-to-simplify-the-medical-and-in-vitro-diagnostic-devices-regulations-mdr-ivdr/
- Neko Scan Facts: https://www.nekohealth.com/scan-facts
- Atta Systems, KI-omnibus: https://blog.atta.systems/eu-ai-act-omnibus-medical-device-software/
- TrustedTraceMed: https://trustedtracemed.com/resources/eu-ai-act-mdr-2026.html
- Regjeringen, KI-lov: https://www.regjeringen.no/no/aktuelt/tung-vil-sende-ki-loven-med-endringer-pa-horing/id3169693/
- Regjeringen, EØS-notat om omnibus VII: https://www.regjeringen.no/no/sub/eos-notatbasen/notatene/2026/juni/omnibus-vii-regelforenklinger-i-ki-forordningen/id3163842/
- IVO, instruksjoner for vårdgivarregistret: https://www.IVO.se/globalassets/dokument/publikationer/register/instruktioner-vardgivarregistret.pdf
- Ds 2025:17: https://www.regeringen.se/contentassets/c613efd19cde4d97929e9114dcc382bd/ds-2025_17.pdf
- SOU 2026:61: https://lagen.nu/sou/2026:61
- Dagens PS om Neko: https://www.dagensps.se/foretag/digitalisering-ai/neko-health-daniel-eks-kroppsskanningsforetag-tar-in-nya-pengar-trots-lakarskepsis/
- BEK 1206/2024 om behandlingssteder: https://www.retsinformation.dk/api/pdf/246205
- Altinget om Vælg Klogt: https://www.altinget.dk/sundhed/artikel/medlem-af-vaelg-klogts-styregruppe-anbefalingen-om-at-undgaa-helbredstjek-er-en-milepael-i-sundhedsvaesenet
- DSAM/FYAM, høringssvar: https://content.dsam.dk/guides/fyam/horingssvar-til-vaelg-klogts-anbefaling-om-sundhedstjek.pdf
- tax.dk, D.A.5.1.5: https://tax.dk/jv/da/D_A_5_1_5.htm
- Valtioneuvosto, gebyrer for LVV 2026: https://valtioneuvosto.fi/-/10623/valtioneuvosto-vahvisti-lupa-ja-valvontaviraston-maksut-vuodelle-2026
- Kanta/Valvira, mot LVV: https://www.kanta.fi/documents/portlet_file_entry/20143/03.+Valviran+ajankohtaiset+%E2%80%93+Kohti+Lupa-+ja+valvontavirastoa.pdf/cc4e186f-2139-9821-1e81-50f6b45d5a0d
- HE 181/2026: https://www.edilex.fi/he/20260181
- Vero.fi, moms på helse- og sykepleie: https://www.vero.fi/sv/Detaljerade_skatteanvisningar/anvisningar/48270/mervardesbeskattning-av-halso-och-sjukvard2/
- Baker Tilly, EU-domstolen om MVZ: https://www.bakertilly.de/en/post/after-ecj-ruling-financial-investors-still-have-no-direct-access-to-medical-care-centers
- Bayerisches Ärzteblatt om GmbH-forbud: https://www.bayerisches-aerzteblatt.de/fileadmin/aerzteblatt/ausgaben/2015/10/einzelpdf/BAB_10_2015_506_508.pdf
- beck-aktuell, BGH III ZR 38/23: https://www.beck-aktuell.de/heute-im-recht/rechtsprechung/bgh-iii-zr-38-23-ambulante-versorgung-durch-uniklinik-goae-2024-05-03
- BÄK om BGH-dommen og GOÄ: https://www.bundesaerztekammer.de/fileadmin/user_upload/BAEK/Themen/Honorar/GOAE/2024-07-10_Gorlas_Urteil_des_BGH_zum_Geltungsbereich_der_GOAE.pdf
- PKV, utkast til ny GOÄ: https://www.pkv.de/verband/presse/pressemitteilungen/goae-entwurf-erfolgreiche-aktualisierung-als-basis-fuer-ein-zuegiges-verordnungsverfahren/
- Verbraucherzentrale om legereklame: https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/aerzte-und-kliniken/wie-aerztinnen-und-aerzte-werben-duerfen-55121
- HWG: https://www.gesetze-im-internet.de/heilmwerbg/BJNR006049965.html
- Ärzte Zeitung, momsfelle ved forebygging: https://www.aerztezeitung.de/Wirtschaft/Umsatzsteuerfalle-Praevention-268799.html
- Hessen, merkblad for EU-leger: https://hlfgp.hessen.de/sites/hlfgp.hessen.de/files/2025-09/merkblatt_eu_medizin_1.pdf
- Niedersachsen, Fachsprachprüfung: https://www.nizza.niedersachsen.de/download/221522/Aerztin_Arzt_Informationsblatt_Fachsprachpruefung.pdf
- RIVM, bodyscans: https://www.rivm.nl/gezondheidstesten/bodyscans
- Tweede Kamer 2026: https://www.tweedekamer.nl/downloads/document?id=2026D47112
- kst 36686-3: https://zoek.officielebekendmakingen.nl/kst-36686-3.html
- Dirkzwager om Wtza: https://www.dirkzwager.nl/kennis/artikelen/onderaannemers-pgb-aanbieders-aanbieders-van-onverzekerde-zorg-eerstelijns-zorgaanbieders-opgelet-vraag-tijdig-een-wtza-vergunning-aan
- CQC, oppføringer for Neko: https://www.cqc.org.uk/location/1-22145512784 og https://www.cqc.org.uk/location/1-25634616864/registration-info
- Companies House, Neko Health London Ltd: https://find-and-update.company-information.service.gov.uk/company/15449532
- RWK Goodman, CQC 2026: https://www.rwkgoodman.com/info-hub/sct-hsc-what-does-cqc-registration-look-like-in-2026/
- Pabau, CQC-registrering: https://pabau.com/blog/how-to-get-cqc-registered/
- eWeek om Nekos priser: https://www.eweek.com/news/neko-health-us-body-scan/
- Neko, New York: https://www.nekohealth.com/gb/en/press/neko-health-is-opening-in-new-york-city
- HMRC VAT Notice 701/57: https://www.gov.uk/guidance/health-professionals-pharmaceutical-products-and-vat-notice-70157
- HMRC VATHLT2011: https://gov.uk/hmrc-internal-manuals/vat-health/vathlt2011
- Zürich, Betriebsbewilligung: https://www.zh.ch/de/gesundheit/gesundheitsberufe/bewilligungen/betriebsbewilligung/arzt-betriebsbewilligung-beantragen.html
- FMH, juridisk veileder: https://leitfaden.fmh.ch/rechtlicher-leitfaden/2-rahmenbedingungen-des-arztes/23-berufsausuebung-zulassung.pdf?c=76343
- BAG, EU-diplom: https://www.bag.admin.ch/de/gesuch-einreichen-fuer-ein-diplom-der-medizinalberufe-aus-einem-eu-efta-staat
- HIQA, virksomhetsplan 2026: https://www.hiqa.ie/sites/default/files/2026-04/HIQA-Business-Plan-2026.pdf
- Law Society Gazette: https://www.lawsociety.ie/gazette/top-stories/2024/september/landmark-patient-safety-law-now-in-effect/
- Helsedirektoratet, gebyr og saksbehandlingstid: https://www.helsedirektoratet.no/autorisasjon-og-spesialistutdanning/autorisasjon-og-lisens/sok-om-autorisasjon-og-lisens/gebyr-og-saksbehandlingstid
- Tidsskriftet om språkkrav: https://tidsskriftet.no/sites/default/files/generated_pdfs/48917-lave-spr%C3%A5kkrav-til-leger-fra-utlandet.pdf
- SLF, kunnskapsprøve: https://slf.se/app/uploads/2025/11/nytt-nationellt-kunskapsprov-for-lakarlegitimation-final-251126.pdf
- Riksdagen, svar 2026: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svar-pa-skriftlig-fraga/undermalig-lakarutbildning-i-vissa-eu-lander_hd12816/
- BEK om autorisasjon (DK): https://www.retsinformation.dk/api/pdf/244627
- BEK nr. 1662 af 8.12.2025 om gebyr for autorisation m.v. (DK, i kraft 1.1.2026): https://www.retsinformation.dk/eli/lta/2025/1662/pdf (lagt til i kvalitetssjekk)
- Skattestyrelsen, SKM2011.48.SR og SKM2008.490.SR (moms på helsesjekker), omtalt i Den juridiske vejledning D.A.5.1: https://tax.dk/jv/da/D_A_5_1_5.htm (lagt til i kvalitetssjekk)
- IAPP om Latombe: https://iapp.org/news/a/european-general-court-dismisses-latombe-challenge-upholds-eu-us-data-privacy-framework
- Normen om overføringsgrunnlag: https://www.helsedirektoratet.no/normen/bruk-av-skytjenester-til-behandling-av-helse-og-personopplysninger/anskaffelser-ved-bruk-av-skytjenester/krav-til-overforingsgrunnlag-ved-bruk-av-databehandler-utenfor-eu-eos
- Freeths om adekvans for UK: https://www.freeths.co.uk/insights-events/legal-articles/2026/european-commission-renews-uk-adequacy-decisions-until-27-december-2031/
- Kommisjonen om EHDS: https://health.ec.europa.eu/ehealth-digital-health-and-care/european-health-data-space-regulation-ehds_en
- Taylor Wessing om EHDS: https://www.taylorwessing.com/en/international-life-sciences-newsletter/life-sciences-legal-lens-vol-2/ehds-implementation-preparing-for-health-data-access-and-reuse
- Makesworth om EU-domstolen og moms: https://makesworth.co.uk/decisions-of-the-court-of-justice-of-the-european-union-cjeu-regarding-vat-on-medical-services/
- EUs momskomité WP 981: https://circabc.europa.eu/sd/a/bb3e7749-a248-44a3-b57c-d2636d8ac40c/WP%20981%20-%20Combined%20lifestyle%20intervention.pdf
- Skatteetaten M-3-2.2: https://www.skatteetaten.no/rettskilder/type/handboker/merverdiavgiftshandboken/2020/M-3/M-3-2/M-3-2.2/
- Skatteverket kap. 26: https://www.skatteverket.se/download/18.84f6651040cdcb1b480002509/1708608248316/kap26.pdf
- HFD 2016 ref. 82: https://domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2016/hfd-2016-ref.-82.pdf
- Skatteetaten, opsjoner i oppstartsselskaper: https://www.skatteetaten.no/en/business-and-organisation/reporting-and-industries/third-part-data/bank-finans-og-forsikring/opsjoner-i-oppstartsselskap/om-ordningen-med-tildelte-opsjoner-i-sma-oppstartsselskaper/
- Lavli, skatteregler for opsjoner: https://lavli.no/ressurser/aksjer/opsjoner/skatteregler
- Skatteklagenemnda, 3 %-regelen: https://www.skatteetaten.no/nn/rettskjelder/type/vedtak/skatteklagenemnda/inntektsfort-belop-etter-3-prosentregelen-i-skatteloven-2-38-sjette-ledd-og-fradrag-i-inntekt-pa-grunnlag-av-kildeskatt-pa-aksjeutbytte-betalt-i-utlandet-/
- Skatteklagenemnda, reelt etablert: https://www.skatteetaten.no/en/rettskilder/type/vedtak/skatteklagenemnda/er-holdingselskap-reelt-etablert-innenfor-eos-og-dermed-fritatt-for-kildeskatt-pa-utbytte/
- Skatteklagenemnda, Sveits og EFTA: https://www.skatteetaten.no/en/rettskilder/type/vedtak/skatteklagenemnda/fritaksmetoden-og-efta-avtalen-ved-utbytte-fra-sveitsisk-datterselskap/
- Skatteetaten, internprising: https://www.skatteetaten.no/bedrift-og-organisasjon/rapportering-og-bransjer/bransjer-med-egne-regler/internprising/rapportere-og-dokumentere/
- CMS om internprising i Norge: https://cms.law/en/int/expert-guides/cms-expert-guide-to-transfer-pricing-documentation/norway
- Patentstyret: https://patentstyret.no/en/trademark/prepare-for-the-trademark-application
- Thaon & Co, EU-varemerke 2026: https://thaonco.com/?p=58608
- EU IP Helpdesk, SME Fund 2026: https://intellectual-property-helpdesk.ec.europa.eu/news-events/news/applications-are-open-2026-sme-fund-2026-02-10_en
