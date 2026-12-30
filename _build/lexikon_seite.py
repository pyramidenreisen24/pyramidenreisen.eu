#!/usr/bin/env python3
"""Lexikon-Grundstock: neue Ratgeberseiten aus der Vorlage von steckdosen-aegypten-adapter.html.

Die Vorlage liefert Kopf, Navigation, Fusszeile und CSS-Klassen. Ersetzt werden Titel,
Beschreibung, Canonical, hreflang (nur Deutsch), og/twitter, JSON-LD und der Inhalt.

    python3 _build/lexikon_seite.py            # Trockenlauf
    python3 _build/lexikon_seite.py --apply
"""
import re, sys, json

APPLY = '--apply' in sys.argv
VORLAGE = 'ratgeber/steckdosen-aegypten-adapter.html'
BASE = 'https://pyramidenreisen.eu'

SEITEN = [
    {
        'datei': 'ratgeber/zeitunterschied-aegypten-deutschland.html',
        'titel': 'Zeitunterschied Ägypten–Deutschland: 0 oder 1 Stunde',
        'desc': 'Ägypten liegt 2027 entweder eine Stunde vor Deutschland oder gleichauf. Die zwei Fenster ohne Zeitunterschied, mit Datum, und was das für Abholung und Rückflug heißt.',
        'h1': 'Zeitunterschied Ägypten–Deutschland: 0 oder 1 Stunde',
        'bildalt': 'Terrasse eines Resorts in Hurghada am Roten Meer',
        'kurz': [
            'Ägypten liegt ganzjährig in einer Zone, die eine Stunde vor Mitteleuropa liegt – außer in zwei Fenstern im Jahr.',
            'In den Jahren ab 2023 gilt in Ägypten wieder Sommerzeit: vom letzten Freitag im April bis zum letzten Donnerstag im Oktober.',
            'Deutschland stellt am letzten Sonntag im März und am letzten Sonntag im Oktober um. Weil die Termine auseinanderfallen, gibt es Wochen ohne Unterschied.',
            '2027: 28. März bis 29. April und 28. bis 30. Oktober ist die Uhr in Hurghada und in Deutschland gleich.',
            'Abholzeiten, Flugzeiten und Termine gelten immer in der Ortszeit. Am Flughafen zählt die Zeit des Abflugorts.',
        ],
        'abschnitte': [
            ('Warum die Differenz schwankt', [
                'Ägypten hat seit 2023 wieder eine Sommerzeit. Sie beginnt am letzten Freitag im April und endet am letzten Donnerstag im Oktober. In dieser Zeit gilt UTC+3, sonst UTC+2.',
                'Deutschland stellt am letzten Sonntag im März auf Sommerzeit und am letzten Sonntag im Oktober zurück. In dieser Zeit gilt UTC+2, sonst UTC+1.',
                'Beide Länder wechseln also, aber an verschiedenen Tagen. Zwischen diesen Tagen entsteht ein Fenster, in dem die Uhren gleich gehen – und in dem Sie bei der Abholung aufpassen müssen, weil die gewohnte Stunde Versatz fehlt.',
            ], 'Sommerzeitregeln Ägypten und Deutschland nach timeanddate.de, Sommerzeit-Übersicht 2027; ägyptische Regel seit 2023.'),
            ('Die Fenster für 2027', [
                'Vom 1. Januar bis 27. März: Ägypten eine Stunde voraus.',
                'Vom 28. März bis 29. April: kein Unterschied. Deutschland ist bereits auf Sommerzeit, Ägypten noch nicht.',
                'Vom 30. April bis 27. Oktober: Ägypten eine Stunde voraus. Beide Länder haben Sommerzeit.',
                'Vom 28. bis 30. Oktober: kein Unterschied. Ägypten hat die Sommerzeit schon beendet, Deutschland noch nicht.',
                'Vom 31. Oktober bis 31. Dezember: Ägypten eine Stunde voraus.',
            ], 'Termine berechnet aus den Sommerzeitregeln beider Länder (letzter Freitag im April, letzter Donnerstag im Oktober, letzter Sonntag im März, letzter Sonntag im Oktober).'),
            ('Zwei Stunden Differenz gibt es nicht', [
                'In Reiseforen liest man oft „null, eine oder zwei Stunden“. Zwei Stunden wären nur möglich, wenn Ägypten Sommerzeit hätte und Deutschland nicht. Ägyptens Sommerzeit läuft aber vollständig innerhalb der deutschen Sommerzeit, deshalb bleibt es bei null oder einer Stunde.',
                'Wer aus Österreich oder der Schweiz reist, rechnet genauso: beide Länder stellen am selben Wochenende um wie Deutschland und liegen ebenfalls in UTC+1 beziehungsweise UTC+2.',
            ], 'Eigene Rechnung aus den beiden Sommerzeitfenstern; Zeitzonen nach IANA-Datenbank (Africa/Cairo, Europe/Berlin).'),
            ('Was das praktisch bedeutet', [
                'Die Abholung am Hotel steht immer in Ortszeit. Steht auf dem Zettel 8:00, kommt der Fahrer um 8:00 ägyptische Zeit – auch in den Fenstern ohne Unterschied.',
                'Der Rückflug steht in der Zeit des Abflugorts. Verlassen Sie sich nicht auf die Uhr im Hotel, sondern auf die Bordkarte und die Anzeige am Flughafen.',
                'Für Anrufe nach Hause: In den zwei Fenstern erreichen Sie niemanden zu früh, sonst ist es in Deutschland eine Stunde früher als bei Ihnen.',
                'Wer während der Reise mit dem Büro telefoniert, merkt den Unterschied meist nur an den Fenstern – dann verschiebt sich der gewohnte Termin um eine Stunde.',
            ], None),
        ],
        'faq': [
            ('Wie viel Zeitverschiebung hat Ägypten zu Deutschland?',
             'Meist eine Stunde: Ägypten ist voraus. Vom 28. März bis 29. April und vom 28. bis 30. Oktober 2027 gibt es keinen Unterschied, weil die Sommerzeit in beiden Ländern an verschiedenen Tagen beginnt und endet.'),
            ('Gibt es in Ägypten Sommerzeit?',
             'Ja, seit 2023 wieder. Sie beginnt am letzten Freitag im April und endet am letzten Donnerstag im Oktober.'),
            ('Wird die Uhr im Flugzeug auf ägyptische Zeit gestellt?',
             'Flugzeiten gelten in der Ortszeit des Abflug- und des Ankunftsortes. Bei der Landung in Hurghada gilt ägyptische Zeit, beim Abflug in Deutschland deutsche Zeit.'),
            ('Muss ich die Uhr im Hotel umstellen?',
             'Smartphones stellen sich automatisch um, wenn die Netzzeit stimmt. Mechanische Uhren und der Wecker am Nachttisch bleiben auf der alten Zeit – dort lohnt der Blick.'),
        ],
        'quellen': [
            'timeanddate.de, Sommerzeit-Umstellung 2027 (Sommerzeit.de/zeitzonen): https://www.timeanddate.de/sommerzeit/2027a',
            'IANA-Zeitzonendatenbank, Zonen Africa/Cairo und Europe/Berlin.',
        ],
    },
    {
        'datei': 'ratgeber/trinkgeld-aegypten.html',
        'titel': 'Trinkgeld in Ägypten: wann, wem und wie viel',
        'desc': 'Bakschisch ist in Ägypten üblich, aber keine Pflicht. Wer Trinkgeld erwartet, was im Restaurant gilt und wie Sie auf einer Tour damit umgehen, ohne jedes Mal zu rechnen.',
        'h1': 'Trinkgeld in Ägypten: wann, wem und wie viel',
        'bildalt': 'Terrasse eines Resorts in Hurghada am Roten Meer',
        'kurz': [
            'Trinkgeld heißt in Ägypten Bakschisch und ist Teil des Einkommens vieler Menschen, die im Tourismus arbeiten.',
            'Im Restaurant sind rund zehn Prozent üblich, wenn keine Bedienung im Preis steht. Prüfen Sie die Rechnung auf „service“.',
            'Im Hotel gibt es kein festes System: Zimmerreinigung, Gepäckträger und Rezeption freuen sich über kleine Beträge, die Sie am besten direkt geben.',
            'Auf einer Tour bekommen Fahrer und Reiseleiter getrennt ihr Trinkgeld. Für gute Arbeit ist das der Normalfall, nicht die Ausnahme.',
            'Niemand muss zahlen. Wenn eine Leistung nicht erbracht wurde, ist ein Trinkgeld auch nicht geschuldet.',
        ],
        'abschnitte': [
            ('Warum Bakschisch dazugehört', [
                'In Ägypten sind Löhne im Dienstleistungsbereich niedrig, und ein Teil des Einkommens kommt über Trinkgeld. Das gilt für Kellner, Zimmerreinigung, Fahrer und Reiseleiter genauso wie für den Mann, der Ihnen am WC ein Blatt Papier reicht.',
                'Für Sie heißt das: Trinkgeld ist kein Bonus für außergewöhnliche Leistung, sondern ein normaler Teil der Bezahlung. Es bleibt trotzdem freiwillig, und niemand sollte Sie unter Druck setzen.',
            ], 'Übliche Praxis, beschrieben unter anderem bei HolidayCheck (Trinkgeld im Urlaub, Stand Mai 2026) und aegypt.de (Trinkgeld in Ägypten).'),
            ('Im Restaurant', [
                'Steht auf der Rechnung „service“ oder „service charge“, ist die Bedienung bereits enthalten; dann können Sie aufrunden. Steht nichts davon da, sind rund zehn Prozent üblich.',
                'Kleine Lokale und Straßenstände rechnen nicht mit Prozenten. Dort rundet man auf, und ein Schein für den Tee ist mehr wert als die genaue Rechnung.',
                'Zahlen Sie möglichst passend oder mit kleinen Scheinen. Große Scheine zu wechseln ist oft schwierig, und „stimmt so“ funktioniert nur, wenn Sie es sagen können.',
            ], 'Orientierung nach HolidayCheck und aegypt.de; Prozentsätze sind Gewohnheit, keine Vorschrift.'),
            ('Im Hotel', [
                'Die Zimmerreinigung sehen Sie selten. Ein kleiner Betrag pro Tag, am Ende der Woche zusammengefasst oder täglich auf dem Bett, kommt an – bar, in Landeswährung.',
                'Dem Gepäckträger geben Sie beim Bringen der Koffer etwas, dem Fahrer des Hoteltransfers am Ende der Fahrt.',
                'An der Rezeption ist Trinkgeld nicht üblich. Wenn Ihnen jemand geholfen hat, ein Taxi zu rufen oder ein Problem zu lösen, ist ein kleiner Betrag trotzdem willkommen.',
            ], None),
            ('Auf der Tour', [
                'Bei einer geführten Tour sind es zwei Personen: der Fahrer und der Reiseleiter. Beide bekommen getrennt, und beide erwarten es am Ende des Tages.',
                'Rechnen Sie das Trinkgeld in Ihre Tagesplanung ein, statt am Ende zu suchen. Kleine Scheine in der Tasche sind praktischer als der Automat am Abend.',
                'Bei unseren Touren sagen wir vorher, dass Trinkgeld freiwillig ist und dass niemand Sie darauf anspricht. Wenn Sie zufrieden waren, ist es die einfachste Art, das zu zeigen.',
            ], None),
            ('Wie viel, ohne Zahlen zu raten', [
                'Beträge ändern sich mit dem Wechselkurs und mit der Inflation. Deshalb nennen wir hier keine Euro-Beträge, die morgen falsch sind, sondern Anteile: rund zehn Prozent im Restaurant, ein kleiner Schein für einzelne Handgriffe, ein Tagesbetrag für Reiseleitung und Fahrer bei einer Ganztagstour.',
                'Praktisch ist ein Vorrat kleiner Scheine. Wechseln Sie am ersten Tag etwas Geld und legen Sie den Rest als Trinkgeld-Reserve beiseite.',
            ], None),
        ],
        'faq': [
            ('Muss ich in Ägypten Trinkgeld geben?',
             'Nein, es ist freiwillig. Üblich ist es aber in vielen Situationen, weil ein Teil des Einkommens im Tourismus aus Trinkgeld besteht.'),
            ('Wie viel Trinkgeld im Restaurant?',
             'Rund zehn Prozent, wenn keine Bedienung in der Rechnung steht. Steht „service“ auf der Rechnung, reicht Aufrunden.'),
            ('Bekommt der Reiseleiter oder der Fahrer das Trinkgeld?',
             'Beide, getrennt. Auf einer Ganztagstour sind es zwei Personen, die unterschiedliche Arbeit machen.'),
            ('In welcher Währung gebe ich Trinkgeld?',
             'In ägyptischen Pfund, bar. Euro werden oft lieber genommen als gewechselt, aber für die Menschen vor Ort ist Landeswährung am nützlichsten.'),
        ],
        'quellen': [
            'HolidayCheck Magazin, „Trinkgeld im Urlaub“ (Stand Mai 2026): https://www.holidaycheck.de/magazin/ratgeber/wie-viel-trinkgeld-im-urlaub',
            'aegypt.de, „Trinkgeld in Ägypten“: https://aegypt.de/gut-vorbereitet/trinkgeld/',
        ],
    },
]


