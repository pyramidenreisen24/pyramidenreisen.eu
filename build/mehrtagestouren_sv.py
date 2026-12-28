#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygger den svenska versionen av flerdagsturerna från Hurghada.
Skeleton: sv/privat-kairo-tva-dagar.html (same chrome, form and footer
as the other English trip pages). Numbers come from mehrtagestouren_data.py,
texts from mehrtagestouren_data_en.py."""
import re, json, sys, os, html
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mehrtagestouren_data import ROUTES, price_for, active_routes, HIDDEN
try:
    from mehrtagestouren_data_sv import SV as SV_TXT
    SV_SLUGS = {k: v["slug"] for k, v in SV_TXT.items()}
except Exception:
    SV_SLUGS = {}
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
_WORT = {13: 'tretton', 14: 'fjorton'}[len(active_routes())]
from mehrtagestouren_data_sv import SV as EN, HUB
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
    from mehrtagestouren_data_ro import RO as RO_TXT
    RO_SLUGS = {k: v["slug"] for k, v in RO_TXT.items()}
except Exception:
    RO_SLUGS = {}
from mehrtagestouren import SLUGS as DE_SLUGS, PIC

SKEL = open("sv/privat-kairo-tva-dagar.html", encoding="utf-8").read()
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

CARD_BRING = card("Ta med")
def card_opt(h2, fallback=""):
    if ("<h2>" + h2) not in SKEL:
        return fallback
    try:
        return card(h2)
    except SystemExit:
        return fallback

CARD_RULES = card_opt("Vad som gäller hos oss", """<div class="card"><h2>Vad som gäller hos oss</h2><ul class="clean"><li>Turen är privat: din grupp, eget fordon, inga andra resenärer.</li><li>Upphämtning vid hotellet och återtransfer ingår i priset.</li><li>Guidens språk bekräftas med bokningen.</li><li>Det som inte är känt med säkerhet lämnar vi på begäran, med bekräftelse före bokning.</li><li>Betalning på plats, ingen förskottsbetalning; på turer med inrikesflyg betalas flygbiljetten i förskott.</li></ul></div>""")
CARD_TRANSFER = card_opt("Upphämtning", "")
FORM = SKEL[SKEL.find("<!-- buchung:v3 -->"):SKEL.find('<div class="card')] if False else None
# Formular: vom Marker bis zur Karte "Groups and families"
_fi = SKEL.find("<h2>Bokningsförfrågan</h2>")
_fs = SKEL.rfind('<div class="card', 0, _fi)
_fn = SKEL.find('<div class="card', _fi)
FORM = SKEL[_fs:_fn]
FORM = FORM.replace("Tyskspråkigt stöd", "Svensktalande stöd").replace("Tysktalande support", "Svensktalande support").replace("Tysktalande guidning", "Svensktalande guidning").replace("tyska", "svenska")

LINKS = ('<link rel="stylesheet" href="/brand.css?v=20261227-trust5">\n'
 '<link rel="icon" href="/favicon.ico" sizes="any">\n'
 '<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">\n'
 '<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">\n'
 '<link rel="manifest" href="/site.webmanifest">\n')

def eur(n):
    return f"{n:,.0f}".replace(",", ".")

def wa(txt):
    return "https://wa.me/201026134719?text=" + quote(f'Hej, jag är intresserad av "{txt}".', safe="")

def render(rid):
    r = next(x for x in ROUTES if x["id"] == rid)
    e = EN[rid]
    slug = e["slug"]
    url = f"https://pyramidenreisen.eu/sv/{slug}.html"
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
    has_flight = any(x.lower().startswith("inrikesflyg") or x.lower().startswith("flyg") for x in e["incl"])
    ro_link = f'<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/{RO_SLUGS[rid]}.html">\n' if rid in RO_SLUGS else ""
    en_link = f'<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/{EN_SLUGS[rid]}.html">\n' if rid in EN_SLUGS else ""
    fr_link = f'<link rel="alternate" hreflang="fr" href="https://pyramidenreisen.eu/fr/{FR_SLUGS[rid]}.html">\n' if rid in FR_SLUGS else ""
    head = f"""<!DOCTYPE html>
