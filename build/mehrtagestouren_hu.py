#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A tobbnapos turak magyar valtozatat epiti Hurghadabol."""
import re, json, sys, os, html
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mehrtagestouren_data import ROUTES, price_for, active_routes, HIDDEN
_WORT = {13: 'tizenhárom', 14: 'tizennégy'}[len(active_routes())]
from mehrtagestouren_data_hu import HU as EN, HUB
try:
    from mehrtagestouren_data_en import EN as EN_TXT
    EN_SLUGS = {k: v["slug"] for k, v in EN_TXT.items()}
except Exception:
    EN_SLUGS = {}
try:
    from mehrtagestouren_data_fr import FR as FR_TXT
    FR_SLUGS = {k: v["slug"] for k, v in FR_TXT.items()}
except Exception:
    FR_SLUGS = {}
try:
    from mehrtagestouren_data_pl import PL as PL_TXT
    PL_SLUGS = {k: v["slug"] for k, v in PL_TXT.items()}
except Exception:
    PL_SLUGS = {}
try:
    from mehrtagestouren_data_nl import NL as NL_TXT
    NL_SLUGS = {k: v["slug"] for k, v in NL_TXT.items()}
except Exception:
    NL_SLUGS = {}
try:
    from mehrtagestouren_data_sv import SV as SV_TXT
    SV_SLUGS = {k: v["slug"] for k, v in SV_TXT.items()}
except Exception:
    SV_SLUGS = {}
try:
    from mehrtagestouren_data_ro import RO as RO_TXT
    RO_SLUGS = {k: v["slug"] for k, v in RO_TXT.items()}
except Exception:
    RO_SLUGS = {}
from mehrtagestouren import SLUGS as DE_SLUGS, PIC

SKEL = open("hu/privat-kairo-ket-nap.html", encoding="utf-8").read()
BODY = SKEL[SKEL.find("<body>") + 6:]
CHROME_TOP = BODY[:BODY.find("<main")]
FOOTER = BODY[BODY.find("</main>"):]
STYLES = "\n".join(re.findall(r"<style>.*?</style>", SKEL, re.S))
if ".breadcrumbs" not in STYLES:
    STYLES += ("\n<style>.breadcrumbs{font-size:13px;color:#5a7a8c;padding:14px 0 0}"
               ".breadcrumbs ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}"
               ".breadcrumbs li+li::before{content:\"\\203A\";margin-right:6px;color:#9db4c2}"
               ".breadcrumbs a{color:inherit;text-decoration:none}</style>")
LD = re.findall(r'<script type="application/ld\+json">(.*?)</script>', SKEL, re.S)
ORG_LD = LD[1]

def card(h2):
    i = SKEL.find("<h2>" + h2)
    st = SKEL.rfind('<div class="card', 0, i)
    depth = 0
    for m in re.finditer(r"<div\b|</div>", SKEL[st:]):
        depth += 1 if m.group(0).startswith("<div") else -1
        if depth == 0:
            return SKEL[st:st + m.end()]
    raise SystemExit("card not found: " + h2)

CARD_BRING = card("Mit vigyen magával")
def card_opt(h2, fallback=""):
    if ("<h2>" + h2) not in SKEL:
        return fallback
    try:
        return card(h2)
    except SystemExit:
        return fallback

CARD_RULES = card_opt("Nálunk ez érvényes", """<div class="card"><h2>Nálunk ez érvényes</h2><ul class="clean"><li>A túra privát: a saját csoportja, saját jármű, más utas nélkül.</li><li>A hotelból való felvétel és a visszaszállítás az árban benne van.</li><li>Az idegenvezető nyelvét a foglalásnál visszaigazoljuk.</li><li>Amit biztosan nem tudunk, kérésre adjuk meg, visszaigazolással a foglalás előtt.</li><li>Fizetés a helyszínen, előleg nélkül; belföldi repülőjáratoknál a repülőjegyet előre kell fizetni.</li></ul></div>""")
CARD_TRANSFER = card_opt("Felvétel", "")
FORM = SKEL[SKEL.find("<!-- buchung:v3 -->"):SKEL.find('<div class="card')] if False else None
# Formular: vom Marker bis zur Karte "Groups and families"
_fi = SKEL.find("<h2>Foglalási kérés</h2>")
_fs = SKEL.rfind('<div class="card', 0, _fi)
_fn = SKEL.find('<div class="card', _fi)
FORM = SKEL[_fs:_fn]
FORM = FORM.replace("német nyelvű kíséret", "magyar nyelvű kíséret").replace("Német", "Magyar").replace("német", "magyar")

