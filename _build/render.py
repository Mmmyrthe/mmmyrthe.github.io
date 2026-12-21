# -*- coding: utf-8 -*-
"""
Bouwt ../index.html uit _build/listings.json en _build/template.html.
Houdt _build/state.json bij (welke woning-id's eerder gezien zijn) voor 'nieuw'-detectie.
Gebruik:  python3 _build/render.py 2026-07-21
Argument = scandatum (YYYY-MM-DD). Zonder argument wordt de datum uit state niet gewijzigd.

Sinds 2026-08-17: ondersteunt koop ÉN huur. Elk object in listings.json heeft
een veld "type": "koop" (default) of "huur". Voor huur: prijs = kale huur per
maand, perceel mag ontbreken, tuin is verplicht (scan filtert) maar kent geen
minimumgrootte.

Optioneel veld "aangeboden_sinds" (YYYY-MM-DD): sinds wanneer de aanbieder de woning
aanbiedt (Funda/makelaar "aangeboden sinds"/publicatiedatum). Leeg = onbekend; dan toont
de site de datum waarop de scan hem voor het eerst vond (firstSeen), anders gelabeld.

Optioneel veld "geboden" (sinds 18-12-2026, op verzoek Myrthe): {"bod": 425000,
"status": "lopend" | "afgewezen" | "verloren" | "gewonnen", "notitie": "..."}. Zo'n woning staat
NIET in de gewone lijst maar als klein kaartje in de strook "Geboden" bovenaan.
"""
import json, statistics, sys, os, html

# Criteria (per 03-12-2026): koop 280k-435k, huur zonder prijsgrens, min. 3 slaapkamers
MIN_KOOP = 280000
MAX_KOOP = 435000
MIN_SK = 3
HOOFDDORP = "surhuisterveen"   # woningen hier: +10 score en altijd bovenaan

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCAN_DATE = sys.argv[1] if len(sys.argv) > 1 else "onbekend"
# argv[2] = weergavetekst voor 'laatst bijgewerkt', bv. "21-07-2026 08:03". Anders afgeleid van datum.
def _nl_date(d):
    try:
        y, m, day = d.split("-"); return "%s-%s-%s" % (day, m, y)
    except Exception:
        return d
UPDATED = sys.argv[2] if len(sys.argv) > 2 else _nl_date(SCAN_DATE)

def rd(p, default):
    try:
        return json.load(open(os.path.join(HERE, p)))
    except FileNotFoundError:
        return default

listings = rd("listings.json", [])
# Myrthe 21-12-2026: nooit woningen in Drogeham tonen (ook niet als een bron ze onder Harkema/Surhuisterveen zet)
EXCLUDE_PLAATS = {"drogeham"}
listings = [l for l in listings if str(l.get("plaats", "")).strip().lower() not in EXCLUDE_PLAATS
            and "drogeham" not in str(l.get("adres", "")).lower()]
state = rd("state.json", {})   # { woning_id: {"firstSeen": "YYYY-MM-DD"} }
streets = [s.lower() for s in rd("streets.json", [])]  # voorkeursstraten (optioneel)
avoid = [s.lower() for s in rd("streets_avoid.json", [])]  # minder fijne straten (-10)
fav = [s.lower() for s in rd("streets_favoriet.json", [])]  # favoriete straten: altijd favoriet (binnen criteria)

def fid(url): return url.rstrip("/").split("/")[-1]

def esc(v):
    """HTML-escaping van tekstvelden uit gescrapete bronnen — voorkomt dat een
    adres/tuin-tekst met opmaak ooit als HTML in de kaartjes belandt (XSS)."""
    return html.escape(str(v), quote=True) if v is not None else v

def label_pts(l):
    if not l: return 4   # onbekend = neutraal
    if l.startswith("A"): return 8
    return {"B":6,"C":4,"D":2,"E":1}.get(l, 0)

def score_koop(w):
    s = 40
    tuin = w.get("tuin_m2")
    t = tuin if tuin is not None else (max(0, w["perceel"] - 130) if w.get("perceel") else 100)  # onbekend = neutraal
    s += 20 if t>=300 else 16 if t>=200 else 12 if t>=150 else 8 if t>=100 else 4
    s += round((MAX_KOOP - w["prijs"]) / 100000 * 12)
    sk = w["sk"]; s += 0 if sk<=3 else 5 if sk==4 else 8
    woon = w["woon"]; s += 10 if woon>=140 else 8 if woon>=120 else 4 if woon>=100 else 2
    s += label_pts(w.get("label"))
    return min(100, s)

