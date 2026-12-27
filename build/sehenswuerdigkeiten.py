#!/usr/bin/env python3
"""Baut die neuen Sehenswuerdigkeitsseiten (Kairo-Cluster und Nefertari).

Vorlage ist die Schale einer bestehenden Seite (memnonkolosse.html): Kopf,
Navigation und Fuss bleiben, der Inhalt wird ersetzt.

Regel: keine erfundene Oeffnungszeit, kein erfundener Preis, keine erfundene
Dauer. Wo eine Angabe nicht belegt ist, steht sie nicht auf der Seite.
"""
import json
import re
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'
VORLAGE = 'memnonkolosse.html'
WA = 'https://wa.me/201026134719?text='
MAIL = 'pyramidenreisende@gmail.com'

PLAETZE = [
    {
        'slug': 'ibn-tulun-moschee',
        'name': 'Ibn-Tulun-Moschee',
        'titel': 'Ibn-Tulun-Moschee Kairo: die älteste erhaltene Moschee der Stadt',
        'desc': 'Die Ibn-Tulun-Moschee in Kairo, erbaut 876 bis 879, ist die flächengrößte Moschee der Stadt und die älteste in ihrer ursprünglichen Form erhaltene.',
        'cluster': 'kairo',
        'facts': [('876–879', 'erbaut'), ('Flächengrößte', 'Moschee Kairos'), ('Älteste', 'erhaltene Moschee der Stadt')],
        'kurz': [
            'Die Ibn-Tulun-Moschee ist die flächengrößte Moschee Kairos und gilt als die älteste, die in ihrer ursprünglichen Form erhalten ist. Die noch ältere Amr-Moschee wurde im Lauf der Zeit deutlich umgebaut, die Ibn-Tulun-Moschee nicht.',
            'Errichtet wurde sie von 876 bis 879 unter Ahmad ibn Tulun, der zwischen 868 und 884 als Statthalter der Abbasidenkalifen in Ägypten regierte.',
        ],
        'sehen': [
            'Der Bau steht um einen großen offenen Innenhof, in dessen Mitte Brunnen und Minarett liegen. Wer die Moschee betritt, kommt zuerst in diesen Hof, nicht direkt in einen dunklen Betsaal.',
            'Weil das Gebäude seinen Grundriss und seine Proportionen behalten hat, lässt sich hier ablesen, wie eine Moschee des 9. Jahrhunderts angelegt war. Die späteren Moscheen der Stadt sind daran gemessen anders gebaut.',
        ],
        'lohn': [
            'Kairo ist für die Pyramiden bekannt. Die Ibn-Tulun-Moschee zeigt die andere Hälfte der Stadt: das islamische Kairo, das mehr als ein Jahrtausend älter ist als die moderne Stadt.',
            'Wer schon in Kairo ist und einen halben Tag übrig hat, sieht hier in einer Stunde einen Bau, den keine der späteren Moscheen ersetzt hat.',
        ],
        'praktisch': [
            ('Wo', 'In Kairo, im islamischen Teil der Stadt. Die Anfahrt erfolgt wie zu den anderen Zielen in Kairo mit Fahrer.'),
            ('In unserem Programm', 'Die Ibn-Tulun-Moschee steht nicht im Standardprogramm unserer Kairo-Touren. Ob sie in Ihren Tag passt, klären wir bei der Anfrage.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
            ('Kleidung', 'Beim Betreten einer Moschee sind Schultern und Knie bedeckt, Schuhe werden ausgezogen. Für Frauen ist ein Tuch für die Haare sinnvoll.'),
        ],
        'tours': [
            ('/kairo-zwei-tage.html', 'Kairo', 'Kairo in zwei Tagen mit Übernachtung', 'ab 155 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Ist die Moschee die älteste Moschee Kairos?', 'Sie gilt als die älteste, die in ihrer ursprünglichen Form erhalten ist. Die Amr-Moschee ist älter, wurde aber stark umgebaut.'),
            ('Kann man die Moschee als Nicht-Muslim betreten?', 'Moscheen sind in Ägypten für Besucher geöffnet, außerhalb der Gebetszeiten. Kleidung mit bedeckten Schultern und Knien, Schuhe vorher ausziehen.'),
            ('Steht die Moschee auf dem Programm unserer Touren?', 'Nein, nicht im Standardprogramm. Sagen Sie bei der Anfrage, wenn Sie sie sehen möchten, dann prüfen wir, ob sie in den Tag passt.'),
        ],
    },
    {
        'slug': 'nilometer-roda',
        'name': 'Nilometer auf Roda',
        'titel': 'Nilometer auf Roda in Kairo: wie Ägypten den Nil maß',
        'desc': 'Der Nilometer auf der Nilinsel Roda in Kairo, 715/716 errichtet und 861 neu gebaut, ist der bedeutendste Nilometer aus islamischer Zeit.',
        'cluster': 'kairo',
        'facts': [('715/716', 'errichtet'), ('861', 'Neubau'), ('Roda', 'Nilinsel in Kairo')],
        'kurz': [
            'Der Nilometer auf der Nilinsel Roda ist ein Wasserstandsmesser. An einer Skala wurde abgelesen, wie hoch der Nil in der Überschwemmungszeit stieg.',
            'Er gilt als der bedeutendste Nilometer aus islamischer Zeit. Errichtet wurde er 715/716 unter dem Umayyadenkalifen Sulaiman ibn Abd al-Malik an der Südspitze der Insel; nach einer Zerstörung durch ein Hochwasser ließ ihn der Abbasidenkalif al-Mutawakkil 861 neu bauen.',
        ],
        'sehen': [
            'Von der Höhe der Nilschwemme hing in Ägypten mehr ab als die Ernte: Nach ihr richtete sich auch die Besteuerung der Felder, und sie gab Hinweise für die Schifffahrt.',
            'Gemessen wurde bis zum Bau des ersten Assuan-Staudamms 1906. Danach regelte der Staudamm den Wasserstand, und die jährliche Messung verlor ihre Aufgabe.',
        ],
        'lohn': [
            'Der Nilometer ist ein Ort, an dem man begreift, wie sehr Ägypten vom Fluss abhing: ein Bauwerk, das nichts zeigt als eine Skala, und das über Jahrhunderte über Ernte und Steuer entschied.',
            'Er liegt mitten in Kairo und wird von den meisten Besuchern übersehen. Wer ihn mitnimmt, hat einen ruhigen Halt zwischen den großen Zielen.',
        ],
        'praktisch': [
            ('Wo', 'Auf der Nilinsel Roda in Kairo, an ihrer Südspitze. Die Anfahrt erfolgt mit Fahrer wie zu den anderen Zielen in Kairo.'),
            ('In unserem Programm', 'Der Nilometer steht nicht im Standardprogramm unserer Kairo-Touren. Ob er in Ihren Tag passt, klären wir bei der Anfrage.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/kairo-zwei-tage.html', 'Kairo', 'Kairo in zwei Tagen mit Übernachtung', 'ab 155 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Was ist ein Nilometer?', 'Ein Wasserstandsmesser für den Nil. An einer Skala wurde die Höhe der jährlichen Überschwemmung abgelesen.'),
            ('Wie alt ist der Nilometer auf Roda?', 'Errichtet 715/716, nach einem Hochwasser 861 neu gebaut. Er gilt als der bedeutendste Nilometer aus islamischer Zeit.'),
            ('Wird heute noch gemessen?', 'Die jährliche Messung für Ernte und Steuer endete mit dem ersten Assuan-Staudamm 1906.'),
        ],
    },
    {
        'slug': 'nmec-kairo',
        'name': 'NMEC – Nationalmuseum der ägyptischen Zivilisation',
        'titel': 'NMEC Kairo: Königsmumien und 50.000 Objekte',
        'desc': 'Das Nationalmuseum der ägyptischen Zivilisation in Kairo: 23.000 Quadratmeter, rund 50.000 Objekte, seit 2021 die Halle der königlichen Mumien.',
        'cluster': 'kairo',
        'facts': [('23.000 m²', 'Ausstellungsfläche'), ('~50.000', 'Objekte'), ('2021', 'Mumienhalle eröffnet')],
        'kurz': [
            'Das Nationalmuseum der ägyptischen Zivilisation (NMEC) ist ein staatliches Museum in Kairo, nahe der Ausgrabungsstätte der früheren Hauptstadt Al-Fustat, die zum Welterbe „Historisches Kairo" gehört.',
            'Auf über 23.000 Quadratmetern zeigt es rund 50.000 Objekte aus allen Phasen der ägyptischen Kultur, von der Vorgeschichte bis zur Gegenwart.',
        ],
        'sehen': [
            'Die Große Halle führt durch die Entwicklung der ägyptischen Zivilisation von der Vorgeschichte über das Alte Ägypten bis in die islamische Zeit und die Moderne.',
            'Bekannt ist das Haus für die Halle der königlichen Mumien. 22 Mumien wurden am 3. April 2021 bei der Eröffnung in einer Parade durch die Stadt aus dem Ägyptischen Museum hierher gebracht; seit dem 18. April 2021 sind sie im NMEC zu sehen.',
        ],
        'lohn': [
            'Wer die Königsmumien sehen will, muss dafür heute ins NMEC fahren, nicht mehr zum Tahrir-Platz. Das ist der eine Grund, warum das Museum auf einer Kairo-Reise fast unvermeidlich ist.',
            'Der zweite Grund ist die Halle selbst: Sie erklärt Ägypten als durchgehende Geschichte und nicht als Abfolge von Dynastien. Für einen halben Tag reicht das.',
        ],
        'praktisch': [
            ('Wo', 'In Kairo, nahe Al-Fustat. Die Anfahrt erfolgt mit Fahrer wie zu den anderen Zielen in Kairo.'),
            ('In unserem Programm', 'Das NMEC steht nicht im Standardprogramm unserer Kairo-Touren; dort ist das Grand Egyptian Museum vorgesehen. Ob ein Wechsel möglich ist, klären wir bei der Anfrage.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/kairo-zwei-tage.html', 'Kairo', 'Kairo in zwei Tagen mit Übernachtung', 'ab 155 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Wo sind die Königsmumien heute?', 'Im NMEC in Kairo. Sie wurden am 3. April 2021 dorthin gebracht und sind seit dem 18. April 2021 in der Halle der königlichen Mumien zu sehen.'),
            ('Wie groß ist das Museum?', 'Über 23.000 Quadratmeter Ausstellungsfläche mit rund 50.000 Objekten.'),
            ('Wann wurde das Museum eröffnet?', 'Offiziell am 3. April 2021 durch Staatspräsident Abd al-Fattah as-Sisi.'),
        ],
    },
    {
        'slug': 'stadt-der-toten-kairo',
        'name': 'Stadt der Toten (al-Qarafa)',
        'titel': 'Stadt der Toten in Kairo: Friedhof und Wohnort zugleich',
        'desc': 'Die Stadt der Toten in Kairo, arabisch al-Qarafa: zwei Friedhofsbezirke am Ostrand der Stadt, in denen rund 300.000 Menschen wohnen.',
        'cluster': 'kairo',
        'facts': [('al-Qarafa', 'so heißt sie auf Arabisch'), ('~300.000', 'Anwohner'), ('Mokattam', 'am Fuß der Berge')],
        'kurz': [
            'Als Stadt der Toten werden zwei ausgedehnte Friedhofsbezirke am Ostrand Kairos bezeichnet, in denen rund 300.000 Menschen leben. Einheimische nennen das Gebiet meist einfach al-Qarafa, „der Friedhof".',
            'Die Bezirke erstrecken sich über mehrere Kilometer nördlich und südlich der Zitadelle, am Fuß der Mokattam-Berge.',
        ],
        'sehen': [
            'Das Gelände war im Mittelalter eine Nekropole vor den Toren der Stadt. Als im 20. Jahrhundert immer mehr Menschen Arbeit in Kairo suchten und der Platz in der Stadt nicht reichte, wurde der Friedhof teilweise besiedelt. Heute durchzieht ein dichtes Netz aus Wegen und Straßen das Gebiet, zwischen Gräbern stehen Wohnhäuser.',
            'Zwischen den einfachen Grabanlagen liegen Bauten aus fast allen Epochen der islamischen Geschichte Ägyptens, darunter die Grabkomplexe der Sultane Qaitbay, Barsbay und Faradsch.',
        ],
        'lohn': [
            'Die Stadt der Toten zeigt Kairo von einer Seite, die auf keiner Standardroute liegt: ein Friedhof, der ein Stadtviertel geworden ist, mit Monumenten dazwischen, die sonst niemand ansteuert.',
            'Wer sich für die islamische Architektur der Stadt interessiert, findet hier Grabbauten ohne Besucherstrom.',
        ],
        'praktisch': [
            ('Wo', 'Am Ostrand Kairos, nördlich und südlich der Zitadelle, am Fuß der Mokattam-Berge.'),
            ('In unserem Programm', 'Die Stadt der Toten steht nicht im Programm unserer Touren. Sie ist ein bewohntes Gebiet, kein Freilichtmuseum; ein Besuch braucht Absprache und Ortskenntnis.'),
            ('Eintritt und Zeiten', 'Für das Gebiet als Ganzes gibt es kein Ticket. Zu einzelnen Grabkomplexen nennen wir hier keine Zahl, weil sie sich ändert; wir bestätigen den Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/kairo-zwei-tage.html', 'Kairo', 'Kairo in zwei Tagen mit Übernachtung', 'ab 155 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Warum wohnen Menschen auf einem Friedhof?', 'Weil in Kairo Wohnraum fehlte. Im 20. Jahrhundert zogen immer mehr Menschen in die Stadt, ein Teil von ihnen in die historische Nekropole.'),
            ('Wie viele Menschen leben dort?', 'Rund 300.000, nach den Angaben zur Stadt der Toten in Kairo.'),
            ('Kann man die Stadt der Toten besuchen?', 'Es ist ein bewohntes Gebiet. Wir führen dorthin keine Tour; ein Besuch braucht Absprache und jemanden, der sich auskennt.'),
        ],
    },
    {
        'slug': 'grab-der-nefertari',
        'name': 'Grab der Nefertari (QV66)',
        'titel': 'Grab der Nefertari im Tal der Königinnen: QV66',
        'desc': 'QV66, das Felsengrab der Nefertari im Tal der Königinnen bei Luxor: das bedeutendste Grab der Nekropole und die erste vollständig dekorierte Anlage.',
        'cluster': 'luxor',
        'facts': [('QV66', 'Grabnummer'), ('19. Dynastie', 'Ramses II.'), ('1904', 'entdeckt')],
        'kurz': [
            'QV66 ist das Felsengrab der Nefertari, der Großen Königlichen Gemahlin Ramses\' II. aus der 19. Dynastie. Es gilt als das bedeutendste Grab im Tal der Königinnen bei Luxor.',
            'Es ist die erste vollständig dekorierte Anlage in diesem Tal und markiert den Höhepunkt in der Entwicklung des ägyptischen Königinnengrabs.',
        ],
        'sehen': [
            'Die Bedeutung des Grabes liegt in seinen Wandmalereien. Einige Motive wurden direkt aus dem Bildprogramm der Königsgräber übernommen, was QV66 über die Ebene der Beamten- und Prinzengräber hinaushebt.',
            'Entdeckt wurde das Grab 1904. In den 1980er Jahren war ein Teil der Malereien bereits zerstört; das Getty Conservation Institute in Malibu führte die Rettung durch und schloss sie nach sieben Jahren Forschung und fünf Jahren Restaurierung im Frühjahr 1992 ab.',
        ],
        'lohn': [
            'Wer im Tal der Königinnen nur ein Grab ansehen kann, nimmt dieses. Die Malereien sind der Grund, warum das Tal überhaupt bekannt ist.',
            'Für die anderen Gräber des Tals reicht meist ein Besuch; QV66 ist das, worüber man danach spricht.',
        ],
        'praktisch': [
            ('Wo', 'Im Tal der Königinnen am Westufer von Luxor, gegenüber von Theben.'),
            ('In unserem Programm', 'Das Tal der Königinnen steht auf unseren Westufer-Touren. Ob QV66 selbst offen ist, entscheidet die Antikenverwaltung und ändert sich; wir klären das vor Ihrer Tour.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/luxor-ausflug-tal-der-koenige-karnak.html', 'Luxor', 'Luxor Tagesausflug – Karnak, Tal der Könige, Hatschepsut', 'ab 80 € pro Person'),
            ('/luxor-zwei-tage.html', 'Luxor', 'Luxor in zwei Tagen – die Tempelstadt ohne Zeitdruck', 'ab 135 € pro Person'),
            ('/tal-der-koeniginnen.html', 'Luxor', 'Tal der Königinnen – Übersicht der Gräber', 'Eintritt 220 EGP'),
        ],
        'faq': [
            ('Wer war Nefertari?', 'Die Große Königliche Gemahlin Ramses\' II. aus der 19. Dynastie.'),
            ('Was macht das Grab besonders?', 'Es ist die erste vollständig dekorierte Anlage im Tal der Königinnen und gilt als dessen bedeutendstes Grab; einzelne Motive stammen aus dem Programm der Königsgräber.'),
            ('Wann wurde das Grab entdeckt?', '1904. Die Restaurierung der Malereien wurde 1992 abgeschlossen.'),
        ],
    },

    {
        'slug': 'bubastis',
        'name': 'Bubastis (Tell Bastah)',
        'titel': 'Bubastis bei Zagazig: die Stadt der Bastet im Nildelta',
        'desc': 'Bubastis, altägyptisch Baset, war eine Stadt im östlichen Nildelta. Die Überreste liegen heute am Rand von Zagazig, das Gelände heißt Tell Bastah.',
        'cluster': 'kairo',
        'facts': [('Baset', 'altägyptischer Name'), ('Zagazig', 'heute am Stadtrand'), ('22. Dynastie', 'Tempel ausgebaut')],
        'kurz': [
            'Bubastis, altägyptisch Baset und auch Per-Bastet genannt, war eine altägyptische Stadt im südlichen Teil des östlichen Nildeltas.',
            'Ihre Überreste liegen heute am südöstlichen Rand von Zagazig, der Hauptstadt der Provinz Scharkija. Das Gelände heißt auf Arabisch Tell Bastah, „Hügel der Bastet".',
        ],
        'sehen': [
            'Stadtgöttin war Bastet, oft als Löwin und später mit Katzenkopf dargestellt. Aus Bubastis stammen zahlreiche Bronzefiguren von Katzen.',
            'Die Könige der 22. Dynastie, die wahrscheinlich zum Teil in der Stadt residierten, bauten den Tempel der Bastet umfassend und monumental aus. Beim Verlegen von Schienen kam am 22. September 1906 ein Hort aus Silber- und Goldgefäßen zutage.',
        ],
        'lohn': [
            'Wer die Pyramiden gesehen hat und einen zweiten Tag in Kairo hat, findet im Delta einen Ort, an dem eine andere Seite des alten Ägypten steht: eine Stadt mit einem Tempel, den Könige über Jahrhunderte ausgebaut haben.',
            'Der Weg dorthin führt durch das Delta und nicht durch Wüste. Das ist ein anderer Tag als Gizeh, nicht eine Fortsetzung davon.',
        ],
        'praktisch': [
            ('Wo', 'Im östlichen Nildelta, am südöstlichen Rand von Zagazig, rund eine Autostunde nordöstlich von Kairo.'),
            ('In unserem Programm', 'Bubastis steht auf keiner unserer Touren. Es ist ein eigener Tag von Kairo aus und braucht einen Fahrer.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/kairo-zwei-tage.html', 'Kairo', 'Kairo in zwei Tagen mit Übernachtung', 'ab 155 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Wo liegt Bubastis?', 'Im südlichen Teil des östlichen Nildeltas, heute am südöstlichen Rand von Zagazig in der Provinz Scharkija.'),
            ('Wie heißt das Gelände heute?', 'Tell Bastah, arabisch für „Hügel der Bastet".'),
            ('Fährt eine eurer Touren dorthin?', 'Nein. Bubastis ist ein eigener Tag von Kairo aus und braucht einen Fahrer; wir sagen bei der Anfrage, was möglich ist.'),
        ],
    },
    {
        'slug': 'meidum-pyramide',
        'name': 'Meidum-Pyramide',
        'titel': 'Meidum-Pyramide: Snofrus Pyramide bei Sakkara',
        'desc': 'Die Meidum-Pyramide des Snofru aus der 4. Dynastie: Basismaß 147 Meter, ursprünglich 93,50 Meter hoch, heute etwa 65 Meter. Ein Bau zwischen Stufen- und echter Pyramide.',
        'cluster': 'kairo',
        'facts': [('Snofru', 'Erbauer'), ('93,50 m', 'ursprüngliche Höhe'), ('≈65 m', 'heute')],
        'kurz': [
            'Die Meidum-Pyramide wurde unter Snofru in der 4. Dynastie errichtet, etwa zwischen 2670 und 2620 vor Christus. Ihr Basismaß beträgt 147 Meter, ursprünglich war sie 93,50 Meter hoch, heute steht sie noch etwa 65 Meter hoch.',
            'Sie begann als Stufenpyramide und wurde später zu einer echten Pyramide umgebaut. Von der Verkleidung ist wenig geblieben, der Bau liegt heute als Ruine da.',
        ],
        'sehen': [
            'Im 18. Jahrhundert beschrieb der dänische Reisende Frederic Louis Norden die Pyramide als fünfstufigen Berg, später waren nur noch drei Stufen zu sehen. Der Steinraub und die Erosion haben den Bau über die Jahrhunderte abgetragen.',
            'Wer die Entwicklung der Pyramide verfolgen will, sieht hier den Schritt zwischen der Stufenform von Sakkara und der glatten Fläche von Dahschur.',
        ],
        'lohn': [
            'Meidum liegt abseits der üblichen Runde Sakkara und Dahschur. Wer den Tag ohnehin in der Nekropole von Memphis verbringt, kann den Bau dazunehmen und sieht die Zwischenstufe.',
            'Der Ort ist kein Ziel für sich, sondern ein Zusatz für alle, die an der Baugeschichte interessiert sind.',
        ],
        'praktisch': [
            ('Wo', 'Bei Meidum, südlich von Sakkara in der Nekropole von Memphis.'),
            ('In unserem Programm', 'Die Meidum-Pyramide steht nicht im Standardprogramm. Unsere Sakkara-Tour fährt Sakkara, Dahschur und Memphis.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/sakkara-memphis-dahshur.html', 'Memphis', 'Sakkara, Dahschur und Memphis an einem Tag', 'ab 80 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Wer hat die Meidum-Pyramide gebaut?', 'Snofru, in der 4. Dynastie, etwa zwischen 2670 und 2620 vor Christus.'),
            ('Warum ist sie eine Ruine?', 'Weil die Verkleidung über die Jahrhunderte abgetragen wurde. Im 18. Jahrhundert waren noch fünf Stufen zu sehen, später drei.'),
            ('Liegt Meidum auf euren Touren?', 'Nicht im Standardprogramm. Unsere Sakkara-Tour fährt Sakkara, Dahschur und Memphis; ob Meidum dazukommt, klären wir bei der Anfrage.'),
        ],
    },
    {
        'slug': 'mykerinos-pyramide',
        'name': 'Mykerinos-Pyramide',
        'titel': 'Mykerinos-Pyramide in Gizeh: die kleinste der drei',
        'desc': 'Die Mykerinos-Pyramide in Gizeh, erbaut etwa 2540 bis 2520 vor Christus: Basismaß 102 auf 104 Meter, ursprünglich 65 Meter hoch, heute 62 Meter.',
        'cluster': 'kairo',
        'facts': [('65 m', 'ursprüngliche Höhe'), ('62 m', 'heute'), ('~2540–2520 v. Chr.', 'Bauzeit')],
        'kurz': [
            'Die Mykerinos-Pyramide ist die kleinste der drei Pyramiden von Gizeh. Pharao Mykerinos, griechisch für Menkaure, ließ sie etwa zwischen 2540 und 2520 vor Christus als seine Grabstätte errichten.',
            'Ihr Basismaß beträgt 102,2 auf 104,6 Meter. Ursprünglich war sie 65 Meter hoch, heute sind es 62 Meter.',
        ],
        'sehen': [
            'Mykerinos war der Sohn des Chephren, dessen Pyramide direkt daneben steht. Die drei Pyramiden von Gizeh gehören damit zu einer Familie: Großvater, Vater, Sohn.',
            'Neben der Pyramide liegen zwei oder drei Königinnenpyramiden. Wer vom Plateau kommt, sieht die Mykerinos-Pyramide als die kleinste der Gruppe, mit dem freien Blick über das Plateau dahinter.',
        ],
        'lohn': [
            'Wer auf dem Plateau steht, geht meist zu Cheops und Chephren und lässt die dritte liegen. Dabei ist sie die ruhigste der drei, weil die meisten Besucher nur bis zur zweiten gehen.',
            'Für ein Foto der ganzen Gruppe ist der Weg zur Mykerinos-Pyramide der beste Standort: Von dort stehen alle drei hintereinander.',
        ],
        'praktisch': [
            ('Wo', 'Auf dem Pyramidenplateau von Gizeh, am westlichen Rand von Kairo.'),
            ('In unserem Programm', 'Das Plateau steht auf unseren Kairo-Touren. Ob der Innenraum der Mykerinos-Pyramide offen ist, entscheidet die Antikenverwaltung und ändert sich; wir klären das vor Ihrer Tour.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/pyramidenausflug.html', 'Gizeh', 'Pyramiden-Ausflug ab Hurghada', 'ab 105 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Wer war Mykerinos?', 'Ein Pharao der 4. Dynastie und der Sohn des Chephren. Er ließ die dritte und kleinste Pyramide von Gizeh bauen.'),
            ('Wie groß ist die Mykerinos-Pyramide?', 'Basismaß 102,2 auf 104,6 Meter, ursprünglich 65 Meter hoch, heute 62 Meter.'),
            ('Kann man hinein?', 'Der Innenraum ist nicht immer geöffnet. Das entscheidet die Antikenverwaltung; wir klären den Stand vor Ihrer Tour.'),
        ],
    },
    {
        'slug': 'aga-khan-mausoleum',
        'name': 'Aga-Khan-Mausoleum',
        'titel': 'Aga-Khan-Mausoleum in Assuan: Grabmal am Westufer',
        'desc': 'Das Mausoleum des Aga Khan III. am westlichen Nilufer von Assuan, errichtet von seiner Frau, der Begum. Er wurde 1957 in Assuan beigesetzt.',
        'cluster': 'assuan',
        'facts': [('1877–1957', 'Aga Khan III.'), ('Assuan', 'westliches Nilufer'), ('Begum', 'ließ es errichten')],
        'kurz': [
            'Aga Khan III. (1877–1957) verbrachte viele Winter in Assuan, um Heilung von einem Rheumaleiden zu suchen. Beigesetzt wurde er dort in Oberägypten.',
            'Seine letzte, aus Frankreich stammende Frau, die Begum, ließ am westlichen Nilufer ein Mausoleum mit Blick über den Nil errichten.',
        ],
        'sehen': [
            'Das Grabmal steht auf der Westseite des Nils, gegenüber der Stadt. Wer mit dem Boot oder von der Uferpromenade über den Fluss schaut, sieht es auf dem Hügel liegen.',
            'Es ist kein Museum und kein Ausgrabungsort, sondern ein Grab. Entsprechend ruhig ist es dort, und entsprechend wenig gibt es zu besichtigen: Der Weg und der Blick sind der Grund hinzugehen.',
        ],
        'lohn': [
            'Assuan ist die ruhigste Station Oberägyptens, und das Mausoleum gehört zu den Orten, die man vom Fluss aus sieht, ohne hinüberzufahren.',
            'Wer ohnehin am Nil sitzt, hat hier einen Blick auf das Westufer, der mehr über die Stadt erzählt als die Fahrt mit dem Bus.',
        ],
        'praktisch': [
            ('Wo', 'Am westlichen Nilufer bei Assuan, gegenüber der Stadt.'),
            ('In unserem Programm', 'Assuan steht auf unseren Assuan- und Abu-Simbel-Touren. Das Mausoleum selbst ist nicht Teil des Programms; ob ein Halt möglich ist, klären wir bei der Anfrage.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/assuan-tagesausflug-marsa-alam.html', 'Assuan', 'Assuan als Tagesausflug ab Marsa Alam', 'Preis auf der Seite'),
            ('/assuan-und-abu-simbel-von-hurghada.html', 'Assuan', 'Assuan und Abu Simbel ab Hurghada', 'Preis auf der Seite'),
        ],
        'faq': [
            ('Wer liegt im Mausoleum?', 'Aga Khan III. (1877–1957). Er wurde in Assuan beigesetzt, wo er viele Winter verbracht hatte.'),
            ('Wer hat es bauen lassen?', 'Seine letzte Frau, die Begum, am westlichen Nilufer mit Blick über den Nil.'),
            ('Ist es auf euren Touren dabei?', 'Assuan ja, das Mausoleum nicht. Sagen Sie bei der Anfrage, wenn Sie hinüber wollen.'),
        ],
    },
    {
        'slug': 'oase-farafra',
        'name': 'Oase Farafra',
        'titel': 'Oase Farafra und die Weiße Wüste',
        'desc': 'Die Senke al-Farafra in der Westlichen Wüste, rund 300 Kilometer westlich von Asyut, mit Qasr el-Farafra als größtem Ort und rund 2.500 Einwohnern.',
        'cluster': 'fayum',
        'facts': [('~2.500', 'Einwohner'), ('Qasr el-Farafra', 'größter Ort'), ('Ta-iht', 'Name im Altertum')],
        'kurz': [
            'Die Senke al-Farafra liegt etwa 300 Kilometer westlich von Asyut in der Westlichen Wüste. Ihr größter Ort ist Qasr el-Farafra.',
            'Mit rund 2.500 Einwohnern ist sie nur dünn besiedelt. In pharaonischer Zeit hieß sie Ta-iht, „Land der Kuh".',
        ],
        'sehen': [
            'An die Senke grenzt der Nationalpark Weiße Wüste, as-Sahra al-baida, mit seinen Kreideformationen. Die Felsformen dort sind der Grund, warum die Senke überhaupt angesteuert wird.',
            'Die Senke selbst ist ein Ort mit wenigen Straßen, einem Markt und Brunnen. Wer die Weiße Wüste sieht, übernachtet meist in Farafra.',
        ],
        'lohn': [
            'Farafra ist kein Badeziel und kein Ausflug von der Küste. Es ist eine Wüstensenke, die man mit mehreren Tagen Zeit anfährt, meist über Kairo und Bahariya.',
            'Wer die Weiße Wüste sehen will, kommt an Farafra vorbei. Die Senke ist der Ort, an dem man dafür übernachtet.',
        ],
        'praktisch': [
            ('Wo', 'In der Westlichen Wüste, rund 300 Kilometer westlich von Asyut, über die Oase Bahariya erreichbar.'),
            ('In unserem Programm', 'Farafra steht auf keiner unserer Touren. Von Hurghada und Marsa Alam ist es zu weit für einen Tagesausflug; es braucht eine eigene Reise mit mehreren Tagen.'),
            ('Eintritt und Zeiten', 'Für die Senke gibt es kein Ticket. Zum Nationalpark nennen wir hier keine Zahl, weil sie sich ändert; wir bestätigen den Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/kairo-zwei-tage.html', 'Kairo', 'Kairo in zwei Tagen mit Übernachtung', 'ab 155 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Wo liegt Farafra?', 'In der Westlichen Wüste Ägyptens, rund 300 Kilometer westlich von Asyut.'),
            ('Wie viele Menschen leben dort?', 'Rund 2.500, die Senke ist dünn besiedelt. Größter Ort ist Qasr el-Farafra.'),
            ('Kommt man von Hurghada hin?', 'Nicht als Tagesausflug. Farafra braucht eine eigene Reise mit mehreren Tagen; wir fahren dorthin keine Tour.'),
        ],
    },
    {
        'slug': 'wadi-el-rayan',
        'name': 'Wadi El Rayan',
        'titel': 'Wadi El Rayan im Fayum: Seen, Wasserfälle, Schutzgebiet',
        'desc': 'Wadi El Rayan im Gouvernement Fayum: 1.759 Quadratkilometer Schutzgebiet mit zwei Seen und Wasserfällen, seit 2012 Ramsar-Gebiet.',
        'cluster': 'fayum',
        'facts': [('1.759 km²', 'Fläche'), ('2012', 'Ramsar-Gebiet'), ('Fayum', 'Gouvernement')],
        'kurz': [
            'Wadi El Rayan ist ein Naturschutzgebiet im Gouvernement Fayum, das der ägyptischen Umweltbehörde untersteht. Es ist 1.759 Quadratkilometer groß, davon 113 Quadratkilometer Wasserfläche.',
            'Seit dem 4. Juni 2012 ist es als Ramsar-Gebiet ausgewiesen, also als Feuchtgebiet von internationaler Bedeutung.',
        ],
        'sehen': [
            'Zwei Seen liegen im Tal, der obere und der untere, verbunden durch Wasserfälle. In koptischen Quellen erscheint der Ort als Pilihēy, ein Salzsee westlich von Kalamoun.',
            'Die Wasserfläche in der Wüste ist der Grund, warum das Gebiet geschützt ist: Vögel und Tiere finden dort Wasser, das es sonst weit und breit nicht gibt.',
        ],
        'lohn': [
            'Wer im Fayum ist, hat hier Wasser in einer Landschaft, die sonst aus Sand und Kalk besteht. Der Ort ist ein Ziel für einen halben Tag, nicht für einen ganzen.',
            'Der Weg dorthin führt durch das Fayum, das ohnehin einen Umweg von Kairo aus lohnt.',
        ],
        'praktisch': [
            ('Wo', 'Im Gouvernement Fayum, westlich von Kalamoun.'),
            ('In unserem Programm', 'Wadi El Rayan steht auf keiner unserer Touren. Es liegt westlich von Kairo und ist von Hurghada aus kein Tagesziel.'),
            ('Eintritt und Zeiten', 'Dazu nennen wir hier keine Zahl, weil sich beides ändert. Wir bestätigen den aktuellen Stand bei der Anfrage.'),
        ],
        'tours': [
            ('/kairo-zwei-tage.html', 'Kairo', 'Kairo in zwei Tagen mit Übernachtung', 'ab 155 € pro Person'),
            ('/kairo-ausfluege-hurghada.html', 'Kairo', 'Alle Kairo-Ausflüge ab Hurghada im Vergleich', 'ab 105 € pro Person'),
        ],
        'faq': [
            ('Was ist Wadi El Rayan?', 'Ein Naturschutzgebiet im Gouvernement Fayum mit zwei Seen und Wasserfällen, 1.759 Quadratkilometer groß.'),
            ('Seit wann ist es geschützt?', 'Als Ramsar-Gebiet ist es seit dem 4. Juni 2012 ausgewiesen.'),
            ('Fährt eine Tour dorthin?', 'Nein. Es liegt westlich von Kairo und ist von Hurghada aus kein Tagesziel.'),
        ],
    },
]


def schale():
    h = open(VORLAGE, encoding='utf-8').read()
    kopf = h[:h.index('<body>')]
    nav = h[h.index('<div class="tr-brandbar">'):h.index('<main')]
    # Die Sprachleiste der Vorlage zeigt auf die Uebersetzungen von memnonkolosse.
    # Fuer die neuen Seiten gibt es keine Uebersetzungen, also raus damit.
    nav = re.sub(r'(?s)<nav class="tr-langbar".*?</nav>\s*', '', nav)
    rest = h[h.index('</main>'):]
    rest = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', rest)
    return kopf, nav, rest


def kopf_anpassen(kopf, titel, desc, url, cluster):
    kopf = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, kopf, flags=re.S)
    kopf = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc, kopf)
    kopf = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, kopf)
    kopf = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, kopf)
    kopf = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, kopf)
    kopf = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc, kopf)
    kopf = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, kopf)
    kopf = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % desc, kopf)
    kopf = re.sub(r'\s*<link rel="alternate" hreflang="(en|ro|fr|hu|sv|nl|pl)"[^>]*>', '', kopf)
    kopf = re.sub(r'<link rel="alternate" hreflang="de" href="[^"]*">', '<link rel="alternate" hreflang="de" href="%s">' % url, kopf)
    kopf = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', '<link rel="alternate" hreflang="x-default" href="%s">' % url, kopf)
    kopf = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', kopf)
    return kopf


