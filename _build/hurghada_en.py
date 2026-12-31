#!/usr/bin/env python3
"""Baut die englische Hurghada-Reihe unter /en/ aus _build/hurghada_en/*.json.

Geruest, Kopf und Schema kommen aus _build/staedte.py; hreflang zeigt auf die
deutsche Stadtseite und zurueck (die deutschen Seiten tragen den en-Verweis).
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import staedte as S

BASE = 'https://pyramidenreisen.eu/'
GERUEST = 'en/marsa-alam-trips.html'
HUB = 'hurghada-from-airports'
HUB_DE = 'hurghada-ab-flughaefen'

TRANSFER = [
    ['Hurghada city, Sakkala, El Kawther, Mamsha', '15 minutes'],
    ['Sahl Hasheesh', '25 minutes'],
    ['Makadi Bay', '30 minutes'],
    ['El Gouna', '35 minutes'],
    ['Soma Bay', '45 minutes'],
    ['Safaga', '60 minutes'],
    ['El Quseir', '1 h 45'],
    ['Port Ghalib', '2 h 30'],
    ['Marsa Alam', '2 h 45'],
]


CONSENT = '20261231a'  # Stand des Assets seit Commit 9ecea9369b (Footer-Padding)


def sprachleiste_en(head, seite):
    """Die Sprachleiste zeigt auf die Stadteiten, nicht auf die Marsa-Alam-Seiten des Geruests."""
    de = de_slug(seite['slug'])
    en = seite['slug']
    leiste = ('<nav class="tr-langbar" aria-label="Language"><div class="tr-langbar-in">'
              '<a href="/%s.html" hreflang="de" lang="de">DE</a>'
              '<a href="/en/%s.html" hreflang="en" lang="en" aria-current="true">EN</a>'
              '<a href="/fr/" hreflang="fr" lang="fr">FR</a>'
              '<a href="/hu/" hreflang="hu" lang="hu">HU</a>'
              '<a href="/nl/" hreflang="nl" lang="nl">NL</a>'
              '<a href="/pl/" hreflang="pl" lang="pl">PL</a>'
              '<a href="/ro/" hreflang="ro" lang="ro">RO</a>'
              '<a href="/sv/" hreflang="sv" lang="sv">SV</a>'
              '</div></nav>' % (de, en))
    return re.sub(r'<nav class="tr-langbar".*?</nav>', leiste, head, count=1, flags=re.S)


def de_slug(slug):
    if slug == HUB:
        return HUB_DE
    return slug.replace('hurghada-from-', 'hurghada-ab-')


def head_bauen_en(head, seite):
    url = BASE + 'en/' + seite['slug'] + '.html'
    de = BASE + de_slug(seite['slug']) + '.html'
    title, desc = seite['title'], seite['description']
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % S.esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc, head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, head, count=1)
    head = re.sub(r'\n<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', head)
    head = head.replace('<link rel="canonical" href="%s">' % url,
                        '<link rel="canonical" href="%s">\n'
                        '<link rel="alternate" hreflang="en" href="%s">\n'
                        '<link rel="alternate" hreflang="de" href="%s">\n'
                        '<link rel="alternate" hreflang="x-default" href="%s">' % (url, url, de, url), 1)
    head = sprachleiste_en(head, seite)
    head = re.sub(r'consent\.js\?v=[0-9a-z]+', 'consent.js?v=%s' % CONSENT, head, count=1)
    for prop, wert in (('og:title', title), ('og:description', desc), ('og:url', url), ('og:image:alt', title)):
        head = re.sub(r'<meta property="%s" content="[^"]*">' % prop,
                      '<meta property="%s" content="%s">' % (prop, wert), head, count=1)
    for prop, wert in (('twitter:title', title), ('twitter:description', desc)):
        head = re.sub(r'<meta name="%s" content="[^"]*">' % prop,
                      '<meta name="%s" content="%s">' % (prop, wert), head, count=1)
    head = head.replace('</head>', S.TF_CSS + '\n</head>', 1)
    # alle fremden ld+json-Bloecke raus, genau einen eigenen einsetzen
    head = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    head = head.replace('</head>', '<script type="application/ld+json">%s</script>\n</head>' % jsonld_en(seite, url), 1)
    return head


def jsonld_en(seite, url):
    graph = [{
        "@type": "Article", "@id": url + "#article", "headline": seite['h1'],
        "description": seite['description'], "inLanguage": "en-GB",
        "datePublished": seite['datum'], "dateModified": seite['datum'],
        "author": {"@id": BASE + "#organization"}, "publisher": {"@id": BASE + "#organization"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }]
    if seite.get('faq'):
        graph.append({"@type": "FAQPage", "@id": url + "#faq",
                      "mainEntity": [{"@type": "Question", "name": q,
                                      "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in seite['faq']]})
    kette = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "en/"}]
    for i, (name, ziel) in enumerate(seite['krumen'], start=2):
        eintrag = {"@type": "ListItem", "position": i, "name": name}
        if ziel:
            eintrag["item"] = BASE + 'en/' + ziel.lstrip('/').replace('/en/', '')
        kette.append(eintrag)
    graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": kette})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(', ', ': '))


def krumen_nav(seite):
    teile = ['<a href="/en/">Home</a>']
    for name, ziel in seite['krumen']:
        teile.append('<a href="%s">%s</a>' % (ziel, name) if ziel else '<span>%s</span>' % name)
    return '<nav class="breadcrumbs" aria-label="Breadcrumb">%s</nav>' % ' &rsaquo; '.join(teile)


def main_bauen(s):
    teile = ['<main id="main" class="container">\n', krumen_nav(s), '\n',
             '<h1>%s</h1>\n' % s['h1'], '<p class="article-meta">%s</p>\n' % s['meta_zeile'], S.hero(), '\n']
    teile.append('<div class="card">\n%s\n</div>\n' % '\n'.join('<p>%s</p>' % p for p in s['intro']))

    f = s['flug']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % f['titel'])
    teile.append(S.tabelle(None, f['tabelle']))
    teile.append('\n<p>%s</p>\n' % f['airlines_zeile'])
    teile.append('<ul class="clean">%s</ul>\n' % ''.join('<li>%s</li>' % a for a in f['airlines']))
    teile.append('\n'.join('<p>%s</p>' % p for p in f['absaetze']))
    teile.append('\n<p><small>%s</small></p>\n</div>\n' % f['quelle'])
    if s.get('flug_zusatz') and s['flug_zusatz'].get('nach') != 'anreise':
        z = s['flug_zusatz']
        teile.append('<div class="card">\n<h2>%s</h2>\n%s\n</div>\n' % (z['titel'], z['html']))

    a = s['ankunft']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % a['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in a['absaetze']))
    teile.append('\n<p><a href="/en/%s.html">Driving times from Hurghada airport</a></p>\n</div>\n' % HUB)
    if s.get('flug_zusatz') and s['flug_zusatz'].get('nach') == 'anreise':
        z = s['flug_zusatz']
        teile.append('<div class="card">\n<h2>%s</h2>\n%s\n</div>\n' % (z['titel'], z['html']))

    r = s['reisezeit']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % r['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in r['absaetze']))
    teile.append('\n<p>%s</p>\n' % r['ferien_zeile'])
    teile.append(S.tabelle(['Holiday', 'Dates'], r['ferien']))
    teile.append('\n<p>%s</p>\n<p><small>%s</small></p>\n</div>\n' % (r['ferien_hinweis'], r['ferien_quelle']))

    an = s['anreise']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % an['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in an['absaetze']))
    if an.get('absaetze_zusatz'):
        teile.append('\n' + '\n'.join('<p>%s</p>' % p for p in an['absaetze_zusatz']))
    teile.append('\n<p><small>%s</small></p>\n</div>\n' % an['quelle'])

    teile.append('<div class="card">\n<h2>%s</h2>\n<p>%s</p>\n<div class="readnext">\n' % (s['touren_titel'], s['touren_text']))
    teile.append('\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in s['touren']))
    teile.append('\n</div>\n</div>\n')

    teile.append('<div class="card faq">\n<h2>Frequently asked questions</h2>\n')
    for q, a_ in s['faq']:
        teile.append('<details><summary>%s</summary><p>%s</p></details>' % (q, a_))
    for q, a_ in s.get('faq_zusatz', []):
        teile.append('<details><summary>%s</summary><p>%s</p></details>' % (q, a_))
    teile.append('\n</div>\n')

    teile.append('<div class="card">\n<h2>Read next</h2>\n<div class="readnext">\n')
    teile.append('\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in s['weiter']))
    teile.append('\n</div>\n%s\n</div>\n' % S.FAKTEN)
    teile.append('</main>')
    return ''.join(teile)


def hub_bauen(seiten):
    anzahl = len(seiten)
    karten = {}
    for s in seiten:
        karten.setdefault(s['land'], []).append(s)
    reihe = ('%d airports in Germany, Austria and Switzerland have a page here.' % anzahl) if anzahl == 21 else \
            'The pages are being built airport by airport. The finished ones are here; the rest follow.'
    seite = {
        'slug': HUB,
        'title': 'Hurghada from airports in Germany, Austria and Switzerland',
        'description': 'Which airports in Germany, Austria and Switzerland fly to Hurghada directly, with flight time, '
                       'driving times from the airport and the school holidays by region.',
        'h1': 'Hurghada from airports in Germany, Austria and Switzerland',
        'meta_zeile': 'Overview · Updated 31 December 2026 · About 4 minutes to read',
        'datum': '2026-12-31', 'stand': '31 December 2026',
        'krumen': [['Hurghada from airports', None]],
    }
    teile = ['<main id="main" class="container">\n', krumen_nav(seite), '\n',
             '<h1>%s</h1>\n' % seite['h1'], '<p class="article-meta">%s</p>\n' % seite['meta_zeile'],
             '<div class="card">\n<p>Hurghada is the best-connected Egyptian airport from Germany. This page collects the '
             'airports in Germany, Austria and Switzerland with direct flights.</p>\n'
             '<p>%s</p>\n'
             '<p>One page per airport, not per city: Leipzig/Halle and Münster/Osnabrück each serve two cities with one '
             'airport, and Basel/Mulhouse lies in three countries. Where a source names no flight days, the page says so.</p>\n'
             '</div>\n' % reihe]
    for land in ['Germany', 'Austria', 'Switzerland']:
        gruppe = sorted(karten.get(land, []), key=lambda x: x['stadt'])
        if not gruppe:
            continue
        teile.append('<div class="card">\n<h2>%s</h2>\n<ul class="clean">\n' % land)
        for s in gruppe:
            teile.append('<li><a href="/en/%s.html"><b>%s (%s)</b></a> &ndash; %s</li>\n'
                         % (s['slug'], s['stadt'], s['iata'], s['kurz']))
        teile.append('</ul>\n</div>\n')

    teile.append('<div class="card">\n<h2>From the airport to the hotel</h2>\n'
                 '<p>Hurghada airport sits between the city and the resort strip to the south. The transfer is paid per '
                 'vehicle, not per person, and on our trips hotel pickup is included.</p>\n')
    teile.append(S.tabelle(['Destination', 'Driving time'], TRANSFER))
    teile.append('\n<p>Prices for each route are on the <a href="/en/airport-transfer-hurghada.html">airport transfer '
                 'page</a>.</p>\n</div>\n')

    seite['faq'] = [
        ['Which airports fly to Hurghada directly?',
         'Twenty-one in Germany, Austria and Switzerland have a page here. The list above shows all of them by country.'],
        ['Do all of them fly all year?',
         'No. Several routes are seasonal, which means they do not run all year. Each page says which months the '
         'sources show and where a source names no flight days.'],
        ['How long does the transfer from Hurghada airport take?',
         'Fifteen minutes into the city, up to an hour to the resort areas south of it. The table above lists the routes.'],
        ['Can I pay the transfer on site?',
         'On our trips pickup at the hotel is included and you pay on the day of the trip.'],
    ]
    teile.append('<div class="card faq">\n<h2>Frequently asked questions</h2>\n')
    for q, a_ in seite['faq']:
        teile.append('<details><summary>%s</summary><p>%s</p></details>' % (q, a_))
    teile.append('\n</div>\n')
    teile.append('<div class="card">\n<h2>Read next</h2>\n<div class="readnext">\n'
                 '<a href="/en/hurghada-from-england.html"><b>Hurghada from England</b><span>Direct flights and the kiosk visa</span></a>\n'
                 '<a href="/en/marsa-alam-from-airports.html"><b>Marsa Alam from airports</b><span>The same overview for Marsa Alam</span></a>\n'
                 '<a href="/en/airport-transfer-hurghada.html"><b>Airport transfer</b><span>Eleven destinations, one price per vehicle</span></a>\n'
                 '<a href="/en/flights-egypt.html"><b>Find flights</b><span>Choose a departure airport</span></a>\n'
                 '</div>\n</div>\n</main>')
    return seite, ''.join(teile)


def main():
    geruest = S.lies(GERUEST)
    i = geruest.find('<main')
    head, tail = geruest[:i], geruest[geruest.find('</main>') + 7:]
    seiten = []
    for d in sorted(glob.glob('_build/hurghada_en/*.json')):
        s = json.load(open(d, encoding='utf-8'))
        s['daten_datei'] = os.path.basename(d)
        s.setdefault('datum', '2026-12-31')
        s.setdefault('stand', '31 December 2026')
        seiten.append(s)
    for s in seiten:
        html = S.quellenkopf(s) + head_bauen_en(head, s) + main_bauen(s) + tail
        open(os.path.join('en', s['slug'] + '.html'), 'w', encoding='utf-8').write(html)
        print('  geschrieben: en/' + s['slug'] + '.html')
    hub, hub_main = hub_bauen(seiten)
    hub_html = ('<!--\n  %s\n  Stand: %s\n  Gebaut mit _build/hurghada_en.py.\n-->\n'
                % (hub['h1'], hub['stand'])) + head_bauen_en(head, hub) + hub_main + tail
    open(os.path.join('en', HUB + '.html'), 'w', encoding='utf-8').write(hub_html)
    print('  geschrieben: en/%s.html' % HUB)
    print('Seiten:', len(seiten) + 1)
    return 0


if __name__ == '__main__':
    sys.exit(main())
