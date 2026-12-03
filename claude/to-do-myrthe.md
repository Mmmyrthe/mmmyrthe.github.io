# To-do voor Myrthe (geen code nodig)

## 1. Sites toestaan voor de zoektaken (5 min) — BELANGRIJK
Zonder dit kunnen de taken de nieuwe sites niet openen.
1. Open een Claude Code-sessie (claude.ai/code) met omgeving **"mmmyrthe.github.io (Househunting)"**.
2. Klik bovenin op de naam van de omgeving → **Edit** (bewerken).
3. Bij **Network access** → **Allowed domains**: voeg deze regels toe (één per regel). Laat het vinkje "Allow package managers" aan.
   - huispedia.nl
   - www.huispedia.nl
   - www.jaap.nl
   - www.huurwoningen.nl
   - www.marktplaats.nl
   - swa.frl
   - www.klikvoorwonen.nl
   - www.vesteda.com
   - www.wonenbreburg.nl
   - www.stekkies.com
4. Opslaan.

## 2. Gmail koppelen aan beide zoektaken (2 min)
1. Ga naar claude.ai/code → **Routines**.
2. Open "Huizenjacht Surhuisterveen e.o. … (v2, met repo)" → bewerken → **Connectors** → Gmail aanzetten → opslaan.
3. Doe hetzelfde voor "Huurhuis West-Brabant — scan ochtend en avond".

## 3. Zoekmeldingen per mail instellen (10 min)
Die mails zijn de beste bron; Funda en Pararius blokkeren automatische bezoekers.
- **Funda**: zoek huur in Breda, Etten-Leur, Roosendaal, Oudenbosch, Zevenbergen, tot € 1.200, 3+ slaapkamers → "Bewaar zoekopdracht" → dagelijkse mail.
- **Pararius**: dezelfde zoekopdracht → "Zoekopdracht opslaan / e-mailalert".
- **Huurwoningen.nl**: hetzelfde.

## 4. Inschrijven bij corporaties (15 min, kost een klein bedrag)
- **Klik voor Wonen** (klikvoorwonen.nl): inschrijven. Hier vind je de woningen van Alwel, WonenBreburg, Woonkwartier en meer. Je inschrijfduur telt vanaf de dag van inschrijving, dus hoe eerder hoe beter. Reageren gaat binnen een paar dagen, dus kijk de meldingen elke dag.
- **SWA** (swa.frl, Friesland): alleen als sociale huur in Surhuisterveen ook interessant is.
- Vraag alvast je **inkomensverklaring** op bij de Belastingdienst (Mijn Belastingdienst → inkomensverklaring); corporaties vragen hierom.

## 5. Eigen adres myrthe.fereale.nl (optioneel, 15 min)
Nu staat de Brabant-site op **https://fryslan.fereale.nl/brabant/**. Voor een eigen adres:
1. GitHub → **New repository** → naam bv. `myrthe-brabant` → Public → Create.
2. Laat het mij weten; ik zet de site erin en regel de instellingen.
3. Bij je domeinbeheerder van fereale.nl (waarschijnlijk TransIP): DNS → nieuw record: **CNAME**, naam `myrthe`, waarde `mmmyrthe.github.io.` → opslaan.

## 6. Controleren
- Morgenochtend (± 08:55) komt de melding van Friesland, en om ± 07:45 en 19:45 die van Brabant.
- Staat er "niet toegestaan" of "geblokkeerd" in de melding? Dan is stap 1 nog niet gedaan, of blokkeert die site robots. Stuur het mij door.

## Veiligheid bij Marktplaats en particulieren
Betaal nooit borg of huur voordat je de woning zelf hebt bekeken en een contract hebt gezien. Wantrouw verhuurders die "in het buitenland" zitten of alleen via WhatsApp contact willen.