def lds(*objekte):
    return ''.join('<script type="application/ld+json">%s</script>\n'
                   % json.dumps(o, ensure_ascii=False) for o in objekte)


def baue(p, kopf0, nav, rest):
    url = '%s/%s.html' % (BASE, p['slug'])
    kopf = kopf_anpassen(kopf0, p['titel'], p['desc'], url, p['cluster'])
    ELTERN = {
        'kairo': ('/kairo-sehenswuerdigkeiten.html', 'Sehenswürdigkeiten Kairo'),
        'luxor': ('/luxor-sehenswuerdigkeiten.html', 'Sehenswürdigkeiten Luxor'),
        'assuan': ('/assuan-sehenswuerdigkeiten.html', 'Sehenswürdigkeiten Assuan'),
        'fayum': ('/sehenswuerdigkeiten-fayum.html', 'Sehenswürdigkeiten Fayum und Westliche Wüste'),
    }
    eltern = ELTERN[p['cluster']]

    facts = '\n'.join('<div class="fact"><b>%s</b>%s</div>' % f for f in p['facts'])
    kurz = '\n'.join('<p>%s</p>' % x for x in p['kurz'])
    sehen = '\n'.join('<p>%s</p>' % x for x in p['sehen'])
    lohn = '\n'.join('<p>%s</p>' % x for x in p['lohn'])
    prakt = '\n'.join('<tr><th>%s</th><td>%s</td></tr>' % r for r in p['praktisch'])
    tours = '\n'.join(
        '<a class="tcard" href="%s"><div class="tcard-b"><span class="tcard-badge">%s</span>'
        '<h3>%s</h3><p>%s</p></div></a>' % t for t in p['tours'])
    faq_html = '\n'.join('<details><summary>%s</summary><p>%s</p></details>' % f for f in p['faq'])
    weitere = '\n'.join('<p><a href="%s">%s</a></p>' % w for w in weitere_liste(p))

    wa = WA + 'Hallo%2C%20ich%20interessiere%20mich%20f%C3%BCr%20' + p['name'].replace(' ', '%20') + '.%20Ist%20der%20Ort%20auf%20einer%20Tour%20dabei%3F'

    main = f'''<main class="container">

<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li><a href="{eltern[0]}">{eltern[1]}</a></li>
<li aria-current="page">{p['name']}</li>
</ol>
</nav>

<h1>{p['name']}</h1>

<div class="card hero">
<div class="facts">
{facts}
</div>

<div class="cta-box">
<a class="cta-wa" href="{wa}" target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Unverbindlich anfragen</a>
<p class="smallnote">{MAIL}</p>
</div>

</div>
<section class="kurzantwort card">
<h2>Kurz gesagt</h2>
{kurz}
</section>

<div class="card">
<h2>Was Sie sehen</h2>
{sehen}
</div>

<div class="card">
<h2>Warum es sich lohnt</h2>
{lohn}
</div>

<div class="card">
<h2>Praktisch: Lage, Zugang, Eintritt</h2>
<table class="prakt"><tbody>
{prakt}
</tbody></table>
</div>

<div class="card">
<h2>Mit uns dorthin</h2>
<p>Diese Touren bringen Sie in die Stadt. Prüfen Sie vor der Buchung, ob der Ort in Ihren Tag passt; im Standardprogramm steht er nicht.</p>
<div class="tgrid">
{tours}
</div>
</div>

<div class="card" id="merkliste">
<h2>Auf die Merkliste</h2>
<p>Sehenswürdigkeiten merken und in einer Anfrage schicken</p>
<div class="planner-bar">
<button class="merken" type="button" data-sight="{p['slug']}" data-on="Auf der Merkliste ✓" data-off="Auf die Merkliste">Auf die Merkliste</button>
<a class="cta-wa" href="/reiseplaner.html">Zum Reiseplaner</a>
</div>
</div>

<div class="card faq">
<h2>Häufige Fragen</h2>
{faq_html}
</div>

<div class="card">
<h2>Weitere Sehenswürdigkeiten</h2>
{weitere}
</div>

'''

    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": eltern[1], "item": BASE + eltern[0]},
        {"@type": "ListItem", "position": 3, "name": p['name'], "item": url}]}
    ort = {"@context": "https://schema.org", "@type": "TouristAttraction", "name": p['name'],
           "description": p['desc'], "url": url,
           "address": {"@type": "PostalAddress", "addressLocality": {"kairo": "Kairo", "luxor": "Luxor", "assuan": "Assuan", "fayum": "Fayyum"}[p['cluster']],
                       "addressCountry": "EG"}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in p['faq']]}

    seite = kopf + '<body>\n' + nav + main + rest
    seite = seite.replace('</body>', lds(crumb, ort, faq) + '</body>', 1)
    datei = p['slug'] + '.html'
    open(datei, 'w', encoding='utf-8').write(seite)
    return datei


