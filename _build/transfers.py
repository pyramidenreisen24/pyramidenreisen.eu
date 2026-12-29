#!/usr/bin/env python3
"""Baut die Transfer-Seiten: eine Uebersicht und je Strecke eine Seite.

Preise: pro Fahrzeug und einfache Fahrt, in Euro, der jeweils niedrigste Preis
der vier Anbieter (Entscheidung des Nutzers, 27.12.2026).
PKW bis 3 Personen, Van 3 bis 8 Personen. Ueber 8 Personen: auf Anfrage.

Aufruf:
    python3 _build/transfers.py
"""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

BASE = 'https://pyramidenreisen.eu'
VORLAGE = 'transfer-hurghada.html'
WA = 'https://wa.me/201026134719?text=Hallo%2C%20ich%20m%C3%B6chte%20einen%20Flughafentransfer%20anfragen.'

# slug, Name, Lage, PKW 1-3, Van 3-8, Fahrzeit, Datei, Tourenlink, Tourenlabel
ROUTES = [
    ('hurghada-stadt', 'Hurghada Stadt', 'Alle Hotels in Hurghada, Sakkala, El Kawther, Mamsha', 15, 20, '15 Minuten', 'transfer-hurghada.html', '/touren-hurghada.html', 'Alle Touren ab Hurghada'),
    ('el-gouna', 'El Gouna', 'Die Lagunenstadt mit Abu Tig Marina, Downtown und den Resorts am Wasser', 18, 25, '35 Minuten', 'transfer-el-gouna.html', '/el-gouna-ausfluege.html', 'Ausflüge ab El Gouna'),
    ('makadi-bay', 'Makadi Bay', 'Die Resorts in Makadi Bay und Makadi Heights', 21, 30, '30 Minuten', 'transfer-makadi-bay.html', '/makadi-bay-ausfluege.html', 'Ausflüge ab Makadi Bay'),
    ('sahl-hasheesh', 'Sahl Hasheesh', 'Die Resorts an der Bucht von Sahl Hasheesh', 15, 23, '25 Minuten', 'transfer-sahl-hasheesh.html', '/sahl-hasheesh-ausfluege.html', 'Ausflüge ab Sahl Hasheesh'),
    ('soma-bay', 'Soma Bay', 'Soma Bay, Ras Soma und The Breakers', 20, 30, '45 Minuten', 'transfer-soma-bay.html', '/soma-bay-ausfluege.html', 'Ausflüge ab Soma Bay'),
    ('safaga', 'Safaga', 'Safaga, der Hafen und die Hotels am Ort', 22, 30, '60 Minuten', 'transfer-safaga.html', '/safaga-ausfluege.html', 'Ausflüge ab Safaga'),
    ('el-quseir', 'El Quseir', 'El Quseir und die Hotels der Umgebung', 50, 59, '1 Stunde 45', 'transfer-el-quseir.html', '/el-quseir-ausfluege.html', 'Ausflüge ab El Quseir'),
    ('port-ghalib', 'Port Ghalib', 'Die Marina von Port Ghalib und die Resorts der Bucht', 85, 95, '2 Stunden 30', 'transfer-port-ghalib.html', '/port-ghalib-ausfluege.html', 'Ausflüge ab Port Ghalib'),
    ('marsa-alam', 'Marsa Alam', 'Marsa Alam Stadt und die Hotels der Umgebung', 70, 77, '2 Stunden 45', 'transfer-marsa-alam.html', '/marsa-alam-ausfluege.html', 'Ausflüge ab Marsa Alam'),
    ('luxor', 'Luxor', 'Luxor, das Ostufer mit den Tempeln und das Westufer mit den Gräbern', 95, 126, '4 Stunden', 'transfer-luxor.html', '/luxor-ausfluege-hurghada.html', 'Ausflüge nach Luxor'),
    ('kairo', 'Kairo', 'Kairo, Gizeh und der Flughafen Kairo', 125, 153, '5 Stunden 30', 'transfer-kairo.html', '/kairo-ausfluege-hurghada.html', 'Ausflüge nach Kairo'),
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

SCHRITT = '''<ol>
<li>Sie schicken uns Flugnummer, Ankunftszeit, Hotel und Personenzahl per WhatsApp.</li>
<li>Wir bestätigen Fahrer, Fahrzeug und Treffpunkt; Sie bekommen den Namen des Fahrers.</li>
<li>Der Fahrer wartet am Ausgang der Ankunftshalle mit einem Schild mit Ihrem Namen.</li>
<li>Er bringt Sie und Ihr Gepäck zum Hotel. Bezahlt wird vor Ort in Euro oder ägyptischen Pfund.</li>
</ol>'''

INHALT = '''<ul>
<li>Die Fahrt für Ihr Fahrzeug, bis 3 Personen im PKW, bis 8 Personen im Van</li>
<li>Kindersitz oder Sitzerhöhung, ohne Aufpreis</li>
<li>Warten am Ausgang mit Namensschild, auch bei Flugverspätung</li>
<li>Gepäck im Fahrzeug</li>
<li>Kein Nachtzuschlag, keine Vorauszahlung</li>
</ul>
<p>Nicht enthalten sind Eintritte, Trinkgelder und Fahrten zu Zielen, die nicht auf dieser Seite stehen.</p>'''


def schale():
    h = open(VORLAGE, encoding='utf-8').read()
    head = h[:h.index('<body>')]
    rest = h[h.index('</main>'):]
    # Vorlage ist eine fertige Seite: deren eigene ld+json-Bloecke nicht mitschleppen
    rest = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', rest)
    kopf = h[h.index('<div class="tr-brandbar">'):h.index('<main')]
    return head, kopf, rest


def kopf_anpassen(head, titel, desc, url):
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc, head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc, head)
    head = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, head)
    head = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % desc, head)
    head = re.sub(r'\s*<link rel="alternate" hreflang="(en|ro|fr|hu|sv|nl|pl)"[^>]*>', '', head)
    head = re.sub(r'<link rel="alternate" hreflang="de" href="[^"]*">', '<link rel="alternate" hreflang="de" href="%s">' % url, head)
    head = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', '<link rel="alternate" hreflang="x-default" href="%s">' % url, head)
    head = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', head)
    if 'class="tf-tab"' not in head:
        head = head.replace('</head>', STYLE + '\n</head>')
    return head


