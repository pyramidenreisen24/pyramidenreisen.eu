#!/usr/bin/env python3
"""Setzt auf Seiten, die eine BreadcrumbList im JSON-LD tragen, die sichtbare
Breadcrumb-Navigation davor. Markup und aria-label wie auf den uebrigen Seiten."""
import glob, json, re, sys

BASE = 'https://pyramidenreisen.eu'
SKIP = ('_build/', 'images/', '_internal/')
HALT = ('hu/', 'nl/', 'pl/')

def pfad(u):
    p = u[len(BASE):] if u.startswith(BASE) else u
    return p or '/'

def markup(items, seite):
    zeilen = ['<nav class="breadcrumbs" aria-label="Breadcrumb">', '<ol>']
    for i, it in enumerate(items):
        name = it.get('name', '')
        letzte = (i == len(items) - 1)
        ziel = pfad(it.get('item') or seite)
        if letzte or ziel == pfad(seite):
            zeilen.append(f'<li aria-current="page">{name}</li>')
        else:
            zeilen.append(f'<li><a href="{ziel}">{name}</a></li>')
    zeilen += ['</ol>', '</nav>', '', '']
    return '\n'.join(zeilen)

def fixe(f, trocken=False):
    s = open(f, encoding='utf-8').read()
    if 'BreadcrumbList' not in s: return None
    if re.search(r'<nav[^>]*class="[^"]*breadcrumb', s, flags=re.I): return None
    seite = BASE + '/' + (f[:-10] if f.endswith('index.html') else f)
    items = None
    for blk in re.findall(r'application/ld\+json">(.*?)</script>', s, flags=re.S):
        try: o = json.loads(blk)
        except Exception: continue
        for k in (o.get('@graph') or [o]):
            if isinstance(k, dict) and k.get('@type') == 'BreadcrumbList':
                items = k.get('itemListElement')
    if not items: return 'keine Knoten'
    m = re.search(r'<h1', s)
    if not m: return 'kein h1'
    if not trocken:
        open(f, 'w', encoding='utf-8').write(s[:m.start()] + markup(items, seite) + s[m.start():])
    return 'eingesetzt'

if __name__ == '__main__':
    trocken = '--dry' in sys.argv
    from collections import Counter
    z = Counter()
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith(SKIP) or f.startswith(HALT): continue
        r = fixe(f, trocken)
        if r:
            z[r] += 1
            if r != 'eingesetzt': print(f, r)
    print(('trocken: ' if trocken else '') + str(dict(z)))
