#!/usr/bin/env python3
"""Baut die Stadtseiten "Hurghada ab <Stadt>" und den Hub aus _build/staedte/*.json.

Das Geruest (head, Navigation, Fusszeile) kommt aus einer vorhandenen Seite des
Baums, damit neue Seiten nicht mit eigener Kopie der Navigation auseinanderlaufen.
Ersetzt werden Titel, Description, Canonical, hreflang, Open Graph, Twitter, das
JSON-LD und der Inhalt von <main>.

Die sichtbare FAQ und das FAQPage-Schema entstehen aus derselben Liste, damit sie
nicht auseinanderlaufen koennen (Waechter: _build/check_faq_schema.py).

Aufruf:
    python3 _build/staedte.py              # schreibt alle Seiten aus _build/staedte/
    python3 _build/staedte.py --probe      # zeigt nur, was geschrieben wuerde
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu/'
GERUEST = 'hurghada-aus-deutschland.html'   # Spender fuer head, nav, footer
HUB = 'hurghada-ab-flughaefen.html'

HERO = ('/images/private-boot-hurghada/private-boot-hurghada-boot',
        'Boot auf dem Roten Meer vor Hurghada')


TF_CSS = ('<style>\n'
 '.tf-tab{width:100%;border-collapse:collapse;margin:14px 0 6px;font-size:15px}\n'
 '.tf-tab th,.tf-tab td{text-align:left;padding:11px 12px;border-bottom:1px solid #e3ecf5;vertical-align:top}\n'
 '.tf-tab thead th{font-size:13px;color:#5a7a8c;font-weight:600;border-bottom:1px solid #cddced}\n'
 '.tf-tab td b{color:#0b3a5a;font-size:17px;white-space:nowrap}\n'
 '.tf-tab a{color:#0b3a5a;font-weight:600}\n'
 '.tf-tab tbody tr:hover{background:#f7fcff}\n'
 'ul.clean{margin:6px 0 0;padding-left:18px}\n'
 '@media(max-width:700px){\n'
 '  .tf-tab,.tf-tab tbody,.tf-tab tr,.tf-tab td{display:block;width:100%}\n'
 '  .tf-tab thead{display:none}\n'
 '  .tf-tab tr{border:1px solid #e3ecf5;border-radius:12px;margin:0 0 12px;padding:4px 0;background:#fff}\n'
 '  .tf-tab td{border:0;padding:6px 14px}\n'
 '  .tf-tab td[data-label]::before{content:attr(data-label);display:block;font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:#7d95a6}\n'
 '  .tf-tab td:first-child{padding-top:12px;font-size:17px}\n'
 '  .tf-tab td:first-child::before{display:none}\n'
 '}\n'
 '</style>')


FAKTEN = ('<div class="facts">'
          '<div class="fact"><b>Hotelabholung</b>inklusive</div>'
          '<div class="fact"><b>Keine Anzahlung</b>Zahlung erst vor Ort</div>'
          '<div class="fact"><b>Deutschsprachige Betreuung</b>Sprache bei der Buchung bestaetigt</div>'
          '</div>'
          '<div class="cta-box" style="margin-top:18px">\n'
          '<a class="cta-wa" href="https://wa.me/201026134719?text=Hallo%2C%20ich%20habe%20eine%20Frage%20zu%20einer%20Tour%20in%20Hurghada." '
          'target="_blank" rel="noopener noreferrer"><img decoding="async" loading="lazy" class="btn-wa-ico" '
          'src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Unverbindlich anfragen</a>\n'
          '</div>')


def lies(pfad):
    return open(pfad, encoding='utf-8').read()


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def head_bauen(head, seite):
    url = BASE + seite['slug'] + '.html'
    title = seite['title']
    desc = seite['description']
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="%s">' % desc, head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">',
                  '<link rel="canonical" href="%s">' % url, head, count=1)
    # hreflang: nur diese Seite und x-default, keine Sprachfassung vortaeuschen
    head = re.sub(r'\n<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', head)
    head = head.replace('<link rel="canonical" href="%s">' % url,
                        '<link rel="canonical" href="%s">\n'
                        '<link rel="alternate" hreflang="de" href="%s">\n'
                        '<link rel="alternate" hreflang="x-default" href="%s">' % (url, url, url), 1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">',
                  '<meta property="og:title" content="%s">' % desc, head, count=1)
    head = re.sub(r'<meta property="og:description" content="[^"]*">',
                  '<meta property="og:description" content="%s">' % desc, head, count=1)
    head = re.sub(r'<meta property="og:url" content="[^"]*">',
                  '<meta property="og:url" content="%s">' % url, head, count=1)
    head = re.sub(r'<meta property="og:image:alt" content="[^"]*">',
                  '<meta property="og:image:alt" content="%s">' % esc(title), head, count=1)
    head = re.sub(r'<meta name="twitter:title" content="[^"]*">',
                  '<meta name="twitter:title" content="%s">' % desc, head, count=1)
    head = re.sub(r'<meta name="twitter:description" content="[^"]*">',
                  '<meta name="twitter:description" content="%s">' % desc, head, count=1)
    # JSON-LD vollstaendig ersetzen
    head = head.replace('</head>', TF_CSS + '\n</head>', 1)
    ld = jsonld(seite, url)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  '<script type="application/ld+json">%s</script>' % ld, head, count=1, flags=re.S)
    return head


def jsonld(seite, url):
    graph = [{
        "@type": "Article",
        "@id": url + "#article",
        "headline": seite['h1'],
        "description": seite['description'],
        "inLanguage": "de-DE",
        "datePublished": seite['datum'],
        "dateModified": seite['datum'],
        "author": {"@id": BASE + "#organization"},
        "publisher": {"@id": BASE + "#organization"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }]
    if seite.get('faq'):
        graph.append({
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in seite['faq']],
        })
    kette = [{"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE}]
    for i, (name, ziel) in enumerate(seite['krumen'], start=2):
        eintrag = {"@type": "ListItem", "position": i, "name": name}
        if ziel:
            eintrag["item"] = BASE + ziel.lstrip('/')
        kette.append(eintrag)
    graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": kette})
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(', ', ': '))


def krumen_nav(seite):
    teile = ['<a href="/">Startseite</a>']
    for name, ziel in seite['krumen']:
        teile.append('<a href="%s">%s</a>' % (ziel, name) if ziel else '<span>%s</span>' % name)
    return ('<nav class="breadcrumbs" aria-label="Breadcrumb">%s</nav>'
            % ' &rsaquo; '.join(teile))


def tabelle(kopf, zeilen, klasse='tf-tab'):
    out = ['<table class="%s">' % klasse]
    if kopf:
        out.append('<thead><tr>%s</tr></thead>' % ''.join('<th>%s</th>' % k for k in kopf))
    out.append('<tbody>')
    for z in zeilen:
        zellen = []
        for i, c in enumerate(z):
            label = ' data-label="%s"' % kopf[i] if kopf and i < len(kopf) else ''
            zellen.append('<td%s>%s</td>' % (label, c))
        out.append('<tr>%s</tr>' % ''.join(zellen))
    out.append('</tbody></table>')
    return ''.join(out)


def hero():
    pfad, alt = HERO
    return ('<div class="card hero article-hero">\n'
            '<img srcset="%s-480.webp 480w, %s-720.webp 720w, %s-960.webp 960w, %s.webp 1200w" '
            'sizes="100vw" src="%s.webp" width="760" height="438" fetchpriority="high" '
            'decoding="async" alt="%s">\n</div>' % (pfad, pfad, pfad, pfad, pfad, alt))


def main_bauen(seite):
    s = seite
    teile = ['<main id="main" class="container">\n', krumen_nav(s), '\n',
             '<h1>%s</h1>\n' % s['h1'],
             '<p class="article-meta">%s</p>\n' % s['meta_zeile'],
             hero(), '\n']

    # Einleitung
    teile.append('<div class="card">\n%s\n</div>\n' % '\n'.join('<p>%s</p>' % p for p in s['intro']))

    # Flug
    f = s['flug']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % f['titel'])
    teile.append(tabelle(None, f['tabelle']))
    teile.append('\n<p>%s</p>\n' % f['airlines_zeile'])
    teile.append('<ul class="clean">%s</ul>\n' % ''.join('<li>%s</li>' % a for a in f['airlines']))
    teile.append('\n'.join('<p>%s</p>' % p for p in f['absaetze']))
    if f.get('monate'):
        teile.append('\n<p>%s</p>\n' % f['monate_zeile'])
        teile.append(tabelle(['Monat', 'Flugtage'], f['monate']))
    teile.append('\n<p><small>%s</small></p>\n</div>\n' % f['quelle'])

    # Transfer
    t = s['transfer']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % t['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in t['absaetze']))
    teile.append('\n' + tabelle(['Hotelgebiet', 'Fahrzeit ab Flughafen Hurghada'], t['ziele']))
    teile.append('\n<p>%s</p>\n</div>\n' % t['fussnote'])

    # Reisezeit und Ferien
    r = s['reisezeit']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % r['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in r['absaetze']))
    teile.append('\n<p>%s</p>\n' % r['ferien_zeile'])
    teile.append(tabelle(['Ferien', 'Zeitraum'], r['ferien']))
    teile.append('\n<p>%s</p>\n<p><small>%s</small></p>\n</div>\n' % (r['ferien_hinweis'], r['ferien_quelle']))

    # Anreise zum Flughafen
    a = s['anreise']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % a['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in a['absaetze']))
    teile.append('\n<p><small>%s</small></p>\n</div>\n' % a['quelle'])

    # Touren
    teile.append('<div class="card">\n<h2>%s</h2>\n<p>%s</p>\n<div class="readnext">\n'
                 % (s['touren_titel'], s['touren_text']))
    teile.append('\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in s['touren']))
    teile.append('\n</div>\n</div>\n')

    # FAQ: sichtbar und Schema aus derselben Liste
    if s.get('faq'):
        teile.append('<div class="card faq">\n<h2>Häufige Fragen</h2>\n')
        for q, a_ in s['faq']:
            teile.append('<details><summary>%s</summary><p>%s</p></details>' % (q, a_))
        teile.append('\n</div>\n')

    # Verweise + Fakten
    teile.append('<div class="card">\n<h2>Weiterlesen</h2>\n<div class="readnext">\n')
    teile.append('\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in s['weiter']))
    teile.append('\n</div>\n%s\n</div>\n' % FAKTEN)
    teile.append('</main>')
    return ''.join(teile)


def quellenkopf(seite):
    zeilen = ['<!--', '  %s' % seite['h1'], '  Stand: %s' % seite['stand'], '']
    for q in seite['quellen']:
        zeilen.append('  Quelle: %s' % q)
    zeilen += ['', '  Gebaut mit _build/staedte.py aus _build/staedte/%s.' % seite['daten_datei'],
               '  Sichtbare FAQ und FAQPage-Schema stammen aus derselben Liste.', '-->', '']
    return '\n'.join(zeilen)


def hub_bauen(seiten):
    land_order = ['Deutschland', 'Österreich', 'Schweiz']
    karten = {}
    for s in seiten:
        karten.setdefault(s['land'], []).append(s)
    krumen = [('Anreise aus Deutschland, Österreich und der Schweiz', None)]
    seite = {
        'slug': HUB,
        'title': 'Hurghada ab Deutschland, Österreich und der Schweiz: Flughäfen und Flüge',
        'description': 'Welche Flughäfen in Deutschland, Österreich und der Schweiz Hurghada direkt anfliegen, '
                       'mit Flugzeit, Transfer und den Ferienterminen je Region.',
        'h1': 'Hurghada ab Deutschland, Österreich und der Schweiz',
        'meta_zeile': 'Übersicht · Stand 30. Dezember 2026 · Lesezeit etwa 3 Minuten',
        'datum': '2026-12-30',
        'stand': '30. Dezember 2026',
        'krumen': krumen,
        'quellen': [],
    }
    teile = ['<main id="main" class="container">\n', krumen_nav(seite), '\n',
             '<h1>%s</h1>\n' % seite['h1'],
             '<p class="article-meta">%s</p>\n' % seite['meta_zeile'],
             '<div class="card">\n<p>Hurghada ist von Deutschland aus der am besten angebundene Flughafen Ägyptens. '
             'Diese Seite sammelt die Flughäfen im deutschsprachigen Raum, ab denen es Direktflüge gibt, und führt zu '
             'je einer Seite pro Flughafen: was dort fliegt, wie lange der Flug dauert, wie weit es vom Flughafen '
             'Hurghada zum Hotel ist und wann in der Region Ferien sind.</p>\n'
             '<p>Je Flughafen eine Seite, nicht je Stadt: Leipzig/Halle und Münster/Osnabrück bedienen je zwei Städte '
             'mit einem Flughafen, Basel/Mulhouse liegt in drei Ländern. Wo keine Airline belegbar ist, steht das da.</p>\n'
             '</div>\n']
    for land in land_order:
        gruppe = sorted(karten.get(land, []), key=lambda x: x['stadt'])
        if not gruppe:
            continue
        teile.append('<div class="card">\n<h2>%s</h2>\n<ul class="clean">\n' % land)
        for s in gruppe:
            teile.append('<li><a href="/%s.html"><b>%s (%s)</b></a> &ndash; %s</li>\n'
                         % (s['slug'], s['stadt'], s['iata'], s['kurz']))
        teile.append('</ul>\n</div>\n')
    teile.append('<div class="card">\n<h2>Weiterlesen</h2>\n<div class="readnext">\n'
                 '<a href="/hurghada-aus-deutschland.html"><b>Gäste aus Deutschland</b>'
                 '<span>Flug, Visum und Ankunft mit Quellen</span></a>\n'
                 '<a href="/hurghada-aus-oesterreich.html"><b>Gäste aus Österreich</b>'
                 '<span>Visum, Ankunft, passende Touren</span></a>\n'
                 '<a href="/hurghada-aus-der-schweiz.html"><b>Gäste aus der Schweiz</b>'
                 '<span>Flüge ab Zürich, Basel und Genf</span></a>\n'
                 '<a href="/flughafentransfer.html"><b>Flughafentransfer</b>'
                 '<span>Elf Ziele, Festpreis pro Fahrzeug</span></a>\n'
                 '</div>\n</div>\n</main>')
    return seite, ''.join(teile)


def main():
    probe = '--probe' in sys.argv
    geruest = lies(GERUEST)
    i = geruest.find('<main')
    head, tail = geruest[:i], geruest[geruest.find('</main>') + 7:]

    dateien = sorted(glob.glob('_build/staedte/*.json'))
    if not dateien:
        print('keine Datendateien in _build/staedte/')
        return 1
    seiten = []
    for d in dateien:
        s = json.load(open(d, encoding='utf-8'))
        s['daten_datei'] = os.path.basename(d)
        s.setdefault('datum', '2026-12-30')
        s.setdefault('stand', '30. Dezember 2026')
        seiten.append(s)

    geschrieben = []
    for s in seiten:
        html = quellenkopf(s) + head_bauen(head, s) + main_bauen(s) + tail
        ziel = s['slug'] + '.html'
        geschrieben.append(ziel)
        if not probe:
            open(ziel, 'w', encoding='utf-8').write(html)

    hub, hub_main = hub_bauen(seiten)
    hub_html = ('<!--\n  %s\n  Stand: %s\n  Gebaut mit _build/staedte.py.\n-->\n'
                % (hub['h1'], hub['stand'])) + head_bauen(head, hub) + hub_main + tail
    geschrieben.append(HUB)
    if not probe:
        open(HUB, 'w', encoding='utf-8').write(hub_html)

    for z in geschrieben:
        print('  geschrieben:', z)
    print('Seiten:', len(geschrieben), '| Stadtseiten:', len(seiten))
    return 0


if __name__ == '__main__':
    sys.exit(main())
