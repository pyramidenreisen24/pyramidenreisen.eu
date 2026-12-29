#!/usr/bin/env python3
"""Entfernt den Instagram-Link samt Icon aus allen Seiten (exakte Anker,
kein offenes Regex). Gibt aus, wie viele Seiten geaendert wurden."""
import glob, sys
START = '<a class="tr-social tr-social-instagram"'
changed = 0
left = 0
for f in glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/*/*.html') + glob.glob('*/*/*/*.html'):
    s = open(f, encoding='utf-8').read()
    if START not in s:
        continue
    out = []
    i = 0
    while True:
        j = s.find(START, i)
        if j < 0:
            out.append(s[i:]); break
        k = s.find('</a>', j)
        if k < 0:
            out.append(s[i:]); break
        out.append(s[i:j])
        i = k + 4
    new = ''.join(out)
    if START in new:
        left += 1
    open(f, 'w', encoding='utf-8').write(new)
    changed += 1
print("Seiten geaendert:", changed, "| noch mit Instagram-Link:", left)
