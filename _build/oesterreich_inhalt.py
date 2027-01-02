# -*- coding: utf-8 -*-
"""Inhalt der Österreich-Seiten.

Zwei Teile:
  NEUE_SEITEN  die neuen Seiten (Städte ohne eigenen Flughafen, eine Themenseite)
  VERTIEFUNG   Zusatzkarten und acht Fragen für die acht bestehenden Österreich-Seiten

Alle Zahlen stammen aus Quellen, die auf der Seite oder in einem Kommentar am
Dateikopf stehen. Was nicht belegt ist, steht nicht drin (siehe BERICHT.md).
"""

BASE = 'https://pyramidenreisen.eu/'

# ---------------------------------------------------------------- gemeinsame Bausteine

PRODUKTE = [
    {
        'h3': 'White Island',
        'text': ('Ein Speedboot bringt Sie zur Sandbank im Bereich Abu Mingar, dazu ein '
                 'Schnorchelstopp am Riff. Ab 25 € pro Person, Hotelabholung und '
                 'Schnorchelausrüstung inklusive. Die Sandbank liegt in den Gezeiten: '
                 'bei Hochwasser wird sie kleiner oder verschwindet ganz.'),
        'href': '/white-island-hurghada.html',
    },
    {
        'h3': 'Quad Hurghada',
        'text': ('Zwei Stunden durch die Wüste ab 25 € pro Person, oder die lange Safari '
                 'mit rund fünf Stunden, Beduinendorf und Sonnenuntergang ab 30 €. '
                 'Abholung am Hotel und Rücktransfer sind im Preis.'),
        'href': '/quad-ausflug.html',
    },
    {
        'h3': 'Quad Makadi Bay',
        'text': ('Die Vormittagstour ab Makadi Bay: zwei Stunden, ab 25 € pro Person, '
                 'bewusst ohne Beduinendorf. Abholung auch aus Hurghada, Sahl Hasheesh '
                 'und Soma Bay.'),
        'href': '/quad-ausflug-makadi-bay-vormittag-wueste.html',
    },
    {
        'h3': 'Reiten',
        'text': ('Zwei Stunden Reitzeit am Strand oder in der Wüste, ab 25 € pro Person, '
                 'mit Reitlehrer, Pferd, Ausrüstung und Transfer. Für Anfänger und Kinder; '
                 'ein Mindestalter und ein Gewichtslimit gibt es nicht, ein Helm wird gestellt.'),
        'href': '/pferde-reiten-hurghada.html',
    },
    {
        'h3': 'Hammam, Massage und Spa',
        'text': ('Vier Programme zwischen 25 € und 60 €, jedes rund zwei Stunden: '
                 'Ganzkörpermassage mit Sauna und Dampfbad, das Cleopatra-PLUS-Programm, '
                 'das VIP-Komplettpaket und eine Massage für Kinder bis zwölf Jahre. '
                 'Hotelabholung und Rücktransfer inklusive.'),
        'href': '/hammam-massage-und-spa/',
    },
]

TRANSFER = [
    ['Hurghada Stadt, Sakkala, El Kawther, Mamsha', '15 Minuten'],
    ['Sahl Hasheesh', '25 Minuten'],
    ['Makadi Bay', '30 Minuten'],
    ['El Gouna', '35 Minuten'],
    ['Soma Bay', '45 Minuten'],
    ['Safaga', '60 Minuten'],
]

# Antworten, die auf jeder Seite gleich lauten, weil sie für alle Touren gelten
A_VISUM = ('Ja. Sie bekommen es bei der Einreise an den Bankschaltern des Flughafens als '
           'Visa on arrival mit 30 Tagen Gültigkeit, oder vorab als E-Visum, das mindestens '
           'sieben Tage vor der Reise beantragt werden sollte. Die Gebühr legen die '
           'ägyptischen Behörden fest und ändert sie kurzfristig; zahlen Sie bar.')
A_ABHOLUNG = ('Ja. Bei allen fünf Touren sind Abholung am Hotel und Rücktransfer im Preis, '
              'auch in Makadi Bay, Sahl Hasheesh, Soma Bay und El Gouna. Sie nennen bei der '
              'Anfrage Hotel, Termin und Personenzahl und bekommen die Abholzeit schriftlich.')
A_BEZAHLUNG = ('Erst vor Ort, bei der Abholung, bar in Euro. Eine Anzahlung gibt es nicht. '
               'Stornieren können Sie mehr als 48 Stunden vor der Abholung kostenlos, '
               '48 bis 24 Stunden vorher zu 50 Prozent, unter 24 Stunden zum vollen Preis.')
A_PREISE = ('White Island ab 25 € pro Person, Quad zwei Stunden ab 25 €, die lange '
            'Quad-Safari ab 30 €, Quad Makadi ab 25 €, Reiten ab 25 €, ein Spa-Programm '
            'ab 25 €. Alle Preise in Euro pro Person, Zahlung erst vor Ort.')

TAGESABLAUF = [
    ('p', 'Alle Touren laufen gleich ab, nur die Abholzeit unterscheidet sich.'),
    ('ol', [
        'Sie fragen per WhatsApp oder über das Formular an und nennen Hotel, Termin und Personenzahl.',
        'Sie bekommen Abholzeit und Preis schriftlich, in der Regel innerhalb von zwei Stunden. '
        'Das Büro ist täglich von 6 bis 22 Uhr besetzt.',
        'Wir holen Sie am Hotel ab. Bezahlt wird bei der Abholung, bar in Euro.',
        'Nach der Tour bringt Sie derselbe Transfer zurück zum Hotel.',
    ]),
    ('p', 'Bootstage beginnen früh am Morgen. Quad-Touren laufen am Vormittag oder am '
          'Nachmittag, die Reittour am Morgen oder zum Sonnenuntergang. Für Hammam und '
          'Massage stimmen wir den Termin mit Ihnen ab.'),
    ('p', 'Am Ankunftstag buchen Sie nichts. Wer mit dem Nachtflug landet, legt die erste '
          'Tour auf den zweiten Tag.'),
]

WEITER_STANDARD = [
    ('/hurghada-aus-oesterreich.html', 'Gäste aus Österreich',
     'Visum, Ankunft und die Touren im Überblick'),
    ('/hurghada-ab-flughaefen.html', 'Alle Flughäfen',
     'Deutschland, Österreich, Schweiz'),
    ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
     'Die Zahlen für Jänner, Ferien und Koffer'),
]

QUELLE_FERIEN = ('Quelle: oesterreich.gv.at, Ferienkalender 2026/2027, abgerufen am '
                 '2. Jänner 2027.')
QUELLE_TRANSFER = ('Fahrzeiten: eigene Transfer-Seite, /flughafentransfer.html.')
QUELLE_VISUM = ('Quelle: österreichisches Außenministerium, Reiseinformation Ägypten, '
                'Stand 25. Dezember 2026; Details auf /ratgeber/visum-aegypten-2027.html.')

# ---------------------------------------------------------------- Ferientermine

FERIEN_TIROL = [
    ['Herbstferien 2026', '27.10. bis 31.10.2026'],
    ['Weihnachtsferien 2026/27', '24.12.2026 bis 06.01.2027'],
    ['Semesterferien 2027', '15.02. bis 20.02.2027'],
    ['Osterferien 2027', '20.03. bis 29.03.2027'],
    ['Pfingstferien 2027', '15.05. bis 17.05.2027'],
    ['Sommerferien 2027', '10.07. bis 12.09.2027'],
]
FERIEN_KAERNTEN = [
    ['Herbstferien 2026', '27.10. bis 31.10.2026'],
    ['Weihnachtsferien 2026/27', '24.12.2026 bis 06.01.2027'],
    ['Semesterferien 2027', '08.02. bis 13.02.2027'],
    ['Osterferien 2027', '20.03. bis 29.03.2027'],
    ['Pfingstferien 2027', '15.05. bis 17.05.2027'],
    ['Sommerferien 2027', '10.07. bis 12.09.2027'],
]
FERIEN_VORARLBERG = [
    ['Herbstferien 2026', '27.10. bis 31.10.2026'],
    ['Weihnachtsferien 2026/27', '24.12.2026 bis 06.01.2027'],
    ['Semesterferien 2027', '15.02. bis 20.02.2027'],
    ['Osterferien 2027', '20.03. bis 29.03.2027'],
    ['Pfingstferien 2027', '15.05. bis 17.05.2027'],
    ['Sommerferien 2027', '10.07. bis 12.09.2027'],
]
FERIEN_BURGENLAND = [
    ['Herbstferien 2026', '27.10. bis 31.10.2026'],
    ['Weihnachtsferien 2026/27', '24.12.2026 bis 06.01.2027'],
    ['Semesterferien 2027', '08.02. bis 13.02.2027'],
    ['Osterferien 2027', '20.03. bis 29.03.2027'],
    ['Pfingstferien 2027', '15.05. bis 17.05.2027'],
    ['Sommerferien 2027', '03.07. bis 05.09.2027'],
]
FERIEN_NIEDEROESTERREICH = [
    ['Herbstferien 2026', '27.10. bis 31.10.2026'],
    ['Weihnachtsferien 2026/27', '24.12.2026 bis 06.01.2027'],
    ['Semesterferien 2027', '01.02. bis 06.02.2027'],
    ['Osterferien 2027', '20.03. bis 29.03.2027'],
    ['Pfingstferien 2027', '15.05. bis 17.05.2027'],
    ['Sommerferien 2027', '03.07. bis 05.09.2027'],
]
FERIEN_ALLE = [
    ['Herbstferien 2026', '27.10. bis 31.10.2026, alle Bundesländer'],
    ['Weihnachtsferien 2026/27', '24.12.2026 bis 06.01.2027, alle Bundesländer'],
    ['Semesterferien 2027', '01.02. bis 06.02.2027 Niederösterreich und Wien'],
    ['Semesterferien 2027', '08.02. bis 13.02.2027 Burgenland und Kärnten'],
    ['Semesterferien 2027', '15.02. bis 20.02.2027 Oberösterreich, Salzburg, Steiermark, Tirol, Vorarlberg'],
    ['Osterferien 2027', '20.03. bis 29.03.2027, alle Bundesländer'],
    ['Pfingstferien 2027', '15.05. bis 17.05.2027, alle Bundesländer'],
    ['Sommerferien 2027', '03.07. bis 05.09.2027 Burgenland, Niederösterreich, Wien'],
    ['Sommerferien 2027', '10.07. bis 12.09.2027 Kärnten, Oberösterreich, Salzburg, Steiermark, Tirol, Vorarlberg'],
]

