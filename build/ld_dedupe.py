# Doppelte JSON-LD-Knoten (Organization, WebSite, TravelAgency, CollectionPage,
# BreadcrumbList, FAQPage, VideoObject) auf einen reduzieren. Reine Strukturkorrektur,
# keine neuen Angaben.
import re, glob, json, sys, collections
TROCKEN = '--schreiben' not in sys.argv
SINGLE = {'Organization','WebSite','TravelAgency','CollectionPage','BreadcrumbList','FAQPage','VideoObject'}

def typ_von(node):
    t = node.get('@type')
    if isinstance(t, list): return tuple(t)
    return t

def video_schluessel(node):
    # Gleiche Video-ID zaehlt als dasselbe Video, auch wenn die Domain wechselt
    # (youtube.com gegen youtube-nocookie.com).
    for feld in ('embedUrl', 'contentUrl', 'url'):
        wert = node.get(feld) or ''
        m = re.search(r'/embed/([A-Za-z0-9_-]{6,})', wert) or re.search(r'[?&]v=([A-Za-z0-9_-]{6,})', wert)
        if m: return m.group(1)
        if wert: return wert
    return json.dumps(node, sort_keys=True)

def dumps(d):
    return json.dumps(d, ensure_ascii=False, separators=(', ', ': '))

geaendert = 0; entfernt = 0
for f in sorted(glob.glob('**/*.html', recursive=True)):
    s = open(f, encoding='utf-8').read()
    treffer = list(re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S))
    if not treffer: continue
    bloecke = []
    for m in treffer:
        try: d = json.loads(m.group(1))
        except Exception: d = None
        bloecke.append({'m': m, 'd': d, 'weg': False})
    # Bestand aufnehmen: (typ, schluessel) -> [(blockindex, nodeindex oder None)]
    bestand = collections.defaultdict(list)
    for bi, b in enumerate(bloecke):
        d = b['d']
        if not isinstance(d, dict): continue
        if '@graph' in d and isinstance(d['@graph'], list):
            for ni, node in enumerate(d['@graph']):
                if isinstance(node, dict):
                    t = typ_von(node)
                    if t in SINGLE or (isinstance(t, tuple) and any(x in SINGLE for x in t)):
                        bestand[t].append((bi, ni, node))
        else:
            t = typ_von(d)
            if t in SINGLE or (isinstance(t, tuple) and any(x in SINGLE for x in t)):
                bestand[t].append((bi, None, d))
    aenderung = False
    for t, liste in bestand.items():
        if len(liste) < 2: continue
        if 'VideoObject' in (t if isinstance(t, tuple) else (t,)):
            gruppen = collections.defaultdict(list)
            for e in liste: gruppen[video_schluessel(e[2])].append(e)
        else:
            gruppen = {t: liste}
        for schluessel, gruppe in gruppen.items():
            if len(gruppe) < 2: continue
            gruppe = sorted(gruppe, key=lambda e: -len(e[2].keys()))
            behalten = gruppe[0]
            for bi, ni, node in gruppe[1:]:
                b = bloecke[bi]
                if ni is None:
                    b['weg'] = True
                else:
                    d = b['d']
                    if node in d['@graph']: d['@graph'].remove(node)
                entfernt += 1; aenderung = True
            if aenderung and behalten[1] is not None:
                b = bloecke[behalten[0]]
                if not b['d'].get('@graph'): b['weg'] = True
    if not aenderung: continue
    geaendert += 1
    if TROCKEN: continue
    # neu schreiben: von hinten nach vorne
    for b in sorted(bloecke, key=lambda x: -x['m'].start()):
        m = b['m']
        if b['weg']:
            s = s[:m.start()] + s[m.end():]
            # leere Zeile danach entfernen
            s = re.sub(r'\n{2,}', '\n', s, count=1)
        else:
            neu = '<script type="application/ld+json">' + dumps(b['d']) + '</script>'
            if neu != m.group(0):
                s = s[:m.start()] + neu + s[m.end():]
    open(f, 'w', encoding='utf-8').write(s)
print('Seiten geaendert:', geaendert, '| Knoten entfernt:', entfernt, '|', 'trocken' if TROCKEN else 'geschrieben')
