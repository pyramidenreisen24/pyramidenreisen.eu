#!/usr/bin/env python3
"""Englische Planungsseite fertigstellen: Link, Sprachleiste, hreflang, Verlinkung, Sitemap."""
import re, os

F = 'en/hurghada-excursions.html'
s = open(F, encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/en/hurghada-excursions.html'
DE = 'https://pyramidenreisen.eu/hurghada-ausfluege.html'

# 1. toter Link
s = s.replace('/en/el-gouna-city-tour.html', '/en/el-gouna-stadtfuehrung.html')

# 2. alte Sprachleiste raus
s = re.sub(r'<nav class="tr-langbar".*?</nav>\n?', '', s, flags=re.S)

# 3. hreflang sauber
s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', s)
s = s.replace('</head>', f'<link rel="alternate" hreflang="de" href="{DE}">\n'
                          f'<link rel="alternate" hreflang="en" href="{URL}">\n'
                          f'<link rel="alternate" hreflang="x-default" href="{DE}">\n</head>')

# 4. Sprachleiste neu, direkt nach der Kopf-Navigation
bar = ('<nav class="tr-langbar" aria-label="Language"><div class="tr-langbar-in">'
       f'<a href="/hurghada-ausfluege.html" hreflang="de" lang="de">DE</a>'
       f'<a href="/en/hurghada-excursions.html" hreflang="en" lang="en" aria-current="true">EN</a>'
       '</div></nav>\n')
j = s.find('</nav>')
s = s[:j + 6] + '\n' + bar + s[j + 6:]
open(F, 'w', encoding='utf-8').write(s)
print("EN-Seite: Leiste + hreflang gesetzt")

# 5. Verlinkung von der englischen Liste und der Startseite
def setze_link(datei, anker, block):
    t = open(datei, encoding='utf-8').read()
    if '/en/hurghada-excursions.html' in t:
        print("  schon verlinkt:", datei); return
    k = t.find(anker)
    if k < 0:
        print("  Anker fehlt:", datei); return
    t = t[:k] + block + t[k:]
    open(datei, 'w', encoding='utf-8').write(t)
    print("  Link gesetzt:", datei)

block_hub = ('<div class="card" style="margin:0 0 18px">'
  '<p style="margin:0"><strong>Not sure which tour?</strong> '
  'The decision guide goes through islands, desert, culture and diving, '
  'with pickup times, costs and what suits children: '
  '<a href="/en/hurghada-excursions.html">Which excursion from Hurghada suits me?</a></p></div>\n')
setze_link('en/tours-hurghada.html', '<h1>', block_hub)

# 6. deutsche Seite: hreflang en zeigt jetzt auf die englische Planungsseite
d = open('hurghada-ausfluege.html', encoding='utf-8').read()
d2 = re.sub(r'<link rel="alternate" hreflang="en" href="https://pyramidenreisen\.eu/en/tours-hurghada\.html">',
            f'<link rel="alternate" hreflang="en" href="{URL}">', d)
d2 = d2.replace('<a href="/en/tours-hurghada.html" hreflang="en" lang="en">EN</a>',
                '<a href="/en/hurghada-excursions.html" hreflang="en" lang="en">EN</a>')
if d2 != d:
    open('hurghada-ausfluege.html', 'w', encoding='utf-8').write(d2)
    print("DE-Seite: EN-Verweis umgestellt")

# 7. Sitemap
for sm in ('sitemap.xml', 'sitemap_index.xml'):
    if os.path.exists(sm):
        t = open(sm, encoding='utf-8').read()
        if URL not in t:
            e = f'<url><loc>{URL}</loc></url>\n'
            t = t.replace('</urlset>', e + '</urlset>')
            open(sm, 'w', encoding='utf-8').write(t)
            print("Sitemap ergänzt:", sm)