# ---------------------------------------------------------------- neue Seiten

NEUE_SEITEN = [
    # ------------------------------------------------------------ Innsbruck
    {
        'slug': 'hurghada-ab-innsbruck',
        'title': 'Hurghada ab Innsbruck: Anreise über München und Wien',
        'description': ('Ab Innsbruck gibt es keine Hurghada-Verbindung, die sich belegen lässt. '
                        'Die Wege über München und Wien, Tiroler Ferientermine und die fünf Touren '
                        'in Hurghada.'),
        'h1': 'Hurghada ab Innsbruck: die Anreise über München und Wien',
        'meta': 'Stadtseite · Stand 2. Jänner 2027 · Lesezeit etwa 5 Minuten',
        'krumen': [('Anreise aus Deutschland, Österreich und der Schweiz', '/hurghada-ab-flughaefen.html'),
                   ('Hurghada ab Innsbruck', None)],
        'intro': [
            ('Innsbruck hat einen Flughafen, aber keine Hurghada-Verbindung, die wir für diese '
             'Seite belegen können. Wer von Tirol ans Rote Meer will, fliegt ab München oder ab '
             'Wien und fährt mit dem Zug zum Abflughafen.'),
            ('Diese Seite nennt die beiden Wege, die Ferientermine in Tirol, den Ablauf in '
             'Hurghada und die fünf Touren, die in eine Woche passen. Flugtage und Preise prüfen '
             'Sie bei der Airline: sie ändern sich mit jedem Winterflugplan.'),
        ],
        'karten': [
            {'h2': 'Die zwei Abflughäfen für Tirol',
             'blocks': [
                 ('p', 'Von Innsbruck aus sind zwei Flughäfen sinnvoll: München hinter dem '
                       'Brenner und Wien hinter Salzburg. Ab beiden gibt es im Winter '
                       'Hurghada-Verbindungen; was dort im Flugplan steht, steht auf den beiden '
                       'Seiten.'),
                 ('table', ['Flughafen', 'Weg ab Innsbruck', 'Seite'], [
                     ['München (MUC)', 'Zug über Rosenheim; mit dem Auto dieselbe Richtung',
                      '<a href="/hurghada-ab-muenchen.html">Hurghada ab München</a>'],
                     ['Wien (VIE)', 'Railjet über Salzburg nach Wien Hauptbahnhof, von dort '
                      '15 Minuten zum Flughafen',
                      '<a href="/hurghada-ab-wien.html">Hurghada ab Wien</a>'],
                 ]),
                 ('p', 'Ob ab Innsbruck selbst etwas geht, fragen Sie beim Flughafen Innsbruck '
                       'nach: der Winterflugplan wechselt jedes Jahr, und eine Verbindung, die '
                       'wir nicht in einem Flugplan gelesen haben, schreiben wir nicht auf.'),
             ]},
            {'h2': 'Mit dem Zug nach München',
             'blocks': [
                 ('p', 'Die Bahnstrecke von Innsbruck nach München führt über Rosenheim. Vom '
                       'Münchner Hauptbahnhof geht es mit der S-Bahn weiter zum Flughafen.'),
                 ('p', 'Wer am frühen Morgen ab München fliegt, fährt am Vorabend oder nimmt '
                       'eine Nacht in Flughafennähe dazu. Von Innsbruck bis zum Abfluggate ist '
                       'es ein halber Reisetag, mit dem Auto nicht viel weniger.'),
             ]},
            {'h2': 'Mit dem Zug nach Wien',
             'blocks': [
                 ('p', 'Der Railjet fährt von Innsbruck über Salzburg nach Wien Hauptbahnhof. '
                       'Vom Hauptbahnhof sind es 15 Minuten mit dem Railjet zum Flughafen Wien, '
                       'mit der Schnellbahn S7 ab Wien Mitte 25 Minuten.'),
                 ('p', 'Wien ist für Tiroler der Weg mit dem längeren Zubringer, dafür mit dem '
                       'Linienflug: Austrian Airlines fliegt die Strecke im regulären Programm, '
                       'dazu kommen Air Cairo und Corendon, saisonal Nile Air.'),
                 ('small', 'Quelle: viennaairport.com, S-Bahn und Bahn, abgerufen am 30. Dezember '
                           '2026; Zielliste Hurghada mit Einzelnachweisen je Strecke, Fassung '
                           '21. Dezember 2026.'),
             ]},
            {'h2': 'Ferien in Tirol 2027',
             'blocks': [
                 ('p', 'Tirol hat seine Semesterferien vom 15. bis 20. Februar 2027 und die '
                       'Sommerferien vom 10. Juli bis 12. September 2027. Wien, Niederösterreich '
                       'und das Burgenland beginnen zwei Wochen früher, am 3. Juli.'),
                 ('table', ['Ferien', 'Zeitraum'], FERIEN_TIROL),
                 ('p', 'Wer nicht an Ferien gebunden ist, hat Ende Juni und in der zweiten '
                       'Septemberwoche die freie Wahl. Verbindlich ist der Ferienkalender der '
                       'Schule.'),
                 ('small', QUELLE_FERIEN),
             ]},
            {'h2': 'Die fünf Touren, die zu einer Woche passen',
             'blocks': [
                 ('p', 'Alle fünf Touren starten in Hurghada, mit Abholung am Hotel und Zahlung '
                       'erst am Tag der Tour. Die Preise stehen in Euro, eine Anzahlung gibt es '
                       'nicht.'),
                 ('produkte', None),
                 ('p', 'Für eine Woche ab Hurghada passt diese Reihenfolge: Ankunftstag nichts '
                       'buchen, erster voller Tag ein Bootstag, zweiter Tag Quad, dritter Tag '
                       'frei oder Reiten, vierter Tag Hammam oder Massage.'),
             ]},
            {'h2': 'Ankunft in Hurghada',
             'blocks': [
                 ('p', 'Das Visum bekommen österreichische Staatsangehörige bei der Einreise an '
                       'den Bankschaltern des Flughafens, als Visa on arrival mit 30 Tagen '
                       'Gültigkeit, oder vorab als E-Visum. Der Reisepass muss bei der Einreise '
                       'noch mindestens sechs Monate gültig sein.'),
                 ('p', 'Vom Flughafen Hurghada zum Hotel:'),
                 ('table', ['Hotelgebiet', 'Fahrzeit ab Flughafen Hurghada'], TRANSFER),
                 ('p', 'Fahrzeiten und Preise stehen auf der Transfer-Seite: '
                       '<a href="/flughafentransfer.html">Flughafentransfer ab Hurghada</a>.'),
                 ('small', QUELLE_TRANSFER),
             ]},
        ],
        'faq': [
            ('Gibt es einen Direktflug ab Innsbruck nach Hurghada?',
             'Eine Verbindung ab Innsbruck können wir nicht belegen. Für Tirol stehen auf '
             'unseren Seiten München und Wien; prüfen Sie Ihren Termin im Winterflugplan des '
             'Flughafens Innsbruck oder bei der Airline.'),
            ('Wie komme ich von Innsbruck zum Flughafen München?',
             'Mit dem Zug über Rosenheim nach München, vom Hauptbahnhof mit der S-Bahn zum '
             'Flughafen. Mit dem Auto führt die Strecke über Rosenheim und München.'),
            ('Wie komme ich von Innsbruck zum Flughafen Wien?',
             'Mit dem Railjet über Salzburg zum Hauptbahnhof Wien, von dort in 15 Minuten mit '
             'dem Railjet zum Flughafen oder in 25 Minuten mit der S7 ab Wien Mitte.'),
            ('Wann sind 2027 in Tirol die Semesterferien?',
             'Vom 15. bis 20. Februar 2027. Wien und Niederösterreich haben sie vom 1. bis '
             '6. Februar, Burgenland und Kärnten vom 8. bis 13. Februar.'),
            ('Wann sind 2027 in Tirol die Sommerferien?',
             'Vom 10. Juli bis 12. September 2027. Wien, Niederösterreich und das Burgenland '
             'beginnen am 3. Juli und enden am 5. September.'),
            ('Brauchen österreichische Staatsangehörige ein Visum für Ägypten?', A_VISUM),
            ('Werden wir in Hurghada am Hotel abgeholt?', A_ABHOLUNG),
            ('Wann wird bezahlt?', A_BEZAHLUNG),
        ],
        'weiter': WEITER_STANDARD,
        'quellen': [
            'Ferien: oesterreich.gv.at, Ferienkalender 2026/2027, abgerufen 2.1.2027.',
            'Zubringer Wien: viennaairport.com, S-Bahn und Bahn, abgerufen 30.12.2026.',
            'Flug und Visum: siehe /hurghada-ab-wien.html und /hurghada-aus-oesterreich.html.',
            'Transferzeiten: eigene Seite flughafentransfer.html.',
        ],
    },
]

