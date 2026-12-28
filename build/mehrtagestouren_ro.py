#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versiunea românească a rutelor de mai multe zile. Schelet: ro/excursie-cairo-doua-zile.html.
Prețurile vin din mehrtagestouren_data.py (5 % sub prețul german)."""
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
    from mehrtagestouren_data_ro import RO as RO_TXT
    RO_SLUGS = {k: v["slug"] for k, v in RO_TXT.items()}
except Exception:
    RO_SLUGS = {}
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
_WORT = {13: 'treisprezece', 14: 'paisprezece'}[len(active_routes())]
from mehrtagestouren_data_ro import RO, HUB
from mehrtagestouren import SLUGS as DE_SLUGS, PIC
from mehrtagestouren_data_en import EN as EN_TXT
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

SKEL = open("ro/excursie-cairo-doua-zile.html", encoding="utf-8").read()
BODY = SKEL[SKEL.find("<body>") + 6:]
CHROME_TOP = BODY[:BODY.find("<main")]
FOOTER = BODY[BODY.find("</main>"):]
STYLES = "\n".join(re.findall(r"<style>.*?</style>", SKEL, re.S))
LD = re.findall(r'<script type="application/ld\+json">(.*?)</script>', SKEL, re.S)
ORG_LD = LD[1]
FORM = SKEL[SKEL.find("<!-- buchung:v3 -->"):SKEL.find('<div class="card', SKEL.find("<!-- buchung:v3 -->") + 40)]

def card(h2):
    i = SKEL.find("<h2>" + h2)
    st = SKEL.rfind('<div class="card', 0, i)
    depth = 0
    for m in re.finditer(r"<div\b|</div>", SKEL[st:]):
        depth += 1 if m.group(0).startswith("<div") else -1
        if depth == 0:
            return SKEL[st:st + m.end()]
    raise SystemExit("card lipsă: " + h2)

CARD_PLATA = card("Plată")
LINKS = ('<link rel="stylesheet" href="/brand.css?v=20261227-trust5">\n'
 '<link rel="icon" href="/favicon.ico" sizes="any">\n'
 '<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">\n'
 '<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">\n'
 '<link rel="manifest" href="/site.webmanifest">\n')
CARD_AUD = """<div class="card"><h2>Ce să aduci</h2><ul class="clean">
<li>Pașaport sau carte de identitate pentru zborurile interne</li>
<li>Cremă solară și pălărie</li>
<li>Pantofi comozi pentru temple</li>
<li>Bani cash pentru bacșiș și cheltuieli personale</li>
</ul></div>"""
CARD_REGULI = """<div class="card"><h2>Ce se aplică la noi</h2>
<p class="value-line" style="margin:10px 0 12px;font-weight:600;color:#0b3a5a">Ce rezervați aici este ce primiți: preluare inclusă, asistență în limba română, plata la fața locului după excursie. Ce costă suplimentar este scris la „Nu este inclus”.</p>
<ul><li>Licență oficială: licența de turism nr. 2466 a Ministerului Turismului din Egipt. Dovada în <a href="/impressum.html">Impressum</a>.</li><li>Preluare de la hotel și transfer înapoi, acolo unde ruta prevede.</li><li>Anulare: gratuită cu mai mult de 48 de ore înainte de preluare, apoi pe trepte. Treptele sunt la <a href="/stornierung.html">Anulare și retragere</a>.</li></ul></div>"""

def eur(n):
    return f"{n:,.0f}".replace(",", ".")

def wa(txt):
    return "https://wa.me/201026134719?text=" + quote(f'Bună ziua, mă interesează "{txt}".', safe="")

def render(rid):
    r = next(x for x in ROUTES if x["id"] == rid)
    e = RO[rid]
    price = price_for(rid, "ro")
    f = lambda s: s.replace("{p}", eur(price))
    slug = e["slug"]
    url = f"https://pyramidenreisen.eu/ro/{slug}.html"
    _de = DE_SLUGS.get(rid)
    _all = [("de", _de), ("en", EN_SLUGS.get(rid)), ("fr", FR_SLUGS.get(rid)),
            ("sv", SV_SLUGS.get(rid)), ("nl", NL_SLUGS.get(rid)), ("pl", PL_SLUGS.get(rid)),
            ("ro", RO_SLUGS.get(rid)), ("hu", HU_SLUGS.get(rid))]
    _all_lang_links = "".join(f'<link rel="alternate" hreflang="{l}" href="https://pyramidenreisen.eu/{"" if l == "de" else l + "/"}{sl}.html">\n' for l, sl in _all if sl)
    de_url = f"https://pyramidenreisen.eu/{DE_SLUGS[rid]}.html"
    en_url = f"https://pyramidenreisen.eu/en/{EN_TXT[rid]['slug']}.html"
    fr_link = f'<link rel="alternate" hreflang="fr" href="https://pyramidenreisen.eu/fr/{FR_SLUGS[rid]}.html">\n' if rid in FR_SLUGS else ""
    sv_link = f'<link rel="alternate" hreflang="sv" href="https://pyramidenreisen.eu/sv/{SV_SLUGS[rid]}.html">\n' if rid in SV_SLUGS else ""
    hero = f"/images/{r['img']}"
    has_flight = any(x.lower().startswith("zbor") for x in e["incl"])
    head = f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(f(e['mt']))}</title>
<meta name="description" content="{html.escape(f(e['desc']))}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
{_all_lang_links}




<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(f(e['mt']))}">
<meta property="og:description" content="{html.escape(f(e['desc']))}">
<meta property="og:type" content="article">
<meta property="og:image" content="https://pyramidenreisen.eu{hero}.webp">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="ro_RO">
{STYLES}
{''.join(LINKS)}
</head>"""
    langbar = ('<nav class="tr-langbar" aria-label="Limbă"><div class="tr-langbar-in">'
               f'<a href="/{DE_SLUGS[rid]}.html" hreflang="de" lang="de">DE</a>'
               f'<a href="/en/{EN_TXT[rid]["slug"]}.html" hreflang="en" lang="en">EN</a>'
               f'<a href="/ro/{slug}.html" hreflang="ro" lang="ro" aria-current="true">RO</a>'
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
    form = FORM.replace('data-preis="147"', f'data-preis="{price}"')
    if has_flight:
        form = form.replace('<li>Plata la fața locului, fără avans</li>', '<li>Biletul de avion în avans, restul la fața locului</li>')
    form = re.sub(r'data-tour="[^"]*"', f'data-tour="{html.escape(e["h1"])}"', form)
    form = re.sub(r'<p class="br-preis"><span class="br-ab">de la</span><strong>\d+ €</strong>',
                  f'<p class="br-preis"><span class="br-ab">de la</span><strong>{eur(price)} €</strong>', form)
    xs = []
    for x in r["xsell"]:
        o = next((y for y in ROUTES if y["id"] == x), None)
        if x in HIDDEN:
            continue
        if not o or o["id"] not in RO:
            continue
        xs.append(f'<a class="xsell-card" href="/ro/{RO[o["id"]]["slug"]}.html">' + PIC.format(i=o["img"], a=html.escape(RO[o["id"]]["hero_alt"])) +
                  f'<div class="xsell-b"><h3>{html.escape(RO[o["id"]]["h1"])}</h3><p class="xsell-price">de la {eur(price_for(o["id"], "ro"))} € de persoană · {o["ndays"]} zile</p></div></a>')
    xs.append(f'<a class="xsell-card" href="/ro/{HUB["slug"]}.html"><div class="xsell-b"><h3>Toate rutele de mai multe zile din Hurghada</h3><p class="xsell-price">{_WORT} rute de la 3 la 16 zile</p></div></a>')
    zahlung = ("Pentru zborurile interne plătiți biletul de avion în avans, restul la fața locului. Anulare gratuită până la 48 de ore înainte de preluare, apoi conform treptelor de la <a href=\"/stornierung.html\">Anulare și retragere</a>."
               if has_flight else
               "Plata se face la fața locului, fără avans. Anulare gratuită până la 48 de ore înainte de preluare, apoi conform treptelor de la <a href=\"/stornierung.html\">Anulare și retragere</a>.")
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/ro/">Acasă</a></li><li><a href="/ro/{HUB['slug']}.html">Excursii de mai multe zile</a></li><li aria-current="page">{html.escape(e['h1'].split(':')[0])}</li></ol></nav>
<h1>{html.escape(e['h1'])}</h1>
<div class="card hero">
<picture><source srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" sizes="(max-width: 700px) 340px, 480px" src="{hero}.webp" width="760" height="219" alt="{html.escape(e['hero_alt'])}" loading="lazy"></picture>
<p class="price-note"><b>Preluare:</b> de la hotel în Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay și Safaga. Inclus în preț, cu transfer înapoi.<br><b>Copii:</b> preț la cerere, confirmare înainte de rezervare.<br><b>Familie și grup:</b> calculăm un preț de grup, spuneți-ne numărul de persoane la cerere.</p>
<div class="facts">{facts}</div>
<p class="price-link"><a href="#buchung">Calculează prețul</a></p>
<div class="cta-box"><p class="tr-trust-lead">Asistență în limba română, plata la fața locului, fără avans.</p>
<a class="cta-wa" href="{wa(e['h1'])}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Întreabă fără obligație</a>
</div>
</div>
{form}
<div class="card">
<h2>Ruta pe scurt</h2>
{intro}
<p><b>Preț:</b> de la {eur(price)} € de persoană. Prețul este pe persoană în cameră dublă și depinde de date și de numărul de persoane; prețul final vine cu confirmarea.</p>
</div>
<div class="card">
<h2>Cum se desfășoară călătoria</h2>
{''.join(days)}
</div>
<div class="card">
<h2>Inclus în preț</h2>
<ul class="clean">{incl}</ul>
<h3 style="margin-top:22px;">Nu este inclus</h3>
<ul>{excl}</ul>
</div>
<div class="card">
<h2>Preț</h2>
<p style="font-size:1.5rem;font-weight:700;color:#0b3a5a;margin:6px 0 10px">de la {eur(price)} € de persoană</p>
<p>{r['ndays']} zile, {r['nights']} nopți. Prețul este pe persoană în cameră dublă. Pentru cameră single, familii și grupuri comunicăm prețul la cerere, cu confirmare înainte de rezervare. Preluarea de la hotel este inclusă, și în El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay și Safaga.</p>
<p>{zahlung}</p>
</div>
<div class="card">
<h2>Bine de știut</h2>
<h3>Hoteluri</h3>
<p>Se dorme în hoteluri cu mic dejun, iar pe Nil într-o cabină dublă cu pensiune completă. Categoria și numele fiecărui hotel le comunicăm la cerere, cu confirmare înainte de rezervare.</p>
<h3>Zboruri</h3>
<p>Zborurile interne sunt incluse acolo unde apar în program. Zborurile internaționale spre Egipt le rezervați dumneavoastră; la cerere vă propunem conexiuni potrivite.</p>
<h3>Ghidaj</h3>
<p>Călătoria este condusă de partenerii noștri din Cairo, Luxor și Assuan. Limba o confirmăm la rezervare.</p>
<h3>Viză și intrare</h3>
<p>Pentru intrarea în Egipt aveți nevoie de viză, online sau la sosire. Nu este inclusă în preț.</p>
</div>
<div class="card">
<h2>De ce această rută</h2>
<p>{html.escape(e['why'])}</p>
</div>
<div class="card faq">
<h2>Întrebări frecvente</h2>
{faq}
</div>
{CARD_AUD}
{CARD_REGULI}
{CARD_PLATA}
<div class="card"><h2>Alte rute de mai multe zile</h2><div class="xsell-grid">{''.join(xs)}</div></div>
"""
    tt = {"@context": "https://schema.org", "@type": "TouristTrip", "name": e["h1"], "description": f(e["desc"]),
          "touristType": "Circuit",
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
        e = RO[r["id"]]
        rows.append(f'<a class="xsell-card" href="/ro/{e["slug"]}.html">' + PIC.format(i=r["img"], a=html.escape(e["hero_alt"])) +
                    f'<div class="xsell-b"><h3>{html.escape(e["h1"])}</h3><p class="xsell-price">de la {eur(price_for(r["id"], "ro"))} € de persoană · {r["ndays"]} zile</p></div></a>')
    url = f"https://pyramidenreisen.eu/ro/{HUB['slug']}.html"
    head = f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{HUB['mt']}</title>
<meta name="description" content="{HUB['desc'].replace('{p}', eur(price_for('r3-wueste','ro')))}">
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
<meta property="og:description" content="{HUB['desc'].replace('{p}', eur(price_for('r3-wueste','ro')))}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="ro_RO">
{STYLES}
{''.join(LINKS)}
</head>"""
    langbar = ('<nav class="tr-langbar" aria-label="Limbă"><div class="tr-langbar-in">'
               '<a href="/mehrtagestouren-hurghada.html" hreflang="de" lang="de">DE</a>'
               '<a href="/en/multi-day-tours-hurghada.html" hreflang="en" lang="en">EN</a>'
               f'<a href="/ro/{HUB["slug"]}.html" hreflang="ro" lang="ro" aria-current="true">RO</a></div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/ro/">Acasă</a></li><li><a href="/ro/cultura-si-istorie-hurghada.html">Excursii din Hurghada</a></li><li aria-current="page">Excursii de mai multe zile</li></ol></nav>
<h1>{html.escape(HUB['h1'])}</h1>
<div class="card hero">
<p class="price-note"><b>Preluare:</b> de la hotel în Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay și Safaga, inclus în preț.</p>
<div class="facts"><div class="fact"><b>14 rute</b>de la 3 la 16 zile</div><div class="fact"><b>de la {eur(price_for('r3-wueste','ro'))} €</b>de persoană</div><div class="fact"><b>Privat</b>grupul dumneavoastră</div><div class="fact"><b>Fără avans</b>plata la fața locului</div></div>
<p class="price-note">Toate rutele sunt private, doar cu grupul dumneavoastră și vehicul propriu. Plata se face la fața locului; la rutele cu zbor intern plătiți biletul de avion în avans.</p>
<div class="cta-box"><p class="tr-trust-lead">Asistență în limba română, plata la fața locului, fără avans.</p><a class="cta-wa" href="{wa('excursii de mai multe zile din Hurghada')}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Întreabă fără obligație</a></div>
</div>
<div class="card"><h2>Care rută se potrivește la câte zile?</h2><p>{html.escape(HUB['why'])}</p><p>Fiecare rută poate fi ajustată ca durată și ordine. Spuneți-ne la cerere data, numărul de persoane și hotelul, iar dumneavoastră primiți programul și prețul pentru grupul dumneavoastră.</p></div>
<div class="card"><h2>Toate cele paisprezece rute</h2><div class="xsell-grid">{''.join(rows)}</div></div>
<div class="card"><h2>Ce este la fel la toate rutele</h2><ul class="clean">
<li>Preluare de la hotel și transfer înapoi, inclus în preț</li>
<li>Grup propriu, vehicul propriu, fără alți călători</li>
<li>Ghid vorbitor de română, limba confirmată la rezervare</li>
<li>Bilete de intrare pentru obiectivele din program</li>
<li>Plata la fața locului, fără avans</li></ul></div>
<div class="card faq"><h2>Întrebări frecvente</h2>
<details><summary>Cât ar trebui să dureze un circuit în Egipt?</summary><p>Șapte până la zece zile pentru Cairo și Nil, zece până la douăsprezece pentru Cairo, deșert și Nil. Două săptămâni permit și Alexandria și Fayoum.</p></details>
<details><summary>Zborurile interne sunt incluse?</summary><p>Da, acolo unde apar în program. Zborurile internaționale spre Egipt nu sunt incluse.</p></details>
<details><summary>Pot scurta o rută?</summary><p>Da. Fiecare zi mai puțin se calculează separat, spuneți-ne la cerere cum doriți.</p></details></div>
{CARD_REGULI}
"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": HUB["h1"],
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"https://pyramidenreisen.eu/ro/{RO[r['id']]['slug']}.html", "name": RO[r["id"]]["h1"]} for i, r in enumerate(sorted(active_routes(), key=lambda x: x["ndays"]))]}
    lds = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + "\n</script>"
    return HUB["slug"], fix_count(head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1), len(active_routes()))

def fix_count(page, n):
    w = {13: "treisprezece", 14: "paisprezece"}[n]
    page = page.replace("Paisprezece", w.capitalize()).replace("paisprezece", w)
    return page.replace("14 rute", f"{n} rute")

if __name__ == "__main__":
    out = []
    for r in active_routes():
        slug, page = render(r["id"])
        open("ro/" + slug + ".html", "w", encoding="utf-8").write(page)
        out.append("ro/" + slug + ".html")
    slug, page = hub()
    open("ro/" + slug + ".html", "w", encoding="utf-8").write(page)
    out.append("ro/" + slug + ".html")
    print("\n".join(out))
