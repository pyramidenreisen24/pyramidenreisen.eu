#!/usr/bin/env python3
"""Baut die Flughafentransfer-Uebersicht in den sieben Nicht-Deutsch-Sprachen
und die beiden Streckenseiten, die es bisher nur auf Deutsch gab
(EN Hurghada Stadt, RO Hurghada Stadt).

Preise: die Preise der deutschen Seite (Entscheidung des Nutzers vom 27.12.2026:
jeweils der niedrigste Preis der vier Anbieter), auf den rumaenischen Seiten
5 Prozent darunter, auf ganze Zahlen gerundet (Site-Regel).

Vorlage je Sprache: die private Buggy-Seite derselben Sprache, weil sie Kopf,
Fusszeile, mobiler Leiste und das Buchungsformular (data-einheit="fahrzeug")
schon uebersetzt mitbringt.

Aufruf:
    python3 _build/transfers_sprachen.py
"""
import os, re, json, importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'

HUBS = {
    'de': '/flughafentransfer.html',
    'en': '/en/airport-transfer-hurghada.html',
    'fr': '/fr/transfert-aeroport-hurghada.html',
    'hu': '/hu/repuloteri-transzfer-hurgada.html',
    'nl': '/nl/luchthavenvervoer-hurghada.html',
    'pl': '/pl/transfer-lotnisko-hurghada.html',
    'ro': '/ro/transfer-aeroport-hurghada.html',
    'sv': '/sv/flygplatstransfer-hurghada.html',
}
HOME = {'de': '/', 'en': '/en/', 'fr': '/fr/', 'hu': '/hu/', 'nl': '/nl/', 'pl': '/pl/', 'ro': '/ro/', 'sv': '/sv/'}
TEMPLATE = {
    'en': 'en/buggy-makadi-private.html',
    'fr': 'fr/buggy-makadi-prive.html',
    'hu': 'hu/buggy-makadi-privat.html',
    'nl': 'nl/buggy-makadi-prive.html',
    'pl': 'pl/buggy-makadi-prywatnie.html',
    'ro': 'ro/buggy-makadi-privat.html',
    'sv': 'sv/buggy-makadi-privat.html',
}
OGLOCALE = {'en': 'en_GB', 'fr': 'fr_FR', 'hu': 'hu_HU', 'nl': 'nl_NL', 'pl': 'pl_PL', 'ro': 'ro_RO', 'sv': 'sv_SE'}
TABLE_H = {'en': 'All routes and prices', 'fr': 'Toutes les liaisons et les prix', 'hu': 'Minden útvonal és ár',
           'nl': 'Alle routes en prijzen', 'pl': 'Wszystkie trasy i ceny', 'ro': 'Toate rutele și prețurile',
           'sv': 'Alla sträckor och priser'}
BAR_BTN = {'en': 'Send request', 'fr': 'Envoyer la demande', 'hu': 'Kérés küldése', 'nl': 'Aanvraag sturen',
           'pl': 'Wyślij zapytanie', 'ro': 'Trimite cererea', 'sv': 'Skicka förfrågan'}
WA = {'de': '201026134719', 'en': '201281758065', 'fr': '201281758065', 'hu': '201281758065',
      'nl': '201281758065', 'pl': '201281758065', 'ro': '201281758065', 'sv': '201281758065'}
WA_TEXT = {
    'en': 'Hello%2C%20I%20would%20like%20to%20request%20an%20airport%20transfer%20from%20Hurghada.',
    'fr': 'Bonjour%2C%20je%20souhaite%20demander%20un%20transfert%20depuis%20l%27a%C3%A9roport%20de%20Hurghada.',
    'hu': 'Szia%2C%20rep%C3%BCl%C5%91t%C3%A9ri%20transzfert%20szeretn%C3%A9k%20k%C3%A9rni%20Hurghad%C3%A1b%C3%B3l.',
    'nl': 'Hallo%2C%20ik%20wil%20graag%20luchthavenvervoer%20vanaf%20Hurghada%20aanvragen.',
    'pl': 'Dzie%C5%84%20dobry%2C%20chcia%C5%82bym%20zam%C3%B3wi%C4%87%20transfer%20z%20lotniska%20w%20Hurghadzie.',
    'ro': 'Bun%C4%83%2C%20a%C8%99%20dori%20un%20transfer%20de%20la%20aeroportul%20Hurghada.',
    'sv': 'Hej%2C%20jag%20vill%20boka%20flygplatstransfer%20fr%C3%A5n%20Hurghada.',
}

