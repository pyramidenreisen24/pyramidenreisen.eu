#!/usr/bin/env python3
"""Alle Sprachvarianten der 2010-Zeile ersetzen, Flugtouren mit Hinweis auf das Ticket."""
import re, glob

ALT = {
 'de': ['Seit Februar 2010 für Gäste am Roten Meer'],
 'en': ['Since February 2010 for guests on the Red Sea', 'Serving guests on the Red Sea since February 2010'],
 'ro': ['Din februarie 2010 pentru oaspeții de pe Marea Roșie', 'În slujba oaspeților de la Marea Roșie din februarie 2010'],
 'fr': ['Au service des clients de la mer Rouge depuis février 2010', 'Depuis février 2010 au service des hôtes de la mer Rouge'],
 'nl': ['Sinds februari 2010 voor gasten aan de Rode Zee'],
 'sv': ['Sedan februari 2010 för gäster vid Röda havet'],
 'pl': ['Od lutego 2010 dla gości nad Morzem Czerwonym'],
 'hu': ['2010 februárja óta a Vörös-tenger vendégeiért'],
}
NEU = {'de': 'Deutschsprachige Betreuung, Zahlung vor Ort, keine Anzahlung.',
       'en': 'English-speaking support, payment on site, no deposit.',
       'ro': 'Asistență în limba română, plata la fața locului, fără avans.',
       'nl': 'Nederlandstalige begeleiding, betaling ter plaatse, geen aanbetaling.',
       'fr': 'Accompagnement en français, paiement sur place, sans acompte.',
       'sv': 'Svensk support, betalning på plats, ingen förskottsbetalning.',
       'pl': 'Obsługa po polsku, płatność na miejscu, bez zaliczki.',
       'hu': 'Magyar nyelvű segítség, fizetés a helyszínen, előleg nélkül.'}
FLUG_NEU = {'de': 'Deutschsprachige Betreuung, Zahlung vor Ort. Das Flugticket wird im Voraus bezahlt.',
            'en': 'English-speaking support, payment on site. The flight ticket is paid in advance.',
            'ro': 'Asistență în limba română, plata la fața locului. Biletul de avion se plătește în avans.',
            'nl': 'Nederlandstalige begeleiding, betaling ter plaatse. Het vliegticket wordt vooraf betaald.',
            'fr': 'Accompagnement en français, paiement sur place. Le billet d’avion est payé à l’avance.',
            'sv': 'Svensk support, betalning på plats. Flygbiljetten betalas i förskott.',
            'pl': 'Obsługa po polsku, płatność na miejscu. Bilet lotniczy jest opłacany z góry.',
            'hu': 'Magyar nyelvű segítség, fizetés a helyszínen. A repülőjegyet előre kell kifizetni.'}
FLUG = set("""agypten-highlights-von-hurghada.html drei-tage-kairo-assuan-abu-simbel-luxor-marsa-alam.html
en/cairo-aswan-abu-simbel-luxor-three-days-marsa-alam.html en/cairo-aswan-abu-simbel-two-days-marsa-alam.html
en/cairo-day-trip-marsa-alam.html en/cairo-three-days-marsa-alam.html en/cairo-two-days-marsa-alam.html
en/egypt-highlights-hurghada.html en/luxor-and-cairo-two-days-flight.html en/luxor-and-cairo-two-days-marsa-alam.html
fr/le-caire-depuis-marsa-alam.html hu/kair-marsa-alambol.html kairo-assuan-abu-simbel-zwei-tage-marsa-alam.html
kairo-drei-tage-marsa-alam.html kairo-tagesausflug-marsa-alam.html luxor-kairo-zwei-tage-marsa-alam.html
luxor-und-kairo-zwei-tage-mit-flug.html nl/kairo-dagtrip-marsa-alam.html pl/kair-z-marsa-alam.html
ro/cairo-assuan-abu-simbel-doua-zile-marsa-alam.html ro/cairo-doua-zile-cu-avionul-marsa-alam.html
ro/cairo-trei-zile-marsa-alam.html ro/excursie-o-zi-cairo-marsa-alam.html ro/highlights-egipt-hurghada.html
ro/luxor-cairo-doua-zile-marsa-alam.html ro/luxor-si-cairo-doua-zile-cu-avionul.html
ro/trei-zile-cairo-assuan-abu-simbel-luxor-marsa-alam.html sv/kairo-fran-marsa-alam.html
zwei-tage-kairo-marsa-alam-mit-flug.html""".split())

n = 0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else 'de'
    if L not in ALT: continue
    vorher = s
    ziel = FLUG_NEU[L] if f in FLUG else NEU[L]
    for a in ALT[L]:
        s = s.replace(a, ziel)
    # Flugtouren: die volle Zeile mit "keine Anzahlung" durch die Ticket-Fassung ersetzen
    if f in FLUG and NEU[L] in s:
        s = s.replace(NEU[L], FLUG_NEU[L])
    if s != vorher:
        open(f, 'w', encoding='utf-8').write(s); n += 1
print("Seiten geändert:", n)
