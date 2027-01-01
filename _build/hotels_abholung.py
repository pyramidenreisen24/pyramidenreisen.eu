#!/usr/bin/env python3
"""Baut die Abholseiten je Hotel: welche Touren dort abholen, Fahrzeit, Ablauf.

Quelle der Hotelnamen und Koordinaten: OpenStreetMap (Overpass, Stand 28.12.2026),
Namen gegen die offizielle Hotelseite geprueft. Fahrzeit: OSRM-Route von der
New Marina Hurghada zum Hotel, gerundet und als "etwa" ausgegeben.

Aufruf: python3 _build/hotels_abholung.py [--only slug]
"""
import os, re, json, html, sys

GESPERRT = ('STOP: Dieser Generator ist aelter als die Live-Seiten. Ein Lauf setzt den '
            'Consent-Block, das Tuennes-Branding, die Twitter-Card, og:image, die CSS-Version '
            'und den Zahlungstext auf einen alten Stand zurueck (betrifft 180 Seiten je Sprache). '
            'Die Hotelseiten werden direkt gepflegt. Nur mit '
            '--ich-weiss-dass-die-shell-veraltet-ist laeuft das Skript.')


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'
STAND = '29. Dezember 2026'
STAND_EN = '29 December 2026'

AREAS = {
 'Hurghada':     {'de': 'Hurghada', 'en': 'Hurghada', 'page_de': '/touren-hurghada.html', 'page_en': '/en/tours-hurghada.html', 'label_de': 'Hurghada', 'label_en': 'Hurghada'},
 'El Gouna':     {'de': 'El Gouna', 'en': 'El Gouna', 'page_de': '/el-gouna-ausfluege.html', 'page_en': '/en/el-gouna-trips.html', 'label_de': 'El Gouna', 'label_en': 'El Gouna'},
 'Makadi Bay':   {'de': 'Makadi Bay', 'en': 'Makadi Bay', 'page_de': '/makadi-bay-ausfluege.html', 'page_en': '/en/makadi-bay-trips.html', 'label_de': 'Makadi Bay', 'label_en': 'Makadi Bay'},
 'Sahl Hasheesh':{'de': 'Sahl Hasheesh', 'en': 'Sahl Hasheesh', 'page_de': '/sahl-hasheesh-ausfluege.html', 'page_en': '/en/sahl-hasheesh-trips.html', 'label_de': 'Sahl Hasheesh', 'label_en': 'Sahl Hasheesh'},
 'Soma Bay':     {'de': 'Soma Bay', 'en': 'Soma Bay', 'page_de': '/soma-bay-ausfluege.html', 'page_en': '/en/soma-bay-trips.html', 'label_de': 'Soma Bay', 'label_en': 'Soma Bay'},
 'Safaga':       {'de': 'Safaga', 'en': 'Safaga', 'page_de': '/safaga-ausfluege.html', 'page_en': '/en/safaga-trips.html', 'label_de': 'Safaga', 'label_en': 'Safaga'},
}

# Reihenfolge der Touren, die auf jeder Hotelseite stehen (nur die, die es im Gebiet gibt)
TOUR_ORDER = [
 'white-island-hurghada.html','orange-bay-hurghada.html','mahmya-insel-hurghada.html',
 'giftun-speedboot.html','delfin-tour.html','glasbodenboot-hurghada.html',
 '2-stunden-quadtour.html','wuestensafaris-hurghada.html','pferde-reiten-hurghada.html',
 'luxor-ausflug-tal-der-koenige-karnak.html','hammam-massage-und-spa/index.html',
 'katamaran-el-gouna.html','schnuppertauchen-hurghada.html','private-speedboot-4-stunden-hurghada.html',
]

def h1(path):
    if not os.path.exists(path): return ''
    h = open(path, encoding='utf-8').read()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    if not m: return ''
    t = re.sub(r'<[^>]+>', '', m.group(1))
    t = html.unescape(t).strip()
    return re.sub(r'\s+', ' ', t)

def alt_en(de_rel):
    """englische Fassung einer Tour ueber hreflang finden"""
    if not os.path.exists(de_rel): return None, ''
    h = open(de_rel, encoding='utf-8').read()
    m = re.search(r'<link rel="alternate" hreflang="en" href="https://pyramidenreisen\.eu(/en/[^"]+)"', h)
    if not m: return None, ''
    url = m.group(1)
    rel = url.lstrip('/')
    return ('/' + rel if os.path.exists(rel) else None), (h1(rel) if os.path.exists(rel) else '')

