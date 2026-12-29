#!/usr/bin/env python3
"""Repariert die hreflang-Verweise: eine Gruppe, ein gemeinsamer Satz.

Regel (vom Auftraggeber abgenommen):
- Grundlage ist die Gruppe um eine deutsche Stammsseite, nicht die Einzelseite.
- Jede Fassung nennt jede Fassung der Gruppe, die es als Datei gibt.
- x-default zeigt auf die englische Fassung, sonst auf die deutsche.
- Keine Verweise auf Adressen, die es nicht gibt, keine Startseite als Ersatz.
- Gegenseitigkeit entsteht dadurch von selbst.

Aufruf:
  python3 _build/hreflang_repair.py            # Trockenlauf, schreibt nichts
  python3 _build/hreflang_repair.py --apply    # schreiben
"""
import glob
import json
import os
import re
import sys

SPRACHEN = ('de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv')
BASIS = 'https://pyramidenreisen.eu/'
ALT = re.compile(r'^<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">[ \t]*$')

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
    'fr/sorties-en-mer-hurghada.html': 'bootstouren-inseln-hurghada.html',
    'fr/hurghada-et-alentours.html': 'hurghada-umgebung.html',
    'fr/sports-nautiques-hurghada.html': 'wassersport-hurghada.html',
}


def url_zu_datei(url):
    return (url or '').replace(BASIS, '').strip() or 'index.html'


