# Neue Produktseiten aus dem GetYourGuide-Katalog.
# Deutsch in der Sie-Form (die Vorlagen sind im Du geschrieben), Englisch uebersetzt.
# Preise genau wie in der Vorlage, Twister ohne Preis. Die Quelle (GYG-URL) kommt
# NICHT auf die Seite, sondern nur in _build/gyg_quellen.json.
import json, re, os

VORLAGE = json.load(open('/downloads/gyg-neue-seiten-4977b0ca.json', encoding='utf-8'))
SEITEN = VORLAGE if isinstance(VORLAGE, list) else (VORLAGE.get('seiten') or list(VORLAGE.values())[0])

# Texte, die ich selbst schreibe: deutsche Sie-Fassung und englische Fassung.
TEXTE = {
 '6-inseln-schnellboot-hurghada': {
  'de': {
   'intro': 'Sechs Inseln an einem Tag, und dazwischen drei Stopps zum Schnorcheln. Die Tour beginnt morgens mit der Abholung am Hotel und bringt Sie mit dem Schnellboot zuerst in den Giftun-Nationalpark, wo wir nach Delfinen Ausschau halten. Danach folgen Orange Bay, die Sandbank von Abu Minqar, die große und die kleine Magawish-Insel und zum Schluss die White-Island-Sandbank. An Bord gibt es Wasser, Erfrischungsgetränke und saisonales Obst, Schattenplätze sind vorhanden.',
   'faq': [
     ('Wie viele Inseln sehen wir wirklich?', 'Sechs Stopps: Giftun, Orange Bay, Abu Minqar, große Magawish, kleine Magawish und die White-Island-Sandbank. Die Reihenfolge kann je nach Wind und Andrang am Tag wechseln.'),
     ('Muss ich schwimmen können?', 'Nein. Schwimmwesten sind an Bord, ein Guide begleitet die Schnorchelstopps.'),
     ('Ist das Mittagessen im Preis?', 'Nein, das Mittagessen auf der Insel buchen Sie als Extra. Getränke und Obst sind enthalten.'),
   ],
   'enthalten': ['Schnellbootfahrt mit Kapitän und Guide', 'Drei Schnorchelstopps, Maske und Flossen werden gestellt', 'Eintritte Orange Bay, Giftun-Nationalpark, Magawish und Abu Minqar', 'Besuch der White-Island-Sandbank', 'Wasser, Erfrischungsgetränke und saisonales Obst', 'Schattenplatz an Bord', 'Schwimmwesten'],
   'nicht': ['Mittagessen auf der Insel, als Extra buchbar', 'Handtuch, Sonnenschutz und Bargeld für persönliche Ausgaben'],
   'ablauf': ['Abholung am Hotel in Hurghada, Transfer zum Jachthafen', 'Kurze Einweisung und Ausgabe der Schnorchelausrüstung', 'Giftun-Nationalpark: zwei Schnorchelstopps, Delfinsuche während der Fahrt', 'Orange Bay, eine Stunde Strandzeit', 'Abu Minqar: Spaziergang auf der Sandbank', 'Große Magawish, eine Stunde Strand und Schnorcheln', 'Kleine Magawish und White-Island-Sandbank', 'Rückfahrt zum Hafen und Transfer zum Hotel'],
  },
  'en': {
   'h1': 'Six islands in Hurghada by speedboat',
   'title': 'Six islands in Hurghada by speedboat: dolphins, reefs and a sandbank',
   'meta': 'Six islands in one day from Hurghada: Orange Bay, Giftun National Park, Abu Minqar, Great and Little Magawish and the sandbank. 8 hours, from 40 EUR per person.',
   'intro': 'Six islands in one day, with three snorkelling stops in between. The tour starts in the morning with the pickup at your hotel and takes you by speedboat first into Giftun National Park, where we look out for dolphins. Then come Orange Bay, the sandbank of Abu Minqar, Great and Little Magawish and finally the White Island sandbank. Water, soft drinks and seasonal fruit are on board, and there is shade.',
   'enthalten': ['Speedboat trip with skipper and guide', 'Three snorkelling stops, mask and fins provided', 'Entrance fees Orange Bay, Giftun National Park, Magawish and Abu Minqar', 'Visit to the White Island sandbank', 'Water, soft drinks and seasonal fruit', 'Shade on board', 'Life jackets'],
   'nicht': ['Lunch on the island, bookable as an extra', 'Towel, sun cream and cash for personal expenses'],
   'ablauf': ['Pickup at your hotel in Hurghada, transfer to the marina', 'Short briefing and handing out the snorkelling gear', 'Giftun National Park: two snorkelling stops, looking for dolphins on the way', 'Orange Bay, one hour on the beach', 'Abu Minqar: a walk on the sandbank', 'Great Magawish, one hour of beach and snorkelling', 'Little Magawish and the White Island sandbank', 'Back to the harbour and transfer to your hotel'],
   'dauer': '8 hours',
   'abholung': 'Hotel pickup in Hurghada included',
   'faq': [
     ('How many islands do we really see?', 'Six stops: Giftun, Orange Bay, Abu Minqar, Great Magawish, Little Magawish and the White Island sandbank. The order can change with the wind and the crowds on the day.'),
     ('Do I need to be able to swim?', 'No. Life jackets are on board and a guide accompanies the snorkelling stops.'),
     ('Is lunch included in the price?', 'No, lunch on the island is booked as an extra. Drinks and fruit are included.'),
   ],
  },
 },
}

