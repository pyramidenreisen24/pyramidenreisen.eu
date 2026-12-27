#!/usr/bin/env python3
"""Baut die Transfer-Seiten: eine Uebersicht und je Strecke eine Seite.

Preise: pro Fahrzeug und einfache Fahrt, in Euro, der jeweils niedrigste Preis
der vier Anbieter (Entscheidung des Nutzers, 27.12.2026).
PKW bis 3 Personen, Van 3 bis 8 Personen. Ueber 8 Personen: auf Anfrage.

Aufruf:
    python3 build/transfers.py            # Uebersicht und alle Streckenseiten
    python3 build/transfers.py --uebersicht
"""
import os, re, sys, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

BASE = 'https://pyramidenreisen.eu'
VORLAGE = 'transfer-hurghada.html'
WA = 'https://wa.me/201026134719?text=Hallo%2C%20ich%20m%C3%B6chte%20einen%20Flughafentransfer%20anfragen.'

# slug, Name, kurze Lage, PKW (1-3), Van (3-8), Fahrzeit als Richtwert, Datei
ROUTES = [
    ('hurghada-stadt', 'Hurghada Stadt', 'Alle Hotels in Hurghada, Sakkala, El Kawther, Mamsha', 15, 20, '15 Minuten', 'transfer-hurghada.html'),
    ('el-gouna', 'El Gouna', 'Lagunenstadt, Abu Tig Marina, Downtown', 18, 25, '35 Minuten', 'transfer-el-gouna.html'),
    ('makadi-bay', 'Makadi Bay', 'Resorts in Makadi Bay und Makadi Heights', 21, 30, '30 Minuten', 'transfer-makadi-bay.html'),
    ('sahl-hasheesh', 'Sahl Hasheesh', 'Resorts an der Bucht von Sahl Hasheesh', 15, 23, '25 Minuten', 'transfer-sahl-hasheesh.html'),
    ('soma-bay', 'Soma Bay', 'Soma Bay, Ras Soma, The Breakers', 20, 30, '45 Minuten', 'transfer-soma-bay.html'),
    ('safaga', 'Safaga', 'Safaga, Safaga Hafen, Menaville', 22, 30, '60 Minuten', 'transfer-safaga.html'),
    ('el-quseir', 'El Quseir', 'El Quseir und Umgebung', 50, 59, '1 Stunde 45', 'transfer-el-quseir.html'),
    ('port-ghalib', 'Port Ghalib', 'Port Ghalib Marina und die Resorts der Bucht', 85, 95, '2 Stunden 30', 'transfer-port-ghalib.html'),
    ('marsa-alam', 'Marsa Alam', 'Marsa Alam Stadt und die Hotels der Umgebung', 70, 77, '2 Stunden 45', 'transfer-marsa-alam.html'),
    ('luxor', 'Luxor', 'Luxor, Nilufer und Westufer', 95, 126, '4 Stunden', 'transfer-luxor.html'),
    ('kairo', 'Kairo', 'Kairo, Gizeh und Flughafen Kairo', 125, 153, '5 Stunden 30', 'transfer-kairo.html'),
]

STYLE = """<style>
.tf-tab{width:100%;border-collapse:collapse;margin:14px 0 6px;font-size:15px}
.tf-tab th,.tf-tab td{text-align:left;padding:11px 12px;border-bottom:1px solid #e3ecf5;vertical-align:top}
.tf-tab thead th{font-size:13px;text-transform:none;letter-spacing:.02em;color:#5a7a8c;font-weight:600;border-bottom:1px solid #cddced}
.tf-tab td b{color:#0b3a5a;font-size:17px;white-space:nowrap}
.tf-tab td small{display:block;color:#5a7a8c;font-size:12px;line-height:1.35}
.tf-tab a{color:#0b3a5a;font-weight:600}
.tf-tab tbody tr:hover{background:#f7fcff}
.tf-note{font-size:14px;color:#33566f;margin:6px 0 0}
.tf-zwei{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:700px){
  .tf-tab,.tf-tab thead,.tf-tab tbody,.tf-tab tr,.tf-tab td{display:block;width:100%}
  .tf-tab thead{display:none}
  .tf-tab tr{border:1px solid #e3ecf5;border-radius:12px;margin:0 0 12px;padding:4px 0;background:#fff}
  .tf-tab td{border:0;padding:6px 14px}
  .tf-tab td[data-label]::before{content:attr(data-label);display:block;font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:#7d95a6}
  .tf-tab td:first-child{padding-top:12px;font-size:17px}
  .tf-tab td:first-child::before{display:none}
  .tf-zwei{grid-template-columns:1fr}
}
</style>"""


def zeile(r):
    slug, name, lage, pkw, van, fahrzeit, datei = r
    return ('<tr>\n<td><a href="/%s">%s</a><small>%s</small></td>\n'
            '<td data-label="Fahrzeit">%s</td>\n'
            '<td data-label="PKW bis 3 Personen"><b>%d &euro;</b></td>\n'
            '<td data-label="Van 3 bis 8 Personen"><b>%d &euro;</b></td>\n'
            '</tr>') % (datei, name, lage, fahrzeit, pkw, van)


