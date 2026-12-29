#!/usr/bin/env python3
"""Fehlende niederlaendische Themenseiten (Hubs).

Baut auf der Vorlage nl/paradise-island-hurghada.html auf, ohne Buchungsblock.
hreflang kommt aus der deutschen Stammsseite, ergaenzt um nl, x-default auf deutsch.

Aufruf: python3 _build/nl_hubs.py [--apply]
"""
import os
import re
import sys

VORLAGE = 'nl/paradise-island-hurghada.html'
BASIS = 'https://pyramidenreisen.eu'
SPRACHEN = ('de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv')
START = {'de': '/', 'en': '/en/', 'fr': '/fr/', 'hu': '/hu/', 'nl': '/nl/', 'pl': '/pl/', 'ro': '/ro/', 'sv': '/sv/'}
LABEL = {'de': 'Sprache', 'en': 'Language', 'fr': 'Langue', 'hu': 'Nyelv',
         'nl': 'Taal', 'pl': 'Język', 'ro': 'Limbă', 'sv': 'Språk'}


def ohne_video_skript(text):
    """Entfernt den Video-Lightbox-Block der Vorlage (gehoert zu einer anderen Tour)."""
    marke = "<script>\ndocument.addEventListener('click'"
    i = text.find(marke)
    if i < 0:
        return text
    j = text.find('</script>', i)
    if j < 0:
        return text
    return text[:i] + text[j + len('</script>'):].lstrip('\n')


def jsonld(h1, desc, pfad, preis=None, kinder=None, art='TouristTrip'):
    """Strukturierte Daten der Seite selbst: Breadcrumb und, bei Touren, die Tour.

    Die Vorlage bringt fremde Bloecke mit (Video, andere Tour); die werden ersetzt,
    nicht uebernommen.
    """
    import json as _json
    url = BASIS + pfad
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASIS + '/nl/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Alle excursies',
         'item': BASIS + '/nl/alle-excursies.html'},
        {'@type': 'ListItem', 'position': 3, 'name': h1, 'item': url}]}
    graph = [crumbs]
    if preis is not None:
        trip = {'@type': 'TouristTrip', 'name': h1, 'description': desc, 'url': url,
                'inLanguage': 'nl',
                'provider': {'@type': 'Organization', 'name': 'Pyramiden Reisen EU',
                             'url': BASIS + '/', 'telephone': '+201281758065'},
                'offers': {'@type': 'Offer', 'price': str(preis), 'priceCurrency': 'EUR',
                           'availability': 'https://schema.org/InStock', 'url': url,
                           'priceValidUntil': '2027-12-31'}}
        graph.append(trip)
    block = _json.dumps({'@context': 'https://schema.org', '@graph': graph},
                        ensure_ascii=False)
    return '<script type="application/ld+json">' + block + '</script>'


def leiste(satz, eigene='nl'):
    """Achtsprachige Leiste: vorhandene Sprachen verlinkt, fehlende auf die Startseite."""
    a = []
    for sp in SPRACHEN:
        ziel = satz.get(sp) or START[sp]
        if not ziel.startswith('/'):
            ziel = '/' + ziel
        cur = ' aria-current="true"' if sp == eigene else ''
        a.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (ziel, sp, sp, cur, sp.upper()))
    return ('<nav class="tr-langbar" aria-label="%s"><div class="tr-langbar-in">%s</div></nav>'
            % (LABEL[eigene], ''.join(a)))

FEHLT = []

