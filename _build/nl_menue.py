#!/usr/bin/env python3
"""Vier Menuepunkte der niederlaendischen Seiten auf die neuen Themenseiten zeigen lassen.

Vorher zeigten sie alle auf /nl/alle-excursies.html. "Nijlreizen" bleibt, weil es
dafuer noch keine eigene Seite gibt.

Aufruf: python3 _build/nl_menue.py [--apply]
"""
import glob
import re
import sys

ZIELE = {
    'Cultuur &amp; geschiedenis': '/nl/cultuur-geschiedenis-hurghada.html',
    'Duiken &amp; PADI': '/nl/duiken-padi-hurghada.html',
    'Marsa Alam': '/nl/excursies-vanaf-marsa-alam.html',
    'Vluchten': '/nl/vluchten-naar-egypte.html',
}
ALT = '<a href="/nl/alle-excursies.html"%s>%s</a>'


def main():
    apply = '--apply' in sys.argv
    geaendert = 0
    je = {k: 0 for k in ZIELE}
    for f in sorted(glob.glob('nl/**/*.html', recursive=True)):
        s = open(f, encoding='utf-8').read()
        if '<nav class="tr-nav"' not in s:
            continue
        neu = s
        for label, ziel in ZIELE.items():
            # beide Schreibweisen des Labels abdecken (& und &amp;)
            for lab in (label, label.replace('&amp;', '&')):
                alt = '<a href="/nl/alle-excursies.html">%s</a>' % lab
                if alt in neu:
                    neu = neu.replace(alt, '<a href="%s">%s</a>' % (ziel, lab))
                    je[label] += 1
        if neu != s:
            geaendert += 1
            if apply:
                open(f, 'w', encoding='utf-8').write(neu)
    print(('GESCHRIEBEN' if apply else 'TROCKENLAUF'))
    print('  Seiten geaendert:', geaendert)
    for k, v in je.items():
        print('   %-28s %4d' % (k, v))


if __name__ == '__main__':
    main()