FAQ = [
    ('Gilt der Preis pro Person oder pro Fahrzeug?',
     'Pro Fahrzeug und einfache Fahrt, nicht pro Person. Ein PKW bis 3 Personen kostet nach Hurghada Stadt 15 €, ein Van bis 8 Personen 20 €.'),
    ('Was kostet die Rückfahrt zum Flughafen?',
     'Dieselbe Strecke, derselbe Preis. Hin- und Rückfahrt sind zwei Fahrten.'),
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


def baue_uebersicht():
    h = open(VORLAGE, encoding='utf-8').read()
    head = h[:h.index('<body>')]
    rest = h[h.index('</main>'):]
    kopf = h[h.index('<div class="tr-brandbar">'):h.index('<main')]

    titel = 'Flughafentransfer Hurghada: alle Strecken mit Festpreis'
    desc = ('Flughafentransfer ab Hurghada zu elf Zielen: Hurghada, El Gouna, Makadi, Sahl Hasheesh, '
            'Soma Bay, Safaga, El Quseir, Port Ghalib, Marsa Alam, Luxor und Kairo. Festpreis pro Fahrzeug, '
            'Kindersitz kostenlos, Fahrer mit Namensschild.')
    url = BASE + '/flughafentransfer.html'

    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="%s">' % desc, head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc, head)
    head = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, head)
    head = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % desc, head)
    # Sprachverweise: die Uebersicht gibt es bisher nur auf Deutsch
    head = re.sub(r'\s*<link rel="alternate" hreflang="(en|ro|fr|hu|sv|nl|pl)"[^>]*>', '', head)
    head = re.sub(r'<link rel="alternate" hreflang="de" href="[^"]*">',
                  '<link rel="alternate" hreflang="de" href="%s">' % url, head)
    head = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">',
                  '<link rel="alternate" hreflang="x-default" href="%s">' % url, head)
    # strukturierte Daten der Vorlage entfernen, eigene kommen unten
    head = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', head)
    head = head.replace('</head>', STYLE + '\n</head>')

    faq_json = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
    }
    service = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": "Flughafentransfer ab Hurghada",
        "serviceType": "Flughafentransfer",
        "provider": {"@type": "TravelAgency", "name": "Pyramiden Reisen EU",
                     "url": BASE + "/", "telephone": "+20 102 613 4719"},
        "areaServed": [r[1] for r in ROUTES],
        "offers": {"@type": "OfferCatalog", "name": "Transfers ab Hurghada", "itemListElement": [
            {"@type": "Offer", "name": "Transfer nach %s, PKW bis 3 Personen" % r[1],
             "price": str(r[3]), "priceCurrency": "EUR",
             "itemOffered": {"@type": "Service", "name": "Flughafentransfer Hurghada - %s" % r[1]}}
            for r in ROUTES]},
    }
    crumb = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Flughafentransfer", "item": url},
        ],
    }
    lds = ''.join('<script type="application/ld+json">%s</script>\n'
                  % json.dumps(o, ensure_ascii=False) for o in (service, faq_json, crumb))

    faq_html = ''.join('<h3>%s</h3><p>%s</p>' % (q, a) for q, a in FAQ)
    rows = '\n'.join(zeile(r) for r in ROUTES)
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
<p>Preise pro Fahrzeug und einfache Fahrt in Euro. PKW bis 3 Personen, Van bis 8 Personen. Bei 3 Personen mit viel Gepäck ist der Van die sichere Wahl.</p>
<table class="tf-tab">
<thead><tr><th>Strecke</th><th>Fahrzeit</th><th>PKW, bis 3 Personen</th><th>Van, 3 bis 8 Personen</th></tr></thead>
<tbody>
%(rows)s
</tbody></table>
<p class="tf-note">Fahrzeiten sind Richtwerte ab Flughafen Hurghada und hängen von Verkehr und Hotel ab. Rückfahrt zum Flughafen: dieselbe Strecke, derselbe Preis. Mehr als 8 Personen oder ein Bus: auf Anfrage.</p>
</div>

<div class="card">
<h2>So läuft die Ankunft ab</h2>
<ol>
<li>Sie schicken uns Flugnummer, Ankunftszeit, Hotel und Personenzahl per WhatsApp.</li>
<li>Wir bestätigen Fahrer, Fahrzeug und Treffpunkt; Sie bekommen den Namen des Fahrers.</li>
<li>Der Fahrer wartet am Ausgang der Ankunftshalle mit einem Schild mit Ihrem Namen.</li>
<li>Er bringt Sie und Ihr Gepäck zum Hotel. Bezahlt wird vor Ort in Euro oder ägyptischen Pfund.</li>
</ol>
</div>

<div class="card">
<h2>Was im Preis steckt</h2>
<ul>
<li>Die Fahrt für Ihr Fahrzeug, bis 3 Personen im PKW, bis 8 Personen im Van</li>
<li>Kindersitz oder Sitzerhöhung, ohne Aufpreis</li>
<li>Warten am Ausgang mit Namensschild, auch bei Flugverspätung</li>
<li>Gepäck im Fahrzeug</li>
<li>Kein Nachtzuschlag, keine Vorauszahlung</li>
</ul>
<p>Nicht enthalten sind Eintritte, Trinkgelder und Fahrten zu Zielen, die nicht auf dieser Seite stehen.</p>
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
</main>''' % {'ab': ab, 'rows': rows, 'faq': faq_html, 'wa': WA}

    seite = head + '<body>\n' + kopf + main + rest
    seite = seite.replace('</head>', '</head>')  # no-op, haelt die Struktur lesbar
    seite = seite.replace('</body>', lds + '</body>', 1)
    open('flughafentransfer.html', 'w', encoding='utf-8').write(seite)
    return 'flughafentransfer.html'


if __name__ == '__main__':
    print('geschrieben:', baue_uebersicht())
