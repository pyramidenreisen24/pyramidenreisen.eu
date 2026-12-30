#!/usr/bin/env python3
"""Lexikon, dritte Tranche: SIM-Karte und Trinkwasser.

Nutzt den Baukasten aus lexikon_seite.py und schreibt zwei weitere Seiten.
Optional laesst sich das Titelbild je Seite ersetzen ('bild' = Pfadbasis unter
/images/homepage-gallery/).

    python3 _build/lexikon_seite3.py [--apply]
"""
import importlib.util, json, re, sys

spec = importlib.util.spec_from_file_location('lex', '_build/lexikon_seite.py')
lex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lex)

SEITEN = [
    {
        'datei': 'ratgeber/sim-karte-aegypten.html',
        'titel': 'SIM-Karte in Ägypten: kaufen, registrieren, online bleiben',
        'desc': 'Prepaid-Karte am Flughafen oder im Shop, Registrierung mit dem Reisepass, die TourSIM von Vodafone und die eSIM als Alternative: was Urlauber in Hurghada und Marsa Alam wissen sollten.',
        'h1': 'SIM-Karte in Ägypten: kaufen und online bleiben',
        'bildalt': 'Terrasse eines Resorts in Hurghada am Roten Meer',
        'kurz': [
            'Ohne lokale Karte sind Sie auf Hotel-WLAN, Roaming oder eine eSIM angewiesen. Wer viel unterwegs ist, fährt mit einer ägyptischen Prepaid-Karte am günstigsten.',
            'Die Karte wird auf Ihren Namen registriert. Dafür brauchen Sie den Reisepass, und der Kauf geht nur persönlich am Schalter.',
            'Vodafone führt eine eigene Linie für Touristen, die TourSIM. Sie gibt es am Flughafen und in Vodafone-Shops; Guthaben und Nachkauf laufen über die Kurzwahl *6060#.',
            'Die Anbieter veröffentlichen keine festen Flughafenpreise. Was ein Paket kostet, erfahren Sie am Schalter, und bezahlt wird bar in Pfund.',
            'Wer schon vor der Reise online sein will und die eigene Nummer für Bank-TANs behält, nimmt eine eSIM statt einer Plastikkarte.',
        ],
        'abschnitte': [
            ('Brauche ich überhaupt eine lokale Karte?', [
                'Im Hotel gibt es WLAN, am Strand oft nicht. Wer nur am Pool liegt, kommt ohne lokale Karte aus. Wer Ausflüge macht, Fotos teilt, Karten öffnet oder den Reiseleiter per WhatsApp erreichen will, merkt schnell, wo das Hotel-WLAN aufhört.',
                'Roaming über die deutsche Karte funktioniert, kostet aber je nach Tarif deutlich mehr als eine Karte vor Ort. Eine ägyptische Prepaid-Karte hat den Vorteil, dass Sie eine lokale Nummer bekommen: Damit erreichen Sie Anbieter, und Anbieter erreichen Sie.',
                'Für die Fahrt vom Flughafen zum Hotel brauchen Sie keine Karte. Wer aber den Transfer selbst organisiert oder eine Tour spontan verschiebt, ist mit einer erreichbaren Nummer entspannter.',
            ], None),
            ('Registrierung: der Reisepass ist Pflicht', [
                'Eine Prepaid-Karte in Ägypten wird auf den Namen des Nutzers registriert. Vodafone nennt für Prepaid-Leitungen als Dokumente einen gültigen Reisepass zusammen mit einem gültigen Aufenthaltstitel, einer Flüchtlingsbescheinigung oder einem E-Visum.',
                'Für Urlauber heißt das praktisch: mit dem Reisepass und dem Einreisenachweis zum Schalter gehen. Der Verkauf geht nicht über einen Automaten und nicht über eine Begleitperson, der Kauf findet persönlich statt, und der Schalter kopiert die Dokumente.',
                'Nehmen Sie den Reisepass also mit, wenn Sie eine Karte kaufen wollen, und nicht nur die Kopie im Koffer.',
            ], 'Vodafone Egypt, „Required documents“ für Prepaid-Leitungen, abgerufen am 30.12.2026.'),
            ('Flughafen oder Stadt', [
                'Vodafone verkauft die TourSIM laut eigener Angabe in den Flughafengeschäften und in jedem Vodafone-Laden in Ägypten. Am Flughafen Hurghada stehen die Schalter in der Ankunftshalle; nach Berichten von Reisenden passiert man sie auf dem Weg zur Gepäckausgabe.',
                'Der Flughafen ist der bequemste Ort, aber nicht der ruhigste: Wenn mehrere Maschinen gleichzeitig landen, steht man an. Wer erst am zweiten Tag eine Karte braucht, geht in einen Laden in der Stadt, dort ist mehr Zeit für Fragen zu Paket und Gültigkeit.',
                'Verlassen Sie sich nicht darauf, dass die Schalter rund um die Uhr besetzt sind. Reisende berichten, dass bei nächtlicher Ankunft nicht jeder Schalter besetzt war. Wer nachts landet, plant für die erste Nacht besser mit dem WLAN im Hotel und kauft die Karte am nächsten Tag.',
            ], 'Vodafone Egypt, „Tourist line“, abgerufen am 30.12.2026; Lage und Öffnungszeiten der Schalter nach simlino.de, „SIM-Karte Hurghada Flughafen“, Stand 25.12.2026.'),
            ('Die TourSIM von Vodafone', [
                'Die TourSIM ist eine Linie, die Vodafone ausdrücklich nur an Touristen verkauft. Sie enthält ein Datenpaket sowie Inlands- und Auslandsminuten.',
                'Guthaben abfragen, Paket nachkaufen und weitere Dienste erreichen Sie über die Kurzwahl *6060#. Das funktioniert ohne App und ohne Internet.',
                'Was außerhalb des Pakets kostet: eine Inlandsminute oder SMS 0,19 ägyptische Pfund, ein Megabyte 0,19 Pfund. Wer das Paket sprengt, zahlt also nicht sofort absurd viel, sollte aber rechtzeitig nachbuchen.',
            ], 'Vodafone Egypt, „Tourist line“, Bedingungen und Preise außerhalb des Pakets, abgerufen am 30.12.2026.'),
            ('Was es kostet', [
                'Die Anbieter veröffentlichen keine festen Flughafenpreise, und die Schalter nennen unterschiedliche Pakete. Eine belastbare Zahl für „die“ Touristen-SIM gibt es deshalb nicht.',
                'Zur Orientierung, ausdrücklich als Momentaufnahme: Ein Reiseblog hat im Februar 2026 an den Schaltern am Flughafen Hurghada 505 ägyptische Pfund für 30 GB bei Vodafone (28 Tage) und 560 Pfund für 30 GB bei Orange (30 Tage) notiert, dazu 300 Pfund vor Steuern für 20 GB bei WE. Der Blog hat diese Werte im Dezember 2026 veröffentlicht und weist selbst darauf hin, dass die Anbieter sie nicht offiziell nennen.',
                'Behandeln Sie diese Beträge als Größenordnung, nicht als Preis. Nehmen Sie Bargeld in Pfund mit, und fragen Sie am Schalter nach Gültigkeit und Datenvolumen, bevor Sie zahlen.',
            ], 'simlino.de, „SIM-Karte Hurghada Flughafen“, Stand 25.12.2026, dort mit Verweis auf Schalternotizen vom Februar 2026. Preise ändern sich.'),
            ('eSIM statt Plastikkarte', [
                'Eine eSIM ist ein Profil, das Sie vor der Reise auf Ihr Handy laden. Sie brauchen dafür kein Geschäft und keine Warteschlange, und die deutsche Karte bleibt im Gerät.',
                'Der Vorteil: Sie sind nach der Landung sofort online, und Ihre gewohnte Nummer bleibt für Bank-TANs und Anrufe erreichbar. Der Nachteil: Sie haben keine ägyptische Nummer, und manche Dienste vor Ort arbeiten mit Rückruf auf eine lokale Nummer.',
                'Voraussetzung ist ein Handy, das eSIM unterstützt und keinen Netlock hat. Prüfen Sie das vor der Reise beim Anbieter Ihres Vertrags, nicht erst am Flughafen.',
            ], None),
            ('Damit es unterwegs klappt', [
                'Prüfen Sie vor der Abreise, ob Ihr Handy für fremde Karten offen ist. Ein gebrandetes Gerät aus einem Vertrag kann eine andere Karte ablehnen.',
                'Notieren Sie die neue Nummer oder speichern Sie sie im Telefon, bevor Sie die Verpackung wegwerfen. Die Nummer auf der Karte ist die, unter der Sie erreichbar sind.',
                'Buchen Sie nach, bevor das Paket abläuft, nicht danach. Über *6060# sehen Sie den Stand auch ohne Internet.',
                'Wenn Sie zu zweit reisen, reicht oft eine Karte: Das Handy mit der lokalen Karte kann einen Hotspot für das zweite Gerät aufmachen.',
            ], None),
        ],
        'faq': [
            ('Wo bekomme ich in Hurghada eine SIM-Karte?',
             'Am Flughafen in den Schaltern der Anbieter und in den Läden in der Stadt. Vodafone verkauft die Touristenlinie laut eigener Angabe in den Flughafengeschäften und in jedem Vodafone-Laden.'),
            ('Brauche ich dafür den Reisepass?',
             'Ja. Prepaid-Karten werden auf den Namen registriert. Vodafone verlangt einen gültigen Reisepass zusammen mit einem Aufenthaltstitel, einer Flüchtlingsbescheinigung oder einem E-Visum, und der Schalter kopiert die Dokumente.'),
            ('Was kostet eine Touristen-SIM in Hurghada?',
             'Feste Preise veröffentlichen die Anbieter nicht. Als Orientierung wurden im Februar 2026 an den Flughafenschaltern 505 Pfund für 30 GB bei Vodafone und 560 Pfund für 30 GB bei Orange notiert. Fragen Sie am Schalter nach dem aktuellen Paket.'),
            ('Reicht eine eSIM oder brauche ich eine lokale Karte?',
             'Für Daten reicht eine eSIM, und Sie sind sofort nach der Landung online. Eine lokale Karte brauchen Sie nur, wenn Sie eine ägyptische Nummer haben wollen, etwa für Rückrufe oder um Anbieter direkt zu erreichen.'),
            ('Kann ich meine deutsche SIM-Karte behalten?',
             'Ja. Entweder als zweite Karte im Gerät oder als eSIM. Achten Sie darauf, dass Datenverbindungen über die ägyptische Karte laufen, sonst zahlen Sie Roaming.'),
        ],
        'quellen': [
            'Vodafone Egypt, „Tourist line“, Bedingungen, Verkaufsstellen und Preise außerhalb des Pakets: '
            'https://web.vodafone.com.eg/en/tourist-line (abgerufen am 30.12.2026)',
            'Vodafone Egypt, „Required documents“ für Prepaid-Leitungen: '
            'https://web.vodafone.com.eg/en/required-documents (abgerufen am 30.12.2026)',
            'simlino.de, „SIM-Karte Hurghada Flughafen“, Stand 25.12.2026, mit Schalternotizen vom Februar 2026: '
            'https://simlino.com/de/ratgeber/sim-karte-hurghada-flughafen/',
        ],
    },
    {
        'datei': 'ratgeber/trinkwasser-aegypten.html',
        'titel': 'Trinkwasser in Ägypten: Leitungswasser, Flaschen, Eis',
        'desc': 'Leitungswasser ist in Ägypten kein Trinkwasser, auch nicht zum Zähneputzen. Was das Auswärtige Amt rät, warum Kohlensäure hilft und worauf Sie auf Tour achten sollten.',
        'h1': 'Trinkwasser in Ägypten: was Sie trinken und was nicht',
        'bildalt': 'Getränke an Deck eines Bootes vor Hurghada',
        'bild': 'covered-boat-lounge',
        'kurz': [
            'Leitungswasser ist in Ägypten kein Trinkwasser. Das Auswärtige Amt rät ausdrücklich davon ab, auch für die Zähne.',
            'Wer keine Flasche zur Hand hat, nimmt abgekochtes, gefiltertes oder desinfiziertes Wasser – nicht das Wasser aus dem Hahn.',
            'Flaschenwasser mit Kohlensäure hat einen praktischen Vorteil: Eine schon geöffnete Flasche fällt leichter auf.',
            'Für Hurghada und Marsa Alam sind EHEC-Erkrankungen gemeldet worden. Hauptquellen sind roh gegessenes Obst und Gemüse sowie nicht durchgegartes Fleisch.',
            'Auf einer Bootstour gehört eine eigene Flasche in den Rucksack, und im Hochsommer trinken Sie mehr, als der Durst Ihnen sagt.',
        ],
        'abschnitte': [
            ('Warum das Leitungswasser nicht in die Flasche gehört', [
                'Das Auswärtige Amt ist in seinen Reise- und Sicherheitshinweisen zu Ägypten eindeutig: Trinken Sie ausschließlich Wasser sicheren Ursprungs, nie Leitungswasser.',
                'Dieselbe Empfehlung gilt für alles, was mit Wasser zu tun hat: Geschirr spülen und Zähne putzen eingeschlossen. Steht kein Flaschenwasser zur Verfügung, rät das Amt zu gefiltertem, desinfiziertem oder abgekochtem Wasser.',
                'Das ist keine Vorsicht für empfindliche Mägen, sondern die offizielle Empfehlung für alle Reisenden. Wer sich daran hält, erspart sich den häufigsten Grund für einen verlorenen Urlaubstag.',
            ], 'Auswärtiges Amt, Reise- und Sicherheitshinweise Ägypten, Stand 30.12.2026, Abschnitt Gesundheit, Hinweise zu Durchfallerkrankungen.'),
            ('Flaschenwasser: kaufen, prüfen, mitnehmen', [
                'Flaschenwasser gibt es in jedem Supermarkt, im Hotel und an den Kiosken an der Straße. Nehmen Sie eine Flasche mit Kohlensäure, wenn Sie sicher sein wollen: Bei einer bereits geöffneten Flasche entweicht die Kohlensäure, und der Verschluss lässt sich leichter lösen.',
                'Kaufen Sie für den Tag, nicht für die Woche. Eine Flasche, die in der Sonne im Bus stand, ist kein gutes Getränk mehr.',
                'Für Kinder nehmen Sie eigene Flaschen mit und füllen sie morgens. Das ist billiger als jede Flasche unterwegs und Sie wissen, was drin ist.',
            ], 'Auswärtiges Amt, Stand 30.12.2026, Abschnitt Gesundheit: Empfehlung, Flaschenwasser mit Kohlensäure zu kaufen, um geöffnete Flaschen zu erkennen.'),
            ('Eis, Salat und Obst', [
                'Eiswürfel werden in Ägypten häufig aus Leitungswasser gemacht. Für Hurghada wird Leitungswasser unter anderem für Eiswürfel, zum Zähneputzen, zum Kochen und für den Salat nicht empfohlen. Wer empfindlich ist, bestellt Getränke ohne Eis.',
                'Rohes Obst und Gemüse sind laut Auswärtigem Amt die wichtigsten EHEC-Quellen in Ägypten. Das heißt nicht, dass Sie nichts Frisches essen sollen, aber: selbst schälen, selbst waschen, und keine angeschnittenen Früchte nehmen, die seit Stunden in der Sonne stehen.',
                'In Hotels und guten Restaurants wird in der Regel mit Trinkwasser gearbeitet. Eine Garantie ist das nicht, aber das Risiko ist dort kleiner als am Straßenstand.',
            ], 'Auswärtiges Amt, Stand 30.12.2026; wellblue, Trinkwasserqualität Hurghada (Einschätzung zur Nutzung von Leitungswasser).'),
            ('Hurghada und Marsa Alam: was gemeldet wurde', [
                'Das Auswärtige Amt berichtet, dass in den vergangenen Jahren wiederholt EHEC-Erkrankungen nach oder während eines Ägyptenaufenthalts gemeldet wurden, insbesondere bei Rückkehr aus Hurghada und Marsa Alam.',
                'EHEC kann als Komplikation ein hämolytisch-urämisches Syndrom auslösen, mit Gefahr des Nierenversagens. Das klingt dramatischer, als es für die meisten Reisenden ist, ist aber der Grund, warum die Wasser- und Lebensmittelhygiene hier ernster genommen wird als in anderen Urlaubsländern.',
                'Praktisch bedeutet das: Wasser aus der Flasche, Obst geschält, Fleisch durchgegart. Mehr steht nicht dahinter.',
            ], 'Auswärtiges Amt, Stand 30.12.2026, Abschnitt Gesundheit, EHEC-Hinweis für Hurghada und Marsa Alam.'),
            ('Auf der Tour', [
                'Auf unseren Bootstouren und Tagesausflügen ist Trinkwasser an Bord. Nehmen Sie trotzdem eine eigene Flasche mit: Auf dem Rückweg, im Bus und am Strand ist der nächste Kiosk manchmal weit.',
                'Im Hochsommer liegt die Lufttemperatur über 35 Grad, auf dem Boot kommt die Sonne von oben und vom Wasser zurück. Trinken Sie, bevor der Durst kommt; Durst ist schon ein spätes Signal.',
                'Wer zu Kreislaufproblemen neigt, plant Schattenpausen ein. Das gehört zur Tagesplanung, nicht zur Ausrüstung.',
            ], 'Klimawerte für Hurghada: siehe die Klimatabelle auf dieser Seite.'),
            ('Wenn es Sie doch erwischt', [
                'Durchfall ist die häufigste Reiseerkrankung in Ägypten. In den meisten Fällen hilft vor allem Flüssigkeit: Wasser, Tee, salzige Brühe. Elektrolyt-Pulver aus der Apotheke ist die zuverlässigere Variante als zuckrige Limonade.',
                'Gehen Sie zum Arzt, wenn Blut im Stuhl ist, hohes Fieber dazukommt oder der Durchfall mehrere Tage anhält. Bei Blut im Stuhl ist der EHEC-Hinweis wichtig: Dann gehört die Behandlung in ärztliche Hand.',
                'Packen Sie ein paar Beutel Elektrolytpulver und ein Fieberthermometer ein. Beides kostet zu Hause wenig und spart vor Ort den Weg in die nächste Apotheke.',
            ], None),
        ],
        'faq': [
            ('Kann man in Ägypten Leitungswasser trinken?',
             'Nein. Das Auswärtige Amt rät ausdrücklich davon ab und empfiehlt ausschließlich Wasser sicheren Ursprungs, also Flaschenwasser oder abgekochtes, gefiltertes beziehungsweise desinfiziertes Wasser.'),
            ('Kann ich mir mit Leitungswasser die Zähne putzen?',
             'Das Auswärtige Amt rät, auch zum Zähneputzen und zum Spülen von Geschirr Trinkwasser zu verwenden. Mit einer Flasche neben dem Waschbecken ist das kein Aufwand.'),
            ('Wie erkenne ich, ob eine Wasserflasche schon offen war?',
             'Kaufen Sie Flaschen mit Kohlensäure. Ist die Flasche schon geöffnet worden, entweicht die Kohlensäure, und der Verschluss sitzt lockerer.'),
            ('Ist Eis im Getränk ein Problem?',
             'Eiswürfel werden häufig aus Leitungswasser gemacht. Für Hurghada wird Leitungswasser unter anderem für Eiswürfel nicht empfohlen. Wer empfindlich ist, bestellt Getränke ohne Eis.'),
            ('Was ist mit Salat und Obst?',
             'Rohes Obst und Gemüse sind laut Auswärtigem Amt die wichtigsten EHEC-Quellen in Ägypten. Schälen Sie Obst selbst und meiden Sie angeschnittene Früchte, die lange in der Wärme stehen.'),
        ],
        'quellen': [
            'Auswärtiges Amt, Ägypten: Reise- und Sicherheitshinweise, Stand 30.12.2026, Abschnitt Gesundheit (Trinkwasserhygiene, Durchfallerkrankungen, EHEC): '
            'https://www.auswaertiges-amt.de/de/service/laender/aegypten-node/aegyptensicherheit-212622',
            'wellblue, Trinkwasserqualität im Urlaub: Hurghada, Einschätzung zur Nutzung von Leitungswasser (Trinken, Zähneputzen, Kochen, Eiswürfel): '
            'https://www.wellblue.com/trinkwasserqualitaet-urlaub/aegypten/hurghada/',
        ],
    },
]