# slug, DE-Name, PKW, Van, deutsche Streckenseite (oder '')
ROUTES = [
    ('hurghada-stadt', 'Hurghada Stadt', 15, 20, 'transfer-hurghada.html'),
    ('el-gouna', 'El Gouna', 18, 25, 'transfer-el-gouna.html'),
    ('makadi-bay', 'Makadi Bay', 21, 30, 'transfer-makadi-bay.html'),
    ('sahl-hasheesh', 'Sahl Hasheesh', 15, 23, 'transfer-sahl-hasheesh.html'),
    ('soma-bay', 'Soma Bay', 20, 30, 'transfer-soma-bay.html'),
    ('safaga', 'Safaga', 22, 30, 'transfer-safaga.html'),
    ('el-quseir', 'El Quseir', 50, 59, 'transfer-el-quseir.html'),
    ('port-ghalib', 'Port Ghalib', 85, 95, 'transfer-port-ghalib.html'),
    ('marsa-alam', 'Marsa Alam', 70, 77, 'transfer-marsa-alam.html'),
    ('luxor', 'Luxor', 95, 126, 'transfer-luxor.html'),
    ('kairo', 'Kairo', 125, 153, 'transfer-kairo.html'),
]

STYLE = """<style>
.tf-tab{width:100%;border-collapse:collapse;margin:14px 0 6px;font-size:15px}
.tf-tab th,.tf-tab td{text-align:left;padding:11px 12px;border-bottom:1px solid #e3ecf5;vertical-align:top}
.tf-tab thead th{font-size:13px;color:#5a7a8c;font-weight:600;border-bottom:1px solid #cddced}
.tf-tab td b{color:#0b3a5a;font-size:17px;white-space:nowrap}
.tf-tab td small{display:block;color:#5a7a8c;font-size:12px;line-height:1.35}
.tf-tab a{color:#0b3a5a;font-weight:600}
.tf-tab tbody tr:hover{background:#f7fcff}
.tf-note{font-size:14px;color:#33566f;margin:6px 0 0}
@media(max-width:700px){
  .tf-tab,.tf-tab thead,.tf-tab tbody,.tf-tab tr,.tf-tab td{display:block;width:100%}
  .tf-tab thead{display:none}
  .tf-tab tr{border:1px solid #e3ecf5;border-radius:12px;margin:0 0 12px;padding:4px 0;background:#fff}
  .tf-tab td{border:0;padding:6px 14px}
  .tf-tab td[data-label]::before{content:attr(data-label);display:block;font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:#7d95a6}
  .tf-tab td:first-child{padding-top:12px;font-size:17px}
  .tf-tab td:first-child::before{display:none}
}
</style>"""


def preis(lang, wert):
    if lang != 'ro':
        return wert
    return int(wert * 0.95 + 0.5)


