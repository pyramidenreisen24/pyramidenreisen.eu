#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the French version of the multi-day routes from Hurghada.
Skeleton: fr/excursion-privee-le-caire-deux-jours.html (same chrome, form and footer
as the other English trip pages). Numbers come from mehrtagestouren_data.py,
texts from mehrtagestouren_data_en.py."""
import re, json, sys, os, html
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mehrtagestouren_data import ROUTES, price_for, active_routes, HIDDEN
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
_WORT = {13: 'treize', 14: 'quatorze'}[len(active_routes())]
from mehrtagestouren_data_fr import FR as EN, HUB
try:
    from mehrtagestouren_data_en import EN as EN_TXT
    EN_SLUGS = {k: v["slug"] for k, v in EN_TXT.items()}
except Exception:
    EN_SLUGS = {}
try:
    from mehrtagestouren_data_ro import RO as RO_TXT
    RO_SLUGS = {k: v["slug"] for k, v in RO_TXT.items()}
except Exception:
    RO_SLUGS = {}
from mehrtagestouren import SLUGS as DE_SLUGS, PIC

SKEL = open("fr/excursion-privee-le-caire-deux-jours.html", encoding="utf-8").read()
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

CARD_BRING = card("À emporter")
def card_opt(h2, fallback=""):
    if ("<h2>" + h2) not in SKEL:
        return fallback
    try:
        return card(h2)
    except SystemExit:
        return fallback

CARD_RULES = card_opt("Ce qui s'applique chez nous", """<div class="card"><h2>Ce qui s'applique chez nous</h2><ul class="clean"><li>Le circuit est privé : votre groupe, votre véhicule, aucun autre voyageur.</li><li>La prise en charge à l'hôtel et le transfert retour sont inclus dans le prix.</li><li>La langue du guide est confirmée avec la réservation.</li><li>Ce qui n'est pas connu avec certitude est communiqué sur demande, avec confirmation avant la réservation.</li><li>Paiement sur place, sans acompte ; pour les circuits avec vols intérieurs, le billet d'avion est payé à l'avance.</li></ul></div>""")
CARD_TRANSFER = card_opt("Prise en charge", "")
FORM = SKEL[SKEL.find("<!-- buchung:v3 -->"):SKEL.find('<div class="card')] if False else None
# Formular: vom Marker bis zur Karte "Groups and families"
_fi = SKEL.find("<h2>Demande de réservation</h2>")
_fs = SKEL.rfind('<div class="card', 0, _fi)
_fn = SKEL.find('<div class="card', _fi)
FORM = SKEL[_fs:_fn]
FORM = FORM.replace("Accompagnement en allemand", "Accompagnement en français")

LINKS = ('<link rel="stylesheet" href="/brand.css?v=20261227-trust5">\n'
 '<link rel="icon" href="/favicon.ico" sizes="any">\n'
 '<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">\n'
 '<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">\n'
 '<link rel="manifest" href="/site.webmanifest">\n')

def eur(n):
    return f"{n:,.0f}".replace(",", ".")

def wa(txt):
    return "https://wa.me/201026134719?text=" + quote(f'Bonjour, je suis intéressé par "{txt}".', safe="")

