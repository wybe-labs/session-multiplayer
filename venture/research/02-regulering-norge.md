# 02 – Regulering og juridiske krav: privat forebyggende helsesjekk-klinikk i Oslo

**Dato:** 12.12.2026. **Status:** Research-notat for founder. Dette er ikke juridisk rådgivning. Alle lovhenvisninger er sjekket mot Lovdata eller myndighetskilder i desember 2026, med mindre noe annet står.
**Valutakurs brukt:** 1 EUR = 10,7 NOK (tredjepartskurs per 2.12.2026, [45]). Nesten alle tall under er oppgitt i NOK fra kilden.

---

## 1. Sammendrag

- **Ingen generell konsesjon kreves i dag.** En helprivat klinikk uten offentlig avtale trenger ingen etableringsgodkjenning. Den omfattes likevel fullt ut av spesialisthelsetjenesteloven (§ 1-2: «staten og private»). Det betyr krav om forsvarlighet (§ 2-2), systematisk kvalitetsarbeid (§ 3-4 a) og varsling av alvorlige hendelser (§ 3-3 a) [2]. Stortinget vedtok i juni 2025 en utvidet hjemmel for å kreve godkjenning av private (§ 4-1). Vi fant ingen forskrift som tar hjemmelen i bruk per desember 2026 [12][13].
- **Én godkjenning kan likevel slå inn.** Forskrift om medisinsk laboratorie- og røntgenvirksomhet (FOR-2000-12-01-1276) krever godkjenning fra Helsedirektoratet før oppstart (§ 6). Kravet gjelder hvis vi driver frittstående laboratorie- eller bildediagnostikk som ikke bare er en «lite vesentlig del» av tjenesten (§ 2). Da kreves også en legespesialist i fagfeltet (§ 5) [5]. Austad Diagnostikk ble i 2026 bedt om å søke slik godkjenning for helsesjekk med ultralyd [9]. **Vårt valg: ingen ultralyd, røntgen eller DEXA i første versjon, og blodprøver analyseres av et eksternt laboratorium.**
- **Den største juridiske risikoen er innholdet i tjenesten, ikke lisens.** 24.09.2026 kom Statens helsetilsyn til at en privat helsesjekk av personer uten symptomer brøt fem bestemmelser [9]:
  - spesialisthelsetjenesteloven § 2-2 (forsvarlighet)
  - helsepersonelloven § 4 og § 16 (forsvarlighet og organisering)
  - helsepersonelloven § 6 (unødvendig tidsbruk og utgift)
  - helsepersonelloven § 10 (informasjon til pasienten)
  - helsepersonelloven § 13 (markedsføring)

  Vi må bygge tjenesten slik at den tåler nøyaktig samme vurdering.
- **NPE:** Vi må melde oss til Norsk pasientskadeerstatning senest én uke etter at vi begynner å yte helsehjelp (NPE-forskriften § 9). Tilskuddet per årsverk i 2027 er [7]:

  | Gruppe | Tilskudd 2027 |
  |---|---|
  | Leger uten spesialitet | 27 800 kr |
  | Legespesialister | 76 000 kr |
  | Sykepleiere og bioingeniører | 560 kr |
- **Merverdiavgift:** Skanning og legekonsultasjon er unntatt (mval. § 3-2). Skatteetaten nevner «allmenne helseundersøkelser» eksplisitt som unntatt [22]. Ulempen er at vi ikke får fradrag for inngående mva. Det gjør utstyr og oppussing om lag 25 % dyrere.
- **Medisinsk utstyr:** Alt klinisk utstyr og all programvare må være CE-merket etter MDR (EU) 2017/745. Brukerpliktene står i håndteringsforskriften §§ 7–17, blant annet melding til DMP etter § 16 [6]. Egenutviklet AI som tolker funn er medisinsk utstyr, normalt klasse IIa eller høyere (MDR regel 11). Høyrisikokravene i EUs KI-forordning for MDR-produkter er utsatt til **2.8.2028** [29]. Den norske KI-loven ventes lagt fram for Stortinget våren 2027 [30].
- **Personvern og e-helse:** Behandlingen bygger på GDPR art. 9 og pasientjournalloven. Vi må gjøre en DPIA og følge Normen v7.1 [25][26]. Fra 2027 krever Norsk helsenett eget medlemskap for alle selvstendige helsevirksomheter. Prisen er 1 495–8 826 kr per måned, avhengig av omsetning (2026-priser) [24].
- **Epikrise:** Vi har plikt til å sende epikrise til fastlegen (helsepersonelloven § 26, i kraft fra 1.7.2026) med mindre pasienten motsetter seg det (§ 29) [1][37]. Debatten om at private helsesjekker sender regningen for oppfølging videre til fastlegene er det viktigste omdømmespørsmålet vi har [17][18].
- **Angrerett:** Den norske angrerettloven har ikke noe unntak for helsetjenester. Online booking gir derfor 14 dagers angrerett (§ 21). Unntaket i § 22 c gjelder bare når tjenesten er levert fullt ut etter uttrykkelig samtykke [8].
- **Kostnad (estimat, egen vurdering):** Etablering koster om lag 0,5–3,1 MNOK i juridisk arbeid og compliance (middels 1,2 MNOK). Høy-scenariet inkluderer forberedelse til CE-merking av egen AI. Løpende kostnad er 0,45–1,3 MNOK per år (middels 0,75 MNOK).

---

## 2. Detaljert gjennomgang

### 2.1 Selskapsform og registrering

| Tema | Krav | Kilde / status |
|---|---|---|
| Selskapsform | AS. Minste aksjekapital er 30 000 kr (aksjeloven § 3-1) | Kjent regel, Lovdata [51]. Verifiser ved stiftelse |
| Registreringsgebyr | 6 825 kr digitalt (7 912 kr på papir) i Foretaksregisteret, 2026-sats | Brreg [35] |
| Næringskode | Velg kode under 86 (helsetjenester). Koden styrer blant annet plikten til bedriftshelsetjeneste | Arbeidstilsynet [33] |
| Mva-registrering | Bare hvis avgiftspliktig omsetning (app, produkter) passerer 50 000 kr på 12 måneder | mval. § 2-1 [52] |
| Navn | Betegnelsen «sykehus» kan bindes til vilkår i forskrift (shtjl. § 3-8 a) og bør unngås. «Klinikk» er ikke beskyttet | [2][12] |