# ------------------------------------------------------------ Klagenfurt
NEUE_SEITEN += [
    {
        'slug': 'hurghada-ab-klagenfurt',
        'title': 'Hurghada ab Klagenfurt: Anreise über Wien, Graz und Salzburg',
        'description': ('Ab Klagenfurt gibt es keine Hurghada-Verbindung, die sich belegen lässt. '
                        'Die Wege über Wien, Graz und Salzburg, Kärntner Ferientermine und die '
                        'fünf Touren in Hurghada.'),
        'h1': 'Hurghada ab Klagenfurt: die Anreise über Wien, Graz und Salzburg',
        'meta': 'Stadtseite · Stand 2. Jänner 2027 · Lesezeit etwa 5 Minuten',
        'krumen': [('Anreise aus Deutschland, Österreich und der Schweiz', '/hurghada-ab-flughaefen.html'),
                   ('Hurghada ab Klagenfurt', None)],
        'intro': [
            ('Kärnten hat einen Flughafen, aber keine Hurghada-Verbindung, die wir für diese '
             'Seite belegen können. Drei Flughäfen sind von Klagenfurt aus sinnvoll: Wien, Graz '
             'und Salzburg. Alle drei haben im Winter Hurghada-Flüge, und alle drei erreichen '
             'Sie mit dem Zug.'),
            ('Die Seite nennt die drei Wege mit ihren Flugtagen, die Ferientermine in Kärnten, '
             'den Ablauf in Hurghada und die fünf Touren. Prüfen Sie Ihren Termin bei der '
             'Airline: Flugtage ändern sich mit jedem Winterflugplan.'),
        ],
        'karten': [
            {'h2': 'Die drei Abflughäfen für Kärnten',
             'blocks': [
                 ('p', 'Der nächste Weg führt über Graz, der häufigste über Wien. Was in den '
                       'Flugplänen der drei Flughäfen für Hurghada eingetragen ist, steht auf '
                       'den drei Seiten:'),
                 ('table', ['Flughafen', 'Weg ab Klagenfurt', 'Was dort fliegt'], [
                     ['Graz (GRZ)', 'mit dem Zug nach Graz',
                      'Corendon mittwochs 14:00 Uhr, Nile Air freitags nur vom 19. bis 26. März 2027, '
                      'Eurowings ganzjährig: <a href="/hurghada-ab-graz.html">Hurghada ab Graz</a>'],
                     ['Wien (VIE)', 'mit dem Railjet über die Südbahn nach Wien',
                      'Austrian Airlines als Linienflug, Air Cairo, Corendon, saisonal Nile Air: '
                      '<a href="/hurghada-ab-wien.html">Hurghada ab Wien</a>'],
                     ['Salzburg (SZG)', 'mit dem Zug über Salzburg',
                      'Eurowings donnerstags, samstags und sonntags, ganzjährig: '
                      '<a href="/hurghada-ab-salzburg.html">Hurghada ab Salzburg</a>'],
                 ]),
                 ('p', 'Graz ist der kürzeste Zubringer, hat aber die wenigsten Flugtage: '
                       'Corendon fliegt mittwochs in zwei Fenstern, vom 4. November bis 6. Januar '
                       'und vom 10. Februar bis 24. März, dazwischen liegt der Kernwinter ohne '
                       'Mittwochsflug. Wer im Jänner fliegen will, nimmt Wien oder Salzburg.'),
             ]},
            {'h2': 'Anreise zum Flughafen',
             'blocks': [
                 ('p', 'Alle drei Flughäfen liegen an der Bahn. Nach Wien fährt der Railjet über '
                       'die Südbahn, nach Salzburg geht es über die Tauernbahn, nach Graz mit dem '
                       'Zug in Richtung Norden. Für den Flughafen Wien kommt die letzte Etappe '
                       'dazu: vom Hauptbahnhof 15 Minuten mit dem Railjet oder 25 Minuten mit der '
                       'S7 ab Wien Mitte.'),
                 ('p', 'Mit dem Auto ist Graz der kürzeste Weg und Wien der längste. Für einen '
                       'frühen Abflug lohnt sich in allen drei Fällen die Nacht davor in '
                       'Flughafennähe.'),
                 ('small', 'Quelle: viennaairport.com, S-Bahn und Bahn, abgerufen am 30. Dezember '
                           '2026; Flugpläne Graz und Salzburg, abgerufen am 30. Dezember 2026 '
                           '(siehe die Seiten der beiden Flughäfen).'),
             ]},
            {'h2': 'Ferien in Kärnten 2027',
             'blocks': [
                 ('p', 'Kärnten hat seine Semesterferien vom 8. bis 13. Februar 2027, zusammen '
                       'mit dem Burgenland. Die Sommerferien laufen vom 10. Juli bis '
                       '12. September 2027.'),
                 ('table', ['Ferien', 'Zeitraum'], FERIEN_KAERNTEN),
                 ('p', 'Kärnten liegt damit in der mittleren der drei Semesterferien-Wochen: '
                       'Wien und Niederösterreich beginnen am 1. Februar, Tirol, Salzburg, '
                       'Oberösterreich, die Steiermark und Vorarlberg am 15. Februar.'),
                 ('small', QUELLE_FERIEN),
             ]},
            {'h2': 'Die fünf Touren, die zu einer Woche passen',
             'blocks': [
                 ('p', 'Alle fünf Touren starten in Hurghada, mit Abholung am Hotel und Zahlung '
                       'erst am Tag der Tour. Die Preise stehen in Euro, eine Anzahlung gibt es '
                       'nicht.'),
                 ('produkte', None),
                 ('p', 'Vom Mittwochsflug ab Graz aus passt der Bootstag auf den Donnerstag und '
                       'die Quad-Tour auf den Freitag. Wer über Wien fliegt, ist in der Wahl der '
                       'Wochentage frei.'),
             ]},
            {'h2': 'Ankunft in Hurghada',
             'blocks': [
                 ('p', 'Das Visum bekommen österreichische Staatsangehörige bei der Einreise an '
                       'den Bankschaltern des Flughafens, als Visa on arrival mit 30 Tagen '
                       'Gültigkeit, oder vorab als E-Visum. Der Reisepass muss bei der Einreise '
                       'noch mindestens sechs Monate gültig sein.'),
                 ('table', ['Hotelgebiet', 'Fahrzeit ab Flughafen Hurghada'], TRANSFER),
                 ('p', 'Fahrzeiten und Preise: '
                       '<a href="/flughafentransfer.html">Flughafentransfer ab Hurghada</a>.'),
                 ('small', QUELLE_TRANSFER),
             ]},
        ],
        'faq': [
            ('Gibt es einen Direktflug ab Klagenfurt nach Hurghada?',
             'Eine Verbindung ab Klagenfurt können wir nicht belegen. Auf unseren Seiten stehen '
             'Wien, Graz und Salzburg; prüfen Sie Ihren Termin im Winterflugplan des Flughafens '
             'Klagenfurt oder bei der Airline.'),
            ('Welcher Flughafen ist von Klagenfurt am nächsten?',
             'Graz. Graz hat aber die wenigsten Flugtage nach Hurghada: Corendon mittwochs, mit '
             'einer Lücke im Kernwinter, und Nile Air nur in der Woche vom 19. bis 26. März 2027.'),
            ('Wie komme ich von Klagenfurt zum Flughafen Wien?',
             'Mit dem Railjet über die Südbahn zum Hauptbahnhof Wien, von dort in 15 Minuten mit '
             'dem Railjet zum Flughafen oder in 25 Minuten mit der S7 ab Wien Mitte.'),
            ('Wann sind 2027 in Kärnten die Semesterferien?',
             'Vom 8. bis 13. Februar 2027, zusammen mit dem Burgenland.'),
            ('Wann sind 2027 in Kärnten die Sommerferien?',
             'Vom 10. Juli bis 12. September 2027.'),
            ('Brauchen österreichische Staatsangehörige ein Visum für Ägypten?', A_VISUM),
            ('Werden wir in Hurghada am Hotel abgeholt?', A_ABHOLUNG),
            ('Wann wird bezahlt?', A_BEZAHLUNG),
        ],
        'weiter': WEITER_STANDARD,
        'quellen': [
            'Ferien: oesterreich.gv.at, Ferienkalender 2026/2027, abgerufen 2.1.2027.',
            'Flugtage Graz und Salzburg: Flugpläne der Flughäfen, abgerufen 30.12.2026.',
            'Flugtage Wien: viennaairport.com und Zielliste Hurghada, Fassung 21.12.2026.',
            'Transferzeiten: eigene Seite flughafentransfer.html.',
        ],
    },
    # ------------------------------------------------------------ Bregenz
    {
        'slug': 'hurghada-ab-bregenz',
        'title': 'Hurghada ab Bregenz: Anreise über Zürich und München',
        'description': ('Bregenz hat keinen Flughafen. Die Wege über Zürich und München, '
                        'Vorarlberger Ferientermine und die fünf Touren in Hurghada.'),
        'h1': 'Hurghada ab Bregenz: die Anreise über Zürich und München',
        'meta': 'Stadtseite · Stand 2. Jänner 2027 · Lesezeit etwa 5 Minuten',
        'krumen': [('Anreise aus Deutschland, Österreich und der Schweiz', '/hurghada-ab-flughaefen.html'),
                   ('Hurghada ab Bregenz', None)],
        'intro': [
            ('Bregenz hat keinen Flughafen. Für Vorarlberg führen zwei Wege ans Rote Meer: über '
             'Zürich und über München. Beide Flughäfen sind mit dem Zug erreichbar, beide haben '
             'im Winter Hurghada-Verbindungen.'),
            ('Die Seite nennt die beiden Wege, die Ferientermine in Vorarlberg, den Ablauf in '
             'Hurghada und die fünf Touren, die in eine Woche passen.'),
        ],
        'karten': [
            {'h2': 'Die zwei Abflughäfen für Vorarlberg',
             'blocks': [
                 ('p', 'Zürich liegt hinter dem Rheintal, München hinter Lindau. Was ab beiden '
                       'Flughäfen nach Hurghada fliegt, steht auf den beiden Seiten:'),
                 ('table', ['Flughafen', 'Weg ab Bregenz', 'Seite'], [
                     ['Zürich (ZRH)', 'mit dem Zug über St. Margrethen',
                      '<a href="/hurghada-ab-zuerich.html">Hurghada ab Zürich</a>'],
                     ['München (MUC)', 'mit dem Zug über Lindau',
                      '<a href="/hurghada-ab-muenchen.html">Hurghada ab München</a>'],
                 ]),
                 ('p', 'Beide Wege führen über eine Grenze. Für die Reise heißt das: Reisepass '
                       'oder Personalausweis griffbereit, und beim Umsteigen genug Zeit '
                       'einplanen.'),
             ]},
            {'h2': 'Anreise zum Flughafen',
             'blocks': [
                 ('p', 'Der Bahnhof Bregenz liegt an der Strecke entlang des Bodensees. Nach '
                       'Zürich geht es über St. Margrethen, nach München über Lindau. In Zürich '
                       'fährt der Zug bis ins Flughafengebäude, in München geht es vom '
                       'Hauptbahnhof mit der S-Bahn weiter.'),
                 ('p', 'Wer mit dem Auto fährt, ist in beiden Fällen auf der Rheintalautobahn '
                       'unterwegs. Für einen frühen Abflug lohnt sich die Nacht davor in '
                       'Flughafennähe.'),
             ]},
            {'h2': 'Ferien in Vorarlberg 2027',
             'blocks': [
                 ('p', 'Vorarlberg hat seine Semesterferien vom 15. bis 20. Februar 2027, '
                       'zusammen mit Oberösterreich, Salzburg, der Steiermark und Tirol. Die '
                       'Sommerferien laufen vom 10. Juli bis 12. September 2027.'),
                 ('table', ['Ferien', 'Zeitraum'], FERIEN_VORARLBERG),
                 ('p', 'Die letzte Februarwoche ist damit die Woche, in der die meisten '
                       'österreichischen Bundesländer gleichzeitig Ferien haben. Wien, '
                       'Niederösterreich und das Burgenland haben ihre Sommerferien schon ab '
                       '3. Juli.'),
                 ('small', QUELLE_FERIEN),
             ]},
            {'h2': 'Die fünf Touren, die zu einer Woche passen',
             'blocks': [
                 ('p', 'Alle fünf Touren starten in Hurghada, mit Abholung am Hotel und Zahlung '
                       'erst am Tag der Tour. Die Preise stehen in Euro, eine Anzahlung gibt es '
                       'nicht.'),
                 ('produkte', None),
                 ('p', 'Wer über Zürich fliegt, zahlt den Flug in Franken und die Touren in Euro: '
                       'bezahlt wird erst vor Ort, die Umrechnung machen Sie selbst.'),
             ]},
            {'h2': 'Ankunft in Hurghada',
             'blocks': [
                 ('p', 'Das Visum bekommen österreichische Staatsangehörige bei der Einreise an '
                       'den Bankschaltern des Flughafens, als Visa on arrival mit 30 Tagen '
                       'Gültigkeit, oder vorab als E-Visum. Der Reisepass muss bei der Einreise '
                       'noch mindestens sechs Monate gültig sein.'),
                 ('table', ['Hotelgebiet', 'Fahrzeit ab Flughafen Hurghada'], TRANSFER),
                 ('p', 'Fahrzeiten und Preise: '
                       '<a href="/flughafentransfer.html">Flughafentransfer ab Hurghada</a>.'),
                 ('small', QUELLE_TRANSFER),
             ]},
        ],
        'faq': [
            ('Gibt es einen Flughafen in Bregenz?',
             'Nein. Die nächsten Flughäfen mit Hurghada-Verbindungen sind Zürich und München.'),
            ('Wie komme ich von Bregenz zum Flughafen Zürich?',
             'Mit dem Zug über St. Margrethen. Der Zug hält in Zürich direkt unter dem '
             'Flughafengebäude.'),
            ('Wie komme ich von Bregenz zum Flughafen München?',
             'Mit dem Zug über Lindau nach München, vom Hauptbahnhof mit der S-Bahn zum '
             'Flughafen.'),
            ('Wann sind 2027 in Vorarlberg die Semesterferien?',
             'Vom 15. bis 20. Februar 2027, zusammen mit Oberösterreich, Salzburg, der Steiermark '
             'und Tirol.'),
            ('Wann sind 2027 in Vorarlberg die Sommerferien?',
             'Vom 10. Juli bis 12. September 2027.'),
            ('Brauchen österreichische Staatsangehörige ein Visum für Ägypten?', A_VISUM),
            ('Werden wir in Hurghada am Hotel abgeholt?', A_ABHOLUNG),
            ('In welcher Währung wird bezahlt?',
             'Die Touren kosten Euro, bezahlt wird bar vor Ort in Euro. Eine Anzahlung gibt es '
             'nicht.'),
        ],
        'weiter': WEITER_STANDARD,
        'quellen': [
            'Ferien: oesterreich.gv.at, Ferienkalender 2026/2027, abgerufen 2.1.2027.',
            'Flughäfen: Seiten /hurghada-ab-zuerich.html und /hurghada-ab-muenchen.html.',
            'Transferzeiten: eigene Seite flughafentransfer.html.',
        ],
    },
]

