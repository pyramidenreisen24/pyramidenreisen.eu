#!/usr/bin/env python3
"""Erzeugt zwei Qualifier-Seiten aus dem, was die Tourenseiten selbst sagen.

/ausfluege-ohne-anzahlung.html      - Touren, deren Seite "keine/ohne Anzahlung" nennt
/ausfluege-mit-deutschem-reiseleiter.html - Touren, deren Seite einen deutschsprachigen
                                            Reiseleiter nennt und nicht zugleich einen
                                            englischsprachigen

Die Listen werden bei jedem Lauf neu aus den Seiten gelesen. Steht eine Aussage nicht
mehr auf der Seite, faellt die Tour aus der Liste.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

LABEL = {'meer': 'Inseln, Riffe und Boote', 'wueste': 'Wüste und Wadi',
         'kultur': 'Kultur, Städte und Tempel', 'tauchen': 'Tauchen'}
ORDER = ['meer', 'wueste', 'kultur', 'tauchen']


HUBS = {'touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'quad-touren-hurghada.html',
        'schnorchelausfluege-hurghada.html', 'wuestensafaris-hurghada.html', 'kultur-geschichte-hurghada.html',
        'private-bootstouren-hurghada.html', 'delfin-aktivitaeten-hurghada.html', 'wassersport-hurghada.html',
        'seereisen-hurghada.html', 'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html', 'pakete.html',
        'preise.html'}


def load():
    rows = json.load(open('build/reiseplaner-daten.json', encoding='utf-8'))
    rows = [r for r in rows if r['url'].lstrip('/') not in HUBS]
    for r in rows:
        r['_file'] = r['url'].lstrip('/')
        r['_html'] = open(r['_file'], encoding='utf-8', errors='replace').read() if os.path.exists(r['_file']) else ''
        cut = r['_html'].find('Was bei uns gilt')
        r['_body'] = r['_html'][:cut] if cut > 0 else r['_html']
    return rows


def shell_for(title, desc, canonical, nav_label):
    shell = open('gaestestimmen.html', encoding='utf-8').read()
    head_end = shell.find('</head>')
    head, top = shell[:head_end], shell[head_end:shell.find('<h1')]
    foot = shell[shell.find('<footer'):]
    if '<main' in top and '</main>' not in foot:
        foot = '</main>\n' + foot
    head = re.sub(r'(?is)<title>.*?</title>', '<title>%s</title>' % title, head, count=1)
    head = re.sub(r'(?is)(<meta name="description" content=")[^"]*(")',
                  lambda m: m.group(1) + desc + m.group(2), head, count=1)
    head = re.sub(r'(?is)(<link rel="canonical" href=")[^"]*(")',
                  lambda m: m.group(1) + canonical + m.group(2), head, count=1)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', '', head)
    head = head.replace('<link rel="canonical"',
        '<link rel="alternate" hreflang="de" href="%s">\n'
        '<link rel="alternate" hreflang="x-default" href="%s">\n'
        '<link rel="canonical"' % (canonical, canonical), 1)
    top = top.replace('<li aria-current="page">Gästestimmen</li>',
                      '<li aria-current="page">%s</li>' % nav_label)
    return head, top, foot


def li(t):
    bits = [b for b in (t.get('dauer'), ('ab %s € %s' % (t['preis'].replace('.', ''), t.get('einheit', ''))) if t.get('preis') else '') if b]
    return '<li><a href="%s">%s</a>%s</li>' % (t['url'], t['name'], (' · ' + ' · '.join(bits)) if bits else '')


def gruppen(items):
    out = []
    for key in ORDER:
        g = sorted([t for t in items if key in (t.get('interessen') or []) and not t.get('tage')], key=lambda t: t['name'].lower())
        if g:
            out.append('<h2>%s</h2><p>%d Touren.</p><ul class="clean">%s</ul>' % (LABEL[key], len(g), ''.join(li(t) for t in g)))
    mehr = sorted([t for t in items if t.get('tage')], key=lambda t: t['name'].lower())
    if mehr:
        out.append('<h2>Mehrtagesreisen</h2><p>%d Reisen. Die Abfahrtstage stehen auf der jeweiligen Seite.</p><ul class="clean">%s</ul>'
                   % (len(mehr), ''.join(li(t) for t in mehr)))
    return out


TRUST = ('<div class="card"><h2>Was bei uns gilt</h2>'
         '<p class="value-line" style="margin:10px 0 12px;font-weight:600;color:#0b3a5a">Was Sie hier buchen, '
         'ist das, was Sie bekommen: Abholung inklusive, Betreuung auf Deutsch, bezahlt wird erst vor Ort nach der Tour.</p>'
         '<ul><li>Offiziell lizenziert: Tourismuslizenz Nr. 2466 des ägyptischen Tourismusministeriums, '
         'ausgestellt am 10.03.2023. Nachweis im <a href="/impressum.html">Impressum</a>.</li>'
         '<li>Stornierung: mehr als 48 Stunden vor der Abholung kostenlos, danach gestaffelt.</li></ul></div>')


def page_anzahlung(rows):
    hit = [r for r in rows if re.search(r'[Kk]eine Anzahlung|[Oo]hne Anzahlung', r['_html'])]
    rest = len(rows) - len(hit)
    title = 'Ausflüge in Hurghada ohne Anzahlung: Zahlung erst vor Ort'
    desc = ('%d Touren in Hurghada und Marsa Alam, deren Seite ausdrücklich "keine Anzahlung" nennt: '
            'bezahlt wird erst vor Ort nach der Tour. Jede Tour mit Dauer und Preis ihrer eigenen Seite.' % len(hit))
    head, top, foot = shell_for(title, desc, 'https://pyramidenreisen.eu/ausfluege-ohne-anzahlung.html', 'Ohne Anzahlung')
    b = ['<h1>Ausflüge in Hurghada ohne Anzahlung</h1>',
         '<div class="card"><p>%d unserer Touren sagen auf ihrer eigenen Seite ausdrücklich: keine Anzahlung. '
         'Sie reservieren nichts im Voraus, Sie überweisen nichts, Sie hinterlegen keine Karte. '
         'Bezahlt wird vor Ort, nach der Tour, in Euro beim Fahrer oder Reiseleiter.</p>'
         '<p>Diese Seite zählt nur die Touren auf, deren Seite das selbst sagt. Bei den übrigen %d Touren '
         'steht der Satz nicht auf der Seite; dort gilt, was auf der jeweiligen Seite steht, und wir schreiben '
         'es Ihnen auf Anfrage. Deshalb steht hier keine Tour, nur weil wir annehmen, dass es auch für sie gilt.</p>'
         '<p>Was „keine Anzahlung“ nicht ändert: die Stornoregel. Mehr als 48 Stunden vor der Abholung ist sie '
         'kostenlos, danach gestaffelt, wie unter <a href="/stornierung.html">Stornierung</a> beschrieben. '
         'Und der Preis auf der Tour-Seite ist der Ausgangspreis; bestätigt wird er mit der Anfrage zusammen '
         'mit der Abholzeit.</p></div>' % (len(hit), rest)]
    b.extend('<div class="card">%s</div>' % g for g in gruppen(hit))
    b.append('<div class="card"><h2>Wie die Anfrage läuft</h2>'
             '<p>Datum, Personenzahl und Hotel genügen. Sie schreiben uns per WhatsApp, wir bestätigen Abholzeit '
             'und Preis, und bezahlt wird nach der Tour. Gebucht wird nichts automatisch, und auf dieser Seite '
             'wird nichts berechnet.</p>'
             '<p>Wer mehrere Touren in einer Woche machen will, findet im <a href="/reiseplaner.html">Reiseplaner</a> '
             'einen Vorschlag, und unter <a href="/ausfluege-mit-deutschem-reiseleiter.html">Ausflüge mit deutschsprachigem '
             'Reiseleiter</a> die Touren, deren Seite einen deutschsprachigen Reiseleiter nennt.</p></div>')
    b.append(TRUST)
    open('ausfluege-ohne-anzahlung.html', 'w', encoding='utf-8').write(head + top + '\n'.join(b) + foot)
    print('ausfluege-ohne-anzahlung.html:', len(hit), 'Touren')
    return hit


def page_deutsch(rows):
    hit = [r for r in rows if re.search(r'deutschsprachig', r['_body']) and not re.search(r'englischsprachig', r['_body'])]
    title = 'Ausflüge mit deutschsprachigem Reiseleiter in Hurghada'
    desc = ('%d Touren in Hurghada und Marsa Alam, deren Seite einen deutschsprachigen Reiseleiter nennt. '
            'Jede Tour mit Dauer und Preis ihrer eigenen Seite.' % len(hit))
    head, top, foot = shell_for(title, desc, 'https://pyramidenreisen.eu/ausfluege-mit-deutschem-reiseleiter.html', 'Deutschsprachiger Reiseleiter')
    b = ['<h1>Ausflüge mit deutschsprachigem Reiseleiter</h1>',
         '<div class="card"><p>Auf %d unserer Touren nennt die eigene Seite einen deutschsprachigen Reiseleiter oder '
         'eine deutschsprachige Betreuung. Genau diese Touren stehen hier. Wer auf Deutsch geführt werden möchte, '
         'sollte bei der Anfrage das Datum nennen und dazu schreiben, dass die Führung auf Deutsch sein soll; '
         'wir bestätigen es mit der Abholzeit.</p>'
         '<p>Was hier bewusst fehlt: Touren, deren Seite den Reiseleiter nicht als deutschsprachig nennt. '
         'Auf vielen davon ist der Reiseleiter englischsprachig, und das steht auf der jeweiligen Seite. '
         'Wir versprechen auf dieser Seite keine deutschsprachige Führung für eine Tour, deren Seite sie nicht nennt.</p>'
         '<p>Bei den Klöstern, in Luxor und in Kairo hängt die Sprache außerdem am Tag und am Guide; '
         'die Seite der jeweiligen Tour sagt, was dort gilt.</p></div>' % len(hit)]
    b.extend('<div class="card">%s</div>' % g for g in gruppen(hit))
    b.append('<div class="card"><h2>Wie die Anfrage läuft</h2>'
             '<p>Datum, Personenzahl und Hotel genügen. Sie schreiben uns per WhatsApp, wir bestätigen Abholzeit, '
             'Preis und die Sprache der Führung. Bezahlt wird nach der Tour vor Ort.</p>'
             '<p>Ohne Anzahlung buchen Sie die Touren, die unter <a href="/ausfluege-ohne-anzahlung.html">Ausflüge ohne '
             'Anzahlung</a> stehen. Eine ganze Woche stellt der <a href="/reiseplaner.html">Reiseplaner</a> zusammen.</p></div>')
    b.append(TRUST)
    open('ausfluege-mit-deutschem-reiseleiter.html', 'w', encoding='utf-8').write(head + top + '\n'.join(b) + foot)
    print('ausfluege-mit-deutschem-reiseleiter.html:', len(hit), 'Touren')
    return hit


if __name__ == '__main__':
    rows = load()
    page_anzahlung(rows)
    page_deutsch(rows)
