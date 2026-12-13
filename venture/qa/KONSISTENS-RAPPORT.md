# Konsistensrapport – KRINO

**Dato:** 12.12.2026
**Rolle:** Kritisk analytiker på vegne av en investor. Vi leter etter tall som ikke stemmer, ikke etter formuleringer.
**Rangorden:** Modellen avgjør finansielle utfall. BESLUTNINGER.md avgjør beslutninger. Notat 02, 08 og 11 avgjør regulatoriske fakta. BESLUTNINGER.md er ikke endret, fordi den eies av gründer. Avvik der er lagt under åpne punkter.

---

## 1. Omfang og metode

**Lest i sin helhet:**
- BESLUTNINGER.md
- finans/README.md og alle filene i finans/csv
- FORRETNINGSPLAN.md
- pitch/PITCH.md, pitch/TEASER.md og pitch/INVESTOR-FAQ.md
- drift/BEMANNING.md, COMPLIANCE-SJEKKLISTE.md, KLINISK-STYRING.md, LANSERINGSPLAN.md, LEVERANDORER.md, MALEPROTOKOLL.md, STILLINGSANNONSER.md og TIDSPLAN-2027.md

**Søkt gjennom etter priser og fakta:** nettside/index.html (teksten ligger i JavaScript-strenger), app/index.html og app/APP-SPEC.md.

**Kryssjekket mot forskningsnotatene:**
- notat 01 §9: Nekos medlemmer, målinger og venteliste
- notat 02: epikrise, mva og § 3-3 a
- notat 06: legestillinger, lønn og G
- notat 08: break-even, kontantbehov og HK
- notat 10 §1 og notat 12: Nekos klinikker

**Modellen:** Kopien av finans/Krino_finansmodell.xlsx har md5 199afa22…, det samme som filen i repoet. Vi lastet den inn i openpyxl, lagret den uten bufrede verdier og regnet den om i LibreOffice 24.2.7.2 i headless-modus. Arbeidsfilene ligger i scratchpad (recalc/stripped.xlsx og recalc/out2/stripped.xlsx).

---

## 2. Omregning av modellen