# ------------------------------------------------------------ Eisenstadt und St. Pölten
NEUE_SEITEN += [
    {
        'slug': 'hurghada-ab-eisenstadt',
        'title': 'Hurghada ab Eisenstadt: über den Flughafen Wien ans Rote Meer',
        'description': ('Eisenstadt hat keinen Flughafen. Der Weg über Wien, die Ferientermine im '
                        'Burgenland und die fünf Touren in Hurghada.'),
        'h1': 'Hurghada ab Eisenstadt: über Wien ans Rote Meer',
        'meta': 'Stadtseite · Stand 2. Jänner 2027 · Lesezeit etwa 4 Minuten',
        'krumen': [('Anreise aus Deutschland, Österreich und der Schweiz', '/hurghada-ab-flughaefen.html'),
                   ('Hurghada ab Eisenstadt', None)],
        'intro': [
            ('Eisenstadt hat keinen Flughafen. Der nächste ist Wien, und Wien ist für Gäste aus '
             'dem Burgenland auch der richtige: Austrian Airlines fliegt die Strecke nach '
             'Hurghada im regulären Programm, dazu kommen Air Cairo und Corendon, saisonal '
             'Nile Air.'),
            ('Die Seite nennt den Weg zum Flughafen, die Ferientermine im Burgenland, den Ablauf '
             'in Hurghada und die fünf Touren.'),
        ],
        'karten': [
            {'h2': 'Der Weg über Wien',
             'blocks': [
                 ('p', 'Von Eisenstadt geht es mit dem Zug oder mit dem Auto nach Wien und von '
                       'dort zum Flughafen. Mit der Bahn: bis Wien Hauptbahnhof, dann 15 Minuten '
                       'mit dem Railjet zum Flughafen oder 25 Minuten mit der S7 ab Wien Mitte.'),
                 ('p', 'Was ab Wien nach Hurghada fliegt, steht auf der Seite '
                       '<a href="/hurghada-ab-wien.html">Hurghada ab Wien</a>: Austrian Airlines '
                       'als Linienflug, Air Cairo, Corendon und saisonal Nile Air.'),
                 ('small', 'Quelle: viennaairport.com, S-Bahn und Bahn, abgerufen am 30. Dezember '
                           '2026; Zielliste Hurghada, Fassung 21. Dezember 2026.'),
             ]},
            {'h2': 'Ferien im Burgenland 2027',
             'blocks': [
                 ('p', 'Das Burgenland hat seine Semesterferien vom 8. bis 13. Februar 2027 und '
                       'die Sommerferien vom 3. Juli bis 5. September 2027. Bei den Sommerferien '
                       'gehört es mit Wien und Niederösterreich zur ersten Gruppe, die zwei Wochen '
                       'früher beginnt als der Westen.'),
                 ('table', ['Ferien', 'Zeitraum'], FERIEN_BURGENLAND),
                 ('small', QUELLE_FERIEN),
             ]},
            {'h2': 'Die fünf Touren, die zu einer Woche passen',
             'blocks': [
                 ('p', 'Alle fünf Touren starten in Hurghada, mit Abholung am Hotel und Zahlung '
                       'erst am Tag der Tour. Die Preise stehen in Euro, eine Anzahlung gibt es '
                       'nicht.'),
                 ('produkte', None),
                 ('p', 'Wer in der ersten Juli-Hälfte fliegt, ist vor den österreichischen '
                       'Sommerferien im Westen da: das Burgenland beginnt am 3. Juli, Tirol und '
                       'Vorarlberg erst am 10. Juli.'),
             ]},
            {'h2': 'Ankunft in Hurghada',
             'blocks': [
                 ('p', 'Das Visum bekommen österreichische Staatsangehörige bei der Einreise an '
                       'den Bankschaltern des Flughafens, als Visa on arrival mit 30 Tagen '
                       'Gültigkeit, oder vorab als E-Visum. Der Reisepass muss bei der Einreise '
                       'noch mindestens sechs Monate gültig sein.'),
                 ('table', ['Hotelgebiet', 'Fahrzeit ab Flughafen Hurghada'], TRANSFER),
                 ('p', 'Fahrzeiten und Preise: '
                       '<a href="/flughafentransfer.html">Flughafentransfer ab Hurghada</a>.'),
                 ('small', QUELLE_TRANSFER),
             ]},
        ],
        'faq': [
            ('Wie komme ich von Eisenstadt zum Flughafen Wien?',
             'Mit dem Zug nach Wien Hauptbahnhof und von dort in 15 Minuten mit dem Railjet zum '
             'Flughafen, oder in 25 Minuten mit der S7 ab Wien Mitte. Mit dem Auto geht es direkt '
             'zum Flughafen.'),
            ('Gibt es einen Direktflug ab Eisenstadt?',
             'Nein, Eisenstadt hat keinen Flughafen. Alle Flüge gehen über Wien.'),
            ('Wann sind 2027 im Burgenland die Semesterferien?',
             'Vom 8. bis 13. Februar 2027, zusammen mit Kärnten.'),
            ('Wann sind 2027 im Burgenland die Sommerferien?',
             'Vom 3. Juli bis 5. September 2027, zusammen mit Wien und Niederösterreich.'),
            ('Welche Airline fliegt ab Wien nach Hurghada?',
             'Austrian Airlines als Linienflug, dazu Air Cairo und Corendon, saisonal Nile Air.'),
            ('Brauchen österreichische Staatsangehörige ein Visum für Ägypten?', A_VISUM),
            ('Werden wir in Hurghada am Hotel abgeholt?', A_ABHOLUNG),
            ('Wann wird bezahlt?', A_BEZAHLUNG),
        ],
        'weiter': WEITER_STANDARD,
        'quellen': [
            'Ferien: oesterreich.gv.at, Ferienkalender 2026/2027, abgerufen 2.1.2027.',
            'Flug: /hurghada-ab-wien.html, Quellen dort (viennaairport.com, Zielliste Hurghada).',
            'Transferzeiten: eigene Seite flughafentransfer.html.',
        ],
    },
    {
        'slug': 'hurghada-ab-st-poelten',
        'title': 'Hurghada ab St. Pölten: mit dem Zug zum Flughafen Wien',
        'description': ('St. Pölten liegt an der Westbahn. Der Weg über Wien, die '
                        'niederösterreichischen Ferientermine und die fünf Touren in Hurghada.'),
        'h1': 'Hurghada ab St. Pölten: mit dem Zug zum Flughafen Wien',
        'meta': 'Stadtseite · Stand 2. Jänner 2027 · Lesezeit etwa 4 Minuten',
        'krumen': [('Anreise aus Deutschland, Österreich und der Schweiz', '/hurghada-ab-flughaefen.html'),
                   ('Hurghada ab St. Pölten', None)],
        'intro': [
            ('St. Pölten hat keinen Flughafen, aber den kürzesten Weg zum Flughafen Wien: die '
             'Stadt liegt an der Westbahn, und von Wien Hauptbahnhof sind es 15 Minuten mit dem '
             'Railjet zum Flughafen.'),
            ('Die Seite nennt den Weg, die Ferientermine in Niederösterreich, den Ablauf in '
             'Hurghada und die fünf Touren.'),
        ],
        'karten': [
            {'h2': 'Der Weg über Wien',
             'blocks': [
                 ('p', 'Von St. Pölten fahren Züge der Westbahn und der ÖBB nach Wien '
                       'Hauptbahnhof. Von dort geht es mit dem Railjet in 15 Minuten zum Flughafen '
                       'oder mit der S7 ab Wien Mitte in 25 Minuten.'),
                 ('p', 'Was ab Wien nach Hurghada fliegt, steht auf der Seite '
                       '<a href="/hurghada-ab-wien.html">Hurghada ab Wien</a>: Austrian Airlines '
                       'als Linienflug, Air Cairo, Corendon und saisonal Nile Air.'),
                 ('small', 'Quelle: viennaairport.com, S-Bahn und Bahn, abgerufen am 30. Dezember '
                           '2026; Zielliste Hurghada, Fassung 21. Dezember 2026.'),
             ]},
            {'h2': 'Ferien in Niederösterreich 2027',
             'blocks': [
                 ('p', 'Niederösterreich hat dieselben Termine wie Wien: Semesterferien vom 1. bis '
                       '6. Februar 2027, Sommerferien vom 3. Juli bis 5. September 2027.'),
                 ('table', ['Ferien', 'Zeitraum'], FERIEN_NIEDEROESTERREICH),
                 ('p', 'Für St. Pölten heißt das: die erste Februarwoche und die ersten beiden '
                       'Juliwochen sind die Wochen, in denen die Schulen im Land Ferien haben.'),
                 ('small', QUELLE_FERIEN),
             ]},
            {'h2': 'Die fünf Touren, die zu einer Woche passen',
             'blocks': [
                 ('p', 'Alle fünf Touren starten in Hurghada, mit Abholung am Hotel und Zahlung '
                       'erst am Tag der Tour. Die Preise stehen in Euro, eine Anzahlung gibt es '
                       'nicht.'),
                 ('produkte', None),
                 ('p', 'Weil der Weg zum Flughafen kurz ist, geht auch eine Woche mit Abflug am '
                       'frühen Morgen: der Railjet ab Hauptbahnhof fährt, bevor die ersten '
                       'Ferienflieger starten.'),
             ]},
            {'h2': 'Ankunft in Hurghada',
             'blocks': [
                 ('p', 'Das Visum bekommen österreichische Staatsangehörige bei der Einreise an '
                       'den Bankschaltern des Flughafens, als Visa on arrival mit 30 Tagen '
                       'Gültigkeit, oder vorab als E-Visum. Der Reisepass muss bei der Einreise '
                       'noch mindestens sechs Monate gültig sein.'),
                 ('table', ['Hotelgebiet', 'Fahrzeit ab Flughafen Hurghada'], TRANSFER),
                 ('p', 'Fahrzeiten und Preise: '
                       '<a href="/flughafentransfer.html">Flughafentransfer ab Hurghada</a>.'),
                 ('small', QUELLE_TRANSFER),
             ]},
        ],
        'faq': [
            ('Wie komme ich von St. Pölten zum Flughafen Wien?',
             'Mit der Westbahn oder der ÖBB nach Wien Hauptbahnhof, von dort in 15 Minuten mit '
             'dem Railjet zum Flughafen oder in 25 Minuten mit der S7 ab Wien Mitte.'),
            ('Gibt es einen Direktflug ab St. Pölten?',
             'Nein, St. Pölten hat keinen Flughafen. Alle Flüge gehen über Wien.'),
            ('Wann sind 2027 in Niederösterreich die Semesterferien?',
             'Vom 1. bis 6. Februar 2027, zusammen mit Wien.'),
            ('Wann sind 2027 in Niederösterreich die Sommerferien?',
             'Vom 3. Juli bis 5. September 2027, zusammen mit Wien und dem Burgenland.'),
            ('Welche Airline fliegt ab Wien nach Hurghada?',
             'Austrian Airlines als Linienflug, dazu Air Cairo und Corendon, saisonal Nile Air.'),
            ('Brauchen österreichische Staatsangehörige ein Visum für Ägypten?', A_VISUM),
            ('Werden wir in Hurghada am Hotel abgeholt?', A_ABHOLUNG),
            ('Wann wird bezahlt?', A_BEZAHLUNG),
        ],
        'weiter': WEITER_STANDARD,
        'quellen': [
            'Ferien: oesterreich.gv.at, Ferienkalender 2026/2027, abgerufen 2.1.2027.',
            'Flug: /hurghada-ab-wien.html, Quellen dort.',
            'Transferzeiten: eigene Seite flughafentransfer.html.',
        ],
    },
]

