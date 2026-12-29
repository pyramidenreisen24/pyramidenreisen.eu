# -*- coding: utf-8 -*-
"""Texte fuer das Aegypten-Lexikon: Begriffe (A bis Z) und Eintraege.

Belege fuer Zahlen und Daten: Wikipedia (Rotes Meer, Nil, Assuan-Staudamm,
Hurghada, Marsa Alam, Ababda, Altes Aegypten, Stein von Rosette, Kuschari),
abgerufen am 29.12.2026. Wo eine Zahl nicht belegt war, steht keine.
"""

# (Begriff, Erklaerung, Linkpfad oder None, Linktext)
BEGRIFFE = [
    ('Ägyptologe', 'Wer Ägyptologie studiert hat und die alte Geschichte des Landes aus Grabung, Sprache und Quellen kennt. In Ägypten führt nur, wer eine Lizenz des Tourismusministeriums hat.', None, None),
    ('Aqaba, Golf von', 'Der nordöstliche Arm des Roten Meeres, zwischen dem Sinai und Saudi-Arabien. Unsere Touren fahren an der ägyptischen Westküste, also auf der anderen Seite der Sinai-Halbinsel.', None, None),
    ('Bakschisch', 'Das Trinkgeld. In Ägypten bekommt es, wer eine Handreichung gemacht hat: der Bootsmann, der Fahrer, der Wärter am WC. Man gibt es direkt und freiwillig.', None, None),
    ('Basar', 'Der Markt. In Kairo ist der Khan el-Khalili der bekannteste, in Hurghada sind es die Straßen rund um Sekalla.', '/khan-el-khalili.html', 'Khan el-Khalili in Kairo'),
    ('Beduine', 'Nomade der Wüste. Beduinenfamilien leben in der Westwüste und im Sinai; auf Wüstentouren ist der Tee im Zelt ein üblicher Stopp.', '/um-dalfa-jeep-safari.html', 'Jeep-Safari nach Om Dalfa'),
    ('Buggy', 'Ein vierrädriger Wüstenwagen für zwei Personen mit Überrollbügel, meist mit Automatik. Er fährt neben dem Quad, ist aber breiter und schwerer.', '/quad-buggy-makadi-bay.html', 'Quad und Buggy in Makadi Bay'),
    ('Dromedar', 'Das einhöckrige Kamel. In Ägypten wird das Dromedar geritten; das zweihöckrige Trampeltier gibt es hier nicht.', '/kamelritt.html', 'Kamelritt'),
    ('Dugong', 'Eine Seekuh, also ein pflanzenfressendes Meeressäugetier. Vor Abu Dabbab bei Marsa Alam fressen Dugongs die Seegraswiesen.', '/ratgeber/abu-dabbab-schildkroeten-dugong.html', 'Abu Dabbab: Schildkröten und Dugongs'),
    ('Eintritt', 'Was Tempel, Gräber und Museen kosten. Die Preise legt der ägyptische Staat fest; sie stehen mit Stand auf den Sehenswürdigkeitsseiten.', '/luxor-sehenswuerdigkeiten.html', 'Sehenswürdigkeiten in Luxor'),
    ('Feluke', 'Das hölzerne Segelboot auf dem Nil, ohne Motor. Auf dem Nil bei Luxor und Assuan ist es bis heute im Einsatz.', '/nilkreuzfahrten-hurghada.html', 'Nilkreuzfahrten'),
    ('Galabeya', 'Das lange, knöchellange Gewand, das Männer in Oberägypten tragen. Auf dem Land ist es Alltagskleidung, in den Städten seltener.', None, None),
    ('Gezeiten', 'Ebbe und Flut. Im Roten Meer fällt der Unterschied klein aus, bei einer flachen Sandbank reicht er trotzdem, um sie verschwinden zu lassen.', '/ratgeber/white-island-abu-mingar-gezeiten.html', 'White Island und die Gezeiten'),
    ('Gota Abu Makadi', 'Ein Riff in der Bucht von Makadi Bay. Es liegt vor den Hotels und wird vom Strand aus und vom Boot angefahren.', '/ratgeber/makadi-bay-riff-schnorcheln.html', 'Makadi Bay: Riff und Schnorcheln'),
    ('Hammam', 'Das Dampfbad. In Ägypten gehört zum Hammam oft mehr als der heiße Raum: Peeling mit dem Handschuh, Seife, Massage.', '/hammam-massage-und-spa/', 'Hammam, Massage und Spa in Hurghada'),
    ('Hausriff', 'Das Riff direkt am Strand eines Hotels. Man schwimmt vom Ufer hin, ohne Boot.', '/sharm-el-naga-hurghada.html', 'Sharm El Naga'),
    ('Hieroglyphen', 'Die Bildzeichen der alten Ägypter. Gelesen werden sie lautmalerisch und als Wortzeichen; an Tempelwänden stehen meist Titel und Opferformeln.', '/obelisken-aegypten.html', 'Obelisken in Ägypten'),
    ('Hurghada', 'Die Küstenstadt am Roten Meer, von der die meisten unserer Touren starten. Sie besteht aus mehreren Teilen: Sekalla, Dahar, El Kawther und der Marina.', '/hurghada-ausfluege.html', 'Ausflüge ab Hurghada'),
    ('Kairo', 'Die Hauptstadt am Nil. Die Pyramiden von Gizeh stehen am westlichen Stadtrand, das Grand Egyptian Museum daneben, die Altstadt mit dem Basar im Osten.', '/kairo-sehenswuerdigkeiten.html', 'Sehenswürdigkeiten in Kairo'),
    ('Kamel', 'In Ägypten immer das Dromedar mit einem Höcker. Es läuft im Passgang, was für Reiter ungewohnt ist, und wird auf Wüstentouren als Reittier eingesetzt.', '/kamelritt.html', 'Kamelritt'),
    ('Khan el-Khalili', 'Der Basar in der Altstadt von Kairo, seit dem Mittelalter Handelsstraße. Heute hängen dort Lampen, Gewürze und Schmuck in den Gassen.', '/khan-el-khalili.html', 'Khan el-Khalili'),
    ('Kopten', 'Die christlichen Ägypter. Ihre Kirche ist die Koptisch-Orthodoxe Kirche mit eigenem Papst; die Klöster des heiligen Antonius und des Paulus liegen in der Wüste bei Hurghada.', '/kloester-antonius-paulus-hurghada.html', 'Klöster St. Antonius und St. Paulus'),
    ('Küstenwache', 'Sie entscheidet, ob Boote bei Wind und Wellen auslaufen dürfen. Wenn sie die Fahrt untersagt, fällt die Tour aus, auch wenn es am Strand ruhig aussieht.', None, None),
    ('Luxor', 'Die Stadt am Nil steht auf dem Boden des antiken Theben. Am Ostufer liegen Karnak und der Luxor-Tempel, am Westufer die Täler der Könige und der Königinnen.', '/luxor-sehenswuerdigkeiten.html', 'Sehenswürdigkeiten in Luxor'),
    ('Makadi Bay', 'Eine Hotelbucht südlich von Hurghada, mit flachem Wasser und einem Riff vor der Küste. Von hier starten eigene Quad- und Schnorcheltouren.', '/makadi-bay-ausfluege.html', 'Ausflüge ab Makadi Bay'),
    ('Marsa Alam', 'Die Küstenregion weit im Süden, mit eigenem Flughafen. Sie ist ruhiger als Hurghada, die Riffe liegen näher am Ufer.', '/marsa-alam-ausfluege.html', 'Ausflüge ab Marsa Alam'),
    ('Maschinenraum', 'Der Raum unter Deck, in dem der Motor eines Bootes steht. Für Gäste ist er gesperrt; von dort hört die Crew, ob alles läuft.', None, None),
    ('Minarett', 'Der Turm einer Moschee. Von ihm ruft der Muezzin zum Gebet, heute meist über Lautsprecher.', None, None),
    ('Muezzin', 'Der Rufer, der zum Gebet ruft. In Hurghada hört man ihn fünfmal am Tag, am frühesten kurz vor Sonnenaufgang.', None, None),
    ('Nilometer', 'Eine Messanlage am Nil, mit der früher der Wasserstand und damit die Flut des Jahres gemessen wurde. Das bekannteste steht auf der Insel Roda in Kairo.', '/nilometer-roda.html', 'Nilometer auf Roda'),
    ('Oase', 'Eine Wasserstelle in der Wüste. Die Westwüste hat fünf große: Siwa, Bahariya, Farafra, Dakhla und Kharga.', '/oase-farafra.html', 'Oase Farafra'),
    ('Quad', 'Ein vierrädriges Geländefahrzeug mit Lenker, für eine oder zwei Personen. Gefahren wird in der Wüste, mit Helm und auf ausgewiesenen Strecken.', '/quad-ausflug.html', 'Quad-Touren ab Hurghada'),
    ('Ramadan', 'Der Fastenmonat, in dem tagsüber nicht gegessen und getrunken wird. Für Gäste ändern sich Öffnungszeiten und das Tempo; die Termine stehen im Ratgeber.', '/ratgeber/ramadan-in-aegypten-2027.html', 'Ramadan in Ägypten 2027'),
    ('Reiseleiter', 'Der Guide, der eine Gruppe führt. In Ägypten braucht er eine Lizenz des Tourismusministeriums; die Sprache der Betreuung wird bei der Buchung bestätigt.', '/ausfluege-mit-deutschem-reiseleiter.html', 'Ausflüge mit deutschsprachigem Reiseleiter'),
    ('Riff', 'Ein Riff aus Korallen, das im Roten Meer dicht unter der Oberfläche liegt. Es ist der Grund, warum hier geschnorchelt und getaucht wird.', '/schnorchelausfluege-hurghada.html', 'Schnorchelausflüge ab Hurghada'),
    ('Safaga', 'Eine Hafenstadt südlich von Hurghada, mit Fähre nach Saudi-Arabien. Für Kreuzfahrtgäste ist sie der Ausgangspunkt nach Luxor.', '/safaga-ausfluege.html', 'Ausflüge ab Safaga'),
    ('Sandbank', 'Eine flache Stelle aus Sand im Meer, die bei Ebbe auftaucht und bei Flut wieder verschwindet. White Island ist eine solche Sandbank.', '/white-island-hurghada.html', 'White Island Hurghada'),
    ('Schnorchel', 'Maske mit Atemrohr. Man schwimmt an der Oberfläche und sieht beim Atmen nach unten; eine Pressluftflasche braucht man dafür nicht.', '/ratgeber/schnorcheln-in-hurghada-2027.html', 'Schnorcheln in Hurghada 2027'),
    ('Sekalla', 'Der alte Kern von Hurghada. Hier liegen die Läden, Werkstätten und Straßenstände, und hier sieht man die Stadt ohne Hotelanlage.', '/stadtrundfahrt-hurghada-privat.html', 'Stadtrundfahrt Hurghada privat'),
    ('Tuk-Tuk', 'Ein dreirädriges, motorisiertes Gefährt mit Dach. In Hurghada fährt es kurze Strecken in der Stadt, günstiger als ein Taxi.', '/stadtfuehrung-hurghada.html', 'Stadtführung Hurghada'),
    ('Visa', 'Die Einreiseerlaubnis. Für Ägypten gibt es sie vorab als eVisa oder bei der Ankunft am Flughafen; was für Ihre Reise gilt, steht im Anreise-Ratgeber.', '/ratgeber/hurghada-anreise-visum-2027.html', 'Anreise, Visum und Flug 2027'),
    ('Wadi', 'Ein Trockental, das nur nach Regen Wasser führt. Im Wadi el Gemal südlich von Marsa Alam liegt ein Nationalpark mit Mangroven und Gazellen.', '/wadi-el-gemal-marsa-alam.html', 'Wadi el Gemal'),
]

