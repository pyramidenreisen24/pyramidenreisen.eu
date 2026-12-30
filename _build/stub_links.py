#!/usr/bin/env python3
"""Links auf Weiterleitungsseiten zeigen auf das Ziel, nicht auf den Stub.

Eine Weiterleitung ist eine Seite mit <meta http-equiv="refresh">. Wird eine
Seite umbenannt und der alte Name bleibt als Weiterleitung stehen, verlinken
aeltere Hubs und Listen manchmal weiter auf den alten Namen. Der Gast landet
dann auf einer Seite, die ihn sofort weiterschickt: kein Fehler, aber ein
Umweg, und in der Sitemap steht die Weiterleitung nicht.

Das Skript liest alle Weiterleitungen, ersetzt href="/alter-name" durch
href="/ziel" und schreibt nur die betroffenen Zeilen. Standard ist ein
Probelauf; mit --write wird geschrieben.

    python3 _build/stub_links.py            # Probelauf, zeigt was sich aendern wuerde
    python3 _build/stub_links.py --write    # schreiben
"""
import glob
import re
import sys

SKIP_DIRS = ('_build/', '.git/', 'images/')


def weiterleitungen():
    ziel = {}
    for f in glob.glob('**/*.html', recursive=True):
        if f.startswith(SKIP_DIRS):
            continue
        kopf = open(f, encoding='utf-8', errors='replace').read(4000)
        m = re.search(r'http-equiv="refresh" content="0;\s*url=([^"]+)"', kopf)
        if m:
            ziel[f] = m.group(1).lstrip('/')
    return ziel


def main():
    schreiben = '--write' in sys.argv
    stubs = weiterleitungen()
    treffer = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith(SKIP_DIRS) or f in stubs:
            continue
        s = open(f, encoding='utf-8', errors='replace').read()
        neu = s
        for stub, ziel in stubs.items():
            alt = 'href="/%s"' % stub
            if alt in neu:
                n = neu.count(alt)
                neu = neu.replace(alt, 'href="/%s"' % ziel)
                print('%-50s %-42s -> %-42s (%d)' % (f, stub, ziel, n))
                treffer += n
        if neu != s:
            if schreiben:
                open(f, 'w', encoding='utf-8').write(neu)
    print('Weiterleitungen: %d, Links darauf: %d, geschrieben: %s'
          % (len(stubs), treffer, 'ja' if schreiben else 'nein (Probelauf)'))


if __name__ == '__main__':
    main()
