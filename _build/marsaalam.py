#!/usr/bin/env python3
"""Baut die Reihe "Marsa Alam ab <Flughafen>" und den Hub aus _build/marsaalam/*.json.

Geruest, Kopf und Schema kommen aus _build/staedte.py, damit beide Reihen dieselbe
Navigation und dieselbe FAQ-Logik haben. Der Transfer ab RMF steht nur auf dem Hub:
er ist fuer alle Seiten derselbe und wird nicht elfmal wiederholt.
Aufruf:
    python3 _build/marsaalam.py
    python3 _build/marsaalam.py --probe
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import staedte as S

HUB = 'marsa-alam-ab-flughaefen.html'
LAND_ORDER = ['Deutschland', 'Österreich', 'Schweiz']

TRANSFER = [
    ['Port Ghalib', '7,7 km', '12 Minuten'],
    ['Marsa Alam, der Ort', '68,1 km', '49 Minuten'],
    ['El Quseir', '75,0 km', '58 Minuten'],
    ['Hamata', '174,9 km', '2 Std. 4 Min.'],
]


def main_bauen(s):
    teile = ['<main id="main" class="container">\n', S.krumen_nav(s), '\n',
             '<h1>%s</h1>\n' % s['h1'],
             '<p class="article-meta">%s</p>\n' % s['meta_zeile'],
             S.hero(), '\n']
    teile.append('<div class="card">\n%s\n</div>\n' % '\n'.join('<p>%s</p>' % p for p in s['intro']))

    f = s['flug']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % f['titel'])
    teile.append(S.tabelle(None, f['tabelle']))
    teile.append('\n<p>%s</p>\n' % f['airlines_zeile'])
    teile.append('<ul class="clean">%s</ul>\n' % ''.join('<li>%s</li>' % a for a in f['airlines']))
    teile.append('\n'.join('<p>%s</p>' % p for p in f['absaetze']))
    teile.append('\n<p><small>%s</small></p>\n</div>\n' % f['quelle'])

    a = s['ankunft']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % a['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in a['absaetze']))
    teile.append('\n<p><a href="/%s">Fahrzeiten ab dem Flughafen Marsa Alam</a></p>\n</div>\n' % HUB)

    r = s['reisezeit']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % r['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in r['absaetze']))
    teile.append('\n<p>%s</p>\n' % r['ferien_zeile'])
    teile.append(S.tabelle(['Ferien', 'Zeitraum'], r['ferien']))
    teile.append('\n<p>%s</p>\n<p><small>%s</small></p>\n</div>\n' % (r['ferien_hinweis'], r['ferien_quelle']))

    an = s['anreise']
    teile.append('<div class="card">\n<h2>%s</h2>\n' % an['titel'])
    teile.append('\n'.join('<p>%s</p>' % p for p in an['absaetze']))
    teile.append('\n<p><small>%s</small></p>\n</div>\n' % an['quelle'])

    teile.append('<div class="card">\n<h2>%s</h2>\n<p>%s</p>\n<div class="readnext">\n'
                 % (s['touren_titel'], s['touren_text']))
    teile.append('\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in s['touren']))
    teile.append('\n</div>\n</div>\n')

    teile.append('<div class="card faq">\n<h2>Häufige Fragen</h2>\n')
    for q, a_ in s['faq']:
        teile.append('<details><summary>%s</summary><p>%s</p></details>' % (q, a_))
    teile.append('\n</div>\n')

    teile.append('<div class="card">\n<h2>Weiterlesen</h2>\n<div class="readnext">\n')
    teile.append('\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in s['weiter']))
    teile.append('\n</div>\n%s\n</div>\n' % S.FAKTEN)
    teile.append('</main>')
    return ''.join(teile)


def hub_bauen(seiten):
    anzahl = len(seiten)
    karten = {}
    for s in seiten:
        karten.setdefault(s['land'], []).append(s)
    if anzahl == 11:
        reihe = ('Elf Flughäfen im deutschsprachigen Raum haben hier eine eigene Seite: zehn mit belegtem '
                 'Direktflug nach Marsa Alam, Genf mit offener Quellenlage.')
    else:
        reihe = ('Die Seiten entstehen Flughafen für Flughafen. Hier stehen die fertigen; '
                 'die übrigen folgen.')
    krumen = [['Anreise nach Marsa Alam', None]]
    seite = {
        'slug': HUB[:-5],   # ohne .html, sonst baut head_bauen eine doppelte Endung
        'title': 'Marsa Alam ab Flughäfen: Direktflüge, Transfer und Ferien',
        'description': 'Welche Flughäfen in Deutschland, Österreich und der Schweiz Marsa Alam '
                       'direkt anfliegen, mit Flugzeit, Fahrzeiten ab RMF und den Ferienterminen je Region.',
        'h1': 'Marsa Alam ab Flughäfen in Deutschland, Österreich und der Schweiz',
        'meta_zeile': 'Übersicht · Stand 30. Dezember 2026 · Lesezeit etwa 4 Minuten',
        'datum': '2026-12-30',
        'stand': '30. Dezember 2026',
        'krumen': krumen,
        'quellen': [],
    }
    teile = ['<main id="main" class="container">\n', S.krumen_nav(seite), '\n',
             '<h1>%s</h1>\n' % seite['h1'],
             '<p class="article-meta">%s</p>\n' % seite['meta_zeile'],
             '<div class="card">\n<p>Marsa Alam hat einen eigenen Flughafen, den Marsa Alam International (RMF), '
             'bei Port Ghalib. Von Deutschland, Österreich und der Schweiz fliegen ihn mehrere Airlines direkt an, '
             'im Winter mehr als im Sommer.</p>\n'
             '<p>%s</p>\n'
             '<p>Je Flughafen eine Seite: was dort fliegt, an welchen Tagen, wie lange der Flug dauert, wie Sie zum '
             'Flughafen kommen und wann in der Region Ferien sind. Wo eine Quelle keine Flugtage nennt, steht das da.</p>\n'
             '</div>\n' % reihe]

    for land in LAND_ORDER:
        gruppe = sorted(karten.get(land, []), key=lambda x: x['stadt'])
        if not gruppe:
            continue
        teile.append('<div class="card">\n<h2>%s</h2>\n<ul class="clean">\n' % land)
        for s in gruppe:
            teile.append('<li><a href="/%s.html"><b>%s (%s)</b></a> &ndash; %s</li>\n'
                         % (s['slug'], s['stadt'], s['iata'], s['kurz']))
        teile.append('</ul>\n</div>\n')

    teile.append('<div class="card">\n<h2>Ankunft in Marsa Alam: wer den Transfer macht</h2>\n'
                 '<p>Den Transfer vom Flughafen zum Hotel organisiert in der Regel das Hotel oder der '
                 'Reiseveranstalter. Auf unseren Touren ist die Abholung am Hotel im Preis; Transfers ab dem '
                 'Flughafen Marsa Alam gehören nicht dazu und werden hier nicht angeboten.</p>\n'
                 '<p>Die Tabelle nennt die Fahrzeiten in die Hotelgebiete, damit Sie vor der Buchung sehen, wie weit '
                 'Ihr Hotel vom Flughafen entfernt liegt.</p>\n')
    teile.append(S.tabelle(['Ziel', 'Entfernung', 'Fahrzeit'], TRANSFER))
    teile.append('\n<p>Die Fahrzeiten sind aus OpenStreetMap-Straßendaten für freien Verkehr berechnet, nicht '
                 'gemessen. Mit Verkehr, Baustelle oder einer Kontrolle am Flughafen dauert es länger.</p>\n'
                 '<p><small>Quelle: egyptairports.net, Marsa Alam airport transfers, abgerufen am 30. Dezember 2026 '
                 '(Berechnung auf OpenStreetMap-Daten).</small></p>\n</div>\n')

    seite['faq'] = [
        ['Welche Flughäfen fliegen Marsa Alam direkt an?',
         'Zehn im deutschsprachigen Raum mit belegtem Direktflug: sieben in Deutschland, zwei in Österreich und '
         'einer in der Schweiz (Zürich). Beim elften, Genf, widersprechen sich die Quellen; das steht auf der '
         'Genfer Seite.'],
        ['Wie komme ich vom Flughafen Marsa Alam zum Hotel?',
         'In der Regel organisiert das Hotel oder der Reiseveranstalter den Transfer. Die Fahrzeiten in die '
         'Hotelgebiete stehen oben in der Tabelle.'],
        ['Kann ich bei euch einen Transfer ab dem Flughafen Marsa Alam buchen?',
         'Nein. Wir holen Sie bei unseren Touren am Hotel ab; Transfers ab dem Flughafen gehören nicht dazu.'],
        ['Wann ist die beste Reisezeit für Marsa Alam?',
         'Frühjahr und Herbst. Der Hochsommer ist die heißeste Zeit des Jahres, im Winter ist das Wasser kühler.'],
    ]
    teile.append('<div class="card faq">\n<h2>Häufige Fragen</h2>\n')
    for q, a_ in seite['faq']:
        teile.append('<details><summary>%s</summary><p>%s</p></details>' % (q, a_))
    teile.append('\n</div>\n')
    teile.append('<div class="card">\n<h2>Weiterlesen</h2>\n<div class="readnext">\n'
                 '<a href="/marsa-alam.html"><b>Marsa Alam</b><span>Der Ort, die Riffe und die Hotelgebiete</span></a>\n'
                 '<a href="/marsa-alam-ausfluege.html"><b>Ausflüge ab Marsa Alam</b>'
                 '<span>Die Touren mit Preisen</span></a>\n'
                 '<a href="/hurghada-ab-flughaefen.html"><b>Hurghada ab Flughäfen</b>'
                 '<span>Dieselbe Übersicht für Hurghada</span></a>\n'
                 '<a href="/fluege-aegypten.html"><b>Flüge suchen</b>'
                 '<span>Abflughafen wählen, Preise bei Skyscanner</span></a>\n'
                 '</div>\n</div>\n</main>')
    return seite, ''.join(teile)


def main():
    probe = '--probe' in sys.argv
    geruest = S.lies(S.GERUEST)
    i = geruest.find('<main')
    head, tail = geruest[:i], geruest[geruest.find('</main>') + 7:]
    dateien = sorted(glob.glob('_build/marsaalam/*.json'))
    if not dateien:
        print('keine Datendateien in _build/marsaalam/')
        return 1
    seiten = []
    for d in dateien:
        s = json.load(open(d, encoding='utf-8'))
        s['daten_datei'] = os.path.basename(d)
        s.setdefault('datum', '2026-12-30')
        s.setdefault('stand', '30. Dezember 2026')
        seiten.append(s)
    for s in seiten:
        html = S.quellenkopf(s) + S.head_bauen(head, s) + main_bauen(s) + tail
        if not probe:
            open(s['slug'] + '.html', 'w', encoding='utf-8').write(html)
        print('  geschrieben:', s['slug'] + '.html')
    hub, hub_main = hub_bauen(seiten)
    hub_html = ('<!--\n  %s\n  Stand: %s\n  Gebaut mit _build/marsaalam.py.\n-->\n'
                % (hub['h1'], hub['stand'])) + S.head_bauen(head, hub) + hub_main + tail
    if not probe:
        open(HUB, 'w', encoding='utf-8').write(hub_html)
    print('  geschrieben:', HUB)
    print('Seiten:', len(seiten) + 1, '| Stadtseiten:', len(seiten))
    return 0


if __name__ == '__main__':
    sys.exit(main())