LINKS = ('<link rel="stylesheet" href="/brand.css?v=20261227-trust5">\n'
 '<link rel="icon" href="/favicon.ico" sizes="any">\n'
 '<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">\n'
 '<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">\n'
 '<link rel="manifest" href="/site.webmanifest">\n')

def eur(n):
    return f"{n:,.0f}".replace(",", ".")

def wa(txt):
    return "https://wa.me/201026134719?text=" + quote(f'Jó napot, érdekel a "{txt}".', safe="")

def render(rid):
    r = next(x for x in ROUTES if x["id"] == rid)
    e = EN[rid]
    slug = e["slug"]
    url = f"https://pyramidenreisen.eu/hu/{slug}.html"
    _all = [("de", DE_SLUGS.get(rid)), ("en", EN_SLUGS.get(rid)), ("fr", FR_SLUGS.get(rid)),
            ("sv", SV_SLUGS.get(rid)), ("nl", NL_SLUGS.get(rid)), ("pl", PL_SLUGS.get(rid)),
            ("ro", RO_SLUGS.get(rid)), ("hu", EN[rid]["slug"] if rid in EN else None)]
    _all_lang_links = "".join(f'<link rel="alternate" hreflang="{l}" href="https://pyramidenreisen.eu/{"" if l == "de" else l + "/"}{sl}.html">\n' for l, sl in _all if sl)
    de_url = f"https://pyramidenreisen.eu/{DE_SLUGS[rid]}.html"
    price = price_for(rid)
    mt = e['mt'].replace(f"{r['price']} €", f"{eur(price)} €")
    desc = e['desc'].replace(f"{r['price']} €", f"{eur(price)} €")
    hero = f"/images/{r['img']}"
    has_flight = any(x.lower().startswith("belföldi repülő") or x.lower().startswith("repülőjegy") for x in e["incl"])
    ro_link = f'<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/{RO_SLUGS[rid]}.html">\n' if rid in RO_SLUGS else ""
    en_link = f'<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/{EN_SLUGS[rid]}.html">\n' if rid in EN_SLUGS else ""
    fr_link = f'<link rel="alternate" hreflang="fr" href="https://pyramidenreisen.eu/fr/{FR_SLUGS[rid]}.html">\n' if rid in FR_SLUGS else ""
    sv_link = f'<link rel="alternate" hreflang="sv" href="https://pyramidenreisen.eu/sv/{SV_SLUGS[rid]}.html">\n' if rid in SV_SLUGS else ""
    nl_link = f'<link rel="alternate" hreflang="nl" href="https://pyramidenreisen.eu/nl/{NL_SLUGS[rid]}.html">\n' if rid in NL_SLUGS else ""
    head = f"""<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(mt)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
{_all_lang_links}<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(mt)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="article">
<meta property="og:image" content="https://pyramidenreisen.eu{hero}.webp">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="hu_HU">
{STYLES}
{''.join(LINKS)}
</head>"""
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else ""
    en_bar = f'<a href="/en/{EN_SLUGS[rid]}.html" hreflang="en" lang="en">EN</a>' if rid in EN_SLUGS else '<a href="/en/" hreflang="en" lang="en">EN</a>'
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else '<a href="/ro/" hreflang="ro" lang="ro">RO</a>'
    fr_bar = f'<a href="/fr/{FR_SLUGS[rid]}.html" hreflang="fr" lang="fr">FR</a>' if rid in FR_SLUGS else '<a href="/fr/" hreflang="fr" lang="fr">FR</a>'
    sv_bar = f'<a href="/sv/{SV_SLUGS[rid]}.html" hreflang="sv" lang="sv">SV</a>' if rid in SV_SLUGS else '<a href="/sv/" hreflang="sv" lang="sv">SV</a>'
    nl_bar = f'<a href="/nl/{NL_SLUGS[rid]}.html" hreflang="nl" lang="nl">NL</a>' if rid in NL_SLUGS else '<a href="/nl/" hreflang="nl" lang="nl">NL</a>'
    pl_bar = f'<a href="/pl/{PL_SLUGS[rid]}.html" hreflang="pl" lang="pl">PL</a>' if rid in PL_SLUGS else '<a href="/pl/" hreflang="pl" lang="pl">PL</a>'
    hu_link = f'<link rel="alternate" hreflang="hu" href="https://pyramidenreisen.eu/hu/{e["slug"]}.html">\n'
    langbar = ('<nav class="tr-langbar" aria-label="Nyelv"><div class="tr-langbar-in">'
               f'<a href="/{DE_SLUGS[rid]}.html" hreflang="de" lang="de">DE</a>'
               + en_bar + fr_bar
               + '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
               + nl_bar
               + pl_bar
               + f'<a href="/hu/{slug}.html" hreflang="hu" lang="hu" aria-current="true">HU</a>'
               + ro_bar + sv_bar + '</div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)
    facts = "".join(f'<div class="fact"><b>{html.escape(b)}</b>{html.escape(s)}</div>' for b, s in e["facts"])
    days = []
    for t, txt, st in e["days"]:
        li = "".join(f"<li>{html.escape(x)}</li>" for x in st)
        days.append(f"<h3>{html.escape(t)}</h3>\n<p>{html.escape(txt)}</p>\n<ul class=\"clean\">{li}</ul>")
    incl = "".join(f"<li>{html.escape(x)}</li>" for x in e["incl"])
    excl = "".join(f"<li>{html.escape(x)}</li>" for x in e["excl"])
    faq = "\n".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in e["faq"])
    intro = "".join(f"<p>{html.escape(p)}</p>" for p in e["intro"])
    form = FORM.replace('data-preis="270"', f'data-preis="{price}"')
    if has_flight:
        form = form.replace('<li>Fizetés a helyszínen, előleg nélkül</li>', '<li>Repülőjegy előre, a többi a helyszínen</li>')
    form = re.sub(r'data-tour="[^"]*"', f'data-tour="{html.escape(e["h1"])}"', form)
    form = form.replace('data-kind="135"', '')
    form = re.sub(r'<p class="br-kind">[^<]*</p>', '', form)
    form = re.sub(r'<p class="br-preis"><span class="br-ab">-tól</span><strong>\d+ €</strong>',
                  f'<p class="br-preis"><span class="br-ab">-tól</span><strong>{eur(price)} €</strong>', form)
    xs = []
    for x in r["xsell"]:
        o = next((y for y in ROUTES if y["id"] == x), None)
        if x in HIDDEN:
            continue
        if not o or o["id"] not in EN:
            continue
        xs.append(f'<a class="xsell-card" href="/hu/{EN[o["id"]]["slug"]}.html">' + PIC.format(i=o["img"], a=html.escape(EN[o["id"]]["hero_alt"])) +
                  f'<div class="xsell-b"><h3>{html.escape(EN[o["id"]]["h1"])}</h3><p class="xsell-price">-tól {eur(price_for(o["id"]))} € / fő · {o["ndays"]} nap</p></div></a>')
    xs.append(f'<a class="xsell-card" href="/hu/{HUB["slug"]}.html"><div class="xsell-b"><h3>Minden többnapos túra Hurghadából</h3><p class="xsell-price">{_WORT} túra 3 és 16 nap között</p></div></a>')
    zahlung = ("A belföldi repülőjáratoknál a repülőjegyet előre fizeti, a többit a helyszínen. Ingyenes lemondás a felvétel előtt 48 óráig, utána a <a href=\"/hu/lemondas.html\">lemondási feltételeink</a> szerinti skálán."
               if has_flight else
               "Fizetés a helyszínen, előleg nélkül. Ingyenes lemondás a felvétel előtt 48 óráig, utána a <a href=\"/hu/lemondas.html\">lemondási feltételeink</a> szerinti skálán.")
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/hu/">Főoldal</a></li><li><a href="/hu/{HUB['slug']}.html">Többnapos túrák</a></li><li aria-current="page">{html.escape(e['h1'].split(':')[0])}</li></ol></nav>
<h1>{html.escape(e['h1'])}</h1>
<div class="card hero">
<picture><source srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" sizes="(max-width: 700px) 340px, 480px" src="{hero}.webp" width="760" height="219" alt="{html.escape(e['hero_alt'])}" loading="lazy"></picture>
<p class="price-note"><b>Felvétel:</b> a hoteljéből Hurghadában, El Gounában, Makadi Bay-en, Sahl Hasheeshen, Soma Bayen és Safagában. Az árban benne, visszaszállítással.<br><b>Gyermekek:</b> ár kérésre, visszaigazolás a foglalás előtt.<br><b>Családok és csoportok:</b> csoportárat adunk, adja meg az utasok számát a kérésben.</p>
<div class="facts">{facts}</div>
<p class="price-link"><a href="#buchung">Ár kiszámítása</a></p>
<div class="cta-box"><p class="tr-trust-lead">Magyar nyelvű kíséret, fizetés a helyszínen, előleg nélkül.</p>
<a class="cta-wa" href="{wa(e['h1'])}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Kérdezzen kötelezettség nélkül</a>
</div>
</div>
{form}
<div class="card">
<h2>A túra egy pillantásra</h2>
{intro}
<p><b>Ár:</b> {eur(price)} €-tól főként. Az ár főként, kétágyas szobában értendő, és a dátumoktól valamint az utasok számától függ; a végleges ár a visszaigazolásban szerepel.</p>
</div>
<div class="card">
<h2>Így zajlik az utazás</h2>
{''.join(days)}
</div>
<div class="card">
<h2>Az árban benne</h2>
<ul class="clean">{incl}</ul>
<h3 style="margin-top:22px;">Nincs az árban</h3>
<ul>{excl}</ul>
</div>
<div class="card">
<h2>Ár</h2>
<p style="font-size:1.5rem;font-weight:700;color:#0b3a5a;margin:6px 0 10px">od {eur(price)} € za osobę</p>
<p>{r['ndays']} nap, {r['nights']} éjszaka. Az ár főként, kétágyas szobában értendő. Egyágyas szobákra, családokra és csoportokra kérésre adunk árat, visszaigazolással a foglalás előtt. A hotelból való felvétel az árban benne van, El Gounában, Makadi Bay-en, Sahl Hasheeshen, Soma Bayen és Safagában is.</p>
<p>{zahlung}</p>
</div>
<div class="card">
<h2>Jó tudni</h2>
<h3>Hotelek</h3>
<p>Hotelekben száll meg reggelivel, a Nilen pedig kétágyas kabinban teljes ellátással. Minden hotel kategóriáját és nevét kérésre adjuk meg; a visszaigazolásban szerepelnek a foglalás előtt.</p>
<h3>Repülőjáratok</h3>
<p>A belföldi repülőjáratok az árban vannak, ahol a program szerepelteti őket. Az Egyiptomba induló nemzetközi járatokat Ön foglalja; a megfelelő kapcsolatokat kérésre adjuk meg.</p>
<h3>Kíséret</h3>
<p>A túrát kairói, luxori és asszuáni partnereink bonyolítják. A nyelvet a foglalásnál visszaigazoljuk.</p>
<h3>Vízum és belépés</h3>
<p>Vízum kell Egyiptomba, online vagy érkezéskor. Az árban nincs benne.</p>
</div>
<div class="card">
<h2>Miért ez a túra</h2>
<p>{html.escape(e['why'])}</p>
</div>
<div class="card faq">
<h2>Gyakori kérdések</h2>
{faq}
</div>
{CARD_BRING}
{CARD_RULES}
<div class="card"><h2>További többnapos túrák</h2><div class="xsell-grid">{''.join(xs)}</div></div>
{CARD_TRANSFER}
"""
    tt = {"@context": "https://schema.org", "@type": "TouristTrip", "name": e["h1"], "description": e["desc"],
          "touristType": "Round trip",
          "provider": {"@type": "TravelAgency", "name": "Pyramiden Reisen EU", "url": "https://pyramidenreisen.eu/"},
          "offers": {"@type": "Offer", "price": str(price), "priceCurrency": "EUR", "url": url, "availability": "https://schema.org/InStock"},
          "itinerary": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t} for i, (t, _, _) in enumerate(e["days"])]}}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in e["faq"]]}
    lds = "\n".join('<script type="application/ld+json">\n' + json.dumps(x, ensure_ascii=False, indent=1) + "\n</script>" for x in (tt, json.loads(ORG_LD), faq_ld))
    return slug, head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1)

def hub():
    rows = []
    for r in sorted(active_routes(), key=lambda x: x["ndays"]):
        e = EN[r["id"]]
        rows.append(f'<a class="xsell-card" href="/hu/{e["slug"]}.html">' + PIC.format(i=r["img"], a=html.escape(e["hero_alt"])) +
                    f'<div class="xsell-b"><h3>{html.escape(e["h1"])}</h3><p class="xsell-price">-tól {eur(price_for(r["id"]))} € / fő · {r["ndays"]} nap</p></div></a>')
    url = f"https://pyramidenreisen.eu/hu/{HUB['slug']}.html"
    head = f"""<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{HUB['mt']}</title>
