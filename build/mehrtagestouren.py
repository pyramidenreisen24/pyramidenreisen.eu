#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut die mehrtägigen Routen ab Hurghada (Deutsch).
Vorlage: kairo-zwei-tage.html (Chrome, Formular, Footer, JSON-LD Organisation).
Inhalte aus build/mehrtagestouren_data.py, Preise = niedrigster Vergleichspreis
von Memnon und Helios. Keine Texte oder Fotos der Wettbewerber."""
import re, json, sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mehrtagestouren_data import ROUTES, price_for, active_routes, HIDDEN
_WORT = {13: 'dreizehn', 14: 'vierzehn'}[len(active_routes())]
try:
    from mehrtagestouren_data_en import EN as EN_TXT, HUB as EN_HUB
    EN_SLUGS = {k: v["slug"] for k, v in EN_TXT.items()}
except Exception:
    EN_SLUGS = {}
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

SLUGS = {
 "r7-nil": "7-tage-aegypten-kairo-nilkreuzfahrt",
 "r7-wueste": "7-tage-aegypten-kairo-weisse-wueste",
 "r10-wueste-nil": "10-tage-aegypten-weisse-wueste-nilkreuzfahrt",
 "r10-strand": "10-tage-aegypten-nilkreuzfahrt-hurghada",
 "r14-nil": "14-tage-aegypten-kairo-alexandria-nilkreuzfahrt",
 "r16-rotes-meer": "16-tage-aegypten-kairo-rotes-meer-nilkreuzfahrt",
 "r16-kultur": "16-tage-kulturreise-aegypten-mittelagypten",
 "r8-nil": "8-tage-aegypten-kairo-nilkreuzfahrt",
 "r9-hurghada": "9-tage-aegypten-ab-hurghada-nilkreuzfahrt",
 "r9-luxor": "9-tage-aegypten-ab-luxor-nilkreuzfahrt",
 "r11-nil": "11-tage-aegypten-kairo-nilkreuzfahrt",
 "r11-wueste": "11-tage-aegypten-nilkreuzfahrt-weisse-wueste",
 "r12-wueste-nil-alex": "12-tage-aegypten-weisse-wueste-nil-alexandria",
 "r3-wueste": "3-tage-kairo-weisse-wueste-camping",
}
# Zusatzseiten, die schon existieren und verlinkt werden dürfen
EXTRA = {
 "nilkreuzfahrt-3-naechte.html": ("Nilkreuzfahrt drei Nächte", "ab 531 € pro Person"),
 "nilkreuzfahrt-5-tage.html": ("Nilkreuzfahrt vier Nächte", "ab 522 € pro Person"),
 "nilkreuzfahrten-hurghada.html": ("Alle Nilkreuzfahrten ab Hurghada", "zwei Fahrten im Vergleich"),
 "mehrtagestouren-marsa-alam.html": ("Mehrtägige Touren ab Marsa Alam", "achtzehn Reisen im Vergleich"),
 "kairo-zwei-tage.html": ("Kairo in zwei Tagen", "ab 155 € pro Person"),
}

SKEL = open("kairo-zwei-tage.html", encoding="utf-8").read()
HEAD_END = SKEL.find("<body>")
BODY = SKEL[HEAD_END + 6:]
MAIN_AT = BODY.find('<main')
CHROME_TOP = BODY[:MAIN_AT]
FOOTER = BODY[BODY.find('</main>'):]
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
    raise SystemExit("Karte nicht gefunden: " + h2)

CARD_MITBRINGEN = card("Mitbringen")
CARD_GILT = card("Was bei uns gilt")
CARD_ZAHLUNG = card("Zahlung")
CARD_ANFAHRT = card("Anfahrt je Abholgebiet")
FORM = SKEL[SKEL.find("<!-- buchung:v3 -->"):SKEL.find('<div class="card familie">')]

PIC = """<picture><source srcset="/images/{i}-480.webp 480w, /images/{i}-720.webp 720w, /images/{i}-960.webp 960w, /images/{i}.webp 1200w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="/images/{i}-480.webp 480w, /images/{i}-720.webp 720w, /images/{i}-960.webp 960w, /images/{i}.webp 1200w" sizes="(max-width: 700px) 340px, 480px" src="/images/{i}.webp" alt="{a}" loading="lazy" width="400" height="200" decoding="async"></picture>"""