def hreflang_block(lang):
    zeilen = []
    for L in ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']:
        zeilen.append('<link rel="alternate" hreflang="%s" href="%s%s">' % (L, BASE, HUBS[L]))
    zeilen.append('<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, HUBS['de']))
    return '\n'.join(zeilen)


def lds(*objekte):
    return ''.join('<script type="application/ld+json">%s</script>\n'
                   % json.dumps(o, ensure_ascii=False) for o in objekte)


def kopf(head, lang, titel, desc, pfad):
    url = BASE + pfad
    n = 0

    def rep(muster, ersatz, text):
        nonlocal n
        neu, k = re.subn(muster, lambda m: ersatz, text, count=1, flags=re.S)
        if k != 1:
            raise SystemExit('Kopf-Muster nicht gefunden (%s): %s' % (lang, muster))
        n += 1
        return neu

    head = rep(r'<title>.*?</title>', '<title>%s</title>' % titel, head)
    head = rep(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc, head)
    head = rep(r'(<link rel="alternate" hreflang="de".*?hreflang="x-default"[^>]*>)', hreflang_block(lang), head)
    head = rep(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, head)
    head = rep(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, head)
    head = rep(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc, head)
    head = rep(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="website">', head)
    head = rep(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, head)
    head = rep(r'<meta property="og:locale" content="[^"]*">', '<meta property="og:locale" content="%s">' % OGLOCALE[lang], head)
    head = rep(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, head)
    head = rep(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % desc, head)
    # Bild: das Transfer-Bild der deutschen Seite
    head = re.sub(r'\s*<meta property="og:image(:width|:height|:type|:alt)?"[^>]*>', '', head)
    head = re.sub(r'\s*<meta name="twitter:image(:alt)?"[^>]*>', '', head)
    bild = ('\n<meta property="og:image" content="%s/images/eigene-fotos/transfer-vans.jpg">'
            '\n<meta property="og:image:width" content="720">'
            '\n<meta property="og:image:height" content="417">'
            '\n<meta property="og:image:type" content="image/jpeg">'
            '\n<meta property="og:image:alt" content="%s">'
            '\n<meta name="twitter:image" content="%s/images/eigene-fotos/transfer-vans.jpg">') % (
        BASE, desc[:120].replace('"', '&quot;'), BASE)
    head = head.replace('<meta name="twitter:card"', bild + '\n<meta name="twitter:card"', 1)
    # keine fremden ld+json-Bloecke mitschleppen
    head = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', head)
    if 'class="tf-tab"' not in head:
        head = head.replace('</head>', STYLE + '\n</head>', 1)
    return head


def langbar(lang):
    teile = []
    for L in ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']:
        cur = ' aria-current="true"' if L == lang else ''
        teile.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (HUBS[L], L, L, cur, L.upper()))
    return '<nav class="tr-langbar" aria-label="Language"><div class="tr-langbar-in">%s</div></nav>' % ''.join(teile)


def formular(tpl, lang, tour, minpreis, ziel_label):
    m = re.search(r'(?s)<form class="tr-form".*?</form>', tpl)
    if not m:
        raise SystemExit('kein Formular in der Vorlage: %s' % lang)
    f = m.group(0)
    f = re.sub(r'data-preis="[^"]*"', 'data-preis="%d"' % minpreis, f, count=1)
    f = re.sub(r'data-tour="[^"]*"', 'data-tour="%s"' % tour.replace('"', '&quot;'), f, count=1)
    f2, k = re.subn(r'(<label>)([^<>]+)(<select name="abholort">)', lambda mm: mm.group(1) + ziel_label + mm.group(3), f, count=1)
    if k != 1:
        raise SystemExit('Ziel-Feld im Formular nicht gefunden: %s' % lang)
    return f2


def tabelle(lang, t, city):
    kopfzeile = ''.join('<th>%s</th>' % x for x in t['th'])
    zeilen = []
    for i, (slug, de_name, pkw, van, _datei) in enumerate(ROUTES):
        p, v = preis(lang, pkw), preis(lang, van)
        name = t['names'][i]
        if i == 0 and city:
            name = '<a href="%s">%s</a>' % (city, name)
        zeilen.append('<tr>\n<td>%s<small>%s</small></td>\n<td data-label="%s">%s</td>\n'
                      '<td data-label="%s"><b>%d &euro;</b></td>\n<td data-label="%s"><b>%d &euro;</b></td>\n</tr>'
                      % (name, t['descs'][i], t['th'][1], t['durs'][i], t['th'][2], p, t['th'][3], v))
    return ('<table class="tf-tab">\n<thead><tr>%s</tr></thead>\n<tbody>\n%s\n</tbody></table>'
            % (kopfzeile, '\n'.join(zeilen)))


def baue(lang):
    t = importlib.import_module('tr_' + lang).L
    pfad = HUBS[lang]
    datei = pfad.lstrip('/')
    tpl = open(TEMPLATE[lang], encoding='utf-8').read()
    head0 = tpl[:tpl.index('<body>')]
    kopf_html = tpl[tpl.index('<body>'):tpl.index('<main')]
    rest = tpl[tpl.index('</main>') + 7:]

    minpreis = min(preis(lang, r[2]) for r in ROUTES)
    city = t['city']
    ziel = lambda s: s.replace('{min}', str(minpreis)).replace('{hp}', str(preis(lang, 15))).replace('{hv}', str(preis(lang, 20)))

    facts = ''.join('<div class="fact"><b>%s</b>%s</div>' % (ziel(a), ziel(b)) for a, b in t['facts'])
    faq_html = ''.join('<h3>%s</h3><p>%s</p>' % (ziel(q), ziel(a)) for q, a in t['faq'])
    schritte = ''.join('<li>%s</li>' % s for s in t['steps'])
    inhalt = ''.join('<li>%s</li>' % s for s in t['incl'])
    rel = ''.join('<li><a href="%s">%s</a></li>' % (u, txt) for txt, u in t['rel'])
    wa = 'https://wa.me/%s?text=%s' % (WA[lang], WA_TEXT[lang])

    main = '''<main id="main" class="container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="%(home)s">%(homelabel)s</a></li><li aria-current="page">%(crumb)s</li></ol></nav>
<h1>%(h1)s</h1>
<p>%(lead)s</p>

<div class="card"><div class="facts">
%(facts)s
</div></div>

<div class="card">
<h2>%(table_h)s</h2>
%(tabelle)s
<p class="tf-note">%(note)s</p>
</div>

<div class="card booking-request" id="buchung">
<h2>%(form_h)s</h2>
<p class="tf-note">%(form_note)s</p>
%(form)s
</div>

<div class="card">
<h2>%(steps_h)s</h2>
<ol>
%(schritte)s
</ol>
</div>

<div class="card">
<h2>%(incl_h)s</h2>
<ul>
%(inhalt)s
</ul>
<p>%(excl)s</p>
</div>

<div class="card faq">
<h2>%(faq_h)s</h2>
%(faq)s
</div>

<div class="card"><div class="cta-box"><a class="cta-wa" href="%(wa)s" target="_blank" rel="noopener noreferrer">%(cta)s</a></div>
<p class="tf-note">%(cta_note)s</p></div>

<div class="card"><h2>%(rel_h)s</h2><ul>
%(rel)s
</ul></div>
</main>''' % {
        'home': HOME[lang], 'homelabel': t['home'], 'crumb': t['crumb'], 'h1': t['h1'], 'lead': t['lead'],
        'facts': facts, 'table_h': TABLE_H[lang], 'tabelle': tabelle(lang, t, city), 'note': t['note'],
        'form_h': t['form_h'], 'form_note': t['form_note'],
        'form': formular(tpl, lang, t['tour'], minpreis, t['form_dest']),
        'steps_h': t['steps_h'], 'schritte': schritte, 'incl_h': t['incl_h'], 'inhalt': inhalt, 'excl': t['excl'],
        'faq_h': t['faq_h'], 'faq': faq_html, 'wa': wa, 'cta': t['cta'], 'cta_note': t['cta_note'],
        'rel_h': t['rel_h'], 'rel': rel}

    # Rest: Fusszeile und Skripte behalten, fremde ld+json raus, Leiste anpassen
    rest = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', rest)
    rest, k = re.subn(r'(<span class="tr-bar-p">)[^<]*(</span>)', lambda m: m.group(1) + ziel(t['bar_p']) + m.group(2), rest, count=1)
    if k != 1:
        raise SystemExit('tr-bar-p nicht gefunden: %s' % lang)
    rest, k = re.subn(r'(<span class="tr-bar-s">)[^<]*(</span>)', lambda m: m.group(1) + ziel(t['bar_s']) + m.group(2), rest, count=1)
    if k != 1:
        raise SystemExit('tr-bar-s nicht gefunden: %s' % lang)
    rest, k = re.subn(r'href="https://wa\.me/[^"]*"(\s+class="whatsapp-button tr-bar-wa")', lambda m: 'href="%s"%s' % (wa, m.group(1)), rest, count=1)
    if k != 1:
        raise SystemExit('tr-bar WhatsApp-Link nicht gefunden: %s' % lang)
    rest, k = re.subn(r'(<a class="tr-bar-b" href="#buchung">)[^<]*(</a>)', lambda m: m.group(1) + BAR_BTN[lang] + m.group(2), rest, count=1)
    if k != 1:
        raise SystemExit('tr-bar-b nicht gefunden: %s' % lang)

    # Kopf und Leiste
    head = kopf(head0, lang, t['title'], t['desc'], pfad)
    kopf_html, k = re.subn(r'(?s)<nav class="tr-langbar".*?</nav>', lambda m: langbar(lang), kopf_html, count=1)
    if k != 1:
        raise SystemExit('langbar nicht gefunden: %s' % lang)

    angebote = []
    for i, (slug, de_name, pkw, van, _d) in enumerate(ROUTES):
        for bez, wert in (('PKW', pkw), ('Van', van)):
            angebote.append({"@type": "Offer", "name": "%s %s, %s" % (t['names'][i], bez, t['crumb']),
                             "price": str(preis(lang, wert)), "priceCurrency": "EUR",
                             "itemOffered": {"@type": "Service", "name": "%s - %s" % (t['tour'], t['names'][i])}})
    service = {"@context": "https://schema.org", "@type": "Service", "name": t['tour'],
               "serviceType": t['crumb'],
               "provider": {"@type": "TravelAgency", "name": "Pyramiden Reisen EU", "url": BASE + "/",
                            "telephone": "+20 102 613 4719", "legalName": "Pyramiden Reisen EU"},
               "areaServed": "Hurghada", "url": BASE + pfad,
               "offers": {"@type": "OfferCatalog", "name": t['tour'], "itemListElement": angebote}}
    faqld = {"@context": "https://schema.org", "@type": "FAQPage",
             "mainEntity": [{"@type": "Question", "name": ziel(q), "acceptedAnswer": {"@type": "Answer", "text": ziel(a)}}
                            for q, a in t['faq']]}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t['home'], "item": BASE + HOME[lang]},
        {"@type": "ListItem", "position": 2, "name": t['crumb'], "item": BASE + pfad}]}

    seite = head + kopf_html + main + rest
    seite = seite.replace('</body>', lds(service, faqld, crumb) + '</body>', 1)
    open(datei, 'w', encoding='utf-8').write(seite)
    return datei


