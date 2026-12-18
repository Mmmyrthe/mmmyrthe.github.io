# Scan-instructies Friesland (dagelijkse taak)

Werk zelfstandig; stel geen vragen. De URL's hieronder zijn vooraf goedgekeurd. Open geen andere URL's, behalve de detailpagina van een woning die nieuw blijkt.

## Zoekgebied
- KOOP: Surhuisterveen + 5 km: Surhuisterveen, Opende, Harkema, Surhuizum, Augustinusga, Boelenslaan, Drogeham, Doezum (plus wat de VBO-zoekopdracht "Surhuisterveen + 5 km" toont). Verder weg (Drachten, Nuis, Buitenpost) negeren.
- HUUR: Surhuisterveen + 10 km. Naast de plaatsen hierboven ook: Buitenpost, Kootstertille, Twijzel, Gerkesklooster, Stroobos, Kollumerzwaag, Zwaagwesteinde (De Westereen), Rottevalle, Kornhorn, Lutjegast, Grootegast, Niekerk, Sebaldeburen en Marum (alleen als het adres binnen ±10 km ligt). Drachten, Leeuwarden, Groningen, Roden, Zuidhorn e.d. NIET.
- Noteer per woning het veld "plaats".

## Criteria (03-12-2026)
- Koop: woonhuis (geen appartement), € 280.000 t/m € 435.000, minimaal 3 slaapkamers, met tuin.
- Huur: geen prijsgrens, minimaal 3 slaapkamers, met tuin.
- Rangorde regelt _build/render.py: Surhuisterveen +10 en bovenaan; _build/streets.json +5; _build/streets_avoid.json (o.a. Taeke Schuilengalaan) −10; zolderslaapkamer alleen vermelden. Favorieten bovenaan: "pin": true en elke woning in een straat uit _build/streets_favoriet.json (o.a. Vierhuisterweg). Nieuwe woning in favoriete straat: "⭐ favoriete straat" in de samenvatting, met het advies uit claude/tactiek.md (op of boven vraagprijs bieden). Deze bestanden en pins niet aanpassen.
- Slaapkamers = kamers − 1 (Funda-mail, Pararius, Huurwoningen.nl noemen kamers incl. woonkamer), tenzij de detailpagina het exacte aantal geeft.
- AANGEBODEN SINDS (Myrthe 11-12): leg per woning vast sinds wanneer hij wordt aangeboden in het veld aangeboden_sinds (YYYY-MM-DD), uit Funda "Aangeboden sinds" (omrekenen vanaf VANDAAG) of de publicatiedatum bij Pararius, Huurwoningen.nl of de makelaar. Eenmaal ingevuld behouden; onbekend = "". Ook voor bestaande woningen proberen zolang de detailpagina bereikbaar is. Vermeld het in de samenvatting.
- Tuin onbekend is geen reden om weg te laten; alleen vaststaand "geen tuin / alleen balkon" valt af.

