#!/usr/bin/env python3
"""Entfernt die beiden unbelegten Zahlen aus dem Vertrauenskasten.

"Team von 20 Mitarbeitern" / "Team of 20" / "Team van 20 medewerkers" /
"Echipă de 20 de persoane" / "Team på 20 personer" und die Gästezahl
"über 9.000 Gäste" / "Over 9,000 guests" / "Meer dan 9.000 gasten" /
"Peste 9.000 de oaspeți" / "Över 9 000 gäster".

Nicht angetastet: Tourismuslizenz 2466, Sprachenzahl, Zahlung vor Ort,
Abholung, und die Hotelbewertungszahlen (HolidayCheck, fremde Quelle).
"""
import collections
import os
import re
import sys

# Wortlaut der beiden <li>-Zeilen je Sprache (Leerzeichen tolerant)
MA = [
    'Team von 20 Mitarbeitern',
    'Team of 20',
    'Team van 20 medewerkers',
    'Echipă de 20 de persoane',
    'Team på 20 personer',
    'Équipe de 20 personnes',
    '20 fős csapat',
    'Zespół 20 osób',
]
GAESTE = [
    'über 9.000 Gäste',
    'Over 9,000 guests',
    'Meer dan 9.000 gasten',
    'Peste 9.000 de oaspeți',
    'Över 9 000 gäster',
    'Über 9.000 Gäste haben mit uns Ausflüge gemacht',
    'Plus de 9 000 clients',
    'Több mint 9 000 vendég',
    'Ponad 9000 gości',
    'Peste 9.000 de clienți',
]

def flex(t):
    """Regex, der die Zeile samt <li> findet; Leerzeichen duerfen Varianten sein."""
    teile = [re.escape(w) for w in t.split(' ')]
    return re.compile(r'<li>\s*' + r'\s+'.join(teile) + r'\s*</li>\s*')

def main():
    apply = '--apply' in sys.argv
    zaehler = collections.Counter()
    dateien = collections.Counter()
    rest = []
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in sorted(files):
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f)
            teile = p.split('/')
            sp = teile[1] if len(teile) > 2 else 'de'
            s = open(p, encoding='utf-8').read()
            neu = s
            for muster in MA + GAESTE:
                rx = flex(muster)
                n = len(rx.findall(neu))
                if n:
                    zaehler[sp + ' ' + muster] += n
                    neu = rx.sub('', neu)
            if neu != s:
                dateien[sp] += 1
                if apply:
                    open(p, 'w', encoding='utf-8').write(neu)
            # Restkontrolle: steht noch irgendwo eine dieser Zahlen?
            for m in re.finditer(r'(9[.,\u2009\u00a0 ]?000|Team (of|von|van|på|de) ?20|Echipă de 20)', neu):
                ctx = re.sub(r'\s+', ' ', neu[max(0, m.start()-80):m.end()+80])
                rest.append((p, ctx))
    print(('GESCHRIEBEN' if apply else 'TROCKENLAUF'))
    for k in sorted(zaehler):
        print('  %-45s %4d' % (k, zaehler[k]))
    print('  Dateien je Sprache:', dict(sorted(dateien.items())), '| gesamt', sum(dateien.values()))
    print('--- Restvorkommen (nicht angetastet):', len(rest))
    gesehen = set()
    for p, ctx in rest:
        if p in gesehen:
            continue
        gesehen.add(p)
        print('   ', p, '|', ctx[:150])
    return 0

if __name__ == '__main__':
    sys.exit(main())