<html lang="sv">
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
<meta property="og:locale" content="sv_SE">
{STYLES}
{''.join(LINKS)}
</head>"""
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else ""
    en_bar = f'<a href="/en/{EN_SLUGS[rid]}.html" hreflang="en" lang="en">EN</a>' if rid in EN_SLUGS else '<a href="/en/" hreflang="en" lang="en">EN</a>'
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else '<a href="/ro/" hreflang="ro" lang="ro">RO</a>'
    fr_bar = f'<a href="/fr/{FR_SLUGS[rid]}.html" hreflang="fr" lang="fr">FR</a>' if rid in FR_SLUGS else '<a href="/fr/" hreflang="fr" lang="fr">FR</a>'
    langbar = ('<nav class="tr-langbar" aria-label="Språk"><div class="tr-langbar-in">'
               f'<a href="/{DE_SLUGS[rid]}.html" hreflang="de" lang="de">DE</a>'
               + en_bar + fr_bar
               + '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
               '<a href="/nl/" hreflang="nl" lang="nl">NL</a>'
               '<a href="/pl/" hreflang="pl" lang="pl">PL</a>'
               + ro_bar
               + f'<a href="/sv/{slug}.html" hreflang="sv" lang="sv" aria-current="true">SV</a>'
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
        form = form.replace('<li>Betalning på plats, ingen förskottsbetalning</li>', '<li>Flygbiljetten betalas i förskott, resten på plats</li>')
    form = re.sub(r'data-tour="[^"]*"', f'data-tour="{html.escape(e["h1"])}"', form)
    form = form.replace('data-kind="135"', '')
    form = re.sub(r'<p class="br-kind">[^<]*</p>', '', form)
    form = re.sub(r'<p class="br-preis"><span class="br-ab">från</span><strong>\d+ €</strong>',
                  f'<p class="br-preis"><span class="br-ab">från</span><strong>{eur(price)} €</strong>', form)
    xs = []
    for x in r["xsell"]:
        o = next((y for y in ROUTES if y["id"] == x), None)
        if x in HIDDEN:
            continue
        if not o or o["id"] not in EN:
            continue
        xs.append(f'<a class="xsell-card" href="/sv/{EN[o["id"]]["slug"]}.html">' + PIC.format(i=o["img"], a=html.escape(EN[o["id"]]["hero_alt"])) +
                  f'<div class="xsell-b"><h3>{html.escape(EN[o["id"]]["h1"])}</h3><p class="xsell-price">från {eur(price_for(o["id"]))} € per person · {o["ndays"]} dagar</p></div></a>')
    xs.append(f'<a class="xsell-card" href="/sv/{HUB["slug"]}.html"><div class="xsell-b"><h3>Alla flerdagsturer från Hurghada</h3><p class="xsell-price">{_WORT} turer från 3 till 16 dagar</p></div></a>')
    zahlung = ("För inrikesflygen betalar du flygbiljetten i förskott, resten på plats. Gratis avbokning upp till 48 timmar före upphämtning, därefter enligt skalan i våra <a href=\"/sv/avbokning.html\">avbokningsvillkor</a>."
               if has_flight else
               "Betalning på plats, ingen förskottsbetalning. Gratis avbokning upp till 48 timmar före upphämtning, därefter enligt skalan i våra <a href=\"/sv/avbokning.html\">avbokningsvillkor</a>.")
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/sv/">Hem</a></li><li><a href="/sv/{HUB['slug']}.html">Flerdagsturer</a></li><li aria-current="page">{html.escape(e['h1'].split(':')[0])}</li></ol></nav>
<h1>{html.escape(e['h1'])}</h1>
<div class="card hero">
<picture><source srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" sizes="(max-width: 700px) 340px, 480px" src="{hero}.webp" width="760" height="219" alt="{html.escape(e['hero_alt'])}" loading="lazy"></picture>
<p class="price-note"><b>Upphämtning:</b> vid ditt hotell i Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay och Safaga. Ingår i priset, med återtransfer.<br><b>Barn:</b> pris på begäran, bekräftas före bokning.<br><b>Familjer och grupper:</b> vi lämnar grupppris, ange antal resenärer med förfrågan.</p>
<div class="facts">{facts}</div>
<p class="price-link"><a href="#buchung">Beräkna priset</a></p>
<div class="cta-box"><p class="tr-trust-lead">Svensktalande support, betalning på plats, ingen förskottsbetalning.</p>
<a class="cta-wa" href="{wa(e['h1'])}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Fråga utan förpliktelse</a>
</div>
</div>
{form}
<div class="card">
<h2>Turen i korthet</h2>
{intro}
<p><b>Pris:</b> från {eur(price)} € per person. Priset gäller per person i dubbelrum och beror på datum och antal resenärer; slutpriset står i bekräftelsen.</p>
</div>
<div class="card">
<h2>Så går resan</h2>
{''.join(days)}
</div>
<div class="card">
<h2>Ingår i priset</h2>
<ul class="clean">{incl}</ul>
<h3 style="margin-top:22px;">Ingår inte i priset</h3>
<ul>{excl}</ul>
</div>
<div class="card">
<h2>Pris</h2>
<p style="font-size:1.5rem;font-weight:700;color:#0b3a5a;margin:6px 0 10px">från {eur(price)} € per person</p>
<p>{r['ndays']} dagar, {r['nights']} nätter. Priset gäller per person i dubbelrum. För enkelrum, familjer och grupper lämnar vi pris på begäran, med bekräftelse före bokning. Upphämtning vid hotellet ingår, även i El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay och Safaga.</p>
<p>{zahlung}</p>
</div>
<div class="card">
<h2>Bra att veta</h2>
<h3>Hotell</h3>
<p>Ni bor på hotell med frukost och i dubbelhytt med helpension på Nilen. Kategori och namn på varje hotell lämnar vi på begäran; de står i bekräftelsen före bokning.</p>
<h3>Flyg</h3>
<p>Inrikesflyg ingår där de står i programmet. Internationella flyg till Egypten bokar du själv; vi anger passande förbindelser på begäran.</p>
<h3>Guidning</h3>
<p>Resan genomförs av våra partner i Kairo, Luxor och Assuan. Språket bekräftas med bokningen.</p>
<h3>Visum och inresa</h3>
<p>Du behöver visum till Egypten, online eller vid ankomst. Det ingår inte i priset.</p>
</div>
<div class="card">
<h2>Därför den här turen</h2>
<p>{html.escape(e['why'])}</p>
</div>
<div class="card faq">
<h2>Vanliga frågor</h2>
{faq}
</div>
{CARD_BRING}
{CARD_RULES}
<div class="card"><h2>Fler flerdagsturer</h2><div class="xsell-grid">{''.join(xs)}</div></div>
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
        rows.append(f'<a class="xsell-card" href="/sv/{e["slug"]}.html">' + PIC.format(i=r["img"], a=html.escape(e["hero_alt"])) +
                    f'<div class="xsell-b"><h3>{html.escape(e["h1"])}</h3><p class="xsell-price">från {eur(price_for(r["id"]))} € per person · {r["ndays"]} dagar</p></div></a>')
    url = f"https://pyramidenreisen.eu/sv/{HUB['slug']}.html"
    head = f"""<!DOCTYPE html>