| Kontroll | Resultat |
|---|---|
| Feilverdier (#REF!, #DIV/0!, #VALUE!) | 0 |
| Kontantavstemming (Månedlig mot Kapital) | 0,000 |
| Balansekontroll | 0,000 |
| Årlig mot sum av Månedlig (omsetning, EBITDA, kontantstrøm, målinger) | 0 på alle |
| Laveste ledige kapasitet | 88,6 % (ingen måned over kapasitet) |
| Laveste kontantbeholdning | 9,28 MNOK i jan. 2027 |
| Runway rett før Series A (nov. 2028) | 3,10 måneder (kasse 12,41 MNOK, brenning 4,00 MNOK per måned) |
| Kontroller-arket | «ALT OK» |

Alle verdiene etter omregningen er identiske med finans/README.md og finans/csv. Modellen har ingen feil som krevde endring i bygg_modell.py, så den er ikke bygget på nytt.

---

## 3. Ti håndkontroller av formler (alle bestått)

| # | Formel | Regnet for hånd | Modellen | Status |
|---|---|---|---|---|
| 1 | Kapasitet Oslo, nov. 2027 | 61 t/uke × 60/45 × 49,5 uker = 4 026 per suite. 4 suiter = 16 104 per år, som gir 1 342 per måned | 1 342 | OK |
| 2 | Målvolum, driftsår 1 | 1 342 × 45 % = 603,9 | 603,9 | OK |
| 3 | Omsetning Oslo, nov. 2027 | 416,691 × 3 690 + 90,585 × 4 145 + 48,312 × 3 590 × 2 = 2,2599 MNOK | 2,2599 | OK |
| 4 | Variabel kostnad, nov. 2027 | 603,9 × 1 349 kr = 0,8147 MNOK | 0,8147 | OK |
| 5 | FTE-gulv | Lege max(2,5; 2,013) = 2,5. Sykepleier max(5; 4,17) = 5 | 2,5 / 5 | OK |
| 6 | Klinikklønn per måned | SUMPRODUCT 14 813 760 × 1,03 / 12 = 1,2715 MNOK | 1,2715 | OK |
| 7 | Husleie Oslo per måned | 567 m² × 4 325 kr × 1,075 / 12 = 0,2197 MNOK | 0,2197 | OK |
| 8 | HK, nov. 2028 | Lønn 14,7456 × 1,04 / 12 = 1,2780. Drift 10,5 FTE × 0,2425 / 12 × 1,03 = 0,2186 | 1,2780 / 0,2186 | OK |
| 9 | Kontanter, nov. 2028 | 17,3654 + (−4,9247 kontantstrøm − 0,0422 leasing + 0,0094 renter) = 12,4078. Runway 12,4078 / 3,997 = 3,10 | 12,4078 / 3,104 | OK |
| 10 | Årssum 2027 | Målinger 400 + 2 × 603,9 = 1 607,8. Omsetning 0,996 + 2 × 2,2599 = 5,5159 MNOK. Pilot 400 × 2 490 kr | 1 607,8 / 5,5159 | OK |

**Ekstra kontroller:**
- Kontantkurven: 53,1 (feb. 2027), 82,1 (mai 2027), 51,0 (okt. 2027), 42,6 (feb. 2028) og 12,4 MNOK (nov. 2028).
- Akkumulert kontantstrøm før finansiering for jan. 2027–nov. 2028 er −84,597 MNOK. Den fordeler seg slik:
  - Oslo capex 25,15
  - HK 30,04
  - klinikk-EBITDA 16,16
  - pop-up 5,0
  - Oslo 2 og garantier, netto etter SkatteFUNN, 5,05
  - FoU 3,21
- Portene i Base er ikke nådd:
  - pop-up: 40,5 % utnyttelse i porttesten
  - Series A: 55 % utnyttelse og Oslo-EBITDA −0,88 MNOK
  - Series B: 1 av 3 klinikker
- Sensitivitet: Lab 450 kr gir +1,46 MNOK mot base, og 20 legeminutter gir +1,61 MNOK. 4 990 kr ved 85 % gir +6,37 MNOK.
- Pensjon for en lege med 1,35 MNOK (G = 136 549): 5 % + 10 % over 7,1 G gir 7,82 %, og STILLINGSANNONSER oppgir 7,8 %.
- Utstyr i LEVERANDORER: (3,82 + 0,55 + 0,65 + 0,35) × 1,1 = 5,91 MNOK eks. mva, som gir 7,4 MNOK inkl. mva.

---

## 4. Kryssjekk mellom dokumentene

| Tema | Fasit | Status etter retting |
|---|---|---|
| Priser: 4 490, 3 790 for medlem, 3 690 i grunnleggerpris (2 000 plasser, til 31.01.2028), pilot 2 490, Sammen 8 290, Bedrift 3 890/3 590/3 290, Forsikring 3 590, Hud 1 290 | BESLUTNINGER §3 | Likt i alle dokumentene, på nettsiden og i appen |
| Åpning 1.11.2027 (P50) og P90 feb. 2028 | BESLUTNINGER §7 | Likt overalt |
| Capex Oslo: 25,15 MNOK (16,5 + 7,4 + 1,25) pluss garanti | BESLUTNINGER §5 og §8 | Likt overalt |
| Seed: 75 MNOK besluttet. Modellen har 81 (T2 = 36) | BESLUTNINGER §9 og modellen | **Rettet.** Alle dokumentene sier nå «75 MNOK, ramme inntil 81 MNOK, modelltall med 81». Se åpent punkt 1 |
| Series A: €25m ≈ 270 MNOK i des. 2028. Series B: €60m ≈ 650 MNOK i mai 2030 | BESLUTNINGER §9 og modellen | Likt overalt |
| Klinikker: 7 faste og en pop-up-krets i 4 land | §8-tabellen og modellen | Dokumentene følger modellen. BESLUTNINGER er ikke konsistent internt (åpent punkt 2) |
| Målinger, omsetning og EBITDA 2027–2031 | Modellen | **Rettet.** Konsern-EBITDA 2027 var −22,0 i tre dokumenter |
| Laveste kasse: 9,3 MNOK (jan. 2027). Trangeste punkt: 12,4 MNOK og 3,1 måneder (nov. 2028) | Modellen | Likt overalt |
| FTE: 22,5 ved åpning, 31,9 / 69,1 / 121,9 / 147,7 ved årsslutt | Modellen | **Rettet** i FORRETNINGSPLAN kap. 12.2, der det sto at totalen var lik BESLUTNINGER |
| Lønn: 1,35 / 1,75 MNOK, 720 k, 520 k og 900 k | BESLUTNINGER §4 | Lønnsspennene i STILLINGSANNONSER omfatter budsjettpunktene |
| Neko | notat 01 §9, notat 10 §1 | **Rettet** i TEASER og PITCH (medlemstall og Miami) |

---

## 5. Avvik funnet og rettet

### 5.1 Tall som var forskjellige mellom dokumentene, og regnefeil

| # | Fil:linje | Før | Etter | Grunnlag |
|---|---|---|---|---|
| 1 | finans/README.md:39 | Konsern-EBITDA 2027 −22,0 | −21,9 | Modellen: −21,947. −22,0 kom fra å summere avrundede delsummer (−8,8 + −13,2) |
| 2 | pitch/PITCH.md:464 (slide 14) | −22,0 | −21,9 | Samme |
| 3 | pitch/TEASER.md:46 | −22,0 | −21,9 | Samme |
| 4 | finans/README.md:41 og pitch/PITCH.md:475 | Capex 2031 −27,2 | −27,3 | Modellen: −27,25. Rundes opp på samme måte som 2027 (−25,15 til −25,2) |
| 5 | pitch/INVESTOR-FAQ.md:200 (spørsmål 9) | 20 legeminutter gir +1,7 MNOK | +1,6 MNOK | Sensitivitet tabell 2: 4,3505 − 2,7378 = 1,61. Det samme tallet står i FORRETNINGSPLAN kap. 14.7 |
| 6 | pitch/PITCH.md:509 og 527 (slide 15) | Oslo 2 og garantier 5,1, sum 84,7 | 5,0, sum 84,6 | Restposten er 5,046 MNOK. Radene summerer nå til 84,6 |
| 7 | pitch/TEASER.md:64 | Pop-up, Oslo 2 og garantier 10,1, sum 84,7 | 10,0, sum 84,6 | 5,0 + 5,046 = 10,05 |
| 8 | FORRETNINGSPLAN.md:13, 1073, 1075, 1077 og 1149 | «Vi ber om 81 MNOK», mens decket sier 75 | «75 MNOK (45 + 30, BESLUTNINGER §9), anbefalt ramme inntil 81 MNOK, modelltall med 81» | BESLUTNINGER avgjør beslutningen. Modellen (runway ≥ 3 mnd.) begrunner rammen. Investoren ser nå samme beløp i alle dokumentene |
| 9 | drift/TIDSPLAN-2027.md:91 | Seed tranche 2 (30 MNOK) | 30 MNOK, ramme inntil 36 MNOK | Samme som punkt 8 |
| 10 | pitch/PITCH.md:16 | Åpent punkt om seed | Lagt til at FORRETNINGSPLAN, TEASER, FAQ og TIDSPLAN nå har samme linje | Sporbarhet |
| 11 | FORRETNINGSPLAN.md:738 | «22,5 FTE i år 1 … totalen er den samme» | 22,5 ved åpning og i jan.–feb. 2028. 31,9 ved utgangen av 2028 (pop-up 4,7 fra aug., Oslo 16,7 fra nov., HK 10,5) | Modellen, Månedlig |
| 12 | FORRETNINGSPLAN.md:739 | «År 3 … 69,1 FTE i 2029» | 69,1 ved utgangen av 2029 og 121,9 ved utgangen av 2030 (år 3 regnet fra 2028) | BESLUTNINGER §6 definerer år 1 som 2028 |
| 13 | FORRETNINGSPLAN.md:1211 | RFQ sendes 22.12.2026 | 18.12.2026 | drift/LEVERANDORER.md:11 (fre. 18.12.2026, uke 51) og FORRETNINGSPLAN kap. 16.1 (uke 51) |

### 5.2 Påstander uten kilde eller i strid med notatene

| # | Fil:linje | Før | Etter | Grunnlag |
|---|---|---|---|---|
| 14 | pitch/TEASER.md:14 | Neko «over 100 000 medlemmer» | 80 858 medlemmer per 30.06.2026 (selskapet oppgir selv over 100 000), med kilde | notat 01 §9: 100 000+ er markedsføringstall |
| 15 | pitch/PITCH.md:103 og 117 | «Neko har over 100 000 medlemmer» | «Neko oppgir selv …», og det offisielle tallet står i punktlisten | notat 01 §9 |
| 16 | pitch/PITCH.md:359 (slide 11) | Neko: 8 klinikker og New York | Miami (09.12.2026) er lagt til | notat 10 §1 og notat 12 |
| 17 | pitch/TEASER.md:49 | «Hovedkontoret bæres først av 3–4 modne klinikker» | I Base bærer klinikkene ikke HK innen 2031. Det trengs over 20 klinikker med 2,7 MNOK hver, eller 6–7 ved 4 990 kr | Modellen. FORRETNINGSPLAN kap. 14.7. INVESTOR-FAQ:329 hadde allerede flagget dette internt |
| 18 | pitch/PITCH.md:486 (taletekst, slide 14) | «hovedkontoret bæres først når vi har tre til fire modne klinikker» | Erstattet med modelltallene, som i punkt 17 | Samme |
| 19 | pitch/INVESTOR-FAQ.md:329 | Intern merknad | Lagt til at TEASER og PITCH er justert, og at BESLUTNINGER må oppdateres | Sporbarhet |

### 5.3 Regulatoriske formuleringer

| # | Fil:linje | Før | Etter | Grunnlag |
|---|---|---|---|---|
| 20 | nettside/index.html:799, 890, 925 og 1058 | «Helsetjenester er **fritatt** for merverdiavgift» | «**unntatt** fra» | Mval. § 3-2 (notat 02, notat 08). «Fritatt» betyr nullsats med fradragsrett, og det er feil. Unntaket er grunnen til at mva er en kostnad for oss |
| 21 | nettside/index.html:737, 765, 794, 824, 904, 919, 970, 1015, 1024, 1026, 1049 og 1052, med engelske motstykker på 1218–1533 | Fastlegebrev «bare med ditt samtykke» / «bare hvis du sier ja» | Fastlegebrev som standard. Kunden kan reservere seg (hpl. §§ 26 og 29) | notat 02: epikriseplikt etter hpl. § 26 (fra 1.7.2026), med mindre pasienten motsetter seg det (§ 29). Det samme står i drift/KLINISK-STYRING.md:226 og i appen |

### 5.4 Lanseringsmekanikk på nettsiden

| # | Fil:linje | Før | Etter | Grunnlag |
|---|---|---|---|---|
| 22 | nettside/index.html:1092 og 1103 (engelsk: 1573 og 1584) | «400 kr i kreditt til deg og den du inviterer», også før åpning | Prioritet før åpning. 400 kr på neste måling etter åpning, maks 5 per person | drift/LANSERINGSPLAN.md §3.2 og fase 6: «Belønningen er tidligere invitasjon, ikke penger eller rabatt» før åpning |
| 23 | nettside/index.html:1100, 1581 og 2439 | «Plass i køen» med et tilfeldig tall fra 1 200 til 8 600 | «Invitasjonsbølge (vi viser ingen køplass)» med tallet 1–3 | LANSERINGSPLAN §3.2: «Vi viser ingen køplass … Du får bare beskjed om hvilken bølge du er i» |

JavaScript-koden på nettsiden ble syntakskontrollert med Node etter hver endring (1/1 skript parses).

### 5.5 Kontroller uten funn

- **Oppdiktede navn, kundeuttalelser og kontrakter:** Ingen funnet. Personer står som plassholdere ([navn], [tidspunkt fastsettes]). FORRETNINGSPLAN og FAQ sier at ingen avtaler er inngått, og LOI-er beskrives som mål.
- **Legestilling 20–60 % på PITCH slide 13:** Ikke et avvik. Notat 06 bruker 20–60 % om målgruppen og 20–100 % om rammen.
- **Lønn, pensjon og G** i STILLINGSANNONSER og BEMANNING stemmer med BESLUTNINGER §4 og notat 06.
- **Utstyrsbudsjettet** i LEVERANDORER stemmer med BESLUTNINGER §5.
- **Kontantbehov til åpning:** 44,6 MNOK i modellen mot 43,6 MNOK i notat 08 §2.6. README viser begge tallene side om side.

---

## 6. Åpne punkter som gründer må avgjøre

Disse er ikke rettet, fordi de krever en endring i BESLUTNINGER.md eller et valg om produkt eller kapital.

1. **Seed 75 eller 81 MNOK.**
   - BESLUTNINGER §9 sier 75 (45 + 30).
   - Modellen og alle tall i dokumentene bruker 81 (T2 = 36), fordi kravet om ≥ 3 måneders runway før Series A ellers brytes. Med 75 er kassen 6,7 MNOK i nov. 2028, som er 1,7 måneder.
   - Gründer må enten oppdatere §9 til 81 eller godta 1,7 måneders buffer. Velger gründer 75, må modellen bygges på nytt med T2 = 30, og eiertabell, kontantkurve og multipler i alle dokumentene må oppdateres.
2. **Antall klinikker i BESLUTNINGER.** §0 sier «åtte i fem land», og teksten i §8 sier «8 faste i 4 land». Tabellen i §8 og modellen har 7 faste klinikker og en pop-up-krets.
3. **Variabel kostnad.** BESLUTNINGER oppgir 1 350 kr, men komponentene summerer til 1 349 kr, som er tallet modellen bruker. Effekten er uvesentlig.
4. **FTE i BESLUTNINGER §6.** «År 1 (2028) ca. 22,5» og «år 3 ca. 37» gjelder bare én klinikk. Modellen har 31,9 FTE ved utgangen av 2028 og 121,9 ved utgangen av 2030.
5. **Leasing og gjeld.** BESLUTNINGER har leasing 5,2 MNOK netto og venturelån ca. 90 MNOK. Modellen har leasing 13,2 MNOK og en ramme på 80 MNOK som ikke trekkes. Avviket er dokumentert i FORRETNINGSPLAN kap. 15.1.
6. **Portene nås ikke i Base.**
   - pop-up: 40,5 %
   - Series A: 55 % utnyttelse mot kravet på 65 %, og Oslo-EBITDA −0,88 MNOK
   - Series B: 1 av 3 klinikker

   Dokumentene sier dette åpent, men portene og planen må enten justeres mot hverandre eller begrunnes.
7. **Tilbakebetaling.** Modellen gir 110 måneder for Oslo, mot målet i BESLUTNINGER §8 om ≤ 36 måneder.
8. **«HK bæres av 3–4 modne klinikker»** (BESLUTNINGER, risikotabellen) stemmer ikke med modellen. Pitch-dokumentene er rettet, men BESLUTNINGER må oppdateres.
9. **Fastlegebrev.** BESLUTNINGER §2 sier «med samtykke», mens loven (hpl. §§ 26 og 29, notat 02) sier at brevet sendes som standard og at kunden kan reservere seg. Nettsiden er rettet etter loven. BESLUTNINGER §2 og formuleringene i app/APP-SPEC.md:34 og drift/KLINISK-STYRING.md:216 («med samtykke») bør presiseres. Juridisk grunnlag for deling i personvernerklæringen bør kontrolleres av personvernombud og jurist.
10. **Frist etter pasientjournalloven § 3-3 a.** KLINISK-STYRING bruker «straks», mens notat 02 bruker «5 virkedager». Dette er flagget i KLINISK-STYRING og må avklares av jurist.
11. **Ansettelsesdatoer.** BEMANNING har kundeservice i sep. 2027, utviklere 2 i feb. og 3 i mars, og designer i mars. Modellen har kundeservice i jul. 2027, 3 utviklere i feb. og designer i feb. Modellen er altså litt mer konservativ på kostnad. Gründer bør velge én plan.
12. **Appdemoen** viser medlemspris 3 790 kr i 2030, mens modellen indeksholder prisene med +3 % fra 2029. Demoen er illustrativ, men bør merkes eller indeksreguleres.
13. **Selskapsnavn.** Brandplattformen sier Krino Holding AS, mens BESLUTNINGER §1 sier Krino Group AS. Dette er også flagget i PITCH.
14. **Pop-up Stavanger** går inn i jan. 2029, selv om planen sier «2028 H2». Det bør presiseres i BESLUTNINGER §8 eller i modellen.
15. **Nettsidens ventelistekort** er en prototype med et eksempeltall. Selve bølgelogikken (depositum, verving, påmeldingsrekkefølge) er ikke implementert.