# ------------------------------------------------------------ Themenseite Winter
NEUE_SEITEN += [
    {
        'slug': 'winter-in-oesterreich-rotes-meer',
        'title': 'Winter in Österreich, Wärme am Roten Meer: der Vergleich in Zahlen',
        'description': ('Wien im Jänner: 1,1 °C im Mittel und 70 Sonnenstunden. Hurghada: 22,2 °C '
                        'am Tag. Die Zahlen, die Ferienwochen 2027 und was im Koffer anders ist.'),
        'h1': 'Winter in Österreich, Wärme am Roten Meer',
        'meta': 'Themenseite · Stand 2. Jänner 2027 · Lesezeit etwa 6 Minuten',
        'krumen': [('Anreise aus Deutschland, Österreich und der Schweiz', '/hurghada-ab-flughaefen.html'),
                   ('Winter in Österreich, Wärme am Roten Meer', None)],
        'intro': [
            ('Wer im Jänner in Wien aus dem Fenster schaut, sieht 3,5 °C als Tageshöchstwert im '
             'Mittel und gut zwei Sonnenstunden am Tag. In Hurghada liegt der Tageshöchstwert im '
             'selben Monat bei 22,2 °C, und es regnet im ganzen Monat 0,7 Millimeter.'),
            ('Diese Seite stellt die beiden Winter nebeneinander, mit den Quellen zu jeder Zahl, '
             'und sagt, welche Wochen 2027 in Österreich schulfrei sind und welche fünf Touren '
             'im Winter am Roten Meer passen.'),
        ],
        'karten': [
            {'h2': 'Zwei Jänner, zwei Klimazonen',
             'blocks': [
                 ('p', 'Die Tabelle vergleicht Wien und Hurghada in den drei Wintermonaten. '
                       'Wiener Werte: Mittel 1991 bis 2020 an der Station Hohe Warte. Hurghada: '
                       'Mittel 1991 bis 2020 an der Station Flughafen Hurghada.'),
                 ('table', ['Monat', 'Wien, Mittel', 'Wien, Tageshöchstwert', 'Wien, Sonnenstunden',
                            'Hurghada, Tageshöchstwert', 'Hurghada, Nachttiefstwert', 'Hurghada, Regen'],
                  [
                      ['Dezember', '1,8 °C', '4,0 °C', '57,1', '23,8 °C', '13,4 °C', '0,6 mm'],
                      ['Jänner', '1,1 °C', '3,5 °C', '70,2', '22,2 °C', '11,6 °C', '0,7 mm'],
                      ['Februar', '2,8 °C', '6,5 °C', '104,9', '23,5 °C', '12,4 °C', '0,5 mm'],
                  ]),
                 ('p', 'Der Unterschied liegt nicht nur in der Temperatur, sondern in der Spanne: '
                       'In Wien schwankt der Jänner um den Gefrierpunkt, in Hurghada liegen Tag '
                       'und Nacht elf Grad auseinander. Wer im Jänner anreist, braucht für den '
                       'Abend eine Jacke und für den Tag Sommersachen.'),
                 ('small', 'Quellen: Stadt Wien, langjährige Klimamittelwerte 1991 bis 2020, '
                           'Messwerte Wien 19., Hohe Warte (GeoSphere Austria), abgerufen am '
                           '2. Jänner 2027; Klimatabelle Hurghada auf '
                           '/ratgeber/klimatabelle-hurghada.html, Station Flughafen Hurghada, '
                           '1991 bis 2020.'),
             ]},
            {'h2': 'Sonne, Regen und Schnee',
             'blocks': [
                 ('p', 'Im Jänner kommen in Wien 70,2 Sonnenstunden zusammen, 42,1 Millimeter '
                       'Niederschlag und 15,9 Zentimeter Neuschnee. In Hurghada fallen im ganzen '
                       'Jänner 0,7 Millimeter, im ganzen Jahr 7,9 Millimeter.'),
                 ('p', 'Für einen Kurzurlaub heißt das: In Hurghada entscheidet nicht der Regen, '
                       'ob ein Bootstag ausfällt, sondern der Wind. Bootstage hängen von Wind und '
                       'Welle ab; deshalb buchen viele Gäste sie vor Ort und nicht Monate im '
                       'Voraus.'),
                 ('small', 'Quellen wie oben.'),
             ]},
            {'h2': 'Die Ferienwochen 2027',
             'blocks': [
                 ('p', 'Österreich hat im Schuljahr 2026/27 drei gestaffelte Semesterferien-Wochen '
                       'und zwei Gruppen bei den Sommerferien. Wer flexibel ist, fliegt außerhalb '
                       'dieser Wochen.'),
                 ('table', ['Ferien', 'Zeitraum'], FERIEN_ALLE),
                 ('p', 'Die Weihnachtsferien laufen vom 24. Dezember bis 6. Jänner. Für einen '
                       'Jahreswechsel am Roten Meer ist das die einzige Woche, in der ganz '
                       'Österreich gleichzeitig frei hat.'),
                 ('small', QUELLE_FERIEN),
             ]},
            {'h2': 'Was im Koffer anders ist',
             'blocks': [
                 ('p', 'Der Unterschied zwischen 3,5 und 22,2 Grad ist keine Kleinigkeit für den '
                       'Koffer:'),
                 ('ul', [
                     'Was Sie am Abflugtag in Wien anhaben, brauchen Sie in Hurghada nicht mehr. '
                     'Jacke, Schal und feste Schuhe bleiben am Flughafen oder im Auto.',
                     'Für den Abend gehört eine leichte Jacke dazu: die Nächte liegen im Jänner '
                     'im Mittel bei 11,6 °C.',
                     'Für Bootstage kommt eine Windjacke mit, für die Wüste geschlossene Schuhe.',
                     'Sonnencreme gehört auch im Jänner in die Tasche: die Sonne steht tiefer, '
                     'aber sie brennt.',
                 ]),
                 ('p', 'Was auf welcher Tour mitkommt, steht auf den einzelnen Tour-Seiten unter '
                       '„Was Sie mitbringen sollten“.'),
             ]},
            {'h2': 'Die fünf Touren im Winter',
             'blocks': [
                 ('p', 'Alle fünf Touren laufen im Winter wie im Sommer. Der Unterschied ist der '
                       'Tag: im Juli und August liegen die Höchstwerte bei 37 °C, im Jänner bei '
                       '22 °C.'),
                 ('produkte', None),
                 ('p', 'Im Winter passt ein Bootstag am zweiten Tag, Quad am dritten, Reiten oder '
                       'Hammam am vierten. Wer nur eine Woche bleibt, nimmt zwei davon.'),
             ]},
            {'h2': 'Wann Sie am besten fliegen',
             'blocks': [
                 ('p', 'Welcher Monat zu welcher Tour passt, steht auf zwei Seiten im Magazin: '
                       '<a href="/ratgeber/beste-reisezeit-hurghada-2027.html">beste Reisezeit für '
                       'Hurghada</a> und <a href="/ratgeber/klimatabelle-hurghada.html">Klimatabelle '
                       'Hurghada</a>. Wer eine Woche plant, findet die Aufteilung im '
                       '<a href="/reiseplaner.html">Reiseplaner</a>.'),
                 ('p', 'Für Gäste aus Österreich stehen die Wege ab Wien, Graz, Linz und Salzburg '
                       'auf den eigenen Seiten, die Anreise ab Innsbruck, Klagenfurt und Bregenz '
                       'ebenfalls.'),
                 ('readnext', [
                     ('/hurghada-ab-wien.html', 'Hurghada ab Wien', 'Linienflug, Transfer, Ferien'),
                     ('/hurghada-ab-graz.html', 'Hurghada ab Graz', 'Corendon, Nile Air, Eurowings'),
                     ('/hurghada-ab-linz.html', 'Hurghada ab Linz', 'Corendon donnerstags'),
                     ('/hurghada-ab-salzburg.html', 'Hurghada ab Salzburg', 'Eurowings, ganzjährig'),
                 ]),
             ]},
        ],
        'faq': [
            ('Wie warm ist es im Jänner in Hurghada?',
             'Im Mittel 22,2 °C Tageshöchstwert und 11,6 °C in der Nacht, bei 0,7 Millimetern '
             'Regen im ganzen Monat (1991 bis 2020, Station Flughafen Hurghada).'),
            ('Wie kalt ist es im Jänner in Wien?',
             'Im Mittel 1,1 °C, Tageshöchstwert 3,5 °C, 70,2 Sonnenstunden und 15,9 Zentimeter '
             'Neuschnee (1991 bis 2020, Station Hohe Warte).'),
            ('Wann haben Österreichs Schulen 2027 Semesterferien?',
             'Gestaffelt: Niederösterreich und Wien vom 1. bis 6. Februar, Burgenland und Kärnten '
             'vom 8. bis 13. Februar, Oberösterreich, Salzburg, Steiermark, Tirol und Vorarlberg '
             'vom 15. bis 20. Februar.'),
            ('Wann sind 2027 die Sommerferien in Österreich?',
             'Burgenland, Niederösterreich und Wien vom 3. Juli bis 5. September, die übrigen '
             'Bundesländer vom 10. Juli bis 12. September.'),
            ('Brauche ich in Hurghada im Jänner abends eine Jacke?',
             'Ja. Die Nächte liegen im Mittel bei 11,6 °C, tagsüber sind es 22,2 °C.'),
            ('Welche Touren gehen im Winter?',
             'Alle fünf: White Island ab 25 €, Quad ab 25 €, Quad Makadi ab 25 €, Reiten ab 25 € '
             'und die Spa-Programme ab 25 €. Bootstage hängen von Wind und Welle ab.'),
            ('Wie lange fliegt man von Wien nach Hurghada?',
             'Rund vier Stunden. Ab Wien fliegt Austrian Airlines im Linienprogramm, dazu Air '
             'Cairo und Corendon, saisonal Nile Air.'),
            ('Wann wird bezahlt?', A_BEZAHLUNG),
        ],
        'weiter': [
            ('/hurghada-aus-oesterreich.html', 'Gäste aus Österreich',
             'Visum, Ankunft und die Touren im Überblick'),
            ('/ratgeber/beste-reisezeit-hurghada-2027.html', 'Beste Reisezeit Hurghada',
             'Welcher Monat zu welcher Tour passt'),
            ('/ratgeber/klimatabelle-hurghada.html', 'Klimatabelle Hurghada',
             'Alle Monate mit Werten'),
            ('/hurghada-ab-flughaefen.html', 'Alle Flughäfen',
             'Deutschland, Österreich, Schweiz'),
        ],
        'quellen': [
            'Wien: Stadt Wien, Klimamittelwerte 1991-2020 (GeoSphere Austria, Hohe Warte), '
            'abgerufen 2.1.2027.',
            'Hurghada: eigene Klimatabelle, Station Flughafen Hurghada, 1991-2020.',
            'Ferien: oesterreich.gv.at, Ferienkalender 2026/2027, abgerufen 2.1.2027.',
        ],
    },
]

