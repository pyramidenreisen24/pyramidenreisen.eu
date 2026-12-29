#!/usr/bin/env python3
"""Vier Reiseziel-Seiten nannten fuer den Flughafentransfer noch 15 EUR,
obwohl 15 EUR der Preis fuer Hurghada Stadt ist. El Gouna kostet 18 (PKW)
und 25 (Van), Safaga 22 und 30.

Betroffen waren nur Metatexte, der Article-Knoten und eine FAQ-Zeile; der
sichtbare Fliesstext war beim Deploy schon auf "Festpreis pro Fahrzeug"
gezogen worden, ohne Zahl.

Diese Seiten haben keinen Generator, sie sind von Hand geschrieben. Das
Skript ist deshalb die einzige Stelle, an der die Korrektur steht, und
gleichzeitig die Sperre dagegen, dass die Zahl bei einer spaeteren
Ueberarbeitung zurueckkommt.

Aufruf:
    python3 _build/transfers_personenpreise_ziele.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

EDITS = [
    ('el-gouna.html',
     'Flughafentransfer ab 15 €',
     'Flughafentransfer ab 18 € pro Fahrzeug'),
    ('el-gouna.html',
     '<p>Ja, privat ab 15 € pro Person.',
     '<p>Ja, privat ab 18 € pro Fahrzeug (PKW bis 3 Personen), 25 € im Van bis 8 Personen.'),
    ('en/el-gouna.html',
     'airport transfer from 15 €',
     'airport transfer from 18 € per vehicle'),
    ('safaga-ausfluege.html',
     '<span>ab 15 € pro Person</span>',
     '<span>ab 22 € pro Fahrzeug</span>'),
    ('safaga.html',
     'Flughafentransfer ab 15 €',
     'Flughafentransfer ab 22 € pro Fahrzeug'),
    ('safaga.html',
     '<p>Privat ab 15 € pro Person.',
     '<p>Privat ab 22 € pro Fahrzeug (PKW bis 3 Personen), 30 € im Van bis 8 Personen.'),
    ('en/safaga.html',
     'airport transfer from 15 €',
     'airport transfer from 22 € per vehicle'),
    ('en/safaga-trips.html',
     'the airport transfer from 15 €',
     'the airport transfer from 22 € per vehicle'),
]

for f, alt, neu in EDITS:
    s = open(f, encoding='utf-8').read()
    n = s.count(alt)
    if n == 0:
        print('nichts zu tun (oder schon ersetzt):', f, '|', alt[:45])
        continue
    open(f, 'w', encoding='utf-8').write(s.replace(alt, neu))
    print('%-24s %d Stelle(n): %s' % (f, n, alt[:45]))