def eur(n):
    return f"{n:,.0f}".replace(",", ".")

def wa(txt):
    from urllib.parse import quote
    return "https://wa.me/201026134719?text=" + quote(f'Hallo, ich interessiere mich für "{txt}".', safe="")

def route_by_id(rid):
    for r in ROUTES:
        if r["id"] == rid:
            return r
    return None

def xsell_html(r):
    out = ['<div class="card"><h2>Weitere mehrtägige Routen</h2><div class="xsell-grid">']
    for x in r["xsell"]:
        if x in HIDDEN:
            continue
        if x.endswith(".html"):
            t, p = EXTRA[x]
            out.append(f'<a class="xsell-card" href="/{x}"><div class="xsell-b"><h3>{t}</h3><p class="xsell-price">{p}</p></div></a>')
        else:
            o = route_by_id(x)
            if not o: continue
            out.append(f'<a class="xsell-card" href="/{SLUGS[x]}.html">' + PIC.format(i=o["img"], a=html.escape(o["hero_alt"])) + f'<div class="xsell-b"><h3>{o["h1"]}</h3><p class="xsell-price">ab {eur(price_for(o["id"]))} € pro Person · {o["ndays"]} Tage</p></div></a>')
    out.append(f'<a class="xsell-card" href="/mehrtagestouren-hurghada.html"><div class="xsell-b"><h3>Alle mehrtägigen Routen ab Hurghada</h3><p class="xsell-price">{_WORT} Routen von 3 bis 16 Tagen</p></div></a>')
    out.append("</div></div>")
    return "\n".join(out)