# ---------------------------------------------------------------- Vertiefung der acht Seiten

F_WIEN = 'Wien'
VERTIEFUNG = {

'hurghada-aus-oesterreich': {
    'produkte_titel': 'Die fünf Touren, die Gäste aus Österreich am häufigsten buchen',
    'produkte_intro': ('Alle fünf starten in Hurghada, mit Abholung am Hotel und Zahlung erst am '
                       'Tag der Tour. Die Preise stehen in Euro, so wie Sie sie von zu Hause '
                       'kennen, und eine Anzahlung gibt es nicht.'),
    'produkte_note': [
        ('p', 'Für eine Woche ab Wien, Graz, Linz oder Salzburg reicht diese Auswahl: ein '
              'Bootstag, eine Quad-Tour, ein Tag für Reiten oder Hammam, dazwischen Strand. Wer '
              'mehr will, nimmt Luxor oder Kairo dazu; beide sind ganze Tage.'),
    ],
    'tagesablauf_titel': 'Tagesablauf und Abholung',
    'tagesablauf_extra': [
        ('p', 'Der Unterschied zwischen den Abflughäfen liegt nur im Zubringer: In Wien geht der '
              'Linienflug, in Graz, Linz und Salzburg tragen Reiseveranstalter die Flüge. In '
              'Hurghada läuft danach alles gleich.'),
    ],
    'faq': [
        ('Welche Flüge gibt es ab Österreich nach Hurghada?',
         'Ab Wien Austrian Airlines als Linienflug, Air Cairo, Corendon und saisonal Nile Air. Ab '
         'Graz Corendon mittwochs, Nile Air in der Woche vom 19. bis 26. März 2027 und Eurowings '
         'nach Angaben des Flughafens ganzjährig. Ab Linz Corendon donnerstags, ab Salzburg '
         'Eurowings donnerstags, samstags und sonntags, ganzjährig.'),
        ('Welches Visum brauchen österreichische Staatsangehörige?', A_VISUM),
        ('Brauchen Kinder eine eigene Vollmacht?',
         'Wenn sie ohne beide Elternteile reisen, ja: eine Einverständniserklärung, dazu eine '
         'Kopie der Geburtsurkunde und Kopien der Reisepässe der Erziehungsberechtigten.'),
        ('Wann sind 2027 in Österreich die Semesterferien?',
         'Niederösterreich und Wien vom 1. bis 6. Februar, Burgenland und Kärnten vom 8. bis '
         '13. Februar, Oberösterreich, Salzburg, Steiermark, Tirol und Vorarlberg vom 15. bis '
         '20. Februar.'),
        ('Was kostet eine Woche an Ausflügen?',
         'Ein Bootstag ab 25 € pro Person, eine Quad-Tour ab 25 €, Reiten ab 25 €, ein '
         'Spa-Programm ab 25 €. Mit vier Ausflügen in einer Woche kommen Sie auf rund 100 € pro '
         'Person.'),
        ('Werden wir am Hotel abgeholt?', A_ABHOLUNG),
        ('Wann wird bezahlt?', A_BEZAHLUNG),
        ('Wie erreiche ich Sie vor der Reise?',
         'Per WhatsApp oder über das Formular auf der Tour-Seite. Das Büro ist täglich von 6 bis '
         '22 Uhr besetzt, Antwort in der Regel innerhalb von zwei Stunden.'),
    ],
    'weiter_extra': [
        ('/hurghada-ab-innsbruck.html', 'Ab Innsbruck', 'über München und Wien'),
        ('/hurghada-ab-klagenfurt.html', 'Ab Klagenfurt', 'über Wien, Graz und Salzburg'),
        ('/hurghada-ab-bregenz.html', 'Ab Bregenz', 'über Zürich und München'),
        ('/hurghada-ab-eisenstadt.html', 'Ab Eisenstadt', 'über den Flughafen Wien'),
        ('/hurghada-ab-st-poelten.html', 'Ab St. Pölten', 'mit dem Zug zum Flughafen Wien'),
    ],
    'korrekturen': [],
},

'hurghada-ab-wien': {
    'produkte_titel': 'Die fünf Touren, die zu einer Woche ab Wien passen',
    'produkte_intro': ('Weil Austrian Airlines die Strecke im Linienprogramm fliegt, sind Sie bei '
                       'den Wochentagen frei. Diese fünf Touren lassen sich um jeden Ankunftstag '
                       'herum legen, mit Abholung am Hotel und Zahlung erst vor Ort.'),
    'produkte_note': [
        ('p', 'Der Bootstag gehört auf den zweiten Tag, nicht auf den ersten: nach dem Nachtflug '
              'ist die Abholung am frühen Morgen zu knapp.'),
    ],
    'tagesablauf_titel': 'Tagesablauf und Abholung',
    'tagesablauf_extra': [
        ('p', 'Mit dem Linienflug kommen Sie an jedem Wochentag an. Für die Touren heißt das: Sie '
              'sagen uns bei der Anfrage, an welchem Tag Sie ankommen, und wir legen die Abholung '
              'auf den Tag danach.'),
    ],
    'faq': [
        ('Welche Airlines fliegen ab Wien nach Hurghada?',
         'Austrian Airlines als Linienflug, dazu Air Cairo, Corendon Airlines und saisonal Nile Air.'),
        ('Gibt es ab Wien einen Linienflug nach Hurghada?',
         'Ja, Austrian Airlines fliegt die Strecke im regulären Programm. Das unterscheidet Wien '
         'von Graz, Linz und Salzburg, wo Reiseveranstalter die Flüge tragen.'),
        ('Wie lange dauert der Flug von Wien nach Hurghada?', 'Rund vier Stunden.'),
        ('Wie komme ich zum Flughafen Wien?',
         'Mit der S7 von Wien Mitte in 25 Minuten oder mit dem Railjet vom Hauptbahnhof in '
         '15 Minuten.'),
        ('Wann sind 2027 in Wien Sommerferien?',
         'Vom 3. Juli bis 5. September 2027, nach dem Ferienkalender von oesterreich.gv.at.'),
        ('Welche Touren passen zu einer Woche ab Wien?',
         'White Island ab 25 €, Quad zwei Stunden ab 25 €, die lange Quad-Safari ab 30 €, Quad '
         'Makadi ab 25 €, Reiten ab 25 € und die Spa-Programme ab 25 €.'),
        ('Werden wir am Hotel abgeholt?', A_ABHOLUNG),
        ('Wann wird bezahlt?', A_BEZAHLUNG),
    ],
    'weiter_extra': [
        ('/hurghada-ab-innsbruck.html', 'Ab Innsbruck', 'über München und Wien'),
        ('/hurghada-ab-st-poelten.html', 'Ab St. Pölten', 'mit dem Zug zum Flughafen Wien'),
        ('/hurghada-ab-eisenstadt.html', 'Ab Eisenstadt', 'über den Flughafen Wien'),
        ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
         'Die Zahlen für Jänner und die Ferienwochen'),
    ],
    'korrekturen': [
        ('die übrigen Bundesländer beginnen die Sommerferien am 10. Juli und haben Semesterferien vom 15. bis 20. Februar',
         'Burgenland und Kärnten haben ihre Semesterferien vom 8. bis 13. Februar, die übrigen Bundesländer vom 15. bis 20. Februar'),
    ],
},