**Anbefalt struktur:** Ett drifts-AS som eier klinikk, pasientjournal og helsepersonell. Vurder et eget holding-AS for investorer. Hold avgiftspliktige tilleggstjenester atskilt i regnskapet, se 2.10.

### 2.2 Trengs godkjenning eller lisens?

| Aktivitet | Godkjenning? | Hjemmel | Vår beslutning |
|---|---|---|---|
| Privat klinikk med legekonsultasjon og helseundersøkelse | Nei, ingen generell godkjenning i dag. Departementet *kan* innføre krav i forskrift | Shtjl. § 4-1, endret 2025 (Prop. 114 L (2024–2025), Innst. 399 L) [2][12][13][50] | Følg med på forskriftsarbeidet. Hjemmelen skal blant annet «sikre nødvendige helsepersonellressurser» til det offentlige, og kan derfor ramme rekrutteringen vår |
| Frittstående laboratorium eller bildediagnostikk (røntgen, i praksis også ultralyd) | **Ja**, Helsedirektoratet må godkjenne før oppstart. Kravet gjelder ikke når slik virksomhet er en «lite vesentlig del» av tjenesten og ikke bygger på henvisning | FOR-2000-12-01-1276 §§ 2, 5, 6 [5]. Austad-saken [9] | Ingen ultralyd eller røntgen i versjon 1. Hurtigtester (POCT) holdes som en liten del av tjenesten. Blodprøver analyseres av et godkjent eksternt laboratorium |
| Røntgen, DEXA eller CT | Melding eller godkjenning hos DSA etter strålevernforskriften | DSA-veileder 5 [53] | Ikke i versjon 1 |
| Prediktive genetiske tester | **Ja**, Helsedirektoratet må godkjenne virksomheten. Det kreves også genetisk veiledning og skriftlig samtykke | Bioteknologiloven § 7-1 og § 5-5 [31] | Ikke i versjon 1 |
| Personellets autorisasjon | Alle må ha autorisasjon eller lisens, som sjekkes i HPR | Hpl. §§ 48, 48 a [1] | Sjekk ved ansettelse og hvert år |

**Lovgrunnlag:** Helsetilsynet behandlet i Austad-saken en helprivat helsesjekk etter spesialisthelsetjenesteloven § 2-2 [9]. Vi legger derfor til grunn at vi er «privat spesialisthelsetjeneste» i lovens forstand, og ikke kommunal helse- og omsorgstjeneste.

### 2.3 Kjerneplikter for virksomheten og helsepersonellet

| Regel | Innhold (kort) | Konsekvens for oss |
|---|---|---|
| Hpl. § 4 | Faglig forsvarlighet og omsorgsfull hjelp | Hver test må ha en dokumentert indikasjon og en plan for oppfølging |
| Hpl. § 5 | Oppgaver kan delegeres til medhjelpere under kontroll og tilsyn | Sykepleiere og bioingeniører kan ta blodprøver og gjøre målinger. Kompetansen dokumenteres |
| Hpl. § 6 | Helsehjelp skal ikke påføre pasient, trygd «eller andre» unødvendig tidstap eller utgift | Austad ble felt på denne. Vi skal ikke ta prøver «for sikkerhets skyld», og vi skal ikke skyve oppfølgingen over på fastlegen uten grunn |
| Hpl. § 10 og pbrl. § 3-2 | Pasienten skal få informasjon, også om risiko og ulemper | Balansert informasjon før kjøpet: falske positive, tilfeldige funn og falsk trygghet |
| Hpl. § 13 | Markedsføring skal være «forsvarlig, nøktern og saklig» | Gjelder også virksomheten, ikke bare den enkelte lege [36]. Medisinsk direktør godkjenner all markedsføring på forhånd |
| Hpl. § 16 | Virksomheten skal organiseres slik at personellet kan overholde pliktene sine | Lederansvar, skriftlige prosedyrer og tid nok per pasient |
| Hpl. §§ 21–29 | Taushetsplikt og tilgjengeliggjøring. Kapittelet ble omskrevet fra 1.7.2026, og «snoking» er nå forbudt etter § 21 [37] | Tilgangsstyring og logging i pasientjournalen |
| Hpl. § 26 | Epikrise til henvisende lege, til lege som skal følge opp og til fastlegen | Strukturert epikrise. Pasienten kan motsette seg (§ 29) |
| Hpl. §§ 39–40 | Journalplikt etter god yrkesskikk | Journalsystem (EPJ) som følger pasientjournalforskriften (FOR-2019-03-01-168) [54] |
| Hpl. § 20 | Melding og tilskudd til NPE | Se 2.5 |
| Shtjl. § 2-2 | Forsvarlige tjenester | Brudd gir tilsynssak mot virksomheten |
| Shtjl. § 3-3 a | Melding om alvorlige hendelser til Statsforvalteren og Ukom innen 5 virkedager, med kopi til Helsetilsynet | Rutine for varsling |
| Shtjl. § 3-4 a og forskrift om ledelse og kvalitetsforbedring (FOR-2016-10-28-1250) | Styringssystem: planlegge, gjennomføre, evaluere og korrigere (§§ 6–9). Hele systemet gjennomgås minst én gang i året (§ 8) | Kvalitetssystem (QMS) og avvikssystem fra første dag [4] |
| Pbrl. §§ 4-1, 5-1, 5-2, 7-4 | Samtykke, innsyn, retting og anmodning om tilsyn | Innsyn i appen. Klageprosedyre |

**Medisinsk ansvarlig lege:** Loven har ingen egen stillingstittel for dette i en privat klinikk. Ansvaret følger av hpl. § 16 og forskrift om ledelse § 3. Hvis vi en dag trenger godkjenning etter FOR-1276, må vi ha en legespesialist i fagfeltet (§ 5). Vi ansetter en **medisinsk direktør med spesialitet i allmennmedisin** og skriftlig delegert faglig ansvar.

