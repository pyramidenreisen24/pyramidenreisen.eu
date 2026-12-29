#!/usr/bin/env python3
"""Vereinheitlicht die Sprachleiste: entfernt die handgemachte Variante
(<nav class="langbar">) und die Footer-Zeile, setzt ueberall die Standardleiste
und baut sie aus den hreflang-Angaben der Seite neu."""
import glob, importlib.util

spec = importlib.util.spec_from_file_location('lb', '_build/langbar.py')
lb = importlib.util.module_from_spec(spec); spec.loader.exec_module(lb)

entfernt = 0
gebaut = 0
for f in glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/*/*.html') + glob.glob('*/*/*/*.html'):
    s = open(f, encoding='utf-8').read()
    o = s
    i = s.find('<nav class="langbar"')
    while i >= 0:
        e = s.find('</nav>', i)
        if e < 0:
            break
        s = s[:i] + s[e + 6:]
        entfernt += 1
        i = s.find('<nav class="langbar"')
    k = s.find('<span class="tr-langs">')
    if k > 0:
        e = s.find('</span>', k)
        s = s[:k] + s[e + 7:]
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)
    if 'class="tr-langbar"' in s:
        gebaut += lb.neu_bauen(f)
    else:
        gebaut += lb.baue(f)
print("handgemachte Leisten entfernt:", entfernt, "| Standardleisten gebaut:", gebaut)
