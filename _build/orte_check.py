#!/usr/bin/env python3
"""Prueft die Ortsseiten-Verknuepfung: verlinkt jede Tourseite die Ortsseite,
die sie listet? Und existiert die Ortsseite in jeder Sprache, die sie angibt?"""
import json, os, re, sys

d = json.load(open('_build/orte.json', encoding='utf-8'))
n_tour = n_ok = 0
fehlt = []
for ort, v in d.items():
    ziel = v['seite']
    for t in v['touren']:
        if not os.path.exists(t):
            continue
        n_tour += 1
        s = open(t, encoding='utf-8').read()
        m = re.search(r'<main[^>]*>(.*)</main>', s, re.S)
        haupt = m.group(1) if m else ''
        if re.search(r'href="%s"' % re.escape(ziel), haupt):
            n_ok += 1
        else:
            fehlt.append((ort, t))
    # Sprachen: existiert die angegebene Fassung?
    for l, u in v['sprachen'].items():
        p = u.lstrip('/')
        if not p.endswith('.html'):
            p = os.path.join(p, 'index.html') if p else 'index.html'
        if not os.path.exists(p):
            print(f"  !! {ort}: Sprache {l} zeigt auf {u}, Datei fehlt")
print(f"Tourseiten in Ortslisten: {n_tour}, davon mit Rueckverweis auf die Ortsseite: {n_ok}")
print(f"ohne Rueckverweis: {len(fehlt)}")
je = {}
for ort, t in fehlt:
    je.setdefault(ort, []).append(t)
for ort, ts in sorted(je.items(), key=lambda x: -len(x[1])):
    print(f"  {ort:14} {len(ts):2}  z.B. {', '.join(ts[:3])}")
