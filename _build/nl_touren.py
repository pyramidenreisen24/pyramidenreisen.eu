#!/usr/bin/env python3
"""Sechs fehlende niederlaendische Tourenseiten.

Baut auf der Vorlage nl/paradise-island-hurghada.html auf, uebernimmt den
Buchungsblock und setzt Kopf, Text, Fragen und Preise je Seite.

hreflang: der Satz wird aus der deutschen Stammsseite gelesen (die nach dem
hreflang-Durchgang den vollstaendigen Satz traegt), um nl ergaenzt, x-default
zeigt auf die deutsche Fassung.

Aufruf: python3 _build/nl_touren.py [--apply]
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

WA = ('<div class="card"><h2>Vragen?</h2><p>Stuur ons een bericht via WhatsApp. '
      'Wij antwoorden in het Nederlands.</p><p>WhatsApp: +20 128 175 8065<br>'
      '24 uur per dag (Egyptische tijd).</p></div>')


def de_satz(de_pfad):
    """Alternates der deutschen Stammsseite plus nl, x-default auf deutsch."""
    with open(de_pfad, encoding='utf-8') as fh:
        s = fh.read()
    alts = dict(re.findall(
        r'<link rel="alternate" hreflang="([^"]+)" href="https://pyramidenreisen\.eu/([^"]+)"', s))
    satz = {sp: alts[sp] for sp in SPRACHEN if sp in alts}
    return satz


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

    satz = de_satz(de_pfad)
    satz['nl'] = pfad.lstrip('/')
    zeilen = ['<link rel="alternate" hreflang="%s" href="%s/%s">' % (sp, BASIS, satz[sp])
              for sp in SPRACHEN if sp in satz]
    ziel = satz.get('de') or satz.get('en') or pfad.lstrip('/')
    zeilen.append('<link rel="alternate" hreflang="x-default" href="%s/%s">' % (BASIS, ziel))
    pre = pre.replace('</head>', '\n'.join(zeilen) + '\n</head>', 1)

    # strukturierte Daten: Name der Tour
    pre = re.sub(r'"name": "[^"]{5,120}"', '"name": "%s"' % titel.split(':')[0], pre, count=1)
    return pre, suf, satz


def baue(pfad, titel, desc, h1, lead, karten, faq, preis, kind, de_pfad, siehe, apply):
    with open(VORLAGE, encoding='utf-8') as fh:
        s = fh.read()
    mstart = s.find('<div class="card booking-request"')
    mform = s.find('</form>', mstart)
    mend = s.find('<div class="card"', mform)
    blk = s[mstart:mend]
    blk = re.sub(r'data-tour="[^"]*"', 'data-tour="%s"' % h1, blk)
    blk = re.sub(r'data-preis="[^"]*"', 'data-preis="%s"' % preis, blk)
    blk = re.sub(r'<p class="br-preis">.*?</p>', '', blk, flags=re.S)
    if kind is None:
        blk = re.sub(r'\s*<p class="br-kind">[^<]*</p>', '', blk)
        blk = re.sub(r'\s*data-kind="[^"]*"', '', blk)
    else:
        blk = re.sub(r'data-kind="[^"]*"', 'data-kind="%s"' % kind, blk)
        blk = re.sub(r'<p class="br-kind">[^<]*</p>',
                     '<p class="br-kind">Kinderen %s €</p>' % kind, blk)

    out = ['<main class="container">']
    out.append('<nav class="breadcrumb" aria-label="Kruimelpad"><a href="/nl/">Home</a> '
               '&rsaquo; <span>%s</span></nav>' % h1)
    out.append('<h1>%s</h1>' % h1)
    out.append('<p style="font-size:1.05rem;margin:0 0 10px">%s</p>' % lead)
    out.append(karten)
    out.append(blk.rstrip())
    f = ['<div class="card"><h2>Veelgestelde vragen</h2>']
    for q, a in faq:
        f.append('<details><summary>%s</summary><p>%s</p></details>' % (q, a))
    f.append('</div>')
    out.append(''.join(f))
    out.append(WA)
    out.append('<div class="card"><h2>Past er ook bij</h2><ul class="clean">' +
               ''.join('<li><a href="%s">%s</a></li>' % (u, t) for u, t in siehe) + '</ul></div>')
    out.append('</main>')

    for u, _ in siehe:
        ziel = u.lstrip('/')
        if not os.path.exists(ziel):
            FEHLT.append(ziel)

    pre, suf, satz = kopf(titel, desc, pfad, de_pfad)
    JSONLD = jsonld(h1, desc, pfad, preis, kind)
    text = pre + '\n'.join(out) + suf
    text = re.sub(r'<nav class="tr-langbar".*?</nav>', leiste(satz), text, count=1, flags=re.S)
    text = ohne_video_skript(text)
    bloecke = re.findall(r'<script type="application/ld[+]json">.*?</script>', text, re.S)
    if bloecke:
        text = text.replace(bloecke[0], JSONLD, 1)
        for b in bloecke[1:]:
            text = text.replace(b, '', 1)
    print(('geschrieben: ' if apply else 'waere geschrieben: ') + pfad)
    if apply:
        with open(pfad.lstrip('/'), 'w', encoding='utf-8') as fh:
            fh.write(text)


def main():
    apply = '--apply' in sys.argv

    baue('/nl/kennismakingsduik-hurghada.html',
         'Kennismakingsduik in Hurghada: je eerste duik aan het rif',
         'Kennismakingsduik in Hurghada: een dag van circa 8 uur, uitrusting en lunch '
         'inbegrepen, vanaf 45 € per persoon.',
         'Kennismakingsduik in Hurghada',
         'Een dag op de boot, een instructeur naast je in het water en het rif voor het '
         'eerst van onderaf. Je hebt geen certificaat nodig.',
         '''<div class="card"><h2>De dag</h2>
<ul><li>Ophalen bij het hotel in de ochtend, terug aan het eind van de middag.</li>
<li>Circa 8 uur in totaal, inclusief de overtocht en de lunch aan boord.</li>
<li>Korte uitleg op de boot, daarna duik je samen met de instructeur.</li>
<li>Duikuitrusting en lunch zijn inbegrepen.</li></ul>
<p>Rustig kunnen zwemmen is genoeg: de instructeur gaat de hele weg mee en doet de afdaling.</p></div>''',
         [('Heb ik een certificaat nodig?',
           'Nee. De kennismakingsduik is juist de vorm zonder certificaat, met instructeur.'),
          ('Hoe lang ben je onder water?',
           'Dat hangt van jou en de omstandigheden af. De instructeur past het tempo aan.'),
          ('Kunnen kinderen mee?',
           'Onder 4 jaar gratis, vanaf 5 jaar de helft. Schrijf de leeftijd in de aanvraag.')],
         45, 22, 'schnuppertauchen-hurghada.html',
         [('/nl/duiken-padi-hurghada.html', 'Duiken in Hurghada: de drie vormen'),
          ('/nl/padi-open-water-hurghada.html', 'PADI Open Water: het certificaat in drie dagen'),
          ('/nl/alle-excursies.html', 'Alle excursies')], apply)

    baue('/nl/padi-open-water-hurghada.html',
         'PADI Open Water Diver in Hurghada: het certificaat in drie dagen',
         'PADI Open Water Diver in Hurghada: drie dagen, uitrusting en certificaat '
         'inbegrepen, vanaf 300 € per persoon.',
         'PADI Open Water Diver in Hurghada',
         'Het certificaat waarmee je op elke zee kunt duiken, tot 18 meter, met een '
         'buddy. Drie dagen, uitrusting en certificaat inbegrepen.',
         '''<div class="card"><h2>De drie dagen</h2>
<ul><li>Dag 1: theorie en de eerste oefeningen in ondiep water.</li>
<li>Dag 2: duiken aan het rif vanaf de boot.</li>
<li>Dag 3: de laatste duiken en het examen, daarna het certificaat.</li>
<li>Duikuitrusting en certificaat zijn inbegrepen.</li></ul>
<p>Voor Open Water moet je 200 meter kunnen zwemmen en 10 minuten kunnen drijven '
zonder uitrusting: dat is de eis van PADI, niet de onze.</p></div>''',
         [('Geldt het certificaat ook in het buitenland?',
           'Ja. PADI Open Water geldt over de hele wereld en hoeft niet per reis opnieuw.'),
          ('Hoe lang duurt een dag?',
           'Reken op de hele dag, met de boottocht en de terugkomst bij het hotel.'),
          ('Wat als ik nooit gedoken heb?',
           'De meeste mensen beginnen zo. De eerste twee duiken zijn in ondiep water.')],
         300, 150, 'padi-open-water-hurghada.html',
         [('/nl/kennismakingsduik-hurghada.html', 'Kennismakingsduik: een dag proberen'),
          ('/nl/padi-advanced-hurghada.html', 'PADI Advanced: de volgende stap'),
          ('/nl/duiken-padi-hurghada.html', 'Duiken in Hurghada: de drie vormen')], apply)

    baue('/nl/padi-advanced-hurghada.html',
         'PADI Advanced Open Water in Hurghada: vijf duiken in twee dagen',
         'PADI Advanced Open Water in Hurghada: twee dagen, vijf duiken inbegrepen, '
         'vanaf 280 € per persoon.',
         'PADI Advanced Open Water in Hurghada',
         'Het niveau na Open Water: twee dagen, vijf duiken en een specialiteit die je '
         'zelf kiest. Navigatie en diepte staan centraal.',
         '''<div class="card"><h2>Het programma</h2>
<ul><li>Twee dagen op de boot, vijf duiken in totaal.</li>
<li>Twee verplichte duiken: navigatie en diepte.</li>
<li>Drie specialiteitsduiken, samen met de instructeur gekozen.</li>
<li>Uitrusting en certificaat zijn inbegrepen.</li></ul>
<p>De cursus vraagt Open Water. Heb je die nog niet, begin dan met Open Water.</p></div>''',
         [('Is Open Water eerst nodig?',
           'Ja. Advanced is het volgende niveau en vraagt Open Water.'),
          ('Hoeveel duiken?', 'Vijf duiken in twee dagen, waaronder navigatie en diepte.'),
          ('Mag ik de specialiteit kiezen?',
           'Ja, drie duiken kies je samen met de instructeur, afhankelijk van de omstandigheden.')],
         280, 140, 'padi-advanced-hurghada.html',
         [('/nl/padi-open-water-hurghada.html', 'PADI Open Water: het certificaat in drie dagen'),
          ('/nl/duiken-padi-hurghada.html', 'Duiken in Hurghada: de drie vormen'),
          ('/nl/alle-excursies.html', 'Alle excursies')], apply)

    baue('/nl/duiken-marsa-alam.html',
         'Duiken vanaf Marsa Alam: twee duiken op een dag',
         'Duiken vanaf Marsa Alam: een dag, twee duiken, vanaf 80 € per persoon. '
         'Ophalen bij het hotel.',
         'Duiken vanaf Marsa Alam',
         'Twee duiken op een dag, met vertrek vanaf je hotel in Marsa Alam. De riffen in '
         'het zuiden zijn rustiger en minder bezocht dan bij Hurghada.',
         '''<div class="card"><h2>De dag</h2>
<ul><li>Ophalen bij het hotel in Marsa Alam, transfer naar de haven.</li>
<li>Twee duiken die dag, met een pauze ertussen.</li>
<li>Terug bij het hotel aan het eind van de middag.</li>
<li>Betaling ter plaatse, geen vooruitbetaling.</li></ul>
<p>Schrijf je hotel in de aanvraag: de reistijd hangt af van waar je verblijft, en we '
noemen de ophaaltijd voor precies die afstand.</p></div>''',
         [('Heb ik een certificaat nodig?',
           'Voor twee zelfstandige duiken wel. Zonder certificaat is de kennismakingsduik de juiste vorm.'),
          ('Is de uitrusting inbegrepen?',
           'Schrijf het in de aanvraag: we bevestigen wat wij verzorgen en wat je zelf meeneemt.'),
          ('En als ik in Port Ghalib of El Quseir verblijf?',
           'Stuur ons je hotel, dan zoeken we het ophalen daar uit.')],
         80, 40, 'tauchen-marsa-alam-tagesausflug.html',
         [('/nl/excursies-vanaf-marsa-alam.html', 'Excursies vanaf Marsa Alam'),
          ('/nl/duiken-padi-hurghada.html', 'Duiken en PADI in Hurghada'),
          ('/nl/alle-excursies.html', 'Alle excursies')], apply)

    baue('/nl/nijlcruise-drie-nachten.html',
         'Nijlcruise drie nachten: Aswan naar Luxor',
         'Nijlcruise met drie nachten van Aswan naar Luxor, vanaf Hurghada, '
         'vanaf 531 € per persoon.',
         'Nijlcruise: drie nachten, Aswan – Luxor',
         'De klassieke richting van de rivier: we reizen naar Aswan, gaan aan boord en de '
         'boot vaart noordwaarts naar Luxor met de stops van het programma.',
         '''<div class="card"><h2>De opzet</h2>
<ul><li>Reis van Hurghada naar Aswan, ophalen bij het hotel.</li>
<li>Drie nachten aan boord, in een tweepersoonshut.</li>
<li>De plaatsen van het programma bezoek je aan land met gids.</li>
<li>Terugreis van Luxor naar Hurghada na de cruise.</li></ul>
<p>De exacte prijs hangt af van de hut en de datum; we bevestigen die bij de boeking. '
Entreegelden staan apart vermeld.</p></div>''',
         [('Zijn de maaltijden inbegrepen?',
           'Afhankelijk van het pakket van de boot, meestal volpension. De details bevestigen we bij de boeking.'),
          ('Hoeveel dagen in totaal?', 'Vier dagen, inclusief de reis vanaf Hurghada.'),
          ('Moet je vroeg boeken?',
           'Ja, vooral van november tot maart: de hutten zijn weken voor vertrek uitverkocht.')],
         531, None, 'nilkreuzfahrt-3-naechte.html',
         [('/nl/nijlcruise-vier-nachten.html', 'Vier nachten, Luxor – Aswan'),
          ('/nl/nijlcruise-of-landtour.html', 'Nijlcruises vanaf Hurghada'),
          ('/nl/cultuur-geschiedenis-hurghada.html', 'Cultuur en geschiedenis: Luxor, Caïro, Dendera')], apply)

    baue('/nl/nijlcruise-vier-nachten.html',
         'Nijlcruise vier nachten: Luxor naar Aswan',
         'Nijlcruise met vier nachten van Luxor naar Aswan, vanaf Hurghada, '
         'vanaf 616 € per persoon.',
         'Nijlcruise: vier nachten, Luxor – Aswan',
         'Dezelfde rivier de andere kant op, met een nacht meer: meer tijd aan land en een '
         'rustiger tempo.',
         '''<div class="card"><h2>De opzet</h2>
<ul><li>Reis van Hurghada naar Luxor, ophalen bij het hotel.</li>
<li>Vier nachten aan boord, in een tweepersoonshut.</li>
<li>De plaatsen van het programma bezoek je aan land met gids.</li>
<li>Terugreis van Aswan naar Hurghada na de cruise.</li></ul>
<p>De exacte prijs hangt af van de hut en de datum; we bevestigen die bij de boeking. '
Entreegelden staan apart vermeld.</p></div>''',
         [('Waarom een nacht meer?',
           'Om dezelfde plaatsen zonder haast te zien, met een ochtend extra aan land.'),
          ('Hoeveel dagen in totaal?', 'Vijf dagen, inclusief de reis vanaf Hurghada.'),
          ('Kan het ook vanaf Marsa Alam?',
           'Ja, er zijn ook vormen vanaf Marsa Alam. Stuur ons je data.')],
         616, None, 'nilkreuzfahrt-5-tage.html',
         [('/nl/nijlcruise-drie-nachten.html', 'Drie nachten, Aswan – Luxor'),
          ('/nl/nijlcruise-of-landtour.html', 'Nijlcruises vanaf Hurghada'),
          ('/nl/cultuur-geschiedenis-hurghada.html', 'Cultuur en geschiedenis: Luxor, Caïro, Dendera')], apply)


if __name__ == '__main__':
    main()
    if FEHLT:
        print('Ziele, die es noch nicht gibt (werden von _build/nl_hubs.py angelegt):')
        for z in sorted(set(FEHLT)):
            print('   -', z)
