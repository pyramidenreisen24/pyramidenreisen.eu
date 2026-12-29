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
    'Beduine': 'beduinen',
    'Feluke': 'nil',
    'Hieroglyphen': 'hieroglyphen',
    'Hurghada': 'hurghada-stadtteile',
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
