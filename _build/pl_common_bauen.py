#!/usr/bin/env python3
"""Baut _build/pl-common.json (deutscher Textknoten -> polnische Fassung) aus
bestehenden polnischen Seiten. Zugeordnet wird ueber den Pfad der offenen
Tags, nicht ueber die Position, damit gekuerzte Abschnitte nichts verschieben."""
import glob, json, re, os, difflib

TAG = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)([^>]*)>')

def records(datei):
    s = open(datei, encoding='utf-8').read()
    m = re.search(r'<main[^>]*>(.*)</main>', s, re.S)
    if not m: return None
    body = m.group(1)
    stack, out, pos = [], [], 0
    for t in TAG.finditer(body):
        txt = body[pos:t.start()]
        if txt.strip() and '{' not in txt and '}' not in txt:
            out.append(('/'.join(stack), txt.strip()))
        pos = t.end()
        if t.group(1):
            if stack: stack.pop()
        else:
            if not t.group(3).rstrip().endswith('/'):
                stack.append(t.group(2).lower())
    txt = body[pos:]
    if txt.strip() and '{' not in txt:
        out.append(('/'.join(stack), txt.strip()))
    return out

paare, konflikt, seiten = {}, 0, 0
for f in sorted(glob.glob('pl/*.html') + glob.glob('pl/*/*.html') + glob.glob('pl/*/*/*.html')):
    if os.path.isdir(f): continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<link rel="alternate" hreflang="de" href="https://pyramidenreisen\.eu/([^"]+)"', s)
    if not m: continue
    de = m.group(1)
    if not os.path.exists(de) or os.path.isdir(de): continue
    a, b = records(de), records(f)
    if not a or not b: continue
    seiten += 1
    sm = difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], autojunk=False)
    for i, j, n in sm.get_matching_blocks():
        for k in range(n):
            g, p = a[i + k][1], b[j + k][1]
            if g == p: continue
            if g in paare and paare[g] != p: konflikt += 1; continue
            paare[g] = p
import os as _os
if _os.path.exists('_build/pl-hand.json'):
    hand = json.load(open('_build/pl-hand.json', encoding='utf-8'))
    paare.update(hand)
    print("Handliste uebernommen:", len(hand))
print("Seiten ausgerichtet:", seiten, "| Paare:", len(paare), "| Konflikte:", konflikt)
json.dump(paare, open('_build/pl-common.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