def render(r):
    slug = SLUGS[r["id"]]
    url = f"https://pyramidenreisen.eu/{slug}.html"
    title = r["mt"]
    desc = r["desc"]
    hero = f"/images/{r['img']}"
    has_flight = any(x.lower().startswith("inlandsfl") for x in r["incl"])
    price = price_for(r["id"])
    title = r["mt"].replace(f"{r['price']} €", f"{eur(price)} €")
    desc = r["desc"].replace(f"{r['price']} €", f"{eur(price)} €")

    en_link = f'<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/{EN_SLUGS[r["id"]]}.html">\n' if r["id"] in EN_SLUGS else ""
    ro_link = f'<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/{RO_SLUGS[r["id"]]}.html">\n' if r["id"] in RO_SLUGS else ""
    _all = [("de", SLUGS.get(r["id"])), ("en", EN_SLUGS.get(r["id"])), ("fr", FR_SLUGS.get(r["id"])),
            ("sv", SV_SLUGS.get(r["id"])), ("nl", NL_SLUGS.get(r["id"])), ("pl", PL_SLUGS.get(r["id"])),
            ("ro", RO_SLUGS.get(r["id"])), ("hu", HU_SLUGS.get(r["id"]))]
    en_link = "".join(f'<link rel="alternate" hreflang="{l}" href="https://pyramidenreisen.eu/{"" if l == "de" else l + "/"}{sl}.html">\n' for l, sl in _all if sl)
    head = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
{en_link}<link rel="alternate" hreflang="x-default" href="{url}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="article">
<meta property="og:image" content="https://pyramidenreisen.eu{hero}.webp">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="de_DE">
<link rel="stylesheet" href="/brand.css?v=20261227-trust5">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16.png">
<link rel="icon" type="image/png" sizes="48x48" href="/icons/favicon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/icons/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icons/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
{STYLES}
</head>"""

    en_bar = f'<a href="/en/{EN_SLUGS[r["id"]]}.html" hreflang="en" lang="en">EN</a>' if r["id"] in EN_SLUGS else ""
    if r["id"] in RO_SLUGS:
        en_bar += f'<a href="/ro/{RO_SLUGS[r["id"]]}.html" hreflang="ro" lang="ro">RO</a>' 
    langbar = ('<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">'
               f'<a href="/{slug}.html" hreflang="de" lang="de" aria-current="true">DE</a>{en_bar}'
               '</div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)

    facts = "".join(f'<div class="fact"><b>{html.escape(b)}</b>{html.escape(s)}</div>' for b, s in r["facts"])
    days_cards = []
    for t, txt, stations in r["days"]:
        li = "".join(f"<li>{html.escape(x)}</li>" for x in stations)
        days_cards.append(f'<h3>{html.escape(t)}</h3>\n<p>{html.escape(txt)}</p>\n<ul class="clean">{li}</ul>')
    ablauf = "\n".join(days_cards)

    incl = "".join(f"<li>{html.escape(x)}</li>" for x in r["incl"])
    excl = "".join(f"<li>{html.escape(x)}</li>" for x in r["excl"])
    faq_html = "\n".join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in r["faq"])
    intro = "".join(f"<p>{html.escape(p)}</p>" for p in r["intro"])

    form = FORM.replace('data-preis="155"', f'data-preis="{price}"')
    if has_flight:
        form = form.replace('<li>Zahlung vor Ort, keine Vorauszahlung</li>', '<li>Flugticket im Voraus, Rest vor Ort</li>')
    form = re.sub(r'data-tour="[^"]*"', f'data-tour="{html.escape(r["h1"])}"', form)
    form = re.sub(r'<p class="br-preis"><span class="br-ab">ab</span><strong>\d+ €</strong>',
                  f'<p class="br-preis"><span class="br-ab">ab</span><strong>{eur(price)} €</strong>', form)

    zahlung = ("Für die Inlandsflüge zahlen Sie das Flugticket im Voraus, den Rest vor Ort. Kostenlose Stornierung bis 48 Stunden vor der Abholung, danach nach der Staffel unter <a href=\"/stornierung.html\">Stornierung und Rücktritt</a>."
               if has_flight else
               "Bezahlt wird erst vor Ort, keine Vorauszahlung. Kostenlose Stornierung bis 48 Stunden vor der Abholung, danach nach der Staffel unter <a href=\"/stornierung.html\">Stornierung und Rücktritt</a>.")
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Startseite</a></li><li><a href="/mehrtagestouren-hurghada.html">Mehrtägige Routen</a></li><li aria-current="page">{html.escape(r["h1"].split(":")[0])}</li></ol></nav>
<h1>{html.escape(r["h1"])}</h1>

<div class="card hero">
<picture><source srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" sizes="(max-width: 700px) 340px, 480px" src="{hero}.webp" width="760" height="219" alt="{html.escape(r["hero_alt"])}" loading="lazy"></picture>
<p class="price-note"><b>Abholung:</b> am Hotel in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay und Safaga. Im Preis enthalten, mit Rücktransfer zum Hotel.</p>
<div class="facts">{facts}</div>
<p class="price-note"><b>Kinder:</b> Preis auf Anfrage, Bestätigung vor der Buchung.<br><b>Familie und Gruppe:</b> Sonderpreis, sagen Sie uns bei der Anfrage die Personenzahl.</p>
<p class="price-link"><a href="#buchung">Preis berechnen</a></p>
<div class="cta-box"><p class="tr-trust-lead">Deutschsprachige Betreuung, Zahlung vor Ort, keine Anzahlung.</p>
<a class="cta-wa" href="{wa(r["h1"])}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Unverbindlich anfragen</a>
</div>
</div>
{form}
<div class="card">
<h2>Die Route im Überblick</h2>
{intro}
<p><b>Preis:</b> ab {eur(price)} € pro Person. Der Preis gilt pro Person im Doppelzimmer und hängt von Termin und Personenzahl ab; der Endpreis kommt mit der Bestätigung.</p>
</div>

<div class="card">
<h2>So läuft die Reise ab</h2>
{ablauf}
</div>

<div class="card">
<h2>Im Preis enthalten</h2>
<ul class="clean">{incl}</ul>
<h3 style="margin-top:22px;">Nicht inklusive</h3>
<ul>{excl}</ul>
</div>

<div class="card">
<h2>Preis</h2>
<p style="font-size:1.5rem;font-weight:700;color:#0b3a5a;margin:6px 0 10px">ab {eur(price)} € pro Person</p>
<p>{r["ndays"]} Tage, {r["nights"]} Nächte. Der Preis gilt pro Person im Doppelzimmer. Für Einzelzimmer, Familien und Gruppen nennen wir den Preis auf Anfrage, mit Bestätigung vor der Buchung. Die Abholung am Hotel ist im Preis enthalten, auch in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay und Safaga.</p>
<p>{zahlung}</p>
</div>

<div class="card">
<h2>Gut zu wissen</h2>
<h3>Hotels</h3>
<p>Übernachtet wird in Hotels mit Frühstück, auf dem Nil in einer Doppelkabine mit Vollpension. Kategorie und Name des jeweiligen Hauses nennen wir auf Anfrage, sie kommen mit der Bestätigung vor der Buchung.</p>
<h3>Flüge</h3>
<p>Inlandsflüge sind dort im Preis, wo sie im Ablauf stehen. Internationale Flüge nach Ägypten buchen Sie selbst; wir nennen auf Wunsch passende Verbindungen.</p>
<h3>Reiseleitung</h3>
<p>Die Reise wird von unseren Partnern in Kairo, Luxor und Assuan geführt. Die Sprache bestätigen wir mit der Buchung.</p>
<h3>Visum und Einreise</h3>
<p>Für die Einreise brauchen Sie ein Visum, online oder bei der Ankunft. Es ist nicht im Preis enthalten.</p>
</div>

<div class="card">
<h2>Warum diese Route</h2>
<p>{html.escape(r["why"])}</p>
</div>

<div class="card faq">
<h2>Häufige Fragen</h2>
{faq_html}
</div>

{CARD_MITBRINGEN.replace('<li>Sonnencreme und Sonnenhut</li>', '<li>Reisepass oder Personalausweis für die Inlandsflüge</li><li>Sonnencreme und Sonnenhut</li><li>Feste Schuhe für die Tempel</li>')}

{CARD_GILT}

{CARD_ZAHLUNG}

{xsell_html(r)}

{CARD_ANFAHRT}
"""
    tt = {"@context": "https://schema.org", "@type": "TouristTrip",
          "name": r["h1"], "description": r["desc"],
          "touristType": "Rundreise",
          "provider": {"@type": "TravelAgency", "name": "Pyramiden Reisen EU", "url": "https://pyramidenreisen.eu/"},
          "offers": {"@type": "Offer", "price": str(price), "priceCurrency": "EUR", "url": url,
                     "availability": "https://schema.org/InStock"},
          "itinerary": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "name": t} for i, (t, _, _) in enumerate(r["days"])]}}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in r["faq"]]}
    lds = "\n".join('<script type="application/ld+json">\n' + json.dumps(x, ensure_ascii=False, indent=1) + "\n</script>" for x in (tt, json.loads(ORG_LD), faq_ld))
    page = head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1)
    return slug, page

