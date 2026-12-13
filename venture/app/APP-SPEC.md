# Krino-appen – produktspesifikasjon

*Versjon 1.3, 13.12.2026 (oppdatert til BESLUTNINGER v1.3 med tillegget i §12 #35–38 og finansmodell v1.3). Eier: CTO (ansettes jan. 2027). Klinisk eier: medisinsk direktør. Styrende dokumenter: `BESLUTNINGER.md` og `brand/brandplattform.md`. Der denne spesifikasjonen spriker fra dem, gjelder de. Klikkbar prototype: `app/index.html` (skjermbilder i `app/screens/`). Tall merket «estimat» er egne vurderinger.*

---

## 0. Kort fortalt

- **Appen er det kunden tar med seg hjem fra Signalrommet.** Den viser ringen din, maks tre signaler, grunnlinjen år for år, hudkartet og blodsvarene – og bare det legen har godkjent.
- **MVP er klar til åpningen av Krino Majorstuen 1.11.2027**, etter en pilot med 400 kunder i oktober 2027. Versjon 1.1 kommer i 2028 (andre besøk, Bursdagstimen og fornyelse), og versjon 2 i 2029 (wearables, hjemmeprøve mellom besøkene, flere land og EHDS-eksport).
- **Appen er ikke medisinsk utstyr i MVP.** Den gjør ingen egen tolkning. Egen KI (risikomotor og endringsdeteksjon av føflekker) bygges separat i Krino Tech AS under ISO 13485, med mål om CE-merke i klasse IIa i 2029.
- **Teknologi:** React Native, backend i Azure Norway East med reserve i Norway West, BankID via Criipto eller Signicat, WebMed som EPJ (API er et krav), labsvar fra Fürst via Norsk helsenett, betaling via Adyen (kort og Vipps).
- **Team og kostnad:** sju roller, bygget på lønn i hovedkontoret (CTO fra januar 2027, tre utviklere og designer fra februar 2027) pluss 1,25 MNOK inkl. mva kjøpt eksternt. Appen har ingen egen capex-linje utover dette (notat 08 og 09).
- **Vi måler tre ting først:** aktivering før besøket, andel som ser svarene innen 48 timer, og andel som gir uttrykkelig samtykke til fornyelse.

---

## 1. Visjon og prinsipper

### 1.1 Visjon

> Krino-appen er en rolig følgesvenn for kroppen din, år etter år. Den viser hva som er stille, hva legen vil at du følger med på, og hva målingene ikke kan si.

Neko Health har vist at formatet – én time, én pris, lege samme dag og en app – fungerer. Vi vinner der Neko får kritikk: maks tre signaler i stedet for hundrevis av tall, nordiske referanser og retningslinjer, og en fastlege som får vite det hun trenger, med mindre kunden har reservert seg. Appen skal gjøre dette synlig hver gang den åpnes. Slagordet gjelder også her: **«Mer signal. Mindre støy.»**

### 1.2 Prinsipper (gjelder hver skjerm og hver release)

| # | Prinsipp | Hva det betyr i praksis |
|---|---|---|
| 1 | **Bare det legen har godkjent** | Ingen verdi, status eller tekst vises før en lege har godkjent den (entiteten `Legegodkjenning`, se 9). Appen regner ikke ut egne risikotall. |
| 2 | **Funn formidles av mennesker** | Alvorlige funn formidles ansikt til ansikt eller på telefon, aldri bare i appen. Push-varsler sier bare at noe er klart, aldri hva (brandplattform kap. 3 og 10). |
| 3 | **Ro** | Ingen rødfarge, ingen nedtelling, ingen helsescore, ingen poeng, streaks eller rangering. Status vises alltid med ikon og tekst, aldri bare farge. |
| 4 | **Ærlighet** | Hver skjerm med resultater lenker til *Hva vi ikke vet*. Vi viser kilden når vi bruker statistikk. |
| 5 | **Fastlegen er en partner** | Fastlegebrevet (epikrise, hpl. § 26) sendes via Norsk helsenett som standard, og kunden kan reservere seg (hpl. § 29). Vi følger selv opp det vi finner i 12 måneder. |
| 6 | **Personvern innebygd** | Data i Norge og EØS, egne krypteringsnøkler, innsynslogg i appen og ingen tredjepartssporing. |
| 7 | **For alle** | WCAG 2.1 AA, bokmål og engelsk fra dag én, og dansk, finsk og svensk klargjort. |
| 8 | **Nøktern tekst** | All tekst følger helsepersonelloven § 13 og ordlisten i brandplattformen, og medisinsk direktør godkjenner den før publisering. |

### 1.3 Ikke-mål

- Appen er ikke en treningsapp, en kostholdsapp eller en symptomsjekker.
- Appen selger ikke tilleggstester. Krino Hud (1 290 kr) tilbys bare når legen anbefaler det, og når kontrollen ikke allerede er inkludert.
- Appen gir ikke arbeidsgiver eller forsikringsselskap tilgang til individdata. Bedriftskunder får bare anonymisert aggregat ved 20 eller flere ansatte.
- Ingen frittstående app-abonnement før 2029. Appen er et naturlig ledd i den mva-unntatte helsetjenesten (notat 08, mval. § 3-2 fjerde ledd).

---

## 2. Brukere og brukerhistorier

### 2.1 Brukergrupper

| Gruppe | Hvem | Hva de trenger fra appen |
|---|---|---|
| **Førstegangskunde** | 30 år eller eldre (de fleste 40–65), betaler 4 490 kr selv, eller 3 690 kr som grunnlegger | Trygg innlogging, forberedelse før besøket, svar som er lette å forstå, og en plan |
| **Medlem** | Kommer tilbake hvert år for 3 790 kr/år | Utviklingen over tid, Bursdagstimen, tydelig fornyelse |
| **Bedriftsansatt** | Arbeidsgiver betaler (3 290–3 890 kr per ansatt) | Samme app og samme personvern. Arbeidsgiver ser ingenting |
| **Krino Sammen** | To personer samme dag (8 290 kr) | Hver sin konto. Ingen deling mellom partnere uten eget samtykke |
| **Lege, sykepleier, hudlege** | Klinisk personell i Krino Helse AS og eksterne hudleger | Bruker legedashbordet (ikke appen), men skriver det kunden leser |
| **Fastlegen** | Mottar Fastlegebrevet (sendes som standard, kunden kan reservere seg) | Kort, strukturert epikrise via Norsk helsenett, ingen ekstra arbeid uten grunn |

**Priser i spesifikasjonen og prototypen:** Prisene over og i prototypen er prislisten ved lansering, som gjelder 2027–2028: 4 490 kr, Grunnlegger 3 690 kr (de 2 000 første private kundene, og bare til 31.01.2028, det som inntreffer først; målingen må være gjennomført innen datoen, og en kunde som har betalt før fristen, men ikke får time før den fordi vi er fullbooket, beholder prisen til første ledige time, BESLUTNINGER §12 #37), Medlem 3 790 kr/år, Sammen 8 290 kr og Bedrift 3 890 / 3 590 / 3 290 kr. Prisene følger prissteget og KPI (BESLUTNINGER §3). Hvis prisporten nås i november 2028, blir listeprisen 4 990 kr fra 1.1.2029, og alle segmentpriser øker med 11,1 %. Fra 2030 justeres prisene med KPI (3 %). Medlemmer som har betalt, beholder prisen til fornyelse. Et gavekort gjelder én Kroppsmåling uansett senere prisendring og er gyldig i 3 år fra kjøpet (BESLUTNINGER §3 og §12 #32). Prisene, grensen og sluttdatoen for grunnleggerprisen ligger derfor som konfigurasjon og ikke i koden. Bookingen knytter grunnleggerprisen til datoen for timen, ikke kjøpsdatoen, og merker kunder som har betalt før fristen uten å få time før den.

### 2.2 Brukerhistorier

*Prioritet: M = MVP (nov. 2027), 1.1 = 2028, 2 = 2029.*

| ID | Som … | vil jeg … | slik at … | Akseptansekriterier | Prio |
|---|---|---|---|---|---|
| U01 | ny kunde | logge inn med BankID | jeg slipper passord og vet at det er trygt | BankID via OIDC-megler. Appen ber aldri om fødselsnummer, passord eller kortnummer | M |
| U02 | ny kunde | få vite hvor dataene mine lagres og hvem som er ansvarlig | jeg kan stole på tjenesten | Samtykkeskjerm med Krino Helse AS, Azure Norge og egne nøkler | M |
| U03 | ny kunde | reservere meg mot Fastlegebrevet hvis jeg ikke vil at det sendes | jeg bestemmer selv | Brevet sendes som standard. Reservasjonsbryter med forklaring av hpl. §§ 26 og 29. Endringen logges i `Samtykke` (type fastlegebrev/reservasjon) | M |
| U04 | ny kunde | velge hvilke varsler jeg får | jeg ikke får funn på låseskjermen | Varsler uten innhold. Tre nivåer: praktiske, bare timer, ingen | M |
| U05 | kunde | bestille time, betale på forhånd og sjekke inn digitalt | besøket er avklart, og jeg slipper skranke | Booking mot ledige slots (45 min), Adyen med kort og Vipps, angrerett 14 dager forklart. Digital innsjekk med BankID før timen: samtykker, «Før du kjøper» og helseskjema. Verten ser at kunden er klar. Det gjør at verten bruker ca. 12 min per kunde (BESLUTNINGER §4) | M |
| U06 | kunde | fylle ut helseskjema før besøket | timen brukes på det viktige | Skjema lagres i EPJ. Kan lagres og fortsettes | M |
| U07 | kunde | se ringen min etter besøket | jeg ser at nesten alt er stille | Ringen vises først når legen har godkjent besøket | M |
| U08 | kunde | lese de tre signalene med legens notat | jeg vet hva jeg skal følge med på | Maks tre, i legens rekkefølge, med hva det betyr og ikke betyr, og kilder | M |
| U09 | kunde | få blodsvarene innen 48 timer | jeg slipper å vente lenge | Publiseres etter legegodkjenning. Varsel uten innhold | M |
| U10 | kunde | se hudkartet og nærbildene | jeg forstår hvilke føflekker legen følger | Lyspunkter på silhuett, vurdering fra lege eller hudlege, ingen tolkning i appen | M |
| U11 | kunde | lese hva målingene ikke kan si | jeg ikke føler meg falskt trygg | *Hva vi ikke vet* lenket fra Ringen, Signaler, Blodsvar og Meg | M |
| U12 | kunde | sende sikker melding til klinikken | jeg kan spørre uten å ringe | Svar innen én virkedag. Lagres i journalen. Legevakt 116 117 og 113 synlige | M |
| U13 | kunde | se og laste ned Fastlegebrevet | jeg vet hva fastlegen får | PDF og status (sendt, mottatt via apprec) | M |
| U14 | kunde | eksportere dataene mine | jeg kan ta dem med meg | PDF og FHIR (JSON) i MVP. EHDS-format i versjon 2 | M |
| U15 | kunde | se hvem som har åpnet journalen min | jeg har kontroll | Innsynslogg fra `Tilgangslogg`, med rolle og tidspunkt | M |
| U16 | kunde | slette appkontoen | jeg kan trekke meg | Konto slettes. Journalen oppbevares etter pasientjournalloven, og det forklares | M |
| U17 | kunde | bruke appen på engelsk | jeg forstår alt | Bokmål og engelsk med samme innhold. Medisinsk direktør godkjenner begge | M |
| U18 | kunde | ha mørk modus om kvelden | appen er rolig å åpne | Standard: mørk kl. 19–07. Kan settes til alltid lys eller alltid mørk | M |
| U19 | medlem | se fjorårets ring oppå årets | jeg ser utviklingen | Prikker for fjoråret. Tilgjengelig fra andre besøk (nov. 2028) | 1.1 |
| U20 | medlem | få forslag om Bursdagstimen | neste måling passer inn i livet mitt | Påminnelse etter 12 måneder, uken rundt bursdagen | 1.1 |
| U21 | medlem | fornye bare når jeg sier ja | jeg ikke blir trukket uten å vite det | Avkrysning er av som standard. Knappen er inaktiv til den er krysset av. Kvittering på e-post | 1.1 |
| U22 | kunde | bestille Krino Hud når legen anbefaler det | jeg får kontrollen uten å ringe | Bare synlig med legens anbefaling. Inkluderte kontroller koster 0 kr | 1.1 |
| U23 | kunde | ha video eller telefon med legen ved avvik | oppfølgingen er enkel | Inkludert i 12 måneder. Bestilles fra signalet | 1.1 |
| U24 | bedriftsansatt | løse inn arbeidsgiverkode | jeg slipper å betale selv | Arbeidsgiver får bare antall innløste koder og aggregat ved 20+ | 1.1 |
| U25 | kunde | koble til Apple Health, Health Connect eller Oura | legen ser hverdagen min | Bare lesing. Vises som kontekst, uten tolkning | 2 |
| U26 | medlem | ta en hjemmeprøve mellom besøkene | vi følger et signal tettere | Rekvireres av legen. Svar vises etter legegodkjenning | 2 |
| U27 | kunde i Danmark eller Finland | bruke appen på mitt språk med lokal e-ID | den føles lokal | MitID og finsk e-ID via samme megler. Dansk og finsk tekst | 2 |
| U28 | kunde | eksportere i europeisk format | jeg kan bruke dataene hos andre | EEHRxF-basert eksport innen 26.3.2029 | 2 |

---

## 3. Omfang per versjon

### 3.1 MVP – versjon 1.0 (pilot okt. 2027, åpning 1.11.2027)

**Med:**
- Onboarding: BankID, samtykke (data og forskning), informasjon om at Fastlegebrevet sendes som standard med mulighet for reservasjon, varsler.
- Bestilling og forhåndsbetaling (Adyen: kort og Vipps), angrerett, endring og avbestilling.
- Digital innsjekk med BankID før besøket, og selvbetjente garderobeskap (BESLUTNINGER §4).
- Helseskjema før besøket.
- *Ringen din* (startskjerm), *Tre signaler* med signaldetalj, *Grunnlinjen* (første besøk som nullpunkt), *Hudkartet*, *Blodsvar* (ca. 33 analyser gruppert), *Hva vi ikke vet*.
- *Del med fastlegen*: status og PDF av Fastlegebrevet, bryter for reservasjon.
- Sikre meldinger med klinikken.
- Profil og personvern: språk (nb/en), utseende, samtykker, innsynslogg, eksport (PDF og FHIR), sletting av konto, logg ut.
- Varsler uten innhold (APNs og FCM).
- iOS 16+ og Android 10+. Telefon først. Nettbrett støttes, men får ikke egen layout i MVP.

**Ikke med i MVP:** år-mot-år-sammenligning (det finnes ingen andre besøk før nov. 2028), fornyelse av medlemskap (første fornyelse er nov. 2028), Bedrift-koder, video, wearables, hjemmeprøve og flere land.

### 3.2 Versjon 1.1 (2028)

- Fjorårets ring som prikker og grunnlinje med flere punkter (fra andre besøk i nov. 2028).
- Bursdagstimen-påminnelse etter 12 måneder og fornyelse av Krino Medlem med uttrykkelig samtykke (første utsendelse sep.–okt. 2028).
- Krino Hud-bestilling fra legens anbefaling, med inkluderte kontroller til 0 kr.
- Video- og telefonoppfølging ved avvik, bestilt fra signalet.
- Krino Bedrift (arbeidsgiverkode), Krino Sammen og innløsning av gavekort. Gavekortet løses inn som én Kroppsmåling, ikke som et beløp, og innløsningen sjekker bare at det er gyldig (3 år fra kjøpet). Slik gjelder det også etter prissteget.
- Valg av klinikk og pop-up (Bergen og Stavanger, 2. halvår 2028).
- Ny prisliste fra 1.1.2029 legges inn i 4. kvartal 2028 hvis prisporten nås. Listeprisen blir 4 990 kr og segmentprisene +11,1 %, mens betalte medlemmer beholder prisen til fornyelse (BESLUTNINGER §3). Prisene er konfigurasjon og krever ingen ny appversjon.
- Valgfri produktstatistikk (av som standard), se 13.
- Andre runde med brukertest og tilgjengelighetsrevisjon.

### 3.3 Versjon 2 (2029)

- **Wearables:** Apple Health (HealthKit), Health Connect (Android) og Oura (API). Bare lesing, med eget samtykke per kilde. Vises som kontekst ved siden av klinikkmålingene, uten tolkning, varsler eller terskler. Data som kunden legger inn selv, holdes adskilt fra journalen til legen har vurdert dem.
- **Hjemmeprøve mellom besøkene:** rekvireres av legen ved et signal (for eksempel vitamin D eller HbA1c), analyseres hos laboratoriepartner og vises etter legegodkjenning. Mva og produktavgrensning avklares før lansering (notat 08: ingen frittstående produkter før 2029).
- **Flere land:** dansk, finsk og engelsk (Danmark), med lokal e-ID via megleren. Hvert land har eget behandlingsansvarlig selskap, og plattformen leveres fra Tech AS. Rekkefølgen følger utrullingsplanen: København 2. kvartal 2030 og Helsinki 4. kvartal 2030. De andre klinikkene til og med 2031 er norske (Vika, Bergen, Trondheim og Stavanger). Neste bølge fra 2032 er ikke i Base. Den kan være Dublin, Stockholm og Zürich eller Hamburg (BESLUTNINGER §8). Versjon 2 skal derfor være flerspråklig og flerlandsklar et år før København.
- **EHDS-eksport:** pasientsammendrag i det europeiske utvekslingsformatet (EEHRxF) innen 26.3.2029, med laboratoriesvar, bilder og epikriser innen 26.3.2031. EØS-innlemmelse i Norge er ikke avklart, men vi bygger etter forordningen (EU) 2025/327.
- **KI-modul (CE klasse IIa, Krino Tech AS):** risikomotor og endringsdeteksjon av føflekker. Den lanseres bare etter CE-merking, som egen modul bak en regulatorisk port (se 10.3).

---

## 4. Informasjonsarkitektur

```
Velkommen ── BankID ── Samtykke ── Varsler
                                      │
        ┌──────────┬────────────┬─────┴──────┬────────────┐
     Ringen    Signaler    Grunnlinjen    Hudkartet       Meg
  (startskjerm)    │            │             │             │
        │      Signaldetalj   Tidslinje    Føflekk-ark   ├─ Blodsvar
        │      (blodtrykk,    og grafer    (nærbilder,   ├─ Hva vi ikke vet
        │      føflekk,                    vurdering)    ├─ Del med fastlegen
        │      gripestyrke)                              ├─ Bestilling og medlemskap
        └─ Meldinger (konvolutt øverst)                  ├─ Meldinger
                                                         └─ Profil og personvern
```

**Fem faner:** Ringen, Signaler, Grunnlinjen, Hudkartet og Meg.

**Avvik fra brandplattformen, til godkjenning:** Brandplattformen (kap. 10) har startskjermen *Ringen din* og fanene *Tre signaler*, *Grunnlinjen*, *Hudkartet* og *Hva vi ikke vet*. Appen trenger i tillegg et sted for blodsvar, fastlegedeling, bestilling, meldinger og personvern. Seks faner får ikke plass med lesbar etikett (minst 13 px) på en 360 px bred skjerm, og fem er grensen i både iOS- og Android-retningslinjene. Prototypen bytter derfor fanen *Hva vi ikke vet* med *Meg*, og legger *Hva vi ikke vet* som fast lenke fra Ringen, Signaler, Blodsvar og Meg. Merkevareeier og medisinsk direktør bekrefter eller endrer valget før designfrys 30.6.2027.

**Navigasjon:** Hver skjerm har en stabil dyp lenke (`krino://ringen`, `krino://signal/blodtrykk` og så videre). Varsler åpner alltid innloggingen først og deretter riktig skjerm. Tilbake-knappen følger navigasjonsstakken.

---

## 5. Nøkkelskjermer

Prototypen bruker samme navn som hash i adressen (`app/index.html#ringen`). Dataene i prototypen gjelder en fiktiv person og er merket som eksempeldata.

| Skjerm | Prototype | Formål | Viktige regler |
|---|---|---|---|
| Velkommen | `#velkommen` | Første møte: Måleringen tegner seg, «Mer signal. Mindre støy.», BankID-knapp | Alltid mørk. Ringen tegnes med klokka på 600 ms, signalstreken sist, og ikke ved redusert bevegelse. Aldri som spinner |
| Samtykke | `#samtykke` | Hvor dataene ligger, at legen godkjenner alt, fastlegebrev (sendes som standard, kan reserveres) og forskning (av) | Forskning er av som standard. Alt kan endres senere |
| Varsler | `#varsler` | Velge varsler | «Vi sender aldri funn som push-varsel.» Eksempelvarsel uten innhold |
| Ringen din | `#ringen` | Startskjerm. 60 nøkkelmål som streker. Nesten alt i Grafitt, maks tre i Krino Signal, «følg med» i Rav | Sentrum er tomt. Tekstalternativ og listevisning for skjermleser. Fjorårets prikker fra versjon 1.1 |
| Tre signaler | `#signaler` | Legens prioritering, ett hovedråd for året og hva som skjer videre | Maks tre håndheves i datamodellen |
| Signaldetalj | `#signal-blodtrykk`, `#signal-foflekk`, `#signal-gripestyrke` | Verdi med enhet, referanseområde, utvikling, hva det betyr og ikke betyr, legens notat og kilder | Referansekategorier fra retningslinjen som er oppgitt (for blodtrykk ESC 2024). Tabell under hver graf |
| Grunnlinjen | `#grunnlinjen` | Ett punkt per besøk og grafer mot nullpunkt og normalområde | Ingen helsescore. Grafene tegnes i full bredde og har tabellalternativ |
| Hudkartet | `#hudkartet` | Føflekker som lyspunkter på mørk silhuett, forside og bakside. Endrede punkter får tynn Rav-ring | Bilder er fra CE-merket utstyr i klinikken. Appen gjør ingen egen vurdering |
| Blodsvar | `#blodsvar` | Ca. 33 analyser gruppert (lipider, sukker, nyre, lever, jern, stoffskifte, vitaminer, betennelse, blodstatus) | Filter «Bare følg med». Laboratoriets referanseområder. Ingen tumormarkører |
| Hva vi ikke vet | `#ikke-vet` | Hva målingene ikke kan si, og hvorfor vi lar noen tester være | Lenket fra alle resultatskjermer |
| Del med fastlegen | `#fastlegen` | Fastlegebrevet: innhold, status og reservasjonsbryter | Forklarer §§ 26 og 29. Viser hva fastlegen *ikke* får |
| Bestilling og medlemskap | `#bestill` | Neste besøk (Bursdagstimen), medlemskap 3 790 kr/år og Krino Hud | Fornyelse krever avkrysning. «Betaling med Vipps eller kort skjer her (prototype – ingen betaling)» i prototypen. Prisene er lanseringsprisene for 2027–2028 (se 2.1) |
| Meldinger | `#meldinger` | Sikker innboks med klinikken | Svar innen én virkedag. 116 117 og 113 alltid synlige |
| Meg | `#meg` | Navet for alt som ikke er fane | – |
| Profil og personvern | `#profil` | Språk, utseende, samtykker, innsynslogg, eksport, sletting og logg ut | Sletting krever at kunden skriver SLETT |

**Avvik mellom prototype og MVP:** Prototypen har simulert BankID, betaling, sending og sletting. Den lagrer bare språk og utseende lokalt i nettleseren. Produktstatistikk-bryteren (se 13) er ikke tegnet ennå.

---

## 6. Innhold, tekst og visuelle regler

- **Tone:** som en dyktig lege som har tid. Korte setninger, aktiv form og konkrete tall med enhet.
- **Ordbruk:** ordlisten i brandplattformen gjelder (kap. 6). Vi kaller det en *kroppsmåling* eller *måling*, aldri noe som antyder masseundersøkelse eller teknologiforbedring av kroppen. Ingen fryktbudskap og ingen løfter om helsegevinst.
- **Statussystem** (brandplattform 7.1):
  - *Innenfor normalen*: Grafitt, tynn strek. Omtales samlet som «stille».
  - *Følg med*: Rav #8A5E17, halvfylt sirkel.
  - *Bør undersøkes*: Rav, fylt sirkel. Vises først etter at legen har snakket med kunden.
  - *Signal*: strek i Krino Signal #19B3A1. Det er legens prioritering, maks tre per besøk.
- **Farger:** Krino Signal brukes bare grafisk, aldri som brødtekst på lys bakgrunn. Tekst og knapper bruker Signal dyp #0A7A6E på lys og Isbre #F4F6F5 på mørk bakgrunn. Ingen rødfarge noe sted, heller ikke i feilmeldinger.
- **Typografi:** Instrument Sans for tekst, IBM Plex Mono for verdier, enheter og datoer, Newsreader sparsomt.
- **Statistikk** vises alltid med kilde, for eksempel «3 097 nye tilfeller av føflekkreft i 2025 – Kreftregisteret, Cancer in Norway 2025».
- **Personer:** Appen navngir aldri leger i markedsføring og viser ingen kundesitater. I journalinnhold står legens navn og HPR-nummer slik journalforskriften krever.
- **Godkjenning:** All tekst, også maler for signaler og forklaringer, er versjonert i et innholdssystem og godkjent av medisinsk direktør før publisering.

---

## 7. Integrasjoner og arkitektur

### 7.1 Oversikt

```
 Appen (React Native)          Legedashbord (web, HelseID)
        │  HTTPS, OIDC                 │
        ▼                              ▼
 API-lag (BFF) ── Identitet (BankID-megler) ── Samtykke ── Varsler (APNs/FCM)
        │
 Plattform, Krino Tech AS (Azure Norway East, DR i Norway West)
   ├─ FHIR-tjeneste (godkjente resultater) og Postgres (booking, medlemskap, innhold)
   ├─ Integrasjonsmotor (Azure Integration Services eller NextGen Connect/Mirth)
   │     ├─ WebMed EPJ (API) ── juridisk journal i Krino Helse AS
   │     ├─ Fürst (labsvar via Norsk helsenett)
   │     ├─ Utstyr i klinikken (DICOM, XML, PDF)
   │     └─ Norsk helsenett meldingstjener (Fastlegebrev, apprec)
   ├─ Betaling (Adyen)
   └─ Tilgangslogg (uforanderlig) og SIEM
```

### 7.2 Integrasjoner

| Område | Formål | Standard og protokoll | Valg | Versjon | Merknad |
|---|---|---|---|---|---|
| **Innlogging, kunde** | Sikker identitet | OIDC mot BankID (sikkerhetsnivå høyt) | Criipto eller Signicat, valgt i anbud jan.–feb. 2027 | M | Megleren gir MitID og finsk e-ID i versjon 2 uten ny integrasjon. Fødselsnummer lagres bare kryptert i identitetstjenesten |
| **Innlogging, ansatte** | Tilgang til legedashbord og helsenett-tjenester | HelseID (Norsk helsenett), OIDC med MFA | HelseID | M | Kreves for tjenester i helsenettet |
| **EPJ** | Juridisk journal (pasientjournalforskriften, hpl. §§ 39–40) | WebMed API. FHIR-fasade der det finnes, ellers leverandørens REST-API | WebMed (API er et krav i anbudet) | M | Appen skriver aldri kliniske vurderinger til EPJ. Helseskjema, meldinger og samtykker skrives via API |
| **Laboratorium** | Rekvisisjon og svar for blodpanelet | Standardiserte elektroniske labmeldinger (rekvisisjon og svarrapport) via Norsk helsenett meldingstjener | Fürst Medisinsk Laboratorium. Sykehuslaboratorium som reserve | M | Svar går til EPJ, legen godkjenner og så publiseres de. Løfte: svar i appen innen 48 timer |
| **Hurtigtest** | HbA1c og lipider i samtalen | Utstyrets eksport til EPJ | Abbott Afinion 2 | M | Noklus-kvalitetssikret |
| **Utstyr** | Bilder og målinger | DICOM (hud, netthinne), XML/PDF (EKG, ABI/PWV, kroppssammensetning) | FotoFinder ATBM, ELI 280, MESI mTABLET, seca, Optomed, iCare | M | Kontraktskrav: dokumentert eksport eller API. Ingen proprietære låser (notat 05) |
| **Fastlegebrev og epikrise** | Hpl. § 26 (sendes som standard), med reservasjonsrett etter § 29 | Strukturert epikrise via Norsk helsenett meldingstjener, med applikasjonskvittering (apprec). Mottaker fra Fastlegeregisteret og Adresseregisteret | Norsk helsenett | M | Status vises i appen. Medlemskap i Norsk helsenett: 1 495–8 826 kr/mnd (2026-priser, notat 02) |
| **Betaling** | Forhåndsbetaling, medlemskap, Krino Hud | Adyen Drop-in (kort, Vipps), tokenisering, 3-D Secure | Adyen (også terminal i klinikken) | M | Appen ser aldri kortdata. Ca. 50 kr per måling i variabel kost (BESLUTNINGER 4) |
| **Booking** | Ledige tider for 4→5 suiter, 45 minutter målinger og 20 minutter lege | REST mot egen bookingtjeneste, synkronisert med timeboken i EPJ | Egen tjeneste i plattformen, eller WebMeds timebok hvis API-et dekker behovet. Avgjøres i mars 2027 | M | Angrerett 14 dager (angrerettloven § 21). Ved time innen 14 dager kreves uttrykkelig samtykke etter § 22 c |
| **Meldinger** | Sikker kontakt med klinikken | Egen meldingstjeneste, lagret til EPJ | Plattformen | M | Svarmål én virkedag |
| **Varsler** | Beskjed om at noe er klart | APNs og FCM, uten helseinnhold i nyttelasten | – | M | Teksten er fast: «Du har en ny melding fra klinikken» |
| **E-post og SMS** | Kvitteringer og påminnelser | Leverandør med lagring i EØS | Avgjøres i anbud | M | Ingen helseopplysninger i e-post eller SMS |
| **Sky** | Drift | Azure Norway East (primær, tilgjengelighetssoner) og Norway West (DR) | Microsoft Azure | M | Ca. 0,24–0,48 MNOK i året i lagring og beregning (notat 05, estimat) |
| **Tilgangslogg** | Hvem har sett hva | FHIR AuditEvent, uforanderlig lagring (WORM), Microsoft Sentinel som SIEM | – | M | Vises i appen som innsynslogg |
| **Wearables** | Kontekst fra hverdagen | HealthKit, Health Connect, Oura API | – | 2 | Bare lesing, eget samtykke |
| **EHDS** | Eksport og utveksling | EEHRxF (FHIR-basert pasientsammendrag) | – | 2 | Milepæl 26.3.2029 |

### 7.3 Arkitekturprinsipper

- **To domener i koden:** (A) plattformen, som *ikke* er medisinsk utstyr: booking, visning av godkjente resultater, meldinger, samtykke og deling. (B) Moduler som *er* medisinsk utstyr (KI-modulen fra 2029). Domenene har egne repoer, egne release-løp og egen dokumentasjon, slik at B kan sertifiseres uten at A blir medisinsk utstyr (notat 11, anbefalt arkitektur).
- **EPJ er journalen, FHIR-tjenesten er publiseringslaget.** Bare godkjente og versjonerte ressurser kopieres til FHIR-tjenesten som appen leser fra.
- **Flerland fra start:** land, språk, valuta og behandlingsansvarlig selskap er felt i datamodellen, ikke kode. Krino Helse AS er behandlingsansvarlig i Norge, og Tech AS er databehandler.
- **Klient:** React Native med TypeScript. Felles designtokens fra `brand/assets/tokens.css`. Ingen tredjeparts-SDK-er som sender data ut, unntatt betaling (Adyen) og innlogging (megler).

---

## 8. Ikke-funksjonelle krav

| Krav | Mål |
|---|---|
| Tilgjengelighet for API | 99,9 % per måned (estimat). Planlagt vedlikehold utenom åpningstid (man–fre 07.30–20.00, lør 09.00–16.00) |
| Gjenoppretting | RPO 15 minutter, RTO 4 timer (Norway West) |
| Ytelse | Ringen vises innen 1,5 s på en fire år gammel telefon med 4G |
| Krasjfrie økter | ≥ 99,8 % |
| Støttede versjoner | iOS 16+ og Android 10+, de siste tre store OS-versjonene ved lansering |
| Offline | Sist viste godkjente resultater kan leses i 24 timer, kryptert på enheten |
| Språk | All tekst i innholdssystemet, aldri hardkodet. nb og en ved lansering, da, fi og sv klargjort |

---

## 9. Datamodell

### 9.1 Kjerneentiteter

| Entitet | Nøkkelfelt | Relasjoner | FHIR | Kildesystem |
|---|---|---|---|---|
| **Person** | `id` (UUID), kryptert fødselsnummer (bare i identitetstjenesten), navn, fødselsdato, kjønn (for referanseområder), språk, land, fastlege (HPR-nummer fra Fastlegeregisteret), kontaktinfo, preferanser (utseende, varsler) | har mange Besøk, Lesjoner, Samtykker og Delinger | Patient | Plattformen, speilet i EPJ |
| **Besøk** | `id`, `personId`, klinikk, dato, type (første, medlem, pilot, bedrift, sammen), status (bestilt, gjennomført, godkjent, publisert), ansvarlig lege (HPR), hovedråd, `erNullpunkt` | har mange Målinger, maks tre Signaler, ett Blodsvar | Encounter | EPJ |
| **Måling** | `id`, `besøkId`, kode (NPU, LOINC eller SNOMED CT), verdi, enhet (UCUM), referanseområde (nedre, øvre, kilde, versjon), metode og utstyr (UDI), tidspunkt, modul (hjerte og kar, kropp, øye, blod, hud) | tilhører Besøk, kan inngå i Signal | Observation | EPJ og utstyr via integrasjonsmotor |
| **Signal** | `id`, `besøkId`, rang (1–3), type (følg med, bør undersøkes, positiv endring), tittel, legens notat, hva det betyr, hva det ikke betyr, plan, kilder, koblede Målinger og Lesjoner | tilhører Besøk. Maks tre per Besøk håndheves i databasen | ClinicalImpression med Flag | Legedashbord, lagret i EPJ |
| **Lesjon** | `id`, `personId`, ID på kroppskartet (for eksempel B12), side (forside eller bakside), koordinater på silhuetten, anatomisk sted (SNOMED CT), første gang sett, bilder (DICOM-referanser), diameter per år, endringsstatus, vurderinger (lege eller hudlege, dato) | har mange Målinger og bilder over tid | BodyStructure, Observation og Media/ImagingStudy | FotoFinder via integrasjonsmotor, vurdering i EPJ |
| **Blodsvar** | `id`, `besøkId`, rekvisisjonsnummer, laboratorium, prøvetidspunkt, mottatt, status (foreløpig, endelig, korrigert), analyser (Målinger) | tilhører Besøk | DiagnosticReport | Fürst via Norsk helsenett til EPJ |
| **Legegodkjenning** | `id`, objekt (type, id, versjon), godkjent av (HPR og rolle), tidspunkt, kommentar, publiseringstidspunkt, eventuell tilbaketrekking med begrunnelse | peker på Besøk, Signal, Blodsvar, Lesjonsvurdering eller tekst | Provenance | Legedashbord |
| **Samtykke** | `id`, `personId`, type (vilkår, fastlegebrev/reservasjon, forskning, varsler, fornyelse av medlemskap, produktstatistikk, wearables per kilde), status, tekstversjon, tidspunkt, kanal, tilbaketrukket | tilhører Person | Consent | Plattformen, kopi i EPJ |
| **Deling** | `id`, `personId`, mottaker (fastlege med HPR, eksport, annen virksomhet), innhold (dokumentreferanse og versjon), kanal (helsenettet, PDF, FHIR), tidspunkt, kvittering (apprec), status | tilhører Person, styres av Samtykke | Communication, DocumentReference og AuditEvent | Plattformen og meldingstjener |

**Støtteentiteter:** Medlemskap (periode, pris, fornyelsessamtykke), Bestilling og Betaling (Adyen-referanse, aldri kortdata), Melding, Tilgangslogg (AuditEvent), Innholdsversjon (godkjente tekster).

### 9.2 Regler i datamodellen

1. **Publiseringsregel:** En ressurs er synlig i appen bare når den har en gyldig `Legegodkjenning` for akkurat den versjonen. Dette sjekkes i API-laget, ikke i klienten.
2. **Uforanderlige versjoner:** Retting lager en ny versjon med begrunnelse. Kunden ser «Oppdatert av legen» med dato.
3. **Maks tre signaler** per Besøk håndheves med en databasebegrensning.
4. **Status settes av legen.** Feltet `status` på Måling og Signal skrives bare fra legedashbordet.
5. **Ingen fødselsnummer i appen.** Appen bruker `Person.id`.
6. **Sletting:** Appkonto og preferanser slettes. Journalinnhold oppbevares etter pasientjournalloven, og kunden kan be om innsyn, retting og sletting etter de reglene.

---

## 10. MDR-grensen

### 10.1 MVP: ikke medisinsk utstyr

BESLUTNINGER kap. 1 slår fast: *«I år 1 er det ingen egen diagnostisk programvare. All diagnostikk i Oslo skjer med tredjeparts CE-merket utstyr og KI. Krino-appen viser og forklarer bare det legen har godkjent.»* Vi dokumenterer en kvalifiseringsvurdering etter MDCG 2019-11 før piloten, signert av medisinsk direktør.

**Harde krav som gjør at appen holder seg utenfor MDR regel 11** (testes automatisk i CI og i hver release-sjekk):

1. Appen viser bare resultater, statuser og tekster som har legegodkjenning.
2. Appen regner ikke ut risikoskår, sannsynlighet, prediksjon, triage eller ny klinisk informasjon. NORRISK 2 beregnes av legen i EPJ eller dashbordet og vises som legens tekst.
3. Hudkartet viser bilder og vurderinger fra lege eller hudlege. Endringsdeteksjonen skjer i CE-merket utstyr i klinikken (Moleanalyzer pro, MDR IIa), ikke i appen.
4. Ringen er en fast grafisk framstilling av godkjente verdier mot godkjente referanseområder. Lengden følger en dokumentert formel, og fargen følger legens status. **Åpent punkt:** Vi ber om regulatorisk vurdering av ringen i MDCG-vurderingen. Hvis den anses som beslutningsstøtte, er reserveløsningen at ringen bare viser legens status (lengde lik for alle stille mål).
5. Wearables-data (versjon 2) vises som rå kontekst uten terskler, varsler eller tolkning.

### 10.2 Hvorfor KI-modulen ligger i Krino Tech AS

Unntaket for egentilvirkning i MDR art. 5(5) gjelder bare utstyr som lages og brukes i samme helseinstitusjon. Det faller bort når koden ligger i et eget selskap, når datterselskaper i andre land bruker den, eller når pasienter legger inn data utenfra (MDCG 2023-1, notat 11). Krino skal til tre land innen 2031 (Norge, Danmark og Finland), med en neste bølge fra 2032, så unntaket holder uansett ikke. BESLUTNINGER kap. 1 legger derfor IP, app, ISO 13485 og MDR-produsentrollen i **Krino Tech AS**.

**Lukket 13.12.2026:** Brandplattformen 11.4 er oppdatert til strukturen i BESLUTNINGER §1:
- **Krino Group AS** er morselskapet for investorer og opsjoner.
- **Krino Tech AS** eier IP, merkevare, app og dataplattform. Selskapet har ISO 13485 og blir MDR-produsent.
- **Krino Helse AS** driver klinikkene i Norge og er behandlingsansvarlig.

Konsekvensen for MVP er ingen, fordi appen ikke er medisinsk utstyr.

### 10.3 Veien til CE klasse IIa (Krino Tech AS)

| Tid | Steg |
|---|---|
| 2. kvartal 2027 | Kvalitetssystem etter ISO 13485 starter i Tech AS («ISO 13485-light» først, notat 02). Utpeke person med ansvar for regeletterlevelse (PRRC, MDR art. 15) |
| 2027–2028 | Programvarelivsløp etter IEC 62304 (forventet sikkerhetsklasse B), risikostyring etter ISO 14971, brukbarhet etter IEC 62366-1, helseprogramvare etter IEC 82304-1, informasjonssikkerhet etter IEC 81001-5-1 |
| 2028 | Kvalitet og regulatorisk 0,5 årsverk (BESLUTNINGER kap. 6). Klinisk evaluering (MDR art. 61 og vedlegg XIV) på data fra Oslo, med etisk godkjenning der det trengs. Valg av teknisk kontrollorgan og søknad |
| 2.8.2028 | Høyrisikokravene i EUs KI-forordning gjelder for KI i medisinsk utstyr. Samsvarsvurderingen samordnes med MDR hos kontrollorganet (notat 11) |
| 2029 | CE-merke i klasse IIa etter 13–18 måneder hos kontrollorganet. Overvåking etter markedsføring (PMS og PMCF) |

**Kostnad (estimat):** 3–8 MNOK de to første årene for kvalitetssystem, teknisk dokumentasjon, klinisk evaluering og gebyrer (notat 11), hvorav 1,5–4 MNOK til kontrollorganet over 18–30 måneder (notat 02). SkatteFUNN kan gi 0,3–0,6 MNOK i året for risikomotoren, men ikke for appen, som regnes som rutinemessig produktutvikling (notat 09).

---

## 11. Sikkerhet og personvern

| Område | Krav |
|---|---|
| **Roller** | Krino Helse AS er behandlingsansvarlig. Krino Tech AS er databehandler med databehandleravtale. Underleverandører (Microsoft, BankID-megler, e-post/SMS) står i en offentlig liste. Adyen er selvstendig behandlingsansvarlig for betalingsdata |
| **Grunnlag** | GDPR art. 6(1)(b) og 9(2)(h), pasientjournalloven og helsepersonelloven. Forskning bare med eget samtykke, av som standard |
| **DPIA** | Ferdig før første pasient (sep. 2027). Forhåndsdrøfting med Datatilsynet hvis høy restrisiko gjenstår. Oppdateres før versjon 1.1 og 2 (wearables og hjemmeprøve krever ny vurdering) |
| **Normen** | Gap-analyse mot Normen v7.1 i feb.–apr. 2027. Normen blir bindende gjennom avtalen med Norsk helsenett |
| **Personvernombud** | Eksternt, 0,1–0,2 årsverk (notat 02) |
| **Lagring** | Bare i EØS: Azure Norway East, med reserve i Norway West. Ingen avhengighet av EU–US Data Privacy Framework for helsedata |
| **Kryptering** | TLS 1.3 i transport. AES-256 i ro med kundestyrte nøkler i Azure Key Vault Managed HSM («egne nøkler»). Feltkryptering av fødselsnummer. Nøkkelrotasjon hvert år og ved hendelser |
| **Klient** | Innlogging med BankID, deretter enhetsbinding og Face ID, fingeravtrykk eller kode for å åpne appen. Ny BankID hver 90. dag og ved ny enhet. Skjult innhold i appveksleren. Sertifikatfesting. Lokal lagring kryptert i Keychain og Keystore. Mål: OWASP MASVS L2 |
| **Ansatte** | HelseID med MFA, rollebasert tilgang etter tjenstlig behov, «bryte glasset» med begrunnelse og etterkontroll |
| **Tilgangslogg** | All lesing og skriving av helsedata logges som AuditEvent i uforanderlig lagring, med alarmer i SIEM. Kunden ser loggen i appen |
| **Testing** | Statisk kodeanalyse og kontroll av tredjepartsbiblioteker i hvert bygg. Uavhengig pen-test før første pasient (sep. 2027), før hver hovedversjon og minst én gang i året. DPIA, gap-analyse og pen-test: 150 000–600 000 kr (notat 02) |
| **Hendelser** | Beredskapsplan med varsling til Datatilsynet innen 72 timer og til berørte uten ugrunnet opphold |
| **Dataminimering** | Ingen helseopplysninger i varsler, e-post, SMS eller analysehendelser. Appen ber aldri om kortnummer, passord eller fødselsnummer |
| **Bedrift** | Arbeidsgiver får aldri individdata, bare anonymisert aggregat ved 20 eller flere |

---

## 12. Universell utforming (WCAG 2.1 AA)

Nettside, app og selvbetjening skal følge WCAG 2.1, og Uutilsynet fører tilsyn (notat 02). Revisjon ved lansering koster 50 000–150 000 kr og ligger i det regulatoriske budsjettet.

- **Skjermleser:** VoiceOver og TalkBack. Ringen har et tekstalternativ («56 stille, 3 signaler, 1 følg med») og en listevisning med alle 60 nøkkelmål. Alle grafer har en tabell under seg.
- **Tekststørrelse:** Dynamic Type og Androids skriftskalering opp til 200 % uten at innhold forsvinner. Minste tekst er 13 px.
- **Kontrast:** minst 4,5:1 for tekst og 3:1 for grafiske elementer. Krino Signal brukes aldri som brødtekst på lys bakgrunn.
- **Farge alene:** Status vises alltid med ikon og tekst (WCAG 1.4.1).
- **Trykkflater:** minst 44 × 44 pt.
- **Bevegelse:** Respekterer «redusert bevegelse». Da tegnes ikke ringen og skjermovergangene er av. Ingen automatisk avspilling.
- **Tid:** Ingen tidsfrister i skjemaer. Utlogging ved inaktivitet varsles og kan forlenges.
- **Språk:** Riktig språkkode per tekst (nb, en). Klart språk, testet med kunder over 60 år.
- **Prosess:** Tilgjengelighet er med i definisjonen av ferdig for hver historie. Brukertest med synshemmede og eldre før piloten og før versjon 1.1.

---

## 13. Analyse uten tredjepartssporing

- **Ingen tredjeparts-SDK-er for analyse, reklame eller krasjrapportering som sender data ut av EØS.** Ingen reklame-ID, ingen sporing på tvers av apper og derfor ingen ATT-dialog på iOS.
- **Driftsnøkkeltall** (for eksempel andel som har åpnet svar innen 48 timer) beregnes fra plattformens egne driftsdata. Klinikken trenger uansett å vite at kunden har lest svaret, for å kunne følge opp. Tallene rapporteres bare aggregert, med minst 20 personer per celle.
- **Produktstatistikk** (hvilke skjermer som brukes, hvor folk stopper) samles bare med samtykke, av som standard, etter ekomloven. Den driftes selv i Azure Norge (for eksempel selvhostet Matomo eller egen hendelseslogg), med roterende pseudonym-ID og uten helseverdier i hendelsene.
- **Krasjrapporter** går til egen innsamling i EØS, uten skjerminnhold.
- **Kvalitetsløftene** i BESLUTNINGER kap. 2 (andel henvist til spesialist, positiv prediktiv verdi, andel «alt stille», belastning på fastlegen per 1 000 målinger og NPS) beregnes fra EPJ og plattformen og publiseres. NPS spørres i appen 14 dager etter besøket, maks én gang per besøk.

---

## 14. Team og budsjett

### 14.1 Team (sju roller)

Notat 05 anslår ca. 7 årsverk til en MVP (produktleder, designer, 2 mobil/frontend, 2 backend, 0,5 QA og 0,5 sikkerhet/DevOps). BESLUTNINGER kap. 6 bemanner hovedkontoret med CTO, tre utviklere og designer fra jan.–mars 2027. Finansmodellen har CTO fra januar og de tre utviklerne og designeren fra februar 2027. Vi dekker resten med innkjøp og klinisk produkteierskap:

| # | Rolle | Form | Start | Ansvar |
|---|---|---|---|---|
| 1 | CTO, også produktleder og arkitekt | Ansatt, Tech AS | Jan. 2027 | Arkitektur, sikkerhet, Normen, leverandører, prioritering |
| 2 | Produktdesigner | Ansatt | Feb. 2027 | App, booking, legedashbord og klinikkskjermer. Eier designsystemet |
| 3 | Utvikler, mobil (React Native) | Ansatt | Feb. 2027 | Appen på iOS og Android |
| 4 | Utvikler, backend og plattform | Ansatt | Feb. 2027 | API, FHIR-tjeneste, booking, samtykke, tilgangslogg |
| 5 | Utvikler, integrasjon og data | Ansatt | Feb. 2027 | WebMed, Fürst, Norsk helsenett, utstyr, Adyen |
| 6 | QA og testing på enheter (ca. 0,5) | Innkjøpt | Mai 2027 | Testplan, regresjon, tilgjengelighet |
| 7 | Sikkerhet og DevOps (ca. 0,5) | Innkjøpt, deretter ansatt med utvikler nr. 4 (2029) og nr. 5 (2030) | Apr. 2027 | Infrastruktur som kode, overvåking, beredskap |

**Klinisk produkteier:** medisinsk direktør (ca. 0,2 årsverk fra mai 2027) godkjenner protokoller, terskler og all tekst. **Fra 2028:** kvalitet og regulatorisk 0,5 årsverk (1,0 i 2029). Utviklerteamet vokser fra 3 til 4 i 2029 og til 5 fra 2030, og designer fra 1 til 1,5 fra 2030 (finansmodellen). Det dekker versjon 1.1, versjon 2 og KI-modulen.

### 14.2 Budsjett

| Post | Beløp | Kilde |
|---|---|---|
| Lønn til appteamet, fullt år (lastet med sosiale kostnader og pensjon) | CTO 1,79 + utviklere 3 × 1,34 = 4,03 + designer 1,15 = **6,98 MNOK/år** (2027-lønn × 1,28) | Finansmodellen, BESLUTNINGER kap. 4 |
| Lønn til appteamet i 2027 | **ca. 6,5 MNOK** (finansmodellen: CTO fra januar, utviklere og designer fra februar). Notat 06 §10.4 har 2,38 (CEO og CTO), 1,97 (utviklere) og 0,65 (designer), men regnet med åpning 1.9.2027 og senere oppstart | Notat 06, BESLUTNINGER kap. 6 |
| Eksternt kjøp (capex 2027) | **1,25 MNOK inkl. mva** (1,0 MNOK eks. mva), del av flaggskipets capex på 25,1 MNOK | BESLUTNINGER kap. 5, notat 08 |
| Forslag til fordeling av 1,25 MNOK | QA og testing 0,30 · integrasjonsbistand (WebMed, helsenettet, Fürst) 0,35 · brukertester med eldre og synshemmede 0,15 · illustrasjon, innhold og engelsk språkvask 0,15 · uavhengig kodegjennomgang for sikkerhet 0,15 · buffer 0,15 | Egen vurdering |
| Ikke med i appbudsjettet | DPIA, Normen og pen-test (150–600 k) og WCAG-revisjon (50–150 k) ligger i det regulatoriske budsjettet | Notat 02 |
| Sky | ca. 0,24–0,48 MNOK/år (Standard, estimat) | Notat 05 |
| Løpende tjenester | BankID-megler (pris per innlogging, fastsettes i anbud), Norsk helsenett 1 495–8 826 kr/mnd, betaling ca. 50 kr per måling, e-post og SMS | Notat 02, BESLUTNINGER kap. 4 |
| Videre drift og utvikling | 3–6 MNOK/år, mest personell | Notat 05 |
| Avskrivning | Utstyr og app over 5 år | Notat 08 |

**Merk:** Notat 05 anslo MVP-en til 4,5 MNOK som egen capex. Den linjen er tatt ut fordi den dobbelttalte utviklerlønnen som allerede ligger i hovedkontoret (notat 08 og 09). 4,5 MNOK er fortsatt et nyttig mål på innsatsen: ca. 7 årsverk i 6–8 måneder. Et byrå ville kostet 3,6–7,2 MNOK.

---

## 15. Utgivelsesplan

| Tid | Milepæl | Port før neste steg |
|---|---|---|
| Jan.–feb. 2027 | Teamet på plass. Anbud på EPJ (WebMed, API-krav) og BankID-megler. Arkitektur og trusselmodell | Leverandører signert |
| Mars–apr. 2027 | Appen starter (BESLUTNINGER kap. 7). Designsystem fra brand-tokens. Onboarding, BankID, samtykke. Normen-gap og DPIA starter | Klikkbar prototype testet med 10–15 personer fra ventelisten |
| Mai–juni 2027 | Booking og Adyen. Helseskjema. Innholdssystem. **Designfrys 30.6.2027** (fanevalget i 4 avklart) | Medisinsk direktør har godkjent maler og tekster |
| Juli–aug. 2027 | Resultatkjeden: utstyr → integrasjonsmotor → EPJ → legegodkjenning → FHIR → app. Ringen, Signaler, Hudkartet, Blodsvar. Fastlegebrev via helsenettet | Ende-til-ende-test med testpasienter |
| Sep. 2027 | DPIA ferdig, Normen, pen-test, WCAG-revisjon, MDCG 2019-11-vurdering. Intern beta med ansatte (pilot på ansatte) | Ingen kritiske eller høye funn åpne |
| Okt. 2027 | **Pilot:** 400 kunder (2 490 kr). Appen i App Store og Google Play, med tilgang bare for inviterte | Svar innen 48 t ≥ 95 %, ingen alvorlige hendelser |
| **1.11.2027** | **Versjon 1.0, åpning av Krino Majorstuen** | – |
| 1. kvartal 2028 | 1.0.x: stabilisering og tilbakemeldinger fra piloten | – |
| 2.–3. kvartal 2028 | **Versjon 1.1:** Bursdagstimen og fornyelse (før de første fornyelsene i nov. 2028), Krino Hud, video, Bedrift, Sammen, gavekort, pop-up Bergen og Stavanger | Ny DPIA-vurdering |
| 4. kvartal 2028 | Fjorårets ring og flere punkter i grunnlinjen, når de første kommer tilbake. Ny prisliste fra 1.1.2029 hvis prisporten nås i nov. 2028 | Prisporten (BESLUTNINGER §3) |
| 2029 | **Versjon 2:** EHDS-eksport (innen 26.3.2029), wearables, hjemmeprøve, flerspråklig og flerlandsklar (dansk og finsk). KI-modulen bare etter CE-merke | Regulatorisk port for KI-modulen |

**Rytme:** utgivelse annenhver uke, med trinnvis utrulling (10 %, 50 %, 100 %) og funksjonsbrytere. Kritiske feil rettes samme dag. Tekstendringer publiseres fra innholdssystemet uten ny appversjon, etter godkjenning.

**Sjekkliste per release:** MDR-kravene i 10.1 er bestått, tilgjengelighetstester er grønne, ingen nye tredjeparts-SDK-er, medisinsk direktør har godkjent tekstendringer, endringslogg er skrevet og DPIA-endringer er vurdert.

---

## 16. KPI-er

*Mål for år 1 er forslag (egen vurdering), med unntak av svartiden på 48 timer og portene for Series A, som står i BESLUTNINGER.*

| KPI | Definisjon | Mål år 1 | Kilde |
|---|---|---|---|
| **Aktivering** | Andel betalende kunder som har logget inn, gitt samtykke, fylt ut helseskjema og sjekket inn digitalt før besøket | ≥ 85 % | Plattformen |
| **Svar sett innen 48 t** | Andel kunder som åpner blodsvarene innen 48 timer etter at legen har publisert dem | ≥ 80 % | Lesekvittering i plattformen |
| Svartid | Andel blodsvar publisert innen 48 timer etter prøvetaking | ≥ 95 % | EPJ og plattformen |
| **Fornyelsessamtykke** | Andel som gir uttrykkelig samtykke til ny måling eller medlemskap innen 12 måneder | Førstegangskunder ≥ 45 % (modellen), medlemmer ≥ 80 % (modellen). Port for Series A (okt. 2028): ≥ 40 % av de første kundene har forhåndsbetalt medlemskap eller ny time | Plattformen, BESLUTNINGER kap. 4 og 9 |
| Månedlig retur | Andel aktive kunder som åpner appen minst én gang i måneden de første 3 månedene etter besøket | ≥ 50 % | Driftsdata, aggregert |
| Fastlegedeling | Andel som reserverer seg mot Fastlegebrevet | Følges, uten mål. Medisinsk direktør gjennomgår en høy eller økende andel | Samtykke (reservasjon) |
| Meldinger | Andel meldinger besvart innen én virkedag | ≥ 95 % | Meldingstjenesten |
| NPS | Etter besøk og app, spurt i appen | ≥ 70 (port for Series A) | Appen |
| Krasjfrie økter | Andel økter uten krasj | ≥ 99,8 % | Egen krasjinnsamling |
| Tilgjengelighet | Åpne avvik fra WCAG 2.1 AA | 0 kritiske | Revisjon |
| Support | Henvendelser om appen per 100 målinger | ≤ 5 | Kundeservice |

**Det vi ikke måler:** tid i appen eller antall åpninger som mål i seg selv. En rolig app som åpnes når det er noe å se, er et godt resultat.

---

## 17. Åpne spørsmål og risiko

| # | Spørsmål eller risiko | Eier | Frist |
|---|---|---|---|
| 1 | Selskap for egen programvare. **Lukket:** Krino Tech AS (BESLUTNINGER §1). Brandplattformen 11.4 er oppdatert 13.12.2026 | CEO og CTO | Lukket |
| 2 | Regulatorisk vurdering av ringens geometri (10.1 punkt 4) | Medisinsk direktør | Aug. 2027 |
| 3 | *Hva vi ikke vet* som fane eller fast lenke (4) | Merkevareeier og medisinsk direktør | 30.6.2027 |
| 4 | Om WebMeds API dekker publisering, booking og meldinger. Ellers egen tjeneste | CTO | Mars 2027 |
| 5 | Valg av BankID-megler (Criipto eller Signicat) og pris per innlogging | CTO | Feb. 2027 |
| 6 | Fürst er eneste private laboratorieleverandør. Sykehuslaboratorium som reserve krever egen meldingsflyt | CTO og klinikksjef | Juni 2027 |
| 7 | Mva for hjemmeprøve og eventuelle frittstående produkter (bindende forhåndsuttalelse) | CEO | Før versjon 2 |
| 8 | EØS-innlemmelse av EHDS og KI-forordningen i Norge | Kvalitet og regulatorisk | Løpende |
| 9 | Pilotkunder må kunne bruke appen før offentlig lansering. Krever invitasjonsflyt i appbutikkene | CTO | Sep. 2027 |

---

*Kilder: `BESLUTNINGER.md` (kap. 1–9), `brand/brandplattform.md` (kap. 3, 6, 7, 10 og 11), `research/02-regulering-norge.md`, `research/05-hardware-it.md` (§§ 3.9.3–3.9.4), `research/06-personale.md` (§§ 10–10.4), `research/08-oppfolging-1.md`, `research/09-oppfolging-2.md` og `research/11-europa-regulering-struktur.md`. Prototype: `app/index.html`.*