def score_huur(w):
    s = 40
    tuin = w.get("tuin_m2")
    t = tuin if tuin is not None else 50   # tuin aanwezig (eis) maar niet gemeten
    s += 16 if t>=200 else 12 if t>=100 else 8 if t>=50 else 4
    s += max(0, round((1500 - w["prijs"]) / 1500 * 12))   # alleen score, geen eis   # goedkoper = beter binnen budget
    sk = w["sk"]; s += 0 if sk<=3 else 5 if sk==4 else 8
    woon = w["woon"]; s += 10 if woon>=140 else 8 if woon>=120 else 4 if woon>=100 else 2
    s += label_pts(w.get("label"))
    return min(100, s)

REQ_KOOP = ("url", "adres", "prijs", "woon", "sk")
REQ_HUUR = ("url", "adres", "prijs", "woon", "sk")
items = []
geboden = []
seen_ids = set()
new_ids = []
skipped = []
for w in listings:
    typ = (w.get("type") or "koop").lower()
    required = REQ_HUUR if typ == "huur" else REQ_KOOP
    missing = [k for k in required if w.get(k) in (None, "")]
    if missing:
        skipped.append((w.get("adres") or w.get("url") or "?", missing))
        continue
    if w.get("geboden"):
        geboden.append(w)
        continue
    buiten = (w["sk"] < MIN_SK or
              (typ == "koop" and not (MIN_KOOP <= w["prijs"] <= MAX_KOOP)))
    if buiten:
        skipped.append((w.get("adres") or "?", ["buiten criteria"]))
        continue
    i = fid(w["url"])
    if i in seen_ids:            # zelfde woning via 2 bronnen — 1x tonen
        continue
    seen_ids.add(i)
    first = state.get(i, {}).get("firstSeen")
    is_new = first is None
    if is_new:
        first = SCAN_DATE
        new_ids.append(i)
    tuin = w.get("tuin_m2")
    voorkeur = any(s in w["adres"].lower() for s in streets)
    minder = any(s in w["adres"].lower() for s in avoid)
    hoofd = (w.get("plaats") or "").lower() == HOOFDDORP
    base = score_huur(w) if typ == "huur" else score_koop(w)
    base += (10 if hoofd else 0) - (10 if minder else 0)
    items.append({
        "id": i, "type": typ, "adres": esc(w["adres"]), "plaats": esc(w.get("plaats") or "Surhuisterveen"),
        "prijs": w["prijs"], "woon": w["woon"], "perceel": w.get("perceel") or 0, "sk": w["sk"],
        "label": esc(w.get("label")) or "–", "url": esc(w["url"]),
        "score": max(0, min(100, base + (5 if voorkeur else 0))), "voorkeur": voorkeur, "minder": minder,
        "hoofd": hoofd, "pin": bool(w.get("pin")) or any(s in w["adres"].lower() for s in fav),
        "tuin": esc(w.get("tuin_note","")),
        "tuinTwijfel": False,
        "zolder": bool(w.get("zolder")), "voorbehoud": bool(w.get("voorbehoud")),
        "bouwjaar": esc(w.get("bouwjaar","")), "foto": esc(w.get("foto","")),
        "dist": 0, "rand": False,
        "bronnen": [esc(b) for b in (w.get("bronnen") or [])],
        "firstSeen": first, "status": "nieuw" if is_new else "actueel",
        "aangeboden": esc((w.get("aangeboden_sinds") or "")[:10]),
    })

items.sort(key=lambda x: (not x["pin"], not x["hoofd"], -x["score"]))

# state bijwerken — bewaar ook ids die niet (meer) in listings staan maar wel
# een 'rejected'-notitie hebben, zodat afgewezen woningen niet opnieuw
# gedetailleerd worden bij een volgende scan
newstate = {}
for i, entry in state.items():
    if entry.get("rejected"):
        newstate[i] = entry
for it in items:
    newstate[it["id"]] = {"firstSeen": it["firstSeen"]}
