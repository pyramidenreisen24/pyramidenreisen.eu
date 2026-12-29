#!/usr/bin/env python3
"""Bestandsaufnahme hreflang: welche Sprachseiten haben keinen vollstaendigen,
gegenseitigen Satz?

Gruppiert die Seiten nach ihrer deutschen Schluesselseite. Eine Seite gilt als
unvollstaendig, wenn es zu ihrer Gruppe mehr als eine Sprachfassung gibt und ihr
eigener Alternate-Satz nicht alle vorhandenen Fassungen nennt (ohne x-default).

Aufruf: python3 _build/hreflang_analyse.py [--json DATEI]
"""
import glob
import json
import os
import re
import sys

SPRACHEN = ('de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv')
BASIS = 'https://pyramidenreisen.eu/'

# Seiten ohne de-Verweis, deren Schluesselseite nicht ueber den Dateinamen
# gefunden wird. Links: Sprachseite, rechts: deutsche Seite.
HAND = {
    'sv/introduktionsdykning-hurghada.html': 'schnuppertauchen-hurghada.html',
    'sv/dykning-marsa-alam.html': 'tauchen-marsa-alam-tagesausflug.html',
    'sv/nilkryssning-tre-natter.html': 'nilkreuzfahrt-3-naechte.html',
    'sv/nilkryssning-fyra-natter.html': 'nilkreuzfahrt-5-tage.html',
    'sv/flyg-till-egypten.html': 'fluege-aegypten.html',
    'sv/marsa-alam-utflykter.html': 'marsa-alam-ausfluege.html',
    'fr/bapteme-plongee-hurghada.html': 'schnuppertauchen-hurghada.html',
    'fr/plongee-marsa-alam.html': 'tauchen-marsa-alam-tagesausflug.html',
    'fr/croisiere-nil-trois-nuits.html': 'nilkreuzfahrt-3-naechte.html',
    'fr/croisiere-nil-quatre-nuits.html': 'nilkreuzfahrt-5-tage.html',
    'fr/vols-vers-legypte.html': 'fluege-aegypten.html',
    'fr/excursions-marsa-alam.html': 'marsa-alam-ausfluege.html',
    'fr/culture-histoire-hurghada.html': 'kultur-geschichte-hurghada.html',
    'fr/plongee-padi-hurghada.html': 'tauchen-padi-hurghada.html',
    'fr/croisieres-nil-hurghada.html': 'nilkreuzfahrten-hurghada.html',
    'hu/bevezeto-buvarozas-hurgada.html': 'schnuppertauchen-hurghada.html',
    'hu/buvarozas-marsa-alambol.html': 'tauchen-marsa-alam-tagesausflug.html',
    'hu/nil-cruise-harom-ej.html': 'nilkreuzfahrt-3-naechte.html',
    'hu/nil-cruise-negy-ej.html': 'nilkreuzfahrt-5-tage.html',
    'hu/repulojarat-egyiptomba.html': 'fluege-aegypten.html',
    'hu/marsa-alam-kirandulasok.html': 'marsa-alam-ausfluege.html',
    'hu/kultura-tortenelem-hurgada.html': 'kultur-geschichte-hurghada.html',
    'hu/buvarozas-padi-hurgada.html': 'tauchen-padi-hurghada.html',
    'hu/nil-cruise-hurgada.html': 'nilkreuzfahrten-hurghada.html',
    'hu/padi-open-water-hurgada.html': 'padi-open-water-hurghada.html',
    'hu/padi-advanced-hurgada.html': 'padi-advanced-hurghada.html',
    'ro/toate-excursiile.html': 'touren-hurghada.html',
    'ro/zboruri-egipt.html': 'fluege-aegypten.html',
    'fr/dauphins-hurghada.html': 'delfin-aktivitaeten-hurghada.html',
    'fr/hurghada-et-alentours.html': 'hurghada-umgebung.html',
    'fr/sports-nautiques-hurghada.html': 'wassersport-hurghada.html',
}


def url_zu_datei(url):
    return (url or '').replace(BASIS, '').strip() or 'index.html'


def main():
    seiten = {}
    for pfad in glob.glob('**/*.html', recursive=True):
        if pfad.startswith('_internal') or pfad.startswith('www.'):
            continue
        with open(pfad, encoding='utf-8', errors='replace') as fh:
            s = fh.read()
        can = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        alts = dict(re.findall(
            r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', s))
        sp = pfad.split('/')[0] if '/' in pfad else 'de'
        seiten[pfad] = {'can': can.group(1) if can else '',
                        'alts': alts,
                        'sp': sp if sp in SPRACHEN else 'de'}

    gruppen = {}
    ungeklaert = []
    for pfad, d in seiten.items():
        if 'de' in d['alts']:
            k = url_zu_datei(d['alts']['de'])
        elif d['sp'] == 'de':
            k = pfad
        elif pfad in HAND:
            k = HAND[pfad]
        else:
            # gleicher Dateiname in der deutschen Fassung?
            name = pfad.split('/', 1)[1]
            k = name if os.path.exists(name) else None
        if k is None or not os.path.exists(k):
            ungeklaert.append(pfad)
            continue
        gruppen.setdefault(k, {})[d['sp']] = pfad

    unvoll = []
    for k, mitglieder in gruppen.items():
        if len(mitglieder) < 2:
            continue
        soll = set(mitglieder)
        for sp, pfad in mitglieder.items():
            ist = set(seiten[pfad]['alts']) - {'x-default'}
            if not soll <= ist:
                unvoll.append((pfad, sp, sorted(soll - ist)))

    print('Seiten gesamt:                 ', len(seiten))
    print('Gruppen (deutsche Schluessel): ', len(gruppen))
    print('Gruppen mit mehreren Sprachen: ',
          sum(1 for m in gruppen.values() if len(m) > 1))
    print('Nicht zugeordnet:              ', len(ungeklaert))
    for p in ungeklaert[:15]:
        print('   ?', p)
    print('Seiten mit unvollstaendigem Satz:', len(unvoll))
    je = {}
    for p, sp, fehlt in unvoll:
        je.setdefault(sp, []).append((p, fehlt))
    for sp in SPRACHEN:
        if sp in je:
            print('   %-3s %3d' % (sp, len(je[sp])))
            for p, fehlt in je[sp][:8]:
                print('        %-45s fehlt: %s' % (p, ','.join(fehlt)))

    if '--json' in sys.argv:
        ziel = sys.argv[sys.argv.index('--json') + 1]
        with open(ziel, 'w', encoding='utf-8') as fh:
            json.dump({'gruppen': gruppen, 'unvollstaendig': unvoll,
                       'ungeklaert': ungeklaert}, fh, ensure_ascii=False, indent=1)
        print('JSON:', ziel)


if __name__ == '__main__':
    main()
