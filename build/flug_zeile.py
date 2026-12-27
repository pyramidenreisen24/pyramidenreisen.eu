#!/usr/bin/env python3
"""Flugtouren: Zeile mit dem Hinweis, dass das Ticket vorab bezahlt wird."""
import re, glob

DATEIEN = set("""agypten-highlights-von-hurghada.html
drei-tage-kairo-assuan-abu-simbel-luxor-marsa-alam.html
en/cairo-aswan-abu-simbel-luxor-three-days-marsa-alam.html
en/cairo-aswan-abu-simbel-two-days-marsa-alam.html
en/cairo-day-trip-marsa-alam.html
en/cairo-three-days-marsa-alam.html
en/cairo-two-days-marsa-alam.html
en/egypt-highlights-hurghada.html
en/luxor-and-cairo-two-days-flight.html
en/luxor-and-cairo-two-days-marsa-alam.html
fr/le-caire-depuis-marsa-alam.html
hu/kair-marsa-alambol.html
kairo-assuan-abu-simbel-zwei-tage-marsa-alam.html
kairo-drei-tage-marsa-alam.html
kairo-tagesausflug-marsa-alam.html
luxor-kairo-zwei-tage-marsa-alam.html
luxor-und-kairo-zwei-tage-mit-flug.html
nl/kairo-dagtrip-marsa-alam.html
pl/kair-z-marsa-alam.html
ro/cairo-assuan-abu-simbel-doua-zile-marsa-alam.html
ro/cairo-doua-zile-cu-avionul-marsa-alam.html
ro/cairo-trei-zile-marsa-alam.html
ro/excursie-o-zi-cairo-marsa-alam.html
ro/highlights-egipt-hurghada.html
ro/luxor-cairo-doua-zile-marsa-alam.html
ro/luxor-si-cairo-doua-zile-cu-avionul.html
ro/trei-zile-cairo-assuan-abu-simbel-luxor-marsa-alam.html
sv/kairo-fran-marsa-alam.html
zwei-tage-kairo-marsa-alam-mit-flug.html""".split())

ALT = {'de': 'Deutschsprachige Betreuung, Zahlung vor Ort.',
       'en': 'English-speaking support, payment on site.',
       'ro': 'Asistență în limba română, plata la fața locului.',
       'nl': 'Nederlandstalige begeleiding, betaling ter plaatse.',
       'fr': 'Accompagnement en français, paiement sur place.',
       'sv': 'Svensk support, betalning på plats.',
       'pl': 'Obsługa po polsku, płatność na miejscu.',
       'hu': 'Magyar nyelvű segítség, fizetés a helyszínen.'}
NEU = {'de': 'Deutschsprachige Betreuung, Zahlung vor Ort. Das Flugticket wird im Voraus bezahlt.',
       'en': 'English-speaking support, payment on site. The flight ticket is paid in advance.',
       'ro': 'Asistență în limba română, plata la fața locului. Biletul de avion se plătește în avans.',
       'nl': 'Nederlandstalige begeleiding, betaling ter plaatse. Het vliegticket wordt vooraf betaald.',
       'fr': 'Accompagnement en français, paiement sur place. Le billet d’avion est payé à l’avance.',
       'sv': 'Svensk support, betalning på plats. Flygbiljetten betalas i förskott.',
       'pl': 'Obsługa po polsku, płatność na miejscu. Bilet lotniczy jest opłacany z góry.',
       'hu': 'Magyar nyelvű segítség, fizetés a helyszínen. A repülőjegyet előre kell kifizetni.'}

n = 0
for f in sorted(DATEIEN):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else 'de'
    if L not in NEU: continue
    if ALT[L] in s:
        s = s.replace(ALT[L], NEU[L])
        open(f, 'w', encoding='utf-8').write(s); n += 1
    else:
        print("  Text nicht gefunden:", f)
print("Flugtouren geändert:", n)
