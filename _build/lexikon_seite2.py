#!/usr/bin/env python3
"""Lexikon, zweite Tranche: Klimatabelle, Visum, Geld.

Nutzt den Baukasten aus lexikon_seite.py und schreibt drei weitere Seiten.

    python3 _build/lexikon_seite2.py [--apply]
"""
import importlib.util, json, re, sys

spec = importlib.util.spec_from_file_location('lex', '_build/lexikon_seite.py')
lex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lex)

MON = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August',
       'September', 'Oktober', 'November', 'Dezember']
TMAX = [22.2, 23.5, 26.2, 29.9, 33.7, 36.3, 37.4, 37.5, 35.3, 32.1, 27.8, 23.8]
TMIN = [11.6, 12.4, 15.1, 18.7, 23.1, 26.1, 27.8, 28.0, 25.6, 22.2, 17.7, 13.4]
TMIT = [16.6, 17.8, 20.7, 24.4, 28.5, 31.4, 32.7, 32.8, 30.6, 27.0, 22.4, 18.2]
REGEN = [0.7, 0.5, 1.1, 0.0, 0.4, 0.0, 0.0, 0.0, 0.0, 2.3, 2.2, 0.6]


def tabelle():
    zeilen = ['<style>.klima{width:100%;border-collapse:collapse;margin:10px 0 6px;font-size:.95rem}'
              '.klima th,.klima td{padding:7px 10px;border-bottom:1px solid #e3ecf5;text-align:right;white-space:nowrap}'
              '.klima th:first-child,.klima td:first-child{text-align:left}'
              '.klima thead th{color:#0b3a5a;font-weight:600;border-bottom:2px solid #cfe0ee}'
              '@media(max-width:560px){.klima th,.klima td{padding:6px 5px;font-size:.86rem}}</style>',
              '<div class="card">',
              '<h2>Klimatabelle Hurghada, Mittel 1991 bis 2020</h2>',
              '<table class="klima"><thead><tr><th>Monat</th><th>Höchstwert</th>'
              '<th>Tiefstwert</th><th>Tagesmittel</th><th>Regen</th></tr></thead><tbody>']
    for i, m in enumerate(MON):
        de = lambda x: ('%.1f' % x).replace('.', ',')
        zeilen.append('<tr><td>%s</td><td>%s °C</td><td>%s °C</td><td>%s °C</td><td>%s mm</td></tr>'
                      % (m, de(TMAX[i]), de(TMIN[i]), de(TMIT[i]), de(REGEN[i])))
    zeilen.append('<tr><td><b>Jahr</b></td><td><b>30,5 °C</b></td><td><b>20,1 °C</b></td>'
                  '<td><b>25,3 °C</b></td><td><b>7,9 mm</b></td></tr>')
    zeilen.append('</tbody></table>')
    zeilen.append('<p class="article-source">Monatsmittel der Klimanormalperiode 1991–2020, '
                  'Station Hurghada A.P. (WMO-Nummer 62463), Werte der Weltorganisation für '
                  'Meteorologie über NOAA NCEI. Höchst- und Tiefstwert sind Tagesmittel des '
                  'jeweiligen Monats, nicht die Extremwerte einzelner Tage.</p></div>')
    return '\n'.join(zeilen)