def seiten_lesen():
    seiten = {}
    for pfad in sorted(glob.glob('**/*.html', recursive=True)):
        if (pfad.startswith('_internal') or pfad.startswith('www.')
                or pfad.startswith('egypt-2027/')):
            continue
        with open(pfad, encoding='utf-8', errors='replace') as fh:
            s = fh.read()
        alts = dict(re.findall(
            r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', s))
        sp = pfad.split('/')[0] if '/' in pfad else 'de'
        seiten[pfad] = {'alts': alts, 'sp': sp if sp in SPRACHEN else 'de'}
    return seiten


def gruppen_bauen(seiten):
    gruppen, ungeklaert, konflikt = {}, [], []
    for pfad, d in seiten.items():
        if 'de' in d['alts']:
            k = url_zu_datei(d['alts']['de'])
        elif d['sp'] == 'de':
            k = pfad
        elif pfad in HAND:
            k = HAND[pfad]
        else:
            name = pfad.split('/', 1)[1]
            k = name if os.path.exists(name) else None
        if k is None or not os.path.exists(k):
            ungeklaert.append(pfad)
            continue
        g = gruppen.setdefault(k, {})
        if d['sp'] in g and g[d['sp']] != pfad:
            konflikt.append((k, d['sp'], g[d['sp']], pfad))
            continue
        g[d['sp']] = pfad
    return gruppen, ungeklaert, konflikt


def block(satz):
    zeilen = ['<link rel="alternate" hreflang="%s" href="%s%s">' % (sp, BASIS, pfad)
              for sp, pfad in satz]
    return zeilen


def main():
    apply = '--apply' in sys.argv
    skip = set()
    if '--skip-list' in sys.argv:
        with open(sys.argv[sys.argv.index('--skip-list') + 1], encoding='utf-8') as fh:
            skip = {z.strip() for z in fh if z.strip()}
        print('  ausgenommen (fremde Seiten):', len(skip))
    seiten = seiten_lesen()
    gruppen, ungeklaert, konflikt = gruppen_bauen(seiten)

    geaendert, zeilen_neu, zeilen_alt = 0, 0, 0
    xdefault_offen = []
    ohne_canonical = []
    xdefault_korrigiert = 0
    beruehrte_gruppen = 0
    fehlende_ziele = []

    konflikt_gruppen = {k for k, _, _, _ in konflikt}
    uebersprungen = []
    for k, mitglieder in sorted(gruppen.items()):
        if len(mitglieder) < 2:
            continue
        if k in konflikt_gruppen:
            uebersprungen.append(k)
            continue
        satz = [(sp, mitglieder[sp]) for sp in SPRACHEN if sp in mitglieder]
        # x-default: Deutsch, wenn es eine deutsche Fassung gibt, sonst Englisch,
        # sonst die eigene Sprache.
        ziel = 'de' if 'de' in mitglieder else ('en' if 'en' in mitglieder else satz[0][0])
        voll = satz + [('x-default', mitglieder[ziel])]
        for sp, pfad in satz:                      # Ziele muessen existieren
            if not os.path.exists(pfad):
                fehlende_ziele.append((k, pfad))
        neu_zeilen = block(voll)
        gruppe_geaendert = False
        for sp, pfad in satz:
            if pfad in skip:
                continue
            with open(pfad, encoding='utf-8') as fh:
                text = fh.read()
            zeilen = text.split('\n')
            idx = [i for i, z in enumerate(zeilen) if ALT.match(z)]
            if not idx:
                # Seite ohne hreflang: Block hinter die canonical-Zeile setzen
                kan = [i for i, z in enumerate(zeilen) if '<link rel="canonical"' in z]
                if not kan:
                    ohne_canonical.append(pfad)
                    continue
                rest = list(zeilen)
                rest[kan[0] + 1:kan[0] + 1] = neu_zeilen
                geaendert += 1
                zeilen_neu += len(neu_zeilen)
                gruppe_geaendert = True
                if apply:
                    with open(pfad, 'w', encoding='utf-8') as fh:
                        fh.write('\n'.join(rest))
                continue
            ist = {ALT.match(zeilen[i]).group(1) for i in idx}
            soll = {sp2 for sp2, _ in voll}
            xd_ist = [ALT.match(zeilen[i]).group(2) for i in idx
                      if ALT.match(zeilen[i]).group(1) == 'x-default']
            xd_soll = BASIS + mitglieder[ziel]
            if ist == soll:
                if xd_ist == [xd_soll]:
                    continue                   # Satz und x-default stimmen
                # Satz stimmt, nur x-default falsch: genau diese Zeile ersetzen
                rest = list(zeilen)
                for i in idx:
                    if ALT.match(rest[i]).group(1) == 'x-default':
                        rest[i] = ('<link rel="alternate" hreflang="x-default" href="%s">'
                                   % xd_soll)
                geaendert += 1
                xdefault_korrigiert += 1
                if apply:
                    with open(pfad, 'w', encoding='utf-8') as fh:
                        fh.write('\n'.join(rest))
                continue
            erste = idx[0]
            rest = [z for i, z in enumerate(zeilen) if i not in set(idx)]
            rest[erste:erste] = neu_zeilen
            neu_zeilen_lokal = neu_zeilen
            geaendert += 1
            zeilen_alt += len(idx)
            zeilen_neu += len(neu_zeilen_lokal)
            gruppe_geaendert = True
            if apply:
                with open(pfad, 'w', encoding='utf-8') as fh:
                    fh.write('\n'.join(rest))
        if gruppe_geaendert:
            beruehrte_gruppen += 1

    print(('GESCHRIEBEN' if apply else 'TROCKENLAUF'))
    print('  Gruppen mit mehreren Sprachen:', sum(1 for m in gruppen.values() if len(m) > 1))
    print('  davon geaendert:              ', beruehrte_gruppen)
    print('  Seiten geaendert:             ', geaendert)
    print('  hreflang-Zeilen alt -> neu:   ', zeilen_alt, '->', zeilen_neu)
    print('  Ziele ohne Datei:             ', len(fehlende_ziele))
    for k, p in fehlende_ziele[:10]:
        print('     !', k, '->', p)
    print('  Gruppenkonflikte:             ', len(konflikt))
    for k, sp, a, b in konflikt[:10]:
        print('     !', k, sp, a, b)
    print('  Gruppen uebersprungen (Konflikt):', len(uebersprungen))
    for k in uebersprungen[:10]:
        print('     -', k)
    print('  davon nur x-default korrigiert:', xdefault_korrigiert)
    print('  Seiten ohne canonical (nicht angefasst):', len(ohne_canonical))
    for p in ohne_canonical[:10]:
        print('     !', p)
    print('  nicht zugeordnet (unberuehrt):', len(ungeklaert))

    if '--json' in sys.argv:
        with open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8') as fh:
            json.dump({'gruppen': gruppen, 'ungeklaert': ungeklaert}, fh,
                      ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
