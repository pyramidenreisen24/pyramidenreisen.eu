#!/usr/bin/env python3
"""Erzeugt /saison-2027-hurghada.html: die Saison-Seite fuer 2027.

Alle Angaben kommen aus build/reiseplaner-daten.json, also aus den Seiten selbst.
Keine Verfuegbarkeit, keine Termine, keine erfundenen Preise.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

KATEGORIEN = [
    ('touren-hurghada.html', 'Alle Touren ab Hurghada 2027'),
    ('bootstouren-inseln-hurghada.html', 'Bootstouren und Inseln 2027'),
    ('wuestensafaris-hurghada.html', 'Wüstensafaris 2027'),
    ('kultur-geschichte-hurghada.html', 'Kultur und Geschichte 2027'),
    ('tauchen-padi-hurghada.html', 'Tauchen und PADI 2027'),
    ('nilkreuzfahrten-hurghada.html', 'Nilkreuzfahrten 2027'),
    ('preise.html', 'Preisliste 2027'),
]

GRUPPEN = [
    ('meer', 'Inseln, Riffe und Boote'),
    ('wueste', 'Wüste und Wadi'),
    ('kultur', 'Kultur, Städte und Tempel'),
    ('tauchen', 'Tauchen'),
]


def preis(t):
    if not t.get('preis'):
        return ''
    return 'ab %s € %s' % (t['preis'].replace('.', ''), t.get('einheit', ''))


def li(t):
    bits = []
    if t.get('dauer'):
        bits.append(t['dauer'])
    if preis(t):
        bits.append(preis(t))
    tail = (' · ' + ' · '.join(bits)) if bits else ''
    return '<li><a href="%s">%s</a>%s</li>' % (t['url'], t['name'], tail)


def main():
    rows = json.load(open('build/reiseplaner-daten.json', encoding='utf-8'))
    kat_urls = {u for u, _ in KATEGORIEN}
    y2027 = [r for r in rows if '2027' in r['name'] and r['url'].lstrip('/') not in kat_urls]

    tag = [t for t in y2027 if not t.get('tage')]
    mehr = [t for t in y2027 if t.get('tage')]

    shell = open('gaestestimmen.html', encoding='utf-8').read()
    head_end = shell.find('</head>')
    head, top = shell[:head_end], shell[head_end:shell.find('<h1')]
    foot = shell[shell.find('<footer'):]
    if '<main' in top and '</main>' not in foot:
        foot = '</main>\n' + foot

    title = 'Saison 2027 in Hurghada: Touren mit Preis für 2027'
    desc = ('Die Saison 2027 in Hurghada: Inseln, Wüste, Kultur, Tauchen und Mehrtagesreisen, '
            'die für 2027 ausgezeichnet sind. Jeder Preis ist der Preis der jeweiligen Tour, '
            'Termine stimmen wir mit Ihnen ab. Keine Verfügbarkeit, keine Buchung auf dieser Seite.')
    head = re.sub(r'(?is)<title>.*?</title>', '<title>%s</title>' % title, head, count=1)
    head = re.sub(r'(?is)(<meta name="description" content=")[^"]*(")',
                  lambda m: m.group(1) + desc + m.group(2), head, count=1)
    head = re.sub(r'(?is)(<link rel="canonical" href=")[^"]*(")',
                  lambda m: m.group(1) + 'https://pyramidenreisen.eu/saison-2027-hurghada.html' + m.group(2), head, count=1)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', '', head)
    head = head.replace('<link rel="canonical"',
        '<link rel="alternate" hreflang="de" href="https://pyramidenreisen.eu/saison-2027-hurghada.html">\n'
        '<link rel="alternate" hreflang="x-default" href="https://pyramidenreisen.eu/saison-2027-hurghada.html">\n'
        '<link rel="canonical"', 1)

    b = []
    b.append('<h1>Saison 2027 in Hurghada: was 2027 läuft und was es kostet</h1>')
    b.append('<div class="card"><p>Diese Seite sammelt die Touren, die bei uns für 2027 ausgezeichnet sind, '
             'nach Art sortiert, jede mit ihrer Dauer und dem Preis, der auf ihrer eigenen Seite steht. '
             'Bei den Tagestouren gibt es keine festen Abfahrten: Sie nennen uns Ihr Datum, wir stimmen die Abholung mit Ihnen ab. '
             'Bei den Mehrtagesreisen und Nilkreuzfahrten gibt es feste Abfahrtstage; sie stehen auf der jeweiligen Seite. '
             'Was hier steht, ist eine Übersicht und keine Verfügbarkeit. Gebucht wird nichts auf dieser Seite.</p>'
             '<p>Wie die Saison 2027 abläuft, hängt an Ihrer Reisezeit und an dem, was Sie sehen wollen: '
             'Die Inseltage liegen im Roten Meer, die Wüstentouren am Nachmittag und am Abend, die Kulturtage '
             'in Luxor und Kairo sind lange Tage mit früher Abfahrt.</p></div>')

    b.append('<div class="card"><h2>Die Übersichten für 2027</h2><ul class="clean">')
    for u, n in KATEGORIEN:
        b.append('<li><a href="/%s">%s</a></li>' % (u, n))
    b.append('</ul></div>')

    for key, label in GRUPPEN:
        items = [t for t in tag if key in (t.get('interessen') or [])]
        if not items:
            continue
        items.sort(key=lambda t: t['name'].lower())
        b.append('<div class="card"><h2>%s</h2><p>%d Touren, Preise wie auf der jeweiligen Seite.</p><ul class="clean">'
                 % (label, len(items)))
        b.extend(li(t) for t in items)
        b.append('</ul></div>')

    if mehr:
        mehr.sort(key=lambda t: t['name'].lower())
        b.append('<div class="card"><h2>Mehrtagesreisen 2027</h2>'
                 '<p>Zwei bis fünf Tage, mit Übernachtung. Der Ablauf steht auf jeder Seite Tag für Tag, '
                 'die Abfahrtstage ebenfalls.</p><ul class="clean">')
        b.extend(li(t) for t in mehr)
        b.append('</ul></div>')

    b.append('<div class="card"><h2>Der 2. August 2027</h2>'
             '<p>Am 2. August 2027 liegt eine totale Sonnenfinsternis über Luxor. '
             'Was an diesem Tag zu sehen ist, wann sie beginnt und wie lang die Finsternis dauert, '
             'steht auf der eigenen Seite dazu: '
             '<a href="/sonnenfinsternis-2027-luxor.html">Sonnenfinsternis 2027 in Luxor</a>. '
             'Für diesen Tag gilt dasselbe wie für jede andere Tour: Sie fragen an, wir bestätigen.</p></div>')

    b.append('<div class="card"><h2>Vor der Reise</h2><ul class="clean">'
             '<li><a href="/egypt-2027/de.html">Ägypten 2027: Reisepass, Visum und Planung</a> – was vor der Einreise zu tun ist.</li>'
             '<li><a href="/preise.html">Preisliste 2027</a> – alle Preise auf einer Seite.</li>'
             '<li><a href="/reiseplaner.html">Reiseplaner</a> – Ihre Woche aus unseren Touren zusammengestellt.</li>'
             '</ul></div>')

    b.append('<div class="card"><h2>Häufige Fragen zur Saison 2027</h2>'
             '<h3>Gibt es feste Termine für 2027?</h3>'
             '<p>Bei den Tagestouren nein: Jede findet an dem Tag statt, den Sie nennen. Wir prüfen die Abholzeit an Ihrem Hotel '
             'und bestätigen sie zusammen mit dem Preis. Bei den Mehrtagesreisen und Nilkreuzfahrten gibt es feste Abfahrtstage, '
             'die auf der jeweiligen Seite stehen.</p>'
             '<h3>Sind die Preise für 2027 fest?</h3>'
             '<p>Der Preis auf der jeweiligen Tour-Seite ist der Ausgangspreis. Bestätigt wird er mit der Anfrage, '
             'zusammen mit der Abholzeit. Was zusätzlich kostet, steht auf der Tour-Seite unter „Nicht im Preis“.</p>'
             '<h3>Warum stehen manche Touren ohne 2027 im Namen hier?</h3>'
             '<p>Weil auf dieser Seite nur die Touren stehen, die für 2027 ausgezeichnet sind. '
             'Alles andere finden Sie unter <a href="/touren-hurghada.html">allen Touren ab Hurghada</a>.</p>'
             '</div>')

    b.append('<div class="card"><h2>Was bei uns gilt</h2>'
             '<p class="value-line" style="margin:10px 0 12px;font-weight:600;color:#0b3a5a">Was Sie hier buchen, '
             'ist das, was Sie bekommen: Abholung inklusive, Betreuung auf Deutsch, bezahlt wird erst vor Ort nach der Tour.</p>'
             '<ul><li>Offiziell lizenziert: Tourismuslizenz Nr. 2466 des ägyptischen Tourismusministeriums, '
             'ausgestellt am 10.03.2023. Nachweis im <a href="/impressum.html">Impressum</a>.</li>'
             '<li>Keine Anzahlung. Bezahlt wird vor Ort nach der Tour.</li>'
             '<li>Stornierung: mehr als 48 Stunden vor der Abholung kostenlos, danach gestaffelt.</li>'
             '</ul></div>')

    body = '\n'.join(b)
    page = head + top + body + foot
    page = page.replace('<li aria-current="page">Gästestimmen</li>', '<li aria-current="page">Saison 2027</li>')
    open('saison-2027-hurghada.html', 'w', encoding='utf-8').write(page)
    print('saison-2027-hurghada.html:', len(page), 'Bytes,', len(tag), 'Tagestouren,', len(mehr), 'Mehrtagesreisen')


if __name__ == '__main__':
    main()
