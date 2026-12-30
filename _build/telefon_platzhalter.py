#!/usr/bin/env python3
"""Neutraler Platzhalter im Telefonfeld statt einer Beispielnummer aus einem Land.

Im Feld Telefon stand je Sprache eine echte Beispielnummer (+49 170 1234567,
+44 7700 900123, ...). Auf einer aegyptischen Seite mit Gaesten aus acht
Laendern legt das eine Nationalitaet nahe, die es nicht gibt. Ersetzt durch
"Ihre Nummer mit Laendervorwahl" in der Sprache der Seite, im Formular und in
buchung.js (phoneBeispiel).

Aufruf aus dem Repo-Wurzelverzeichnis:
    python3 _build/telefon_platzhalter.py            # Trockenlauf
    python3 _build/telefon_platzhalter.py --apply
"""
import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
APPLY = '--apply' in sys.argv

NEU = {
    'de': 'Ihre Nummer mit Ländervorwahl',
    'en': 'Your number with country code',
    'ro': 'Numărul dumneavoastră cu prefix',
    'fr': 'Votre numéro avec indicatif',
    'nl': 'Uw nummer met landcode',
    'pl': 'Twój numer z numerem kierunkowym',
    'sv': 'Ditt nummer med landskod',
    'hu': 'Az Ön száma országhívószámmal',
    'ar': 'رقمك مع رمز الدولة',
}

# Beispielnummern, die irgendwo noch stehen (Seiten und buchung.js)
ALT = {
    '+49 170 1234567': 'de', '+44 7700 900123': 'en', '+40 712 345 678': 'ro', '+40 721 123 456': 'ro',
    '+33 6 12 34 56 78': 'fr', '+36 30 123 4567': 'hu', '+31 6 12345678': 'nl', '+46 70 123 45 67': 'sv',
    '+48 600 123 456': 'pl', '+48 601 123 456': 'pl', '+48 601 234 567': 'pl',
}


def lang_von(s):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', s)
    return m.group(1).lower()[:2] if m else 'de'


def main():
    seiten = 0
    felder = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        s = open(f, encoding='utf-8', errors='replace').read()
        if 'name="telefon"' not in s:
            continue
        L = lang_von(s)
        neu_text = NEU.get(L, NEU['de'])
        neu, n = re.subn(r'(name="telefon"[^>]*placeholder=")[^"]*(")', lambda m: m.group(1) + neu_text + m.group(2), s)
        if neu != s:
            seiten += 1
            felder += n
            if APPLY:
                open(f, 'w', encoding='utf-8').write(neu)

    # buchung.js: phoneBeispiel je Sprache
    js = open('buchung.js', encoding='utf-8').read()
    neu_js = js
    for alt, L in ALT.items():
        neu_js = neu_js.replace("phoneBeispiel: '%s'" % alt, "phoneBeispiel: '%s'" % NEU[L])
    if neu_js != js and APPLY:
        open('buchung.js', 'w', encoding='utf-8').write(neu_js)

    print(('GESCHRIEBEN' if APPLY else 'TROCKENLAUF'),
          '| Seiten:', seiten, '| Telefonfelder:', felder,
          '| buchung.js geaendert:', neu_js != js)
    rest = re.findall(r'placeholder="(\+\d[^"]*)"', open('buchung.js', encoding='utf-8').read() if APPLY else js)
    if rest:
        print('noch Beispielnummern in buchung.js:', rest[:5])


if __name__ == '__main__':
    main()