# Begriffe, zu denen es einen ausfuehrlichen Eintrag gibt: Begriff -> Eintrags-Slug
BEGRIFF_EINTRAAG = {
    'Ägyptologe': 'epochen-altes-aegypten',
    'Bakschisch': 'bakschisch',
    'Basar': 'basar-und-feilschen',
    'Beduine': 'beduinen',
    'Feluke': 'nil',
    'Galabeya': 'kleidung-in-aegypten',
    'Hieroglyphen': 'hieroglyphen',
    'Hurghada': 'hurghada-stadtteile',
    'Khan el-Khalili': 'basar-und-feilschen',
    'Kopten': 'kopten-und-kloester',
    'Küstenwache': 'kuestenwache',
    'Dugong': 'dugong-und-schildkroeten',
    'Maschinenraum': 'rotes-meer',
    'Minarett': 'moscheen-und-gebetsruf',
    'Muezzin': 'moscheen-und-gebetsruf',
    'Nilometer': 'nil',
    'Oase': 'wueste-und-wadi',
    'Riff': 'korallenriff',
    'Wadi': 'wueste-und-wadi',
}

THEMEN = [
    ('land-leute', 'Land und Leute',
     'Wer am Roten Meer lebt, wie die Stadt gewachsen ist und was auf den Tisch kommt.'),
    ('geschichte', 'Geschichte',
     'Drei Jahrtausende, ihre Bauwerke, ihre Götter und ihre Schrift.'),
    ('meer', 'Meer und Küste',
     'Warum das Wasser hier salzig, warm und klar ist und was daraus für das Riff folgt.'),
    ('wueste-fluss', 'Wüste und Fluss',
     'Das andere Ägypten: Trockentäler, Oasen und der Nil.'),
]

EINTRAEGE = [
    # ---------------------------------------------------------------- Meer
    {
        'slug': 'rotes-meer',
        'thema': 'meer',
        'titel': 'Das Rote Meer',
        'seitentitel': 'Rotes Meer: Salzgehalt, Wärme und Riffe vor Hurghada',
        'desc': 'Warum das Rote Meer salziger und wärmer ist als die Ozeane, warum das Riff direkt am Strand beginnt und was das für Schnorcheln und Bootstouren bedeutet.',
        'teaser': 'Warum das Meer hier salziger und wärmer ist als anderswo und warum das Riff direkt am Strand beginnt.',
        'lesezeit': 6,
        'intro': [
            'Das Rote Meer ist ein schmales Nebenmeer des Indischen Ozeans. Auf der einen Seite liegt die ägyptische Küste, auf der anderen die Arabische Halbinsel. Von Sues im Norden bis zur Meerenge Bab al-Mandab im Süden sind es rund 2.240 Kilometer; an der breitesten Stelle misst es 355 Kilometer, und im zentralen Becken liegt der Grund 3.040 Meter unter der Oberfläche.',
            'Für einen Urlaub in Hurghada oder Marsa Alam sind drei Eigenschaften wichtig: Das Wasser ist salziger als in den Ozeanen, es ist wärmer, und es ist sehr klar. Daraus folgt fast alles, was Gäste hier erleben: das Riff direkt vor dem Hotel, das Schnorcheln ohne Boot und die Sicht unter Wasser.',
        ],
        'fakten': [
            ('Länge', 'rund 2.240 km von Sues bis Bab al-Mandab'),
            ('Breite', 'bis 355 km, an der Meerenge im Süden 29 km'),
            ('Tiefe', 'bis 3.040 m im zentralen Becken'),
            ('Salzgehalt', 'rund 4,2 Prozent, gegen etwa 3,5 Prozent in den Ozeanen'),
            ('Tidenhub', 'etwa ein halber bis ein Meter'),
            ('Wasser', 'bei Marsa Alam im Jahr etwa 22 bis 29 Grad'),
        ],
        'abschnitte': [
            ('Warum das Wasser so salzig ist', [
                'Das Rote Meer hat nur eine Verbindung zum offenen Ozean: die Meerenge Bab al-Mandab am südlichen Ende. Dort ist die Passage 29 Kilometer breit, und der Meeresboden liegt nur 130 Meter unter dem Wasserspiegel. Über diese Schwelle fließt wenig Wasser nach, während über dem Meer das ganze Jahr die Sonne das Wasser verdunstet. Weil außerdem kein dauerhaft wasserführender Fluss hineinmündet, bleibt das Salz im Becken.',
                'Der Salzgehalt liegt deshalb bei rund 4,2 Prozent, in den Ozeanen sind es etwa 3,5 Prozent. Für Gäste heißt das: Nach dem Baden bleibt Salz auf der Haut, und der Auftrieb im Wasser ist etwas größer als in der Nordsee.',
            ]),
            ('Warum das Riff direkt am Strand beginnt', [
                'Vor Hurghada und Marsa Alam fällt der Meeresboden langsam ab. Korallen brauchen Licht, deshalb wachsen sie nur in den oberen Metern. Weil das Wasser kaum Schwebstoffe enthält, reicht das Licht weit hinunter. So entstehen Saumriffe wenige Dutzend bis einige Hundert Meter vor der Küste.',
                'Der Tidenhub ist klein, ein halber bis ein Meter. Deshalb steht der Riffkamm bei Ebbe oft knapp unter der Oberfläche und liegt an manchen Stellen trocken. Wer vom Strand aus schnorchelt, sollte bei Niedrigwasser nicht über den Riffkamm laufen, sondern darüber schwimmen.',
            ]),
            ('Was das für einen Tag auf dem Boot bedeutet', [
                'Weil das Riff nah liegt, sind die Wege kurz. Ein Schnorchelstopp ist in wenigen Minuten erreicht, und die Rückfahrt dauert selten lange. Was den Tag trotzdem verschieben kann, ist der Wind: Bei starkem Wind und hohen Wellen entscheidet die Küstenwache, ob ein Boot auslaufen darf. Fällt die Fahrt aus, verschieben wir sie oder Sie bekommen Ihr Geld zurück.',
                'Nehmen Sie Wasser mit, dazu ein Handtuch und etwas gegen die Sonne. Wer empfindlich ist, schwimmt mit Weste; auf unseren Booten ist sie an Bord.',
                'Unter Deck liegt der Maschinenraum, in dem der Motor steht. Für Gäste ist er gesperrt: Dort ist es eng und laut, und die Crew hört von dort, ob alles läuft. Was Sie vom Boot sehen sollen, liegt oben.',
            ]),
            ('Woher der Name kommt', [
                'Für den Namen gibt es mehrere Erklärungen. Eine führt ihn auf rötliche Berge und Sande am Westufer zurück, eine andere auf rote Algen, die zeitweise im Wasser treiben. Gesichert ist keine davon, und keine der Erklärungen ändert etwas am Wasser.',
            ]),
        ],
        'touren': [
            ('/schnorchelausfluege-hurghada.html', 'Schnorchelausflüge ab Hurghada', 'Riffstopps mit Boot, Ausrüstung an Bord'),
            ('/bootstouren-inseln-hurghada.html', 'Bootstouren und Inseln', 'Alle Bootstouren mit Zielen und Ablauf'),
            ('/tauchen-padi-hurghada.html', 'Tauchen und PADI', 'Vom Schnuppertauchen bis zum Kurs'),
        ],
        'verwandt': ['korallenriff', 'hurghada-stadtteile', 'wueste-und-wadi'],
    },
    {
        'slug': 'korallenriff',
        'thema': 'meer',
        'titel': 'Korallenriff',
        'seitentitel': 'Korallenriff im Roten Meer: was es ist und wie Sie es schonen',
        'desc': 'Was ein Korallenriff ist, warum es im Roten Meer direkt vor der Küste wächst, was Sie beim Schnorcheln beachten sollten und welche Fische Sie sehen.',
        'teaser': 'Was ein Riff ist, warum es hier direkt am Ufer wächst und wie Sie es im Wasser nicht beschädigen.',
        'lesezeit': 6,
        'intro': [
            'Ein Korallenriff sieht aus wie Stein und ist keiner. Es besteht aus den Kalkskeletten von Korallenpolypen, kleinen Tieren, die in Kolonien leben. Jeder Polyp baut eine eigene Kammer, und über lange Zeit entsteht daraus ein Bauwerk, das Wellen aushält und Fischen Wohnraum gibt.',
            'Im Roten Meer wächst dieses Bauwerk direkt vor der Küste. Deshalb reicht hier eine Maske, um ein Riff zu sehen, während man in anderen Meeren erst mit dem Boot hinausfahren muss.',
        ],
        'fakten': [
            ('Was es ist', 'Kolonien von Korallenpolypen mit Kalkskelett'),
            ('Warum es hier wächst', 'warmes, klares, flaches Wasser mit viel Licht'),
            ('Wo', 'als Saumriff wenige Dutzend bis einige Hundert Meter vor der Küste'),
            ('Wachstum', 'sehr langsam, in Jahrzehnten statt in Jahren'),
            ('Im Wasser', 'nicht anfassen, nicht darauf stehen, nichts mitnehmen'),
        ],
        'abschnitte': [
            ('Tiere, die wie Steine aussehen', [
                'Korallen sind mit Quallen und Anemonen verwandt. In ihrem Gewebe leben einzellige Algen, die mit dem Licht Photosynthese machen und den Polypen mit Nährstoffen versorgen. Diese Algen brauchen Licht, deshalb wachsen riffbildende Korallen nur in klarem, flachem Wasser. Trübes Wasser oder zu warmes Wasser vertreibt sie, und dann bleicht die Kolonie aus.',
                'Weil die Algen Licht brauchen, ist die Wassertiefe die Grenze. In größeren Tiefen wird das Licht zu wenig, dort wachsen keine Riffe mehr.',
            ]),
            ('Warum das Riff am Strand liegt', [
                'Vor der Küste von Hurghada und Marsa Alam fällt der Grund flach ab, und das Wasser ist arm an Schwebstoffen. So kann das Riff nahe am Ufer wachsen, oft nur ein paar Schwimmzüge vom Strand entfernt. Bei Makadi Bay und in der Bucht von Sharm El Naga liegt das Hausriff direkt vor den Hotels.',
                'Ein Saumriff hat einen Aufbau: innen eine Lagune, oben ein Riffkamm, außen eine Wand, die steil abfällt. Am Kamm bricht die Welle, dort ist das Wasser flach; an der Wand beginnt die Tiefe.',
            ]),
            ('Was das Riff nicht verträgt', [
                'Korallen sind empfindlich. Sie brechen, wenn man sich abstützt, und sie sterben ab, wenn Sand auf ihnen liegen bleibt. Deshalb: nicht anfassen, nicht auf dem Riff stehen, nichts abbrechen, keine Fische füttern. Wer unsicher schwimmt, nimmt eine Schwimmweste; auf unseren Booten ist sie an Bord.',
                'Auch Anker beschädigen Riffe. Wer mit dem eigenen Boot kommt, macht an einer Boje fest, statt zu ankern.',
            ]),
            ('Was Sie sehen', [
                'Im Roten Meer leben Doktorfische, Papageifische, Riffbarsche, Kaiserfische und Muränen, dazu gelegentlich Schildkröten. Manche Arten kommen nur hier vor. Garantien gibt es keine: Das Riff ist kein Aquarium, und wer einen bestimmten Fisch sehen will, sollte das vorher wissen.',
                'Wer nicht ins Wasser will, sieht das Riff vom Glasbodenboot aus. Für Gäste, die nicht schwimmen können, ist das oft der angenehmere Weg.',
            ]),
        ],
        'touren': [
            ('/schnorchelausfluege-hurghada.html', 'Schnorchelausflüge ab Hurghada', 'Riffstopps mit Maske, Flossen und Weste'),
            ('/glasbodenboot-hurghada.html', 'Glasbodenboot', 'Das Riff ansehen, ohne nass zu werden'),
            ('/tauchen-padi-hurghada.html', 'Tauchen und PADI', 'Vom Schnuppertauchen bis zum Kurs'),
        ],
        'verwandt': ['rotes-meer', 'hurghada-stadtteile', 'wueste-und-wadi'],
    },
    # ---------------------------------------------------------------- Wueste
    {
        'slug': 'wueste-und-wadi',
        'thema': 'wueste-fluss',
        'titel': 'Die Wüste und ihre Wadis',
        'seitentitel': 'Wüste in Ägypten: Arabische Wüste, Wadis und Oasen',
        'desc': 'Zwischen Nil und Rotem Meer liegt die Arabische Wüste mit ihren Trockentälern. Was ein Wadi ist und warum Wüstentouren früh starten.',
        'teaser': 'Zwischen Nil und Rotem Meer liegt eine Gebirgswüste mit Trockentälern. Was ein Wadi ist und warum Touren früh starten.',
        'lesezeit': 6,
        'intro': [
            'Ägypten ist fast ganz Wüste. Nur ein schmaler Streifen am Nil und das Delta im Norden sind grün, dort lebt der größte Teil der Bevölkerung. Zwischen dem Fluss und dem Roten Meer liegt die Arabische Wüste, die auch Ostwüste heißt: ein Gebirgsland aus Kalkstein und Sandstein, das bis an die Küste reicht.',
            'Durch dieses Gebirge ziehen sich Wadis, Trockentäler, die die meiste Zeit leer sind und nur nach Regen Wasser führen. Wer eine Wüstentour bucht, fährt meist durch solche Täler.',
        ],
        'fakten': [
            ('Arabische Wüste', 'zwischen Nil und Rotem Meer, gebirgig'),
            ('Westwüste', 'Hochebene westlich des Nils, mit fünf großen Oasen'),
            ('Wadi', 'Trockental, führt nur nach Regen Wasser'),
            ('Oasen', 'Siwa, Bahariya, Farafra, Dakhla und Kharga'),
            ('Nationalpark', 'Wadi el Gemal südlich von Marsa Alam'),
        ],
        'abschnitte': [
            ('Zwei Wüsten, nicht eine', [
                'Wer von Hurghada aus nach Westen schaut, sieht die Arabische Wüste: Berge, Geröll und Sand in den Tälern. Westlich des Nils beginnt die Westwüste, eine weite Hochebene mit Sandmeeren und fünf großen Oasen: Siwa, Bahariya, Farafra, Dakhla und Kharga. Die Weiße Wüste bei Farafra ist für ihre Kalksteinformationen bekannt.',
                'Die beiden Wüsten sind unterschiedlich zu erreichen. Die Arabische Wüste liegt direkt hinter Hurghada und Makadi Bay, die Westwüste erreicht man über Kairo oder über das Niltal, meist auf mehrtägigen Touren.',
            ]),
            ('Was ein Wadi ist', [
                'Ein Wadi ist ein Tal, das ein Fluss gegraben hat, der nur selten fließt. In den meisten Monaten ist der Grund trocken, mit Kies, Fels und ein paar Akazien. Fällt im Gebirge Regen, sammelt sich das Wasser in den Tälern und schießt in kurzer Zeit abwärts. Solche Sturzfluten sind selten, aber gefährlich, weil sie ohne Vorwarnung kommen.',
                'Für die Menschen in der Wüste war das Wasser trotzdem lebenswichtig: In den Wadis liegen die Brunnen, an denen Karawanen Halt machten. Der Wadi el Gemal südlich von Marsa Alam ist heute ein Nationalpark, mit Mangroven an der Mündung und Gazellen im Tal.',
            ]),
            ('Warum Wüstentouren früh starten', [
                'Die Hitze ist der Grund. Im Sommer werden es am Nachmittag deutlich über 35 Grad, im Landesinneren auch über 40, und Schatten gibt es nur an wenigen Stellen. Deshalb beginnt eine Wüstentour früh, oft vor Sonnenaufgang, und endet am frühen Nachmittag. Das gilt auch für Quad- und Jeepsafaris.',
                'Am angenehmsten sind die Monate von Oktober bis April. Im Sommer fährt man besser am frühen Morgen oder am späten Nachmittag.',
            ]),
            ('Was Sie in der Wüste beachten sollten', [
                'Nehmen Sie Wasser mit, mehr als Sie denken. Tragen Sie geschlossene Schuhe, weil Sand heiß wird und Geröll scharf ist. Bleiben Sie bei der Gruppe: In den Tälern sieht jeder Hügel gleich aus, und ohne Wegmarken ist die Orientierung schnell weg. Handyempfang gibt es nicht überall.',
                'Wer Menschen fotografieren will, fragt vorher. Wer im Wadi arbeitet, ist keine Kulisse.',
            ]),
        ],
        'touren': [
            ('/wuestensafaris-hurghada.html', 'Wüstensafaris ab Hurghada', 'Quad, Buggy, Jeep und Kamel im Vergleich'),
            ('/um-dalfa-jeep-safari.html', 'Jeep-Safari nach Om Dalfa', 'Mit dem Jeep durch die Täler, Tee im Zelt'),
            ('/quad-ausflug.html', 'Quad-Touren ab Hurghada', 'Geführte Strecken mit Helm'),
            ('/wadi-el-gemal-marsa-alam.html', 'Wadi el Gemal', 'Der Nationalpark südlich von Marsa Alam'),
        ],
        'verwandt': ['beduinen', 'rotes-meer', 'hurghada-stadtteile'],
    },
]

