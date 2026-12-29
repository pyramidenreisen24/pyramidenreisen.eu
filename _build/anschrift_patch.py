#!/usr/bin/env python3
"""Setzt die Anschrift-Aenderung reproduzierbar auf den Stand 96c764f auf.

Aendert genau drei Dinge:
1. Footer auf allen Seiten: "Sheraton Street, Hurghada&nbsp;" -> "Redcon building, Sheraton Street, 84511 Hurghada&nbsp;"
2. JSON-LD streetAddress: "Sheraton Street" -> "Redcon building, Sheraton Street"
3. ar/kosoof-shamsi-2027-luxor.html: deutscher Footer -> arabischer Footer

Aufruf im Repo-Wurzelverzeichnis: python3 anschrift-patch.py
Danach: git commit -a -m "Anschrift vollstaendig in Footer und strukturierten Daten, arabischer Footer"
"""
import os

alt = 'Sheraton Street, Hurghada&nbsp;'
neu = 'Redcon building, Sheraton Street, 84511 Hurghada&nbsp;'
ld_alt = '"streetAddress": "Sheraton Street"'
ld_neu = '"streetAddress": "Redcon building, Sheraton Street"'

n_f = n_ld = seiten = 0
for dp, dn, fn in os.walk('.'):
    if dp.startswith('./.git'):
        continue
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8', errors='ignore').read()
        o = s
        if alt in s:
            n_f += s.count(alt)
            s = s.replace(alt, neu)
        if ld_alt in s:
            n_ld += s.count(ld_alt)
            s = s.replace(ld_alt, ld_neu)
        if s != o:
            open(p, 'w', encoding='utf-8').write(s)
            seiten += 1

p = 'ar/kosoof-shamsi-2027-luxor.html'
s = open(p, encoding='utf-8').read()
alt_ar = '<p>Redcon building, Sheraton Street, 84511 Hurghada&nbsp;· Tourismuslizenz Nr.&nbsp;2466</p>'
neu_ar = '<p>مبنى Redcon، شارع شيراتون، 84511 الغردقة&nbsp;· ترخيص السياحة رقم 2466</p>'
if alt_ar in s:
    open(p, 'w', encoding='utf-8').write(s.replace(alt_ar, neu_ar))
    print('arabischer Footer gesetzt')

print('Footer-Vorkommen:', n_f)
print('JSON-LD-Vorkommen:', n_ld)
print('Seiten geaendert:', seiten)