def lds(*objekte):
    return ''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in objekte)


def service_json(name, angebote, url):
    return {
        "@context": "https://schema.org", "@type": "Service", "name": name,
        "serviceType": "Flughafentransfer",
        "provider": {"@type": "TravelAgency", "name": "Pyramiden Reisen EU", "url": BASE + "/", "telephone": "+20 102 613 4719"},
        "areaServed": "Hurghada", "url": url,
        "offers": {"@type": "OfferCatalog", "name": name, "itemListElement": angebote},
    }


def faq_json(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def crumb_json(name, url):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Flughafentransfer", "item": BASE + "/flughafentransfer.html"},
        {"@type": "ListItem", "position": 3, "name": name, "item": url}]}


def baue_uebersicht(head0, kopf, rest):
    titel = 'Flughafentransfer Hurghada: alle Strecken mit Festpreis'
    desc = ('Flughafentransfer ab Hurghada zu elf Zielen: Hurghada, El Gouna, Makadi, Sahl Hasheesh, Soma Bay, '
            'Safaga, El Quseir, Port Ghalib, Marsa Alam, Luxor und Kairo. Festpreis pro Fahrzeug, Kindersitz '
            'kostenlos, Fahrer mit Namensschild.')
    url = BASE + '/flughafentransfer.html'
    head = kopf_anpassen(head0, titel, desc, url)

    rows = '\n'.join(
        '<tr>\n<td><a href="/%s">%s</a><small>%s</small></td>\n<td data-label="Fahrzeit">%s</td>\n'
        '<td data-label="PKW bis 3 Personen"><b>%d &euro;</b></td>\n'
        '<td data-label="Van 3 bis 8 Personen"><b>%d &euro;</b></td>\n</tr>'
        % (r[6], r[1], r[2], r[5], r[3], r[4]) for r in ROUTES)

    faq = [
        ('Gilt der Preis pro Person oder pro Fahrzeug?',
         'Pro Fahrzeug und für eine Fahrt, nicht pro Person. Ein PKW bis 3 Personen kostet nach Hurghada Stadt 15 €, ein Van bis 8 Personen 20 €.'),
        ('Gilt der Preis auch für die Rückfahrt zum Flughafen?',
         'Ja. Dieselbe Strecke kostet dasselbe. Hin- und Rückfahrt sind zwei Fahrten.'),
        ('Ist ein Kindersitz dabei?',
         'Ja, Kindersitz oder Sitzerhöhung kosten nichts. Sagen Sie uns bei der Anfrage das Alter der Kinder.'),
        ('Wo finde ich den Fahrer am Flughafen?',
         'Am Ausgang der Ankunftshalle, mit einem Schild mit Ihrem Namen. Er wartet dort, auch wenn der Flug Verspätung hat.'),
        ('Was passiert, wenn mein Flug später ankommt?',
         'Wir verfolgen die Flugnummer. Kommt der Flug später an, wartet der Fahrer entsprechend.'),
        ('Wir sind mehr als 8 Personen.',
         'Dann brauchen wir einen Bus. Schreiben Sie uns Personenzahl und Gepäck, wir nennen den Preis.'),
        ('Fahren Sie auch nachts?',
         'Ja, jede Ankunftszeit. Der Preis ändert sich nachts nicht.'),
        ('Wie buche ich?',
         'Per WhatsApp mit Flugnummer, Ankunftszeit, Hotel und Personenzahl. Bestätigt wird der Fahrer mit Namen und Treffpunkt; bezahlt wird vor Ort.'),
    ]
    faq_html = ''.join('<h3>%s</h3><p>%s</p>' % (q, a) for q, a in faq)
    ab = min(r[3] for r in ROUTES)

    main = '''<main class="container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Startseite</a></li><li aria-current="page">Flughafentransfer</li></ol></nav>
<h1>Flughafentransfer ab Hurghada: elf Ziele, ein Festpreis pro Fahrzeug</h1>
<p>Vom Flughafen Hurghada (HRG) zu Ihrem Hotel, jede Ankunftszeit, auch nachts. Der Preis gilt pro Fahrzeug und für eine Fahrt, nicht pro Person: für die Hinfahrt und genauso für die Rückfahrt zum Flughafen. Hin- und Rückfahrt sind zwei Fahrten. Kindersitz kostenlos, der Fahrer wartet am Ausgang mit Ihrem Namensschild, bezahlt wird vor Ort.</p>

<div class="card"><div class="facts">
<div class="fact"><b>ab %(ab)d &euro;</b>pro Fahrzeug</div>
<div class="fact"><b>Bis 8 Personen</b>PKW oder Van</div>
<div class="fact"><b>Kindersitz</b>kostenlos</div>
<div class="fact"><b>Namensschild</b>am Ausgang</div>
<div class="fact"><b>Keine Anzahlung</b>Zahlung vor Ort</div>
</div></div>

<div class="card">
<h2>Alle Strecken und Preise</h2>
<p>Preise pro Fahrzeug und für eine Fahrt in Euro. PKW bis 3 Personen, Van bis 8 Personen. Bei 3 Personen mit viel Gepäck ist der Van die sichere Wahl.</p>
<table class="tf-tab">
<thead><tr><th>Strecke</th><th>Fahrzeit</th><th>PKW, bis 3 Personen</th><th>Van, 3 bis 8 Personen</th></tr></thead>
<tbody>
%(rows)s
</tbody></table>
<p class="tf-note">Fahrzeiten sind Richtwerte ab Flughafen Hurghada und hängen von Verkehr und Hotel ab. Rückfahrt zum Flughafen: dieselbe Strecke, derselbe Preis. Mehr als 8 Personen oder ein Bus: auf Anfrage.</p>
</div>

<div class="card">
<h2>So läuft die Ankunft ab</h2>
%(schritt)s
</div>

<div class="card">
<h2>Was im Preis steckt</h2>
%(inhalt)s
</div>

<div class="card faq">
<h2>Häufige Fragen zum Transfer</h2>
%(faq)s
</div>

<div class="card"><div class="cta-box"><a class="cta-wa" href="%(wa)s" target="_blank" rel="noopener noreferrer">Transfer per WhatsApp anfragen</a></div>
<p class="tf-note">Für die Anfrage genügen Flugnummer, Ankunftszeit, Hotel und Personenzahl.</p></div>

<div class="card"><h2>Das passt auch dazu</h2><ul>
<li><a href="/touren-hurghada.html">Alle Touren ab Hurghada im Überblick</a></li>
<li><a href="/bootstouren-inseln-hurghada.html">Bootstouren und Inseln ab Hurghada</a></li>
<li><a href="/marsa-alam-ausfluege.html">Ausflüge ab Marsa Alam mit Transfer</a></li>
<li><a href="/ausfluege-ab-hotels.html">Ausflüge ab Ihrem Hotel</a></li>
</ul></div>
</main>''' % {'ab': ab, 'rows': rows, 'faq': faq_html, 'wa': WA, 'schritt': SCHRITT, 'inhalt': INHALT}

    angebote = [{"@type": "Offer", "name": "Transfer nach %s, PKW bis 3 Personen" % r[1], "price": str(r[3]),
                 "priceCurrency": "EUR", "itemOffered": {"@type": "Service", "name": "Flughafentransfer Hurghada - %s" % r[1]}}
                for r in ROUTES]
    seite = head + '<body>\n' + kopf + main + rest
    seite = seite.replace('</body>', lds(service_json('Flughafentransfer ab Hurghada', angebote, url),
                                         faq_json(faq), crumb_json('Flughafentransfer', url)) + '</body>', 1)
    open('flughafentransfer.html', 'w', encoding='utf-8').write(seite)
    return 'flughafentransfer.html'


