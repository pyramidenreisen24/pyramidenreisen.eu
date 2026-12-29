#!/usr/bin/env python3
"""Zaehlt die Touren aus dem Katalog und schreibt die Zahlen in die Seiten.

Eine Tour ist eine Seite mit Buchungsformular und Preis (form.tr-form mit
data-preis). Gezaehlt wird, was eine Seite selbst verlinkt: <main> der Seite,
nur verschiedene Tour-Seiten, jede einmal.

Im HTML steht die Zahl in einem Element mit data-count:
    <span data-count="self">55</span>          Zahl der Touren, die diese Seite verlinkt
    <span data-count="/touren-hurghada.html">40</span>   Zahl der Touren, die jene Seite verlinkt
Zusaetzlich ersetzt das Skript die Zahlen in meta/JSON-LD-Texten, die in der
Tabelle META unten stehen. Laeuft vor jedem Deploy: python3 _build/counts.py
"""
import re, os, sys, glob, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {'_build', '_internal', 'assets', 'images', 'media', 'icons'}
TRIP_RE = re.compile(r'<form class="tr-form"[^>]*data-preis=', re.S)

META = {
    'touren-hurghada.html': [(r'(\d+)( Touren mit Preis)', 'self'),
                             (r'alle (\d+)( Touren)', 'self')],
    'luxor-ausfluege-hurghada.html': [(r'(\d+)( Touren mit Preisen)', 'self'),
                                      (r'(\d+)( Touren im Überblick)', 'self')],
    'marsa-alam-ausfluege.html': [(r'(\d+)( Touren zur Auswahl)', 'self')],
    'kairo-ausfluege-hurghada.html': [(r'(\d+)( Touren mit Preisen)', 'self'),
                                      (r'(\d+)( Touren im Überblick)', 'self')],
    'bootstouren-inseln-hurghada.html': [(r'allen (\d+)( Touren)', 'self')],
}

def pages():
    out = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f.endswith('.html'):
                out.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, '/'))
    return out

def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as fh:
        return fh.read()

def write(p, t):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as fh:
        fh.write(t)

def catalogue(all_pages):
    return {p for p in all_pages if TRIP_RE.search(read(p))}

CROSS_HEAD = re.compile(r'<h2[^>]*>\s*(Weitere M\u00f6glichkeiten|Das passt auch dazu|Weiterlesen|Das k\u00f6nnte|Mehr zu|Auch interessant|Lesen Sie auch)[^<]*</h2>', re.I)

def strip_crosslinks(main):
    """Querverweise zaehlen nicht: Bloecke mit xsell/readnext und alles ab einer
    Querverweis-Ueberschrift bis zur naechsten h2."""
    main = re.sub(r'<a [^>]*class="xsell[^"]*".*?</a>', '', main, flags=re.S)
    main = re.sub(r'<div class="xsell[^"]*">.*?</div>\s*</div>', '', main, flags=re.S)
    main = re.sub(r'<div class="readnext">.*?</div>', '', main, flags=re.S)
    while True:
        m = CROSS_HEAD.search(main)
        if not m:
            break
        nxt = re.search(r'<h2[^>]*>', main[m.end():])
        end = m.end() + (nxt.start() if nxt else len(main) - m.end())
        main = main[:m.start()] + main[end:]
    return main

def linked_trips(page, cat):
    t = read(page)
    body = t[t.find('<main'):t.find('</main>')] if '<main' in t else t
    main = strip_crosslinks(body)
    found = set()
    for m in re.finditer(r'href="(/[^"#?]+\.html)"', main):
        target = m.group(1).lstrip('/')
        if target in cat:
            found.add(target)
    return len(found)

def main():
    all_pages = pages()
    cat = catalogue(all_pages)
    counts = {}
    changed = 0
    for p in all_pages:
        t = read(p)
        orig = t
        def repl(m):
            src = m.group(1)
            key = p if src == 'self' else src.lstrip('/')
            if key not in counts:
                counts[key] = linked_trips(key, cat) if key in cat or key.endswith('.html') else 0
            return 'data-count="%s">%d<' % (src, counts[key])
        t = re.sub(r'data-count="([^"]+)">\d+<', repl, t)
        for pat, src in META.get(p, []):
            key = p if src == 'self' else src.lstrip('/')
            if key not in counts:
                counts[key] = linked_trips(key, cat)
            t = re.sub(pat, lambda m, n=counts[key]: '%d%s' % (n, m.group(2)), t)
        if t != orig:
            write(p, t)
            changed += 1
    print('Katalog: %d Tour-Seiten' % len(cat))
    for k in sorted(counts):
        print('  %-40s %d' % (k, counts[k]))
    print('Seiten geaendert: %d' % changed)

if __name__ == '__main__':
    main()
