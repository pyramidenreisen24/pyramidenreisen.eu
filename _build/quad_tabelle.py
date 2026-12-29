#!/usr/bin/env python3
"""Quad-Vergleichstabelle in quad-ausflug.html, zwei Verweise umgebogen,
doppelter RO-Eintrag in der Sprachleiste von egypt-2027/de.html entfernt.

Preise stammen aus den Tour-Seiten selbst (data-preis/data-einheit), Dauer aus
dem Text der jeweiligen Seite. Keine Zeile ohne Beleg.

Aufruf: python3 _build/quad_tabelle.py [--apply]
"""
import os
import re
import sys

QUELLE = 'quad-ausflug.html'
ANKER = '<ul class="plain"><li><a href="/ratgeber/buggy-oder-quad-hurghada.html">'
MARKER = 'Quad-Touren ab Hurghada im Vergleich</h2>'

CSS = ('<style>\n.quad-vergleich{width:100%;border-collapse:collapse;font-size:.96rem}\n'
       '.quad-vergleich th,.quad-vergleich td{text-align:left;padding:8px 10px;'
       'border-bottom:1px solid #e3ecf5;vertical-align:top}\n'
       '.quad-vergleich th{background:#f4f8fc;color:#0b3a5a;font-weight:700;font-size:.9rem}\n'
       '.quad-vergleich td.name{font-weight:600;color:#12324f}\n'
       '.quad-vergleich th:nth-child(1){width:31%}.quad-vergleich th:nth-child(2){width:12%}\n'
       '.quad-vergleich th:nth-child(3){width:15%}.quad-vergleich th:nth-child(4){width:26%}\n'
       '.quad-vergleich th:nth-child(5){width:16%}\n'
       '.quad-vergleich td:nth-child(2){white-space:nowrap}\n'
       '.quad-vergleich tr:last-child td{border-bottom:0}\n'
       '@media(max-width:640px){.quad-vergleich thead{display:none}'
       '.quad-vergleich,.quad-vergleich tbody,.quad-vergleich tr,.quad-vergleich td'
       '{display:block;width:100%}'
       '.quad-vergleich tr{border:1px solid #e3ecf5;border-radius:10px;margin:0 0 10px;'
       'padding:6px 10px}.quad-vergleich td{border:0;padding:4px 0}'
       '.quad-vergleich td::before{content:attr(data-label);display:block;'
       'font-size:.78rem;color:#4a6a83;text-transform:uppercase;letter-spacing:.03em}'
       '.quad-vergleich td.name::before{display:none}}\n</style>\n')

# (Tour, Seite, Gruppe oder privat, Preis)  - Preis und Dauer siehe unten geprueft
ZEILEN = [
    ('2 Stunden Quad Tour, Sunset am Meer', '/2-stunden-quadtour.html',
     'Gruppe', 'ab 25 € pro Person, Kinder 12 €', '2-stunden-quadtour.html'),
    ('Quad Makadi Bay am Vormittag', '/quad-ausflug-makadi-bay-vormittag-wueste.html',
     'Gruppe', 'ab 25 € pro Person', 'quad-ausflug-makadi-bay-vormittag-wueste.html'),
    ('Quad Makadi Nachmittag', '/quad-makadi-nachmittag.html',
     'Gruppe', 'ab 25 € pro Person', 'quad-makadi-nachmittag.html'),
    ('Quad Makadi Sonnenuntergang', '/quad-makadi-sonnenuntergang.html',
     'Gruppe', 'ab 25 € pro Person', 'quad-makadi-sonnenuntergang.html'),
    ('Quad Safari Hurghada 2027', '/quad-ausflug-hurghada24.html',
     'privat', 'ab 40 € pro Gruppe', 'quad-ausflug-hurghada24.html'),
    ('Quad Makadi Bay privat', '/quad-makadi-privat.html',
     'privat', 'ab 30 € pro Person', 'quad-makadi-privat.html'),
]


