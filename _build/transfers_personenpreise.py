#!/usr/bin/env python3
"""Sagt auf allen Seiten der sieben Nicht-Deutsch-Sprachen, dass der
Flughafentransfer pro Fahrzeug kostet, nicht pro Person.

Die Seiten stammten aus der Zeit vor dem 27.12., als der Nutzer die Preise pro
Fahrzeug entschieden hat (niedrigster Preis der vier Anbieter). Sie nannten
"ab 15 EUR pro Person" und verlinkten die Streckenseite Hurghada Stadt, auch
wenn sie von El Gouna, Makadi, Safaga oder Sahl Hasheesh handelten.

Preis je Seite nach Ziel, aus den Streckenseiten: Hurghada Stadt 15/20,
El Gouna 18/25, Makadi Bay 21/30, Sahl Hasheesh 15/23, Safaga 22/30.
Rumaenisch 5 Prozent darunter, gerundet. Der Link zeigt auf die Uebersicht
der jeweiligen Sprache, weil es die Streckenseiten nur auf Deutsch gibt.

Aufruf:
    python3 _build/transfers_personenpreise.py [--dry]
"""
import os, re, glob, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

PREIS = {'hurghada': (15, 20), 'el-gouna': (18, 25), 'makadi': (21, 30),
         'sahl-hasheesh': (15, 23), 'safaga': (22, 30)}
WORT = {'en': 'per vehicle', 'fr': 'par véhicule', 'nl': 'per voertuig', 'ro': 'pe vehicul',
        'sv': 'per fordon', 'pl': 'za pojazd', 'hu': 'járművenként'}
HUB = {'en': '/en/airport-transfer-hurghada.html', 'fr': '/fr/transfert-aeroport-hurghada.html',
       'hu': '/hu/repuloteri-transzfer-hurgada.html', 'nl': '/nl/luchthavenvervoer-hurghada.html',
       'pl': '/pl/transfer-lotnisko-hurghada.html', 'ro': '/ro/transfer-aeroport-hurghada.html',
       'sv': '/sv/flygplatstransfer-hurghada.html'}
ALT_LINK = {'en': '/en/hurghada-private-transfer.html', 'ro': '/ro/transfer-hurghada.html'}
PERSON = re.compile(r'(\d+)\s*(?:€|euro|euros)\s*(?:per person|par personne|de persoană|per persoon|za osobę|osobę|na osobu)')
NOTIZ = re.compile(r'\s*\((?:page in German|page en allemand|Seite auf Deutsch|pagina în germană|pagina in het Duits|sida på tyska|strona po niemiecku)\)')


def ziel(datei):
    n = os.path.basename(datei)
    for k in ['el-gouna', 'makadi', 'sahl-hasheesh', 'safaga']:
        if k in n:
            return k
    return 'hurghada'


def main(dry=False):
    gesamt = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        L = f.split('/')[0]
        if L not in WORT:
            continue
        h = open(f, encoding='utf-8').read()
        if 'transfer' not in h.lower():
            continue
        if not PERSON.search(h):
            continue
        z = ziel(f)
        pkw, van = PREIS[z]
        if L == 'ro':
            pkw, van = int(pkw * 0.95 + 0.5), int(van * 0.95 + 0.5)
        neu = h
        # 1) Link auf die Uebersicht der Sprache, wenn die Seite ein anderes Ziel beschreibt
        if z != 'hurghada' and L in ALT_LINK and ALT_LINK[L] in neu:
            neu = neu.replace('href="%s"' % ALT_LINK[L], 'href="%s"' % HUB[L])
            neu = NOTIZ.sub('', neu)
        # 2) Personenpreis auf Fahrzeugpreis, aber nur direkt beim Transfer

        flug = ('airport', 'aéroport', 'aeroport', 'luchthaven', 'flygplats', 'lotnisk', 'repülőtér', 'flughafen')
        alt = (14, 15) if L == 'ro' else (15,)

        def ersetzen(m):
            if int(m.group(1)) not in alt:
                return m.group(0)
            fenster = neu[max(0, m.start() - 110):m.start()].lower()
            if 'transfer' in fenster and any(k in fenster for k in flug):
                return '%d € %s' % (pkw, WORT[L])
            return m.group(0)

        neu = PERSON.sub(ersetzen, neu)
        if neu != h:
            if not dry:
                open(f, 'w', encoding='utf-8').write(neu)
            print('%-58s %-12s %d -> %d EUR' % (f, z, 15, pkw))
            gesamt += 1
    print('Dateien geaendert:', gesamt)


if __name__ == '__main__':
    main('--dry' in sys.argv)