EINTRAEGE += [
    # ---------------------------------------------------------------- Land und Leute
    {
        'slug': 'beduinen',
        'thema': 'land-leute',
        'titel': 'Beduinen am Roten Meer',
        'seitentitel': 'Beduinen am Roten Meer: die Ababda und ihr Leben in der Wüste',
        'desc': 'Die Ababda leben seit Generationen in der Wüste zwischen Nil und Rotem Meer. Was ihre Lebensweise ausmacht, woher sie kommen und wie Gäste ihnen begegnen.',
        'teaser': 'Die Ababda leben seit Generationen zwischen Nil und Rotem Meer. Was ihre Lebensweise ausmacht.',
        'lesezeit': 5,
        'intro': [
            'In der Wüste zwischen dem Nil und dem Roten Meer leben Beduinen, die älter sind als der Tourismus an dieser Küste. Zu ihnen gehören die Ababda, ein Teil der Beja, deren Gebiet vom Suezkanal bis in den Sudan reicht.',
            'Früher führten sie Karawanen durch die Wüste, heute arbeiten viele von ihnen an der Küste, in Hotels, als Fahrer oder als Führer auf Wüstentouren. Wer auf einer Safari einen Tee im Zelt bekommt, sitzt meist bei einer Familie aus dieser Region.',
        ],
        'fakten': [
            ('Stamm', 'Ababda, ein Teil der Beja'),
            ('Gebiet', 'vom Suezkanal bis in den Sudan'),
            ('Heute', 'die Mehrheit lebt an der Küste des Roten Meeres und in Assuan'),
            ('Sprache', 'Bedawi, dazu Arabisch'),
            ('Musik', 'die fünfsaitige tanbura'),
        ],
        'abschnitte': [
            ('Wer die Ababda sind', [
                'Die Ababda gehören zu den Beja, einer Gruppe von Völkern, die im Osten Afrikas zwischen Nil und Rotem Meer leben. Ihre Sprache ist Bedawi, daneben sprechen sie Arabisch. Früher waren sie als Karawanenführer bekannt, weil sie die Brunnen und Pässe der Wüste kannten.',
                'Ihre Musik ist die tanbura, eine Leier mit fünf Saiten. Wer auf einer Wüstentour abends Musik hört, hört oft dieses Instrument.',
            ]),
            ('Leben zwischen Wüste und Küste', [
                'Die Wüste ist in den letzten Jahrzehnten trockener geworden. Viele Quellen, die früher ganzjährig Wasser führten, sind versiegt. Deshalb sind die meisten Ababda sesshaft geworden, an der Küste oder im Niltal. Vieh wird noch gehalten, aber nicht mehr als einzige Lebensgrundlage.',
                'Geblieben ist die Gastfreundschaft. Wer in ein Zelt kommt, bekommt Tee, meist sehr süß, und wird gefragt, woher er kommt.',
            ]),
            ('Tee, Fotos und Respekt', [
                'Ein Foto von Menschen macht man nicht einfach. Fragen Sie vorher, am besten mit einer Geste auf die Kamera, und ein Nein ist ein Nein. Für Handreichungen gibt es Bakschisch, das Trinkgeld, das in Ägypten üblich ist.',
                'Wer mehr über das Leben in der Wüste erfahren will, kann einen Tag mit einer Familie buchen. Dort wird Brot gebacken und Henna gemalt, und abends sieht man den Sternenhimmel ohne Stadtlicht.',
            ]),
            ('Was auf unseren Touren davon vorkommt', [
                'Auf den Jeep- und Quad-Touren gibt es einen Halt bei einer Beduinenfamilie oder in einem Zelt, mit Tee. Im Ablauf der Tour steht, wo der Halt liegt und wie lange er dauert. Wer tiefer einsteigen will, bucht den Tag bei einer Familie.',
            ]),
        ],
        'touren': [
            ('/beduine-fuer-einen-tag-hurghada.html', 'Beduine für einen Tag', 'Handwerk, Henna und ein Abend unter Sternen'),
            ('/um-dalfa-jeep-safari.html', 'Jeep-Safari nach Om Dalfa', 'Durch die Täler, mit Tee im Zelt'),
            ('/kamelritt.html', 'Kamelritt', 'Kurze Strecke auf dem Dromedar'),
        ],
        'verwandt': ['wueste-und-wadi', 'hurghada-stadtteile', 'essen-in-aegypten'],
    },
    {
        'slug': 'hurghada-stadtteile',
        'thema': 'land-leute',
        'titel': 'Hurghada: Dahar, Sekalla und die Marina',
        'seitentitel': 'Hurghada: Dahar, Sekalla, Marina und die Hotelküste',
        'desc': 'Wo Hurghada seinen alten Kern hat, wo die Läden und Werkstätten sind und wo die Boote liegen: die Viertel der Stadt und was sie unterscheidet.',
        'teaser': 'Wo Hurghada alt ist, wo die Läden sind und wo die Boote liegen: die Viertel der Stadt.',
        'lesezeit': 5,
        'intro': [
            'Hurghada ist die Hauptstadt des Gouvernements Rotes Meer und mit rund 215.000 Einwohnern die größte Stadt an der Küste. Für Gäste sieht die Stadt oft wie eine einzige Hotelzeile aus. Tatsächlich besteht sie aus mehreren Teilen mit sehr unterschiedlichem Charakter.',
            'Wer die Viertel kennt, weiß, wo man das alte Hurghada sieht, wo man einkauft und wo die Boote für die Touren liegen.',
        ],
        'fakten': [
            ('Einwohner', 'rund 215.000, Stand 2023'),
            ('Dahar', 'der ursprüngliche Kern, früher Verwaltung der Erdölfelder am Golf von Sues'),
            ('Sekalla', 'Läden, Werkstätten und Restaurants, nah am Flughafen'),
            ('Marina', 'Hafen mit Booten und Promenade'),
            ('El Gouna', '22 km nördlich, in den 1980er Jahren angelegt'),
            ('Hotelküste', 'zieht sich rund 30 km an der Küste entlang'),
        ],
        'abschnitte': [
            ('Dahar: der alte Kern', [
                'Dahar ist der Teil, der vor dem Tourismus da war. Hier saß die Verwaltung für die Erdölfelder am Golf von Sues, und hier sieht man bis heute das Alltagsleben: Märkte, Werkstätten, kleine Restaurants, Moscheen.',
                'Wer Hurghada ohne Hotelanlage sehen will, fährt nach Dahar. Der Verkehr ist dicht, die Straßen sind eng, und genau das ist der Unterschied zur Hotelzeile.',
            ]),
            ('Sekalla: Läden und Werkstätten', [
                'Sekalla liegt näher am Flughafen und ist der Teil, in dem Gäste am ehesten einkaufen. Hier gibt es Geschäfte, Straßenstände und Restaurants, und hier sieht man, wie die Stadt außerhalb der Hotels funktioniert.',
                'Der Name kommt im Alltag in verschiedenen Schreibweisen vor: Sekalla, Sigala, El Sekalla. Gemeint ist derselbe Stadtteil.',
            ]),
            ('Die Marina und der Hafen', [
                'Die Marina ist der neue Hafen mit Promenade, Restaurants und den Booten, die zu den Inseltouren ablegen. Von hier starten viele Fahrten nach Orange Bay, Giftun und zur Sandbank.',
                'Wer eine Bootstour bucht, wird meist am Hotel abgeholt; die Fahrt zum Hafen gehört dazu.',
            ]),
            ('Nördlich und südlich: die Hotelküste', [
                'Die Hotelküste zieht sich rund 30 Kilometer entlang. Im Norden liegt El Gouna, das in den 1980er Jahren als Ferienort mit Lagunen angelegt wurde. Südlich folgen Sahl Hasheesh, Makadi Bay und weiter Soma Bay.',
                'Für Gäste heißt das: Die Entfernung zum Hafen und zum Zentrum hängt vom Hotel ab. Bei der Buchung einer Tour nennen wir die Abholzeit, und die richtet sich nach der Lage des Hotels.',
            ]),
        ],
        'touren': [
            ('/stadtrundfahrt-hurghada-privat.html', 'Stadtrundfahrt Hurghada privat', 'Dahar, Sekalla und die Marina mit eigenem Fahrer'),
            ('/stadtfuehrung-hurghada.html', 'Stadtführung Hurghada', 'Zu Fuß durch den alten Kern'),
            ('/bootstouren-inseln-hurghada.html', 'Bootstouren und Inseln', 'Ab Marina zu den Inseln'),
            ('/hurghada-ausfluege.html', 'Ausflüge ab Hurghada', 'Alle Touren von hier aus'),
        ],
        'verwandt': ['rotes-meer', 'essen-in-aegypten', 'beduinen'],
    },
    {
        'slug': 'essen-in-aegypten',
        'thema': 'land-leute',
        'titel': 'Essen in Ägypten',
        'seitentitel': 'Essen in Ägypten: Kuschari, Ful und Tee mit Minze',
        'desc': "Was in Ägypten auf den Tisch kommt: Kuschari, Ful, Ta'meya, Mahshi, Karkade und Tee. Was Sie probieren sollten und was Gäste über das Essen wissen wollen.",
        'teaser': "Kuschari, Ful, Ta'meya und Tee mit Minze: was in Ägypten auf den Tisch kommt.",
        'lesezeit': 5,
        'intro': [
            'Die ägyptische Küche ist einfach, sättigend und günstig. Sie besteht aus Getreide, Hülsenfrüchten und Gemüse, gewürzt wird mit Knoblauch, Essig, Kreuzkümmel und Chili. Fleisch gibt es, aber nicht jeden Tag.',
            'Wer im Hotel isst, bekommt davon wenig mit. Ein Gang durch Sekalla oder Dahar zeigt, was die Ägypter selbst essen.',
        ],
        'fakten': [
            ('Nationalgericht', 'Kuschari, seit 2025 auf der UNESCO-Liste des immateriellen Kulturerbes'),
            ('Frühstück', "Ful und Ta'meya mit Baladi-Brot"),
            ('Getränke', 'Tee mit Minze, Karkade, türkischer Kaffee'),
            ('Vegetarisch', 'viele Gerichte sind es von sich aus'),
        ],
        'abschnitte': [
            ('Kuschari: das Gericht, das jeder kennt', [
                'Kuschari besteht aus Linsen, Reis und kleinen Nudeln, dazu Kichererbsen, Tomatensauce, Essig, Knoblauch und Röstzwiebeln. Es ist vegetarisch, sehr sättigend und billig; es gibt Garküchen, die nichts anderes anbieten.',
                'Gegessen wird es in Schichten: unten die Nudeln, dann Reis und Linsen, oben die Sauce und die Zwiebeln. Wer es probiert, versteht, warum es als Nationalgericht gilt.',
            ]),
            ("Frühstück: Ful und Ta'meya", [
                "Ful sind dicke Bohnen, die über Nacht gegart und mit Öl, Kreuzkümmel und Zitrone zu einem Brei zerdrückt werden. Dazu kommt Baladi-Brot, das flache Landbrot. Ta'meya sind Bällchen aus dicken Bohnen, nicht aus Kichererbsen wie der levantinische Falafel.",
                'Wer morgens früh unterwegs ist, sieht die Garküchen, in denen das Frühstück vorbereitet wird. Es kostet wenig und macht lange satt.',
            ]),
            ('Getränke: Tee, Karkade, Kaffee', [
                'Tee wird schwarz und sehr süß getrunken, oft mit Minze. Karkade ist ein Hibiskustee, der warm oder kalt serviert wird. Kaffee wird türkisch gekocht, stark und in kleinen Tassen, oft mit Kardamom.',
                'Wasser trinken Gäste am besten aus Flaschen. In den Hotels ist es kein Thema, unterwegs schon.',
            ]),
            ('Mahshi und Molokhia', [
                'Mahshi ist gefülltes Gemüse: Weinblätter, Paprika, Zucchini und Auberginen, gefüllt mit Reis und Kräutern. Molokhia ist eine grüne Suppe aus Juteblättern, die mit Hähnchen gegessen wird; sie ist zähflüssig und für viele Gäste gewöhnungsbedürftig.',
                'Beides findet man eher in einfachen Restaurants als an Hotelbuffets, und beides ist Alltagsküche, keine Festtagsküche.',
            ]),
        ],
        'touren_titel': 'Touren in die Stadt',
        'touren': [
            ('/stadtfuehrung-hurghada.html', 'Stadtführung Hurghada', 'Zu Fuß durch Sekalla und Dahar'),
            ('/stadtrundfahrt-hurghada-privat.html', 'Stadtrundfahrt Hurghada privat', 'Mit Fahrer durch die Viertel'),
        ],
        'verwandt': ['hurghada-stadtteile', 'beduinen', 'wueste-und-wadi'],
    },
    # ---------------------------------------------------------------- Geschichte
    {
        'slug': 'epochen-altes-aegypten',
        'thema': 'geschichte',
        'titel': 'Epochen des alten Ägypten',
        'seitentitel': 'Epochen des alten Ägypten: von den Pyramiden bis Kleopatra',
        'desc': 'Die Geschichte des alten Ägypten in Reihenfolge: Altes, Mittleres und Neues Reich, die Ptolemäer und das Ende der Eigenstaatlichkeit.',
        'teaser': 'Drei Jahrtausende in Reihenfolge: was wann gebaut wurde und was davon in Luxor und Kairo steht.',
        'lesezeit': 6,
        'intro': [
            'Die Geschichte des alten Ägypten beginnt mit der Vereinigung von Ober- und Unterägypten um 3100 vor Christus und endet mit dem Tod Kleopatras 30 vor Christus. Dazwischen liegen fast dreitausend Jahre, in denen Pharaonen regierten.',
            'Wer nach Luxor oder Kairo fährt, sieht Bauwerke aus verschiedenen Abschnitten dieser Zeit. Die Reihenfolge hilft, sie auseinanderzuhalten.',
        ],
        'fakten': [
            ('um 3100 v. Chr.', 'Ober- und Unterägypten werden vereint'),
            ('Altes Reich', 'um 2700 bis 2200 v. Chr., Zeit der großen Pyramiden'),
            ('Mittleres Reich', 'um 2055 bis 1650 v. Chr.'),
            ('Neues Reich', 'um 1550 bis 1069 v. Chr., Zeit von Karnak, Luxor und dem Tal der Könige'),
            ('332 v. Chr.', 'Alexander der Große erobert Ägypten'),
            ('30 v. Chr.', 'mit Kleopatra endet die Eigenstaatlichkeit, Ägypten wird römisch'),
        ],
        'abschnitte': [
            ('Warum die Reihenfolge wichtig ist', [
                'Die Pyramiden von Gizeh sind älter als die Tempel von Luxor, und zwar um mehr als tausend Jahre. Zwischen dem Alten Reich, in dem die Pyramiden entstanden, und dem Neuen Reich, in dem Karnak und das Tal der Könige gebaut wurden, lag eine Zeit des Zerfalls und der Fremdherrschaft.',
                'Wenn Sie die Bauwerke in der richtigen Reihenfolge sehen, ergibt sich daraus eine Geschichte: Erst bauen die Könige für ihr Leben nach dem Tod riesige Grabmäler, später verlegen sie ihre Gräber in ein verstecktes Tal und bauen stattdessen Tempel für die Götter.',
            ]),
            ('Was aus welcher Zeit stammt', [
                'Altes Reich: die Pyramiden von Gizeh mit der Sphinx, die Stufenpyramide von Sakkara. Mittleres Reich: weniger bekannte Bauwerke, viele davon schlecht erhalten. Neues Reich: Karnak, der Luxor-Tempel, das Tal der Könige, die Tempel von Abu Simbel und der Terrassentempel der Hatschepsut.',
                'Ptolemäerzeit: Tempel wie Dendera, Edfu und Philae, oft besser erhalten als die älteren, weil sie später gebaut wurden. Römische Zeit: Bauten in Alexandria und an anderen Orten, dazu Obelisken, von denen einige heute in Europa stehen.',
            ]),
            ('Wie man sich die Namen merkt', [
                'Die Einteilung in Altes, Mittleres und Neues Reich stammt von Gelehrten des 19. Jahrhunderts, nicht von den Ägyptern selbst. Sie ist eine Krücke, aber eine nützliche: Sie ordnet drei Jahrtausende in drei Abschnitte.',
                'Wer die Königsnamen hört, kann sie meist an einem Bauwerk festmachen: Ramses II. steht in Abu Simbel, Hatschepsut in Deir el-Bahari, Thutmosis III. in Karnak.',
            ]),
            ('Wer das heute erforscht und wer führt', [
                'Was wir über das alte Ägypten wissen, steht in Grabungen, Tempeltexten und Papyri. Wer daran arbeitet, ist Ägyptologe: Er hat das Fach studiert und liest die Quellen in Hieroglyphen, Demotisch oder Griechisch. Ausgrabungen im Land werden von der Altertümerverwaltung genehmigt und begleitet.',
                'Führen ist etwas anderes. In Ägypten führt nur, wer eine Lizenz des Tourismusministeriums hat; die Sprache der Betreuung wird bei der Buchung bestätigt. Ein Ägyptologe ohne Lizenz ist kein Reiseleiter, und ein Reiseleiter ohne Studium ist kein Ägyptologe.',
            ]),
            ('Was nach den Pharaonen kam', [
                'Mit Kleopatra endet 30 vor Christus die letzte Dynastie, Ägypten wird römische Provinz. Im 7. Jahrhundert erobern arabische Heere das Land, Kairo wird Hauptstadt, und die islamische Zeit beginnt.',
                'Aus ihr stammen die Moscheen und die Altstadt von Kairo, die heute neben den Pyramiden stehen. Beides gehört zu einer Reise nach Ägypten, auch wenn es Jahrtausende auseinanderliegt.',
            ]),
        ],
        'touren': [
            ('/karnak-tempel-luxor.html', 'Karnak und Luxor', 'Die Tempel des Neuen Reiches'),
            ('/kairo-ausflug-pyramiden-grand-museum.html', 'Kairo: Pyramiden und Grand Museum', 'Altes Reich und die neue Sammlung'),
            ('/assuan-und-abu-simbel-von-hurghada.html', 'Assuan und Abu Simbel', 'Ramses II. und der Nassersee'),
            ('/dendera-tempel-hurghada.html', 'Dendera', 'Der Tempel aus der Ptolemäerzeit'),
        ],
        'verwandt': ['goetter-altes-aegypten', 'hieroglyphen', 'nil'],
    },
    {
        'slug': 'goetter-altes-aegypten',
        'thema': 'geschichte',
        'titel': 'Götter des alten Ägypten',
        'seitentitel': 'Götter des alten Ägypten: Ra, Osiris, Isis und Horus',
        'desc': 'Wer im alten Ägypten wofür stand: Ra, Osiris, Isis, Horus, Anubis, Amun und andere, und wo Sie diese Götter an Tempelwänden sehen.',
        'teaser': 'Ra, Osiris, Isis, Horus, Anubis: wer wofür stand und wo Sie diese Götter an Tempelwänden sehen.',
        'lesezeit': 6,
        'intro': [
            'Die Ägypter verehrten nicht einen Gott, sondern viele. Manche waren an einen Ort gebunden, andere an ein Naturphänomen: die Sonne, den Nil, den Tod. Im Lauf der Jahrtausende wurden Götter zusammengelegt, umbenannt und in anderen Städten anders verehrt.',
            'An den Tempelwänden in Luxor, Dendera und Abu Simbel stehen ihre Namen und Bilder. Wer die wichtigsten kennt, versteht die Reliefs besser.',
        ],
        'fakten': [
            ('Ra', 'Sonnengott, in Heliopolis verehrt'),
            ('Osiris', 'Gott der Toten und der Wiedergeburt, in Abydos verehrt'),
            ('Isis', 'Frau des Osiris, Mutter des Horus, Tempel auf Philae'),
            ('Horus', 'Falke, steht für das Königtum'),
            ('Anubis', 'Schakal, zuständig für die Einbalsamierung'),
            ('Amun', 'Stadtgott von Theben, mit Ra zu Amun-Ra verbunden'),
        ],
        'abschnitte': [
            ('Kein einheitlicher Götterhimmel', [
                'Ägypten war kein Land mit einer Kirche. Jede Stadt hatte ihre Götter, und wer die Macht hatte, brachte seinen Gott mit. Amun wurde in Theben zum Reichsgott, als Theben Hauptstadt wurde. Später verschmolz er mit Ra zu Amun-Ra.',
                'Deshalb finden Sie in Karnak andere Namen als in Dendera. Das ist kein Widerspruch, sondern der Normalfall.',
            ]),
            ('Wer wofür steht', [
                ('table', [
                    ('Ra', 'Sonne, Schöpfer, in Heliopolis zu Hause'),
                    ('Osiris', 'Tod und Wiedergeburt, Herrscher der Unterwelt, Abydos'),
                    ('Isis', 'Zauberei und Mutterschaft, Frau des Osiris, Philae'),
                    ('Horus', 'Falke und Königtum, der Pharao ist sein irdisches Abbild'),
                    ('Anubis', 'Schakal, Wächter der Einbalsamierung'),
                    ('Thot', 'Schrift, Rechnen und Mond, in Hermopolis verehrt'),
                    ('Sobek', 'Krokodil, Herr der Wasser, Kom Ombo'),
                    ('Hathor', 'Kuh, Liebe, Musik und Freude, Dendera'),
                    ('Maat', 'Wahrheit und Ordnung, Tochter des Ra'),
                ]),
                'Diese Liste ist eine Auswahl. Wer die Reliefs liest, findet Dutzende weitere Namen, und manche davon stehen nur an einem einzigen Ort.',
            ]),
            ('Was an den Wänden steht', [
                'Tempelwände zeigen keine Bildergeschichten, sondern Rituale: Der König bringt einem Gott ein Opfer dar, und der Gott antwortet mit einem Segen. Die Namen stehen in Hieroglyphen daneben, bei Königen in einer Kartusche.',
                'Wer die Götter an ihren Attributen erkennt, kann die Szenen lesen: Falke, Schakal, Kuh, Krokodil, Feder. Jedes Attribut sagt, wer gemeint ist.',
            ]),
            ('Wo Sie sie sehen', [
                'In Karnak und im Luxor-Tempel, in Dendera, in Abu Simbel und in den Museen von Kairo. Im Grand Egyptian Museum stehen die großen Statuen, im Ägyptischen Museum am Tahrir-Platz die Funde aus den Gräbern.',
            ]),
        ],
        'touren': [
            ('/karnak-tempel-luxor.html', 'Karnak und Luxor', 'Amun-Ra und die Tempel von Theben'),
            ('/dendera-tempel-hurghada.html', 'Dendera', 'Hathor und die Decke mit den Himmelsbildern'),
            ('/assuan-und-abu-simbel-von-hurghada.html', 'Assuan und Abu Simbel', 'Ramses II. und die großen Götterstatuen'),
            ('/dasgrandegyptianmuseum.html', 'Grand Egyptian Museum', 'Die Sammlung am Fuß der Pyramiden'),
        ],
        'verwandt': ['epochen-altes-aegypten', 'hieroglyphen', 'nil'],
    },
    {
        'slug': 'hieroglyphen',
        'thema': 'geschichte',
        'titel': 'Hieroglyphen',
        'seitentitel': 'Hieroglyphen: wie die ägyptische Schrift funktioniert',
        'desc': 'Bildzeichen, die Laute und Wörter zugleich sein können: wie Hieroglyphen gelesen werden, was eine Kartusche ist und wie Champollion die Schrift entschlüsselte.',
        'teaser': 'Bildzeichen, die Laute und Wörter zugleich sein können: wie die Schrift funktioniert und entschlüsselt wurde.',
        'lesezeit': 5,
        'intro': [
            'Hieroglyphen sind Bildzeichen, aber keine Bilderrätsel. Ein Zeichen kann für einen Laut stehen, für ein ganzes Wort oder für die Bedeutung eines Wortes, das mit anderen Zeichen geschrieben ist. Wer die Regeln kennt, kann sie lesen.',
            'Die Ägypter nannten sie die Schrift der Götter. Geschrieben wurde auf Stein, auf Papyrus und auf Holz; die Zeichen an Tempelwänden sind eingeritzt oder in Relief gehauen.',
        ],
        'fakten': [
            ('Zeichen', 'mehrere hundert, in Tempeln oft über tausend'),
            ('Arten', 'Lautzeichen, Wortzeichen und Deutzeichen'),
            ('Richtung', 'von rechts nach links oder umgekehrt, die Zeichen zeigen es'),
            ('Kartusche', 'ovaler Ring um den Namen eines Königs'),
            ('Entzifferung', 'Champollion, mit Hilfe des Steins von Rosette'),
        ],
        'abschnitte': [
            ('Bilder, die Laute sind', [
                'Ein Falke kann das Wort Falke bedeuten. Er kann aber auch den Laut darstellen, mit dem das Wort beginnt, und dann in einem ganz anderen Wort auftauchen. Dazu kommen Zeichen, die nur die Bedeutung klären: Sie sagen, ob ein Wort ein Mann, eine Stadt oder ein Stoff ist.',
                'Vokale wurden nicht geschrieben. Wer die Sprache kennt, ergänzt sie beim Lesen; wer sie nicht kennt, kennt die Aussprache nicht. Deshalb werden ägyptische Namen in unseren Büchern unterschiedlich geschrieben.',
            ]),
            ('Die Richtung', [
                'Hieroglyphen laufen in Zeilen oder Spalten. Die Leserichtung erkennt man an den Zeichen selbst: Sie blicken dem Anfang entgegen. Stehen die Figuren nach links, liest man von links nach rechts.',
                'In einer Kartusche steht der Name eines Königs, eingefasst von einem ovalen Ring. Wer eine Kartusche sieht, kann davon ausgehen, dass dort ein Herrschername steht, meist mit den Zeichen für Sohn des Ra am Ende.',
            ]),
            ('Wie die Schrift entschlüsselt wurde', [
                '1799 fand ein französischer Offizier bei Rosette im Nildelta einen Stein mit drei Texten: Hieroglyphen, Demotisch und Griechisch. Der Text darauf ist ein Priesterbeschluss von 196 vor Christus. Weil der griechische Text lesbar war, ließ sich der Rest vergleichen.',
                'Jean-François Champollion verkündete 1822, dass er die Zeichen lesen konnte; 1824 veröffentlichte er seine Erklärung. Seitdem ist die Schrift entziffert, und die Ägyptologie konnte mit den Texten arbeiten, nicht nur mit den Bildern.',
            ]),
            ('Wo Sie Hieroglyphen sehen', [
                'In den Tempeln von Luxor und Karnak, in den Gräbern des Tals der Könige, auf Obelisken und in den Museen. An vielen Wänden stehen Opferformeln und Titel, keine Erzählungen.',
                'Wer die Zeichen einmal mit einem Reiseleiter gelesen hat, erkennt danach die Kartuschen selbst. Das ist der Moment, in dem aus Stein wieder Text wird.',
            ]),
        ],
        'touren': [
            ('/karnak-tempel-luxor.html', 'Karnak und Luxor', 'Die größte Tempelanlage Ägyptens'),
            ('/obelisken-aegypten.html', 'Obelisken in Ägypten', 'Wo sie stehen und wie sie beschriftet sind'),
            ('/dasgrandegyptianmuseum.html', 'Grand Egyptian Museum', 'Texte und Funde aus den Gräbern'),
            ('/aegyptisches-museum-tahrir.html', 'Ägyptisches Museum Tahrir', 'Die klassische Sammlung in Kairo'),
        ],
        'verwandt': ['epochen-altes-aegypten', 'goetter-altes-aegypten', 'nil'],
    },
    # ---------------------------------------------------------------- Wueste und Fluss
    {
        'slug': 'nil',
        'thema': 'wueste-fluss',
        'titel': 'Der Nil',
        'seitentitel': 'Der Nil: der Fluss, an dem Ägypten liegt',
        'desc': 'Der Nil ist rund 6.650 Kilometer lang und der Lebensnerv Ägyptens. Was der Assuan-Staudamm änderte und was eine Kreuzfahrt zeigt.',
        'teaser': 'Warum ohne diesen Fluss kein Ägypten gäbe, was der Staudamm änderte und was eine Kreuzfahrt zeigt.',
        'lesezeit': 6,
        'intro': [
            'Der Nil ist mit rund 6.650 Kilometern der längste Fluss der Erde, oder der zweitlängste, je nachdem, wie man den Amazonas misst. Er entspringt im Hochland von Ruanda und Burundi, fließt durch Tansania, Uganda, den Südsudan und den Sudan und mündet nördlich von Kairo ins Mittelmeer.',
            'In Ägypten ist der Fluss alles: Ohne ihn gäbe es kein Ackerland, keine Städte, keine Pyramiden. Der schmale grüne Streifen am Ufer und das Delta im Norden sind der bewohnbare Teil des Landes.',
        ],
        'fakten': [
            ('Länge', 'rund 6.650 km'),
            ('Quellen', 'Hochland von Ruanda und Burundi'),
            ('Zusammenfluss', 'Weißer und Blauer Nil treffen sich bei Khartum'),
            ('Staudamm', 'Assuan, gebaut 1960 bis 1971, staut den Nil zum Nassersee'),
            ('Kreuzfahrten', 'zwischen Luxor und Assuan'),
        ],
        'abschnitte': [
            ('Ein Fluss, der ein Land ernährt', [
                'Jahrtausendelang trat der Nil jedes Jahr über die Ufer. Das Wasser brachte Schlamm, der den Boden düngte, und die Bauern richteten ihren Kalender danach. Ohne diese Überschwemmung wäre Ägypten eine Wüste mit einem Fluss darin.',
                'Der griechische Geschichtsschreiber Herodot schrieb, Ägypten sei ein Geschenk des Nils. Der Satz ist alt und immer noch richtig.',
            ]),
            ('Warum die Überschwemmung aufhörte', [
                'Der Assuan-Hochdamm, 13 Kilometer südlich von Assuan, wurde von 1960 bis 1971 gebaut. Er staut den Nil zum Nassersee, der bis in den Sudan reicht. Seitdem gibt es keine jährliche Flut mehr.',
                'Der Damm brachte Strom und Wasser für die Landwirtschaft das ganze Jahr. Er hielt aber auch den Schlamm zurück, der früher auf die Felder kam. Die Felder brauchen seitdem Dünger, und dem Delta fehlt der Schlamm, der es aufbaut.',
            ]),
            ('Was eine Kreuzfahrt zeigt', [
                'Die klassische Nilkreuzfahrt fährt zwischen Luxor und Assuan, meist drei oder vier Nächte. Unterwegs liegen die Tempel von Edfu und Kom Ombo, und die Schiffe legen an Stellen an, die mit dem Auto nicht erreichbar sind.',
                'Zwischen den Zielen sehen Sie das andere Ägypten: Dörfer am Ufer, Felder mit Zuckerrohr und die Feluken, die kleinen Segelboote, die noch heute auf dem Fluss fahren.',
            ]),
            ('Nil und Meer', [
                'Hurghada liegt nicht am Nil, sondern am Roten Meer. Von der Küste bis nach Luxor sind es mehrere Stunden Fahrt durch die Wüste. Wer beides will, kann eine Nilkreuzfahrt mit ein paar Tagen am Meer verbinden.',
                'Wer den Nil sehen will, muss also ins Landesinnere. Genau das ist der Reiz einer Kombination aus beiden.',
            ]),
        ],
        'touren': [
            ('/nilkreuzfahrten-hurghada.html', 'Nilkreuzfahrten', 'Von Hurghada zum Nil, mit Schiff und Reiseleiter'),
            ('/karnak-tempel-luxor.html', 'Karnak und Luxor', 'Der Tag am Fluss'),
            ('/assuan-und-abu-simbel-von-hurghada.html', 'Assuan und Abu Simbel', 'Bis zum Nassersee'),
        ],
        'verwandt': ['epochen-altes-aegypten', 'wueste-und-wadi', 'hurghada-stadtteile'],
    },
]

