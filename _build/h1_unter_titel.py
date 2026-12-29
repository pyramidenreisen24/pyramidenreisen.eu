#!/usr/bin/env python3
"""Schiebt den Block, der ueber der H1 steht, unter den Titel."""
import re

SEITEN = ['quad-buggy-makadi-bay.html']

def block_ende(s, start):
    """Ende des Elements ab start (grober Tags-Zaehler fuer div/p)."""
    m = re.match(r'<(div|p)\b', s[start:])
    if not m:
        return -1
    tag = m.group(1)
    i = start; tiefe = 0
    muster = re.compile(r'</?%s\b' % tag)
    for mm in muster.finditer(s, start):
        if s[mm.start():mm.start() + 2 + len(tag)] == '</' + tag:
            tiefe -= 1
            if tiefe == 0:
                return s.index('>', mm.start()) + 1
        else:
            tiefe += 1
    return -1

for f in SEITEN:
    s = open(f, encoding='utf-8').read()
    mi = s.find('<main'); h1 = s.find('<h1', mi)
    vor = s[mi:h1]
    # Kandidaten: letzter <p> oder <div class="card"...> vor der H1, der Text enthaelt
    kand = None
    for m in re.finditer(r'<(p|div)[^>]*>', vor):
        if 'breadcrumb' in m.group(0) or 'crumbs' in m.group(0):
            continue
        start = mi + m.start()
        ende = block_ende(s, start)
        if ende < 0 or ende > h1:
            continue
        txt = re.sub(r'<[^>]+>', ' ', s[start:ende])
        txt = re.sub(r'\s+', ' ', txt).strip()
        if len(txt) >= 25 and 'card hero' not in m.group(0):
            kand = (start, ende)
    if not kand:
        print('kein Kandidat:', f); continue
    start, ende = kand
    block = s[start:ende]
    h1ende = s.index('</h1>', h1) + len('</h1>')
    neu = s[:start] + s[ende:]
    h1ende2 = neu.index('</h1>', neu.find('<h1')) + len('</h1>')
    neu = neu[:h1ende2] + block + neu[h1ende2:]
    open(f, 'w', encoding='utf-8').write(neu)
    print('verschoben:', f, '|', re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', block))[:70])
