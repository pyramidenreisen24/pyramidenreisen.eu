#!/usr/bin/env python3
"""Baut die englische Reihe "Marsa Alam from <airport>" unter /en/.

Fakten und Quellen kommen aus _build/marsaalam_en/*.json (erzeugt aus der deutschen
Fassung). Kopf, Navigation und Fusszeile kommen aus einer vorhandenen /en/-Seite.
hreflang: en (diese Seite), de (deutsche Entsprechung), x-default (en).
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
HUB = 'marsa-alam-from-airports'
HUB_DE = 'marsa-alam-ab-flughaefen.html'

DEUTSCH = {'dusseldorf': 'duesseldorf', 'munich': 'muenchen', 'cologne-bonn': 'koeln-bonn',
           'hanover': 'hannover', 'vienna': 'wien', 'zurich': 'zuerich', 'geneva': 'genf'}

TRANSFER = [
    ['Port Ghalib', '7.7 km', '12 minutes'],
    ['Marsa Alam town', '68.1 km', '49 minutes'],
    ['El Quseir', '75.0 km', '58 minutes'],
    ['Hamata', '174.9 km', '2 hrs 4'],
]


def de_slug(slug):
    kurz = slug.replace('marsa-alam-from-', '')
    if kurz == 'airports':
        return HUB_DE
    return 'marsa-alam-ab-' + DEUTSCH.get(kurz, kurz)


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
    for prop, wert in (('og:title', desc), ('og:description', desc), ('og:url', url),
                       ('og:image:alt', title)):
        head = re.sub(r'<meta property="%s" content="[^"]*">' % prop,
                      '<meta property="%s" content="%s">' % (prop, wert), head, count=1)
    for prop, wert in (('twitter:title', desc), ('twitter:description', desc)):
        head = re.sub(r'<meta name="%s" content="[^"]*">' % prop,
                      '<meta name="%s" content="%s">' % (prop, wert), head, count=1)
    head = head.replace('</head>', S.TF_CSS + '\n</head>', 1)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  '<script type="application/ld+json">%s</script>' % jsonld_en(seite, url), head, count=1, flags=re.S)
    return head


def jsonld_en(seite, url):
    graph = [{
        "@type": "Article",
        "@id": url + "#article",
        "headline": seite['h1'],
        "description": seite['description'],
        "inLanguage": "en-GB",
        "datePublished": seite['datum'],
        "dateModified": seite['datum'],
        "author": {"@id": BASE + "#organization"},
        "publisher": {"@id": BASE + "#organization"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }]
    if seite.get('faq'):
        graph.append({"@type": "FAQPage", "@id": url + "#faq",
                      "mainEntity": [{"@type": "Question", "name": q,
                                      "acceptedAnswer": {"@type": "Answer", "text": a}}
                                     for q, a in seite['faq']]})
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
             '<h1>%s</h1>\n' % s['h1'],
             '<p class="article-meta">%s</p>\n' % s['meta_zeile'],
             S.hero(), '\n']
    teile.append('<div class="card">\n%s\n</div>\n' % '\n'.join('<p>%s</p>' % p for p in s['intro']))

    f = s['flug']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % f['titel'])
    teile.append(S.tabelle(None, f['tabelle']))
    teile.append('\n<p>%s</p>\n' % f['airlines_zeile'])
    teile.append('<ul class="clean">%s</ul>\n' % ''.join('<li>%s</li>' % a for a in f['airlines']))
    teile.append('\n'.join('<p>%s</p>' % p for p in f['absaetze']))
    teile.append('\n<p><small>%s</small></p>\n</div>\n' % f['quelle'])

    a = s['ankunft']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % a['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in a['absaetze']))
    teile.append('\n<p><a href="/en/%s">Driving times from Marsa Alam airport</a></p>\n</div>\n' % HUB)

    r = s['reisezeit']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % r['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in r['absaetze']))
    teile.append('\n<p>%s</p>\n' % r['ferien_zeile'])
    teile.append(S.tabelle(['Holiday', 'Dates'], r['ferien']))
    teile.append('\n<p>%s</p>\n<p><small>%s</small></p>\n</div>\n' % (r['ferien_hinweis'], r['ferien_quelle']))

    an = s['anreise']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % an['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in an['absaetze']))
    teile.append('\n<p><small>%s</small></p>\n</div>\n' % an['quelle'])

    teile.append('<div class="card">\n<h2>%s</h2>\n<p>%s</p>\n<div class="readnext">\n'
                 % (s['touren_titel'], s['touren_text']))
    teile.append('\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in s['touren']))
    teile.append('\n</div>\n</div>\n')

    teile.append('<div class="card faq">\n<h2>Frequently asked questions</h2>\n')
    for q, a_ in s['faq']:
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
    if anzahl == 11:
        reihe = ('Eleven airports in Germany, Austria and Switzerland have a page here: ten with a confirmed direct '
                 'flight to Marsa Alam, Geneva with open sources.')
    else:
        reihe = 'The pages are being built airport by airport. The finished ones are here; the rest follow.'
    seite = {
        'slug': HUB,
        'title': 'Marsa Alam from airports: direct flights, transfer and holidays',
        'description': 'Which airports in Germany, Austria and Switzerland fly to Marsa Alam directly, with flight '
                       'time, driving times from RMF and the school holidays by region.',
        'h1': 'Marsa Alam from airports in Germany, Austria and Switzerland',
        'meta_zeile': 'Overview · Updated 30 December 2026 · About 4 minutes to read',
        'datum': '2026-12-30',
        'stand': '30 December 2026',
        'krumen': [['Marsa Alam from airports', None]],
    }
    teile = ['<main id="main" class="container">\n', krumen_nav(seite), '\n',
             '<h1>%s</h1>\n' % seite['h1'],
             '<p class="article-meta">%s</p>\n' % seite['meta_zeile'],
             '<div class="card">\n<p>Marsa Alam has its own airport, Marsa Alam International (RMF), next to Port Ghalib. '
             'Several airlines fly there directly from Germany, Austria and Switzerland, more in winter than in summer.</p>\n'
             '<p>%s</p>\n'
             '<p>One page per airport: what flies there, on which days, how long the flight takes, how to reach the '
             'airport and when the region has school holidays. Where a source names no flight days, the page says so.</p>\n'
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

    teile.append('<div class="card">\n<h2>Arrival in Marsa Alam: who does the transfer</h2>\n'
                 '<p>The transfer from the airport to the hotel is normally arranged by the hotel or the tour operator. '
                 'On our trips pickup at the hotel is included; transfers from Marsa Alam airport are not part of them '
                 'and are not offered here.</p>\n'
                 '<p>The table gives the driving times to the resort areas, so you can see before booking how far your '
                 'hotel is from the airport.</p>\n')
    teile.append(S.tabelle(['Destination', 'Distance', 'Driving time'], TRANSFER))
    teile.append('\n<p>The times are calculated from OpenStreetMap road data for free-flowing traffic, not measured. '
                 'With traffic, roadworks or a check at the airport it takes longer.</p>\n'
                 '<p><small>Source: egyptairports.net, Marsa Alam airport transfers, read on 30 December 2026 '
                 '(calculation on OpenStreetMap data).</small></p>\n</div>\n')

    seite['faq'] = [
        ['Which airports fly to Marsa Alam directly?',
         'Ten in Germany, Austria and Switzerland with a confirmed direct flight: seven in Germany, two in Austria '
         'and one in Switzerland (Zurich). The eleventh, Geneva, has conflicting sources; that is on the Geneva page.'],
        ['How do I get from Marsa Alam airport to the hotel?',
         'Normally the hotel or the tour operator arranges the transfer. The driving times to the resort areas are in '
         'the table above.'],
        ['Can I book a transfer from Marsa Alam airport with you?',
         'No. On our trips we pick you up at the hotel; transfers from the airport are not part of them.'],
        ['When is the best time to travel to Marsa Alam?',
         'Spring and autumn. High summer is the hottest time of the year, and the water is cooler in winter.'],
    ]
    teile.append('<div class="card faq">\n<h2>Frequently asked questions</h2>\n')
    for q, a_ in seite['faq']:
        teile.append('<details><summary>%s</summary><p>%s</p></details>' % (q, a_))
    teile.append('\n</div>\n')

    teile.append('<div class="card">\n<h2>Read next</h2>\n<div class="readnext">\n'
                 '<a href="/en/marsa-alam.html"><b>Marsa Alam</b><span>The place, the reefs and the resort areas</span></a>\n'
                 '<a href="/en/marsa-alam-trips.html"><b>Marsa Alam trips</b><span>The tours with prices</span></a>\n'
                 '<a href="/en/flights-egypt.html"><b>Find flights</b><span>Choose a departure airport</span></a>\n'
                 '<a href="/en/hurghada-from-england.html"><b>Hurghada from England</b>'
                 '<span>Direct flights and the kiosk visa</span></a>\n'
                 '</div>\n</div>\n</main>')
    return seite, ''.join(teile)


def main():
    probe = '--probe' in sys.argv
    geruest = S.lies(GERUEST)
    i = geruest.find('<main')
    head, tail = geruest[:i], geruest[geruest.find('</main>') + 7:]
    dateien = sorted(glob.glob('_build/marsaalam_en/*.json'))
    seiten = []
    for d in dateien:
        s = json.load(open(d, encoding='utf-8'))
        s['daten_datei'] = os.path.basename(d)
        s.setdefault('datum', '2026-12-30')
        s.setdefault('stand', '30 December 2026')
        seiten.append(s)
    for s in seiten:
        html = S.quellenkopf(s) + head_bauen_en(head, s) + main_bauen(s) + tail
        if not probe:
            open(os.path.join('en', s['slug'] + '.html'), 'w', encoding='utf-8').write(html)
        print('  geschrieben: en/' + s['slug'] + '.html')
    hub, hub_main = hub_bauen(seiten)
    hub_html = ('<!--\n  %s\n  Stand: %s\n  Gebaut mit _build/marsaalam_en.py.\n-->\n'
                % (hub['h1'], hub['datum'])) + head_bauen_en(head, hub) + hub_main + tail
    if not probe:
        open(os.path.join('en', HUB + '.html'), 'w', encoding='utf-8').write(hub_html)
    print('  geschrieben: en/%s.html' % HUB)
    print('Seiten:', len(seiten) + 1, '| Stadtseiten:', len(seiten))
    return 0


if __name__ == '__main__':
    sys.exit(main())