def weitere_liste(p):
    if p['cluster'] == 'kairo':
        return [('/kairo-sehenswuerdigkeiten.html', 'Alle Sehenswürdigkeiten in Kairo'),
                ('/gizeh-pyramiden.html', 'Pyramiden von Gizeh'),
                ('/mykerinos-pyramide.html', 'Mykerinos-Pyramide'),
                ('/sakkara-stufenpyramide.html', 'Sakkara und die Stufenpyramide'),
                ('/meidum-pyramide.html', 'Meidum-Pyramide'),
                ('/bubastis.html', 'Bubastis im Nildelta'),
                ('/ibn-tulun-moschee.html', 'Ibn-Tulun-Moschee'),
                ('/nmec-kairo.html', 'NMEC'),
                ('/kairo-ausfluege-hurghada.html', 'Alle Kairo-Ausflüge ab Hurghada')]
    if p['cluster'] == 'assuan':
        return [('/assuan-sehenswuerdigkeiten.html', 'Alle Sehenswürdigkeiten in Assuan'),
                ('/philae-tempel.html', 'Philae-Tempel'),
                ('/assuan-staudamm.html', 'Assuan-Staudamm'),
                ('/nubisches-dorf.html', 'Nubisches Dorf'),
                ('/assuan-tagesausflug-marsa-alam.html', 'Assuan als Tagesausflug ab Marsa Alam')]
    if p['cluster'] == 'fayum':
        return [('/sehenswuerdigkeiten-fayum.html', 'Fayum und Westliche Wüste'),
                ('/oase-farafra.html', 'Oase Farafra'),
                ('/wadi-el-rayan.html', 'Wadi El Rayan'),
                ('/kairo-ausfluege-hurghada.html', 'Alle Kairo-Ausflüge ab Hurghada')]
    return [('/luxor-sehenswuerdigkeiten.html', 'Alle Sehenswürdigkeiten in Luxor'),
            ('/tal-der-koeniginnen.html', 'Tal der Königinnen'),
            ('/tal-der-koenige.html', 'Tal der Könige'),
            ('/grab-der-nefertari.html', 'Grab der Nefertari (QV66)'),
            ('/luxor-ausfluege-hurghada.html', 'Alle Luxor-Ausflüge ab Hurghada')]


