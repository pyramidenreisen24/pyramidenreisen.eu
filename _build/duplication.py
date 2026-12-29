#!/usr/bin/env python3
"""Aehnlichkeitspruefung ueber den Fliesstext (nicht die Titel).
Vergleicht 5-Wort-Fenster je Seite (Jaccard) und meldet Paare ueber der Schwelle.
Absichtliche Paare (Hotel gegen Ortsseite, privat gegen Gruppe) werden als
solche gekennzeichnet, nicht als Fehler. Aendert nichts.
Aufruf: python3 _build/duplication.py [--threshold 0.6] [--json]
"""
import re, os, sys, glob, json, itertools, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ('_build/', '_internal/')
N = 5

def body(p):
    t = open(os.path.join(ROOT, p), encoding='utf-8', errors='ignore').read()
    if re.search(r'http-equiv=["\']?refresh', t, re.I): return None
    m = re.search(r'<main[^>]*>(.*?)</main>', t, re.S)
    t = m.group(1) if m else t
    t = re.sub(r'<(script|style|nav|footer)[^>]*>.*?</\1>', '', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'&[a-z]+;', ' ', t)
    words = re.findall(r'[A-Za-zÄÖÜäöüß0-9€]+', t.lower())
    return words

def shingles(words, n=N):
    return {' '.join(words[i:i+n]) for i in range(max(0, len(words)-n+1))}

def lang(p):
    return p.split('/')[0] if '/' in p else 'de'

def kind(a, b):
    """absichtliche Paare erkennen"""
    if ('hotels/' in a) != ('hotels/' in b): return 'Hotel gegen Ortsseite'
    if ('privat' in a) != ('privat' in b): return 'privat gegen Gruppe'
    if lang(a) != lang(b): return 'verschiedene Sprachen'
    return None

def main():
    thr = 0.6
    if '--threshold' in sys.argv: thr = float(sys.argv[sys.argv.index('--threshold')+1])
    pages = {}
    for f in glob.glob(ROOT + '/**/*.html', recursive=True):
        p = os.path.relpath(f, ROOT).replace(os.sep, '/')
        if p.startswith(SKIP): continue
        w = body(p)
        if w and len(w) > 120: pages[p] = shingles(w)
    pairs = []
    keys = sorted(pages)
    for a, b in itertools.combinations(keys, 2):
        A, B = pages[a], pages[b]
        if not A or not B: continue
        inter = len(A & B); union = len(A | B)
        if not union: continue
        j = inter / union
        if j >= thr:
            pairs.append((round(j, 3), a, b, kind(a, b)))
    pairs.sort(reverse=True)
    if '--json' in sys.argv:
        print(json.dumps(pairs[:80], ensure_ascii=False, indent=1)); return
    real = [p for p in pairs if not p[3]]
    print('Seiten mit Fliesstext: %d, Paare ueber %.2f: %d (davon ohne erklaerende Beziehung: %d)' % (len(pages), thr, len(pairs), len(real)))
    for j, a, b, k in pairs[:30]:
        print('  %.2f  %-46s %-46s %s' % (j, a, b, k or 'PRUEFEN'))

if __name__ == '__main__':
    main()