**Tilsyn i Oslo:** Statsforvalteren i Østfold, Buskerud, Oslo og Akershus behandler anmodninger om tilsyn (pbrl. § 7-4 a) og meldinger om hendelser. Statens helsetilsyn tar prinsipielle saker selv, slik Austad-saken viser [9][38].

### 2.4 Austad-saken som mal: funn og vårt designsvar

Helsetilsynet konkluderte 24.09.2026 og satte svarfrist 1.11.2026 [9][10][11]. Fylkeslegen sa at «for mye» også kan være uforsvarlig [10].

| Funn hos Austad | Vårt designsvar |
|---|---|
| Ultralyden fungerte som «generell screening-undersøkelse», også på personer under 25 år uten klinisk grunn | Aldersgrense på minst 30 år for full skanning. Et anamneseskjema avgjør hvilke moduler hver kunde får. Hver test har en skriftlig indikasjon |
| Unødvendig ressursbruk (hpl. § 6) | Bare tester med dokumentert prognostisk verdi. Ingen tumormarkører. PSA bare etter samtale med lege |
| Informasjonen var «utilstrekkelig og ubalansert» (hpl. § 10) | Obligatorisk «før du kjøper»-side med ulemper og tall for falske positive. Kunden bekrefter at den er lest |
| Markedsføringen koblet screening av symptomfrie til «forebyggende helse» og var misvisende (hpl. § 13) | Liste over forbudte påstander («oppdag kreft tidlig», «forebygg sykdom»). Vi beskriver tjenesten som en «helseundersøkelse med legesamtale» |
| Ikke kritisert: journal (§§ 39–40) og epikrise (§ 26) | Vi beholder disse rutinene |

### 2.5 NPE og forsikring

**Tilskudd til NPE per årsverk** (NPE-forskriften § 10, Lovdata) [7]:

| Risikoklasse | Typisk personell | 2025 | 2026 | 2027 |
|---|---|---|---|---|
| 1 | Sykepleier, bioingeniør, helsesekretær, radiograf | 560 | 560 | 560 |
| 6 | «Øvrige leger» (uten spesialitet) | 26 400 | 27 000 | 27 800 |
| 7 | «Øvrige legespesialister» | 72 000 | 74 000 | 76 000 |
| 9 | Øyespesialister | 247 000 | 254 000 | 261 000 |

Merk: Tabellen er tolket fra Lovdata-teksten. Kontroller riktig risikoklasse med NPE før budsjettering.

- **Melding:** Senest én uke etter at vi begynner å yte helsehjelp. Endringer i bemanningen meldes innen 1. februar hvert år (§ 9). Tilskudd over 80 000 kr kan deles i inntil fire avdrag (§ 6) [7].
- **Hvis vi ikke betaler:** NPE kan kreve tilbake erstatning de har utbetalt (regress), og brudd på meldeplikten kan straffes med bot [7].
- **Eksempel for år 1** (estimat): 2 årsverk legespesialist, 2 årsverk andre leger og 6 årsverk sykepleiere eller bioingeniører gir om lag **211 000 kr i 2027**.
- **Ansvarsforsikring:** NPE dekker bare pasientskader. Vi trenger i tillegg virksomhetsansvar, cyberforsikring og styreansvar. Legeforeningens kollektive ansvarsforsikring for medlemmer kostet 450 kr per år i 2026, og cybertillegget koster 1 800 kr per virksomhet [40]. For en klinikk anslår vi samlet forsikring til **40 000–150 000 kr per år** (egen vurdering, innhent tilbud).

### 2.6 Medisinsk utstyr, programvare og AI

**Regelverket:**
- Lov om medisinsk utstyr (LOV-2020-05-07-37) gjennomfører MDR i norsk rett [55]. Tilsynsmyndighet er Direktoratet for medisinske produkter (DMP).
- Håndteringsforskriften (FOR-2013-11-29-1373, sist endret 1.1.2024) gjelder alle helse- og omsorgstjenester, både offentlige og private (§ 3) [6].

**Våre plikter som bruker av utstyret:**

| § | Plikt |
|---|---|
| 7 | Bare kjøpe utstyr som er i samsvar med regelverket og egnet til bruken |
| 8 | Systematisk og dokumentert opplæring, også av vikarer |
| 9–10 | Plassere og bruke utstyret etter bruksanvisningen |
| 11 | Planlagt og dokumentert vedlikehold |
| 16 | Melde «uten unødig opphold» til DMP ved hendelser som førte til eller kunne ført til død eller alvorlig helseforringelse. Utstyret skal tas vare på |
| 15 | Egentilvirket utstyr skal oppfylle §§ 8–12 og 16–17 |

**Programvare og AI:**
- Programvare som gir informasjon til diagnostiske eller terapeutiske beslutninger, er normalt **klasse IIa** etter MDR vedlegg VIII regel 11. Den blir **IIb** eller **III** hvis feil kan gi alvorlig skade eller død (forordningsteksten).
- Unntaket for helseinstitusjoner i art. 5(5) gjelder programvare som utvikles og brukes internt av eget personell. Det gjelder *ikke* programvare der pasienter legger inn data utenfor institusjonen [27]. Vilkårene er blant annet at vi har et kvalitetssystem, at vi kan begrunne at det ikke finnes tilsvarende produkt på markedet, og at vi publiserer en erklæring.
- Konsekvens for kundeappen: Den bør bare *vise* resultater som legen har godkjent, og ikke beregne egne risikoskårer. Da faller den trolig utenfor definisjonen av medisinsk utstyr.
- Kommisjonen la 16.12.2025 fram forslag om forenkling av MDR og IVDR (COM(2025) 1023). Forslaget var ikke vedtatt per desember 2026 [28].

