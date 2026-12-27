#!/usr/bin/env python3
"""Flugtouren: Zahlungszeile im Buchungskasten auf das Ticket umstellen."""
import re

FLUG = """agypten-highlights-von-hurghada.html drei-tage-kairo-assuan-abu-simbel-luxor-marsa-alam.html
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
zwei-tage-kairo-marsa-alam-mit-flug.html""".split()

ALT = {
 'de': 'Zahlung vor Ort, keine Vorauszahlung',
 'en': 'Payment on site, no prepayment',
 'ro': 'Plata la fața locului, fără avans',
 'fr': 'Paiement sur place, sans acompte',
 'sv': 'Betalning på plats, ingen förskottsbetalning',
 'pl': 'Płatność na miejscu, bez zaliczki',
 'hu': 'Fizetés a helyszínen, előleg nélkül',
 'nl': 'Betaling ter plaatse, geen aanbetaling'}
NEU = {
 'de': 'Flugticket im Voraus, Rest vor Ort',
 'en': 'Flight ticket in advance, rest on site',
 'ro': 'Biletul de avion în avans, restul la fața locului',
 'fr': 'Billet d’avion à l’avance, le reste sur place',
 'sv': 'Flygbiljett i förskott, resten på plats',
 'pl': 'Bilet lotniczy z góry, resztę na miejscu',
 'hu': 'A repülőjegy előre, a többi a helyszínen',
 'nl': 'Vliegticket vooraf, rest ter plaatse'}

n = 0
for f in FLUG:
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else 'de'
    if L not in ALT: continue
    if ALT[L] in s:
        s = s.replace(ALT[L], NEU[L])
        open(f, 'w', encoding='utf-8').write(s); n += 1
    else:
        print("  Zeile fehlt:", f)
print("Kästen umgestellt:", n)
