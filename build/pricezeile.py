#!/usr/bin/env python3
"""Entfernt die alte Preiszeile (.price-box) aus den Tour-Seiten.

Der Preis steht einmal pro Seite in der Anfragekarte. Die Zeile im alten
Preis-Block war eine zweite Fundstelle derselben Zahl. Der Rest des Blocks
(Ueberschrift, Text) bleibt stehen. Idempotent.
"""
import glob, os, re, sys

LANGS = ['.', 'en', 'ro', 'fr', 'pl', 'hu', 'sv', 'nl']
PAT = re.compile(r'(?s)[ \t]*<div class="price-box">.*?</div>\s*\n?')

def main():
    n_files = n_hits = 0
    for L in LANGS:
        for f in sorted(glob.glob(os.path.join(L, '*.html'))):
            h = open(f, encoding='utf-8', errors='ignore').read()
            new, k = PAT.subn('', h)
            if k:
                open(f, 'w', encoding='utf-8').write(new)
                n_files += 1
                n_hits += k
    print('Dateien %d, Preiszeilen entfernt %d' % (n_files, n_hits))

if __name__ == '__main__':
    main()