def setze_bild(html, seite):
    """Ersetzt das Titelbild, wenn die Seite ein eigenes Motiv nennt."""
    basis = seite.get('bild')
    if not basis:
        return html
    alt = seite['bildalt']
    neu = ('<div class="card hero article-hero"><picture>'
           '<source srcset="/images/homepage-gallery/%s-480.webp 480w, /images/homepage-gallery/%s.webp 720w" '
           'type="image/webp" sizes="(max-width: 700px) 340px, 480px">'
           '<img srcset="/images/homepage-gallery/%s-480.webp 480w, /images/homepage-gallery/%s.webp 720w" '
           'sizes="(max-width: 700px) 340px, 480px" src="/images/homepage-gallery/%s.webp" '
           'width="690" height="460" loading="eager" decoding="async" alt="%s"></picture></div>'
           % (basis, basis, basis, basis, basis, alt))
    return re.sub(r'<div class="card hero article-hero">.*?</div>', neu, html, count=1, flags=re.S)


if __name__ == '__main__':
    APPLY = '--apply' in sys.argv
    vorlage = open(lex.VORLAGE, encoding='utf-8').read()
    for seite in SEITEN:
        html = setze_bild(lex.baue(seite, vorlage), seite)
        div = html.count('<div') - html.count('</div>')
        p = len(re.findall(r'<p[ >]', html)) - html.count('</p>')
        ld_ok = True
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                json.loads(m.group(1))
            except Exception as ex:
                ld_ok = False
                print('JSON-LD kaputt', seite['datei'], ex)
        print('%-46s div %+d p %+d JSON-LD %s' % (seite['datei'], div, p, 'ok' if ld_ok else 'FEHLER'))
        if APPLY and div == 0 and p == 0 and ld_ok:
            open(seite['datei'], 'w', encoding='utf-8').write(html)
    print('%s | %d Seiten' % ('GESCHRIEBEN' if APPLY else 'TROCKENLAUF', len(SEITEN)))
