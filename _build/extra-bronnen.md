# Extra bronnen voor de Friesland-scan (toegevoegd door Myrthe, 07-12-2026)

Lees dit bestand bij elke scan en neem deze bronnen mee in STAP 5, met dezelfde regels als altijd
(zoekgebied Surhuisterveen + 5 km, koop € 280.000 t/m € 435.000, woonhuis, minimaal 3 slaapkamers, tuin;
huur: minimaal 3 slaapkamers, tuin). Woningen buiten het zoekgebied negeren. Zet de naam van de makelaar in "bronnen".
Hetzelfde adres dat ook op Funda staat = één woning met meerdere bronnen. Status "verkocht", "verkocht o.v.",
"onder bod", "verhuurd" = niet opnemen (of "voorbehoud": true zoals bij Funda gebruikelijk).
Een woning die alleen bij de makelaar staat en nog niet op Funda: meld hem in de samenvatting met "🆕 nog niet op Funda".

## Lokale makelaars (eigen site)
- De Flexibele Makelaar (Surhuisterveen): staat als eigen stap in claude/scan-instructies.md (stap 5).
  Lees NIET /woningaanbod/{plaats} (laadt dynamisch, leeg via WebFetch) maar de lijst-URL
  https://www.flexibele-makelaar.nl/partials/listing?type=woningaanbod&city={plaats} (getest 18-12-2026, werkt via WebFetch).
  Detailpagina's: https://www.flexibele-makelaar.nl/woningaanbod/{straat-nr-plaats}.
- Van der Velde & Hoen (Surhuisterveen): https://www.vandervelde-hoen.nl/aanbod/surhuisterveen (volgende pagina's ?page=2, 3, …)
  Ook https://www.vandervelde-hoen.nl/aanbod/surhuizum. Koop en huur staan door elkaar; let op de status.
- Dijkstra Makelaardij (Zuidhorn/Grootegast; voor Opende en Doezum): https://www.dijkstramakelaardij.nl/aanbod/
- Makelaardij Friesland (Burgum/Drachten): https://www.makelaardijfriesland.nl/wonen/ en huur https://www.makelaardijfriesland.nl/wonen/huur/
- Moniek Bremer Makelaardij (Buitenpost): https://www.moniekbremermakelaardij.nl/aanbod/woningaanbod/koop/
- Scherjon + Van der Veen (Hurdegaryp): https://www.scherjonvanderveen.nl/aanbod/woningaanbod/koop/
- Van der Schaaf & Schievink (Kollum): https://www.vanderschaafschievink.nl/woningaanbod/koop
- Makelaardij Reinette (Marum/Opende): https://www.makelaardijreinette.nl/woningaanbod/koop
  Deze site toont een robotcontrole ("Just a moment", 403): dan overslaan en noteren, niet omzeilen.

De laatste vier hebben zelden iets in het zoekgebied: alleen de overzichtspagina bekijken, geen detailpagina's van woningen buiten het gebied.

## Toegevoegd 17-12-2026 (onderzoek regio)
- Makelaardij van der Wier (Opende): https://www.makelaardijvanderwier.nl/woningaanbod/koop en /woningaanbod/huur
  Kantoor in Opende zelf; klein aanbod, vaak Drachten. Alleen het overzicht bekijken.
- Noorderlicht Makelaars (Drachten, veel verkopen in de regio): https://www.noorderlichtmakelaars.nl/woning-aanbod/
  Let op: "Opeinde" is een ander dorp (bij Drachten), niet Opende. Alleen woningen in het zoekgebied.
- Niet scanbaar vanuit de cloud (robots.txt onbereikbaar), wel zelf inschrijven: Varwijk & Sibma (Ureterp), Makelaarswerk Drachten, Jacqueline Nome Makelaars (Buitenpost),
  De Vries & De Vlieger (Surhuisterveen). Hun aanbod komt via Funda-mail en Huispedia toch binnen.
- Mijn Makelaar Mink (Drachten, verkocht Vierhuisterweg 24): sinds 27-12-2026 een vaste bron met eigen stap in
  claude/scan-instructies.md (stap 5).