**EUs KI-forordning:**
- Forordning (EU) 2024/1689 ble endret ved «digital omnibus», forordning (EU) 2026/1744 (EU-tidende 24.7.2026) [29].
- Høyrisikokrav for frittstående systemer (vedlegg III) gjelder fra 2.12.2027.
- For KI i produkter regulert i vedlegg I, som medisinsk utstyr, gjelder kravene fra **2.8.2028**.
- I Norge er Nkom pekt ut som koordinerende tilsyn. Regjeringen tar sikte på å legge fram en lovproposisjon våren 2027 [30]. CE-merkede leverandører følger EU-tidslinjen uansett.

### 2.7 Laboratorium og blodprøver

- **Partner:** Vi bruker et akkreditert privat laboratorium, Fürst eller Unilabs. Fürst er Norges største private laboratorium med rundt 500 ansatte og daglig henting av prøver [46]. Rekvisisjonen må ha rekvirerende leges HPR-nummer (Helfo-regler 2026) [43].
- **Refusjon er politisk usikker:**
  - Regjeringen foreslo å fjerne statlig refusjon for analyser rekvirert av helprivate fra 1.5.2026. Om lag 319 MNOK av årlig refusjon gjaldt slike rekvisisjoner [15].
  - Forslaget ble trukket 27.3.2026 [16].
  - Tidsskriftets leder «Blodpris» (10.9.2026) holder saken varm og anslår refusjonen til rundt 400 MNOK per år [17].
  - **Vi budsjetterer med full analysepris.** Vi undersøker også om laboratoriet kan fakturere oss direkte uten å kreve refusjon fra staten. Det er et åpent juridisk spørsmål.
- **Hurtigtester (POCT, for eksempel HbA1c, CRP og lipider):** Vi melder oss på ekstern kvalitetskontroll hos Noklus. Virksomheter som ikke er legekontor, faktureres. Et stort sykehjem betalte om lag 15 000 kr per år i 2012 [42]. Vi anslår **10 000–30 000 kr per år**. Omfanget holdes lite av hensyn til unntaket i FOR-1276 § 2.
- **Prøvetaking:** Sykepleier, bioingeniør eller helsesekretær kan ta prøver. Oppgaven delegeres etter hpl. §§ 4–5, med dokumentert opplæring. Ansatte som kan bli utsatt for blodsmitte, skal tilbys hepatitt B-vaksine, jf. arbeidsmiljøregelverket (egen vurdering).
- **Oppfølging av prøvesvar:** Den som rekvirerer prøven, eier svaret. Helsetilsynet har pekt på manglende oppfølging av prøvesvar som en kjent pasientrisiko [9]. Vi må ha rutine for kritiske verdier og telefon til pasienten samme dag.

### 2.8 Personvern, informasjonssikkerhet og e-helse

| Tema | Krav | Tiltak |
|---|---|---|
| Behandlingsgrunnlag | GDPR art. 6(1)(c)/(e) og art. 9(2)(h), med pasientjournalloven (LOV-2014-06-20-42) som utfyllende grunnlag [56]. Markedsføring og forskning krever eget samtykke | To adskilte «rom»: journal og kunderelasjon |
| DPIA | Datatilsynets liste krever DPIA ved kommersiell profilering som forutsier helse, ved innsamling i stor skala via tilkoblet utstyr og ved biometri [26] | DPIA ferdig før første pasient. Forhåndsdrøfting med Datatilsynet hvis det gjenstår høy risiko |
| Personvernombud | Påkrevd når kjernevirksomheten er behandling av helsedata i stor skala (art. 37). Normen krever det også for private når omfanget tilsier det [25] | Eksternt personvernombud, 0,1–0,2 årsverk |
| Normen | Versjon 7.0 ble godkjent 25.9.2025 og er erstattet av versjon 7.1. Normen blir bindende gjennom avtalen med Norsk helsenett [25] | Gap-analyse og plan for sikkerhetsarbeidet |
| Sky og leverandører | Databehandleravtaler (art. 28). Data lagres i EU/EØS | Velg norsk EPJ-leverandør med tilkobling til helsenettet |
| Helsenettet | Fra 2027 kreves eget medlemskap [24][49] | Søk i 1. kvartal 2027 |
| HelseID og kjernejournal | Kjernejournal krever medlemskap i helsenettet og godkjente bruksvilkår. Bare helsepersonell som yter helsehjelp får tilgang [39] | Integreres via EPJ |
| E-resept | Går via EPJ med tilkobling til Reseptformidleren | Begrens forskrivning. Langvarig behandling overlates til fastlegen |
| Norsk pasientregister (NPR) | Private uten avtale kan rapportere fra 1.1.2025. Plikten innføres gradvis etter varsel fra FHI [23] | Krev at EPJ-leverandøren støtter basismelding |

**Pris for Norsk helsenett per måned, eks. mva** [24]:

| Omsetning | 2026 | Forslag 2027 |
|---|---|---|
| 0–15 MNOK | 748 kr | 425–590 kr |
| 15–40 MNOK | 1 495 kr | 1 525 kr |
| 40–80 MNOK | 8 826 kr | 9 003 kr |

Merk prishoppet ved 40 MNOK i omsetning. Prisen går fra om lag 18 000 kr til om lag 108 000 kr per år.

**Journalsystem (EPJ):** Indikativt 1 500–3 500 kr per bruker per måned [41].

### 2.9 Den etiske debatten i Norge, og hvordan vi designer rundt den

**Fagmiljøenes holdning:**
- Norsk forening for allmennmedisin anbefaler i «Gjør kloke valg» (16.7.2025) at friske uten symptomer ikke trenger regelmessige helseundersøkelser. Anbefalingen viser til Cochrane 2019, med 251 891 deltakere og ingen effekt på sykelighet eller dødelighet [20].
- Tidsskriftet har kritisert «sjekkemarkedet» (2024) [19] og brukt begrepet «villscreening» (2026) [18].
- Rådet for legeetikk har felt aktøren Amino og pålagt den å rette forholdene [17][21].
- Helsedirektoratet har bare tre nasjonale screeningprogrammer: bryst, livmorhals og tarm.
- Vi fant ingen egen uttalelse fra Bioteknologirådet om helkroppsskanning. Rådets relevans for oss gjelder genetikk.

