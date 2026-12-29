#!/usr/bin/env python3
"""Entfernt ueberzaehlige > am Zeilenende im Kopf.

Steht hinter einem meta-Tag ein zweites >, schiebt der Browser den Rest des
Kopfes als Text in den Body; oben links erscheint dann ">>>" ueber dem Logo.

Aufruf: python3 _build/kopf_klammer.py [--apply]
"""
import glob
import re
import sys

PAT = re.compile(r'^(<meta [^>]*>)[ \t]*>+[ \t]*$', re.M)
PAT2 = re.compile(r'^(<link [^>]*>)[ \t]*>+[ \t]*$', re.M)


def main():
    apply = '--apply' in sys.argv
    seiten = 0
    stellen = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('_internal'):
            continue
        s = open(f, encoding='utf-8', errors='replace').read()
        i = s.find('</head>')
        if i < 0:
            continue
        kopf, rest = s[:i], s[i:]
        neu, n1 = PAT.subn(r'\1', kopf)
        neu, n2 = PAT2.subn(r'\1', neu)
        if n1 + n2:
            seiten += 1
            stellen += n1 + n2
            if apply:
                open(f, 'w', encoding='utf-8').write(neu + rest)
    print(('GESCHRIEBEN' if apply else 'TROCKENLAUF'))
    print('  Seiten:', seiten, ' Stellen:', stellen)


if __name__ == '__main__':
    main()
