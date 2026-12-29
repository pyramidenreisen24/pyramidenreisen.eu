#!/usr/bin/env python3
"""Setzt "Transfer" in das Menue aller acht Sprachen, direkt vor dem Hotels-Eintrag.

Die Uebersichten gibt es in allen acht Sprachen (siehe transfers_sprachen.py),
also bekommt jede Sprachfassung ihren eigenen Eintrag und ihre eigene Adresse.
Ein zweiter Lauf aendert nichts: Seiten, deren Menue den Eintrag schon hat,
werden uebersprungen.

Aufruf:
    python3 _build/menue_transfer.py
"""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

ZIEL = {
    'de': ('/flughafentransfer.html', 'Transfer'),
    'en': ('/en/airport-transfer-hurghada.html', 'Transfer'),
    'fr': ('/fr/transfert-aeroport-hurghada.html', 'Transfert'),
    'hu': ('/hu/repuloteri-transzfer-hurgada.html', 'Transzfer'),
    'nl': ('/nl/luchthavenvervoer-hurghada.html', 'Transfer'),
    'pl': ('/pl/transfer-lotnisko-hurghada.html', 'Transfer'),
    'ro': ('/ro/transfer-aeroport-hurghada.html', 'Transfer'),
    'sv': ('/sv/flygplatstransfer-hurghada.html', 'Transfer'),
}


def sprache(h):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', h)
    if not m:
        return None
    L = m.group(1).lower()[:2]
    return L if L in ZIEL else None


def main():
    geaendert = {}
    uebersprungen = 0
    ohne_sprache = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        h = open(f, encoding='utf-8', errors='replace').read()
        if 'class="tr-nav-in"' not in h:
            continue
        L = sprache(h)
        if not L:
            ohne_sprache += 1
            continue
        href, label = ZIEL[L]
        menue = re.search(r'(?s)<div class="tr-nav-in">.*?</div>', h)
        if menue and 'href="%s"' % href in menue.group(0):
            uebersprungen += 1
            continue
        eintrag = '<a href="%s">%s</a>' % (href, label)

        def setzen(m):
            block = m.group(0)
            hotels = re.search(r'<a href="[^"]*"[^>]*>[^<]*(?:Hotel|Hotels|Hôtels|Hoteluri|Hotelek|Hotell|Hotele)[^<]*</a>', block)
            if hotels:
                return block[:hotels.start()] + eintrag + block[hotels.start():]
            return block.replace('</div>', eintrag + '</div>', 1)

        neu, k = re.subn(r'(?s)<div class="tr-nav-in">.*?</div>', setzen, h, count=1)
        if k != 1:
            raise SystemExit('Menue nicht gefunden: %s' % f)
        if neu == h:
            continue
        open(f, 'w', encoding='utf-8').write(neu)
        geaendert[L] = geaendert.get(L, 0) + 1
    print('Menue ergaenzt:', geaendert, '| schon vorhanden:', uebersprungen, '| ohne Sprache:', ohne_sprache)


if __name__ == '__main__':
    main()
