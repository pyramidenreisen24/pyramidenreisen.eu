#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bouwt de Nederlandse versie van de meerdaagse routes vanuit Hurghada.
Skeleton: nl/prive-cairo-twee-dagen.html (same chrome, form and footer
as the other English trip pages). Numbers come from mehrtagestouren_data.py,
texts from mehrtagestouren_data_en.py."""
import re, json, sys, os, html
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mehrtagestouren_data import ROUTES, price_for, active_routes, HIDDEN
try:
    from mehrtagestouren_data_nl import NL as NL_TXT
    NL_SLUGS = {k: v["slug"] for k, v in NL_TXT.items()}
except Exception:
    NL_SLUGS = {}
try:
    from mehrtagestouren_data_pl import PL as PL_TXT
    PL_SLUGS = {k: v["slug"] for k, v in PL_TXT.items()}
except Exception:
    PL_SLUGS = {}
try:
    from mehrtagestouren_data_hu import HU as HU_TXT
    HU_SLUGS = {k: v["slug"] for k, v in HU_TXT.items()}
except Exception:
    HU_SLUGS = {}
_WORT = {13: 'dertien', 14: 'veertien'}[len(active_routes())]
from mehrtagestouren_data_nl import NL as EN, HUB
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

SKEL = open("nl/prive-cairo-twee-dagen.html", encoding="utf-8").read()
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

CARD_BRING = card("Meenemen")
def card_opt(h2, fallback=""):
    if ("<h2>" + h2) not in SKEL:
        return fallback
    try:
        return card(h2)
    except SystemExit:
        return fallback

CARD_RULES = card_opt("Wat bij ons geldt", """<div class="card"><h2>Wat bij ons geldt</h2><ul class="clean"><li>De route is privé: je eigen groep, eigen vervoer, geen andere reizigers.</li><li>Ophalen bij het hotel en de terugtransfer zijn inbegrepen in de prijs.</li><li>De taal van de gids wordt bevestigd bij de boeking.</li><li>Wat niet met zekerheid bekend is, geven we op aanvraag, met bevestiging vóór de boeking.</li><li>Betaling ter plaatse, geen aanbetaling; bij routes met binnenlandse vluchten wordt het vliegticket vooraf betaald.</li></ul></div>""")
CARD_TRANSFER = card_opt("Ophalen", "")
FORM = SKEL[SKEL.find("<!-- buchung:v3 -->"):SKEL.find('<div class="card')] if False else None
# Formular: vom Marker bis zur Karte "Groups and families"
_fi = SKEL.find("<h2>Boekingsaanvraag</h2>")
_fs = SKEL.rfind('<div class="card', 0, _fi)
_fn = SKEL.find('<div class="card', _fi)
FORM = SKEL[_fs:_fn]
FORM = FORM.replace("Duitstalige begeleiding", "Nederlandstalige begeleiding").replace("Duitstalige ondersteuning", "Nederlandstalige ondersteuning").replace("Duitstalig", "Nederlandstalig")

LINKS = ('<link rel="stylesheet" href="/brand.css?v=20261227-trust5">\n'
 '<link rel="icon" href="/favicon.ico" sizes="any">\n'
 '<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">\n'
 '<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">\n'
 '<link rel="manifest" href="/site.webmanifest">\n')

def eur(n):
    return f"{n:,.0f}".replace(",", ".")

def wa(txt):
    return "https://wa.me/201026134719?text=" + quote(f'Hallo, ik ben geïnteresseerd in "{txt}".', safe="")

def render(rid):
    r = next(x for x in ROUTES if x["id"] == rid)
    e = EN[rid]
    slug = e["slug"]
    url = f"https://pyramidenreisen.eu/nl/{slug}.html"
    _de = DE_SLUGS.get(rid)
    _all = [("de", _de), ("en", EN_SLUGS.get(rid)), ("fr", FR_SLUGS.get(rid)),
            ("sv", SV_SLUGS.get(rid)), ("nl", NL_SLUGS.get(rid)), ("pl", PL_SLUGS.get(rid)),
            ("ro", RO_SLUGS.get(rid)), ("hu", HU_SLUGS.get(rid))]
    _all_lang_links = "".join(f'<link rel="alternate" hreflang="{l}" href="https://pyramidenreisen.eu/{"" if l == "de" else l + "/"}{sl}.html">\n' for l, sl in _all if sl)
    de_url = f"https://pyramidenreisen.eu/{DE_SLUGS[rid]}.html"
    price = price_for(rid)
    mt = e['mt'].replace(f"{r['price']} €", f"{eur(price)} €")
    desc = e['desc'].replace(f"{r['price']} €", f"{eur(price)} €")
    hero = f"/images/{r['img']}"
    has_flight = any(x.lower().startswith("binnenlandse vlucht") or x.lower().startswith("vliegticket") for x in e["incl"])
    ro_link = f'<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/{RO_SLUGS[rid]}.html">\n' if rid in RO_SLUGS else ""
    en_link = f'<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/{EN_SLUGS[rid]}.html">\n' if rid in EN_SLUGS else ""
    fr_link = f'<link rel="alternate" hreflang="fr" href="https://pyramidenreisen.eu/fr/{FR_SLUGS[rid]}.html">\n' if rid in FR_SLUGS else ""
    sv_link = f'<link rel="alternate" hreflang="sv" href="https://pyramidenreisen.eu/sv/{SV_SLUGS[rid]}.html">\n' if rid in SV_SLUGS else ""
    head = f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(mt)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
{_all_lang_links}



<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(mt)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="article">
<meta property="og:image" content="https://pyramidenreisen.eu{hero}.webp">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="nl_NL">
{STYLES}
{''.join(LINKS)}
</head>"""
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else ""
    en_bar = f'<a href="/en/{EN_SLUGS[rid]}.html" hreflang="en" lang="en">EN</a>' if rid in EN_SLUGS else '<a href="/en/" hreflang="en" lang="en">EN</a>'
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else '<a href="/ro/" hreflang="ro" lang="ro">RO</a>'
    fr_bar = f'<a href="/fr/{FR_SLUGS[rid]}.html" hreflang="fr" lang="fr">FR</a>' if rid in FR_SLUGS else '<a href="/fr/" hreflang="fr" lang="fr">FR</a>'
    sv_bar = f'<a href="/sv/{SV_SLUGS[rid]}.html" hreflang="sv" lang="sv">SV</a>' if rid in SV_SLUGS else '<a href="/sv/" hreflang="sv" lang="sv">SV</a>'
    langbar = ('<nav class="tr-langbar" aria-label="Taal"><div class="tr-langbar-in">'
               f'<a href="/{DE_SLUGS[rid]}.html" hreflang="de" lang="de">DE</a>'
               + en_bar + fr_bar
               + '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
               + f'<a href="/nl/{slug}.html" hreflang="nl" lang="nl" aria-current="true">NL</a>'
               + '<a href="/pl/" hreflang="pl" lang="pl">PL</a>'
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
        form = form.replace('<li>Betaling ter plaatse, geen aanbetaling</li>', '<li>Vliegticket vooraf, de rest ter plaatse</li>')
    form = re.sub(r'data-tour="[^"]*"', f'data-tour="{html.escape(e["h1"])}"', form)
    form = form.replace('data-kind="135"', '')
    form = re.sub(r'<p class="br-kind">[^<]*</p>', '', form)
    form = re.sub(r'<p class="br-preis"><span class="br-ab">vanaf</span><strong>\d+ €</strong>',
                  f'<p class="br-preis"><span class="br-ab">vanaf</span><strong>{eur(price)} €</strong>', form)
    xs = []
    for x in r["xsell"]:
        o = next((y for y in ROUTES if y["id"] == x), None)
        if x in HIDDEN:
            continue
        if not o or o["id"] not in EN:
            continue
        xs.append(f'<a class="xsell-card" href="/nl/{EN[o["id"]]["slug"]}.html">' + PIC.format(i=o["img"], a=html.escape(EN[o["id"]]["hero_alt"])) +
                  f'<div class="xsell-b"><h3>{html.escape(EN[o["id"]]["h1"])}</h3><p class="xsell-price">vanaf {eur(price_for(o["id"]))} € per persoon · {o["ndays"]} dagen</p></div></a>')
    xs.append(f'<a class="xsell-card" href="/nl/{HUB["slug"]}.html"><div class="xsell-b"><h3>Alle meerdaagse routes vanuit Hurghada</h3><p class="xsell-price">{_WORT} routes van 3 tot 16 dagen</p></div></a>')
    zahlung = ("Voor de binnenlandse vluchten betaal je het vliegticket vooraf, de rest ter plaatse. Gratis annuleren tot 48 uur voor het ophalen, daarna volgens de schaal in onze <a href=\"/nl/annulering.html\">annuleringsvoorwaarden</a>."
               if has_flight else
               "Betaling ter plaatse, geen aanbetaling. Gratis annuleren tot 48 uur voor het ophalen, daarna volgens de schaal in onze <a href=\"/nl/annulering.html\">annuleringsvoorwaarden</a>.")
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/nl/">Home</a></li><li><a href="/nl/{HUB['slug']}.html">Meerdaagse routes</a></li><li aria-current="page">{html.escape(e['h1'].split(':')[0])}</li></ol></nav>
<h1>{html.escape(e['h1'])}</h1>
<div class="card hero">
<picture><source srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" sizes="(max-width: 700px) 340px, 480px" src="{hero}.webp" width="760" height="219" alt="{html.escape(e['hero_alt'])}" loading="lazy"></picture>
<p class="price-note"><b>Ophalen:</b> bij je hotel in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay en Safaga. Inbegrepen in de prijs, met terugtransfer.<br><b>Kinderen:</b> prijs op aanvraag, bevestiging vóór de boeking.<br><b>Families en groepen:</b> we geven een groepspprijs, geef het aantal reizigers door bij de aanvraag.</p>
<div class="facts">{facts}</div>
<p class="price-link"><a href="#buchung">Bereken de prijs</a></p>
<div class="cta-box"><p class="tr-trust-lead">Nederlandstalige begeleiding, betaling ter plaatse, geen aanbetaling.</p>
<a class="cta-wa" href="{wa(e['h1'])}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Vraag vrijblijvend aan</a>
</div>
</div>
{form}
<div class="card">
<h2>De route in het kort</h2>
{intro}
<p><b>Prijs:</b> vanaf {eur(price)} € per persoon. De prijs geldt per persoon in een tweepersoonskamer en hangt af van data en aantal reizigers; de definitieve prijs staat in de bevestiging.</p>
</div>
<div class="card">
<h2>Zo verloopt de reis</h2>
{''.join(days)}
</div>
<div class="card">
<h2>Inbegrepen in de prijs</h2>
<ul class="clean">{incl}</ul>
<h3 style="margin-top:22px;">Niet inbegrepen in de prijs</h3>
<ul>{excl}</ul>
</div>
<div class="card">
<h2>Prijs</h2>
<p style="font-size:1.5rem;font-weight:700;color:#0b3a5a;margin:6px 0 10px">vanaf {eur(price)} € per persoon</p>
<p>{r['ndays']} dagen, {r['nights']} nachten. De prijs geldt per persoon in een tweepersoonskamer. Voor eenpersoonskamers, families en groepen geven we een prijs op aanvraag, met bevestiging vóór de boeking. Ophalen bij het hotel is inbegrepen, ook in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay en Safaga.</p>
<p>{zahlung}</p>
</div>
<div class="card">
<h2>Goed om te weten</h2>
<h3>Hotels</h3>
<p>Je verblijft in hotels met ontbijt en in een tweepersoonshut met vol pension op de Nijl. Categorie en naam van elk hotel geven we op aanvraag; ze staan in de bevestiging vóór de boeking.</p>
<h3>Vluchten</h3>
<p>Binnenlandse vluchten zijn inbegrepen waar ze in het programma staan. Internationale vluchten naar Egypte boek je zelf; passende verbindingen geven we op aanvraag.</p>
<h3>Begeleiding</h3>
<p>De reis wordt uitgevoerd door onze partners in Caïro, Luxor en Aswan. De taal wordt bevestigd bij de boeking.</p>
<h3>Visum en inreis</h3>
<p>Je hebt een visum voor Egypte nodig, online of bij aankomst. Het is niet inbegrepen in de prijs.</p>
</div>
<div class="card">
<h2>Waarom deze route</h2>
<p>{html.escape(e['why'])}</p>
</div>
<div class="card faq">
<h2>Veelgestelde vragen</h2>
{faq}
</div>
{CARD_BRING}
{CARD_RULES}
<div class="card"><h2>Meer meerdaagse routes</h2><div class="xsell-grid">{''.join(xs)}</div></div>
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
        rows.append(f'<a class="xsell-card" href="/nl/{e["slug"]}.html">' + PIC.format(i=r["img"], a=html.escape(e["hero_alt"])) +
                    f'<div class="xsell-b"><h3>{html.escape(e["h1"])}</h3><p class="xsell-price">vanaf {eur(price_for(r["id"]))} € per persoon · {r["ndays"]} dagen</p></div></a>')
    url = f"https://pyramidenreisen.eu/nl/{HUB['slug']}.html"
    head = f"""<!DOCTYPE html>
<html lang="nl">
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
<meta property="og:locale" content="nl_NL">
{STYLES}
{''.join(LINKS)}
</head>"""
    langbar = ('<nav class="tr-langbar" aria-label="Taal"><div class="tr-langbar-in">'
               '<a href="/mehrtagestouren-hurghada.html" hreflang="de" lang="de">DE</a>'
               '<a href="/en/multi-day-tours-hurghada.html" hreflang="en" lang="en">EN</a>'
               '<a href="/fr/circuits-plusieurs-jours-hurghada.html" hreflang="fr" lang="fr">FR</a>'
               '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
               f'<a href="/nl/{HUB["slug"]}.html" hreflang="nl" lang="nl" aria-current="true">NL</a>'
               '<a href="/pl/" hreflang="pl" lang="pl">PL</a>'
               '<a href="/ro/excursii-mai-multe-zile-hurghada.html" hreflang="ro" lang="ro">RO</a>'
               '<a href="/sv/flerdagsturer-hurghada.html" hreflang="sv" lang="sv">SV</a>'
               '</div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/nl/">Home</a></li><li><a href="/nl/excursies-hurghada-keuze.html">Excursies vanuit Hurghada</a></li><li aria-current="page">Meerdaagse routes</li></ol></nav>
<h1>{html.escape(HUB['h1'])}</h1>
<div class="card hero">
<p class="price-note"><b>Ophalen:</b> bij je hotel in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay en Safaga, inbegrepen in de prijs.</p>
<div class="facts"><div class="fact"><b>14 routes</b>3 tot 16 dagen</div><div class="fact"><b>vanaf 390 €</b>per persoon</div><div class="fact"><b>Privé</b>je eigen groep</div><div class="fact"><b>Geen aanbetaling</b>betaling ter plaatse</div></div>
<p class="price-note">Elke route is privé: alleen je eigen groep en eigen vervoer. Betaling ter plaatse; bij routes met binnenlandse vluchten betaal je het vliegticket vooraf.</p>
<div class="cta-box"><p class="tr-trust-lead">Nederlandstalige begeleiding, betaling ter plaatse, geen aanbetaling.</p><a class="cta-wa" href="{wa('meerdaagse routes vanuit Hurghada')}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Vraag vrijblijvend aan</a></div>
</div>
<div class="card"><h2>Welke route past bij hoeveel dagen?</h2><p>{html.escape(HUB['why'])}</p><p>Elke route kan in lengte en volgorde worden aangepast. Ge datum, aantal reizigers en hotel door bij de aanvraag, dan krijg je het programma en de prijs voor je groep.</p></div>
<div class="card"><h2>Alle veertien routes</h2><div class="xsell-grid">{''.join(rows)}</div></div>
<div class="card"><h2>Wat voor alle routes geldt</h2><ul class="clean">
<li>Ophalen bij het hotel en terugtransfer, inbegrepen in de prijs</li>
<li>Je eigen groep, eigen vervoer, geen andere reizigers</li>
<li>Nederlandstalige gids, de taal wordt bevestigd bij de boeking</li>
<li>Entreekaartjes voor de plaatsen in het programma</li>
<li>Betaling ter plaatse, geen aanbetaling</li></ul></div>
<div class="card faq"><h2>Veelgestelde vragen</h2>
<details><summary>Hoeveel dagen heb je nodig voor een rondreis in Egypte?</summary><p>Zeven tot tien dagen voor Caïro en de Nijl, tien tot twaalf voor Caïro, de woestijn en de Nijl. Twee weken bieden ook ruimte voor Alexandrië en Fayoum.</p></details>
<details><summary>Zijn de binnenlandse vluchten inbegrepen?</summary><p>Ja, waar ze in het programma staan. Internationale vluchten naar Egypte zijn niet inbegrepen.</p></details>
<details><summary>Kan ik een route inkorten?</summary><p>Ja. Elke dag minder wordt apart berekend; geef bij de aanvraag aan hoe je het wilt.</p></details></div>
{CARD_RULES}
{CARD_TRANSFER}
"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": HUB["h1"],
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"https://pyramidenreisen.eu/en/{EN[r['id']]['slug']}.html", "name": EN[r["id"]]["h1"]} for i, r in enumerate(sorted(active_routes(), key=lambda x: x["ndays"]))]}
    lds = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + "\n</script>"
    return HUB["slug"], fix_count(head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1), len(active_routes()))

def fix_count(page, n):
    w = {13: "dertien", 14: "veertien"}[n]
    page = page.replace("Veertien", w.capitalize()).replace("veertien", w)
    return page.replace("14 routes", f"{n} routes")

if __name__ == "__main__":
    out = []
    for r in active_routes():
        slug, page = render(r["id"])
        open("nl/" + slug + ".html", "w", encoding="utf-8").write(page)
        out.append("nl/" + slug + ".html")
    slug, page = hub()
    open("nl/" + slug + ".html", "w", encoding="utf-8").write(page)
    out.append("nl/" + slug + ".html")
    print("\n".join(out))
