#!/usr/bin/env python3
"""Einheitliche Sprachleiste und hreflang auf allen acht Planungsseiten."""
import re

SEITEN = {
 'de': ('hurghada-ausfluege.html', '/hurghada-ausfluege.html'),
 'en': ('en/hurghada-excursions.html', '/en/hurghada-excursions.html'),
 'nl': ('nl/excursies-hurghada-keuze.html', '/nl/excursies-hurghada-keuze.html'),
 'fr': ('fr/excursions-hurghada-choisir.html', '/fr/excursions-hurghada-choisir.html'),
 'hu': ('hu/hurgadai-kirandulas-valasztas.html', '/hu/hurgadai-kirandulas-valasztas.html'),
 'sv': ('sv/valja-utflykt-hurghada.html', '/sv/valja-utflykt-hurghada.html'),
 'pl': ('pl/jaka-wycieczka-hurghada.html', '/pl/jaka-wycieczka-hurghada.html'),
 'ro': ('ro/ce-excursie-hurghada.html', '/ro/ce-excursie-hurghada.html'),
}
REIHENFOLGE = ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']
LABEL = {'de': 'Sprache', 'en': 'Language', 'nl': 'Taal', 'fr': 'Langue',
         'hu': 'Nyelv', 'sv': 'Språk', 'pl': 'Język', 'ro': 'Limbă'}

for cur, (f, pfad) in SEITEN.items():
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="https://pyramidenreisen\.eu/[^"]*">\s*', '', s)
    links = ''.join(f'<link rel="alternate" hreflang="{l}" href="https://pyramidenreisen.eu{SEITEN[l][1]}">\n' for l in REIHENFOLGE)
    s = s.replace('</head>', links + '<link rel="alternate" hreflang="x-default" href="https://pyramidenreisen.eu/hurghada-ausfluege.html">\n</head>')
    teile = []
    for l in REIHENFOLGE:
        a = ' aria-current="true"' if l == cur else ''
        teile.append(f'<a href="{SEITEN[l][1]}" hreflang="{l}" lang="{l}"{a}>{l.upper()}</a>')
    bar = f'<nav class="tr-langbar" aria-label="{LABEL[cur]}"><div class="tr-langbar-in">' + ''.join(teile) + '</div></nav>\n'
    s = re.sub(r'<nav class="tr-langbar".*?</nav>\n?', '', s, flags=re.S)
    j = s.find('</nav>')
    s = s[:j + 6] + '\n' + bar + s[j + 6:]
    open(f, 'w', encoding='utf-8').write(s)
    print("Leiste gesetzt:", f)
