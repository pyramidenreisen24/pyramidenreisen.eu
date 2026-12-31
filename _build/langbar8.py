#!/usr/bin/env python3
"""Achtsprachige Sprachleiste auf allen Seiten, gleiche Reihenfolge, fehlende Sprachen auf die Startseite."""
import re, glob, sys

REIHEN = ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']
START = {'de': '/', 'en': '/en/', 'fr': '/fr/', 'hu': '/hu/', 'nl': '/nl/', 'pl': '/pl/', 'ro': '/ro/', 'sv': '/sv/'}
LABEL = {'de': 'Sprache', 'en': 'Language', 'nl': 'Taal', 'fr': 'Langue',
         'hu': 'Nyelv', 'sv': 'Språk', 'pl': 'Język', 'ro': 'Limbă'}
SPRACHEN = {'de': ('',), 'en': ('en/',), 'fr': ('fr/',), 'hu': ('hu/',), 'nl': ('nl/',),
            'pl': ('pl/',), 'ro': ('ro/',), 'sv': ('sv/',)}

trocken = '--apply' not in sys.argv
NUR = [x for x in sys.argv[1:] if not x.startswith('--')]
stat = {}
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith('_internal') or f.startswith('ar/') or f.startswith('egypt-2027/'):
        continue
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    if not m:
        continue
    cur = m.group(1).lower()[:2]
    if cur not in REIHEN:
        continue
    if NUR and cur not in NUR:
        continue
    alt = re.search(r'<nav class="tr-langbar".*?</nav>', s, re.S)
    vorhanden = {}
    # Zuerst die hreflang-Verweise der Seite: sie sagen, welche Fassung es gibt.
    # Die Leiste kann veraltet sein (Hub oder Planungsseite statt echter Seite).
    for l, u in re.findall(r'<link rel="alternate" hreflang="([a-z]{2})" href="https://pyramidenreisen\.eu([^"]*)">', s):
        vorhanden.setdefault(l, u or '/')
    if alt:
        for h, l in re.findall(r'<a href="([^"]+)" hreflang="([^"]+)"', alt.group(0)):
            vorhanden.setdefault(l, h)
    if cur not in vorhanden:
        can = re.search(r'<link rel="canonical" href="https://pyramidenreisen\.eu([^"]*)"', s)
        vorhanden[cur] = can.group(1) if can else '/' + f
    teile = []
    for l in REIHEN:
        ziel = vorhanden.get(l, START[l])
        a = ' aria-current="true"' if l == cur else ''
        teile.append(f'<a href="{ziel}" hreflang="{l}" lang="{l}"{a}>{l.upper()}</a>')
    bar = f'<nav class="tr-langbar" aria-label="{LABEL[cur]}"><div class="tr-langbar-in">' + ''.join(teile) + '</div></nav>'
    neu = re.sub(r'<nav class="tr-langbar".*?</nav>', bar, s, flags=re.S, count=1) if alt else s
    if not alt:
        i = s.find('<main')
        neu = s[:i] + bar + '\n' + s[i:]
    if neu != s:
        stat[cur] = stat.get(cur, 0) + 1
        if not trocken:
            open(f, 'w', encoding='utf-8').write(neu)
print(("TROCKENLAUF " if trocken else "GESCHRIEBEN ") + str(stat))