# Eigene Bilder. Wo es kein eigenes Produktfoto gibt, das naechstliegende eigene Motiv
# (siehe bildhinweis in der Vorlage) - im Bericht genannt.
BILD = {
 '6-inseln-schnellboot-hurghada': ('white-island-hurghada', 'white-island-sandbank-spit-1600',
   'White Island bei Hurghada: der weiße Sandrücken mit türkisfarbenem Wasser auf beiden Seiten',
   'White Island near Hurghada: the white sandbank with turquoise water on both sides'),
 'sonnenuntergang-yachtfahrt-hurghada': ('katamaran-el-gouna', 'hero',
   'Yacht auf dem Roten Meer vor Hurghada am Nachmittag',
   'A yacht on the Red Sea off Hurghada in the afternoon'),
 'nefertari-bootsfahrt-hurghada': ('glasbodenboot-hurghada', 'glasbodenboot-hurghada-fenster-gaeste-hero',
   'Gäste an Bord eines Ausflugsbootes in Hurghada, Blick auf das Riff',
   'Guests on board an excursion boat in Hurghada, looking at the reef'),
 'quad-el-gouna': ('quad-safari-hurghada', 'quad-gaeste-wueste-weitshot',
   'Quadfahrer in der Wüste bei Hurghada, weite Strecke',
   'Quad riders in the desert near Hurghada, a wide track'),
 'kamelritt-hurghada': ('kamelritt-marsa-alam', 'kamel-tour-hurghada-kamelreiter-strand-hero',
   'Kamelreiter am Strand bei Hurghada',
   'A camel rider on the beach near Hurghada'),
 'beduine-fuer-einen-tag-hurghada': ('wuestensafaris-hurghada', 'gaeste-beduinentuch-wueste',
   'Gäste mit Beduinentuch in der Wüste bei Hurghada',
   'Guests with a Bedouin scarf in the desert near Hurghada'),
 'wassersport-twister-hurghada': ('speedboot-tour-hurghada', 'speedboot-hurghada-yacht-tuerkises-wasser',
   'Bug eines Speedboots über türkisfarbenem Wasser vor Hurghada',
   'The bow of a speedboat over turquoise water off Hurghada'),
}

# Deutsche Zielseite -> englische Entsprechung (Slugs weichen ab)
EN_SLUG = {
 'bootstouren-inseln-hurghada': 'boat-trips-hurghada',
 'private-speedboot-inselhopping-hurghada': 'private-speedboat-island-hopping-hurghada',
 'orange-bay-hurghada': 'orange-bay-hurghada',
 'magawish-island-hurghada': 'magawish-island-hurghada',
 'white-island-hurghada': 'white-island-hurghada',
 'delfin-tour': 'dolphin-tour-hurghada',
}


def linktext(ziel, lang):
    if lang == 'en':
        ziel = EN_SLUG.get(ziel, ziel)
    pfad = ('%s.html' % ziel) if lang == 'de' else ('en/%s.html' % ziel)
    try:
        t = open(pfad, encoding='utf-8').read()
    except OSError:
        return ziel.replace('-', ' ').title()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', t, flags=re.S)
    if not m:
        return ziel.replace('-', ' ').title()
    txt = re.sub(r'<[^>]+>', '', m.group(1))
    return re.sub(r'\s+', ' ', txt).strip()


