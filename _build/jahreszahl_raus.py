#!/usr/bin/env python3
"""Entfernt "seit 2010 im Aegypten-Tourismus, 16 Jahre" von den drei Stellen.

Nur deutsche Seiten: Startseite (Aufzaehlungspunkt), ueber-uns.html
(Angaben zum Betrieb), warum-pyramiden-reisen-eu.html (erster Punkt im Raster).
Nicht betroffen: "ab 16 Jahren" (Quad-Alter) und "Zustand von 2010" (Hotel-Seite RO).
"""
import re
import sys

REGELN = [
    ('index.html',
     re.compile(r'\s*<li>Unser Team ist seit 2010[^<]*</li>')),
    ('ueber-uns.html',
     re.compile(r'<br>Seit 2010 im Ägypten-Tourismus, 16 Jahre Erfahrung<br>')),
    ('warum-pyramiden-reisen-eu.html',
     re.compile(r'\s*<div class="warum-pt"><h2>Seit 2010 im Ägypten-Tourismus</h2>.*?</div>', re.S)),
]


def main():
    apply = '--apply' in sys.argv
    fehler = 0
    for pfad, rx in REGELN:
        s = open(pfad, encoding='utf-8').read()
        treffer = rx.findall(s)
        if not treffer:
            print('NICHT GEFUNDEN:', pfad)
            fehler += 1
            continue
        print('%-32s %d Treffer, %d Zeichen' % (pfad, len(treffer), sum(len(t) for t in treffer)))
        if apply:
            s = rx.sub('', s, count=1)
            open(pfad, 'w', encoding='utf-8').write(s)
    print('GESCHRIEBEN' if apply else 'TROCKENLAUF')
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