## Stappen
1. DATUM/TIJD: `TZ=Europe/Amsterdam date +%F` → VANDAAG; `TZ=Europe/Amsterdam date +"%d-%m-%Y %H:%M"` → TIJDSTIP.
2. TACTIEK: claude/tactiek.md en de sectie id="tactiek" in _build/template.html niet aanpassen (alleen lezen).
2b. REPO: werk in Mmmyrthe/mmmyrthe.github.io op branch main. Verwijder/hernoem NOOIT: CNAME, .nojekyll, .gitignore, _build/*, assets/*, firebase/*, brabant/* (andere site, niet aanraken), claude/scan-instructies.md. _build/render.py en _build/template.html niet vervangen. Raak myrthe-brabant niet aan.
3. LOGBOEK: lees claude/gevonden-woningen.md, _build/listings.json en _build/state.json.
4. FUNDA-MAIL (hoofdbron): als Gmail beschikbaar is, zoek `from:notificaties@service.funda.nl newer_than:2d` en lees elke mail volledig (get_thread, FULL_CONTENT). Per woning: adres, postcode/plaats, prijs, woonoppervlak, kamers, funda-link (id = laatste getal), foto (cloud.funda.nl/tiara-media-afbeelding vlak vóór het adres; "width=360,height=240" → "width=1080,height=720"). Alleen het zoekgebied; Brabant-huur negeren. Geen Gmail: noteren en doorgaan.
5. ZOEKPAGINA'S (aanvullend; mogen falen):
   - Funda koop: https://www.funda.nl/zoeken/koop?selected_area=%5B%22surhuisterveen%22%2C%22opende%22%2C%22harkema%22%2C%22surhuizum%22%2C%22augustinusga%22%2C%22boelenslaan%22%2C%22drogeham%22%2C%22doezum%22%5D&price=%22280000-435000%22&object_type=%5B%22house%22%5D&sort=%22date_down%22
   - Funda huur: https://www.funda.nl/zoeken/huur?selected_area=%5B%22surhuisterveen%22%2C%22opende%22%2C%22harkema%22%2C%22surhuizum%22%2C%22augustinusga%22%2C%22boelenslaan%22%2C%22drogeham%22%2C%22doezum%22%5D&sort=%22date_down%22
   - Pararius huur — ELKE RUN, ALLEEN via WebFetch (curl krijgt een Cloudflare-check; gefilterde URL's zoals /straal-10/ of /3-slaapkamers zijn verboden door robots.txt en leveren nooit iets op). Plaatspagina's zonder filters: https://www.pararius.nl/huurwoningen/surhuisterveen, /buitenpost, /harkema, /opende (volgende pagina's /page-2, …). Zonder eigen aanbod toont Pararius de wijde omgeving (Leeuwarden, Groningen). Zelf filteren: alleen huurzoekgebied, minimaal 4 kamers, geen kamers/studio's, geen "Verhuurd onder voorbehoud". Daarna de detailpagina (WebFetch) voor slaapkamers, tuin en status.
   - Huurwoningen.nl huur — ELKE RUN, ALLEEN via WebFetch, geen ?radius=: https://www.huurwoningen.nl/in/surhuisterveen/, /in/buitenpost/, /in/harkema/ (?page=2, …; toont ook "in de buurt van"). Zelf filteren als bij Pararius; woningruil en antikraak overslaan.
   - 123Wonen huur: https://www.123wonen.nl/huurwoningen/in/surhuisterveen, /opende, /harkema
   - VBO koop: https://aanbod.vastgoednederland.nl/koopwoningen/surhuisterveen?q=Surhuisterveen&straal=5000&koopprijs_van=280000&koopprijs_tot=435000 en https://aanbod.vastgoednederland.nl/koopwoningen/opende en /harkema (redirect naar www.vastgoednederland.nl eenmaal volgen)
   - Huislijn koop: https://www.huislijn.nl/koopwoning/nederland/friesland/surhuisterveen, https://www.huislijn.nl/koopwoning/nederland/groningen/opende, https://www.huislijn.nl/koopwoning/nederland/friesland/harkema
   - Huispedia koop: https://huispedia.nl/surhuisterveen (anders https://www.huispedia.nl/surhuisterveen)
   - Jaap.nl koop: https://www.jaap.nl/koophuizen/friesland/achtkarspelen/surhuisterveen
   - Marktplaats: https://www.marktplaats.nl/q/huis+surhuisterveen/ en https://www.marktplaats.nl/q/huurwoning+surhuisterveen/ (alleen echte woningen in het gebied).
   - SWA (sociale huur): https://swa.frl — reageertermijn in tuin_note ("reageren t/m ...; inschrijving bij SWA nodig").
   - Makelaardij van der Wier (Opende) koop: https://www.makelaardijvanderwier.nl/woningaanbod/koop
   - Noorderlicht Makelaars: https://www.noorderlichtmakelaars.nl/woning-aanbod/ (Opeinde ≠ Opende)
   - De Flexibele Makelaar (koop + huur) — ELKE RUN via WebFetch op de verborgen lijst-URL (de gewone /woningaanbod/-pagina laadt dynamisch en is via WebFetch leeg): https://www.flexibele-makelaar.nl/partials/listing?type=woningaanbod&city=PLAATS met PLAATS = surhuisterveen, opende, harkema, drogeham, augustinusga, doezum, surhuizum, boelenslaan; voor huur ook kootstertille, grootegast, gerkesklooster, buitenpost, twijzel, kollumerzwaag. Geen prijsfilter in de URL meegeven (dan vallen huurwoningen weg); zelf filteren op de criteria. Max. 15 per pagina; bij precies 15 ook &page=2. Lege pagina = geen aanbod in die plaats (geen fout). Status staat op de kaart: "Verkocht", "Verkocht O.V.", "Onder bod" → afwijzen of bij bestaande woning bijwerken; "k.k./v.o.n." = koop, "per maand" = huur; "X kamers, waarvan Y slaapkamers" geeft sk direct. Detail = de link op de kaart (/woningaanbod/{straat-nr-plaats}); foto = og:image van de detailpagina. Bron: "De Flexibele Makelaar".
   - Lokale makelaars: alle pagina's en regels uit _build/extra-bronnen.md. Alleen bij makelaar en nog niet op Funda: "🆕 nog niet op Funda".
   - Bron onbereikbaar (no rule allows host, captcha, 403, robots, "Just a moment", 0 resultaten): één keer opnieuw (ook via WebFetch), dan overslaan en noteren. Robotcontrole nooit omzeilen. Lege bron ≠ woningen verdwenen.
6. VERGELIJKEN: nieuw = id niet in state.json/listings.json en niet afgewezen. Verdwenen alleen als een werkende bron hem niet meer toont; bij twijfel laten staan. Zelfde adres via meerdere bronnen = één woning.
7. DETAILLEREN: voor nieuwe woningen de detailpagina: slaapkamers, perceel, bouwjaar, energielabel, tuin, zolderslaapkamer, foto (og:image). Lukt dat niet: toch plaatsen met de gegevens die er zijn (tuin_note "tuin nog niet gecontroleerd") en in het logboek onder "Nog aan te vullen".
8. LISTINGS (_build/listings.json): velden type ("koop"/"huur"), plaats, adres, prijs, woon, perceel, sk, label, bouwjaar, url, tuin_m2, tuin_note, zolder, voorbehoud, foto, bronnen (lijst, bv. ["Funda (mail)", "Pararius"]), aangeboden_sinds, pin (alleen behouden). Handmatige waarden van Myrthe behouden; bestaande bronnen behouden als een bron vandaag geblokkeerd was. Afgewezen: in state.json {"firstSeen": VANDAAG, "rejected": "reden"}.
9. RENDEREN: `python3 _build/render.py VANDAAG "TIJDSTIP"`.
10. LOGBOEK: claude/gevonden-woningen.md bijwerken (regel bovenaan voor deze run + tabel). Haal de oude waarschuwing "PUSH-PROBLEEM HOUDT AAN" en het herstelprotocol weg zodra een push gelukt is.
11. PUSHEN: `git add -A && git commit -m "Scan-update VANDAAG TIJDSTIP" && git pull --rebase origin main && git push origin main`. Mislukt de push: niet herhalen, foutmelding letterlijk melden en alle gegevens van nieuwe/gewijzigde woningen in de samenvatting zetten.
12. SAMENVATTING aan Myrthe: bij nieuwe woningen "🏡 X nieuwe woning(en):" + per woning één regel (koop/huur · adres, plaats · prijs · slaapkamers · tuin · bron · link) + "Volledig overzicht: https://fryslan.fereale.nl". Anders: "Gecontroleerd op [TIJDSTIP] — geen nieuwe woningen; N koop en M huur actueel op https://fryslan.fereale.nl". Vermeld kort: Funda-mail gelezen ja/nee, geblokkeerde bronnen, "Nog aan te vullen", push gelukt ja/nee. Gestart via de knop "Aanbod verversen": kort houden.
