#!/usr/bin/env python3
"""Repariert quad-touren-hurghada.html: der FAQ-Block steht im DOCTYPE, nicht im Body.

Der Block wird aus dem Praefix herausgeschnitten, der Praefix wieder zu
<!DOCTYPE html>, und der Block als eigener FAQ-Abschnitt in den Body gesetzt,
vor die Karte "Wellness und Massage". Canonical, Preise und Texte bleiben.

Aufruf: python3 _build/quad_touren_kopf.py [--apply]
"""
import re
import sys

DATEI = 'quad-touren-hurghada.html'
ZIEL = '<div class="card">\n<h2>Wellness und Massage</h2>'


def main():
    apply = '--apply' in sys.argv
    s = open(DATEI, encoding='utf-8').read()

    m = re.match(r'<!DOCTYPE(.*?) html>\s*', s, re.S)
    assert m, 'Praefix nicht gefunden'
    block = m.group(1).strip()
    assert block.startswith('<details>') and block.endswith('</details>'), 'Block sieht anders aus'
    assert s.count('<details>') == block.count('<details>'), 'es gibt weitere details im Dokument'
    assert ZIEL in s, 'Zielstelle nicht gefunden'

    neu = '<!DOCTYPE html>\n' + s[m.end():]
    faq = ('<div class="card faq"><h2>Häufige Fragen</h2>' + block + '</div>\n')
    assert neu.count(ZIEL) == 1
    neu = neu.replace(ZIEL, faq + ZIEL, 1)

    # Kontrollen
    assert neu.count('<!DOCTYPE html>') == 1
    assert neu.count('<html') == 1 and neu.count('</html>') == 1
    assert neu.count('<head>') == 1 and neu.count('</head>') == 1
    assert neu.count('<body>') == 1
    assert neu.find('<details>') > neu.find('<body>'), 'FAQ steht noch vor dem Body'

    print(('GESCHRIEBEN' if apply else 'TROCKENLAUF'),
          '| FAQ-Bloecke:', neu.count('<details>'),
          '| Zeichen vorher/nachher:', len(s), len(neu))
    if apply:
        open(DATEI, 'w', encoding='utf-8').write(neu)


if __name__ == '__main__':
    main()