<meta name="description" content="{HUB['desc']}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="alternate" hreflang="de" href="https://pyramidenreisen.eu/mehrtagestouren-hurghada.html">
<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/multi-day-tours-hurghada.html">
<link rel="alternate" hreflang="fr" href="https://pyramidenreisen.eu/fr/circuits-plusieurs-jours-hurghada.html">
<link rel="alternate" hreflang="sv" href="https://pyramidenreisen.eu/sv/flerdagsturer-hurghada.html">
<link rel="alternate" hreflang="nl" href="https://pyramidenreisen.eu/nl/meerdaagse-routes-hurghada.html">
<link rel="alternate" hreflang="pl" href="https://pyramidenreisen.eu/pl/wycieczki-wielodniowe-hurghada.html">
<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/excursii-mai-multe-zile-hurghada.html">
<link rel="alternate" hreflang="hu" href="https://pyramidenreisen.eu/hu/tobbmapos-turak-hurghada.html">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{HUB['mt']}">
<meta property="og:description" content="{HUB['desc']}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="hu_HU">
{STYLES}
{''.join(LINKS)}
</head>"""
    langbar = ('<nav class="tr-langbar" aria-label="Nyelv"><div class="tr-langbar-in">'
               '<a href="/mehrtagestouren-hurghada.html" hreflang="de" lang="de">DE</a>'
               '<a href="/en/multi-day-tours-hurghada.html" hreflang="en" lang="en">EN</a>'
               '<a href="/fr/circuits-plusieurs-jours-hurghada.html" hreflang="fr" lang="fr">FR</a>'
               '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
               '<a href="/nl/meerdaagse-routes-hurghada.html" hreflang="nl" lang="nl">NL</a>'
               '<a href="/pl/wycieczki-wielodniowe-hurghada.html" hreflang="pl" lang="pl">PL</a>'
               f'<a href="/hu/{HUB["slug"]}.html" hreflang="hu" lang="hu" aria-current="true">HU</a>'
               '<a href="/ro/excursii-mai-multe-zile-hurghada.html" hreflang="ro" lang="ro">RO</a>'
               '<a href="/sv/flerdagsturer-hurghada.html" hreflang="sv" lang="sv">SV</a>'
               '</div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/hu/">Főoldal</a></li><li><a href="/hu/osszes-kirandulas.html">Túrák Hurghadából</a></li><li aria-current="page">Többnapos túrák</li></ol></nav>
<h1>{html.escape(HUB['h1'])}</h1>
<div class="card hero">
<p class="price-note"><b>Felvétel:</b> a hoteljéből Hurghadában, El Gounában, Makadi Bay-en, Sahl Hasheeshen, Soma Bayen és Safagában, az árban benne.</p>
<div class="facts"><div class="fact"><b>14 túra</b>3 és 16 nap között</div><div class="fact"><b>390 €-tól</b>főként</div><div class="fact"><b>Privát</b>a saját csoportja</div><div class="fact"><b>Előleg nélkül</b>fizetés a helyszínen</div></div>
<p class="price-note">Minden túra privát: csak a saját csoportja és saját járműve. A fizetés a helyszínen történik; belföldi repülőjáratoknál a repülőjegyet előre fizeti.</p>
<div class="cta-box"><p class="tr-trust-lead">Magyar nyelvű kíséret, fizetés a helyszínen, előleg nélkül.</p><a class="cta-wa" href="{wa('többnapos túrák Hurghadából')}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Kérdezzen kötelezettség nélkül</a></div>
</div>
<div class="card"><h2>Melyik túra hány napra?</h2><p>{html.escape(HUB['why'])}</p><p>Minden túra hossza és sorrendje módosítható. Adja meg a dátumot, az utasok számát és a hotelt a kérésben, és megkapja a programot és az árat a csoportjára.</p></div>
<div class="card"><h2>Mind a tizennégy túra</h2><div class="xsell-grid">{''.join(rows)}</div></div>
<div class="card"><h2>Ami minden túrára érvényes</h2><ul class="clean">
<li>Felvétel a hotelból és visszaszállítás, az árban benne</li>
<li>A saját csoportja, saját jármű, más utas nélkül</li>
<li>Magyar nyelvű idegenvezető, a nyelvet a foglalásnál visszaigazoljuk</li>
<li>Belépőjegyek a programban szereplő helyekre</li>
<li>Fizetés a helyszínen, előleg nélkül</li></ul></div>
<div class="card faq"><h2>Gyakori kérdések</h2>
<details><summary>Hány nap kell egy egyiptomi körúthoz?</summary><p>Hét-tíz nap Kairóhoz és a Nílushoz, tíz-tizenkettő Kairóhoz, a sivataghoz és a Nílushoz. Két hétbe Alexandriа és a Fajjúm is belefér.</p></details>
<details><summary>Benne vannak a belföldi repülőjáratok?</summary><p>Igen, ahol a program szerepelteti őket. Az Egyiptomba induló nemzetközi járatok nincsenek benne.</p></details>
<details><summary>Rövidíthető a túra?</summary><p>Igen. Minden kimaradó napot külön számolunk el; írja meg a kérésben, hogyan szeretné.</p></details></div>
{CARD_RULES}
{CARD_TRANSFER}
"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": HUB["h1"],
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"https://pyramidenreisen.eu/en/{EN[r['id']]['slug']}.html", "name": EN[r["id"]]["h1"]} for i, r in enumerate(sorted(active_routes(), key=lambda x: x["ndays"]))]}
    lds = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + "\n</script>"
    return HUB["slug"], fix_count(head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1), len(active_routes()))

def fix_count(page, n):
    w = {13: "tizenhárom", 14: "tizennégy"}[n]
    page = page.replace("Tizennégy", w.capitalize()).replace("tizennégy", w)
    return page.replace("14 túra", f"{n} túra")

if __name__ == "__main__":
    out = []
    for r in active_routes():
        slug, page = render(r["id"])
        open("hu/" + slug + ".html", "w", encoding="utf-8").write(page)
        out.append("hu/" + slug + ".html")
    slug, page = hub()
    open("hu/" + slug + ".html", "w", encoding="utf-8").write(page)
    out.append("hu/" + slug + ".html")
    print("\n".join(out))