def label_of(path):
    if not os.path.exists(path): return ''
    h = open(path, encoding='utf-8').read()
    m = re.search(r'<title>(.*?)</title>', h, re.S)
    if not m: return h1(path)
    t = html.unescape(re.sub(r'\s+', ' ', m.group(1))).strip()
    t = t.split('|')[0].strip()
    if ':' in t:
        a, b = t.split(':', 1)
        if len(a.split()) >= 2: t = a
    t = re.sub(r'\s*(ab\s*)?\d+([.,]\d+)?\s*€.*$', '', t)
    t = re.sub(r'[,\s]+(from|ab|von)\s*$', '', t, flags=re.I)
    t = re.sub(r'[:,\s]+$', '', t).strip()
    return t or h1(path)

def short_title(t):
    if ': ' in t:
        head, tail = t.split(': ', 1)
        if len(tail) >= 12: return tail
    return t

def tours_for(area):
    orte = json.load(open('_build/orte.json', encoding='utf-8'))
    have = set(orte[area]['touren'])
    out = []
    seen = set()
    def add(slug):
        de_t = label_of(slug)
        if not de_t or len(de_t) < 10: return
        if de_t in seen:
            full = re.sub(r'\s*(ab\s*)?\d+([.,]\d+)?\s*€.*$', '', h1(slug)).strip()
            de_t = full if full and full not in seen else ''
            if not de_t: return
        seen.add(de_t)
        en_url, en_t = alt_en(slug)
        if en_url: en_t = label_of(en_url.lstrip('/'))
        out.append({'de_url': '/' + slug.replace('index.html',''), 'de_title': short_title(de_t),
                    'en_url': en_url, 'en_title': short_title(en_t) if en_t else short_title(de_t)})
    for slug in TOUR_ORDER:
        if slug in have: add(slug)
        if len(out) >= 10: break
    else:
        for slug in orte[area]['touren']:
            if slug in TOUR_ORDER: continue
            add(slug)
            if len(out) >= 8: break
    # Touren mit dem Gebiet im Namen zuerst
    a = area.lower()
    out.sort(key=lambda t: 0 if a in t['de_title'].lower() else 1)
    # Gebietsfremde Titel raus, solange mindestens vier eigene Touren bleiben
    if area != 'Hurghada':
        andere = [x.lower() for x in AREAS if x != area]
        eigen = [t for t in out if not any(x in t['de_title'].lower() or x in t['en_title'].lower() for x in andere)]
        if len(eigen) >= 4:
            out = eigen
    return out

def shell(lang):
    src = 'hotels/steigenberger-aqua-magic-hurghada.html' if lang == 'de' else 'en/hotels/steigenberger-aqua-magic-hurghada.html'
    h = open(src, encoding='utf-8').read()
    prefix = h[:h.index('<title>')]
    css = h[h.index('<style>'):h.index('</head>')]
    body = h[h.index('<body>'):h.index('<main')]
    i = body.index('<nav class="tr-langbar"')
    j = body.index('</nav>', i) + len('</nav>')
    body = body[:i] + '@@LANGBAR@@' + body[j:]
    tail = h[h.index('</main>'):]
    tail = tail.replace('</style>\n}\n</style>\n</body>', '</style>\n</body>')
    return prefix, css, body, tail

def slugify(name):
    s = name.lower().replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')
    s = s.replace('&','und').replace('’',"'").replace("'",'')
    s = re.sub(r'[^a-z0-9]+','-',s).strip('-')
    return s

