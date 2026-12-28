#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the English version of the multi-day routes from Hurghada.
Skeleton: en/aswan-and-abu-simbel-from-hurghada.html (same chrome, form and footer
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
    from mehrtagestouren_data_en import EN as EN_TXT
    EN_SLUGS = {k: v["slug"] for k, v in EN_TXT.items()}
except Exception:
    EN_SLUGS = {}
try:
    from mehrtagestouren_data_hu import HU as HU_TXT
    HU_SLUGS = {k: v["slug"] for k, v in HU_TXT.items()}
except Exception:
    HU_SLUGS = {}
_WORT = {13: 'thirteen', 14: 'fourteen'}[len(active_routes())]
from mehrtagestouren_data_en import EN, HUB
try:
    from mehrtagestouren_data_ro import RO as RO_TXT
    RO_SLUGS = {k: v["slug"] for k, v in RO_TXT.items()}
except Exception:
    RO_SLUGS = {}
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
from mehrtagestouren import SLUGS as DE_SLUGS, PIC

SKEL = open("en/aswan-and-abu-simbel-from-hurghada.html", encoding="utf-8").read()
BODY = SKEL[SKEL.find("<body>") + 6:]
CHROME_TOP = BODY[:BODY.find("<main")]
FOOTER = BODY[BODY.find("</main>"):]
STYLES = "\n".join(re.findall(r"<style>.*?</style>", SKEL, re.S))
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

CARD_BRING = card("What to bring")
CARD_RULES = card("What applies with us")
CARD_TRANSFER = card("Transfer by pickup area")
FORM = SKEL[SKEL.find("<!-- buchung:v3 -->"):SKEL.find('<div class="card')] if False else None
# Formular: vom Marker bis zur Karte "Groups and families"
FORM = SKEL[SKEL.find("<!-- buchung:v3 -->"):SKEL.find("<h2>Groups and families</h2>")]
FORM = FORM[:FORM.rfind('<div class="card')]

LINKS = ('<link rel="stylesheet" href="/brand.css?v=20261227-trust5">\n'
 '<link rel="icon" href="/favicon.ico" sizes="any">\n'
 '<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">\n'
 '<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">\n'
 '<link rel="manifest" href="/site.webmanifest">\n')

def eur(n):
    return f"{n:,.0f}".replace(",", ".")

def wa(txt):
    return "https://wa.me/201026134719?text=" + quote(f'Hello, I am interested in "{txt}".', safe="")

def render(rid):
    r = next(x for x in ROUTES if x["id"] == rid)
    e = EN[rid]
    slug = e["slug"]
    url = f"https://pyramidenreisen.eu/en/{slug}.html"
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
    has_flight = any(x.lower().startswith("domestic flight") for x in e["incl"])
    ro_link = f'<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/{RO_SLUGS[rid]}.html">\n' if rid in RO_SLUGS else ""
    fr_link = f'<link rel="alternate" hreflang="fr" href="https://pyramidenreisen.eu/fr/{FR_SLUGS[rid]}.html">\n' if rid in FR_SLUGS else ""
    sv_link = f'<link rel="alternate" hreflang="sv" href="https://pyramidenreisen.eu/sv/{SV_SLUGS[rid]}.html">\n' if rid in SV_SLUGS else ""
    head = f"""<!DOCTYPE html>
<html lang="en">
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
<meta property="og:locale" content="en_GB">
{STYLES}
{''.join(LINKS)}
</head>"""
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else ""
    langbar = ('<nav class="tr-langbar" aria-label="Language"><div class="tr-langbar-in">'
               f'<a href="/{DE_SLUGS[rid]}.html" hreflang="de" lang="de">DE</a>'
               f'<a href="/en/{slug}.html" hreflang="en" lang="en" aria-current="true">EN</a>{ro_bar}'
               '</div></nav>')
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
        form = form.replace('<li>Payment on site, no prepayment</li>', '<li>Flight ticket in advance, the rest on site</li>')
    form = re.sub(r'data-tour="[^"]*"', f'data-tour="{html.escape(e["h1"])}"', form)
    form = form.replace('data-kind="135"', '')
    form = re.sub(r'<p class="br-kind">[^<]*</p>', '', form)
    form = re.sub(r'<p class="br-preis"><span class="br-ab">from</span><strong>\d+ €</strong>',
                  f'<p class="br-preis"><span class="br-ab">from</span><strong>{eur(price)} €</strong>', form)
    xs = []
    for x in r["xsell"]:
        o = next((y for y in ROUTES if y["id"] == x), None)
        if x in HIDDEN:
            continue
        if not o or o["id"] not in EN:
            continue
        xs.append(f'<a class="xsell-card" href="/en/{EN[o["id"]]["slug"]}.html">' + PIC.format(i=o["img"], a=html.escape(EN[o["id"]]["hero_alt"])) +
                  f'<div class="xsell-b"><h3>{html.escape(EN[o["id"]]["h1"])}</h3><p class="xsell-price">from {eur(price_for(o["id"]))} € per person · {o["ndays"]} days</p></div></a>')
    xs.append(f'<a class="xsell-card" href="/en/{HUB["slug"]}.html"><div class="xsell-b"><h3>All multi-day routes from Hurghada</h3><p class="xsell-price">{_WORT} routes from 3 to 16 days</p></div></a>')
    zahlung = ("For the domestic flights you pay the flight ticket in advance, the rest on site. Free cancellation up to 48 hours before pickup, after that according to the scale in our <a href=\"/en/cancellation.html\">cancellation policy</a>."
               if has_flight else
               "Payment is on site, no prepayment. Free cancellation up to 48 hours before pickup, after that according to the scale in our <a href=\"/en/cancellation.html\">cancellation policy</a>.")
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/en/">Home</a></li><li><a href="/en/{HUB['slug']}.html">Multi-day tours</a></li><li aria-current="page">{html.escape(e['h1'].split(':')[0])}</li></ol></nav>
<h1>{html.escape(e['h1'])}</h1>
<div class="card hero">
<picture><source srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" sizes="(max-width: 700px) 340px, 480px" src="{hero}.webp" width="760" height="219" alt="{html.escape(e['hero_alt'])}" loading="lazy"></picture>
<p class="price-note"><b>Pickup:</b> at your hotel in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay and Safaga. Included in the price, with return transfer.<br><b>Children:</b> price on request, confirmation before booking.<br><b>Families and groups:</b> we quote a group price, tell us the number of travellers with the request.</p>
<div class="facts">{facts}</div>
<p class="price-link"><a href="#buchung">Calculate the price</a></p>
<div class="cta-box"><p class="tr-trust-lead">English-speaking support, payment on site, no prepayment.</p>
<a class="cta-wa" href="{wa(e['h1'])}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Ask without obligation</a>
</div>
</div>
{form}
<div class="card">
<h2>The route at a glance</h2>
{intro}
<p><b>Price:</b> from {eur(price)} € per person. The price is per person in a double room and depends on dates and the number of travellers; the final price comes with the confirmation.</p>
</div>
<div class="card">
<h2>How the trip runs</h2>
{''.join(days)}
</div>
<div class="card">
<h2>Included in the price</h2>
<ul class="clean">{incl}</ul>
<h3 style="margin-top:22px;">Not included in the price</h3>
<ul>{excl}</ul>
</div>
<div class="card">
<h2>Price</h2>
<p style="font-size:1.5rem;font-weight:700;color:#0b3a5a;margin:6px 0 10px">from {eur(price)} € per person</p>
<p>{r['ndays']} days, {r['nights']} nights. The price is per person in a double room. For single rooms, families and groups we quote on request, with confirmation before booking. Hotel pickup is included, also in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay and Safaga.</p>
<p>{zahlung}</p>
</div>
<div class="card">
<h2>Good to know</h2>
<h3>Hotels</h3>
<p>You stay in hotels with breakfast, and in a double cabin with full board on the Nile. We name category and name of each hotel on request; they come with the confirmation before booking.</p>
<h3>Flights</h3>
<p>Domestic flights are included where the itinerary lists them. International flights to Egypt you book yourself; we name suitable connections on request.</p>
<h3>Guiding</h3>
<p>The trip is run by our partners in Cairo, Luxor and Aswan. We confirm the language with the booking.</p>
<h3>Visa and entry</h3>
<p>You need a visa for Egypt, online or on arrival. It is not included in the price.</p>
</div>
<div class="card">
<h2>Why this route</h2>
<p>{html.escape(e['why'])}</p>
</div>
<div class="card faq">
<h2>Frequently asked questions</h2>
{faq}
</div>
{CARD_BRING}
{CARD_RULES}
<div class="card"><h2>More multi-day routes</h2><div class="xsell-grid">{''.join(xs)}</div></div>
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
        rows.append(f'<a class="xsell-card" href="/en/{e["slug"]}.html">' + PIC.format(i=r["img"], a=html.escape(e["hero_alt"])) +
                    f'<div class="xsell-b"><h3>{html.escape(e["h1"])}</h3><p class="xsell-price">from {eur(price_for(r["id"]))} € per person · {r["ndays"]} days</p></div></a>')
    url = f"https://pyramidenreisen.eu/en/{HUB['slug']}.html"
    head = f"""<!DOCTYPE html>
<html lang="en">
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
<meta property="og:locale" content="en_GB">
{STYLES}
{''.join(LINKS)}
</head>"""
    langbar = ('<nav class="tr-langbar" aria-label="Language"><div class="tr-langbar-in">'
               '<a href="/mehrtagestouren-hurghada.html" hreflang="de" lang="de">DE</a>'
               f'<a href="/en/{HUB["slug"]}.html" hreflang="en" lang="en" aria-current="true">EN</a>'
               '<a href="/ro/excursii-mai-multe-zile-hurghada.html" hreflang="ro" lang="ro">RO</a></div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/en/">Home</a></li><li><a href="/en/tours-hurghada.html">Tours from Hurghada</a></li><li aria-current="page">Multi-day tours</li></ol></nav>
<h1>{html.escape(HUB['h1'])}</h1>
<div class="card hero">
<p class="price-note"><b>Pickup:</b> at your hotel in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay and Safaga, included in the price.</p>
<div class="facts"><div class="fact"><b>14 routes</b>3 to 16 days</div><div class="fact"><b>from 390 €</b>per person</div><div class="fact"><b>Private</b>your own group</div><div class="fact"><b>No prepayment</b>payment on site</div></div>
<p class="price-note">Every route is private, so only your group and your own vehicle. Payment is on site; on routes with domestic flights you pay the flight ticket in advance.</p>
<div class="cta-box"><p class="tr-trust-lead">English-speaking support, payment on site, no prepayment.</p><a class="cta-wa" href="{wa('multi-day tours from Hurghada')}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Ask without obligation</a></div>
</div>
<div class="card"><h2>Which route suits how many days?</h2><p>{html.escape(HUB['why'])}</p><p>Every route can be adjusted in length and order. Tell us dates, number of travellers and hotel with the request, and you get the itinerary and the price for your group.</p></div>
<div class="card"><h2>All fourteen routes</h2><div class="xsell-grid">{''.join(rows)}</div></div>
<div class="card"><h2>What every route has in common</h2><ul class="clean">
<li>Hotel pickup and return transfer, included in the price</li>
<li>Your own group, your own vehicle, no other travellers</li>
<li>English-speaking guide, language confirmed with the booking</li>
<li>Entry tickets for the sights named in the itinerary</li>
<li>Payment on site, no prepayment</li></ul></div>
<div class="card faq"><h2>Frequently asked questions</h2>
<details><summary>How long should an Egypt round trip be?</summary><p>Seven to ten days for Cairo and the Nile, ten to twelve for Cairo, the desert and the Nile. Two weeks allow Alexandria and the Fayoum as well.</p></details>
<details><summary>Are the domestic flights included?</summary><p>Yes, where the itinerary lists them. International flights to Egypt are not included.</p></details>
<details><summary>Can I shorten a route?</summary><p>Yes. Each day less is charged separately, tell us with the request how you want it.</p></details></div>
{CARD_RULES}
{CARD_TRANSFER}
"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": HUB["h1"],
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"https://pyramidenreisen.eu/en/{EN[r['id']]['slug']}.html", "name": EN[r["id"]]["h1"]} for i, r in enumerate(sorted(active_routes(), key=lambda x: x["ndays"]))]}
    lds = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + "\n</script>"
    return HUB["slug"], fix_count(head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1), len(active_routes()))

def fix_count(page, n):
    w = {13: "thirteen", 14: "fourteen"}[n]
    page = page.replace("Fourteen", w.capitalize()).replace("fourteen", w)
    return page.replace("14 routes", f"{n} routes")

if __name__ == "__main__":
    out = []
    for r in active_routes():
        slug, page = render(r["id"])
        open("en/" + slug + ".html", "w", encoding="utf-8").write(page)
        out.append("en/" + slug + ".html")
    slug, page = hub()
    open("en/" + slug + ".html", "w", encoding="utf-8").write(page)
    out.append("en/" + slug + ".html")
    print("\n".join(out))
