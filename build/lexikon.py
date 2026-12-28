#!/usr/bin/env python3
"""Baut aegypten-lexikon.html: Begriffe, die auf unseren Touren vorkommen.

Jeder Begriff: eine kurze Erklaerung und, wo es eine Seite dazu gibt, ein Link
darauf. Keine erfundenen Zahlen, keine Jahreszahlen, keine Bewertungen.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'
VORLAGE = 'memnonkolosse.html'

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

STIL = '''<style>
.lex-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:760px){.lex-grid{grid-template-columns:1fr}}
.lex-item{border:1px solid #e3ecf5;border-radius:12px;padding:14px 16px;background:#fff}
.lex-item h2{font-size:1.02rem;color:#023e8a;margin:0 0 6px;line-height:1.35}
.lex-item p{margin:0;color:#24384a;font-size:.96rem;line-height:1.65}
.lex-item p.lex-more{margin:8px 0 0;font-size:.92rem}
.lex-item p.lex-more a{color:#0f5c86}
.lexaz{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 0}
.lexaz a{display:inline-block;border:1px solid #dce8f1;border-radius:8px;padding:3px 8px;font-size:.88rem;color:#0f5c86;text-decoration:none}
</style>
'''


def schale():
    h = open(VORLAGE, encoding='utf-8').read()
    kopf = h[:h.index('<body>')]
    nav = h[h.index('<div class="tr-brandbar">'):h.index('<main')]
    nav = re.sub(r'(?s)<nav class="tr-langbar".*?</nav>\s*', '', nav)
    start = open('index.html', encoding='utf-8').read()
    nav = re.sub(r'(?s)<nav class="tr-nav">.*?</nav>', re.search(r'(?s)<nav class="tr-nav">.*?</nav>', start).group(0), nav, count=1)
    rest = h[h.index('</main>'):]
    rest = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', rest)
    return kopf, nav, rest


def kopf_anpassen(kopf, titel, desc, url):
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
    kopf = re.sub(r'\s*<meta property="og:image[^>]*>', '', kopf)
    kopf = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', kopf)
    kopf = kopf.replace('</head>', STIL + '</head>')
    return kopf


def lds(*objekte):
    return ''.join('<script type="application/ld+json">%s</script>\n'
                   % json.dumps(o, ensure_ascii=False) for o in objekte)


def baue():
    url = BASE + '/aegypten-lexikon.html'
    titel = 'Ägypten-Lexikon: Begriffe von A bis Z'
    desc = ('Maschinenraum, Wadi, Feluke, Bakschisch, Sekalla: %d Begriffe aus dem Urlaub am Roten Meer, '
            'kurz erklärt, mit Link auf die passende Seite.' % len(BEGRIFFE))
    fehlend = [p for _, _, p, _ in BEGRIFFE if p and not os.path.exists(p.lstrip('/'))]
    assert not fehlend, 'Linkziel fehlt: %s' % fehlend

    kopf0, nav, rest = schale()
    kopf = kopf_anpassen(kopf0, titel, desc, url)

    def schluessel(wort):
        return wort.replace('Ä', 'A').replace('Ö', 'O').replace('Ü', 'U')[0]

    items = ''
    gesetzt = set()
    for begriff, text, pfad, ltext in BEGRIFFE:
        k = schluessel(begriff)
        anker = '' if k in gesetzt else ' id="%s"' % k
        gesetzt.add(k)
        mehr = ('<p class="lex-more">Mehr dazu: <a href="%s">%s</a></p>' % (pfad, ltext)) if pfad else ''
        items += ('<div class="lex-item"%s>\n<h2>%s</h2>\n<p>%s</p>\n%s\n</div>\n' % (anker, begriff, text, mehr))

    buchstaben = sorted({schluessel(b[0]) for b in BEGRIFFE if b[0].isalpha()})
    az = ''.join('<a href="#%s">%s</a>' % (b, b) for b in buchstaben)

    main = f'''<main class="container">

<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li aria-current="page">Ägypten-Lexikon</li>
</ol>
</nav>

<h1>Ägypten-Lexikon: Begriffe von A bis Z</h1>

<div class="card">
<p>Die Wörter, die auf unseren Touren fallen, und die man vorher nicht unbedingt kennt: was ein Maschinenraum ist, warum eine Sandbank verschwindet, was Bakschisch heißt und wo Sekalla liegt. Jeder Begriff ist in zwei bis drei Sätzen erklärt; wo es eine Seite dazu gibt, steht der Link darunter.</p>
<p>Die Begriffe beschreiben, was Gäste in Hurghada, Makadi Bay und Marsa Alam sehen und hören. Angaben zu Preisen und Öffnungszeiten stehen nicht hier, sondern auf der jeweiligen Seite mit Stand.</p>
</div>

<div class="card">
<div class="lexaz">{az}</div>
<div class="lex-grid">
{items}</div>
</div>

<div class="card">
<h2>Weiterlesen</h2>
<p><a href="/sehenswuerdigkeiten-fayum.html">Sehenswürdigkeiten</a> &middot; <a href="/ratgeber/">Alle Ratgeber</a> &middot; <a href="/haeufige-fragen.html">Häufige Fragen</a> &middot; <a href="/vergleiche.html">Alle Vergleiche</a></p>
<p>Ein Begriff fehlt? Schreiben Sie uns; wir nehmen ihn auf, sobald er sich belegen lässt.</p>
</div>

'''

    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Ägypten-Lexikon", "item": url}]}
    terms = []
    for begriff, text, pfad, _ in BEGRIFFE:
        t = {"@type": "DefinedTerm", "name": begriff, "description": text}
        if pfad:
            t["sameAs"] = BASE + pfad
        terms.append(t)
    lex = {"@context": "https://schema.org", "@type": "DefinedTermSet",
           "name": "Ägypten-Lexikon", "url": url, "inLanguage": "de", "hasDefinedTerm": terms}

    seite = kopf + '<body>\n' + nav + main + rest
    seite = seite.replace('</body>', lds(crumb, lex) + '</body>', 1)
    open('aegypten-lexikon.html', 'w', encoding='utf-8').write(seite)
    return len(BEGRIFFE)


if __name__ == '__main__':
    print('geschrieben: aegypten-lexikon.html, Begriffe:', baue())