TABELLEN_CSS = ('<style>\n.hub-vergleich{width:100%;border-collapse:collapse;font-size:.96rem}\n'
                '.hub-vergleich th,.hub-vergleich td{text-align:left;padding:8px 10px;'
                'border-bottom:1px solid #e3ecf5;vertical-align:top}\n'
                '.hub-vergleich th{background:#f4f8fc;color:#0b3a5a;font-weight:700;font-size:.9rem}\n'
                '.hub-vergleich td.name{font-weight:600;color:#12324f}\n'
                '.hub-vergleich tr:last-child td{border-bottom:0}\n'
                '@media(max-width:640px){.hub-vergleich thead{display:none}'
                '.hub-vergleich,.hub-vergleich tbody,.hub-vergleich tr,.hub-vergleich td'
                '{display:block;width:100%}'
                '.hub-vergleich tr{border:1px solid #e3ecf5;border-radius:10px;margin:0 0 10px;'
                'padding:6px 10px}.hub-vergleich td{border:0;padding:4px 0}'
                '.hub-vergleich td::before{content:attr(data-label);display:block;'
                'font-size:.78rem;color:#4a6a83;text-transform:uppercase;letter-spacing:.03em}'
                '.hub-vergleich td.name::before{display:none}}\n</style>\n')

WA = ('<div class="card"><h2>Vragen?</h2><p>Stuur ons een bericht via WhatsApp. '
      'Wij antwoorden in het Nederlands.</p><p>WhatsApp: +20 128 175 8065<br>'
      '24 uur per dag (Egyptische tijd).</p></div>')


def kopf(titel, desc, pfad, de_pfad):
    with open(VORLAGE, encoding='utf-8') as fh:
        s = fh.read()
    pre = s[:s.find('<main')]
    suf = s[s.find('</main>') + len('</main>'):]

    def einmal(pat, rep, text):
        neu = re.sub(pat, rep, text, count=1)
        assert neu != text, pat
        return neu

    pre = einmal(r'<title>.*?</title>', '<title>%s</title>' % titel, pre)
    pre = einmal(r'<meta name="description" content="[^"]*">>*',
                 '<meta name="description" content="%s">' % desc, pre)
    pre = einmal(r'<link rel="canonical" href="[^"]*">',
                 '<link rel="canonical" href="%s%s">' % (BASIS, pfad), pre)
    pre = einmal(r'<meta property="og:title" content="[^"]*">>*',
                 '<meta property="og:title" content="%s">' % titel, pre)
    pre = einmal(r'<meta property="og:description" content="[^"]*">>*',
                 '<meta property="og:description" content="%s">' % desc, pre)
    pre = einmal(r'<meta property="og:url" content="[^"]*">',
                 '<meta property="og:url" content="%s%s">' % (BASIS, pfad), pre)
    pre = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', pre)
    # Bilder und Video der Vorlage gehoeren zu einer anderen Tour
    pre = re.sub(r'<meta property="og:image"[^>]*>\s*', '', pre)
    pre = re.sub(r'<meta property="og:image:alt"[^>]*>\s*', '', pre)
    pre = re.sub(r'<meta name="twitter:image[^"]*"[^>]*>\s*', '', pre)
    pre = re.sub(r'<link rel="preload" as="image"[^>]*>\s*', '', pre)

    with open(de_pfad, encoding='utf-8') as fh:
        ds = fh.read()
    alts = dict(re.findall(
        r'<link rel="alternate" hreflang="([^"]+)" href="https://pyramidenreisen\.eu/([^"]+)"', ds))
    satz = {sp: alts[sp] for sp in SPRACHEN if sp in alts}
    satz['nl'] = pfad.lstrip('/')
    zeilen = ['<link rel="alternate" hreflang="%s" href="%s/%s">' % (sp, BASIS, satz[sp])
              for sp in SPRACHEN if sp in satz]
    ziel = satz.get('de') or satz.get('en') or pfad.lstrip('/')
    zeilen.append('<link rel="alternate" hreflang="x-default" href="%s/%s">' % (BASIS, ziel))
    pre = pre.replace('</head>', '\n'.join(zeilen) + '\n</head>', 1)
    pre = re.sub(r'"name": "[^"]{5,120}"', '"name": "%s"' % titel.split(':')[0], pre, count=1)
    return pre, suf, satz