EINTRAEGE += [
    # ---------------------------------------------------------------- Land und Leute (Fortsetzung)
    {
        'slug': 'bakschisch',
        'thema': 'land-leute',
        'titel': 'Bakschisch',
        'seitentitel': 'Bakschisch: Trinkgeld in Ägypten, wann und wie',
        'desc': 'Bakschisch ist das Trinkgeld in Ägypten. Wer es bekommt, wann es erwartet wird, wie man es gibt und wo es nicht nötig ist.',
        'teaser': 'Das Trinkgeld in Ägypten: wer es bekommt, wann es erwartet wird und wie man es gibt.',
        'lesezeit': 4,
        'intro': [
            'Bakschisch ist das Wort für Trinkgeld. In Ägypten bekommt es, wer eine Handreichung gemacht hat: der Bootsmann, der beim Einsteigen hilft, der Fahrer, der den Koffer trägt, der Wärter an der Toilette. Es ist keine Gebühr und kein Preis, sondern eine Anerkennung, die man direkt und freiwillig gibt.',
            'Für Gäste ist die Frage selten, ob man Trinkgeld gibt, sondern wann und wie. Hier steht, in welchen Situationen es üblich ist und wie man es gibt, ohne Unsicherheit.',
        ],
        'fakten': [
            ('Was es ist', 'Trinkgeld für eine Handreichung, freiwillig und direkt'),
            ('Wer es bekommt', 'Bootscrew, Fahrer, Reiseleiter, Personal im Service'),
            ('Währung', 'Euro oder ägyptische Pfund, beides ist üblich'),
            ('Kein Preis', 'Trinkgeld ist keine Summe, über die man feilscht'),
        ],
        'abschnitte': [
            ('Woher das Wort kommt', [
                'Bakschisch stammt aus dem Persischen und bedeutete dort ursprünglich etwas wie Geschenk. In Ägypten ist daraus das alltägliche Wort für Trinkgeld geworden. Es beschreibt keine feste Summe, sondern eine Geste.',
            ]),
            ('Wer etwas bekommt', [
                'Auf dem Boot bekommt es die Crew, meist am Ende der Fahrt und für alle zusammen. Beim Transfer gibt man es dem Fahrer, nach der Tour dem Reiseleiter. Im Hotel sind es die Mitarbeiter, die das Zimmer machen, und wer das Gepäck trägt. Am WC liegt ein kleiner Betrag bereit.',
                'Wer auf einer Tour mehrere Stationen hat, gibt nicht nach jeder Handreichung etwas, sondern am Ende. So bleibt es eine Geste und wird kein Ritual.',
            ]),
            ('Wie man es gibt', [
                'Direkt in die Hand, mit einem kurzen Dank. Nicht auf den Tisch gelegt und nicht wortlos zugesteckt. Wer unsicher ist, fragt den Reiseleiter, was an diesem Ort üblich ist; er kennt die Erwartungen und sagt es.',
                'Es gibt keine Summe, die für alle Situationen passt. Üblich ist ein Betrag, der zur Leistung passt: eine Kleinigkeit für eine Handreichung, mehr für einen ganzen Tag mit Fahrer oder Guide. Wer mehr geben will, gibt mehr.',
            ]),
            ('Wann es nicht nötig ist', [
                'Viele Restaurants rechnen eine Servicegebühr auf die Rechnung; dann ist ein zusätzliches Trinkgeld freiwillig. Steht der Betrag nicht auf der Rechnung, ist Trinkgeld üblich.',
                'Niemand muss geben. Wer nichts gibt, wird nicht beschimpft; wer gibt, bekommt meist ein Lächeln. Das ist der ganze Unterschied.',
            ]),
        ],
        'touren': [
            ('/bootstouren-inseln-hurghada.html', 'Bootstouren und Inseln', 'Crew an Bord, Trinkgeld am Ende der Fahrt'),
            ('/um-dalfa-jeep-safari.html', 'Jeep-Safari nach Om Dalfa', 'Fahrer und Guide für einen ganzen Tag'),
            ('/stadtrundfahrt-hurghada-privat.html', 'Stadtrundfahrt Hurghada privat', 'Fahrer für die Runde durch die Stadt'),
        ],
        'verwandt': ['kleidung-in-aegypten', 'essen-in-aegypten', 'hurghada-stadtteile'],
    },
    {
        'slug': 'kleidung-in-aegypten',
        'thema': 'land-leute',
        'titel': 'Kleidung in Ägypten',
        'seitentitel': 'Kleidung in Ägypten: was Sie anziehen und was besser nicht',
        'desc': 'Was man in Ägypten trägt: leichte Stoffe, Schultern und Knie in der Stadt, Badekleidung am Strand, feste Schuhe für die Wüste.',
        'teaser': 'Leichte Stoffe, Schultern und Knie in der Stadt, Badesachen am Strand: was hier passt.',
        'lesezeit': 5,
        'intro': [
            'Im Hotel und am Strand kleiden sich Gäste so, wie sie es aus anderen Badeorten kennen. In der Stadt, auf dem Markt und in einer Moschee ändert sich das Bild: Dort tragen Ägypter lange Hosen, lange Ärmel, und viele Frauen ein Kopftuch.',
            'Eine Kleiderordnung, die kontrolliert wird, gibt es für Besucher nicht. Es gibt Erwartungen, und wer sie kennt, wird seltener angesprochen und fühlt sich wohler.',
        ],
        'fakten': [
            ('Stoffe', 'Baumwolle und Leinen, hell und weit geschnitten'),
            ('Stadt und Markt', 'Schultern und Knie bedeckt, für Frauen längere Kleidung'),
            ('Moschee', 'Schuhe aus, Schultern und Knie bedeckt, für Frauen ein Tuch'),
            ('Wüste', 'geschlossene Schuhe statt Sandalen'),
            ('Strand', 'Badekleidung am Strand und am Pool, nicht in der Stadt'),
        ],
        'abschnitte': [
            ('Warum Baumwolle', [
                'Die Hitze ist trocken, der Schweiß verdunstet schnell. Baumwolle und Leinen nehmen ihn auf und liegen nicht auf der Haut. Weite Schnitte lassen Luft an den Körper, helle Farben heizen sich weniger auf als dunkle.',
                'Ein leichtes Tuch für Kopf und Nacken hilft mehr als eine Kappe, weil es auch die Schultern schützt. Für die Wüste gilt dasselbe, nur mit langen Ärmeln.',
            ]),
            ('Stadt und Strand sind zwei verschiedene Orte', [
                'Am Strand und am Pool ist Badekleidung normal. Wer das Hotel verlässt, zieht etwas darüber: ein T-Shirt, ein Kleid, eine kurze Hose, die die Knie bedeckt. In Sekalla und Dahar fällt auf, wer nur mit Badeanzug und Handtuch unterwegs ist, und es wird angesprochen.',
                'Das ist keine Vorschrift, sondern der Unterschied zwischen einem Hotel und einer Stadt, in der Menschen arbeiten und einkaufen.',
            ]),
            ('Moscheen', [
                'In einer Moschee zieht man die Schuhe aus, das gilt für alle. Schultern und Knie sind bedeckt, Frauen bedecken zusätzlich die Haare. Vor dem Eingang liegen oft Tücher bereit; wer eines mitnimmt, ist unabhängig davon.',
                'Viele Moscheen sind für Besucher außerhalb der Gebetszeiten offen. Am Eingang fragt man kurz, ob es gerade passt; während des Gebets bleibt man hinten und still.',
            ]),
            ('Wüste und Tagesausflüge', [
                'In der Wüste sind geschlossene Schuhe Pflicht, nicht Kür: Sand wird heiß, Geröll ist scharf, und auf dem Quad braucht man Halt. Für den frühen Morgen gehört im Winter eine Jacke dazu, weil es vor Sonnenaufgang kühl ist.',
                'Was Sie zu Hause lassen können: teuren Schmuck, hohe Absätze und Kleidung, die nur am Pool funktioniert.',
            ]),
            ('Das Kopftuch', [
                'Keine Besucherin muss in Ägypten Kopftuch tragen. Ausnahmen sind Moscheen, und auch dort reicht ein großes Tuch über den Haaren. Wer eines dabei hat, hat es für diesen Fall; kaufen kann man es überall.',
            ]),
        ],
        'touren': [
            ('/stadtfuehrung-hurghada.html', 'Stadtführung Hurghada', 'Zu Fuß durch Sekalla und Dahar'),
            ('/wuestensafaris-hurghada.html', 'Wüstensafaris ab Hurghada', 'Feste Schuhe und lange Ärmel für den Tag'),
        ],
        'verwandt': ['moscheen-und-gebetsruf', 'bakschisch', 'hurghada-stadtteile'],
    },
    {
        'slug': 'moscheen-und-gebetsruf',
        'thema': 'land-leute',
        'titel': 'Moscheen und der Ruf zum Gebet',
        'seitentitel': 'Moscheen in Ägypten: Minarett, Muezzin und der Ruf zum Gebet',
        'desc': 'Warum in Hurghada fünfmal am Tag der Ruf zum Gebet zu hören ist, was ein Minarett ist, was der Muezzin ruft und wie Besucher eine Moschee betreten.',
        'teaser': 'Fünfmal am Tag ruft der Muezzin, vom Minarett über Lautsprecher. Was dahintersteckt und wie man eine Moschee betritt.',
        'lesezeit': 5,
        'intro': [
            'In Hurghada hört man den Ruf zum Gebet fünfmal am Tag, am frühesten kurz vor Sonnenaufgang. Er kommt vom Minarett, dem Turm der Moschee, und wird heute fast überall über Lautsprecher übertragen.',
            'Der Rufer heißt Muezzin. Sein Ruf enthält keine Predigt, sondern die Aufforderung zum Gebet; es ist dieselbe Formel, die seit Jahrhunderten gerufen wird.',
        ],
        'fakten': [
            ('Minarett', 'der Turm der Moschee, von dem der Ruf kommt'),
            ('Muezzin', 'der Rufer, heute meist über Lautsprecher'),
            ('Fünf Gebete', 'über den Tag verteilt, die Zeiten richten sich nach der Sonne'),
            ('Freitag', 'Hauptgebet am Mittag, danach ist die Stadt voller'),
            ('Besuch', 'Schuhe aus, Schultern und Knie bedeckt, Frauen mit Tuch'),
        ],
        'abschnitte': [
            ('Was der Ruf sagt', [
                'Der Ruf beginnt mit den Worten, dass Gott groß ist, und wiederholt das Glaubensbekenntnis. Dann kommt die Aufforderung, zum Gebet und zum Heil zu kommen. Am Morgen fügt der Muezzin den Satz hinzu, dass das Gebet besser sei als der Schlaf.',
                'Wer den Ruf hört, muss nichts tun. Er ist eine Einladung an die Muslime, keine Aufforderung an die Gäste.',
            ]),
            ('Warum die Zeiten wandern', [
                'Die fünf Gebete richten sich nach dem Stand der Sonne, nicht nach der Uhr. Deshalb verschieben sich die Zeiten über das Jahr: Im Sommer liegt das erste Gebet sehr früh, im Winter später. In den Sommermonaten kann der Ruf mitten in der Nacht zu hören sein.',
            ]),
            ('Minarett und Moschee', [
                'Das Minarett ist der Turm, von dem der Muezzin ruft; früher stieg er hinauf, heute genügt ein Lautsprecher. Im Gebetsraum gibt es keine Bilder von Menschen, dafür Teppiche, eine Gebetsnische, die die Richtung nach Mekka zeigt, und eine Kanzel für die Predigt.',
                'Frauen beten in einem eigenen Bereich, oft hinter einer Trennwand oder auf einer Empore. Das ist kein Ausschluss, sondern die übliche Ordnung.',
            ]),
            ('Als Gast in einer Moschee', [
                'Schuhe aus, Schultern und Knie bedeckt, für Frauen ein Tuch über den Haaren. Man geht ruhig, fotografiert keine Betenden und bleibt während des Gebets hinten stehen. Wer unsicher ist, fragt am Eingang; meist zeigt jemand den Weg.',
                'In Kairo lohnt die Zitadelle mit der Mohammed-Ali-Moschee: Sie ist für Besucher geöffnet, und man sieht auf einen Blick, wie eine große Moschee aufgebaut ist.',
            ]),
            ('Warum es früh laut wird', [
                'Hotels in der Nähe einer Moschee hören den ersten Ruf deutlich. Wer empfindlich schläft, nimmt Ohrstöpsel mit oder bittet im Hotel um ein Zimmer auf der anderen Seite. Nach ein paar Tagen gehört der Ruf meist zum Bild der Stadt.',
            ]),
        ],
        'touren': [
            ('/stadtfuehrung-hurghada.html', 'Stadtführung Hurghada', 'Moscheen und Märkte im alten Kern'),
            ('/stadtrundfahrt-hurghada-privat.html', 'Stadtrundfahrt Hurghada privat', 'Mit Fahrer zu den Vierteln der Stadt'),
            ('/zitadelle-kairo.html', 'Zitadelle Kairo', 'Die Mohammed-Ali-Moschee und der Blick über die Stadt'),
        ],
        'verwandt': ['kleidung-in-aegypten', 'hurghada-stadtteile', 'essen-in-aegypten'],
    },
    # ---------------------------------------------------------------- Meer (Fortsetzung)
    {
        'slug': 'kuestenwache',
        'thema': 'meer',
        'titel': 'Küstenwache',
        'seitentitel': 'Küstenwache in Ägypten: wer entscheidet, ob ein Boot fährt',
        'desc': 'Wenn der Wind zu stark ist, entscheidet die Küstenwache, ob Boote auslaufen. Warum das am Strand oft nicht zu sehen ist und was bei einer Absage gilt.',
        'teaser': 'Wer entscheidet, ob ein Boot ausläuft, warum das am Strand oft nicht zu sehen ist und was bei einer Absage gilt.',
        'lesezeit': 4,
        'intro': [
            'Die Küstenwache entscheidet, ob der Hafen bei Wind und Wellen offen ist. Ihre Anweisung gilt für alle: für große Ausflugsboote, für Speedboote und für private Skipper. Wenn sie den Hafen schließt, fährt niemand. Ob ein einzelnes Boot tatsächlich ausläuft, entscheidet danach der Kapitän; er kann auch bei offenem Hafen absagen.',
            'Für Gäste ist das der Grund, warum eine Tour manchmal am Morgen abgesagt wird, obwohl das Meer vom Strand aus ruhig aussieht.',
        ],
        'fakten': [
            ('Wer entscheidet', 'die Küstenwache, nicht der Veranstalter'),
            ('Warum', 'Wind, Wellen und Sicht, also Sicherheit auf See'),
            ('Am Strand', 'geschützte Bucht, draußen oft deutlich mehr Wind'),
            ('Bei Absage', 'Umbuchung oder Rückerstattung'),
        ],
        'abschnitte': [
            ('Warum die Bucht täuscht', [
                'Am Strand liegt man im Windschatten, und das Riff bricht die Wellen. Draußen, an der Sandbank oder am Außenriff, steht der Wind ungehindert, und die Wellen sind höher. Deshalb sieht der Gast vom Liegestuhl aus ruhiges Wasser, während der Hafen geschlossen ist.',
                'Wer selbst segelt, kennt den Unterschied zwischen Bucht und offener See. Wer nicht, dem fehlt der Maßstab, und genau dort entsteht der Eindruck, die Absage sei übertrieben.',
            ]),
            ('Was geprüft wird', [
                'Windstärke, Wellenhöhe und Sicht. Die Regeln gelten für alle Anbieter gleich; kein Veranstalter kann eine Ausnahme durchsetzen, und keiner fährt auf eigenes Risiko hinaus.',
            ]),
            ('Was bei einer Absage gilt', [
                'Bei uns haben Sie dann die Wahl: kostenlose Umbuchung auf einen anderen Tag oder vollständige Rückerstattung von allem, was bereits gezahlt wurde. Weil bei uns erst vor Ort bezahlt wird, ist in der Regel nichts zu erstatten.',
                'Sie erfahren es so früh wie möglich, am Vorabend oder am Morgen, damit Sie den Tag anders planen können.',
            ]),
            ('Wann es häufiger passiert', [
                'In den Wintermonaten weht der Wind öfter kräftig als im Sommer. Wer in dieser Zeit eine Bootstour plant, sollte einen zweiten möglichen Tag im Urlaub frei halten.',
            ]),
        ],
        'touren': [
            ('/bootstouren-inseln-hurghada.html', 'Bootstouren und Inseln', 'Alle Bootstouren mit Zielen und Ablauf'),
            ('/schnorchelausfluege-hurghada.html', 'Schnorchelausflüge ab Hurghada', 'Riffstopps mit Boot und Ausrüstung'),
        ],
        'verwandt': ['rotes-meer', 'korallenriff', 'hurghada-stadtteile'],
    },
]