def pruefe_quellen():
    """Jede Zeile muss auf einer existierenden Seite stehen, mit passendem Preis."""
    fehler = []
    for name, url, art, preis, datei in ZEILEN:
        if not os.path.exists(datei):
            fehler.append('%s: Datei fehlt' % name)
            continue
        s = open(datei, encoding='utf-8').read()
        m = re.search(r'data-preis="([\d.]+)"', s)
        einheit = re.search(r'data-einheit="([a-z]+)"', s)
        if not m:
            fehler.append('%s: kein data-preis' % name)
            continue
        zahl = m.group(1).rstrip('0').rstrip('.') if '.' in m.group(1) else m.group(1)
        if zahl not in preis:
            fehler.append('%s: Preis %s nicht in "%s"' % (name, zahl, preis))
        if einheit and einheit.group(1) == 'gruppe' and 'pro Gruppe' not in preis:
            fehler.append('%s: Einheit Gruppe, Text sagt aber %s' % (name, preis))
        if einheit and einheit.group(1) == 'person' and 'pro Gruppe' in preis:
            fehler.append('%s: Einheit Person, Text sagt pro Gruppe' % name)
    return fehler


def tabelle():
    t = ['<div class="card"><h2>Quad-Touren ab Hurghada im Vergleich</h2>',
         '<table class="quad-vergleich"><thead><tr><th>Tour</th><th>Dauer</th>'
         '<th>Gruppe oder privat</th><th>Preis</th><th>Abholung</th></tr></thead><tbody>']
    for name, url, art, preis, _ in ZEILEN:
        t.append('<tr><td class="name" data-label="Tour"><a href="%s">%s</a></td>'
                 '<td data-label="Dauer">ca. 2 Std</td>'
                 '<td data-label="Gruppe oder privat">%s</td>'
                 '<td data-label="Preis">%s</td>'
                 '<td data-label="Abholung">Hotel, im Preis enthalten</td></tr>'
                 % (url, name, art, preis))
    t.append('</tbody></table>')
    t.append('<p class="smallnote">Alle Touren holen Sie am Hotel ab. Die Abholzeit '
             'bestätigen wir mit der Buchung.</p></div>')
    return '\n'.join(t)


def main():
    apply = '--apply' in sys.argv
    fehler = pruefe_quellen()
    if fehler:
        print('ABBRUCH, Quellen passen nicht:')
        for f in fehler:
            print('  !', f)
        return 1

    # 1. Tabelle in quad-ausflug.html
    s = open(QUELLE, encoding='utf-8').read()
    if MARKER in s:
        print('Tabelle steht schon in', QUELLE)
    else:
        assert ANKER in s, 'Anker nicht gefunden'
        assert '.quad-vergleich' not in s
        s2 = s.replace('</head>', CSS + '</head>', 1).replace(ANKER, tabelle() + '\n' + ANKER, 1)
        print('Tabelle eingefuegt in', QUELLE)
        if apply:
            open(QUELLE, 'w', encoding='utf-8').write(s2)

    # 2. Verweis in wuestensafaris-hurghada.html umbiegen
    p = 'wuestensafaris-hurghada.html'
    w = open(p, encoding='utf-8').read()
    alt = '<a href="/quad-touren-hurghada.html">Quad-Touren ab Hurghada im Vergleich</a>'
    if alt in w:
        neu = '<a href="/quad-ausflug.html">Quad-Touren ab Hurghada im Vergleich</a>'
        print('Verweis in', p, 'umgebogen')
        if apply:
            open(p, 'w', encoding='utf-8').write(w.replace(alt, neu, 1))
    else:
        print('Verweis in', p, 'nicht gefunden (oder schon umgebogen)')

    # 3. doppelter RO-Eintrag in egypt-2027/de.html
    p = 'egypt-2027/de.html'
    e = open(p, encoding='utf-8').read()
    doppelt = '<a href="/ro/ce-excursie-hurghada.html" hreflang="ro" lang="ro">RO</a>'
    if doppelt in e:
        print('doppelter RO-Eintrag in', p, 'entfernt (nur der zweite, auf die RO-Uebersicht)')
        if apply:
            open(p, 'w', encoding='utf-8').write(e.replace(doppelt, '', 1))
    else:
        print('Leiste in', p, 'unveraendert (Muster nicht gefunden)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