<html lang="sv">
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
<meta property="og:locale" content="sv_SE">
{STYLES}
{''.join(LINKS)}
</head>"""
    langbar = ('<nav class="tr-langbar" aria-label="Språk"><div class="tr-langbar-in">'
               '<a href="/mehrtagestouren-hurghada.html" hreflang="de" lang="de">DE</a>'
               '<a href="/en/multi-day-tours-hurghada.html" hreflang="en" lang="en">EN</a>'
               '<a href="/fr/circuits-plusieurs-jours-hurghada.html" hreflang="fr" lang="fr">FR</a>'
               '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
               '<a href="/nl/" hreflang="nl" lang="nl">NL</a>'
               '<a href="/pl/" hreflang="pl" lang="pl">PL</a>'
               '<a href="/ro/excursii-mai-multe-zile-hurghada.html" hreflang="ro" lang="ro">RO</a>'
               f'<a href="/sv/{HUB["slug"]}.html" hreflang="sv" lang="sv" aria-current="true">SV</a>'
               '</div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/sv/">Hem</a></li><li><a href="/sv/alla-utflykter.html">Utflykter från Hurghada</a></li><li aria-current="page">Flerdagsturer</li></ol></nav>
<h1>{html.escape(HUB['h1'])}</h1>
<div class="card hero">
<p class="price-note"><b>Upphämtning:</b> vid ditt hotell i Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay och Safaga, ingår i priset.</p>
<div class="facts"><div class="fact"><b>14 turer</b>3 till 16 dagar</div><div class="fact"><b>från 390 €</b>per person</div><div class="fact"><b>Privat</b>din egen grupp</div><div class="fact"><b>Ingen förskott</b>betalning på plats</div></div>
<p class="price-note">Varje tur är privat: bara din grupp och eget fordon. Betalning sker på plats; på turer med inrikesflyg betalar du flygbiljetten i förskott.</p>
<div class="cta-box"><p class="tr-trust-lead">Svensktalande support, betalning på plats, ingen förskottsbetalning.</p><a class="cta-wa" href="{wa('flerdagsturer från Hurghada')}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Fråga utan förpliktelse</a></div>
</div>
<div class="card"><h2>Vilken tur passar hur många dagar?</h2><p>{html.escape(HUB['why'])}</p><p>Varje tur kan anpassas i längd och ordning. Ange datum, antal resenärer och hotell med förfrågan, så får du programmet och priset för din grupp.</p></div>
<div class="card"><h2>Alla fjorton turer</h2><div class="xsell-grid">{''.join(rows)}</div></div>
<div class="card"><h2>Det som gäller för alla turer</h2><ul class="clean">
<li>Upphämtning vid hotellet och återtransfer, ingår i priset</li>
<li>Din egen grupp, eget fordon, inga andra resenärer</li>
<li>Svensktalande guide, språket bekräftas med bokningen</li>
<li>Inträdesbiljetter till platserna i programmet</li>
<li>Betalning på plats, ingen förskottsbetalning</li></ul></div>
<div class="card faq"><h2>Vanliga frågor</h2>
<details><summary>Hur många dagar behöver en rundresa i Egypten?</summary><p>Sju till tio dagar för Kairo och Nilen, tio till tolv för Kairo, öknen och Nilen. Två veckor rymmer även Alexandria och Fayoum.</p></details>
<details><summary>Ingår inrikesflygen?</summary><p>Ja, där de står i programmet. Internationella flyg till Egypten ingår inte.</p></details>
<details><summary>Kan man korta en tur?</summary><p>Ja. Varje dag mindre debiteras separat; berätta med förfrågan hur du vill ha det.</p></details></div>
{CARD_RULES}
{CARD_TRANSFER}
"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": HUB["h1"],
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"https://pyramidenreisen.eu/en/{EN[r['id']]['slug']}.html", "name": EN[r["id"]]["h1"]} for i, r in enumerate(sorted(active_routes(), key=lambda x: x["ndays"]))]}
    lds = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + "\n</script>"
    return HUB["slug"], fix_count(head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1), len(active_routes()))

def fix_count(page, n):
    w = {13: "tretton", 14: "fjorton"}[n]
    page = page.replace("Fjorton", w.capitalize()).replace("fjorton", w)
    return page.replace("14 turer", f"{n} turer")

if __name__ == "__main__":
    out = []
    for r in active_routes():
        slug, page = render(r["id"])
        open("sv/" + slug + ".html", "w", encoding="utf-8").write(page)
        out.append("sv/" + slug + ".html")
    slug, page = hub()
    open("sv/" + slug + ".html", "w", encoding="utf-8").write(page)
    out.append("sv/" + slug + ".html")
    print("\n".join(out))