SEITEN = [
    {
        'datei': 'ratgeber/klimatabelle-hurghada.html',
        'titel': 'Klimatabelle Hurghada: Monatsmittel und Regen 1991–2020',
        'desc': 'Hurghada im Jahresverlauf: Tageshöchstwerte, Tiefstwerte und Regen je Monat, Mittel der Klimanormalperiode 1991 bis 2020 mit Quelle. Juli und August sind die heißesten Monate.',
        'h1': 'Klimatabelle Hurghada: Monatsmittel und Regen',
        'bildalt': 'Blick über die Küste bei Hurghada',
        'kurz': [
            'Heißester Monat ist der August mit 37,5 °C Tageshöchstwert im Mittel, dicht gefolgt vom Juli mit 37,4 °C.',
            'Kältester Monat ist der Januar mit 11,6 °C Tiefstwert im Mittel – nachts kann es am Meer frisch werden.',
            'Regen fällt fast keiner: 7,9 Millimeter im ganzen Jahr, davon 2,3 im Oktober und 2,2 im November.',
            'Die Werte sind Mittel der Klimanormalperiode 1991 bis 2020 der Station Hurghada A.P. (WMO 62463).',
            'Wassertemperatur steht hier bewusst nicht: dieser Datensatz enthält sie nicht, und geraten wird nicht.',
        ],
        'abschnitte': [
            ('So sind die Zahlen zu lesen', [
                'Die Tabelle nennt Monatsmittel, keine Extremwerte. Ein Höchstwert von 37,5 °C im August heißt: Im Durchschnitt erreicht der wärmste Tageswert dieses Monats 37,5 °C. Einzelne Tage können darüber liegen.',
                'Die Werte gelten für die Station am Flughafen Hurghada, wenige Kilometer vom Strand. Direkt am Wasser ist es im Sommer etwas weniger heiß und im Winter etwas milder als am Flughafen.',
            ], 'Klimanormalperiode 1991–2020, WMO-Station Hurghada A.P. 62463, Daten über NOAA NCEI.'),
            ('Der Jahresgang', [
                'Von November bis März ist es angenehm: Tageshöchstwerte zwischen 22 und 28 °C, nachts 12 bis 18 °C. Das ist die Zeit, in der man tagsüber wandert, Rad fährt und abends eine Jacke braucht.',
                'Von April bis Oktober steigt die Hitze schnell. Im Mai liegen die Höchstwerte schon bei 34 °C, im Juni bei 36 °C, im Juli und August bei 37 °C und mehr. Nachts kühlt es im Hochsommer kaum unter 28 °C ab.',
                'September und Oktober sind die Übergangsmonate: noch heiß, aber die Nächte werden kürzer und erträglicher.',
            ], None),
            ('Regen: fast nichts, aber nicht nichts', [
                '7,9 Millimeter im Jahr sind fast nichts. Der größte Teil fällt im Oktober und November, wenn gelegentlich ein kurzer Schauer oder ein Gewitter über die Küste zieht.',
                'Praktisch heißt das: Regenkleidung brauchen Sie nicht. Eine leichte Jacke für den Wind am Meer und für kühle Abende im Winter reicht.',
            ], 'Monatssummen des Niederschlags, gleiche Quelle und gleicher Zeitraum.'),
            ('Was die Tabelle für die Planung bedeutet', [
                'Wer Hitze nicht gut verträgt, plant zwischen November und März. Wer schwimmen und tauchen will, fährt im Sommer, zahlt dann aber mit hohen Temperaturen an Land.',
                'Für die Frage, welcher Monat für welche Tour passt, haben wir eine eigene Seite: beste Reisezeit für Hurghada, mit Blick auf Meer, Wind und Ausflüge statt nur auf Gradzahlen.',
            ], None),
        ],
        'faq': [
            ('Wie heiß wird es in Hurghada im Sommer?',
             'Im Mittel erreichen die Tageshöchstwerte im Juli 37,4 °C und im August 37,5 °C (1991–2020). Nachts kühlt es im Hochsommer kaum unter 28 °C ab.'),
            ('Wie viel regnet es in Hurghada?',
             '7,9 Millimeter im Jahr, verteilt auf wenige Tage. Der meiste Regen fällt im Oktober und November.'),
            ('Wann ist die beste Reisezeit für Hurghada?',
             'Für angenehme Temperaturen von November bis März, für Baden und Tauchen im Sommer. Details stehen auf der Seite zur besten Reisezeit.'),
            ('Warum fehlt die Wassertemperatur in der Tabelle?',
             'Weil dieser Datensatz sie nicht enthält. Wir nennen nur Werte, die belegt sind, statt eine Zahl zu schätzen.'),
        ],
        'quellen': [
            'WMO Climate Normals 1991–2020, Station Hurghada A.P. (62463), über NOAA NCEI: '
            'https://www.nodc.noaa.gov/archive/arc0216/0253808/1.1/data/0-data/Region-1-WMO-Normals-9120/Egypt/CSV/HurghadaAP_62463.csv',
            'Deutscher Wetterdienst, Klimawerte von Hurghada (Flugh.): https://rcccm.dwd.de/DWD/klima/beratung/ak/ak_624630_rw.pdf',
        ],
    },
    {
        'datei': 'ratgeber/visum-aegypten-2027.html',
        'titel': 'Visum für Ägypten: Regeln, Gebühren und Stand',
        'desc': 'Visum bei Einreise, e-Visum oder Botschaft: was für deutsche Staatsangehörige gilt, welche Gebühren ab 1. Januar 2027 steigen und welche Quelle verbindlich ist. Stand 30. Dezember 2026.',
        'h1': 'Visum für Ägypten: was 2027 gilt',
        'bildalt': 'Ankunftshalle am Flughafen Hurghada',
        'kurz': [
            'Deutsche Staatsangehörige brauchen ein Visum. Für Urlauber gibt es drei Wege: bei Einreise, vorab als e-Visum, oder vorab bei der Botschaft.',
            'Visum bei Einreise: 30 US-Dollar, ab 1. Januar 2027 dann 33 US-Dollar, zahlbar an Bankschaltern vor der Grenzkontrolle.',
            'Reisepass oder Personalausweis müssen bei Einreise noch mindestens sechs Monate gültig sein. Der Reisepass wird empfohlen.',
            'Seit 1. September 2026 ersetzt am Flughafen Kairo ein QR-Code den Visasticker; weitere Flughäfen sollen ab März 2027 folgen.',
            'Diese Seite gibt den Stand vom 30. Dezember 2026 wieder. Verbindlich ist immer die ägyptische Auslandsvertretung.',
        ],
        'abschnitte': [
            ('Drei Wege zum Visum', [
                'Bei Einreise: Am Flughafen zahlen Sie an einem Bankschalter vor der Grenzkontrolle, in Hurghada wie in Kairo. Das Visum gilt als Tourismusvisum.',
                'Vorab als e-Visum: über das offizielle Portal visa2egypt.gov.eg. Sie zahlen mit Karte und erhalten das Visum zum Ausdrucken.',
                'Vorab bei der Botschaft: ein einfaches Touristenvisum kostet 35 Euro zuzüglich 3 Euro Bearbeitungsgebühr bei der zuständigen ägyptischen Auslandsvertretung.',
            ], 'Auswärtiges Amt, Reise- und Sicherheitshinweise Ägypten, Stand 30.12.2026, Abschnitt Einreise und Zoll.'),
            ('Was sich 2027 ändert', [
                'Die Gebühr für das Visum bei Einreise steigt zum 1. Januar 2027 von 30 auf 33 US-Dollar. Der Betrag kann auch in Euro entrichtet werden; Abweichungen vor Ort sind laut Auswärtigem Amt möglich.',
                'Am Flughafen Kairo International gibt es seit dem 1. September 2026 ein digitales Verfahren: Statt eines Stickers erhalten Reisende einen QR-Code, an Selbstbedienungsterminals oder an Bankschaltern. Die Terminals sollen ausschließlich Kartenzahlung annehmen, am Bankschalter ist Barzahlung möglich. Weitere Flughäfen sollen ab März 2027 folgen.',
                'Für Kairo kann der QR-Code seit dem 1. September 2026 auch vorab über visaonarrival.gov.eg beantragt werden: 30 US-Dollar, ab 1. Januar 2027 33 US-Dollar, zuzüglich 6 US-Dollar Bearbeitungsgebühr.',
            ], 'Auswärtiges Amt, Stand 30.12.2026, Abschnitt Einreise und Zoll, dort auch der Hinweis auf mögliche Verzögerungen wegen der Umstellung.'),
            ('Reisedokument und Personalausweis', [
                'Die Einreise ist mit Reisepass, vorläufigem Reisepass, Personalausweis und Kinderreisepass möglich; ein vorläufiger Personalausweis genügt nicht. Dokumente müssen bei Einreise noch mindestens sechs Monate gültig sein.',
                'Mit dem Personalausweis sind zwei biometrische Passfotos mitzuführen. Das Visum wird dann auf ein gesondertes Blatt geklebt, das während des Aufenthalts mitgeführt und bei der Ausreise vorgelegt wird.',
                'Der Reisepass wird empfohlen, weil der Personalausweis nicht überall in Ägypten als Ausweisdokument anerkannt wird.',
            ], 'Auswärtiges Amt, Stand 30.12.2026, Abschnitt Reisedokumente.'),
            ('Sharm el Sheikh und die Sinai-Regel', [
                'Wer über Sharm el Sheikh einreist, kann dort ein Visum bei Einreise für ganz Ägypten kaufen (30 US-Dollar, ab 2027: 33 US-Dollar).',
                'Alternativ gibt es eine Einreiseerlaubnis als Stempel, das Sinai-Visum. Es erlaubt bis zu 15 Tage und nur die Orte Nuweiba, Taba, Sharm el Sheikh und Dahab.',
            ], 'Auswärtiges Amt, Stand 30.12.2026.'),
            ('Was Sie vor dem Abflug prüfen sollten', [
                'Prüfen Sie die Gültigkeit Ihres Reisedokuments: sechs Monate über die Einreise hinaus.',
                'Prüfen Sie die Seite der ägyptischen Botschaft in Berlin oder das offizielle e-Visa-Portal, wenn Sie vorab beantragen wollen.',
                'Führen Sie die Gebühr in bar mit, wenn Sie am Bankschalter zahlen wollen, und rechnen Sie am Flughafen Kairo mit Wartezeit wegen des neuen Verfahrens.',
                'Diese Seite beschreibt den Stand vom 30. Dezember 2026. Einreisebestimmungen ändern sich kurzfristig; verbindlich sind die ägyptische Auslandsvertretung und das Auswärtige Amt.',
            ], None),
        ],
        'faq': [
            ('Brauchen Deutsche ein Visum für Ägypten?',
             'Ja. Es gibt es bei Einreise am Flughafen, vorab als e-Visum über das offizielle Portal oder vorab bei der ägyptischen Botschaft.'),
            ('Was kostet das Visum bei Einreise?',
             '30 US-Dollar, ab 1. Januar 2027 dann 33 US-Dollar, zahlbar an Bankschaltern vor der Grenzkontrolle. Der Gegenwert in Euro wird ebenfalls angenommen.'),
            ('Wie lange muss der Reisepass gültig sein?',
             'Mindestens sechs Monate über die Einreise hinaus. Das gilt auch für den Personalausweis, wenn Sie damit einreisen.'),
            ('Reicht der Personalausweis für Ägypten?',
             'Die Einreise ist möglich, mit zwei biometrischen Passfotos im Gepäck. Der Reisepass wird empfohlen, weil der Personalausweis nicht überall anerkannt wird.'),
            ('Kann sich das ändern?',
             'Ja, Einreisebestimmungen ändern sich kurzfristig. Diese Seite gibt den Stand vom 30. Dezember 2026 wieder; verbindlich ist die ägyptische Auslandsvertretung.'),
        ],
        'quellen': [
            'Auswärtiges Amt, Ägypten: Reise- und Sicherheitshinweise, Stand 30.12.2026, Abschnitte Reisedokumente, Visum, Einreise und Zoll: '
            'https://www.auswaertiges-amt.de/de/service/laender/aegypten-node/aegyptensicherheit-212622',
            'Offizielles e-Visa-Portal Ägyptens: https://www.visa2egypt.gov.eg/eVisa/Home',
            'Botschaft der Arabischen Republik Ägypten in Berlin, Visa-Informationen: https://egyptian-embassy.de/',
        ],
    },
    {
        'datei': 'ratgeber/geld-wechseln-aegypten.html',
        'titel': 'Geld in Ägypten: wechseln, abheben, bezahlen',
        'desc': 'Ägyptisches Pfund, Geldautomaten, Kartenzahlung und die Deklarationsgrenze von 10.000 US-Dollar: was Urlauber in Hurghada und Marsa Alam wissen sollten.',
        'h1': 'Geld in Ägypten: wechseln, abheben, bezahlen',
        'bildalt': 'Geld und Karten vor der Abreise nach Ägypten',
        'kurz': [
            'Landeswährung ist das ägyptische Pfund (EGP). Preise in Euro sind eine Serviceleistung, keine Währung.',
            'Karten werden in touristischen Hotels und Restaurants üblicherweise akzeptiert, auf Märkten und in kleinen Läden nicht.',
            'Geldautomaten funktionieren meist mit Kreditkarte; Debitkarten wie die Girocard nur bei Banken. Es gibt einen Tageshöchstbetrag.',
            'Fremdwährungen ab einem Gegenwert von 10.000 US-Dollar sind bei der Einreise zu deklarieren, sonst ist die Ausfuhr nicht erlaubt.',
            'Bargeld für Trinkgeld und kleine Einkäufe gehört in die Tasche, nicht in den Koffer.',
        ],
        'abschnitte': [
            ('Pfund, nicht Euro', [
                'In Ägypten wird in ägyptischen Pfund bezahlt. Viele Anbieter im Tourismus rechnen in Euro und nehmen Euro an, aber der Preis in Pfund ist der Preis des Landes, und kleine Beträge lassen sich nur in Pfund bezahlen.',
                'Wechseln Sie nicht alles auf einmal. Für Trinkgeld, Taxi und Markt brauchen Sie kleine Scheine, und die bekommen Sie am ehesten am Bankschalter oder im Hotel.',
            ], 'Auswärtiges Amt, Reise- und Sicherheitshinweise Ägypten, Stand 30.12.2026, Abschnitt Geld/Kreditkarten.'),
            ('Karten und Automaten', [
                'Kartenzahlung ist in Hotels und Restaurants mit touristischem Publikum üblich. Auf Märkten, in kleinen Läden und bei Fahrern ist Bargeld die Regel.',
                'Geld abheben: mit Kreditkarte an den meisten Automaten, mit Debitkarte (Girocard, gegebenenfalls mit Maestro) nur bei Banken. Es gibt einen Höchstbetrag pro Tag.',
                'Bei Bargeldabhebungen über Bargeldtransferunternehmen wird oft der Reisepass als Identitätsnachweis verlangt. Führen Sie ihn also mit, wenn Sie diesen Weg nutzen.',
            ], 'Auswärtiges Amt, Stand 30.12.2026.'),
            ('Deklaration ab 10.000 US-Dollar', [
                'Fremdwährungen sind ab einem Gegenwert von 10.000 US-Dollar bei der Einreise zu deklarieren. Wer mehr mitnimmt und es nicht anmeldet, darf es bei der Ausreise nicht wieder ausführen.',
                'Die Ein- und Ausfuhr ägyptischer Währung ist nur in begrenztem Umfang erlaubt. Die aktuellen Grenzen nennt die ägyptische Tourismusbehörde.',
                'Verstöße gegen die Bargeldvorschriften können strafrechtlich verfolgt werden. Für normale Urlaubskassen ist das kein Thema, für größere Beträge schon.',
            ], 'Auswärtiges Amt, Stand 30.12.2026, Abschnitt Einreise und Zoll.'),
            ('Praktisch für den Tag', [
                'Nehmen Sie einen Grundstock kleiner Scheine mit, bevor Sie das Hotel verlassen. Für Trinkgeld, Getränke und den Weg zum Strand ist das der Unterschied zwischen entspannt und suchend.',
                'Heben Sie nicht am Flughafen als Erstes ab: Die Automaten dort sind oft leer oder nehmen hohe Gebühren. Ein Bankschalter in der Stadt ist die ruhigere Wahl.',
                'Bewahren Sie Quittungen von größeren Wechselvorgängen auf, bis Sie wieder ausreisen.',
            ], None),
        ],
        'faq': [
            ('Mit welcher Währung zahle ich in Ägypten?',
             'Mit ägyptischem Pfund (EGP). Euro werden im Tourismus oft angenommen, sind aber nicht die Landeswährung.'),
            ('Kann ich in Hurghada mit Karte zahlen?',
             'In Hotels und touristischen Restaurants meist ja. Auf Märkten, in kleinen Läden und bei Fahrern ist Bargeld die Regel.'),
            ('Wie viel Bargeld darf ich nach Ägypten mitnehmen?',
             'Fremdwährungen ab einem Gegenwert von 10.000 US-Dollar müssen bei der Einreise deklariert werden. Ohne Deklaration ist die Wiederausfuhr nicht erlaubt.'),
            ('Funktioniert die Girocard in Ägypten?',
             'Nur eingeschränkt: an Geldautomaten bei Banken, nicht an jedem Automaten. Kreditkarten funktionieren breiter.'),
        ],
        'quellen': [
            'Auswärtiges Amt, Ägypten: Reise- und Sicherheitshinweise, Stand 30.12.2026, Abschnitte Geld/Kreditkarten und Einreise und Zoll: '
            'https://www.auswaertiges-amt.de/de/service/laender/aegypten-node/aegyptensicherheit-212622',
        ],
    },
]