FAYUM_HUB = '''<main class="container">

<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li aria-current="page">Fayum und Westliche Wüste</li>
</ol>
</nav>

<h1>Sehenswürdigkeiten: Fayum und Westliche Wüste</h1>

<section class="kurzantwort card">
<h2>Kurz gesagt</h2>
<p>Westlich von Kairo liegt das Fayum, eine Senke mit Wasser, die seit dem Altertum bewässert wird. Noch weiter westlich beginnt die Westliche Wüste mit den Oasen und der Weißen Wüste.</p>
<p>Diese Seite sammelt die Orte, die in dieser Region liegen. Keiner davon steht auf unseren Touren; die Wege dorthin sind eigene Reisen.</p>
</section>

<div class="card">
<h2><a href="/wadi-el-rayan.html">Wadi El Rayan</a></h2>
<p>Ein Schutzgebiet im Gouvernement Fayum, 1.759 Quadratkilometer groß, mit zwei Seen, die Wasserfälle verbinden. Seit 2012 Ramsar-Gebiet.</p>
</div>

<div class="card">
<h2><a href="/oase-farafra.html">Oase Farafra</a></h2>
<p>Eine Senke in der Westlichen Wüste, rund 300 Kilometer westlich von Asyut, mit rund 2.500 Einwohnern. An sie grenzt die Weiße Wüste.</p>
</div>

<div class="card">
<h2>Wie man hinkommt</h2>
<p>Beide Ziele erreicht man von Kairo aus, nicht von der Küste. Von Hurghada oder Marsa Alam ist es kein Tagesausflug. Wenn Sie in Kairo sind und einen Tag übrig haben, sagen Sie es bei der Anfrage; wir prüfen dann, was in Ihren Aufenthalt passt.</p>
<p><a href="/kairo-ausfluege-hurghada.html">Alle Kairo-Ausflüge ab Hurghada im Vergleich</a></p>
</div>

'''