def baue_strecke(r, head0, kopf, rest):
    slug, name, lage, pkw, van, fahrzeit, datei, tour, tourlabel = r
    titel = 'Flughafentransfer Hurghada – %s: %d € im PKW, %d € im Van' % (name, pkw, van)
    desc = ('Privater Flughafentransfer vom Flughafen Hurghada nach %s: %d € für einen PKW bis 3 Personen, '
            '%d € für einen Van bis 8 Personen, pro Fahrzeug und Fahrt. Kindersitz kostenlos, Fahrer mit '
            'Namensschild, Zahlung vor Ort.' % (name, pkw, van))
    url = BASE + '/' + datei
    head = kopf_anpassen(head0, titel, desc, url)

    faq = [
        ('Was kostet der Transfer nach %s?' % name,
         'Pro Fahrzeug und für eine Fahrt, nicht pro Person: ein PKW bis 3 Personen oder ein Van bis 8 Personen, beide Preise stehen in der Tabelle oben. Kindersitz und Gepäck sind inbegriffen.'),
        ('Gilt der Preis auch für die Rückfahrt?',
         'Ja, dieselbe Strecke kostet dasselbe. Hin- und Rückfahrt sind zwei Fahrten.'),
        ('Wie lange dauert die Fahrt nach %s?' % name,
         'Etwa %s ab Flughafen Hurghada. Die genaue Zeit hängt von Verkehr und Hotel ab; der Fahrer nennt sie bei der Bestätigung.' % fahrzeit),
        ('Ist ein Kindersitz dabei?',
         'Ja, Kindersitz oder Sitzerhöhung kosten nichts. Sagen Sie uns bei der Anfrage das Alter der Kinder.'),
        ('Wir sind mehr als 8 Personen.',
         'Dann brauchen wir einen Bus. Schreiben Sie uns Personenzahl und Gepäck, wir nennen den Preis.'),
        ('Wo wartet der Fahrer?',
         'Am Ausgang der Ankunftshalle mit einem Schild mit Ihrem Namen, auch bei Flugverspätung.'),
    ]
    faq_html = ''.join('<h3>%s</h3><p>%s</p>' % (q, a) for q, a in faq)

    main = '''<main class="container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Startseite</a></li><li><a href="/flughafentransfer.html">Flughafentransfer</a></li><li aria-current="page">%(name)s</li></ol></nav>
<h1>Flughafentransfer Hurghada – %(name)s</h1>
<p>Privat vom Flughafen Hurghada (HRG) nach %(name)s, jede Ankunftszeit, auch nachts. Der Preis gilt pro Fahrzeug und für eine Fahrt, nicht pro Person. Die Rückfahrt zum Flughafen kostet dasselbe. Kindersitz kostenlos, der Fahrer wartet am Ausgang mit Ihrem Namensschild.</p>

<div class="card"><div class="facts">
<div class="fact"><b>%(fahrzeit)s</b>Richtwert ab HRG</div>
<div class="fact"><b>Kindersitz</b>kostenlos</div>
<div class="fact"><b>Namensschild</b>am Ausgang</div>
<div class="fact"><b>Keine Anzahlung</b>Zahlung vor Ort</div>
</div></div>

<div class="card">
<h2>Preise nach %(name)s</h2>
<table class="tf-tab">
<thead><tr><th>Fahrzeug</th><th>Personen</th><th>Preis pro Fahrzeug und Fahrt</th></tr></thead>
<tbody>
<tr><td>PKW</td><td>1 bis 3 Personen</td><td><b>%(pkw)d &euro;</b></td></tr>
<tr><td>Van</td><td>3 bis 8 Personen</td><td><b>%(van)d &euro;</b></td></tr>
</tbody></table>
<p class="tf-note">Bezahlt wird vor Ort in Euro oder ägyptischen Pfund, keine Vorauszahlung. Bei 3 Personen mit viel Gepäck ist der Van die sichere Wahl. Mehr als 8 Personen: auf Anfrage.</p>
</div>

<div class="card">
<h2>Die Fahrt</h2>
<p>%(lage)s. Die Fahrt ab Flughafen Hurghada dauert etwa %(fahrzeit)s; die genaue Zeit hängt von Verkehr und Hotel ab.</p>
<p>Der Fahrer wartet am Ausgang der Ankunftshalle mit einem Schild mit Ihrem Namen. Er hilft beim Gepäck und bringt Sie direkt zum Hotel. Kommt der Flug später an, wartet er entsprechend; wir verfolgen die Flugnummer.</p>
</div>

<div class="card">
<h2>So läuft die Ankunft ab</h2>
%(schritt)s
</div>

<div class="card">
<h2>Was im Preis steckt</h2>
%(inhalt)s
</div>

<div class="card faq">
<h2>Häufige Fragen zum Transfer nach %(name)s</h2>
%(faq)s
</div>

<div class="card"><div class="cta-box"><a class="cta-wa" href="%(wa)s" target="_blank" rel="noopener noreferrer">Transfer per WhatsApp anfragen</a></div>
<p class="tf-note">Für die Anfrage genügen Flugnummer, Ankunftszeit, Hotel und Personenzahl.</p></div>

<div class="card"><h2>Weiter planen</h2><ul>
<li><a href="%(tour)s">%(tourlabel)s</a></li>
<li><a href="/flughafentransfer.html">Alle Strecken und Preise im Überblick</a></li>
<li><a href="/touren-hurghada.html">Alle Touren ab Hurghada</a></li>
</ul></div>
</main>''' % {'name': name, 'pkw': pkw, 'van': van, 'fahrzeit': fahrzeit, 'lage': lage,
              'faq': faq_html, 'wa': WA, 'schritt': SCHRITT, 'inhalt': INHALT,
              'tour': tour, 'tourlabel': tourlabel}

    angebote = [
        {"@type": "Offer", "name": "Transfer nach %s, PKW bis 3 Personen" % name, "price": str(pkw),
         "priceCurrency": "EUR", "itemOffered": {"@type": "Service", "name": "Flughafentransfer Hurghada - %s" % name}},
        {"@type": "Offer", "name": "Transfer nach %s, Van bis 8 Personen" % name, "price": str(van),
         "priceCurrency": "EUR", "itemOffered": {"@type": "Service", "name": "Flughafentransfer Hurghada - %s" % name}},
    ]
    seite = head + '<body>\n' + kopf + main + rest
    seite = seite.replace('</body>', lds(service_json('Flughafentransfer Hurghada - %s' % name, angebote, url),
                                         faq_json(faq), crumb_json(name, url)) + '</body>', 1)
    open(datei, 'w', encoding='utf-8').write(seite)
    return datei


if __name__ == '__main__':
    head0, kopf, rest = schale()
    print('geschrieben:', baue_uebersicht(head0, kopf, rest))
    for r in ROUTES:
        print('geschrieben:', baue_strecke(r, head0, kopf, rest))