def streckenseite(lang, titel, desc, h1, lead, note, faq, t):
    """EN/RO Hurghada-Stadt: gleiche Preise wie die deutsche Streckenseite."""
    pfad = '/en/hurghada-private-transfer.html' if lang == 'en' else '/ro/transfer-hurghada.html'
    datei = pfad.lstrip('/')
    tpl = open(TEMPLATE[lang], encoding='utf-8').read()
    head0 = tpl[:tpl.index('<body>')]
    kopf_html = tpl[tpl.index('<body>'):tpl.index('<main')]
    rest = tpl[tpl.index('</main>') + 7:]
    p, v = preis(lang, 15), preis(lang, 20)
    faq_html = ''.join('<h3>%s</h3><p>%s</p>' % (q.replace('{p}', str(p)).replace('{v}', str(v)),
                                                a.replace('{p}', str(p)).replace('{v}', str(v))) for q, a in faq)
    main = '''<main id="main" class="container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="%(home)s">%(homelabel)s</a></li><li><a href="%(hub)s">%(crumb)s</a></li><li aria-current="page">%(h1)s</li></ol></nav>
<h1>%(h1)s</h1>
<p>%(lead)s</p>

<div class="card"><div class="facts">
<div class="fact"><b>%(p)d &euro;</b>%(f1)s</div>
<div class="fact"><b>%(v)d &euro;</b>%(f2)s</div>
<div class="fact"><b>%(f4)s</b>%(f5)s</div>
</div></div>

<div class="card booking-request" id="buchung">
<h2>%(form_h)s</h2>
<p class="tf-note">%(form_note)s</p>
%(form)s
</div>

<div class="card faq">
<h2>%(faq_h)s</h2>
%(faq)s
</div>

<div class="card"><div class="cta-box"><a class="cta-wa" href="%(wa)s" target="_blank" rel="noopener noreferrer">%(cta)s</a></div>
<p class="tf-note">%(cta_note)s</p></div>

<div class="card"><h2>%(rel_h)s</h2><ul><li><a href="%(hub)s">%(crumb)s</a></li>%(rel)s</ul></div>
</main>''' % {
        'home': HOME[lang], 'homelabel': t['home'], 'hub': HUBS[lang], 'crumb': t['crumb'], 'h1': h1,
        'lead': lead, 'p': p, 'v': v, 'f1': t['facts'][0][1], 'f2': t['facts'][0][1], 'f3': t['durs'][0],
        'f4': t['facts'][3][0], 'f5': t['facts'][3][1],
        'form_h': t['form_h'], 'form_note': t['form_note'],
        'form': formular(tpl, lang, h1, p, t['form_dest']),
        'faq_h': t['faq_h'], 'faq': faq_html, 'wa': 'https://wa.me/%s?text=%s' % (WA[lang], WA_TEXT[lang]),
        'cta': t['cta'], 'cta_note': t['cta_note'], 'rel_h': t['rel_h'],
        'rel': ''.join('<li><a href="%s">%s</a></li>' % (u, x) for x, u in t['rel'])}
    rest = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', rest)
    rest, k = re.subn(r'(<span class="tr-bar-p">)[^<]*(</span>)', lambda m: m.group(1) + t['bar_p'].replace('{min}', str(p)) + m.group(2), rest, count=1)
    rest, k2 = re.subn(r'(<span class="tr-bar-s">)[^<]*(</span>)', lambda m: m.group(1) + t['bar_s'] + m.group(2), rest, count=1)
    rest, k3 = re.subn(r'href="https://wa\.me/[^"]*"(\s+class="whatsapp-button tr-bar-wa")', lambda m: 'href="https://wa.me/%s?text=%s"%s' % (WA[lang], WA_TEXT[lang], m.group(1)), rest, count=1)
    rest, k4 = re.subn(r'(<a class="tr-bar-b" href="#buchung">)[^<]*(</a>)', lambda m: m.group(1) + BAR_BTN[lang] + m.group(2), rest, count=1)
    if min(k, k2, k3, k4) != 1:
        raise SystemExit('Leiste unvollstaendig: %s' % lang)
    head = kopf(head0, lang, titel, desc, pfad)
    head, k = re.subn(r'(?s)<link rel="alternate" hreflang="de"[^>]*>.*?hreflang="x-default"[^>]*>',
                      lambda m: hreflang_stadt(), head, count=1)
    if k != 1:
        raise SystemExit('Alternates der Streckenseite nicht ersetzt: %s' % lang)
    kopf_html, k = re.subn(r'(?s)<nav class="tr-langbar".*?</nav>', lambda m: langbar_stadt(lang), kopf_html, count=1)
    service = {"@context": "https://schema.org", "@type": "Service", "name": h1, "serviceType": t['crumb'],
               "provider": {"@type": "TravelAgency", "name": "Pyramiden Reisen EU", "url": BASE + "/",
                            "telephone": "+20 102 613 4719", "legalName": "Pyramiden Reisen EU"},
               "areaServed": "Hurghada", "url": BASE + pfad,
               "offers": {"@type": "OfferCatalog", "name": h1, "itemListElement": [
                   {"@type": "Offer", "name": h1 + ' - PKW', "price": str(p), "priceCurrency": "EUR",
                    "itemOffered": {"@type": "Service", "name": h1}},
                   {"@type": "Offer", "name": h1 + ' - Van', "price": str(v), "priceCurrency": "EUR",
                    "itemOffered": {"@type": "Service", "name": h1}}]}}
    faqld = {"@context": "https://schema.org", "@type": "FAQPage",
             "mainEntity": [{"@type": "Question", "name": q.replace('{p}', str(p)).replace('{v}', str(v)),
                             "acceptedAnswer": {"@type": "Answer", "text": a.replace('{p}', str(p)).replace('{v}', str(v))}}
                            for q, a in faq]}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t['home'], "item": BASE + HOME[lang]},
        {"@type": "ListItem", "position": 2, "name": t['crumb'], "item": BASE + HUBS[lang]},
        {"@type": "ListItem", "position": 3, "name": h1, "item": BASE + pfad}]}
    seite = head + kopf_html + main + rest
    seite = seite.replace('</body>', lds(service, faqld, crumb) + '</body>', 1)
    open(datei, 'w', encoding='utf-8').write(seite)
    return datei