def baue_fayum_hub(kopf0, nav, rest):
    url = BASE + '/sehenswuerdigkeiten-fayum.html'
    titel = 'Sehenswürdigkeiten Fayum und Westliche Wüste'
    desc = ('Wadi El Rayan und die Oase Farafra: zwei Ziele westlich von Kairo, mit Fläche, Lage und '
            'Weg dorthin. Keines davon liegt auf unseren Touren.')
    kopf = kopf_anpassen(kopf0, titel, desc, url, 'fayum')
    seite = kopf + '<body>\n' + nav + FAYUM_HUB + rest
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Fayum und Westliche Wüste", "item": url}]}
    seite = seite.replace('</body>', lds(crumb) + '</body>', 1)
    open('sehenswuerdigkeiten-fayum.html', 'w', encoding='utf-8').write(seite)
    return 'sehenswuerdigkeiten-fayum.html'


def elternseiten_ergaenzen():
    """Traegt die neuen Seiten in die beiden Uebersichten ein, damit kein toter Zweig bleibt."""
    k = open('kairo-sehenswuerdigkeiten.html', encoding='utf-8').read()
    neu = [
        ('/mykerinos-pyramide.html', 'Mykerinos-Pyramide',
         'Die kleinste der drei Pyramiden von Gizeh, erbaut um 2540 bis 2520 vor Christus, 65 Meter hoch.'),
        ('/meidum-pyramide.html', 'Meidum-Pyramide',
         'Snofrus Bau zwischen Stufen- und echter Pyramide, südlich von Sakkara, ursprünglich 93,50 Meter hoch.'),
        ('/bubastis.html', 'Bubastis im Nildelta',
         'Die Stadt der Göttin Bastet am Rand von Zagazig, mit dem Tempel, den die 22. Dynastie ausbaute.'),
        ('/sehenswuerdigkeiten-fayum.html', 'Fayum und Westliche Wüste',
         'Wadi El Rayan und die Oase Farafra, westlich von Kairo, mit dem Weg dorthin.'),

        ('/ibn-tulun-moschee.html', 'Ibn-Tulun-Moschee',
         'Die flächengrößte Moschee Kairos und die älteste in ihrer ursprünglichen Form erhaltene, erbaut 876 bis 879 unter Ahmad ibn Tulun.'),
        ('/nilometer-roda.html', 'Nilometer auf Roda',
         'Der Wasserstandsmesser auf der Nilinsel Roda, 715/716 errichtet und 861 neu gebaut, bis 1906 in Gebrauch.'),
        ('/nmec-kairo.html', 'NMEC – Nationalmuseum der ägyptischen Zivilisation',
         'Das Museum bei Al-Fustat mit rund 50.000 Objekten und seit 2021 der Halle der königlichen Mumien.'),
        ('/stadt-der-toten-kairo.html', 'Stadt der Toten (al-Qarafa)',
         'Zwei Friedhofsbezirke am Ostrand Kairos, in denen rund 300.000 Menschen wohnen, mit Grabbauten aus allen islamischen Epochen.'),
    ]
    block = ''
    for href, name, text in neu:
        if href in k:
            continue
        block += '<div class="card">\n<h2><a href="%s">%s</a></h2>\n<p>%s</p>\n</div>\n' % (href, name, text)
    if block:
        k = k.replace('</main>', block + '</main>', 1)
        open('kairo-sehenswuerdigkeiten.html', 'w', encoding='utf-8').write(k)

    a = open('assuan-sehenswuerdigkeiten.html', encoding='utf-8').read()
    if '/aga-khan-mausoleum.html' not in a:
        karte = ('<div class="card">\n<h2><a href="/aga-khan-mausoleum.html">Aga-Khan-Mausoleum</a></h2>\n'
                 '<p>Das Grabmal des Aga Khan III. am westlichen Nilufer, errichtet von seiner Frau, der Begum.</p>\n</div>\n')
        a = a.replace('</main>', karte + '</main>', 1)
        open('assuan-sehenswuerdigkeiten.html', 'w', encoding='utf-8').write(a)

    l = open('luxor-sehenswuerdigkeiten.html', encoding='utf-8').read()
    if '/grab-der-nefertari.html' not in l:
        karte = ('<a class="tcard" href="/grab-der-nefertari.html"><div class="tcard-b"><h3>Grab der Nefertari (QV66)</h3>'
                 '<p>Das bedeutendste Grab im Tal der Königinnen, vollständig bemalt, 1904 entdeckt.</p></div></a>\n')
        marker = '<a class="tcard" href="/tal-der-koeniginnen.html">'
        i = l.find(marker)
        if i > 0:
            l = l[:i] + karte + l[i:]
            open('luxor-sehenswuerdigkeiten.html', 'w', encoding='utf-8').write(l)


if __name__ == '__main__':
    kopf0, nav, rest = schale()
    for p in PLAETZE:
        print('geschrieben:', baue(p, kopf0, nav, rest))
    print('geschrieben:', baue_fayum_hub(kopf0, nav, rest))
    elternseiten_ergaenzen()
    print('Elternseiten ergaenzt')
