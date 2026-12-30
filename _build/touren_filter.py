#!/usr/bin/env python3
"""Haengt assets/touren-filter.js an die Tourenuebersichten (nicht an Hotelseiten).

Kriterium: mindestens 40 Karten (.tcard) und kein Hotelseiten-Name.
Wiederholbar: ein vorhandener Tag wird nicht doppelt gesetzt.

    python3 _build/touren_filter.py [--apply]
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPLY = '--apply' in sys.argv
TAG = '<script src="/assets/touren-filter.js?v=20261230a" defer></script>'
HOTEL = re.compile(r'(ausfluege|excursii|trips-from|excursions-from)', re.I)


def main():
    ziel = []
    for dp, _, fs in os.walk(ROOT):
        if '/.git' in dp or '/assets' in dp or '/_build' in dp:
            continue
        for fn in fs:
            if not fn.endswith('.html') or HOTEL.search(fn):
                continue
            p = os.path.join(dp, fn)
            t = open(p, encoding='utf-8', errors='replace').read()
            if len(re.findall(r'class="tcard', t)) < 40:
                continue
            if TAG in t or 'id="trfilter"' in t:
                continue
            ziel.append(p)
    print('Seiten mit Filter:', len(ziel))
    for p in ziel:
        print('  ', os.path.relpath(p, ROOT))
        if APPLY:
            t = open(p, encoding='utf-8', errors='replace').read()
            t = t.replace('</body>', TAG + '\n</body>', 1)
            open(p, 'w', encoding='utf-8').write(t)
    print('GESCHRIEBEN' if APPLY else 'TROCKENLAUF')


if __name__ == '__main__':
    main()