# --- Streckenseiten Hurghada Stadt in EN und RO -----------------------------
# Sie zeigen dieselben Preise wie transfer-hurghada.html (15 / 20 €), in RO
# 5 Prozent darunter (14 / 19 €). Vorher stand dort "Best Price on Request"
# bzw. "14 € pro Person", was beides nicht zu den Streckenseiten passte.

STADT_PFAD = {'de': '/transfer-hurghada.html', 'en': '/en/hurghada-private-transfer.html',
              'ro': '/ro/transfer-hurghada.html'}


def hreflang_stadt():
    zeilen = ['<link rel="alternate" hreflang="%s" href="%s%s">' % (L, BASE, STADT_PFAD[L])
              for L in ['de', 'en', 'ro']]
    zeilen.append('<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, STADT_PFAD['de']))
    return '\n'.join(zeilen)


def langbar_stadt(lang):
    teile = []
    for L in ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']:
        href = STADT_PFAD.get(L, HOME[L])
        cur = ' aria-current="true"' if L == lang else ''
        teile.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (href, L, L, cur, L.upper()))
    return '<nav class="tr-langbar" aria-label="Language"><div class="tr-langbar-in">%s</div></nav>' % ''.join(teile)


STADT = {
    'en': {
        'titel': 'Hurghada airport transfer: 15 € by car, 20 € by van',
        'desc': 'Private transfer between Hurghada airport (HRG) and hotels in Hurghada city: 15 € for a car up to 3 people, 20 € for a van up to 8 people, per vehicle and per trip. Child seat free, driver with a name sign, payment on site.',
        'h1': 'Hurghada airport transfer',
        'lead': 'From Hurghada airport (HRG) to your hotel in the city, any arrival time, also at night. 15 € for a car up to 3 people, 20 € for a van up to 8 people, per vehicle and per trip, not per person. The return to the airport costs the same. Child seat free, the driver waits at the exit with your name sign, you pay on site.',
        'note': '',
        'faq': [['What does the transfer cost?', 'A car up to 3 people {p} €, a van up to 8 people {v} €, per vehicle and per trip. The return to the airport costs the same.'],
                ['Is the price per person?', 'No, per vehicle. With three people in the car each pays about {p} € divided by three, not {p} € each.'],
                ['Is a child seat included?', 'Yes, child seat or booster costs nothing. Tell us the ages of the children when you ask.'],
                ['Where does the driver wait?', 'At the exit of the arrivals hall with a sign with your name, also when the flight is delayed.'],
                ['We are going to El Gouna, Makadi or Marsa Alam.', 'Then another route applies. All eleven routes with prices are on the overview page.']],
    },
    'ro': {
        'titel': 'Transfer aeroport Hurghada: 14 € cu mașina, 19 € cu vanul',
        'desc': 'Transfer privat între aeroportul Hurghada (HRG) și hotelurile din orașul Hurghada: 14 € pentru o mașină până la 3 persoane, 19 € pentru un van până la 8 persoane, pe vehicul și pentru o cursă. Scaun pentru copii gratuit, șofer cu plăcuță cu numele, plata la fața locului.',
        'h1': 'Transfer aeroport Hurghada',
        'lead': 'De la aeroportul Hurghada (HRG) la hotelul dumneavoastră din oraș, la orice oră de sosire, inclusiv noaptea. 14 € pentru o mașină până la 3 persoane, 19 € pentru un van până la 8 persoane, pe vehicul și pentru o cursă, nu pe persoană. Întoarcerea la aeroport costă la fel. Scaunul pentru copii este gratuit, șoferul vă așteaptă la ieșire cu plăcuță cu numele, plata se face la fața locului.',
        'note': '',
        'faq': [['Cât costă transferul?', 'O mașină până la 3 persoane {p} €, un van până la 8 persoane {v} €, pe vehicul și pentru o cursă. Întoarcerea la aeroport costă la fel.'],
                ['Prețul este pe persoană?', 'Nu, pe vehicul. La trei persoane în mașină, fiecare plătește aproximativ {p} € împărțit la trei, nu {p} € de persoană.'],
                ['Este inclus un scaun pentru copii?', 'Da, scaunul pentru copii sau înălțătorul nu costă nimic. Spuneți-ne vârsta copiilor la cerere.'],
                ['Unde așteaptă șoferul?', 'La ieșirea din sala de sosiri, cu o plăcuță cu numele dumneavoastră, și dacă zborul are întârziere.'],
                ['Mergem la El Gouna, Makadi sau Marsa Alam.', 'Atunci se aplică altă rută. Toate cele unsprezece rute cu prețuri sunt pe pagina de prezentare.']],
    },
}


if __name__ == '__main__':
    for L in ['en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']:
        print('geschrieben:', baue(L))
    for L in ['en', 'ro']:
        d = STADT[L]
        print('geschrieben:', streckenseite(L, d['titel'], d['desc'], d['h1'], d['lead'], d['note'], d['faq'],
                                             importlib.import_module('tr_' + L).L))
