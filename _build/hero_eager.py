#!/usr/bin/env python3
"""Titelbilder ueber der Falz duerfen nicht lazy laden.

Im ersten Hero-Block einer Seite wird beim ersten <img> das Attribut
loading="lazy" auf loading="eager" gesetzt. Alles andere bleibt unangetastet.
Wiederholbar: ein bereits gesetztes eager wird nicht erneut geschrieben.

    python3 _build/hero_eager.py            # Trockenlauf mit Zaehlung
    python3 _build/hero_eager.py --apply
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPLY = '--apply' in sys.argv
HERO = re.compile(r'<(div|section|figure)[^>]*class="[^"]*\bhero\b[^"]*"[^>]*>', re.I)
LAZY = re.compile(r'\sloading="lazy"', re.I)


def block_ende(t, start):
    """Index direkt nach dem schliessenden Tag des Blocks ab start."""
    m = re.match(r'<(div|section|figure)\b', t[start:])
    if not m:
        return -1
    tag = m.group(1)
    open_re = re.compile(r'<%s\b' % tag, re.I)
    close_re = re.compile(r'</%s>' % tag, re.I)
    depth = 0
    i = start
    while i < len(t):
        o = open_re.search(t, i)
        c = close_re.search(t, i)
        if not c:
            return -1
        if o and o.start() < c.start():
            depth += 1
            i = o.end()
        else:
            depth -= 1
            i = c.end()
            if depth == 0:
                return i
    return -1


def fixiere(t):
    m = HERO.search(t)
    if not m:
        return t, 'kein-hero'
    ende = block_ende(t, m.start())
    if ende < 0:
        return t, 'hero-ende-unbekannt'
    block = t[m.start():ende]
    im = re.search(r'<img\b[^>]*>', block, re.I)
    if not im:
        return t, 'hero-ohne-bild'
    tag = im.group(0)
    if not LAZY.search(tag):
        return t, 'schon-eager'
    neu = LAZY.sub(' loading="eager"', tag, count=1)
    return t[:m.start()] + block.replace(tag, neu, 1) + t[ende:], 'geaendert'


def main():
    zaehler = {}
    geaendert = []
    for dp, _, fs in os.walk(ROOT):
        if '/.git' in dp or '/assets' in dp or '/_build' in dp:
            continue
        for fn in fs:
            if not fn.endswith('.html'):
                continue
            p = os.path.join(dp, fn)
            t = open(p, encoding='utf-8', errors='replace').read()
            neu, status = fixiere(t)
            zaehler[status] = zaehler.get(status, 0) + 1
            if status == 'geaendert':
                geaendert.append(os.path.relpath(p, ROOT))
                if APPLY:
                    open(p, 'w', encoding='utf-8').write(neu)
    for k in sorted(zaehler, key=lambda x: -zaehler[x]):
        print('%-22s %d' % (k, zaehler[k]))
    print('%s | %d Seiten mit Titelbild aendern' % ('GESCHRIEBEN' if APPLY else 'TROCKENLAUF', len(geaendert)))
    for p in geaendert[:15]:
        print('  ', p)
    if len(geaendert) > 15:
        print('   ... und %d weitere' % (len(geaendert) - 15))


if __name__ == '__main__':
    main()
