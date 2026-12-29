#!/usr/bin/env python3
"""Entfernt doppelte hreflang-Zeilen (gleiche Sprache, gleiche Adresse).

Aufruf: python3 _build/hreflang_dedupe.py [--apply]
"""
import glob
import re
import sys

ALT = re.compile(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">')


def main():
    apply = '--apply' in sys.argv
    seiten = 0
    zeilen = 0
    beispiele = []
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('_internal') or f.startswith('www.'):
            continue
        s = open(f, encoding='utf-8', errors='replace').read()
        gesehen, weg = set(), 0
        teile, letzte = [], 0
        for m in ALT.finditer(s):
            if m.group(1) in gesehen:
                teile.append(s[letzte:m.start()])
                weg += 1
            else:
                gesehen.add(m.group(1))
                teile.append(s[letzte:m.start()])
            letzte = m.end() if m.group(1) in gesehen else m.start()
        # einfacher: Zeichenbereiche der Duplikate entfernen
        weg = 0
        gesehen = set()
        streichen = []
        for m in ALT.finditer(s):
            if m.group(1) in gesehen:
                streichen.append((m.start(), m.end()))
                weg += 1
            else:
                gesehen.add(m.group(1))
        neu_text = s
        for a, b in reversed(streichen):
            neu_text = neu_text[:a] + neu_text[b:]
        if weg:
            seiten += 1
            zeilen += weg
            if len(beispiele) < 5:
                beispiele.append((f, weg))
            if apply:
                open(f, 'w', encoding='utf-8').write(neu_text)
    print(('GESCHRIEBEN' if apply else 'TROCKENLAUF'))
    print('  Seiten mit doppelten Zeilen:', seiten)
    print('  entfernte Zeilen:          ', zeilen)
    for f, n in beispiele:
        print('   ', f, n)


if __name__ == '__main__':
    main()
