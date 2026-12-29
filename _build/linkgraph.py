#!/usr/bin/env python3
"""Interne Verlinkung: eingehende Links je Seite, ohne Navigation und Fusszeile."""
import glob, re, os, collections, json, sys

def seiten():
    return [f for f in glob.glob('**/*.html', recursive=True)
            if not f.startswith(('_build/', 'images/'))]

def ziel(href, quelle):
    h = href.split('#')[0].split('?')[0].strip()
    if not h or h.startswith(('mailto:', 'tel:', 'javascript:', 'data:')):
        return None
    if h.startswith('http'):
        if 'pyramidenreisen.eu' not in h: return None
        h = h.split('pyramidenreisen.eu', 1)[1]
    if h.startswith('/'): pfad = h.lstrip('/')
    else:
        pfad = os.path.normpath(os.path.join(os.path.dirname(quelle), h))
    if pfad.endswith('/') or pfad == '': pfad += 'index.html'
    if not pfad.endswith('.html'): pfad = pfad.rstrip('/') + '/index.html'
    return pfad

def main():
    alle = set(seiten())
    eingehend = collections.Counter(); eingehend_mit_nav = collections.Counter()
    quelle_ziel = collections.defaultdict(set)
    for f in alle:
        s = open(f, encoding='utf-8', errors='ignore').read()
        alle_hrefs = re.findall(r'<a\b[^>]*href="([^"]+)"', s)
        ohne = re.sub(r'<nav\b.*?</nav>|<footer\b.*?</footer>', '', s, flags=re.S)
        ohne = re.sub(r'<[^>]*class="[^"]*tr-langbar[^"]*".*?</(div|nav)>', '', ohne, flags=re.S)
        inhalt = re.findall(r'<a\b[^>]*href="([^"]+)"', ohne)
        for h in alle_hrefs:
            z = ziel(h, f)
            if z and z != f: eingehend_mit_nav[z] += 1
        for h in inhalt:
            z = ziel(h, f)
            if z and z != f:
                eingehend[z] += 1; quelle_ziel[z].add(f)
    wenig = [(z, eingehend[z]) for z in alle if eingehend[z] < 3]
    print('Seiten gesamt:', len(alle))
    print('Seiten mit weniger als 3 eingehenden Inhaltslinks:', len(wenig))
    print('davon mit 0:', sum(1 for _, n in wenig if n == 0),
          '| mit 1:', sum(1 for _, n in wenig if n == 1),
          '| mit 2:', sum(1 for _, n in wenig if n == 2))
    print('\nVerteilung (Inhaltslinks): 0 / 1-2 / 3-9 / 10+')
    b = [0, 0, 0, 0]
    for z in alle:
        n = eingehend[z]
        b[0 if n == 0 else 1 if n < 3 else 2 if n < 10 else 3] += 1
    print(b)
    json.dump({'wenig': sorted(wenig, key=lambda x: x[1]),
               'eingehend': dict(eingehend),
               'quellen': {k: sorted(v) for k, v in quelle_ziel.items()}},
              open('/tmp/linkgraph.json', 'w'), ensure_ascii=False)
    for z, n in sorted(wenig, key=lambda x: x[1])[:25]:
        print(f'  {n:2d}  {z}')

if __name__ == '__main__':
    main()
