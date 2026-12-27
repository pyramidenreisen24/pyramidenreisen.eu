#!/usr/bin/env python3
"""Nachzügler beim Ablauf-Block: fünf Seiten mit anderem Aufbau."""
import re

KOPF = {'de': 'So läuft der Tag ab', 'en': 'How the day runs', 'fr': 'Le déroulement de la journée',
        'nl': 'Zo verloopt de dag', 'sv': 'Så går dagen', 'pl': 'Jak wygląda dzień',
        'ro': 'Cum decurge ziua', 'hu': 'Így telik a nap'}
FUENF = {
 'de': 'Abholung am Hotel zwischen 13:00 und 13:30 Uhr, zurück gegen 19:00 Uhr. Die Tour dauert rund fünf Stunden, die genaue Abholzeit bestätigen wir bei der Buchung.',
 'en': 'Pickup at your hotel between 13:00 and 13:30, back around 19:00. The tour lasts about five hours; we confirm the exact pickup time when you book.',
 'fr': "Prise en charge à l’hôtel entre 13:00 et 13:30, retour vers 19:00. La sortie dure environ cinq heures ; nous confirmons l’heure exacte à la réservation.",
 'nl': 'Ophalen bij het hotel tussen 13:00 en 13:30, terug rond 19:00. De tocht duurt ongeveer vijf uur; de precieze ophaaltijd bevestigen we bij de boeking.',
 'sv': 'Upphämtning på hotellet mellan 13:00 och 13:30, tillbaka omkring 19:00. Turen varar ungefär fem timmar; exakt upphämtningstid bekräftar vi vid bokningen.',
 'ro': 'Preluare de la hotel între 13:00 și 13:30, întoarcere în jurul orei 19:00. Excursia durează aproximativ cinci ore; ora exactă de preluare o confirmăm la rezervare.',
 'hu': 'Elvitel a szállodától 13:00 és 13:30 között, visszaérkezés 19:00 körül. A túra körülbelül öt óra; a pontos elviteli időt a foglalásnál igazoljuk vissza.',
}
# 1. Kopfzeile an die Seite anpassen (RO, HU) und Absatz ersetzen
FIX = [('ro/safari-atv-hurghada.html', 'Cum se desfășoară ziua', 'ro'),
       ('hu/quad-szafari-hurgada.html', 'Hogyan telik a nap', 'hu')]
for f, kopf, L in FIX:
    s = open(f, encoding='utf-8').read()
    h = s.find(f'<h2>{kopf}</h2>')
    if h < 0: print("Kopf fehlt", f); continue
    p1 = s.find('<p>', h)
    if 0 < p1 - h < 200:
        p2 = s.find('</p>', p1)
        s = s[:p1] + f'<p>{FUENF[L]}</p>' + s[p2 + 4:]
    else:  # Liste statt Absatz: Absatz direkt nach der Überschrift einfügen
        s = s[:h + len(f'<h2>{kopf}</h2>')] + f'\n<p>{FUENF[L]}</p>' + s[h + len(f'<h2>{kopf}</h2>'):]
    open(f, 'w', encoding='utf-8').write(s); print("geändert", f)

# 2. FR/SV: Absatz nach der Überschrift einfügen (Block nutzt eine Liste)
for f, kopf, L in [('fr/quad-safari-hurghada.html', 'Le déroulement de la journée', 'fr'),
                   ('sv/quad-safari-hurghada.html', 'Så går dagen', 'sv')]:
    s = open(f, encoding='utf-8').read()
    h = s.find(f'<h2>{kopf}</h2>')
    if h < 0: print("Kopf fehlt", f); continue
    s = s[:h + len(f'<h2>{kopf}</h2>')] + f'\n<p>{FUENF[L]}</p>' + s[h + len(f'<h2>{kopf}</h2>'):]
    open(f, 'w', encoding='utf-8').write(s); print("geändert", f)

# 3. NL Quad: ganzen Block vor den Buchungsblock setzen
f = 'nl/quad-safari-hurghada.html'
s = open(f, encoding='utf-8').read()
if KOPF['nl'] not in s:
    anker = s.find('class="card booking-request"')
    start = s.rfind('<div', 0, anker)
    block = ('<div class="card">\n<h2>Zo verloopt de dag</h2>\n'
             f'<p>{FUENF["nl"]}</p>\n<ol><li>Ophalen bij het hotel.</li>'
             '<li>Uitleg en proefrit.</li><li>Door de woestijn, met fotostops.</li>'
             '<li>Terug naar het hotel.</li></ol>\n</div>\n\n')
    s = s[:start] + block + s[start:]
    open(f, 'w', encoding='utf-8').write(s); print("geändert", f)

# 4. NL Luxor: Block vor die FAQ-Karte setzen
f = 'nl/luxor-excursie-hurghada.html'
s = open(f, encoding='utf-8').read()
if KOPF['nl'] not in s:
    anker = s.find('class="card faq"')
    start = s.rfind('<div', 0, anker)
    block = ('<div class="card">\n<h2>Zo verloopt de dag</h2>\n'
             '<p>Ophalen bij het hotel rond 05:30, terug rond 20:00. De dag duurt ongeveer 14 tot 15 uur en gaat dagelijks door. '
             'De precieze ophaaltijd bevestigen we bij de boeking.</p>\n'
             '<ol><li>Ophalen bij het hotel – rond 05:30.</li><li>Rit naar Luxor – door de woestijn, met een pauze onderweg.</li>'
             '<li>Karnak en het Dal der Koningen – de stops van de dag.</li><li>Terugreis – rond 20:00 bij het hotel.</li></ol>\n</div>\n\n')
    s = s[:start] + block + s[start:]
    open(f, 'w', encoding='utf-8').write(s); print("geändert", f)
