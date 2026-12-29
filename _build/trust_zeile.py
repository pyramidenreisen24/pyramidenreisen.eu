#!/usr/bin/env python3
"""Ersetzt "Seit Februar 2010 ..." durch die belegbare Zeile."""
import re, glob

ALT = ['Seit Februar 2010 für Gäste am Roten Meer',
       'Since February 2010 for guests on the Red Sea',
       'Serving guests on the Red Sea since February 2010',
       'Din februarie 2010 pentru oaspeții de pe Marea Roșie',
       'În slujba oaspeților de la Marea Roșie din februarie 2010']
NEU = {'de': 'Deutschsprachige Betreuung, Zahlung vor Ort, keine Anzahlung.',
       'en': 'English-speaking support, payment on site, no deposit.',
       'ro': 'Asistență în limba română, plata la fața locului, fără avans.',
       'nl': 'Nederlandstalige begeleiding, betaling ter plaatse, geen aanbetaling.',
       'fr': 'Accompagnement en français, paiement sur place, sans acompte.',
       'sv': 'Svensk support, betalning på plats, ingen förskottsbetalning.',
       'pl': 'Obsługa po polsku, płatność na miejscu, bez zaliczki.',
       'hu': 'Magyar nyelvű segítség, fizetés a helyszínen, előleg nélkül.'}
# Flugtouren: dort ist "keine Anzahlung" nicht wahr, das Ticket wird vorab bezahlt
FLUG = {'kairo-tagesausflug-marsa-alam.html', 'zwei-tage-kairo-marsa-alam-mit-flug.html',
        'luxor-und-kairo-zwei-tage-mit-flug.html', 'kairo-assuan-abu-simbel-zwei-tage-marsa-alam.html',
        'kairo-drei-tage-marsa-alam.html', 'drei-tage-kairo-assuan-abu-simbel-luxor-marsa-alam.html',
        'agypten-highlights-von-hurghada.html', 'luxor-kairo-zwei-tage-marsa-alam.html'}
OHNE_ANZAHLUNG = {'de': 'Deutschsprachige Betreuung, Zahlung vor Ort.',
                  'en': 'English-speaking support, payment on site.',
                  'ro': 'Asistență în limba română, plata la fața locului.',
                  'nl': 'Nederlandstalige begeleiding, betaling ter plaatse.',
                  'fr': 'Accompagnement en français, paiement sur place.',
                  'sv': 'Svensk support, betalning på plats.',
                  'pl': 'Obsługa po polsku, płatność na miejscu.',
                  'hu': 'Magyar nyelvű segítség, fizetés a helyszínen.'}

n = 0; flug = 0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else 'de'
    if L not in NEU: continue
    vorher = s
    basis = f.split('/')[-1]
    for a in ALT:
        s = s.replace(a, OHNE_ANZAHLUNG[L] if basis in FLUG else NEU[L])
    if s != vorher:
        open(f, 'w', encoding='utf-8').write(s); n += 1
        if basis in FLUG: flug += 1
print("Seiten geändert:", n, "| davon Flugtouren:", flug)
