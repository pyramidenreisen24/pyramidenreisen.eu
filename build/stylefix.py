#!/usr/bin/env python3
"""Entfernt die einzelne '>'-Zeile, die beim Einsetzen der Sprachleiste in den Style-Block geraten ist."""
import glob, re, sys

def fix(s):
    out = []
    i = 0
    geaendert = 0
    while True:
        a = s.find('<style', i)
        if a < 0:
            out.append(s[i:]); break
        b = s.find('</style>', a)
        if b < 0:
            out.append(s[i:]); break
        block = s[a:b]
        neu = re.sub(r'(?m)^[ \t]*>[ \t]*\r?\n', '', block)
        if neu != block:
            geaendert = 1
        out.append(s[i:a]); out.append(neu)
        i = b
    return ''.join(out), geaendert

n = 0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    neu, g = fix(s)
    if g:
        open(f, 'w', encoding='utf-8').write(neu)
        n += 1
print("korrigiert:", n)
