#!/usr/bin/env python3
"""Waechter: in der Videokarte darf nur das Video stehen, kein Inhalt der Seite.

Die Videokarte ist <section class="tr-video"> mit einem iframe darin. Sie hat
overflow:hidden und ein festes Seitenverhaeltnis. Fehlt hinter dem iframe das
schliessende Tag, rutschen alle folgenden Karten in die Karte: der Gast sieht
Video, dann Footer, und was dazwischen steht, ist unsichtbar.

Eine Tag-Zaehlung findet das nicht - die Zahlen sind ausgeglichen, schief ist
nur die Reihenfolge. Dieser Pruefer baut den Baum und schaut nach, was
tatsaechlich IM Container liegt.

Zweite Regel: ein Textknoten, der nur aus ">" oder "<" besteht, ist ein Fehler.
So etwas bleibt zurueck, wenn beim Reparieren ein Zeichen aus einem Tag faellt -
im Quelltext kaum zu sehen, auf der Seite steht dann ein einzelnes ">" ueber
dem Footer.

Verdaechtig ist eine Videokarte, wenn darin
  - eine weitere Karte (div mit class card) steckt, oder
  - mehr als eine Ueberschrift steht, oder
  - mehr als 400 Zeichen Text stehen.
Eine einzige Ueberschrift als Bildunterschrift und ein paar Zeilen sind normal.

Aufruf:
    python3 _build/check_video_containers.py             # ganzer Baum
    python3 _build/check_video_containers.py --changed   # nur Dateien gegen HEAD

Exit 0: keine Seite betroffen.
Exit 1: mindestens eine Seite; das Protokoll nennt Seite, Zeile und was drinliegt.

Das Skript schreibt nichts.
"""
import os
import subprocess
import sys
from html.parser import HTMLParser

SKIP_DIRS = {'_build', '_internal', '.git', 'node_modules', '.github'}
VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'area', 'base',
        'col', 'embed', 'param', 'track', 'wbr'}
TEXT_GRENZE = 400


class Baum(HTMLParser):
    """Sammelt je Videokarte, was in ihr liegt."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stapel = []
        self.offen = None
        self.karten = []
        self.lose = []

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        a = dict(attrs)
        klasse = a.get('class') or ''
        if self.offen is not None and 'tr-video' not in klasse:
            if tag in ('h1', 'h2', 'h3'):
                self.offen['titel'] += 1
            elif 'card' in klasse.split():
                self.offen['karten'] += 1
        self.stapel.append(tag)
        if 'tr-video' in klasse.split():
            self.offen = {'tag': tag, 'tiefe': len(self.stapel), 'titel': 0,
                          'karten': 0, 'text': 0, 'zeile': self.getpos()[0]}

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.offen and len(self.stapel) == self.offen['tiefe'] and tag == self.offen['tag']:
            self.karten.append(self.offen)
            self.offen = None
        for i in range(len(self.stapel) - 1, -1, -1):
            if self.stapel[i] == tag:
                del self.stapel[i:]
                break

    def handle_data(self, d):
        if d.strip() in ('>', '<', '&gt;', '&lt;'):
            self.lose.append((d.strip(), self.getpos()[0]))
        if self.offen is not None and d.strip():
            self.offen['text'] += len(d.strip())

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)


def verdaechtig(karte):
    return (karte['karten'] > 0 or karte['titel'] > 1 or karte['text'] > TEXT_GRENZE)


def geaenderte_dateien():
    out = subprocess.run(['git', 'diff', '--name-only', 'HEAD'],
                         capture_output=True, text=True).stdout.split()
    out += subprocess.run(['git', 'diff', '--name-only', '--cached'],
                          capture_output=True, text=True).stdout.split()
    return sorted({f for f in out if f.endswith('.html') and os.path.exists(f)})


def alle_dateien():
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            if f.endswith('.html'):
                yield os.path.join(root, f)


def main():
    nur_geaendert = '--changed' in sys.argv
    dateien = geaenderte_dateien() if nur_geaendert else list(alle_dateien())
    treffer = []
    lose = []
    for p in dateien:
        h = open(p, encoding='utf-8', errors='replace').read()
        b = Baum()
        b.feed(h)
        for k in b.karten:
            if verdaechtig(k):
                treffer.append((p, k))
        for zeichen, zeile in b.lose:
            lose.append((p, zeile, zeichen))
    print('geprueft:', len(dateien), 'Dateien' + (' (nur geaenderte)' if nur_geaendert else ''))
    if treffer:
        print('VERSTOSS (Inhalt in der Videokarte statt daneben): %d Karten auf %d Seiten'
              % (len(treffer), len({p for p, _ in treffer})))
        for p, k in treffer:
            print('  %s Zeile %d: %d Karte(n), %d Ueberschrift(en), %d Zeichen Text'
                  % (p, k['zeile'], k['karten'], k['titel'], k['text']))
    if lose:
        print('VERSTOSS (loses Zeichen als Text statt Markup): %d Stellen auf %d Seiten'
              % (len(lose), len({p for p, _, _ in lose})))
        for p, zeile, zeichen in lose:
            print('  %s Zeile %d: einzelnes %s' % (p, zeile, zeichen))
    if treffer or lose:
        return 1
    print('OK: in jeder Videokarte steht nur das Video, kein loses Zeichen im Baum.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