for w in geboden:
    gi = fid(w["url"])
    newstate[gi] = {"firstSeen": state.get(gi, {}).get("firstSeen") or SCAN_DATE}

def euro(v):
    return "€ " + format(int(v), ",").replace(",", ".") if isinstance(v, (int, float)) else ""

STATUS_TXT = {"lopend": ("Bod loopt", "g-lopend"), "verloren": ("Niet gekregen", "g-verloren"),
              "afgewezen": ("Bod afgewezen", "g-verloren"),
              "gewonnen": ("Gekregen!", "g-gewonnen")}
def geboden_html(lst):
    if not lst:
        return ""
    volg = {"gewonnen": 0, "lopend": 1, "afgewezen": 2, "verloren": 3}
    lst = sorted(lst, key=lambda w: volg.get((w["geboden"].get("status") or "").lower(), 3))
    out = []
    for w in lst:
        g = w["geboden"]
        st = (g.get("status") or "").lower()
        txt, cls = STATUS_TXT.get(st, (esc(g.get("status") or "Geboden"), "g-lopend"))
        if w.get("voorbehoud") and st != "gewonnen":
            txt = "Verkocht o.v."; cls = "g-verloren"
        foto = ('<img src="%s" loading="lazy" alt="" referrerpolicy="no-referrer" onerror="this.remove()">' % esc(w["foto"])) if w.get("foto") else ""
        bod = euro(g.get("bod"))
        out.append(
            '<a class="gb %s" href="%s" target="_blank" rel="noopener">%s<div class="gb-t">'
            '<b>%s</b><span>%s · vraag %s</span>'
            '<span class="gb-st">%s%s</span>%s</div></a>' % (
                cls, esc(w["url"]), foto, esc(w["adres"]), esc(w.get("plaats") or ""),
                euro(w.get("prijs")), txt, (" · ons bod " + bod) if bod else "",
                ('<span class="gb-n">%s</span>' % esc(g["notitie"])) if g.get("notitie") else ""))
    return ('<section class="geboden" aria-label="Huizen waarop geboden is"><h2 class="sectie">Geboden</h2>'
            '<div class="gb-rij">%s</div></section>' % "".join(out))
json.dump(newstate, open(os.path.join(HERE, "state.json"), "w"), ensure_ascii=False, indent=1)

# index.html renderen
koop = [x for x in items if x["type"] == "koop"]
huur = [x for x in items if x["type"] == "huur"]
n = len(items)
med = int(statistics.median([x["prijs"] for x in koop])) if koop else 0
tmpl = open(os.path.join(HERE, "template.html")).read()
# "</" escapen zodat adres-/tuinteksten nooit de <script>-tag kunnen breken
data_js = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
# kleine tokens EERST vervangen, __DATA__ als laatste — zo kan woningtekst
# (adres/tuin) nooit per ongeluk een placeholder-token corrumperen
html_out = (tmpl.replace("__GEBODEN__", geboden_html(geboden))
                .replace("__NKOOP__", str(len(koop)))
                .replace("__NHUUR__", str(len(huur)))
                .replace("__N__", str(n))
                .replace("__UPDATED__", UPDATED)
                .replace("__MED__", format(med, ",").replace(",", "."))
                .replace("__DATA__", data_js))
# 'nieuw'-tegel via echte firstSeen: template markeert status=='nieuw'
open(os.path.join(ROOT, "index.html"), "w").write(html_out)

summary = "%d nieuwe woning(en)" % len(new_ids) if new_ids else "geen nieuwe woningen"
summary += ", %d in strook Geboden" % len(geboden)
print("Gerenderd: %d woningen (%d koop, %d huur), %s, mediaan koop € %s" % (
    n, len(koop), len(huur), summary, format(med, ",").replace(",", ".")))
for adres, missing in skipped:
    print("  OVERGESLAGEN (ontbrekende velden %s): %s" % (", ".join(missing), adres))
for it in items:
    if it["id"] in new_ids:
        eenheid = "/mnd" if it["type"] == "huur" else ""
        print("  NIEUW (%s): %s · € %s%s · %d slk · score %d · %s" % (
            it["type"], it["adres"], format(it["prijs"], ",").replace(",", "."), eenheid,
            it["sk"], it["score"], it["url"]))