def render(rid):
    r = next(x for x in ROUTES if x["id"] == rid)
    e = EN[rid]
    slug = e["slug"]
    url = f"https://pyramidenreisen.eu/fr/{slug}.html"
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
    has_flight = any(x.lower().startswith("vol") for x in e["incl"])
    ro_link = f'<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/{RO_SLUGS[rid]}.html">\n' if rid in RO_SLUGS else ""
    en_link = f'<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/{EN_SLUGS[rid]}.html">\n' if rid in EN_SLUGS else ""
    head = f"""<!DOCTYPE html>
<html lang="fr">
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
<meta property="og:locale" content="fr_FR">
{STYLES}
{''.join(LINKS)}
</head>"""
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else ""
    en_bar = f'<a href="/en/{EN_SLUGS[rid]}.html" hreflang="en" lang="en">EN</a>' if rid in EN_SLUGS else '<a href="/en/" hreflang="en" lang="en">EN</a>'
    ro_bar = f'<a href="/ro/{RO_SLUGS[rid]}.html" hreflang="ro" lang="ro">RO</a>' if rid in RO_SLUGS else '<a href="/ro/" hreflang="ro" lang="ro">RO</a>'
    langbar = ('<nav class="tr-langbar" aria-label="Langue"><div class="tr-langbar-in">'
               f'<a href="/{DE_SLUGS[rid]}.html" hreflang="de" lang="de">DE</a>{en_bar}'
               f'<a href="/fr/{slug}.html" hreflang="fr" lang="fr" aria-current="true">FR</a>'
               '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
               '<a href="/nl/" hreflang="nl" lang="nl">NL</a>'
               '<a href="/pl/" hreflang="pl" lang="pl">PL</a>'
               f'{ro_bar}'
               '<a href="/sv/" hreflang="sv" lang="sv">SV</a>'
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
        form = form.replace('<li>Paiement sur place, sans acompte</li>', "<li>Billet d'avion à l'avance, le reste sur place</li>")
    form = re.sub(r'data-tour="[^"]*"', f'data-tour="{html.escape(e["h1"])}"', form)
    form = form.replace('data-kind="135"', '')
    form = re.sub(r'<p class="br-kind">[^<]*</p>', '', form)
    form = re.sub(r'<p class="br-preis"><span class="br-ab">à partir de</span><strong>\d+ €</strong>',
                  f'<p class="br-preis"><span class="br-ab">à partir de</span><strong>{eur(price)} €</strong>', form)
    xs = []
    for x in r["xsell"]:
        o = next((y for y in ROUTES if y["id"] == x), None)
        if x in HIDDEN:
            continue
        if not o or o["id"] not in EN:
            continue
        xs.append(f'<a class="xsell-card" href="/fr/{EN[o["id"]]["slug"]}.html">' + PIC.format(i=o["img"], a=html.escape(EN[o["id"]]["hero_alt"])) +
                  f'<div class="xsell-b"><h3>{html.escape(EN[o["id"]]["h1"])}</h3><p class="xsell-price">à partir de {eur(price_for(o["id"]))} € par personne · {o["ndays"]} jours</p></div></a>')
    xs.append(f'<a class="xsell-card" href="/fr/{HUB["slug"]}.html"><div class="xsell-b"><h3>Tous les circuits de plusieurs jours depuis Hurghada</h3><p class="xsell-price">{_WORT} circuits de 3 à 16 jours</p></div></a>')
    zahlung = ("Pour les vols intérieurs, vous payez le billet d'avion à l'avance, le reste sur place. Annulation gratuite jusqu'à 48 heures avant la prise en charge, ensuite selon le barème de nos <a href=\"/fr/annulation.html\">conditions d'annulation</a>."
               if has_flight else
               "Paiement sur place, sans acompte. Annulation gratuite jusqu'à 48 heures avant la prise en charge, ensuite selon le barème de nos <a href=\"/fr/annulation.html\">conditions d'annulation</a>.")
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/fr/">Accueil</a></li><li><a href="/fr/{HUB['slug']}.html">Circuits de plusieurs jours</a></li><li aria-current="page">{html.escape(e['h1'].split(':')[0])}</li></ol></nav>
<h1>{html.escape(e['h1'])}</h1>
<div class="card hero">
<picture><source srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="{hero}-480.webp 480w, {hero}-720.webp 720w, {hero}-960.webp 960w, {hero}.webp 1200w" sizes="(max-width: 700px) 340px, 480px" src="{hero}.webp" width="760" height="219" alt="{html.escape(e['hero_alt'])}" loading="lazy"></picture>
<p class="price-note"><b>Prise en charge :</b> à votre hôtel à Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay et Safaga. Incluse dans le prix, avec le transfert retour.<br><b>Enfants :</b> prix sur demande, confirmation avant la réservation.<br><b>Familles et groupes :</b> nous établissons un prix de groupe, indiquez-nous le nombre de voyageurs avec la demande.</p>
<div class="facts">{facts}</div>
<p class="price-link"><a href="#buchung">Calculer le prix</a></p>
<div class="cta-box"><p class="tr-trust-lead">Accompagnement en français, paiement sur place, sans acompte.</p>
<a class="cta-wa" href="{wa(e['h1'])}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Demander sans engagement</a>
</div>
</div>
{form}
<div class="card">
<h2>La route en un coup d'œil</h2>
{intro}
<p><b>Prix :</b> à partir de {eur(price)} € par personne. Le prix s'entend par personne en chambre double et dépend des dates et du nombre de voyageurs ; le prix définitif figure dans la confirmation.</p>
</div>
<div class="card">
<h2>Le déroulement du voyage</h2>
{''.join(days)}
</div>
<div class="card">
<h2>Inclus dans le prix</h2>
<ul class="clean">{incl}</ul>
<h3 style="margin-top:22px;">Non inclus dans le prix</h3>
<ul>{excl}</ul>
</div>
<div class="card">
<h2>Prix</h2>
<p style="font-size:1.5rem;font-weight:700;color:#0b3a5a;margin:6px 0 10px">à partir de {eur(price)} € par personne</p>
<p>{r['ndays']} jours, {r['nights']} nuits. Le prix s'entend par personne en chambre double. Pour les chambres individuelles, les familles et les groupes, le prix est sur demande, avec confirmation avant la réservation. La prise en charge à l'hôtel est incluse, également à El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay et Safaga.</p>
<p>{zahlung}</p>
</div>
<div class="card">
<h2>Bon à savoir</h2>
<h3>Hôtels</h3>
<p>Vous logez à l'hôtel avec petit-déjeuner, et en cabine double en pension complète sur le Nil. La catégorie et le nom de chaque hôtel sont sur demande ; ils figurent dans la confirmation avant la réservation.</p>
<h3>Vols</h3>
<p>Les vols intérieurs sont inclus lorsqu'ils figurent au programme. Les vols internationaux vers l'Égypte sont à réserver de votre côté ; nous indiquons les liaisons adaptées sur demande.</p>
<h3>Accompagnement</h3>
<p>Le voyage est assuré par nos partenaires au Caire, à Louxor et à Assouan. La langue est confirmée avec la réservation.</p>
<h3>Visa et entrée</h3>
<p>Un visa est nécessaire pour l'Égypte, en ligne ou à l'arrivée. Il n'est pas inclus dans le prix.</p>
</div>
<div class="card">
<h2>Pourquoi cette route</h2>
<p>{html.escape(e['why'])}</p>
</div>
<div class="card faq">
<h2>Questions fréquentes</h2>
{faq}
</div>
{CARD_BRING}
{CARD_RULES}
<div class="card"><h2>Autres circuits de plusieurs jours</h2><div class="xsell-grid">{''.join(xs)}</div></div>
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
        rows.append(f'<a class="xsell-card" href="/fr/{e["slug"]}.html">' + PIC.format(i=r["img"], a=html.escape(e["hero_alt"])) +
                    f'<div class="xsell-b"><h3>{html.escape(e["h1"])}</h3><p class="xsell-price">à partir de {eur(price_for(r["id"]))} € par personne · {r["ndays"]} jours</p></div></a>')
    url = f"https://pyramidenreisen.eu/fr/{HUB['slug']}.html"
    head = f"""<!DOCTYPE html>
<html lang="fr">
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
<meta property="og:locale" content="fr_FR">
{STYLES}
{''.join(LINKS)}
</head>"""
    langbar = ('<nav class="tr-langbar" aria-label="Langue"><div class="tr-langbar-in">'
               '<a href="/mehrtagestouren-hurghada.html" hreflang="de" lang="de">DE</a>'
               '<a href="/en/multi-day-tours-hurghada.html" hreflang="en" lang="en">EN</a>'
               f'<a href="/fr/{HUB["slug"]}.html" hreflang="fr" lang="fr" aria-current="true">FR</a>'
               '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
               '<a href="/nl/" hreflang="nl" lang="nl">NL</a>'
               '<a href="/pl/" hreflang="pl" lang="pl">PL</a>'
               '<a href="/ro/excursii-mai-multe-zile-hurghada.html" hreflang="ro" lang="ro">RO</a>'
               '<a href="/sv/" hreflang="sv" lang="sv">SV</a>'
               '</div></nav>')
    chrome = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar, CHROME_TOP, flags=re.S)
    main = f"""<main class="tour container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/fr/">Accueil</a></li><li><a href="/fr/excursions-hurghada.html">Excursions depuis Hurghada</a></li><li aria-current="page">Circuits de plusieurs jours</li></ol></nav>
<h1>{html.escape(HUB['h1'])}</h1>
<div class="card hero">
<p class="price-note"><b>Prise en charge :</b> à votre hôtel à Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay et Safaga, incluse dans le prix.</p>
<div class="facts"><div class="fact"><b>14 circuits</b>de 3 à 16 jours</div><div class="fact"><b>à partir de 390 €</b>par personne</div><div class="fact"><b>Privé</b>votre propre groupe</div><div class="fact"><b>Sans acompte</b>paiement sur place</div></div>
<p class="price-note">Chaque circuit est privé : uniquement votre groupe et votre propre véhicule. Le paiement se fait sur place ; pour les circuits avec vols intérieurs, vous payez le billet d'avion à l'avance.</p>
<div class="cta-box"><p class="tr-trust-lead">Accompagnement en français, paiement sur place, sans acompte.</p><a class="cta-wa" href="{wa('circuits de plusieurs jours depuis Hurghada')}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Demander sans engagement</a></div>
</div>
<div class="card"><h2>Quel circuit pour combien de jours ?</h2><p>{html.escape(HUB['why'])}</p><p>Chaque circuit peut être adapté en durée et en ordre. Indiquez-nous les dates, le nombre de voyageurs et l'hôtel avec la demande, et vous recevez le programme et le prix pour votre groupe.</p></div>
<div class="card"><h2>Tous les quatorze circuits</h2><div class="xsell-grid">{''.join(rows)}</div></div>
<div class="card"><h2>Ce que tous les circuits ont en commun</h2><ul class="clean">
<li>Prise en charge à l'hôtel et transfert retour, inclus dans le prix</li>
<li>Votre propre groupe, votre propre véhicule, aucun autre voyageur</li>
<li>Guide francophone, langue confirmée avec la réservation</li>
<li>Billets d'entrée pour les sites cités au programme</li>
<li>Paiement sur place, sans acompte</li></ul></div>
<div class="card faq"><h2>Questions fréquentes</h2>
<details><summary>Combien de jours prévoir pour un circuit en Égypte ?</summary><p>Sept à dix jours pour Le Caire et le Nil, dix à douze pour Le Caire, le désert et le Nil. Deux semaines permettent en plus Alexandrie et le Fayoum.</p></details>
<details><summary>Les vols intérieurs sont-ils inclus ?</summary><p>Oui, lorsqu'ils figurent au programme. Les vols internationaux vers l'Égypte ne sont pas inclus.</p></details>
<details><summary>Peut-on raccourcir un circuit ?</summary><p>Oui. Chaque jour en moins est facturé séparément ; indiquez-nous avec la demande comment vous le souhaitez.</p></details></div>
{CARD_RULES}
{CARD_TRANSFER}
"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": HUB["h1"],
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"https://pyramidenreisen.eu/en/{EN[r['id']]['slug']}.html", "name": EN[r["id"]]["h1"]} for i, r in enumerate(sorted(active_routes(), key=lambda x: x["ndays"]))]}
    lds = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + "\n</script>"
    return HUB["slug"], fix_count(head + "\n<body>\n" + chrome + main + FOOTER.replace("</body>", lds + "\n</body>", 1), len(active_routes()))

def fix_count(page, n):
    w = {13: "treize", 14: "quatorze"}[n]
    page = page.replace("Quatorze", w.capitalize()).replace("quatorze", w)
    return page.replace("14 circuits", f"{n} circuits")

if __name__ == "__main__":
    out = []
    for r in active_routes():
        slug, page = render(r["id"])
        open("fr/" + slug + ".html", "w", encoding="utf-8").write(page)
        out.append("fr/" + slug + ".html")
    slug, page = hub()
    open("fr/" + slug + ".html", "w", encoding="utf-8").write(page)
    out.append("fr/" + slug + ".html")
    print("\n".join(out))