def tabelle(zeilen, kopf=None):
    kopf = kopf or ('Aanbod', 'Duur', 'Prijs', 'Wat je krijgt')
    t = ['<table class="hub-vergleich"><thead><tr>' +
         ''.join('<th>%s</th>' % k for k in kopf) + '</tr></thead><tbody>']
    for name, url, dauer, preis, was in zeilen:
        t.append('<tr><td class="name" data-label="Aanbod"><a href="%s">%s</a></td>'
                 '<td data-label="Duur">%s</td><td data-label="Prijs">%s</td>'
                 '<td data-label="Wat je krijgt">%s</td></tr>' % (url, name, dauer, preis, was))
    t.append('</tbody></table>')
    return ''.join(t)


def baue(pfad, titel, desc, h1, lead, karten, siehe, apply):
    pre, suf, satz = kopf(titel, desc, pfad, DE[pfad])
    out = [TABELLEN_CSS]
    out.append('<main class="container">')
    out.append('<nav class="breadcrumb" aria-label="Kruimelpad"><a href="/nl/">Home</a> '
               '&rsaquo; <a href="/nl/alle-excursies.html">Alle excursies</a> &rsaquo; '
               '<span>%s</span></nav>' % h1)
    out.append('<h1>%s</h1>' % h1)
    out.append('<p style="font-size:1.05rem;margin:0 0 10px">%s</p>' % lead)
    out.append(karten)
    out.append(WA)
    for u, t in siehe:
        if not os.path.exists(u.lstrip('/')):
            FEHLT.append(u.lstrip('/'))
    out.append('<div class="card"><h2>Past er ook bij</h2><ul class="clean">' +
               ''.join('<li><a href="%s">%s</a></li>' % (u, t) for u, t in siehe) + '</ul></div>')
    out.append('</main>')
    JSONLD = jsonld(h1, desc, pfad)
    text = pre + '\n'.join(out) + suf
    text = re.sub(r'<nav class="tr-langbar".*?</nav>', leiste(satz), text, count=1, flags=re.S)
    text = ohne_video_skript(text)
    bloecke = re.findall(r'<script type="application/ld[+]json">.*?</script>', text, re.S)
    if bloecke:
        text = text.replace(bloecke[0], JSONLD, 1)
        for b in bloecke[1:]:
            text = text.replace(b, '', 1)
    print(('geschreven: ' if apply else 'waere geschrieben: ') + pfad)
    if apply:
        with open(pfad.lstrip('/'), 'w', encoding='utf-8') as fh:
            fh.write(text)


DE = {
    '/nl/duiken-padi-hurghada.html': 'tauchen-padi-hurghada.html',
    '/nl/kloosters-en-tempel-hurghada.html': 'kloester-und-tempel-hurghada.html',
    '/nl/excursies-vanaf-marsa-alam.html': 'marsa-alam-ausfluege.html',
    '/nl/vluchten-naar-egypte.html': 'fluege-aegypten.html',
    '/nl/cultuur-geschiedenis-hurghada.html': 'kultur-geschichte-hurghada.html',
}