if __name__ == '__main__':
    APPLY = '--apply' in sys.argv
    vorlage = open(lex.VORLAGE, encoding='utf-8').read()
    for seite in SEITEN:
        html = lex.baue(seite, vorlage)
        if seite['datei'].startswith('ratgeber/klimatabelle'):
            # Tabelle direkt nach dem Kurzkasten einsetzen
            marke = '\n<div class="card">\n<h2>So sind die Zahlen zu lesen</h2>'
            if marke in html:
                html = html.replace(marke, '\n' + tabelle() + marke, 1)
            else:
                raise SystemExit('Marke fuer die Tabelle nicht gefunden')
        div = html.count('<div') - html.count('</div>')
        p = len(re.findall(r'<p[ >]', html)) - html.count('</p>')
        ld_ok = True
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                json.loads(m.group(1))
            except Exception as ex:
                ld_ok = False
                print('JSON-LD kaputt', seite['datei'], ex)
        print('%-52s div %+d p %+d JSON-LD %s' % (seite['datei'], div, p, 'ok' if ld_ok else 'FEHLER'))
        if APPLY and div == 0 and p == 0 and ld_ok:
            open(seite['datei'], 'w', encoding='utf-8').write(html)
    print('%s | %d Seiten' % ('GESCHRIEBEN' if APPLY else 'TROCKENLAUF', len(SEITEN)))
