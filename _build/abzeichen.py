#!/usr/bin/env python3
"""Entfernt das Anzahlungs-Abzeichen, wo die neue Zeile darunter dasselbe sagt."""
import re, glob

ZEILE = ('keine Anzahlung', 'no deposit', 'fără avans', 'sans acompte',
         'geen aanbetaling', 'ingen förskottsbetalning', 'bez zaliczki', 'előleg nélkül')
CHIP = re.compile(r'<div class="fact"><b>[^<]*</b>[^<]*</div>')

n = 0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<p class="tr-trust-lead">(.*?)</p>', s, re.S)
    if not m: continue
    zeile = m.group(1).lower()
    if not any(z.lower() in zeile for z in ZEILE): continue
    neu = s
    for c in CHIP.findall(s):
        if re.search(r'Anzahlung|deposit|avans|acompte|aanbetaling|förskott|zaliczk|előleg', c, re.I):
            neu = neu.replace(c, '', 1)
    if neu != s:
        open(f, 'w', encoding='utf-8').write(neu); n += 1
print("Seiten ohne doppeltes Abzeichen:", n)