Neko har over 100 000 medlemmer og åpnet i New York 24.9.2026, men har ikke etablert seg i Norge [44].

**Designprinsipper som skal gjøre oss forsvarlige:**
1. **Målrettet, ikke «alt for alle».** Hver modul knyttes til etablerte risikofaktorer for hjerte og kar, diabetes, nyre, lever og føflekkreft, med skriftlig indikasjon.
2. **Vi eier våre egne funn.** En oppfølgingskonsultasjon og en ny prøve er inkludert i prisen. Vi henviser til fastlegen bare ved klinisk indikasjon, og epikrisen sier tydelig hvem som gjør hva.
3. **Åpenhet.** Vi publiserer hvert år andel henviste, andel falske positive og andel «ingen tiltak».
4. **Uavhengig medisinsk råd** med allmennlege, kardiolog, dermatolog og etiker.
5. **Ingen fryktbasert markedsføring** og ingen «gratis» tilleggsanalyser.

### 2.10 Merverdiavgift

| Tjeneste | Behandling | Kilde |
|---|---|---|
| Skanning med legekonsultasjon | Unntatt (mval. § 3-2 første ledd). «Allmenne helseundersøkelser» er nevnt eksplisitt | [22] |
| Laboratorieanalyser | Unntatt | [22] |
| Forebyggende tjenester generelt | «Visse former» er unntatt, men forarbeidene krever «strenge krav» | [22] |
| Kosmetisk hudanalyse | Avgiftspliktig (§ 3-2 annet ledd) | [22] |
| Frittstående app-abonnement eller produktsalg | Sannsynligvis avgiftspliktig, med mindre det er et «naturlig ledd» i helsetjenesten (§ 3-2 fjerde ledd) | Egen vurdering |

**Konsekvens:** Vi har ikke fradragsrett for inngående mva på kostnader til den unntatte virksomheten (mval. kap. 8) [52]. Eksempel (estimat): oppussing for 6 MNOK og utstyr for 5 MNOK eks. mva gir **om lag 2,75 MNOK i mva vi ikke får tilbake**. Har vi blandet virksomhet, kan vi kreve forholdsmessig fradrag (§ 8-2).

**Tiltak:** Søk bindende forhåndsuttalelse fra Skatteetaten før lansering, særlig om medlemsmodell og app.

### 2.11 Markedsføring og forbrukerrett

- **Markedsføring:**
  - Hpl. § 13 gjelder i tillegg til markedsføringsloven (LOV-2009-01-09-2) [36][57].
  - Forbrukertilsynet kan slå ned på villedende handelspraksis. Helsetilsynet vurderer det faglige.
  - Leger som er medlem av Legeforeningen, er i tillegg bundet av de etiske reglene for leger (Rådet for legeetikk).
- **Angrerett:**
  - Booking på nett er en fjernsalgsavtale, og angrefristen er 14 dager (angrerettloven § 21) [8].
  - Hvis timen er innen 14 dager, må kunden uttrykkelig be om oppstart og bekrefte at angreretten går tapt når tjenesten er levert (§ 22 c).
  - Mangler informasjonen om angrerett, forlenges fristen til 12 måneder.
  - Gebyr for ikke-oppmøte og vilkår for gavekort må tilpasses dette.

### 2.12 HMS, avfall og universell utforming

| Tema | Krav | Estimat per år |
|---|---|---|
| Bedriftshelsetjeneste | Helse og sosial er på listen i forskrift om organisering, ledelse og medvirkning § 13-1 [33] | 20 000–50 000 kr |
| HMS og verneombud | Internkontrollforskriften. Verneombud fra 10 ansatte (aml. § 6-1) | Internt arbeid |
| Smittefarlig avfall | Egen forskrift (FOR-2005-10-11-1196), ikke avfallsforskriften kap. 11. Krav om støtsikre og fukttette beholdere, merking og levering til godkjent mottak [32] | 10 000–30 000 kr |
| Universell utforming av lokalet | Likestillings- og diskrimineringsloven §§ 17–18 [58] og TEK17. Endret bruk til helseformål krever søknad etter plan- og bygningsloven | Inngår i oppussingen |
| Universell utforming av IKT | Nettside, app og selvbetjening skal følge WCAG 2.1 (Uutilsynet) [34] | 50 000–150 000 kr i revisjon ved lansering |

---

## 3. Sjekkliste med tidslinje og kostnader

Forutsetninger: stiftelse i januar 2027 og åpning i september 2027 (egen vurdering). Kostnader i NOK eks. mva. Lav, middels og høy er egne estimater der ikke annet er oppgitt.

| # | Tid | Steg | Lav | Middels | Høy |
|---|---|---|---|---|---|
| 1 | Jan 27 | Stifte AS og registrere i Brreg (inkl. aksjekapital 30 000 kr) | 6 825 | 6 825 | 6 825 |
| 2 | Jan–feb 27 | Engasjere advokat for helserett, personvern, mva og kontrakter (hele etableringen) | 250 000 | 450 000 | 800 000 |
| 3 | Feb 27 | Uformell avklaring med Helsedirektoratet om FOR-1276 omfatter oss. Søke bindende forhåndsuttalelse om mva | inkl. #2 | inkl. #2 | 30 000 |
| 4 | Feb–apr 27 | DPIA, gap-analyse mot Normen, sikkerhetsarkitektur og pen-test | 150 000 | 300 000 | 600 000 |
| 5 | Mar 27 | Velge EPJ-leverandør. Søke medlemskap i helsenettet. Sette opp HelseID (kun helsenett-pris; EPJ-lisens i driftsbudsjett) | 5 100/år | 18 300/år | 108 000/år |
| 6 | Mar–mai 27 | Leie lokale, søke om bruksendring og prosjektere universell utforming | se lokalnotat | | |
| 7 | Apr 27 | Avtale med laboratorium (Fürst/Unilabs) og Noklus (Noklus løpende) | 10 000/år | 20 000/år | 30 000/år |
| 8 | Apr–jun 27 | Kontroll av utstyr mot MDR. Klassifisere egen programvare etter regel 11. Kvalitetssystem «ISO 13485-light» | 50 000 | 300 000 | 1 500 000* |
| 9 | Mai 27 | Ansette medisinsk direktør. Etablere styringssystem etter forskrift om ledelse §§ 6–9 | internt | | |
| 10 | Jun 27 | Kliniske protokoller, indikasjonsliste, informasjon før kjøp og juridisk gjennomgang av markedsføring. Revisjon av universell utforming for nettside og app (WCAG 2.1) | 50 000 | 100 000 | 150 000 |
| 11 | Jun–jul 27 | Bedriftshelsetjeneste, avfallsavtale, forsikringer og eksternt personvernombud (100 000–250 000 kr/år) | 170 000/år | 300 000/år | 480 000/år |
| 12 | Aug 27 | Pilot på ansatte. Dette er helsehjelp, så NPE-plikten gjelder | – | – | – |
| 13 | ≤ 1 uke etter første pasient | Melde virksomheten til NPE | 150 000/år | 211 000/år | 300 000/år |
| 14 | Løpende | Melde til NPE innen 1. februar. Årlig gjennomgang av styringssystemet (§ 8). NPR når FHI varsler. Følge med på godkjenningsforskrift og KI-lov | 100 000 | 200 000 | 350 000 |