def main():
    apply = '--apply' in sys.argv

    baue('/nl/duiken-padi-hurghada.html',
         'Duiken en PADI-cursussen in Hurghada: de drie vormen',
         'Duiken in Hurghada: kennismakingsduik vanaf 45 €, PADI Open Water 300 €, '
         'PADI Advanced 280 € per persoon. Wat het verschil is en voor wie wat past.',
         'Duiken en PADI-cursussen in Hurghada',
         'Drie manieren om het water in te gaan: kennismaken, het certificaat halen of '
         'doorgaan naar het volgende niveau. Alles met instructeur, alles aan het rif '
         'voor Hurghada.',
         '''<div class="card"><h2>Kort gezegd</h2>
<p>Drie routes het water in: de kennismakingsduik vanaf 45 € per persoon voor één duik
met instructeur, zonder certificaat en zonder cursus. PADI Open Water Diver is het
certificaat zelf en kost 300 € per persoon voor drie dagen. Wie dat al heeft, gaat verder
met Advanced Open Water: twee dagen, vijf duiken, 280 €.</p>
<p>De Rode Zee is een van de beste duikgebieden ter wereld en Hurghada ligt er middenin.
Zicht van twintig tot dertig meter is normaal, en het water is het hele jaar aangenaam.</p>
<h2 style="margin-top:18px">De drie opties naast elkaar</h2>''' +
         tabelle([
             ('Kennismakingsduik', '/nl/kennismakingsduik-hurghada.html', 'ca. 8 uur',
              'vanaf 45 € p.p.', 'één duik met instructeur, zonder certificaat'),
             ('PADI Open Water Diver', '/nl/padi-open-water-hurghada.html', '3 dagen',
              '300 € p.p.', 'het certificaat: theorie, oefenen in ondiep water, vier duiken'),
             ('PADI Advanced Open Water', '/nl/padi-advanced-hurghada.html', '2 dagen',
              '280 € p.p.', 'vijf duiken in zee, lunch op de duikboot'),
         ]) +
         '''<p class="smallnote">De prijzen staan zoals ze op de pagina van de betreffende
excursie staan. Kinderen: onder 4 jaar gratis, vanaf 5 jaar de helft.</p>
<h2 style="margin-top:18px">Zo kies je</h2>
<ul><li>Nooit gedoken? Kennismakingsduik. Eén duik, instructeur naast je, daarna weet je of het iets voor je is.</li>
<li>Je wilt op elke vakantie kunnen duiken? Open Water. Drie dagen, daarna een certificaat voor de rest van je leven.</li>
<li>Je hebt Open Water en wilt dieper en zelfstandiger? Advanced. Twee dagen, vijf duiken.</li></ul>
<h2 style="margin-top:18px">Vanaf Marsa Alam</h2>
<p>Ook vanuit het zuiden kun je duiken: twee duiken op een dag vanaf je hotel in Marsa Alam.
Zie <a href="/nl/duiken-marsa-alam.html">duiken vanaf Marsa Alam</a>.</p></div>''',
         [('/nl/excursies-vanaf-marsa-alam.html', 'Excursies vanaf Marsa Alam'),
          ('/nl/alle-excursies.html', 'Alle excursies in Hurghada')], apply)

    baue('/nl/kloosters-en-tempel-hurghada.html',
         'Kloosters en tempels vanaf Hurghada: Antonius, Paulus en Dendera',
         'Twee dagtochten vanaf Hurghada: de kloosters van Sint-Antonius en Sint-Paulus '
         'vanaf 50 €, de Hathortempel in Dendera vanaf 70 € per persoon.',
         'Kloosters en tempels vanaf Hurghada',
         'Twee bestemmingen die bijna niemand op de lijst heeft: de kloosters van Sint-Antonius '
         'en Sint-Paulus in de woestijn, de oudste kloosterplek van Egypte, en de Hathortempel '
         'in Dendera met de reliëfs op het plafond.',
         '''<div class="card"><h2>De excursies</h2>''' +
         tabelle([
             ('Kloosters Sint-Antonius en Sint-Paulus',
              '/nl/kloosters-antonius-paulus.html', 'ca. 11 uur', 'vanaf 50 € p.p.',
              'de twee oudste kloosters van Egypte, in de woestijn'),
             ('Dendera-tempel, de Hathortempel aan de Nijl',
              '/nl/dendera-tempel-hurghada.html', 'ca. 8 uur', 'vanaf 70 € p.p.',
              'reliëfs op het plafond en het dak waar je op kunt'),
         ]) +
         '''<p class="smallnote">De prijzen zijn per persoon en staan met alles wat inbegrepen
is op de pagina van de excursie zelf.</p>
<h2 style="margin-top:18px">Wat het verschil is</h2>
<p><b>Kloosters:</b> de dag gaat de woestijn in, oostelijk van Hurghada, naar twee kloosters
die in de vierde eeuw zijn gesticht. Het gaat om geschiedenis, om de bibliotheek en om de
rust van de plek. De dag is lang omdat de rit lang is.</p>
<p><b>Dendera:</b> de tempel van de godin Hathor aan de Nijl, met reliëfs op het plafond en
op het dak. Korter dan de kloosters, en dichter bij Hurghada.</p>
<p>Wie Egypte niet alleen als strand wil meemaken, vindt hier de twee rustigste plekken van
de regio: geen rijen, geen show, maar plaatsen die hun dagelijks leven hebben gehouden.</p>
<h2 style="margin-top:18px">Groepen en families</h2>
<p>Voor grotere groepen en families rekenen we een groepsprijs uit. Laat ons bij de aanvraag
weten met hoeveel personen jullie komen, dan noemen we de prijs voor jullie groep.</p>
<p>Beide excursies halen je bij het hotel op. De ophaaltijd bevestigen we bij de boeking,
want die hangt af van waar je verblijft.</p>
<h2 style="margin-top:18px">Veelgestelde vragen</h2>
<details><summary>Hoe lang duren de excursies?</summary><p>De kloosters ongeveer 11 uur,
Dendera ongeveer 8 uur. Beide zijn dagtochten met ophalen bij het hotel.</p></details>
<details><summary>Is er een gids bij?</summary><p>Ja, beide excursies zijn met gids. De taal
bevestigen we bij de boeking.</p></details>
<details><summary>Kan het beide op één dag?</summary><p>Nee. Beide bestemmingen zijn eigen
dagtochten die de hele dag vullen.</p></details></div>''',
         [('/nl/cultuur-geschiedenis-hurghada.html', 'Cultuur en geschiedenis vanaf Hurghada'),
          ('/nl/alle-excursies.html', 'Alle excursies in Hurghada')], apply)

    baue('/nl/excursies-vanaf-marsa-alam.html',
         'Excursies vanaf Marsa Alam: wat er vertrekt en wat niet',
         'Excursies vanaf Marsa Alam: wat er vanaf de zuidelijke kust vertrekt, hoe lang de '
         'transfer duurt en wat je het beste vanuit Hurghada doet.',
         'Excursies vanaf Marsa Alam',
         'Marsa Alam ligt ten zuiden van Hurghada. Een deel van de excursies vertrekt hier, '
         'voor andere is de rit naar Hurghada nodig.',
         '''<div class="card"><h2>Wat er vanaf Marsa Alam gaat</h2>
<p>Abu Dabbab, de ondiepe baai met de zeegrasvelden, ligt ten zuiden van Marsa Alam.
Vanaf hier is de rit veel korter dan vanaf Hurghada, en de prijs lager. Schrijf ons in
welk hotel je verblijft, dan noemen we de prijs voor de boeking.</p>
<p>De excursies vanaf Marsa Alam beginnen ter plaatse, niet met een transfer vanaf Hurghada.
Bij de boeking zeggen we bij welke hotels we ophalen en hoe laat. Wat vanaf Hurghada
vertrekt, staat op de pagina van die excursie. Verblijf je in Marsa Alam, schrijf ons dan
toch: we zeggen wat hier wel en niet gaat.</p>
<h2 style="margin-top:18px">Reistijden</h2>
<p>Marsa Alam is een lange kuststrook, en de reistijd hangt af van waar je hotel ligt.
Voor de excursies hier betekent dat:</p>
<ul><li>Abu Dabbab ligt ten zuiden van Marsa Alam; de rit is veel korter dan vanaf
Hurghada, waar het vier uur per enkele reis is.</li>
<li>Naar Hamata en het Sataya-rif is het vanaf Marsa Alam ongeveer 111 kilometer, ruim een
uur. Vanaf Port Ghalib ongeveer 173 kilometer, vanaf El Quseir ongeveer 245.</li>
<li>Naar Luxor, Edfu en Aswan gaat de rit het land in. De cultuurexcursies beginnen daarom
vroeg en zijn 's avonds terug.</li></ul>
<p>Schrijf in de aanvraag in welk hotel je verblijft, dan noemen we de ophaaltijd voor
precies die afstand.</p>
<h2 style="margin-top:18px">Excursies hier vandaan</h2>
<ul class="clean">
<li><a href="/nl/kairo-dagtrip-marsa-alam.html">Caïro vanaf Marsa Alam, een dag met het vliegtuig</a></li>
<li><a href="/nl/duiken-marsa-alam.html">Duiken vanaf Marsa Alam: twee duiken op een dag</a></li>
<li><a href="/nl/alle-excursies.html">Alle excursies, ook die vanaf Hurghada</a></li>
</ul>
<p>Meer excursies vanaf Marsa Alam regelen we op aanvraag. Schrijf ons je hotel en de data,
dan zeggen we wat er gaat en wat het kost.</p></div>''',
         [('/nl/duiken-padi-hurghada.html', 'Duiken en PADI in Hurghada'),
          ('/nl/kloosters-en-tempel-hurghada.html', 'Kloosters en tempels vanaf Hurghada'),
          ('/nl/alle-excursies.html', 'Alle excursies in Hurghada')], apply)

    baue('/nl/vluchten-naar-egypte.html',
         'Vluchten naar Hurghada en Marsa Alam: vergelijken en boeken',
         'Vluchten naar Hurghada en Marsa Alam vergelijken: lijnvlucht of charter, '
         'aankomst, visum en transfer. Prijzen noemen we bewust niet.',
         'Vluchten naar Hurghada en Marsa Alam',
         'Je plant je vakantie aan de Rode Zee en zoekt nog de vlucht? Vergelijk de '
         'verbindingen bij Skyscanner. Prijzen noemen we hier bewust niet: vliegprijzen '
         'veranderen per uur en elk cijfer hier zou morgen al fout zijn.',
         '''<div class="card"><h2>Vluchten vergelijken</h2>
<p><a class="cta" href="https://www.skyscanner.nl/" target="_blank" rel="noopener">Vluchten vergelijken bij Skyscanner &#8599;</a></p>
<p class="smallnote">De zoekopdracht opent skyscanner.nl in een nieuw tabblad. Dat is een
externe site die wij niet beheren: prijzen, beschikbaarheid en boeking liggen bij Skyscanner
en de luchtvaartmaatschappijen. Wij krijgen daar geen prijzen en geen boekingsgegevens.</p>
<h2 style="margin-top:18px">Lijnvlucht of chartervlucht: het verschil</h2>
<p>Beide vind je in dezelfde zoekopdracht. Het verschil bepaalt vooral hoe flexibel je bent
als je plannen veranderen.</p>
<p><b>Lijnvlucht.</b> De maatschappij vliegt volgens een vaste dienstregeling, het hele jaar,
ongeacht hoe vol het vliegtuig is. Het contract loopt met de maatschappij; omboeken en
annuleren volgen de voorwaarden van je tarief. Vaak met een tussenlanding, bijvoorbeeld via
Caïro, Istanbul of München.</p>
<p><b>Chartervlucht.</b> Een reisorganisatie huurt het hele vliegtuig voor haar programma.
Daarom vliegt het meestal alleen in het seizoen en vaak rechtstreeks. Plaatsen worden vooral
in pakketten met hotel verkocht, soms ook als alleen de vlucht. De data liggen vast, de prijs
is vaak lager, en valt de vlucht uit dan regelt de organisatie een vervanging.</p>
<p>Of er vanaf jouw luchthaven een rechtstreekse verbinding naar Hurghada is, hangt af van de
luchthaven en het seizoen. Naar Marsa Alam zijn er duidelijk minder verbindingen dan naar
Hurghada. De zoekopdracht laat beide zien, ook verbindingen met een tussenlanding.</p>
<h2 style="margin-top:18px">Aankomst: visum, transfer, eerste dag</h2>
<ul><li><b>Paspoort:</b> bij binnenkomst nog minstens zes maanden geldig.</li>
<li><b>Visum:</b> 30 USD bij aankomst op de luchthaven, of vooraf als e-visum via
visa2egypt.gov.eg. De details en de actuele kosten staan op die officiële pagina.</li>
<li><b>Transfer:</b> van de luchthaven naar je hotel in Hurghada of Marsa Alam regelen we op
aanvraag, met de ophaaltijd die bij je vlucht past.</li></ul>
<p>Schrijf ons je vluchtnummer en aankomsttijd, dan bevestigen we de ophaaltijd voor die
aankomst.</p></div>''',
         [('/nl/excursies-vanaf-marsa-alam.html', 'Excursies vanaf Marsa Alam'),
          ('/nl/alle-excursies.html', 'Alle excursies in Hurghada')], apply)

    baue('/nl/cultuur-geschiedenis-hurghada.html',
         'Cultuur en geschiedenis vanaf Hurghada: Luxor, Caïro en de kloosters',
         'Cultuurexcursies vanaf Hurghada: Dendera, Caïro, de kloosters van de woestijn en '
         'El Gouna, met duur en prijs per persoon.',
         'Cultuur en geschiedenis vanaf Hurghada',
         'Hurghada zelf heeft weinig geschiedenis, maar de halve wereldgeschiedenis ligt '
         'binnen bereik: Luxor op vier uur, Caïro op vijf, de koptische kloosters op twee.',
         '''<div class="card"><h2>Kort gezegd</h2>
<p>De culturexcursies vanaf Hurghada zijn dagtochten, en ze zijn lang omdat de reis lang is.
Wie meer wil zien, kiest een tweedaagse met overnachting; dan blijft er tijd over op de
plekken zelf. Wat er in het Nederlands beschikbaar is, staat hieronder met duur en prijs.</p>
<h2 style="margin-top:18px">De excursies in vergelijking</h2>''' +
         tabelle([
             ('Dendera-tempel', '/nl/dendera-tempel-hurghada.html', 'ca. 8 uur',
              'vanaf 70 € p.p.', 'de Hathortempel aan de Nijl'),
             ('Caïro in twee dagen', '/nl/kairo-twee-dagen.html', '2 dagen',
              'vanaf 155 € p.p.', 'piramiden, museum, bazaar'),
             ('Kloosters Sint-Antonius en Sint-Paulus',
              '/nl/kloosters-antonius-paulus.html', 'ca. 11 uur', 'vanaf 50 € p.p.',
              'de oudste kloosterplek van Egypte'),
             ('El Gouna stadstour', '/nl/el-gouna-stadstour.html', 'ca. 4 uur',
              'vanaf 18 € p.p.', 'de lagunestad te voet'),
             ('Hurghada Grand Aquarium', '/nl/grand-aquarium-hurghada.html', '2–3 uur',
              'vanaf 40 € p.p.', 'haaien, koraal en Wadi Al Hitan'),
             ('Mini Egypt Park', '/nl/mini-egypt-park-hurghada.html', '2 uur',
              'vanaf 40 € p.p.', 'Egypte in het klein'),
         ], ('Tour', 'Duur', 'Prijs', 'Waar het om gaat')) +
         '''<p class="smallnote">De prijzen zijn per persoon en staan met alles wat
inbegrepen is op de pagina van de excursie zelf. Kinderen: onder 4 jaar gratis, vanaf 5 jaar
de helft.</p>
<h2 style="margin-top:18px">Wat je moet weten</h2>
<ul><li>De dagtochten naar Luxor en Caïro beginnen vroeg: de rit is vier tot vijf uur per
kant.</li>
<li>Bij de tempels en in de kloosters geldt een kledingvoorschrift: schouders en knieën
bedekt.</li>
<li>De gids bevestigen we bij de boeking, met de taal erbij.</li></ul>
<p>Voor grotere groepen en families rekenen we een groepsprijs uit. Laat ons bij de aanvraag
weten met hoeveel personen jullie komen.</p></div>''',
         [('/nl/kloosters-en-tempel-hurghada.html', 'Kloosters en tempels vanaf Hurghada'),
          ('/nl/alle-excursies.html', 'Alle excursies in Hurghada')], apply)


if __name__ == '__main__':
    main()
    if FEHLT:
        print('Ziele, die es noch nicht gibt:')
        for z in sorted(set(FEHLT)):
            print('   -', z)