def masse(pfad):
    try:
        from PIL import Image
        with Image.open(pfad.lstrip('/')) as im:
            return im.size
    except Exception:
        return (1600, 640)


def hero(slug, lang, kurz='', preis_text=''):
    o, d, alt_de, alt_en = BILD[slug]
    b = '/images/%s/%s' % (o, d)
    da = [w for w in (480, 720, 960) if os.path.exists(('%s-%d.webp' % (b, w)).lstrip('/'))]
    teile = ['%s-%d.webp %dw' % (b, w, w) for w in da] + ['%s.webp 1600w' % b]
    src = ', '.join(teile)
    motiv = alt_de if lang == 'de' else alt_en
    alt = ('%s: %s \u00b7 %s' % (kurz, preis_text, motiv)) if kurz else motiv
    bw, bh = masse('%s.webp' % b)
    return ('<div class="card hero"><picture><source srcset="%s" type="image/webp" sizes="100vw">'
            '<img srcset="%s" sizes="100vw" src="%s.webp" width="%d" height="%d" '
            'fetchpriority="high" decoding="async" alt="%s"></picture></div>') % (src, src, b, bw, bh, alt)

try:
    TEXTE.update(json.load(open('_build/gyg_texte.json', encoding='utf-8')))
except OSError:
    pass

LABEL = {
 'de': {'enthalten': 'Im Preis enthalten', 'nicht': 'Nicht enthalten', 'ablauf': 'So läuft der Tag',
        'faq': 'Häufige Fragen', 'preis': 'Preis', 'dauer': 'Dauer', 'abholung': 'Abholung',
        'anfrage': 'Unverbindlich anfragen', 'person': 'pro Person', 'anfrage_auf': 'Preis auf Anfrage', 'ab': 'ab',
        'links': 'Passt dazu', 'buchung': 'Buchungsanfrage', 'zurueck': 'Startseite'},
 'en': {'enthalten': 'Included in the price', 'nicht': 'Not included', 'ablauf': 'How the day runs',
        'faq': 'Frequently asked questions', 'preis': 'Price', 'dauer': 'Duration', 'abholung': 'Pickup',
        'anfrage': 'Ask without obligation', 'person': 'per person', 'anfrage_auf': 'Price on request', 'ab': 'from',
        'links': 'Fits with this', 'buchung': 'Booking request', 'zurueck': 'Home'},
}

def schale(lang):
    pfad = 'white-island-hurghada.html' if lang == 'de' else 'en/white-island-hurghada.html'
    s = open(pfad, encoding='utf-8').read()
    a = s.find('<main'); b = s.find('</main>')
    kopf = s[:a]
    fuss = s[b + len('</main>'):]
    innen = s[a:b]
    # Seiten-eigene Styles innerhalb von <main> muessen mit (Formular-Grid, Karten)
    styles = ''.join(re.findall(r'<style>.*?</style>', innen, flags=re.S))
    # Die Vorlage setzt ihre Kinder im Grid per grid-row/order. Fuer die neue
    # Reihenfolge (H1, Bild, Text, Fakten, Formular) diese Zuordnungen entfernen.
    styles = re.sub(r'main\.tour[^{}]*\{[^{}]*(?:grid-row|order:)[^{}]*\}', '', styles)
    # Buchungskarte komplett uebernehmen (Formular + Preisblock + Vertrauenszeilen)
    i = innen.find('<!-- buchung:v3 -->')
    if i < 0:
        i = innen.find('<div class="card booking-request"')
    j = innen.find('</form>', i) + len('</form>')
    karte = innen[i:j] + '\n</div>'
    return kopf, fuss, karte, styles

