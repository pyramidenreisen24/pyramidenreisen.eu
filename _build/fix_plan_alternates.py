#!/usr/bin/env python3
"""Entfernt hreflang-Verweise auf die Planungsseiten von Seiten, die keine Planungsseite sind."""
import re, glob

PLAN = {'hurghada-ausfluege.html', 'en/hurghada-excursions.html', 'nl/excursies-hurghada-keuze.html',
        'fr/excursions-hurghada-choisir.html', 'hu/hurgadai-kirandulas-valasztas.html',
        'sv/valja-utflykt-hurghada.html', 'pl/jaka-wycieczka-hurghada.html', 'ro/ce-excursie-hurghada.html'}
URLS = ['/hurghada-ausfluege.html', '/en/hurghada-excursions.html', '/nl/excursies-hurghada-keuze.html',
        '/fr/excursions-hurghada-choisir.html', '/hu/hurgadai-kirandulas-valasztas.html',
        '/sv/valja-utflykt-hurghada.html', '/pl/jaka-wycieczka-hurghada.html', '/ro/ce-excursie-hurghada.html']

n = 0
for f in glob.glob('**/*.html', recursive=True):
    if f in PLAN:
        continue
    s = open(f, encoding='utf-8', errors='replace').read()
    neu = s
    for u in URLS:
        neu = re.sub(r'<link rel="alternate" hreflang="[a-z-]+" href="https://pyramidenreisen\.eu' + re.escape(u) + r'">\n?', '', neu)
    if neu != s:
        open(f, 'w', encoding='utf-8').write(neu)
        n += 1
print("Seiten bereinigt:", n)
