#!/usr/bin/env python3
"""Konsistenz-Punkte 1 bis 5 in einem Durchgang.

1. Speedboot EN: Vorbelegung 340 -> 180 (deutsche Seite ist die Quelle).
2. Mahmya-Zeile in preise.html: keine eigene Produktseite vorhanden -> Zeile raus.
3. RO-Rundung: fuenf Seiten aufrunden (kaufmaennisch).
4. 29 Marsa-Alam-Seiten: feste Uhrzeit aus dem Faktenkasten, "Abholzeit bei Buchung" bleibt.
5. Deutsche Links in fremdsprachigen Seiten umbiegen: erst auf die eigene Sprache,
   sonst auf Englisch, Impressum und Seiten ohne Uebersetzung bleiben.

Aufruf: python3 _build/konsistenz_fix.py [--apply]
"""
import json
import os
import re
import sys

RO_NEU = {
    'ro/manastiri-privat.html': ('66', '67'),
    'ro/excursie-privata-cairo-doua-zile.html': ('256', '257'),
    'ro/luxor-privat-medinet-habu-valea-reginelor.html': ('104', '105'),
    'ro/3-zile-cairo-desertul-alb-camping.html': ('370', '371'),
    'ro/7-zile-cairo-desertul-alb.html': ('1092', '1093'),
}


def seiten():
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if f.endswith('.html'):
                yield os.path.join(root, f).lstrip('./')


def main():
    apply = '--apply' in sys.argv
    g = json.load(open('/tmp/hreflang_ist.json'))['gruppen']
    de_zu = {v['de'].lstrip('./'): v for v in g.values() if 'de' in v}
    aenderungen = {}
    zaehler = {}

    def merke(pfad, neu):
        alt = aenderungen.get(pfad)
        if alt is None:
            alt = open(pfad, encoding='utf-8').read()
        aenderungen[pfad] = neu

    # 1 Speedboot
    p = 'en/speedboat-tour-hurghada.html'
    s = open(p, encoding='utf-8').read()
    if 'data-preis="340"' in s:
        merke(p, s.replace('data-preis="340"', 'data-preis="180"', 1))
        zaehler['1 Speedboot'] = 1

    # 2 Mahmya-Zeile raus
    p = 'preise.html'
    s = open(p, encoding='utf-8').read()
    rx = re.compile(r'<tr>\s*<td><a href="[^"]*mahmya-insel-hurghada\.html">Mahmya Insel ab Hurghada: privates Speedboot mit Kapitän</a></td>.*?</tr>\s*', re.S)
    if rx.search(s):
        merke(p, rx.sub('', s, count=1))
        zaehler['2 Mahmya-Zeile'] = 1

    # 3 RO-Rundung
    n = 0
    for pfad, (alt, neu) in RO_NEU.items():
        s = open(pfad, encoding='utf-8').read()
        t = re.sub(r'(data-preis=")' + alt + r'(")', r'\g<1>' + neu + r'\g<2>', s)
        t = re.sub(r'("price"\s*:\s*")' + alt + r'(")', r'\g<1>' + neu + r'\g<2>', t)
        t = re.sub(r'(?<![\d.,])' + alt + r'(?=\s*€)', neu, t)
        if t != s:
            merke(pfad, t)
            n += 1
    zaehler['3 RO-Rundung'] = n

    # 4 feste Uhrzeit aus dem Faktenkasten
    n = 0
    for pfad in seiten():
        s = aenderungen.get(pfad) or open(pfad, encoding='utf-8').read()
        t = re.sub(r'<div class="fact"><b>\d{1,2}[:.]\d{2}</b>[^<]*</div>', '', s)
        if t != s:
            merke(pfad, t)
            n += 1
    zaehler['4 feste Uhrzeit'] = n

    # 5 Links umbiegen
    n_dateien = 0
    n_links = 0
    for pfad in seiten():
        sp = pfad.split('/')[0] if '/' in pfad else 'de'
        if sp not in ('en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv'):
            continue
        s = aenderungen.get(pfad) or open(pfad, encoding='utf-8').read()
        geaendert = [0]

        def ersetze(m):
            ziel = m.group(1).lstrip('/')
            gruppe = de_zu.get(ziel)
            if not gruppe:
                return m.group(0)
            if sp in gruppe:
                kandidat = gruppe[sp].lstrip('./')
            elif 'en' in gruppe:
                kandidat = gruppe['en'].lstrip('./')
            else:
                return m.group(0)
            if kandidat == ziel or kandidat == pfad:
                return m.group(0)
            geaendert[0] += 1
            return 'href="/' + kandidat + '"'

        # Die Sprachleiste zeigt absichtlich auf die deutsche Fassung, sie bleibt.
        teile = re.split(r'(<nav class="tr-langbar".*?</nav>)', s, flags=re.S)
        for i in range(0, len(teile), 2):
            teile[i] = re.sub(r'href="(/[^"#?]+\.html)"', ersetze, teile[i])
        t = ''.join(teile)
        if geaendert[0]:
            merke(pfad, t)
            n_dateien += 1
            n_links += geaendert[0]
    zaehler['5 Links'] = (n_dateien, n_links)

    for k in sorted(zaehler):
        print('%-18s %s' % (k, zaehler[k]))
    print('Dateien gesamt:', len(aenderungen))
    if apply:
        for pfad, inhalt in aenderungen.items():
            open(pfad, 'w', encoding='utf-8').write(inhalt)
        print('GESCHRIEBEN')
    else:
        print('TROCKENLAUF')
    return 0


if __name__ == '__main__':
    sys.exit(main())