def page(h, lang):
    area = AREAS[h['area']]
    name = h['name']
    slug = h['slug']
    de_url = f'/hotels/{slug}.html'
    en_url = f'/en/hotels/{slug}.html'
    minute = h['min']
    km = (f"{h['km']:.1f}").replace('.', ',') if lang == 'de' else f"{h['km']:.1f}"
    tours = tours_for(h['area'])
    prefix, css, body, tail = shell(lang)

    cur = ' aria-current="true"'
    a_de = cur if lang == 'de' else ''
    a_en = cur if lang == 'en' else ''
    langbar = ('<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">'
        '<a href="' + de_url + '" hreflang="de" lang="de"' + a_de + '>DE</a>'
        '<a href="' + en_url + '" hreflang="en" lang="en"' + a_en + '>EN</a>'
        '</div></nav>')
    body = body.replace('@@LANGBAR@@', langbar)

    if lang == 'de':
        title = f'Ausflüge ab {name}: Abholung, Fahrzeit und Touren'
        desc = (f'Welche Touren am {name} in {area["label_de"]} abholen, wie lange die Fahrt zum Bootsanleger dauert '
                f'und wie die Abholung läuft: Transfer im Preis, bezahlt wird nach dem Ausflug.')
        h1t = f'Ausflüge ab {name}'
        meta = f'Abholung &amp; Touren &middot; Stand {STAND}'
        intro = (f'{name} liegt in {area["label_de"]}. Diese Seite sagt, welche Touren dort abholen, wie lange die Fahrt '
                 f'zum Bootsanleger dauert und wie die Abholung läuft.') if minute else (
                f'{name} liegt in {area["label_de"]}. Diese Seite sagt, welche Touren dort abholen und wie die Abholung '
                f'läuft. Die Abholung am Hoteltor bestätigen wir per WhatsApp und nennen die Zeit vor der Tour.')
        facts = [('Gebiet', area['label_de'])]
        if minute:
            facts += [('Fahrt zum Boot', f'etwa {minute} Minute' + ('' if minute == 1 else 'n')),
                      ('Straßenroute', f'{km} km zur New Marina Hurghada')]
        facts += [('Abholung', 'am Hoteltor, im Preis enthalten'),
                  ('Bezahlung', 'vor Ort nach dem Ausflug')]
        h2t = f'Welche Touren am {name} abholen'
        lead = (f'Diese Touren fahren in {area["label_de"]} und holen am Hotel ab. Der Preis auf der jeweiligen Seite ist '
                f'der Endpreis pro Person mit Transfer.')
        btn = f'Alle Touren ab {area["label_de"]}'
        h2s = 'So läuft die Abholung'
        steps = ['Sie schreiben uns per WhatsApp: Hotel, Wunschtour und Datum. Ein Datum ist nicht Pflicht, es lässt sich später abstimmen.',
                 'Wir bestätigen die Abholzeit am Vortag per WhatsApp, weil sie von der Route und vom Boot abhängt.',
                 'Der Fahrer wartet am Hoteltor. Bezahlt wird nach dem Ausflug, vor Ort, in Euro oder ägyptischen Pfund.']
        h2w = 'Gut zu wissen'
        wissen = ['Der Transfer vom Hotel ist im Preis der Tour enthalten, ohne Zuschlag.',
                  'Kostenlose Stornierung bis 48 Stunden vorher.',
                  'Deutschsprachige Betreuung.',
                  'Bei Wüsten- und Kulturtouren liegt der Treffpunkt nicht am Bootsanleger. Die Abholzeit am Hotel stimmen wir trotzdem am Vortag ab.']
        faq = [(f'Wird man am {name} abgeholt?', f'Ja, am Hoteltor. Die Abholzeit bestätigen wir am Vortag per WhatsApp.')]
        if minute:
            faq.append(('Wie lange dauert die Fahrt zum Boot?', f'Etwa {minute} Minute' + ('' if minute == 1 else 'n') + f' über die Straße, rund {km} km bis zur New Marina Hurghada.'))
        faq += [
               ('Was kostet der Transfer?', 'Nichts extra. Der Transfer ist im Preis der Tour enthalten.'),
               ('Muss ich im Voraus bezahlen?', 'Nein. Bezahlt wird vor Ort nach dem Ausflug.')]
        h2f, h2r = 'Häufige Fragen', 'Weiterlesen'
        links = [(area['page_de'], f'Alle Touren ab {area["label_de"]}'),
                 ('/hotels/', 'Alle Hotels am Roten Meer'),
                 ('/touren-hurghada.html', 'Alle Touren und Preise')]
        crumb = ['Startseite', 'Hotels am Roten Meer', name]
        crumb_urls = ['/', '/hotels/', de_url]
        inlang = 'de-DE'
        tours_l = [(t['de_url'], t['de_title']) for t in tours]
    else:
        title = f'Tours from {name}: pickup, drive time and trips'
        desc = (f'Which tours pick up at {name} in {area["label_en"]}, how long the drive to the boat jetty takes, '
                f'and how pickup works: transfer included, paid after the trip.')
        h1t = f'Tours from {name}'
        meta = f'Pickup &amp; tours &middot; as of {STAND_EN}'
        intro = (f'{name} is in {area["label_en"]}. This page shows which tours pick up there, how long the drive to the '
                 f'boat jetty takes, and how pickup works.') if minute else (
                f'{name} is in {area["label_en"]}. This page shows which tours pick up there and how pickup works. '
                f'We confirm pickup at the hotel gate on WhatsApp and name the time before the tour.')
        facts = [('Area', area['label_en'])]
        if minute:
            facts += [('Drive to the boat', f'about {minute} minute' + ('' if minute == 1 else 's')),
                      ('Road route', f'{km} km to New Marina Hurghada')]
        facts += [('Pickup', 'at the hotel gate, included'),
                  ('Payment', 'on site after the trip')]
        h2t = f'Which tours pick up at {name}'
        lead = (f'These tours run in {area["label_en"]} and pick up at the hotel. The price on each page is the final '
                f'price per person including transfer.')
        btn = f'All tours from {area["label_en"]}'
        h2s = 'How pickup works'
        steps = ['You message us on WhatsApp with the hotel, the tour and the date. The date is optional and can be agreed later.',
                 'We confirm the pickup time the day before on WhatsApp, because it depends on the route and the boat.',
                 'The driver waits at the hotel gate. You pay after the trip, on site, in euro or Egyptian pounds.']
        h2w = 'Good to know'
        wissen = ['The transfer from the hotel is included in the tour price, with no surcharge.',
                  'Free cancellation up to 48 hours before.',
                  'German-speaking support.',
                  'Desert and culture tours do not start at the boat jetty. We still agree the pickup time at the hotel the day before.']
        faq = [(f'Do you pick up at {name}?', 'Yes, at the hotel gate. We confirm the pickup time the day before on WhatsApp.')]
        if minute:
            faq.append(('How long is the drive to the boat?', f'About {minute} minute' + ('' if minute == 1 else 's') + f' by road, around {km} km to New Marina Hurghada.'))
        faq += [
               ('Does the transfer cost extra?', 'No. The transfer is included in the tour price.'),
               ('Do I have to pay in advance?', 'No. You pay on site after the trip.')]
        h2f, h2r = 'Frequently asked questions', 'Read next'
        links = [(area['page_en'], f'All tours from {area["label_en"]}'),
                 ('/en/hotels/', 'All hotels on the Red Sea'),
                 ('/en/tours-hurghada.html', 'All tours and prices')]
        crumb = ['Home', 'Hotels on the Red Sea', name]
        crumb_urls = ['/en/', '/en/hotels/', en_url]
        inlang = 'en-GB'
        tours_l = [(t['en_url'], t['en_title']) for t in tours if t['en_url']]
        if not tours_l: tours_l = [(t['de_url'], t['de_title']) for t in tours]

    canon = BASE + (de_url if lang == 'de' else en_url)
    ld = {
     "@context": "https://schema.org",
     "@graph": [
      {"@type": "WebPage", "@id": canon + '#page', "url": canon, "name": title, "description": re.sub('<[^>]+>','',desc),
       "inLanguage": inlang,
       "isPartOf": {"@type": "WebSite", "name": "Pyramiden Reisen EU", "url": BASE + '/'},
       "publisher": {"@id": "https://pyramidenreisen.eu/#organization"}},
      {"@type": "FAQPage", "@id": canon + '#faq',
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
      {"@type": "BreadcrumbList", "@id": canon + '#breadcrumb',
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c, "item": BASE + u} for i, (c, u) in enumerate(zip(crumb, crumb_urls))]},
     ]}

    head = f"""<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(re.sub('<[^>]+>','',desc))}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="de" href="{BASE}{de_url}">
<link rel="alternate" hreflang="en" href="{BASE}{en_url}">
<link rel="alternate" hreflang="x-default" href="{BASE}{de_url}">
<link rel="stylesheet" href="/brand.css?v=20270101-css8">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(re.sub('<[^>]+>','',desc))}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pyramiden Reisen EU">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/images/bootstouren-inseln-hurghada/ausflugsboot-riff-hurghada.jpg">
<meta property="og:locale" content="{'de_DE' if lang=='de' else 'en_GB'}">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
"""

    route_note = ''
    if minute:
        route_note = ('<p class="small">Fahrzeit und Strecke sind die berechnete Straßenroute von der New Marina Hurghada '
                      'zum Hotel, auf volle Minuten gerundet.</p>') if lang == 'de' else ('<p class="small">Drive time and '
                      'distance are the calculated road route from New Marina Hurghada to the hotel, rounded to full minutes.</p>')
    facts_html = ''.join(f'<div class="fact"><b>{html.escape(k)}</b>{html.escape(v)}</div>' for k, v in facts)
    tours_html = '\n'.join(f'<li><a href="{u}">{html.escape(t)}</a></li>' for u, t in tours_l)
    steps_html = '\n'.join(f'<li>{html.escape(s)}</li>' for s in steps)
    wissen_html = '\n'.join(f'<li>{html.escape(w)}</li>' for w in wissen)
    faq_html = '\n'.join(f'<h3>{html.escape(q)}</h3>\n<p>{html.escape(a)}</p>' for q, a in faq)
    links_html = '\n'.join(f'<li><a href="{u}">{html.escape(t)}</a></li>' for u, t in links)
    crumb_html = ''.join(f'<li><a href="{u}">{html.escape(c)}</a></li>' if i < 2 else f'<li aria-current="page">{html.escape(c)}</li>' for i, (c, u) in enumerate(zip(crumb, crumb_urls)))

    main = f"""<main class="container">

<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>{crumb_html}</ol>
</nav>

<h1>{html.escape(h1t)}</h1>

<p class="article-meta">{meta}</p>

<div class="card">
<p>{html.escape(intro)}</p>
</div>

<div class="card">
<div class="facts">{facts_html}</div>
{route_note}
</div>

<div class="card">
<h2>{html.escape(h2t)}</h2>
<p>{html.escape(lead)}</p>
<ul class="clean">
{tours_html}
</ul>
<p><a class="button" href="{area['page_de'] if lang=='de' else area['page_en']}">{html.escape(btn)}</a></p>
</div>

<div class="card">
<h2>{html.escape(h2s)}</h2>
<ol>
{steps_html}
</ol>
</div>

<div class="card">
<h2>{html.escape(h2w)}</h2>
<ul>
{wissen_html}
</ul>
</div>

<div class="card">
<h2>{html.escape(h2f)}</h2>
{faq_html}
</div>

<div class="card">
<h2>{html.escape(h2r)}</h2>
<ul class="clean">
{links_html}
</ul>
</div>
"""
    mob = '''<style>
/* Mobil: Platz fuer den WhatsApp-Knopf, damit er ueber keiner Zeile sitzt */
@media(max-width:640px){
 body{padding-bottom:104px}
 .container{padding-left:16px;padding-right:58px}
 .whatsapp-button{width:46px;height:46px;right:6px;bottom:14px}
 .whatsapp-button svg{width:26px;height:26px}
 .facts{grid-template-columns:repeat(2,1fr)}
}
</style>
'''
    return prefix + head + css + '</head>\n' + body + main + mob + tail

def main():
    if '--ich-weiss-dass-die-shell-veraltet-ist' not in sys.argv:
        print(GESPERRT)
        sys.exit(2)
    src = '/tmp/hotels-batch1.json'
    if '--data' in sys.argv: src = sys.argv[sys.argv.index('--data') + 1]
    data = json.load(open(src, encoding='utf-8'))
    only = None
    if '--only' in sys.argv: only = sys.argv[sys.argv.index('--only') + 1]
    made = []
    for h in data:
        if only and h['slug'] != only: continue
        de = page(h, 'de'); en = page(h, 'en')
        os.makedirs('hotels', exist_ok=True); os.makedirs('en/hotels', exist_ok=True)
        open(f"hotels/{h['slug']}.html", 'w', encoding='utf-8').write(de)
        open(f"en/hotels/{h['slug']}.html", 'w', encoding='utf-8').write(en)
        made.append(h['slug'])
        print('ok', h['slug'], len(de), len(en))
    json.dump(made, open('/tmp/hotels-made.json','w'))

if __name__ == '__main__':
    main()