def hub():
    rows = []
    for r in sorted(active_routes(), key=lambda x: x["ndays"]):
        rows.append(f'<a class="xsell-card" href="/{SLUGS[r["id"]]}.html">' + PIC.format(i=r["img"], a=html.escape(r["hero_alt"])) + f'<div class="xsell-b"><h3>{html.escape(r["h1"])}</h3><p class="xsell-price">ab {eur(price_for(r["id"]))} € pro Person · {r["ndays"]} Tage</p></div></a>')
    facts = '<div class="fact"><b>14 Routen</b>3 bis 16 Tage</div><div class="fact"><b>ab 390 €</b>pro Person</div><div class="fact"><b>Privat</b>eigene Gruppe</div><div class="fact"><b>Keine Anzahlung</b>Zahlung vor Ort</div>'
    slug = "mehrtagestouren-hurghada"
    url = f"https://pyramidenreisen.eu/{slug}.html"
    title = "Mehrtägige Touren ab Hurghada 2027: 14 Routen von 3 bis 16 Tagen"
    desc = "Vierzehn mehrtägige Routen ab Hurghada: Kairo, Nilkreuzfahrt, Weiße Wüste, Alexandria und Mittelägypten, von 3 bis 16 Tagen, ab 390 € pro Person."
    en_link = f'<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/{EN_SLUGS[r["id"]]}.html">\n' if r["id"] in EN_SLUGS else ""
    ro_link = f'<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/{RO_SLUGS[r["id"]]}.html">\n' if r["id"] in RO_SLUGS else ""
    en_link = en_link + ro_link
    head = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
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
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="de_DE">
<link rel="stylesheet" href="/brand.css?v=20261227-trust5">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16.png">
<link rel="icon" type="image/png" sizes="48x48" href="/icons/favicon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/icons/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icons/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
{STYLES}
</head>"""
    langbar = ('<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">'
               f'<a href="/{slug}.html" hreflang="de" lang="de" aria-current="true">DE</a>'
               '<a href="/en/multi-day-tours-hurghada.html" hreflang="en" lang="en">EN</a>'
               '<a href="/ro/excursii-mai-multe-zile-hurghada.html" hreflang="ro" lang="ro">RO</a></div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Startseite</a></li><li><a href="/touren-hurghada.html">Touren ab Hurghada</a></li><li aria-current="page">Mehrtägige Routen</li></ol></nav>
<h1>Mehrtägige Touren ab Hurghada: vierzehn Routen von 3 bis 16 Tagen</h1>
<div class="card hero">
<p class="price-note"><b>Abholung:</b> am Hotel in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay und Safaga, im Preis enthalten.</p>
<div class="facts">{facts}</div>
<p class="price-note">Alle Routen sind privat, also nur mit Ihrer Gruppe und eigenem Fahrzeug. Bezahlt wird vor Ort; bei Routen mit Inlandsflug zahlen Sie das Flugticket im Voraus.</p>
<div class="cta-box"><p class="tr-trust-lead">Deutschsprachige Betreuung, Zahlung vor Ort, keine Anzahlung.</p><a class="cta-wa" href="{wa("mehrtägige Touren ab Hurghada")}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Unverbindlich anfragen</a></div>
</div>
<div class="card">
<h2>Welche Route passt zu wie vielen Tagen?</h2>
<p>Drei Tage reichen für Kairo mit der Weißen Wüste. Wer die Nilfahrt will, braucht mindestens sieben Tage, weil zwischen Assuan und Luxor drei bis sieben Nächte an Bord liegen. Zwei Wochen sind die Länge, in der Kairo, Wüste, Nil und Alexandria zusammenpassen.</p>
<p>Jede Route lässt sich in Länge und Reihenfolge anpassen. Sagen Sie bei der Anfrage Termin, Personenzahl und Hotel, dann bekommen Sie den Ablauf und den Preis für Ihre Gruppe.</p>
</div>
<div class="card"><h2>Alle vierzehn Routen</h2><div class="xsell-grid">{"".join(rows)}</div></div>
<div class="card">
<h2>Was bei allen Routen gleich ist</h2>
<ul class="clean">
<li>Abholung am Hotel und Rücktransfer, im Preis enthalten</li>
<li>Eigene Gruppe, eigenes Fahrzeug, keine fremden Mitreisenden</li>
<li>Deutschsprachige Reiseleitung, Sprache mit der Buchung bestätigt</li>
<li>Eintritte für die im Ablauf genannten Sehenswürdigkeiten</li>
<li>Zahlung erst vor Ort, keine Vorauszahlung</li>
</ul>
</div>
<div class="card faq">
<h2>Häufige Fragen</h2>
<details><summary>Wie lange sollte eine Ägypten-Rundreise dauern?</summary><p>Für Kairo und die Nilfahrt sind sieben bis zehn Tage sinnvoll, für Kairo, Wüste und Nil zehn bis zwölf. Zwei Wochen erlauben zusätzlich Alexandria und das Fayoum.</p></details>
<details><summary>Sind die Inlandsflüge enthalten?</summary><p>Ja, wo sie im Ablauf stehen. Internationale Flüge nach Ägypten sind nicht enthalten.</p></details>
<details><summary>Kann ich eine Route verkürzen?</summary><p>Ja. Jeder Tag weniger wird einzeln berechnet, sagen Sie bei der Anfrage, wie Sie es wollen.</p></details>
</div>
{CARD_GILT}
{CARD_ANFAHRT}
"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": title,
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"https://pyramidenreisen.eu/{SLUGS[r['id']]}.html", "name": r["h1"]} for i, r in enumerate(sorted(active_routes(), key=lambda x: x["ndays"]))]}
    lds = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + "\n</script>"
    return slug, fix_count(head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1), len(active_routes()))

def fix_count(page, n):
    w = {13: "dreizehn", 14: "vierzehn"}[n]
    page = page.replace("Vierzehn", w.capitalize()).replace("vierzehn", w)
    return page.replace("14 Routen", f"{n} Routen").replace("14 Reisen", f"{n} Reisen")

if __name__ == "__main__":
    written = []
    for r in active_routes():
        slug, page = render(r)
        open(slug + ".html", "w", encoding="utf-8").write(page)
        written.append(slug + ".html")
    slug, page = hub()
    open(slug + ".html", "w", encoding="utf-8").write(page)
    written.append(slug + ".html")
    print("\n".join(written))