def baue(seite, vorlage):
    s = vorlage
    titel, desc, h1 = seite['titel'], seite['desc'], seite['h1']
    url = BASE + '/' + seite['datei']
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % desc, s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">',
               '<link rel="canonical" href="%s">' % url, s, count=1)
    s = re.sub(r'(<link rel="alternate" hreflang="de" href=")[^"]*(">)',
               r'\g<1>%s\g<2>' % url, s, count=1)
    # alle weiteren Sprachvarianten entfernen
    s = re.sub(r'\n<link rel="alternate" hreflang="(?!de|x-default)[^"]*"[^>]*>', '', s)
    s = re.sub(r'(<link rel="alternate" hreflang="x-default" href=")[^"]*(">)',
               r'\g<1>%s\g<2>' % url, s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">',
               '<meta property="og:title" content="%s">' % titel, s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">',
               '<meta property="og:description" content="%s">' % desc, s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">',
               '<meta property="og:url" content="%s">' % url, s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">',
               '<meta name="twitter:title" content="%s">' % titel, s, count=1)
    s = re.sub(r'<meta name="twitter:description" content="[^"]*">',
               '<meta name="twitter:description" content="%s">' % desc[:150], s, count=1)

    # JSON-LD neu
    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'Article', '@id': url + '#article', 'headline': titel,
             'description': desc, 'inLanguage': 'de',
             'mainEntityOfPage': {'@id': url},
             'dateModified': '2026-12-30',
             'datePublished': '2026-12-30',
             'image': BASE + '/images/homepage-gallery/resort-terrace.webp',
             'author': {'@type': 'Organization', 'name': 'Pyramiden Reisen EU'},
             'publisher': {'@type': 'Organization', 'name': 'Pyramiden Reisen EU'},
             'isPartOf': {'@id': BASE + '/#website'}},
            {'@type': 'WebPage', '@id': url, 'url': url, 'name': titel,
             'isPartOf': {'@id': BASE + '/#website'}, 'inLanguage': 'de'},
            {'@type': 'FAQPage', '@id': url + '#faq',
             'mainEntity': [{'@type': 'Question', 'name': f,
                             'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                            for f, a in seite['faq']]},
            {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb',
             'itemListElement': [
                 {'@type': 'ListItem', 'position': 1, 'name': 'Start', 'item': BASE + '/'},
                 {'@type': 'ListItem', 'position': 2, 'name': 'Ratgeber', 'item': BASE + '/ratgeber/'},
                 {'@type': 'ListItem', 'position': 3, 'name': h1.split(':')[0]}]},
        ],
    }
    ld_json = json.dumps(ld, ensure_ascii=False, indent=1)
    bloecke = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', s, re.S))
    # erster Block = Artikel/FAQ, zweiter = Organization; nur den ersten ersetzen
    erster = bloecke[0]
    s = s[:erster.start()] + '<script type="application/ld+json">\n' + ld_json + '\n</script>' + s[erster.end():]

    # Inhalt
    teile = []
    teile.append('<h1>%s</h1>\n' % h1)
    teile.append('<p class="article-meta">Ratgeber · Stand Dezember 2026 · Etwa %d Minuten Lesezeit</p>\n' % max(3, round(sum(len(a) for _, a, _ in seite['abschnitte']) / 900 + 2)))
    teile.append('<div class="card hero article-hero"><picture><source srcset="/images/homepage-gallery/resort-terrace-480.webp 480w, /images/homepage-gallery/resort-terrace.webp 675w" type="image/webp" sizes="(max-width: 700px) 340px, 480px"><img srcset="/images/homepage-gallery/resort-terrace-480.webp 480w, /images/homepage-gallery/resort-terrace.webp 675w" sizes="(max-width: 700px) 340px, 480px" src="/images/homepage-gallery/resort-terrace.webp" width="690" height="460" loading="eager" decoding="async" alt="%s"></picture></div>\n' % seite['bildalt'])
    teile.append('<div class="card">\n<div class="answer-box">\n<h2>Das Wichtigste in Kürze</h2>\n<ul>\n')
    teile += ['<li>%s</li>\n' % k for k in seite['kurz']]
    teile.append('</ul>\n</div>\n</div>\n')
    for ueberschrift, absaetze, quelle in seite['abschnitte']:
        teile.append('<div class="card">\n<h2>%s</h2>\n' % ueberschrift)
        teile += ['<p>%s</p>\n' % a for a in absaetze]
        if quelle:
            teile.append('<p class="article-source">%s</p>\n' % quelle)
        teile.append('</div>\n')
    teile.append('<div class="card faq">\n<h2 id="faq">Häufige Fragen</h2>\n')
    for f, a in seite['faq']:
        teile.append('<h3>%s</h3>\n<p>%s</p>\n' % (f, a))
    teile.append('</div>\n')
    teile.append('<div class="card">\n<h2>Quellen</h2>\n<ul>\n')
    teile += ['<li>%s</li>\n' % q for q in seite['quellen']]
    teile.append('</ul>\n<p class="article-source">Stand: 30. Dezember 2026. Alle Angaben ohne Gewähr; '
                 'Regeln und Preise können sich ändern.</p>\n</div>\n')
    inhalt = '\n'.join(teile)

    s = re.sub(r'(<li aria-current="page">)[^<]*(</li>)', r'\g<1>%s\g<2>' % h1.split(':')[0], s, count=1)
    m = re.search(r'(<h1>.*?</h1>\s*<p class="article-meta">.*?</p>)', s, re.S)
    if not m:
        raise SystemExit('Vorlagenmarke fuer den Inhalt nicht gefunden')
    start = m.start()
    ende = s.find('</main>')
    s = s[:start] + inhalt + '\n' + s[ende:]
    return s


def main():
    vorlage = open(VORLAGE, encoding='utf-8').read()
    for seite in SEITEN:
        html = baue(seite, vorlage)
        div = html.count('<div') - html.count('</div>')
        p = len(re.findall(r'<p[ >]', html)) - html.count('</p>')
        ld_ok = True
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                json.loads(m.group(1))
            except Exception as ex:
                ld_ok = False
                print('JSON-LD kaputt in', seite['datei'], ex)
        print('%-56s div %+d p %+d JSON-LD %s' % (seite['datei'], div, p, 'ok' if ld_ok else 'FEHLER'))
        if APPLY and div == 0 and p == 0 and ld_ok:
            open(seite['datei'], 'w', encoding='utf-8').write(html)
    print('%s | %d Seiten' % ('GESCHRIEBEN' if APPLY else 'TROCKENLAUF', len(SEITEN)))


if __name__ == '__main__':
    main()