'hurghada-ab-graz': {
    'produkte_titel': 'Die fünf Touren, die zu einer Woche ab Graz passen',
    'produkte_intro': ('Mit einem Flug pro Woche planen Sie die Touren um den Mittwoch herum. '
                       'Alle fünf starten in Hurghada, mit Abholung am Hotel und Zahlung erst am '
                       'Tag der Tour.'),
    'produkte_note': [
        ('p', 'Corendon landet mittwochs um 14:00 Uhr Abflug in Graz, also am Nachmittag in '
              'Hurghada. Der Donnerstag ist damit der erste volle Tag: Bootstag am Donnerstag, '
              'Quad am Freitag, Hammam am Samstag.'),
    ],
    'tagesablauf_titel': 'Tagesablauf und Abholung',
    'tagesablauf_extra': [
        ('p', 'Weil Corendon nur in zwei Fenstern fliegt (4. November bis 6. Januar und 10. '
              'Februar bis 24. März), liegt zwischen den Fenstern kein Mittwochsflug. Wer im '
              'Jänner fliegen will, weicht auf Wien aus.'),
    ],
    'faq': [
        ('Welche Airlines fliegen ab Graz nach Hurghada?',
         'Corendon Airlines mittwochs, Nile Air freitags in der Woche vom 19. bis 26. März 2027, '
         'und Eurowings nach Angaben des Flughafens Graz ganzjährig.'),
        ('An welchen Tagen und in welchen Zeitfenstern fliegt Corendon ab Graz?',
         'Mittwochs, Flug XR2377, Abflug 14:00 Uhr. Zwei Fenster: 4. November bis 6. Januar und '
         '10. Februar bis 24. März.'),
        ('Gibt es im Jänner einen Direktflug ab Graz?',
         'Im Kernwinter ist kein Mittwochsflug eingetragen. Prüfen Sie den Termin bei der Airline '
         'oder weichen Sie auf Wien aus.'),
        ('Wie komme ich zum Flughafen Graz?',
         'Der Bahnhof Flughafen Graz/Feldkirchen liegt rund 300 Meter vom Terminal entfernt. Mit '
         'dem Bus 630 über Puntigam und der Straßenbahnlinie 5 geht es ins Zentrum.'),
        ('Wann sind 2027 in der Steiermark Sommerferien?',
         'Vom 10. Juli bis 12. September 2027.'),
        ('Welche Touren passen zu einer Woche ab Graz?',
         'White Island ab 25 €, Quad zwei Stunden ab 25 €, die lange Quad-Safari ab 30 €, Quad '
         'Makadi ab 25 €, Reiten ab 25 € und die Spa-Programme ab 25 €.'),
        ('Werden wir am Hotel abgeholt?', A_ABHOLUNG),
        ('Wann wird bezahlt?', A_BEZAHLUNG),
    ],
    'weiter_extra': [
        ('/hurghada-ab-klagenfurt.html', 'Ab Klagenfurt', 'über Graz, Wien und Salzburg'),
        ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
         'Die Zahlen für Jänner und die Ferienwochen'),
    ],
    'korrekturen': [],
},

'hurghada-ab-linz': {
    'produkte_titel': 'Die fünf Touren, die zu einer Woche ab Linz passen',
    'produkte_intro': ('Der Donnerstagsflug gibt den Rhythmus vor: Ankunft am Nachmittag, erster '
                       'voller Tag ist der Freitag. Alle fünf Touren starten in Hurghada, mit '
                       'Abholung am Hotel und Zahlung erst vor Ort.'),
    'produkte_note': [
        ('p', 'Der Rückflug startet um 05:00 Uhr in Hurghada. Die letzte Nacht im Hotel lohnt sich '
              'deshalb nicht, und den Bootstag legen Sie nicht auf den Abflugtag.'),
    ],
    'tagesablauf_titel': 'Tagesablauf und Abholung',
    'tagesablauf_extra': [
        ('p', 'Corendon fliegt donnerstags um 09:30 Uhr ab Linz und landet um 14:45 Uhr in '
              'Hurghada. Für den Ankunftstag bleibt der Transfer und das Hotel; die erste Tour '
              'gehört auf den Freitag.'),
    ],
    'faq': [
        ('Welche Airline fliegt ab Linz nach Hurghada?',
         'Corendon Airlines, donnerstags, Flug XR 2303/2304.'),
        ('Wann fliegt Corendon ab Linz?',
         'Donnerstags, Abflug 09:30 Uhr, Ankunft in Hurghada 14:45 Uhr. Der Rückflug startet um '
         '05:00 Uhr und landet um 08:50 Uhr in Linz.'),
        ('In welchen Zeitfenstern fliegt Corendon ab Linz?',
         'Vom 5. bis 19. November 2026, vom 24. Dezember 2026 bis 7. Jänner 2027 und vom 18. bis '
         '25. März 2027.'),
        ('Wie komme ich zum Flughafen Linz?',
         'Mit der Buslinie 601 ohne Umsteigen vom Hauptbahnhof Linz in 22 Minuten, oder mit dem '
         'Zug in zehn Minuten zum Bahnhof Hörsching. Aus Wels dauert die Zugfahrt 14 Minuten.'),
        ('Wann sind 2027 in Oberösterreich Sommerferien?',
         'Vom 10. Juli bis 12. September 2027.'),
        ('Welche Touren passen zu einer Woche ab Linz?',
         'White Island ab 25 €, Quad zwei Stunden ab 25 €, die lange Quad-Safari ab 30 €, Quad '
         'Makadi ab 25 €, Reiten ab 25 € und die Spa-Programme ab 25 €.'),
        ('Werden wir am Hotel abgeholt?', A_ABHOLUNG),
        ('Wann wird bezahlt?', A_BEZAHLUNG),
    ],
    'weiter_extra': [
        ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
         'Die Zahlen für Jänner und die Ferienwochen'),
    ],
    'korrekturen': [],
},

'hurghada-ab-salzburg': {
    'produkte_titel': 'Die fünf Touren, die zu einer Woche ab Salzburg passen',
    'produkte_intro': ('Eurowings fliegt donnerstags, samstags und sonntags, und zwar ganzjährig. '
                       'Damit passen die fünf Touren auch in einen Sommerurlaub, nicht nur in die '
                       'Winterferien.'),
    'produkte_note': [
        ('p', 'Bei drei Flugtagen pro Woche können Sie kurz oder lang bleiben. Für vier Nächte '
              'reicht ein Bootstag und eine Quad-Tour; für zwei Wochen passt alles fünf.'),
    ],
    'tagesablauf_titel': 'Tagesablauf und Abholung',
    'tagesablauf_extra': [
        ('p', 'Salzburg ist der einzige der vier österreichischen Flughäfen mit ganzjährigem '
              'Hurghada-Flug. Im Sommer liegen die Höchstwerte in Hurghada bei 37 °C; dann '
              'gehören Bootstage in den Vormittag und Hammam in den Nachmittag.'),
    ],
    'faq': [
        ('Welche Airline fliegt ab Salzburg nach Hurghada?',
         'Eurowings, donnerstags, samstags und sonntags, nach dem Winterflugplan 2026/27 '
         'ganzjährig.'),
        ('Fliegt Eurowings ab Salzburg auch im Sommer nach Hurghada?',
         'Ja. Der Flughafen führt Hurghada mit dem Vermerk ganzjährig, Marsa Alam daneben als '
         'reines Winterziel.'),
        ('Wie komme ich zum Flughafen Salzburg?',
         'Mit der Obuslinie 2 vom Hauptbahnhof in 23 Minuten, die Haltestelle liegt direkt vor dem '
         'Terminal. Aus dem Umland fahren Regionalbusse, unter anderem die Linie 260 über Bad '
         'Reichenhall und die Linie 180 über Wals.'),
        ('Wann sind 2027 in Salzburg die Semesterferien?',
         'Vom 15. bis 20. Februar 2027, zusammen mit Oberösterreich, der Steiermark, Tirol und '
         'Vorarlberg.'),
        ('Wann sind 2027 in Salzburg die Sommerferien?',
         'Vom 10. Juli bis 12. September 2027.'),
        ('Welche Touren passen zu einer Woche ab Salzburg?',
         'White Island ab 25 €, Quad zwei Stunden ab 25 €, die lange Quad-Safari ab 30 €, Quad '
         'Makadi ab 25 €, Reiten ab 25 € und die Spa-Programme ab 25 €.'),
        ('Werden wir am Hotel abgeholt?', A_ABHOLUNG),
        ('Wann wird bezahlt?', A_BEZAHLUNG),
    ],
    'weiter_extra': [
        ('/hurghada-ab-klagenfurt.html', 'Ab Klagenfurt', 'über Salzburg, Graz und Wien'),
        ('/hurghada-ab-bregenz.html', 'Ab Bregenz', 'über Zürich und München'),
        ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
         'Die Zahlen für Jänner und die Ferienwochen'),
    ],
    'korrekturen': [],
},
}

A_ABHOLUNG_MA = ('Ja. Unsere Touren starten am Hotel in Marsa Alam und rund um Port Ghalib; die '
                 'Abholzeit bekommen Sie bei der Buchung.')

