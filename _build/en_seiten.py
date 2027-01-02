#!/usr/bin/env python3
"""Deepens the English market pages for the UK and Ireland and adds the return links
from the English product pages.

Reuses the renderer from _build/oesterreich.py; the English product texts and the
English day flow come from _build/en_inhalt.py. No new URLs, so the sitemap is not
touched.

Aufruf:
    python3 _build/en_seiten.py --probe
    python3 _build/en_seiten.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import oesterreich as O
import en_inhalt as E

os.chdir(O.ROOT)

PRODUKTSEITEN = [
    'en/white-island-hurghada.html',
    'en/quad-safari-hurghada.html',
    'en/quad-makadi-bay-morning.html',
    'en/pferde-reiten-hurghada.html',
    'en/spa-and-massage-hurghada/index.html',
]


def ruecklink_karte():
    return ('<!-- at-ruecklink:start -->\n'
            '<div class="card">\n<h2>Travelling from the UK or Ireland</h2>\n'
            '<p>%s</p>\n%s\n</div>\n'
            '<!-- at-ruecklink:ende -->\n' % (E.RUECKLINK, O.readnext_html(E.MARKETS)))


def main():
    probe = '--probe' in sys.argv
    O.I.PRODUKTE = E.PRODUKTE
    O.I.TAGESABLAUF = E.TAGESABLAUF

    print('Vertiefung:')
    for slug, cfg in sorted(E.VERTIEFUNG.items()):
        f = slug + '.html'
        if '<!-- at-vertiefung:start -->' in O.lies(f) and '--force' not in sys.argv:
            print('  schon vertieft, übersprungen:', f)
            continue
        O.vertiefen(slug, cfg, probe)
        if not probe:
            h = O.lies(f)
            h = h.replace('<div class="card faq">\n<h2>Frequently', '<div class="card faq">\n<h2 id="faq">Frequently')
            O.schreib(f, h)

    print('Rückverweise:')
    for f in PRODUKTSEITEN:
        h = O.lies(f)
        if '<!-- at-ruecklink:start -->' in h and '--force' not in sys.argv:
            print('  schon verlinkt, übersprungen:', f)
            continue
        h = re.sub(r'<!-- at-ruecklink:start -->.*?<!-- at-ruecklink:ende -->\n?', '', h, flags=re.S)
        pos = h.find('<div class="card faq">')
        if pos < 0:
            # Seite ohne FAQ: vor der Karte "More tours" einsetzen
            mehr = h.find('<h2>More tours</h2>')
            if mehr < 0:
                print('  KEIN Einbauort:', f)
                continue
            pos = h.rindex('<div class="card', 0, mehr)
        h = h[:pos] + ruecklink_karte() + h[pos:]
        print('  ', f)
        if not probe:
            O.schreib(f, h)
    return 0


if __name__ == '__main__':
    sys.exit(main())