EINTRAEGE += [
    # ---------------------------------------------------------------- Land und Leute (Fortsetzung 2)
    {
        'slug': 'basar-und-feilschen',
        'thema': 'land-leute',
        'titel': 'Basar und Feilschen',
        'seitentitel': 'Basar in Ägypten: wie Feilschen funktioniert',
        'desc': 'Wie ein Basar in Ägypten funktioniert: Anfangspreis, Feilschen, wann Preise fest sind und wie man freundlich ablehnt.',
        'teaser': 'Wie ein Basar funktioniert, wann man feilscht und wann der Preis fest ist.',
        'lesezeit': 5,
        'intro': [
            'Ein Basar ist ein Markt, auf dem viele kleine Läden an einer Gasse liegen. In Kairo ist der Khan el-Khalili der bekannteste, in Hurghada sind es die Straßen rund um Sekalla. Wer hineingeht, wird angesprochen, bekommt Tee angeboten und hört einen Preis, der nicht der letzte ist.',
            'Feilschen ist dort kein Streit, sondern der übliche Weg, einen Preis zu finden. Wer die Regeln kennt, kommt mit einem guten Preis und ohne Ärger heraus.',
        ],
        'fakten': [
            ('Basar', 'Markt mit vielen kleinen Läden in Gassen'),
            ('Feilschen', 'üblich auf Basaren und in Touristengeschäften'),
            ('Feste Preise', 'Supermarkt, Apotheke, Ketten und Markenläden'),
            ('Anfangspreis', 'liegt über dem Zielpreis, oft deutlich'),
            ('Regel', 'freundlich bleiben, auch wenn man nicht kauft'),
        ],
        'abschnitte': [
            ('Was ein Basar ist', [
                'Das Wort Khan bezeichnete ursprünglich eine Herberge für Karawanen, in der Händler übernachteten und ihre Waren lagerten. Aus solchen Anlagen wurden im Lauf der Jahrhunderte Gassen mit Läden. Der Khan el-Khalili in Kairo ist nach einem Emir benannt und geht auf das Mittelalter zurück.',
                'In Hurghada gibt es keinen solchen historischen Basar. Die Straßen um Sekalla sind das, was am nächsten herankommt: viele kleine Geschäfte, Straßenstände und Werkstätten.',
            ]),
            ('Wo gefeilscht wird und wo nicht', [
                'Gefeilscht wird auf Basaren, in Touristengeschäften und bei Straßenhändlern. Im Supermarkt, in der Apotheke, in Ketten und Markenläden steht der Preis fest; dort zu feilschen gilt als unhöflich.',
                'Beim Taxi klärt man den Preis vor der Fahrt. Wer nach der Fahrt verhandelt, hat den längeren Atem gegen sich.',
            ]),
            ('Wie es abläuft', [
                'Man fragt nach dem Preis, nennt einen niedrigeren, und dann arbeitet man sich zusammen in die Mitte. Wer nach dem ersten Angebot sofort kauft, zahlt zu viel; wer gar nicht handelt, lässt Geld liegen. Ein Angebot anzunehmen und dann weiterzufeilschen gilt als unfein.',
                'Weggehen ist erlaubt und wird oft mit einem neuen Preis beantwortet. Man muss nichts kaufen, nur weil man gefragt hat. Ein freundliches Nein, ein Lächeln und ein Weitergehen reichen.',
            ]),
            ('Was Sie nicht tun sollten', [
                'Nicht über Kleingeld streiten, wenn der Preis schon ausgehandelt ist. Nicht mit dem Finger auf Waren zeigen und dann nichts kaufen wollen. Und nicht glauben, dass ein Preis nur für Sie gilt: Der erste Preis ist ein Angebot, mehr nicht.',
                'Bei Schmuck, Parfüm und Papyrus lohnt ein Blick auf die Qualität, nicht nur auf den Preis. Vieles ist Replik, und das ist in Ordnung, solange niemand es als Antike verkauft.',
            ]),
        ],
        'touren': [
            ('/khan-el-khalili.html', 'Khan el-Khalili in Kairo', 'Der bekannteste Basar des Landes'),
            ('/stadtfuehrung-hurghada.html', 'Stadtführung Hurghada', 'Zu Fuß durch Sekalla und Dahar'),
            ('/el-quseir-stadtrundfahrt-marsa-alam.html', 'El Quseir', 'Die alte Hafenstadt mit ihrem Basar'),
        ],
        'verwandt': ['bakschisch', 'hurghada-stadtteile', 'essen-in-aegypten'],
    },
    {
        'slug': 'kopten-und-kloester',
        'thema': 'land-leute',
        'titel': 'Kopten und Klöster',
        'seitentitel': 'Kopten in Ägypten: die christliche Kirche und ihre Klöster',
        'desc': 'Wer die Kopten sind, warum ihre Kirche einen eigenen Papst hat und was die Klöster des heiligen Antonius und des Paulus bei Hurghada zeigen.',
        'teaser': 'Die christliche Kirche Ägyptens, ihr Papst und die Klöster in der Wüste bei Hurghada.',
        'lesezeit': 5,
        'intro': [
            'Die Kopten sind die christlichen Ägypter. Ihre Kirche ist die Koptisch-Orthodoxe Kirche, eine der ältesten christlichen Gemeinschaften der Welt; sie hat einen eigenen Papst und ihren Sitz in Kairo. Nach offiziellen Zahlen sind es mehrere Millionen Menschen, Schätzungen schwanken.',
            'Für Gäste sind die Kopten vor allem an zwei Orten sichtbar: in den Klöstern des heiligen Antonius und des Paulus in der Wüste bei Hurghada und im koptischen Viertel von Kairo.',
        ],
        'fakten': [
            ('Kopten', 'die christlichen Ägypter'),
            ('Kirche', 'Koptisch-Orthodoxe Kirche mit eigenem Papst'),
            ('Sprache', 'Koptisch, in der Liturgie bis heute'),
            ('Klöster', 'Antonius und Paulus in der Wüste bei Hurghada'),
            ('Kairo', 'das koptische Viertel mit den alten Kirchen'),
        ],
        'abschnitte': [
            ('Woher der Name kommt', [
                'Koptisch geht auf das griechische Wort für Ägypter zurück. Nach der arabischen Eroberung wurde daraus die Bezeichnung für die einheimische Bevölkerung und später für die, die am christlichen Glauben festhielten.',
                'Die koptische Sprache ist der letzte Nachfahre des Altägyptischen. Im Alltag wird Arabisch gesprochen; in der Liturgie ist Koptisch bis heute zu hören.',
            ]),
            ('Die Kirche', [
                'Die Koptisch-Orthodoxe Kirche hat einen eigenen Papst, der in Kairo sitzt. Sie feiert nach dem koptischen Kalender, und Weihnachten liegt auf dem 7. Januar. Vor Ostern fasten viele Kopten mehrere Wochen vegan, das prägt in dieser Zeit auch das Essen in manchen Restaurants.',
                'Die Kirche ist nicht mit der römisch-katholischen oder der orthodoxen Kirche Griechenlands verbunden. Sie gehört zu den orientalischen Kirchen, die die Beschlüsse des Konzils von Chalcedon nicht angenommen haben.',
            ]),
            ('Die Klöster bei Hurghada', [
                'Südlich von Hurghada liegen in der Wüste zwei Klöster: das Antoniuskloster und das Pauluskloster. Der heilige Antonius gilt als Begründer des Mönchtums; er zog sich im 3. Jahrhundert in die Wüste zurück, und um seine Zelle wuchs eine Gemeinschaft.',
                'Beide Klöster sind noch bewohnt. Besucher sehen Kirchen, alte Handschriften und die Quelle, aus der Antonius getrunken haben soll. Die Fahrt dauert mehrere Stunden und führt durch die Wüste; für Frauen gilt ein Tuch über den Haaren, für alle bedeckte Schultern und Knie.',
            ]),
            ('Das koptische Viertel in Kairo', [
                'In Kairo liegen mehrere alte Kirchen dicht beieinander: die Hängende Kirche, die Kirche des heiligen Sergius und die Kirche der heiligen Barbara. In der Nähe steht auch die Ben-Ezra-Synagoge, eine der ältesten Synagogen Ägyptens.',
                'Wer die Kirchen besucht, geht ruhig, fotografiert nicht während des Gottesdienstes und fragt am Eingang, ob ein Besuch gerade passt.',
            ]),
        ],
        'touren': [
            ('/kloester-antonius-paulus-hurghada.html', 'Klöster St. Antonius und St. Paulus', 'Der Tagesausflug in die Wüste'),
            ('/koptisches-viertel.html', 'Das koptische Viertel in Kairo', 'Die alten Kirchen der Hauptstadt'),
            ('/kairo-sehenswuerdigkeiten.html', 'Sehenswürdigkeiten in Kairo', 'Moscheen, Kirchen und Basare'),
        ],
        'verwandt': ['moscheen-und-gebetsruf', 'kleidung-in-aegypten', 'epochen-altes-aegypten'],
    },
    # ---------------------------------------------------------------- Meer (Fortsetzung 2)
    {
        'slug': 'dugong-und-schildkroeten',
        'thema': 'meer',
        'titel': 'Dugong und Schildkröten',
        'seitentitel': 'Dugong und Schildkröten im Roten Meer: wo sie leben',
        'desc': 'Dugongs fressen Seegras vor Abu Dabbab, Schildkröten leben an den Riffen. Wo man sie trifft, warum eine Sichtung Glück ist und was man nicht tun sollte.',
        'teaser': 'Seegras fressende Dugongs und Schildkröten am Riff: wo sie leben und warum eine Sichtung Glück ist.',
        'lesezeit': 5,
        'intro': [
            'Zwei Tiere stehen auf fast jeder Wunschliste für das Rote Meer: der Dugong, eine Seekuh, und die Schildkröte. Beide leben hier, aber nicht überall und nicht zu jeder Stunde. Wer sie sehen will, braucht den richtigen Ort und Geduld.',
            'Vor Abu Dabbab bei Marsa Alam liegen Seegraswiesen, auf denen Dugongs fressen. An den Riffen vor Hurghada und Makadi leben Schildkröten, die zum Atmen an die Oberfläche kommen.',
        ],
        'fakten': [
            ('Dugong', 'eine Seekuh, meist rund drei Meter lang und 400 Kilo schwer'),
            ('Nahrung', 'Seegras, das er in flachen Buchten abweidet'),
            ('Schildkröten', 'Suppenschildkröte und Echte Karettschildkröte'),
            ('Sichtung', 'möglich, aber nicht garantierbar'),
            ('Regel', 'nicht jagen, nicht anfassen, nicht füttern'),
        ],
        'abschnitte': [
            ('Ein Verwandter des Elefanten', [
                'Der Dugong ist die einzige noch lebende Art seiner Familie. Seine nächsten Verwandten unter den heutigen Tieren sind die Elefanten, auch wenn das auf den ersten Blick nicht zu glauben ist. Er wird meist rund drei Meter lang und etwa 400 Kilo schwer; große Tiere erreichen vier Meter und bis zu 900 Kilo.',
                'Er lebt im Meer, kommt aber zum Atmen an die Oberfläche. Wer einen Dugong sieht, sieht oft nur den Rücken und kurz die Nase.',
            ]),
            ('Warum Seegras', [
                'Dugongs fressen Seegras, keine Fische. Solche Wiesen wachsen nur in flachen, ruhigen Buchten mit viel Licht. Vor Abu Dabbab gibt es eine, und deshalb ist die Bucht einer der wenigen Orte am Roten Meer, an denen Dugongs regelmäßig leben.',
                'Sie fressen langsam und lange; ein Dugong verbringt einen großen Teil des Tages mit Fressen. Deshalb ist die Chance am größten, wenn man ruhig über die Wiese schwimmt und wartet, statt zu suchen.',
            ]),
            ('Schildkröten am Riff', [
                'Im Roten Meer leben vor allem zwei Arten: die Suppenschildkröte, die sich von Seegras und Algen ernährt, und die Echte Karettschildkröte, die Schwämme frisst. Beide kommen zum Atmen nach oben und legen ihre Eier an Stränden ab.',
                'An den Riffen vor Makadi und in der Bucht von Sharm El Naga werden Schildkröten oft gesichtet. Auch dort gilt: Sie entscheiden, ob sie bleiben, nicht der Gast.',
            ]),
            ('Warum niemand eine Sichtung versprechen kann', [
                'Es sind wilde Tiere. Sie wandern, sie tauchen weg, und an manchen Tagen ist das Wasser trüb. Wer eine Sichtung zusagt, verspricht etwas, das er nicht in der Hand hat.',
                'Was Sie tun können: früh am Morgen ins Wasser, ruhig schwimmen, Abstand halten, nicht hinterherjagen. Wer ein Tier bedrängt, sieht es einmal kurz und dann nie wieder.',
            ]),
        ],
        'touren': [
            ('/abu-dabbab-ab-marsa-alam.html', 'Abu Dabbab ab Marsa Alam', 'Die Bucht mit den Seegraswiesen'),
            ('/schnorchelausfluege-hurghada.html', 'Schnorchelausflüge ab Hurghada', 'Riffstopps mit Maske und Flosse'),
            ('/makadi-bay-ausfluege.html', 'Ausflüge ab Makadi Bay', 'Riffe direkt vor den Hotels'),
        ],
        'verwandt': ['korallenriff', 'rotes-meer', 'kuestenwache'],
    },
    # ---------------------------------------------------------------- Wueste und Fluss (Fortsetzung)
    {
        'slug': 'khamsin',
        'thema': 'wueste-fluss',
        'titel': 'Khamsin',
        'seitentitel': 'Khamsin: der heiße Wüstenwind im Frühjahr',
        'desc': 'Der Khamsin ist ein heißer, trockener Wüstenwind, der im Frühjahr über Ägypten weht. Warum der Himmel gelb wird und was das für Touren bedeutet.',
        'teaser': 'Ein heißer, trockener Wüstenwind im Frühjahr: warum der Himmel gelb wird und was das für Touren bedeutet.',
        'lesezeit': 4,
        'intro': [
            'Der Khamsin ist ein sehr heißer, trockener Wind aus der Wüste. Er weht im Frühjahr über Ägypten, meist Mitte April bis Anfang Mai, in seltenen Fällen schon im März. Er bringt Hitze, Staub und einen Himmel, der gelb wird.',
            'Für Gäste ist er selten gefährlich, aber er verändert einen Tag: Die Sicht verschwindet, die Luft wird schwer, und Ausflüge in die Wüste sind dann keine gute Idee.',
        ],
        'fakten': [
            ('Name', 'von arabisch khamsin, fünfzig'),
            ('Zeitraum', 'Frühjahr, meist Mitte April bis Anfang Mai'),
            ('Dauer', 'durchschnittlich drei bis vier Tage'),
            ('Wirkung', 'Hitze, Staub, schlechte Sicht'),
            ('Herkunft', 'heiße, trockene Luft aus der Wüste'),
        ],
        'abschnitte': [
            ('Woher der Name kommt', [
                'Der Name geht auf das arabische Wort für fünfzig zurück. Gemeint ist ein Zeitraum von fünfzig Tagen nach der Tagundnachtgleiche, in dem diese Winde auftreten; ein einzelner Khamsin weht durchschnittlich drei bis vier Tage.',
                'Die alten Ägypter nannten ihn die Südwinde. Das beschreibt schon, woher er kommt.',
            ]),
            ('Was er mitbringt', [
                'Die Temperatur steigt schnell, die Luft wird trocken, und feiner Sand legt sich auf alles. Der Himmel färbt sich gelb bis orange, die Sonne steht als blasse Scheibe, und die Sicht über das Meer wird schlecht.',
                'In den Hotels bleiben Fenster und Türen geschlossen; wer empfindlich auf Staub reagiert, bleibt an so einem Tag besser drinnen.',
            ]),
            ('Was das für Touren bedeutet', [
                'Wüstentouren, Quadfahrten und Jeep-Safaris verlieren an so einem Tag genau das, wofür man sie bucht: die Sicht und die Weite. Wer flexibel ist, verschiebt sie um ein paar Tage.',
                'Auf dem Meer entscheiden Küstenwache und Kapitän, ob gefahren wird. Wie es gerade aussieht, steht auf der Seite <a href="/bootswetter-heute.html">Bootswetter</a>, die täglich Wind und Wellen für Hurghada zeigt.',
            ]),
            ('Wann er vorbei ist', [
                'Nach einigen Tagen dreht der Wind, die Luft wird klar, und das Meer liegt wieder blau da. Wer im Frühjahr reist, sollte für einen Wüstentag einen zweiten Termin im Kopf haben.',
            ]),
        ],
        'touren': [
            ('/wuestensafaris-hurghada.html', 'Wüstensafaris ab Hurghada', 'Quad, Buggy, Jeep und Kamel im Vergleich'),
            ('/bootstouren-inseln-hurghada.html', 'Bootstouren und Inseln', 'Was an einem windigen Tag gilt'),
        ],
        'verwandt': ['wueste-und-wadi', 'kuestenwache', 'rotes-meer'],
    },
]