def baue(eintrag, lang):
    slug = eintrag['slug_' + lang]
    slug = slug[3:] if slug.startswith('en/') else slug
    ordner = '' if lang == 'de' else 'en/'
    t = TEXTE[eintrag['slug_de']][lang]
    lab = LABEL[lang]
    preis = eintrag.get('preis') or {}
    betrag = preis.get('betrag')
    einheit = preis.get('einheit') or lab['person']
    if lang == 'en':
        einheit = {'pro Person': 'per person', 'pro Boot': 'per boat', 'pro Fahrzeug': 'per vehicle'}.get(einheit, einheit)
    preis_text = ('%s %d \u20ac %s' % (lab['ab'], betrag, einheit)) if betrag else (t.get('preis_text') or eintrag.get('preis_text') or lab['anfrage_auf'])
    dauer = t.get('dauer') or eintrag['dauer']
    abholung = t.get('abholung') or eintrag.get('abholung')
    titel = t.get('title') or eintrag['title'].replace('Wuesten', 'Wüsten').replace('Rueck', 'Rück').replace(' fuer ', ' für ')
    beschr = t.get('meta') or eintrag['meta_description']
    h1 = t.get('h1') or eintrag['h1'].replace('Wuesten', 'Wüsten').replace('Rueck', 'Rück').replace(' fuer ', ' für ')

    kopf, fuss, form, styles = schale(lang)
    url = 'https://pyramidenreisen.eu/%s%s.html' % (ordner, slug)
    gegen = 'https://pyramidenreisen.eu/%s%s.html' % (('' if lang == 'en' else 'en/'), (eintrag['slug_en'][3:] if lang == 'de' else eintrag['slug_de']))
    bar = ('Ab %d \u20ac %s' % (betrag, einheit)) if betrag else preis_text
    if lang == 'en':
        bar = ('From %d \u20ac %s' % (betrag, einheit)) if betrag else preis_text
    fuss = re.sub(r'<span class="tr-bar-p">[^<]*</span>', '<span class="tr-bar-p">%s</span>' % bar, fuss)
    kopf = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, kopf, flags=re.S)
    kopf = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % beschr, kopf, count=1)
    kopf = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, kopf, count=1)
    kopf = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, kopf, count=1)
    kopf = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, kopf, count=1)
    kopf = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % beschr, kopf, count=1)
    kopf = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, kopf, count=1)
    kopf = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % beschr, kopf, count=1)
    o, d, _a, _b = BILD[eintrag['slug_de']]
    ogbild = 'https://pyramidenreisen.eu/images/%s/%s.webp' % (o, d)
    kopf = re.sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="%s">' % ogbild, kopf, count=1)
    kopf = re.sub(r'(<meta name="twitter:image" content=")[^"]*(">)', r'\g<1>%s\g<2>' % ogbild, kopf, count=1)
    # og:image:alt und twitter:image:alt sind produktspezifisch: Produktname plus der Preis dieser Seite
    kurz = h1 if lang == 'de' else h1
    trenner = ' \u2013 ' if preis_text.lower().startswith(('preis auf', 'price on')) else ': '
    og_alt = '%s%s%s' % (kurz, trenner, preis_text)
    kopf = re.sub(r'<meta property="og:image:alt" content="[^"]*">',
                  '<meta property="og:image:alt" content="%s">' % og_alt.replace('"', ''), kopf, count=1)
    kopf = re.sub(r'<meta name="twitter:image:alt" content="[^"]*">',
                  '<meta name="twitter:image:alt" content="%s">' % og_alt.replace('"', ''), kopf, count=1)
    kopf = re.sub(r'<link rel="preload" as="image" href="[^"]*"', '<link rel="preload" as="image" href="/images/%s/%s.webp"' % (o, d), kopf, count=1)
    kopf = re.sub(r'<link rel="alternate" hreflang="[a-z-]+" href="[^"]*">\n?', '', kopf)
    alt = ('<link rel="alternate" hreflang="de" href="%s">\n<link rel="alternate" hreflang="en" href="%s">\n'
           '<link rel="alternate" hreflang="x-default" href="%s">\n') % (
        ('https://pyramidenreisen.eu/%s.html' % eintrag['slug_de']), ('https://pyramidenreisen.eu/%s.html' % eintrag['slug_en']),
        ('https://pyramidenreisen.eu/%s.html' % eintrag['slug_de']))
    kopf = kopf.replace('<link rel="canonical"', alt + '<link rel="canonical"', 1)
    kopf = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', kopf, flags=re.S)

    form = re.sub(r'data-preis="[^"]*"', 'data-preis="%s"' % (betrag if betrag else ''), form)
    form = re.sub(r'<span class="tr-bar-p">[^<]*</span>',
                  '<span class="tr-bar-p">%s</span>' % (('Ab %d \u20ac %s' % (betrag, einheit)) if betrag else preis_text), form)
    form = re.sub(r'<p class="br-preis">.*?</p>',
                  ('<p class="br-preis"><span class="br-ab">ab</span><strong>%d \u20ac</strong><span class="br-einheit">%s</span></p>' % (betrag, einheit))
                  if betrag else
                  ('<p class="br-preis"><strong>%s</strong></p>' % preis_text), form, count=1, flags=re.S)
    form = re.sub(r'data-tour="[^"]*"', 'data-tour="%s"' % h1.replace('"', ''), form)

    faq_json = {"@context": "https://schema.org", "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in t['faq']]}
    angebot = {"@context": "https://schema.org", "@type": "TouristTrip", "name": h1, "description": beschr,
               "url": url, "inLanguage": lang,
               "provider": {"@id": "https://pyramidenreisen.eu/#organization"},
               "offers": ({"@type": "Offer", "price": str(betrag), "priceCurrency": "EUR",
                           "availability": "https://schema.org/InStock", "url": url} if betrag else
                          {"@type": "Offer", "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": url})}
    if not betrag:
        angebot['offers'].pop('price', None)

    krumen = ('<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/%s">%s</a></li>'
              '<li><a href="/%s%s">%s</a></li><li aria-current="page">%s</li></ol></nav>') % (
        '' if lang == 'de' else 'en/', lab['zurueck'],
        '' if lang == 'de' else 'en/', ('bootstouren-inseln-hurghada.html' if lang == 'de' else 'boat-trips-hurghada.html'),
        ('Bootstouren' if lang == 'de' else 'Boat trips'), h1)

    main = ['<main class="tour container">', styles, krumen, '<h1>%s</h1>' % h1, hero(eintrag['slug_de'], lang, h1, preis_text), '<p>%s</p>' % t.get('intro', eintrag.get('intro', '')),
            '<div class="facts"><div class="fact"><b>%s</b>%s</div><div class="fact"><b>%s</b>%s</div>%s</div>' % (
                preis_text, lab['preis'], dauer, lab['dauer'],
                ('<div class="fact"><b>%s</b>%s</div>' % (abholung, lab['abholung'])) if abholung else ''),
            form,
            '<h2>%s</h2><ul class="clean">%s</ul>' % (lab['enthalten'], ''.join('<li>%s</li>' % x for x in t['enthalten'])),
            '<h2>%s</h2><ul class="clean">%s</ul>' % (lab['nicht'], ''.join('<li>%s</li>' % x for x in t['nicht'])),
            '<h2>%s</h2><ol class="clean">%s</ol>' % (lab['ablauf'], ''.join('<li>%s</li>' % x for x in t['ablauf'])),
            '<h2>%s</h2>' % lab['faq'] + ''.join('<details><summary>%s</summary><p>%s</p></details>' % (f, a) for f, a in t['faq']),
            '<h2>%s</h2><ul class="clean">%s</ul>' % (lab['links'], ''.join(
                '<li><a href="/%s%s.html">%s</a></li>' % ('' if lang == 'de' else 'en/', (EN_SLUG.get(l, l) if lang == 'en' else l), linktext(l, lang))
                for l in eintrag.get('interne_links', []))),
            '<script type="application/ld+json">%s</script>' % json.dumps(angebot, ensure_ascii=False),
            '<script type="application/ld+json">%s</script>' % json.dumps(faq_json, ensure_ascii=False),
            '</main>']
    ziel = os.path.join(ordner, slug + '.html')
    open(ziel, 'w', encoding='utf-8').write(kopf + '\n'.join(main) + fuss)
    return ziel

def sitemap(urls):
    for datei, liste in urls.items():
        t = open(datei, encoding='utf-8').read()
        neu = [(u, d) for u, d in liste if u not in t]
        if not neu:
            print('sitemap unveraendert:', datei)
            continue
        block = ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (u, d) for u, d in neu)
        t = t.replace('</urlset>', block + '</urlset>')
        open(datei, 'w', encoding='utf-8').write(t)
        print('sitemap %s: %d Eintraege ergaenzt' % (datei, len(neu)))


if __name__ == '__main__':
    quellen = {}
    heute = __import__('datetime').date.today().isoformat()
    neu = {'sitemap-de.xml': [], 'sitemap-en.xml': []}
    for e in SEITEN:
        if e['slug_de'] not in TEXTE:
            continue
        for lang in ('de', 'en'):
            p = baue(e, lang)
            print('geschrieben:', p)
        quellen[e['slug_de']] = e.get('quelle')
        neu['sitemap-de.xml'].append(('https://pyramidenreisen.eu/%s.html' % e['slug_de'], heute))
        neu['sitemap-en.xml'].append(('https://pyramidenreisen.eu/%s.html' % e['slug_en'], heute))
    json.dump(quellen, open('_build/gyg_quellen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sitemap(neu)
    print('Quellen notiert:', len(quellen))
