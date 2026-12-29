#!/usr/bin/env python3
"""Traegt die sieben Transfer-Uebersichten in die Sitemaps ihrer Sprache ein.
Aufruf: python3 _build/transfers_sitemap.py"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
NEU = {'sitemap-en.xml': '/en/airport-transfer-hurghada.html',
       'sitemap-fr.xml': '/fr/transfert-aeroport-hurghada.html',
       'sitemap-hu.xml': '/hu/repuloteri-transzfer-hurgada.html',
       'sitemap-nl.xml': '/nl/luchthavenvervoer-hurghada.html',
       'sitemap-pl.xml': '/pl/transfer-lotnisko-hurghada.html',
       'sitemap-ro.xml': '/ro/transfer-aeroport-hurghada.html',
       'sitemap-sv.xml': '/sv/flygplatstransfer-hurghada.html'}
for f, pfad in NEU.items():
    s = open(f, encoding='utf-8').read()
    url = 'https://pyramidenreisen.eu' + pfad
    if url in s:
        print('schon drin', f); continue
    eintrag = '<url><loc>%s</loc><lastmod>2026-12-29</lastmod></url>' % url
    locs = re.findall(r'<url><loc>([^<]+)</loc>', s)
    naechste = next((l for l in locs if l > url), None)
    if naechste:
        s = s.replace('<url><loc>%s</loc>' % naechste, eintrag + '\n<url><loc>%s</loc>' % naechste, 1)
    else:
        s = s.replace('</urlset>', eintrag + '\n</urlset>', 1)
    open(f, 'w', encoding='utf-8').write(s)
    print('ergaenzt', f)