*Høy-scenariet omfatter forberedelse til CE-merking av egen AI. Selve CE-merkingen med teknisk kontrollorgan (notified body) kan koste 1,5–4 MNOK over 18–30 måneder (egen vurdering).

**Sum etablering (#1–4, 8, 10):** om lag 0,5 / 1,2 / 3,1 MNOK. **Løpende per år (#5, 7, 11, 13, 14):** om lag 0,45 / 0,75 / 1,3 MNOK.

---

## 4. Anbefaling til founder

1. **Juridisk posisjon:** Vi er en privat spesialisthelsetjeneste som tilbyr en *helseundersøkelse med legesamtale*, ikke et screeningprogram. Austad-vedtaket er vår kravspesifikasjon.
2. **Tjenesten i versjon 1** bruker ikke ioniserende stråling eller ultralyd og har ingen genetikk. Den består av:
   - blodtrykk og 12-avlednings EKG
   - kroppssammensetning
   - kartlegging av føflekker med CE-merket dermatoskopi og AI, med fjernvurdering av dermatolog
   - netthinnefoto (bare hvis CE-merket)
   - et evidensbasert blodpanel analysert hos Fürst eller Unilabs

   PSA tas bare etter samtale med lege. Vi tar ikke tumormarkører. Aldersgrensen er 30 år.
3. **Kjøp diagnostisk AI i år 1, ikke bygg den.** Kundeappen skal bare vise og formidle det legen har godkjent. Vi bygger kvalitetssystemet nå, slik at vi kan bruke art. 5(5) eller CE-merke egen AI i 2028–2029.
4. **Lab-budsjettet bygger på full pris uten statlig refusjon.** Det gjør oss uavhengige av politiske endringer og gir et tydelig budskap: «ingen offentlig subsidiering».
5. **Vi tar ansvaret for egne funn.** Oppfølging er inkludert i prisen, og epikrisen til fastlegen er kort og tydelig på at vi følger opp selv. Vi måler hvor mye vi belaster fastlegene og publiserer tallene.
6. **Medisinsk direktør** (spesialist i allmennmedisin) ansettes før all kommunikasjon går ut. Medisinsk direktør godkjenner protokoller og markedsføring.
7. **Mva:** Vi planlegger uten fradrag og søker bindende forhåndsuttalelse om medlemsmodell og app.
8. **Data:** Norsk EPJ med tilkobling til helsenettet, lagring i EU/EØS, DPIA og eksternt personvernombud før første pasient.
9. **Selskap:** AS og NPE-melding. Forsikring for virksomhetsansvar, cyber og styreansvar.
10. **Regulatorisk overvåking:** Én person får ansvar for å følge med på godkjenningsforskrift, laboratorierefusjon, NPR, KI-lov og MDR-revisjonen. Saken tas opp i styret hvert kvartal.

---

## 5. Risikoer og åpne spørsmål

| Risiko | Sannsynlighet | Konsekvens | Tiltak |
|---|---|---|---|
| Tilsyn i de første 24 månedene, som i Austad-saken | Høy | Pålegg, omdømmetap | Designet i 2.4, intern revisjon før åpning |
| Forskrift om godkjenning av private (shtjl. § 4-1) begrenser rekruttering eller etablering | Middels | Høy | Høringssvar. Rekruttere leger som ikke trekkes fra knappe offentlige stillinger |
| FOR-1276 tolkes slik at målingene våre er «laboratorie- eller røntgenvirksomhet» | Lav–middels | Godkjenningskrav og utsatt åpning | Skriftlig avklaring med Helsedirektoratet i februar 2027 |
| Laboratorierefusjonen fjernes likevel | Middels | Analysekostnaden øker | Budsjetteres allerede med full pris |
| App eller medlemskap blir avgiftspliktig, eller fradrag nektes | Middels | Margin | Bindende forhåndsuttalelse |
| Egen programvare klassifiseres som medisinsk utstyr i klasse IIa eller høyere | Middels | 1,5–4 MNOK og 18–30 måneder | Kjøpe i stedet for å bygge i år 1 |
| Personvernbrudd eller sikkerhetshendelse | Lav–middels | Høy (gebyr og tillit) | Normen, pen-test, logging |
| Kritikk om at vi belaster fastlegene, eller klage til Rådet for legeetikk | Høy | Omdømme | Prinsipp 2 og 3 i 2.9 |

**Åpne spørsmål:**
- Kan et laboratorium fakturere en helprivat klinikk direkte, uten å kreve refusjon fra staten?
- Hvilken risikoklasse hos NPE har leger i spesialisering (LIS)?
- Vil Helsedirektoratet regne netthinnefoto, EKG og kroppsskanning som en «lite vesentlig del» etter FOR-1276 § 2?
- Får vi eget medlemskap i helsenettet uten offentlig avtale, og hva koster det endelig i 2027?
- Når vedtas KI-loven og MDR-revisjonen?
- Hva er gebyret for bindende forhåndsuttalelse om mva?

---

## 6. Kilder

1. Helsepersonelloven (Lovdata, sist endret LOV-2026-06-19-42): https://lovdata.no/dokument/NL/lov/1999-07-02-64
2. Spesialisthelsetjenesteloven (Lovdata): https://lovdata.no/dokument/NL/lov/1999-07-02-61
3. Pasient- og brukerrettighetsloven (Lovdata): https://lovdata.no/dokument/NL/lov/1999-07-02-63
4. Forskrift om ledelse og kvalitetsforbedring: https://lovdata.no/dokument/SF/forskrift/2016-10-28-1250
5. Forskrift om medisinsk laboratorie- og røntgenvirksomhet: https://lovdata.no/dokument/SF/forskrift/2000-12-01-1276
6. Forskrift om håndtering av medisinsk utstyr: https://lovdata.no/dokument/SF/forskrift/2013-11-29-1373
7. NPE-forskriften, med satser i § 10: https://lovdata.no/dokument/SF/forskrift/2008-10-31-1166 og https://lovdata.no/dokument/SF/forskrift/2008-10-31-1166/%C2%A710
8. Angrerettloven: https://lovdata.no/dokument/NL/lov/2014-06-20-27
9. Helsetilsynet, avgjørelse i Austad-saken (24.09.2026): https://www.helsetilsynet.no/tilsyn/tilsynssaker/2026/avgjoerelse-tilsynssak-austad-diagnostikk-helsesjekk-ultralyd/
10. Statsforvalteren i Agder (oktober 2026): https://www.statsforvalteren.no/agder/nyheter/2026/10/helsesjekk-med-ultralyd-helsetilsynet-fant-brudd-pa-helselovgivningen/
11. NRK om Austad-saken: https://www.nrk.no/mr/helsetilsynet-slar-fast-at-privatklinikken-austad-diagnostikk-har-brote-fleire-lover-1.18035040
12. Lovvedtak 107 (2024–2025): https://stortinget.no/globalassets/pdf/lovvedtak/2024-2025/vedtak-202425-107.pdf
13. Innst. 399 L (2024–2025): https://stortinget.no/no/Saker-og-publikasjoner/Publikasjoner/Innstillinger/Stortinget/2024-2025/inns-202425-399l/?all=true
14. Høring om godkjenningsordning: https://www.regjeringen.no/no/aktuelt/horing-om-godkjenningsordning-for-virksomheter-som-tilbyr-helse-og-omsorgstjenester/id3077579/
15. HOD, høringsnotat om laboratorierefusjon (5.11.2025): https://www.regjeringen.no/contentassets/666bef39e2ef40b1a558c586ae7c31e3/horingsnotat-laboratorierefusjon.pdf
16. HOD, «Fortsatt refusjon for lab-analyser rekvirert av helprivate» (27.3.2026): https://www.regjeringen.no/no/aktuelt/fortsatt-refusjon-for-lab-analyser-rekvirert-av-helprivate/id3155149/
17. Tidsskriftet, leder «Blodpris» (september 2026): https://tidsskriftet.no/2026/09/leder/blodpris
18. Tidsskriftet, «Villscreening» (2026): https://tidsskriftet.no/2026/09/kommentar/villscreening
19. Tidsskriftet, «På sjekkemarkedet» (2024): https://tidsskriftet.no/2024/05/leder/pa-sjekkemarkedet
20. Legeforeningen, «Gjør kloke valg» (16.7.2025): https://legeforeningen.no/en/Choosing-Wisely/Recommendations/den-norske-legeforening/Norwegian-Association-of-General-Practice/friske-mennesker-uten-symptomer-eller-kjent-risikotilstand-behover-ikke-regelmessig-helseundersokelser-men-kan-ha-nytte-av-samtaler-om-helse/
21. Tidsskriftet, debattinnlegg (september 2026): https://tidsskriftet.no/2026/09/debatt/forebygging-er-viktig-men-debatten-ma-bygge-pa-fakta
22. Skatteetaten, Merverdiavgiftshåndboken 2024, punkt 3-2.2: https://www.skatteetaten.no/rettskilder/type/handboker/merverdiavgiftshandboken/merverdiavgiftshandboken-2024/M-3/M-3-2/M-3-2.2/
23. FHI, rapportering til NPR og KPR: https://www.fhi.no/he/npr/registreringsplikt-for-private-helsetjenester/
24. NHN/Helsedirektoratet, anbefalt prismodell 2027: https://www.helsedirektoratet.no/om-oss/rad-og-utvalg/nasjonalt-strategirad-for-digitalisering-i-helse-og-omsorgssektoren/_/attachment/inline/a264ee39-9cc1-424a-8108-425950e3110d:beeb3b8df2e2dbe367734d3d27f2b4e59f762ade/Vedlegg%204A%20Anbefaling%20til%20justert%20prismodell%20-%202027%20v1.2.pdf
25. Normen: https://www.helsedirektoratet.no/normen og https://www.helsedirektoratet.no/normen/norm-for-informasjonssikkerhet-og-personvern-i-helse-og-omsorgssektoren-versjon-7.0-utgatt/Normen%20Versjon%207.0%20UTG%C3%85TT.pdf?download=false
26. Datatilsynet, når DPIA er påkrevd: https://www.datatilsynet.no/rettigheter-og-plikter/virksomhetenes-plikter/vurdering-av-personvernkonsekvenser/nar-ma-man-gjennomfore-en-vurdering-av-personvernkonsekvenser/
27. MDCG 2023-1 (in-house-unntaket): https://health.ec.europa.eu/system/files/2023-01/mdcg_2023-1_en.pdf
28. EU-kommisjonen, MDR og IVDR: https://health.ec.europa.eu/medical-devices-new-regulations/overview_en
29. Omtale av «digital omnibus» for KI: https://www.hlc.com/en/publications/eu-legislators-agree-to-delay-for-highrisk-ai-rules og https://usercentrics.com/knowledge-hub/eu-ai-act-high-risk-delay-article-50-transparency-consent/
30. KI-loven: https://www.regjeringen.no/no/aktuelt/tung-vil-sende-ki-loven-med-endringer-pa-horing/id3169693/ og https://www.tu.no/nyhetsstudio/fakta-om-ki-lovene-i-eu-og-norge/127024
31. Helsedirektoratet, godkjenning for genetiske undersøkelser: https://www.helsedirektoratet.no/veiledere/genetiske-undersokelser-i-helsetjenesten-kapittel-5-i-bioteknologiloven/veiledning-til-laboratoriene/godkjenning-av-virksomheter-og-rapportering
32. FHI, avfallshåndtering: https://www.fhi.no/sm/smittevern-i-helsetjenesten/nasjonal-veileder-for-basale-smittevernrutiner/alle-kapitler/avfallshandtering/ og Miljødirektoratet: https://www.miljodirektoratet.no/regelverk/forskrifter/avfallsforskriften/farlig-avfall-kommentarer/
33. Arbeidstilsynet, forskrift om organisering, ledelse og medvirkning § 13: https://arbeidstilsynet.no/regelverk/forskrifter/forskrift-om-organisering-ledelse-og-medvirkning/13 og Sticos: https://www.sticos.no/fagstoff/maa-din-virksomhet-ha-en-bedriftshelsetjeneste
34. Uutilsynet, regelverk: https://www.uutilsynet.no/english/regulations/278
35. Brreg, gebyrer: https://www.brreg.no/bedrift/gebyr/
36. Helsedirektoratet, kommentar til hpl. § 13: https://www.helsedirektoratet.no/rundskriv/helsepersonelloven-med-kommentarer/krav-til-helsepersonells-yrkesutovelse/-13.markedsforing
37. Helsedirektoratet, kommentar til hpl. § 26: https://www.helsedirektoratet.no/rundskriv/helsepersonelloven-med-kommentarer/taushetsplikt-og-opplysningsrett/-26.oversendelse-av-epikrise og lovvedtak 20 (2025–2026): https://stortinget.no/no/Saker-og-publikasjoner/Vedtak/Beslutninger/Lovvedtak/2025-2026/vedtak-202526-020
38. Statsforvalteren i Østfold, Buskerud, Oslo og Akershus: https://www.statsforvalteren.no/ostfold-buskerud-oslo-og-akershus/helse-omsorg-og-sosialtjenester/helsetjenester/
39. Helsedirektoratet, regelverk for kjernejournal: https://www.helsedirektoratet.no/digitalisering-og-e-helse/kritisk-informasjon-i-kjernejournal/kritisk-informasjon-i-kjernejournal--gjeldende-regelverk
40. Tidsskriftet, om ansvarsforsikringen (februar 2026): https://tidsskriftet.no/2026/02/aktuelt-i-foreningen/nye-og-bedre-dekninger-i-ansvarsforsikringen
41. Smartbyrå, priser på EPJ-systemer: https://www.smartbyra.no/crm-og-salg/pasientjournalsystem-norge
42. Utposten 2012, om Noklus: https://www.utposten.no/asset/2012/2012-03-11-13.pdf
43. Helfo, regler for private laboratorier 2026: https://www.helfo.no/Laboratorium-r%C3%B8ntgeninstitutt/regelverk-og-refusjon-for-private-laboratorium-og-rontgeninstitutt/Regler%20for%20fremsettelse%20av%20refusjonskrav%20for%20polikliniske%20laboratorieanalyser%202026%20%20%E2%80%93%20private%20laboratorier%20(.docx
44. Neko Health, pressemelding (18.8.2026): https://www.nekohealth.com/gb/en/press/neko-health-is-opening-in-new-york-city
45. Valutakurs EUR/NOK: https://freecurrencyrates.com/en/convert-EUR-NOK/bc
46. Fürst Medisinsk Laboratorium: https://lokalhistoriewiki.no/wiki/Fürst_Medisinsk_Laboratorium
47. Helsedirektoratet, DPIA i Normen: https://www.helsedirektoratet.no/normen/norm-for-informasjonssikkerhet-og-personvern-i-helse-og-omsorgssektoren/risikostyring/vurdering-av-personvernkonsekvenser
48. Helsedirektoratet, tilknytning til helsenettet: https://www.helsedirektoratet.no/rapporter/e-helselosninger-i-tannhelsetjenesten/relevante-e-helselosninger-og-digital-infrastruktur/felles-infrastruktur-helsenettet-og-nasjonale-ressurser
49. Tannlegetidende 2026, om eget medlemskap i helsenettet fra 2027: https://www.tannlegetidende.no/asset/journal/2026/02/Tidende-2026-02-208-9.pdf
50. Prop. 114 L (2024–2025): https://www.regjeringen.no/id/PRP202420250114000DDDEPIS
51. Aksjeloven (lovtekst, ikke gjennomgått i detalj her): https://lovdata.no/dokument/NL/lov/1997-06-13-44
52. Merverdiavgiftsloven (lovtekst): https://lovdata.no/dokument/NL/lov/2009-06-19-58
53. DSA, veileder 5 om medisinsk røntgen og MR: https://www.dsa.no/publikasjoner/veileder-5-veileder-om-medisinsk-bruk-av-rontgen-og-mr-apparatur/Veileder%205_rev-mai2023.pdf
54. Pasientjournalforskriften: https://lovdata.no/dokument/SF/forskrift/2019-03-01-168
55. Lov om medisinsk utstyr: https://lovdata.no/dokument/NL/lov/2020-05-07-37
56. Pasientjournalloven: https://lovdata.no/dokument/NL/lov/2014-06-20-42
57. Markedsføringsloven (lovtekst): https://lovdata.no/dokument/NL/lov/2009-01-09-2
58. Likestillings- og diskrimineringsloven: https://lovdata.no/dokument/NL/lov/2017-06-16-51
