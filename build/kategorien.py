#!/usr/bin/env python3
"""Kategorieblock mit gezaehlten Touren je Kategorie auf der Hurghada-Uebersicht."""
import re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
KATS = [
    ('Bootstouren & Inseln', 'bootstouren-inseln-hurghada.html'),
    ('Schnorchelausflüge',   'schnorchelausfluege-hurghada.html'),
    ('Private Bootstouren',  'private-bootstouren-hurghada.html'),
    ('Delfintouren',         'delfin-aktivitaeten-hurghada.html'),
    ('Quad-Touren',          'quad-touren-hurghada.html'),
    ('Wüstensafaris',        'wuestensafaris-hurghada.html'),
    ('Jeep-Safaris',         'exklusive-jeeptour.html'),
    ('Kultur & Geschichte',  'kultur-geschichte-hurghada.html'),
    ('Tauchen & PADI',       'tauchen-padi-hurghada.html'),
    ('Nilkreuzfahrten',      'nilkreuzfahrten-hurghada.html'),
    ('Wassersport',          'wassersport-hurghada.html'),
    ('Seereisen',            'seereisen-hurghada.html'),
]
def read(f):
    return open(f, encoding='utf-8', errors='replace').read()
def anzahl(f):
    h = read(f)
    links = []
    for tr in re.findall(r'(?is)<tr[^>]*>(.*?)</tr>', h):
        m = re.search(r'href="(/?([a-z0-9\-]+)\.html)"', tr)
        if m:
            links.append(m.group(2) + '.html')
    if not links:
        links = re.findall(r'<a class="tcard" href="/([a-z0-9\-]+\.html)"', h)
    if not links:
        for li in re.findall(r'(?is)<li[^>]*>(.*?)</li>', h):
            m = re.search(r'href="(/?([a-z0-9\-]+)\.html)"', li)
            if m:
                links.append(m.group(2) + '.html')
    gut = [x for x in dict.fromkeys(links)
           if os.path.exists(x) and ('TouristTrip' in read(x) or 'ItemList' in read(x))]
    return len(gut)
def main():
    zeilen = []
    for name, f in KATS:
        if not os.path.exists(f):
            print('FEHLT:', f, file=sys.stderr)
            continue
        n = anzahl(f)
        if not n:
            print('KEINE TOUREN GEZAEHLT:', f, file=sys.stderr)
            continue
        zeilen.append('<li><a href="/%s">%s</a><span>%d %s</span></li>' % (f, name, n, 'Tour' if n == 1 else 'Touren'))
    block = ('<!-- kategorien:start -->\n<div class="card">\n\n<h2>Touren nach Kategorie</h2>\n\n'
             '<p>Alle Touren ab Hurghada, nach Art sortiert. Die Zahl zählt die Touren, die in der jeweiligen '
             'Kategorie aufgeführt sind.</p>\n\n<ul class="tour-list">\n' + '\n'.join(zeilen)
             + '\n</ul>\n\n</div>\n<!-- kategorien:end -->')
    seite = read('touren-hurghada.html')
    if '<!-- kategorien:start -->' in seite:
        neu = re.sub(r'(?s)<!-- kategorien:start -->.*?<!-- kategorien:end -->', block, seite)
    else:
        m = re.search(r'(?s)(<h2[^>]*>[^<]*(?:Bootstouren|Inseln)[^<]*</h2>)', seite)
        if not m:
            print('ANKER FEHLT in touren-hurghada.html', file=sys.stderr); return 1
        neu = seite[:m.start(1)] + block + '\n\n' + seite[m.start(1):]
    if neu != seite:
        open('touren-hurghada.html', 'w', encoding='utf-8').write(neu)
    print(block.split('<ul class="tour-list">')[1].split('</ul>')[0])
    return 0
if __name__ == '__main__':
    sys.exit(main())
