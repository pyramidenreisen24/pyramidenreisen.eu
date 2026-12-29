#!/usr/bin/env python3
"""Storno-Wortlaut vereinheitlichen.

1. NL-Fehler: "tot meer dan 48 uur" sagt das Gegenteil der Staffel -> "tot 48 uur".
2. PL: "Bezpłatna anulacja" neben "Bezpłatne anulowanie" -> eine Form.
3. Die langen Saetze sagen "danach gestaffelt", ohne die Staffel zu nennen.
   Die Staffel wird eingesetzt, mit den Worten der jeweiligen Stornoseite:
   mehr als 48 Stunden kostenlos, 48 bis 24 Stunden 50 %, unter 24 Stunden 100 %.
"""
import os
import re
import sys

# 3: (Sprache, alter Wortlaut, neuer Wortlaut)
STAFFEL = [
    ('de', 'danach gestaffelt', 'danach 48 bis 24 Stunden 50 %, unter 24 Stunden 100 % des Tourpreises'),
    ('en', 'after that in stages', 'after that 50 % between 48 and 24 hours, 100 % of the tour price under 24 hours'),
    ('nl', 'daarna in stappen', 'daarna 50 % tussen 48 en 24 uur, 100 % van de excursieprijs onder 24 uur'),
    ('fr', 'ensuite échelonnée', "ensuite 50 % entre 48 et 24 heures, 100 % du prix de l'excursion sous 24 heures"),
    ('hu', 'utána sávosan', 'utána 48 és 24 óra között 50 %, 24 órán belül a túra árának 100 %-a'),
    ('pl', 'później według progów', 'później 50 % między 48 a 24 godzinami, poniżej 24 godzin 100 % ceny wycieczki'),
    ('ro', 'apoi în trepte', 'apoi 50 % între 48 și 24 de ore, sub 24 de ore 100 % din prețul excursiei'),
    ('ro', 'apoi pe trepte', 'apoi 50 % între 48 și 24 de ore, sub 24 de ore 100 % din prețul excursiei'),
    ('sv', 'därefter i steg', 'därefter 50 % mellan 48 och 24 timmar, under 24 timmar 100 % av utflyktens pris'),
]

# 1 und 2: feste Ersetzungen
FEST = [
    ('Gratis annuleren tot meer dan 48 uur', 'Gratis annuleren tot 48 uur'),
    ('Bezpłatna anulacja do 48 godzin', 'Bezpłatne anulowanie do 48 godzin'),
]


def main():
    apply = '--apply' in sys.argv
    zaehler = {}
    dateien = set()
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f).lstrip('./')
            sp = p.split('/')[0] if '/' in p else 'de'
            if sp not in ('de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv'):
                continue
            s = open(p, encoding='utf-8').read()
            neu = s
            for alt, ersatz in FEST:
                n = neu.count(alt)
                if n:
                    zaehler[alt[:40]] = zaehler.get(alt[:40], 0) + n
                    neu = neu.replace(alt, ersatz)
            for sprache, alt, ersatz in STAFFEL:
                if sprache != sp:
                    continue
                n = neu.count(alt)
                if n:
                    zaehler[alt] = zaehler.get(alt, 0) + n
                    neu = neu.replace(alt, ersatz)
            if neu != s:
                dateien.add(p)
                if apply:
                    open(p, 'w', encoding='utf-8').write(neu)
    for k in sorted(zaehler):
        print('  %-46s %4d' % (k, zaehler[k]))
    print('Dateien:', len(dateien))
    print('GESCHRIEBEN' if apply else 'TROCKENLAUF')
    return 0


if __name__ == '__main__':
    sys.exit(main())
