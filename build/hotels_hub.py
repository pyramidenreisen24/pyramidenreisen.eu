#!/usr/bin/env python3
"""Traegt die Abholseiten in den Hotel-Hub und in die Sitemaps ein.

Datenquelle: /tmp/hotels-registry.json - Liste {name, area, slug, lang:['de','en']}
Der Block im Hub steht zwischen den Markern, damit ein spaeterer Lauf ihn ersetzt.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'
S, E = '<!-- HOTEL-ABHOLUNG:START -->', '<!-- HOTEL-ABHOLUNG:END -->'
AREAS = ['Hurghada', 'Makadi Bay', 'Sahl Hasheesh', 'Soma Bay', 'El Gouna', 'Safaga']

def block(lang, reg):
    out = [S]
    if lang == 'de':
        out.append('<div class="card">\n<h2>Alle Hotels nach Gebiet: welche Touren dort abholen</h2>')
        out.append('<p>Zu jedem Haus steht auf der eigenen Seite, welche Touren dort abholen, wie lange die Fahrt zum Bootsanleger dauert und wie die Abholung läuft. Kein Stern, keine Note, keine Zimmerzahl: nur die Abholung.</p>')
    else:
        out.append('<div class="card">\n<h2>All hotels by area: which tours pick up there</h2>')
        out.append('<p>Each hotel page shows which tours pick up there, how long the drive to the boat jetty takes and how pickup works. No stars, no ratings, no room counts: just the pickup.</p>')
    for a in AREAS:
        items = sorted([r for r in reg if r['area'] == a and lang in r['lang']], key=lambda r: r['name'])
        if not items: continue
        out.append(f'<h3>{a}</h3>\n<ul class="clean">')
        for r in items:
            url = (f"/hotels/{r['slug']}.html" if lang == 'de' else f"/en/hotels/{r['slug']}.html")
            out.append(f'<li><a href="{url}">{r["name"]}</a></li>')
        out.append('</ul>')
    out.append('</div>')
    out.append(E)
    return '\n'.join(out)

def patch(path, lang, reg):
    h = open(path, encoding='utf-8').read()
    new = block(lang, reg)
    if S in h and E in h:
        h = re.sub(re.escape(S) + r'.*?' + re.escape(E), new, h, flags=re.S)
    else:
        i = h.rindex('<div class="card">')  # vor die letzte Karte
        h = h[:i] + new + '\n\n' + h[i:]
    open(path, 'w', encoding='utf-8').write(h)
    print('hub', path, 'ok')

def sitemap(path, urls):
    if not os.path.exists(path): return
    h = open(path, encoding='utf-8').read()
    add = ''.join(f'<url><loc>{BASE}{u}</loc><lastmod>2026-12-29</lastmod></url>\n' for u in urls if u not in h)
    if add:
        h = h.replace('</urlset>', add + '</urlset>')
        open(path, 'w', encoding='utf-8').write(h)
    print('sitemap', path, 'added', add.count('<url>'))

def main():
    reg = json.load(open('/tmp/hotels-registry.json', encoding='utf-8'))
    patch('hotels/index.html', 'de', reg)
    patch('en/hotels/index.html', 'en', reg)
    sitemap('sitemap-de.xml', [f"/hotels/{r['slug']}.html" for r in reg if 'de' in r['lang']])
    sitemap('sitemap-en.xml', [f"/en/hotels/{r['slug']}.html" for r in reg if 'en' in r['lang']])

if __name__ == '__main__':
    main()
