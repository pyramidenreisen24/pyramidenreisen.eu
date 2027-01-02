#!/usr/bin/env python3
"""Verweise von den fünf Kernprodukten auf die Österreich-Seiten und Eintrag der
neuen Österreich-Seiten im Hub "Anreise aus Deutschland, Österreich und der Schweiz".

Die Karten stehen zwischen <!-- at-ruecklink:start --> und <!-- at-ruecklink:ende -->,
damit ein zweiter Lauf sie ersetzt und nicht verdoppelt. Titel, Description und Preise
der Produktseiten bleiben unberührt.

Aufruf:
    python3 _build/oesterreich_ruecklinks.py --probe
    python3 _build/oesterreich_ruecklinks.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

LINKS = [
    ('/hurghada-aus-oesterreich.html', 'Gäste aus Österreich',
     'Flüge, Visum, Ankunft und Touren'),
    ('/hurghada-ab-wien.html', 'Hurghada ab Wien', 'Linienflug, Transfer, Ferien'),
    ('/hurghada-ab-graz.html', 'Hurghada ab Graz', 'Corendon, Nile Air, Eurowings'),
    ('/hurghada-ab-linz.html', 'Hurghada ab Linz', 'Corendon donnerstags'),
    ('/hurghada-ab-salzburg.html', 'Hurghada ab Salzburg', 'Eurowings, ganzjährig'),
]

SEITEN = {
    'white-island-hurghada.html':
        'Die Sandbank liegt im offenen Meer und hängt an den Gezeiten. Gäste aus Österreich '
        'legen sie deshalb auf den zweiten Tag nach der Ankunft, nicht auf den Ankunftstag.',
    'quad-ausflug.html':
        'Die Quad-Tour läuft am Vormittag oder am Nachmittag. Mit dem Mittwochsflug ab Graz '
        'passt sie auf den Freitag, mit dem Donnerstagsflug ab Linz ebenfalls.',
    'quad-ausflug-makadi-bay-vormittag-wueste.html':
        'Die Vormittagstour ist die kürzere Tour und lässt den Nachmittag frei. Wer mit dem '
        'Donnerstagsflug ab Linz anreist, hat den Freitag dafür.',
    'pferde-reiten-hurghada.html':
        'Die Reitzeit liegt am Morgen oder zum Sonnenuntergang. Mit dem Linienflug ab Wien ist '
        'der Tag frei wählbar, mit den Veranstalterflügen ab Graz und Linz nicht.',
    'hammam-massage-und-spa/index.html':
        'Hammam und Massage lassen sich um die anderen Touren herum legen, weil der Termin '
        'abgestimmt wird. Für Gäste aus Österreich passt ein Spa-Tag gut auf den Abflugtag.',
}

HUB = 'hurghada-ab-flughaefen.html'
NEUE = [
    ('/hurghada-ab-innsbruck.html', 'Hurghada ab Innsbruck', 'über München und Wien'),
    ('/hurghada-ab-klagenfurt.html', 'Hurghada ab Klagenfurt', 'über Wien, Graz und Salzburg'),
    ('/hurghada-ab-bregenz.html', 'Hurghada ab Bregenz', 'über Zürich und München'),
    ('/hurghada-ab-eisenstadt.html', 'Hurghada ab Eisenstadt', 'über den Flughafen Wien'),
    ('/hurghada-ab-st-poelten.html', 'Hurghada ab St. Pölten', 'mit dem Zug zum Flughafen Wien'),
    ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
     'Klima, Ferienwochen, Koffer'),
]


def readnext(links):
    return ('<div class="readnext">\n'
            + '\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in links)
            + '\n</div>')


def karte(f, text):
    return ('<!-- at-ruecklink:start -->\n'
            '<div class="card">\n<h2>Für Gäste aus Österreich</h2>\n'
            '<p>%s</p>\n<p>Anreise, Visum und Ferientermine stehen auf den Seiten für '
            'Österreich:</p>\n%s\n</div>\n'
            '<!-- at-ruecklink:ende -->\n' % (text, readnext(LINKS)))


def main():
    probe = '--probe' in sys.argv
    for f, text in SEITEN.items():
        h = open(f, encoding='utf-8').read()
        if '<!-- at-ruecklink:start -->' in h and '--force' not in sys.argv:
            print('  schon verlinkt, übersprungen (--force ersetzt):', f)
            continue
        vorher = h
        h = re.sub(r'<!-- at-ruecklink:start -->.*?<!-- at-ruecklink:ende -->\n?', '', h, flags=re.S)
        pos = h.find('<div class="card faq">')
        if pos < 0:
            print('  KEIN FAQ-Kasten:', f)
            continue
        h = h[:pos] + karte(f, text) + h[pos:]
        print('  %s: %d -> %d Bytes' % (f, len(vorher), len(h)))
        if not probe:
            open(f, 'w', encoding='utf-8').write(h)

    # Hub: neue Seiten ohne eigenen Flughafen
    h = open(HUB, encoding='utf-8').read()
    vorher = h
    h = re.sub(r'<!-- at-hub:start -->.*?<!-- at-hub:ende -->\n?', '', h, flags=re.S)
    block = ('<!-- at-hub:start -->\n<div class="card">\n'
             '<h2>Österreich ohne eigenen Flughafen</h2>\n'
             '<p>Von Innsbruck, Klagenfurt, Bregenz, Eisenstadt und St. Pölten gibt es keine '
             'Hurghada-Verbindung, die sich belegen lässt. Diese Seiten nennen den Weg über den '
             'nächsten Flughafen und die Ferientermine des Bundeslandes.</p>\n%s\n</div>\n'
             '<!-- at-hub:ende -->\n' % readnext(NEUE))
    ziel = h.find('<div class="card">\n<h2>Weiterlesen</h2>')
    if ziel < 0:
        print('  Hub: Weiterlesen-Karte nicht gefunden')
    else:
        h = h[:ziel] + block + h[ziel:]
        print('  %s: %d -> %d Bytes' % (HUB, len(vorher), len(h)))
        if not probe:
            open(HUB, 'w', encoding='utf-8').write(h)
    return 0


if __name__ == '__main__':
    sys.exit(main())
