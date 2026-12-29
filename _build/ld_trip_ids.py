#!/usr/bin/env python3
"""Jedes Produkt auf einer Seite bekommt eine eigene @id.
Gleiche Produkte (gleiche Bildkennung und gleicher Preis) werden zu einem Knoten zusammengefasst,
der vollstaendigere bleibt. @id = Seite + '#trip-' + Kennung aus dem Produktbild."""
import glob, json, re, sys
from collections import Counter

BASE = 'https://pyramidenreisen.eu'
SKIP = ('_build/', 'images/', '_internal/')

def seite_url(f):
    return BASE + '/' + (f[:-10] if f.endswith('index.html') else f)

def kennung(k):
    img = k.get('image')
    if isinstance(img, dict): img = img.get('url', '')
    m = re.search(r'/images/([^/]+)/', img or '')
    if m: return m.group(1)
    offs = k.get('offers')
    p = offs.get('price') if isinstance(offs, dict) else None
    return f'preis-{p}' if p else 'produkt'

def preis(k):
    offs = k.get('offers')
    if isinstance(offs, dict): return str(offs.get('price'))
    if isinstance(offs, list) and offs: return str(offs[0].get('price'))
    return None

def bearbeite(f, trocken=False):
    s = open(f, encoding='utf-8').read()
    if '"TouristTrip"' not in s: return None
    url = seite_url(f)
    geparst = []
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, flags=re.S):
        try: o = json.loads(m.group(2))
        except Exception: continue
        geparst.append((m, o))
    trips = [k for _, o in geparst for k in (o.get('@graph') or [o])
             if isinstance(k, dict) and k.get('@type') == 'TouristTrip']
    ids = [k.get('@id') for k in trips if k.get('@id')]
    if not [i for i, n in Counter(ids).items() if n > 1]:
        return None
    gruppen = {}
    for k in trips:
        gruppen.setdefault((kennung(k), preis(k)), []).append(k)
    behalten, entfernt = [], []
    for ks in gruppen.values():
        ks.sort(key=lambda k: -len(json.dumps(k)))
        behalten.append(ks[0]); entfernt += ks[1:]
    vergeben = set()
    for k in behalten:
        basis = f'{url}#trip-{kennung(k)}'
        neu, i = basis, 2
        while neu in vergeben:
            neu = f'{basis}-{i}'; i += 1
        vergeben.add(neu); k['@id'] = neu
    raus = {id(k) for k in entfernt}
    neu_s = s
    for m, o in reversed(geparst):
        if not isinstance(o, dict): continue
        knoten = o.get('@graph') if isinstance(o.get('@graph'), list) else [o]
        if not any(isinstance(k, dict) and k.get('@type') == 'TouristTrip' for k in knoten): continue
        if isinstance(o.get('@graph'), list):
            o['@graph'] = [k for k in o['@graph'] if id(k) not in raus]
        text = json.dumps(o, ensure_ascii=False)
        if text != m.group(2):
            neu_s = neu_s[:m.start(2)] + text + neu_s[m.end(2):]
    if not trocken and neu_s != s:
        open(f, 'w', encoding='utf-8').write(neu_s)
    return (len(trips), len(behalten), len(entfernt), [(kennung(k), preis(k)) for k in entfernt])

if __name__ == '__main__':
    trocken = '--dry' in sys.argv
    n = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith(SKIP): continue
        r = bearbeite(f, trocken)
        if r:
            n += 1
            print(f'{f}: Knoten {r[0]} -> {r[1]}, entfernt {r[2]} {r[3]}')
    print(('trocken: ' if trocken else '') + f'Seiten bearbeitet: {n}')