VERTIEFUNG.update({

'marsa-alam-ab-wien': {
    'produkte_titel': 'Die fünf Hurghada-Touren und was in Marsa Alam stattdessen passt',
    'produkte_intro': ('Diese fünf Touren starten in Hurghada, rund 270 Kilometer nördlich von '
                       'Marsa Alam. Von Marsa Alam aus sind sie kein Tagesausflug. Wer die Reise '
                       'teilt und einige Nächte in Hurghada verbringt, legt sie in diesen Teil.'),
    'produkte_note': [
        ('p', 'In Marsa Alam fahren Sie stattdessen die Touren, die von dort starten: die '
              '<a href="/quad-safari-marsa-alam.html">Quad-Safari</a>, die '
              '<a href="/sunset-quad-safari-marsa-alam.html">Sunset-Quad-Safari</a> und die '
              'Bootstage, zum Beispiel <a href="/abu-dabbab-marsa-alam.html">Abu Dabbab</a> mit '
              'Schildkröten und Dugong. Die Übersicht steht auf '
              '<a href="/marsa-alam-ausfluege.html">Ausflüge ab Marsa Alam</a>.'),
    ],
    'tagesablauf_titel': 'Tagesablauf und Abholung',
    'tagesablauf_extra': [
        ('p', 'Der Flughafen Marsa Alam liegt bei Port Ghalib, rund 68 Kilometer nördlich des '
              'Ortes Marsa Alam. Bei einer Pauschalreise organisiert den Transfer dorthin der '
              'Veranstalter oder das Hotel; unsere Touren starten danach am Hotel.'),
    ],
    'faq': [
        ('Welche Airline fliegt ab Wien nach Marsa Alam?',
         'Air Cairo, mittwochs und samstags. Wien ist damit der einzige österreichische Flughafen '
         'mit zwei Marsa-Alam-Flügen pro Woche.'),
        ('Wann fliegt der Samstagsflug ab Wien?',
         'Flug SM2903, Abflug 07:35 Uhr, Ankunft 12:40 Uhr Ortszeit. Die Angabe stammt aus dem '
         'Flugplanauszug für die Woche vom 11. Jänner 2027; prüfen Sie Ihren Termin bei der '
         'Airline.'),
        ('Wie lange dauert der Flug von Wien nach Marsa Alam?',
         'Rund vier Stunden und fünf Minuten.'),
        ('Kann ich von Marsa Alam aus die White Island besuchen?',
         'Nein. Die White Island liegt bei Hurghada, rund 270 Kilometer nördlich. Von Marsa Alam '
         'aus ist das kein Tagesausflug.'),
        ('Welche Touren starten in Marsa Alam?',
         'Die Quad-Safari, die Sunset-Quad-Safari und die Bootstage ab Marsa Alam, zum Beispiel '
         'Abu Dabbab und Sataya. Die Übersicht steht auf der Seite Ausflüge ab Marsa Alam.'),
        ('Wann sind 2027 in Wien die Semesterferien?',
         'Vom 1. bis 6. Februar 2027, zusammen mit Niederösterreich.'),
        ('Werden wir am Hotel abgeholt?', A_ABHOLUNG_MA),
        ('Wann wird bezahlt?', A_BEZAHLUNG),
    ],
    'weiter_extra': [
        ('/marsa-alam-ausfluege.html', 'Ausflüge ab Marsa Alam', 'Quad, Bootstage, Abu Dabbab'),
        ('/hurghada-ab-wien.html', 'Hurghada ab Wien', 'Linienflug, Transfer, Ferien'),
        ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
         'Die Zahlen für Jänner und die Ferienwochen'),
    ],
    'korrekturen': [
        ('die übrigen Bundesländer beginnen die Sommerferien am 10. Juli und haben Semesterferien vom 15. bis 20. Februar',
         'Burgenland und Kärnten haben ihre Semesterferien vom 8. bis 13. Februar, die übrigen Bundesländer vom 15. bis 20. Februar'),
    ],
},

'marsa-alam-ab-salzburg': {
    'produkte_titel': 'Die fünf Hurghada-Touren und was in Marsa Alam stattdessen passt',
    'produkte_intro': ('Diese fünf Touren starten in Hurghada, rund 270 Kilometer nördlich von '
                       'Marsa Alam. Von Marsa Alam aus sind sie kein Tagesausflug. Wer die Reise '
                       'teilt und einige Nächte in Hurghada verbringt, legt sie in diesen Teil.'),
    'produkte_note': [
        ('p', 'In Marsa Alam fahren Sie stattdessen die Touren, die von dort starten: die '
              '<a href="/quad-safari-marsa-alam.html">Quad-Safari</a>, die '
              '<a href="/sunset-quad-safari-marsa-alam.html">Sunset-Quad-Safari</a> und die '
              'Bootstage, zum Beispiel <a href="/abu-dabbab-marsa-alam.html">Abu Dabbab</a> mit '
              'Schildkröten und Dugong. Die Übersicht steht auf '
              '<a href="/marsa-alam-ausfluege.html">Ausflüge ab Marsa Alam</a>.'),
    ],
    'tagesablauf_titel': 'Tagesablauf und Abholung',
    'tagesablauf_extra': [
        ('p', 'Der Flughafen Marsa Alam liegt bei Port Ghalib, rund 68 Kilometer nördlich des '
              'Ortes Marsa Alam. Bei einer Pauschalreise organisiert den Transfer dorthin der '
              'Veranstalter oder das Hotel; unsere Touren starten danach am Hotel.'),
    ],
    'faq': [
        ('Welche Airline fliegt ab Salzburg nach Marsa Alam?',
         'Eurowings, donnerstags, im Winterflugplan 2026/27 vom 29. Oktober 2026 bis 29. April '
         '2027.'),
        ('Gibt es im Sommer einen Flug ab Salzburg nach Marsa Alam?',
         'Nein. Die Strecke steht nur im Winterflugplan. Im Sommerflugplan ist sie nicht '
         'eingetragen; ganzjährig fliegt Eurowings ab Salzburg Hurghada, nicht Marsa Alam.'),
        ('Wie komme ich zum Flughafen Salzburg?',
         'Mit der Obuslinie 2 vom Hauptbahnhof in 23 Minuten, die Haltestelle liegt direkt vor dem '
         'Terminal.'),
        ('Kann ich von Marsa Alam aus die White Island besuchen?',
         'Nein. Die White Island liegt bei Hurghada, rund 270 Kilometer nördlich. Von Marsa Alam '
         'aus ist das kein Tagesausflug.'),
        ('Welche Touren starten in Marsa Alam?',
         'Die Quad-Safari, die Sunset-Quad-Safari und die Bootstage ab Marsa Alam, zum Beispiel '
         'Abu Dabbab und Sataya.'),
        ('Wann sind 2027 in Salzburg die Semesterferien?',
         'Vom 15. bis 20. Februar 2027, zusammen mit Oberösterreich, der Steiermark, Tirol und '
         'Vorarlberg.'),
        ('Werden wir am Hotel abgeholt?', A_ABHOLUNG_MA),
        ('Wann wird bezahlt?', A_BEZAHLUNG),
    ],
    'weiter_extra': [
        ('/marsa-alam-ausfluege.html', 'Ausflüge ab Marsa Alam', 'Quad, Bootstage, Abu Dabbab'),
        ('/hurghada-ab-salzburg.html', 'Hurghada ab Salzburg', 'Eurowings, ganzjährig'),
        ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
         'Die Zahlen für Jänner und die Ferienwochen'),
    ],
    'korrekturen': [],
},

'tui-oesterreich': {
    'produkte_titel': 'Was Gäste mit TUI-Pauschalreise bei uns dazubuchen',
    'produkte_intro': ('Hotel und Flug kommen von TUI, die Ausflüge vor Ort von uns. Diese fünf '
                       'Touren buchen Sie direkt, mit Abholung am Hotel und Zahlung erst am Tag '
                       'der Tour.'),
    'produkte_note': [
        ('p', 'Die Abholung ist bei allen fünf im Preis. Sie nennen bei der Anfrage Hotel, Termin '
              'und Personenzahl; den Transfer vom Flughafen zum Hotel organisiert bei einer '
              'Pauschalreise der Veranstalter.'),
    ],
    'tagesablauf_titel': 'Tagesablauf und Abholung',
    'tagesablauf_extra': [
        ('p', 'Für Gäste mit Pauschalreise ist die Frage nach dem Transfer die häufigste: Der '
              'Flug und der Weg ins Hotel gehören zum Paket, die Wege zu den Touren gehören zu '
              'uns.'),
    ],
    'faq': [
        ('Was ist TUI Österreich?',
         'Der österreichische Teil der TUI Group. Betreiberin der Seite tui.at ist die TUI Austria '
         'Holding GmbH mit Sitz am Flughafen Wien, das Servicecenter steht in Innsbruck.'),
        ('Sind Sie TUI?',
         'Nein. Pyramiden Reisen EU ist ein eigenständiger Anbieter von Ausflügen in Hurghada und '
         'rund um Marsa Alam und handelt nicht im Namen von TUI.'),
        ('Kann ich Ausflüge bei TUI buchen?',
         'Ausflüge buchen Sie direkt bei uns. Was TUI im Paket anbietet, steht im Angebot und in '
         'den Bedingungen des Veranstalters.'),
        ('Wer organisiert den Transfer vom Flughafen zum Hotel?',
         'Bei einer Pauschalreise der Veranstalter. Bei unseren Touren ist die Abholung am Hotel '
         'und der Rücktransfer im Preis.'),
        ('Welche Touren kann ich zu einer TUI-Reise dazubuchen?',
         'White Island ab 25 €, Quad zwei Stunden ab 25 €, die lange Quad-Safari ab 30 €, Quad '
         'Makadi ab 25 €, Reiten ab 25 € und die Spa-Programme ab 25 €.'),
        ('Wo wird bezahlt?',
         'Die Reise zahlen Sie bei TUI, die Ausflüge bei uns am Tag der Tour, bar in Euro. Eine '
         'Anzahlung gibt es nicht.'),
        ('Werden wir am Hotel abgeholt?', A_ABHOLUNG),
        ('Wie erreiche ich Sie vor Ort?',
         'Per WhatsApp oder über das Formular auf der Tour-Seite. Das Büro ist täglich von 6 bis '
         '22 Uhr besetzt, Antwort in der Regel innerhalb von zwei Stunden.'),
    ],
    'weiter_extra': [
        ('/hurghada-aus-oesterreich.html', 'Gäste aus Österreich',
         'Visum, Ankunft und die Touren im Überblick'),
        ('/winter-in-oesterreich-rotes-meer.html', 'Winter in Österreich, Wärme am Roten Meer',
         'Die Zahlen für Jänner und die Ferienwochen'),
    ],
    'korrekturen': [],
},
})
