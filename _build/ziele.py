#!/usr/bin/env python3
"""Erzeugt den Block "Ausflugsziele" auf der Startseite.

Zaehlt die Touren je Ziel aus den Seiten selbst (JSON-LD TouristTrip) und
nimmt den niedrigsten Preis, der auf einer dieser Seiten steht. Wird der
Block erneut erzeugt, ersetzt er den alten zwischen den Markern.
"""
import re, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

ZIELE = [
    ('Hurghada',     'touren-hurghada.html',           'karten'),
    ('Marsa Alam',   'marsa-alam-ausfluege.html',      'liste'),
    ('El Gouna',     'el-gouna-ausfluege.html',        'liste'),
    ('Luxor',        'luxor-ausfluege-hurghada.html',  'tabelle'),
    ('Kairo',        'kairo-ausfluege-hurghada.html',  'tabelle'),
]

def read(f):
    with open(f, encoding='utf-8', errors='replace') as fh:
        return fh.read()

def preis_und_einheit(f):
    h = read(f)
    preis = None
    for blk in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', h):
        try:
            d = json.loads(blk)
        except Exception:
            continue
        for o in (d if isinstance(d, list) else [d]):
            if isinstance(o, dict) and o.get('@type') == 'TouristTrip':
                off = o.get('offers') or {}
                if isinstance(off, list):
                    off = off[0]
                v = off.get('price') or off.get('lowPrice')
                if v is not None:
                    try:
                        preis = float(str(v).replace(',', '.'))
                    except ValueError:
                        pass
    if preis is None:
        m = re.search(r'ab (\d[\d.,]*) ?€', h)
        if m:
            preis = float(m.group(1).replace('.', '').replace(',', '.'))
    if preis is None:
        return None, None
    einheit = 'pro Person'
    m = re.search(r'ab %s ?€\s*(pro [A-Za-zäöüß]+)' % re.escape(('%g' % preis).replace('.', ',')), h)
    if m:
        einheit = m.group(1)
    else:
        m = re.search(r'ab [\d.,]+ ?€\s*(pro [A-Za-zäöüß]+)', h)
        if m:
            einheit = m.group(1)
    return preis, einheit

def touren(hub, art):
    h = read(hub)
    if art == 'karten':
        teile = h.split('<div class="tcard-b">')[1:]
        links = []
        for c in teile:
            m = re.search(r'href="(/?([a-z0-9\-]+)\.html)"', c)
            if m:
                links.append(m.group(2) + '.html')
        # der Link steht vor dem Block; deshalb zusaetzlich die Karten selbst lesen
        links = re.findall(r'<a class="tcard" href="/([a-z0-9\-]+\.html)"', h)
    elif art == 'tabelle':
        links = []
        for tr in re.findall(r'(?is)<tr[^>]*>(.*?)</tr>', h):
            m = re.search(r'href="(/?([a-z0-9\-]+)\.html)"', tr)
            if m:
                links.append(m.group(2) + '.html')
    else:
        body = re.sub(r'(?s)<nav.*?</nav>', ' ', h)
        body = re.sub(r'(?s)<footer.*?</footer>', ' ', body)
        body = re.sub(r'(?s)<header.*?</header>', ' ', body)
        links = []
        for li in re.findall(r'(?is)<li[^>]*>(.*?)</li>', body):
            m = re.search(r'href="(/?([a-z0-9\-]+)\.html)"', li)
            if m:
                links.append(m.group(2) + '.html')
    out = []
    for x in dict.fromkeys(links):
        if not os.path.exists(x):
            continue
        if 'TouristTrip' not in read(x):
            continue
        out.append(x)
    return out

def baue_block():
    zeilen = []
    daten = []
    for name, hub, art in ZIELE:
        if not os.path.exists(hub):
            print('HUB FEHLT:', hub, file=sys.stderr)
            continue
        ts = touren(hub, art)
        preise = [(preis_und_einheit(t), t) for t in ts]
        preise = [(p, t) for p, t in preise if p[0]]
        if not preise:
            print('KEIN PREIS:', hub, file=sys.stderr)
            continue
        (minp, einheit), minf = min(preise, key=lambda x: x[0][0])
        n = len(ts)
        daten.append({'ziel': name, 'hub': hub, 'touren': n, 'ab': minp, 'einheit': einheit, 'guenstigste': minf})
        preis_txt = ('%g' % minp).replace('.', ',') + ' € ' + einheit
        zeilen.append('<li><a href="/%s">%s</a><span>%d Touren, ab %s</span></li>' % (hub, name, n, preis_txt))
    block = ('<!-- ziele:start -->\n<div class="card">\n\n<h2>Ausflugsziele in Ägypten</h2>\n\n'
             '<p>Wie viele Touren wir ab jedem Ort anbieten und was die günstigste davon kostet. '
             'Die Zahlen zählen unsere eigenen Tourenseiten und ändern sich, sobald eine Tour dazukommt.</p>\n\n'
             '<ul class="tour-list">\n' + '\n'.join(zeilen) + '\n</ul>\n\n</div>\n<!-- ziele:end -->')
    return block, daten

def main():
    block, daten = baue_block()
    seite = read('index.html')
    if '<!-- ziele:start -->' in seite:
        neu = re.sub(r'(?s)<!-- ziele:start -->.*?<!-- ziele:end -->', block, seite)
    else:
        anker = '<div class="card">\n\n<h2>Weitere Touren mit Preis</h2>'
        if anker not in seite:
            print('ANKER FEHLT in index.html', file=sys.stderr)
            return 1
        neu = seite.replace(anker, block + '\n\n' + anker, 1)
    if neu != seite:
        with open('index.html', 'w', encoding='utf-8') as fh:
            fh.write(neu)
    for d in daten:
        print('%(ziel)-12s %(touren)3d Touren  ab %(ab)g € %(einheit)s  (%(guenstigste)s)' % d)
    return 0

if __name__ == '__main__':
    sys.exit(main())
