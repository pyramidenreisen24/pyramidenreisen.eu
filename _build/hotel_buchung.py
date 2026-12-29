#!/usr/bin/env python3
"""Hotelseiten als Buchungsseite: Touren mit Preis, Dauer und Anfrageformular.

Je Hotel: die Touren, die dort laut ihrer eigenen Tourseite abholen (Block
"Anfahrt je Abholgebiet" / "Pick-up by area"), gefiltert nach Region, sortiert
nach Naehe im Titel, Reihenfolge der Tourenart und Transferzeit. Preis und
Dauer kommen unveraendert von der Tourseite; es gibt keine hotelabhaengigen
Preise. Dazu ein Anfrageformular mit Tour-Auswahl, in dem jede Option ihren
Preis traegt.

Aufruf:
  python3 _build/hotel_buchung.py --dry slug1 slug2 ...   # nur anzeigen
  python3 _build/hotel_buchung.py slug1 slug2 ...         # schreiben
  python3 _build/hotel_buchung.py --touren slug1 ...      # nur Ruecklinks auf Tourseiten
"""
import re, json, sys, glob, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

PRIO = ['white-island', 'orange-bay', 'mahmya', 'giftun', 'delfin', 'speedboot',
        'quad-makadi', 'schnorchel', 'glasboden', 'reiten', 'pferde', 'hammam',
        'spa', 'massage', 'luxor', 'kairo', 'jeep', 'buggy']
PRIO_HOTELS = set()
NICHT_TAGESTOUR = re.compile(r'(\d+-tage|tage-|nilkreuzfahrt|paket-|reiseplaner|saison-)')
AREAS = ['Hurghada', 'El Gouna', 'Makadi Bay', 'Sahl Hasheesh', 'Soma Bay', 'Safaga',
         'Marsa Alam', 'El Quseir', 'Port Ghalib', 'Abu Soma', 'Abu Dabbab', 'Coraya Bay']
REGION = {'Hurghada': 'hurghada', 'El Gouna': 'hurghada', 'Makadi Bay': 'hurghada',
          'Sahl Hasheesh': 'hurghada', 'Soma Bay': 'hurghada', 'Abu Soma': 'hurghada',
          'Safaga': 'safaga', 'Marsa Alam': 'marsa', 'Port Ghalib': 'marsa', 'El Quseir': 'marsa'}
TITELREGION = [('Safaga', 'safaga'), ('Marsa Alam|Port Ghalib|El Quseir', 'marsa')]
SLUGAREA = [('soma', 'Soma Bay'), ('makadi', 'Makadi Bay'), ('gouna', 'El Gouna'),
            ('sahl', 'Sahl Hasheesh'), ('safaga', 'Safaga'), ('marsa', 'Marsa Alam'),
            ('quseir', 'El Quseir'), ('ghalib', 'Port Ghalib')]

TXT = {
 'de': {
  'h2': 'Touren ab {hotel}: Preis, Dauer und Anfrage',
  'lead': ('Diese Touren holen am {hotel} ab. Preis und Dauer stehen so auf der jeweiligen Tourseite und '
           'gelten für alle Hotels gleich. Der Transfer vom Hoteltor ist im Preis enthalten, bezahlt wird '
           'vor Ort nach dem Ausflug.'),
  'th_tour': 'Tour', 'th_preis': 'Preis', 'th_dauer': 'Dauer',
  'anfrage': 'Anfragen',
  'dauer_absprache': 'nach Absprache', 'dauer_auf_anfrage': 'auf Anfrage',
  'note': ('Preise und Dauer sind die Angaben der Tourseite, Stand {stand}. Fahrzeit und Strecke von der '
           'New Marina Hurghada stehen oben auf dieser Seite; die Abholzeit am Hoteltor bestätigen wir am '
           'Vortag per WhatsApp.'),
  'form_tour': 'Tour', 'form_h2': 'Anfrage für Gäste im {hotel}',
  'form_lead': ('Tour wählen, Datum und Personenzahl eintragen: wir bestätigen Abholzeit und Preis per '
                'WhatsApp. Keine Vorauszahlung.'),
  'alle': 'Alle Touren in {gebiet}', 'preis_anfrage': 'Preis auf Anfrage',
 },
 'en': {
  'h2': 'Tours from {hotel}: price, duration and enquiry',
  'lead': ('These tours pick up at {hotel}. Price and duration are the figures on each tour page and are the '
           'same for every hotel. The transfer from the hotel gate is included, you pay on site after the trip.'),
  'th_tour': 'Tour', 'th_preis': 'Price', 'th_dauer': 'Duration',
  'anfrage': 'Enquire',
  'dauer_absprache': 'by arrangement', 'dauer_auf_anfrage': 'on request',
  'note': ('Prices and durations are the figures from the tour page, as of {stand}. Drive time and route from '
           'New Marina Hurghada are at the top of this page; we confirm the pickup time at the hotel gate the '
           'day before on WhatsApp.'),
  'form_tour': 'Tour', 'form_h2': 'Enquiry for guests at {hotel}',
  'form_lead': ('Choose the tour, add date and number of guests: we confirm pickup time and price on WhatsApp. '
                'No advance payment.'),
  'alle': 'All tours in {gebiet}', 'preis_anfrage': 'price on request',
 },
}
AREA_PAGE = {
 'de': {'Hurghada': '/touren-hurghada.html', 'El Gouna': '/el-gouna-ausfluege.html',
        'Makadi Bay': '/makadi-bay-ausfluege.html', 'Sahl Hasheesh': '/sahl-hasheesh-ausfluege.html',
        'Soma Bay': '/soma-bay-ausfluege.html', 'Safaga': '/safaga-ausfluege.html',
        'Marsa Alam': '/marsa-alam-ausfluege.html', 'El Quseir': '/el-quseir-ausfluege.html',
        'Port Ghalib': '/marsa-alam-ausfluege.html'},
 'en': {'Hurghada': '/en/tours-hurghada.html', 'El Gouna': '/en/el-gouna-trips.html',
        'Makadi Bay': '/en/makadi-bay-trips.html', 'Sahl Hasheesh': '/en/sahl-hasheesh-trips.html',
        'Soma Bay': '/en/soma-bay-trips.html', 'Safaga': '/en/safaga-trips.html',
        'Marsa Alam': '/en/marsa-alam-trips.html', 'El Quseir': '/en/el-quseir-trips.html',
        'Port Ghalib': '/en/marsa-alam-trips.html'},
}


def clean(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()


def read(p):
    return open(p, encoding='utf-8').read()


def h1_of(path):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', read(path), re.S)
    return html.unescape(clean(m.group(1))) if m else ''


def facts(path):
    out = {}
    for m in re.finditer(r'<div class="fact"><b>(.*?)</b>(.*?)</div>', read(path), re.S):
        out[html.unescape(clean(m.group(1)))] = html.unescape(clean(m.group(2)))
    return out


def dauer_of(path):
    s = read(path)
    # 1) Fakt mit Beschriftung Dauer/duration (Wert davor oder dahinter)
    for m in re.finditer(r'<div class="fact"><b>(.*?)</b>(.*?)</div>', s, re.S):
        a, b = clean(m.group(1)), clean(m.group(2))
        if b.lower().startswith(('dauer', 'duration')):
            return a
        if a.lower().startswith(('dauer', 'duration')):
            return b
    # 2) Fakt ohne Beschriftung, der selbst eine Dauer ist ("approx. 5-7 hrs")
    for m in re.finditer(r'<div class="fact"><b>(.*?)</b>\s*</div>', s, re.S):
        a = clean(m.group(1))
        if re.search(r'\d', a) and re.search(r'(hrs|hours|Std|Stunden|Tage|days)', a, re.I):
            return a
    # 3) Satz mit "dauert" oder "Dauer" und einer Zeitangabe
    txt = clean(re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S))
    for satz in re.split(r'(?<=[.!?])\s+', txt):
        if not re.search(r'dauert|Dauer|duration|lasts', satz, re.I):
            continue
        m = re.search(r'(\d+)\s*(?:bis\s*(\d+)\s*)?(Stunden|Std\.?|Tage|hours|hrs|days)', satz, re.I)
        if m:
            return m.group(0).strip()
        m = re.search(r'(zwei|drei|vier|f\u00fcnf|sechs|sieben|acht|neun|zehn|two|three|four|five|six|seven|eight|nine|ten)\s*(Stunden|Tage|hours|days)', satz, re.I)
        if m:
            return m.group(0).strip()
    # 3b) Satz, der mit einer Zeitangabe beginnt ("13 bis 14 Stunden von der Abholung ...")
    for satz in re.split(r'(?<=[.!?])\s+', txt):
        m = re.match(r'\s*(\d+)\s*(?:bis\s*(\d+)\s*)?(Stunden|Tage|hours|days)\b', satz, re.I)
        if m:
            return m.group(0).strip()
    # 4) Kurzbeschreibung im JSON-LD ("... 13 Stunden ...")
    for m in re.finditer(r'"description"\s*:\s*"([^"]{20,400})"', s):
        d = m.group(1)
        mm = re.search(r'(\d+)\s*(?:bis\s*(\d+)\s*)?(Stunden|Tage|hours|days)', d, re.I)
        if mm and not re.search(r'(Stornier|vorher|Anfahrt|Fahrt)', d[max(0, mm.start() - 25):mm.start()]):
            return mm.group(0).strip()
        mm = re.search(r'(zwei|drei|vier|f\u00fcnf|sechs|sieben|acht|neun|zehn|two|three|four|five|six|seven|eight|nine|ten)\s*(Stunden|Tage|hours|days)', d, re.I)
        if mm:
            return mm.group(0).strip()
    return None


def gebiete_of(path):
    s = read(path)
    m = re.search(r'<h2>(?:Anfahrt je Abholgebiet|Pick-?up by area[^<]*)</h2>(.*?)</div>', s, re.S)
    if not m:
        return {}
    out = {}
    for li in re.findall(r'<li>(.*?)</li>', m.group(1), re.S):
        b = re.search(r'<b>(.*?)</b>', li)
        if not b:
            continue
        mm = re.search(r'(\d+)\s*(?:Minuten|minutes)', li)
        out[html.unescape(clean(b.group(1)))] = int(mm.group(1)) if mm else None
    return out


def preis_html(path):
    m = re.search(r'<p class="br-preis">(.*?)</p>', read(path), re.S)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''


def preis_num(path):
    m = re.search(r'data-preis="([\d.]+)"', read(path))
    return m.group(1).replace('.', '') if m else ''


def einheit(path):
    m = re.search(r'data-einheit="([^"]*)"', read(path))
    return m.group(1) if m else 'person'


def form_of(path):
    m = re.search(r'<form class="tr-form".*?</form>', read(path), re.S)
    return m.group(0) if m else ''


def prio(slug):
    for i, p in enumerate(PRIO):
        if p in slug:
            return i
    return 99


def kurz(titel):
    kopf, sep, rest = titel.partition(': ')
    if sep and re.match(r'^(Ausfl\u00fcge|Inselausfl\u00fcge|Touren|W\u00fcstensafaris|Trips|Tours|Excursions|Bootstouren)\b', kopf):
        if len(rest) > 8:
            return rest
    if sep and len(kopf) > 8:
        return kopf
    if ' – ' in titel:
        t = titel.split(' – ', 1)[0].strip()
        if len(t.split()) >= 2:
            return t
    return titel


def region_of(titel, gebiete):
    for pat, r in TITELREGION:
        if re.search(pat, titel, re.I):
            return r
    if 'Safaga' in gebiete and 'Hurghada' not in gebiete:
        return 'safaga'
    return 'hurghada'


def touren_index():
    """DE-Slug -> {de: {...}, en: {...}|None}; EN ueber hreflang verknuepft."""
    out = {}
    for p in sorted(glob.glob('*.html')):
        s = read(p)
        if 'class="tr-form"' not in s:
            continue
        m = re.search(r'<link rel="alternate" hreflang="en" href="https://pyramidenreisen\.eu/(en/[^"]+)"', s)
        en = m.group(1) if m and os.path.exists(m.group(1)) else None
        out[p] = {'de': {'path': p, 'titel': h1_of(p), 'preis_html': preis_html(p),
                         'preis_num': preis_num(p), 'einheit': einheit(p),
                         'dauer': dauer_of(p), 'gebiete': gebiete_of(p)},
                  'en': None}
        if en:
            out[p]['en'] = {'path': en, 'titel': h1_of(en), 'preis_html': preis_html(en),
                            'preis_num': preis_num(en), 'einheit': einheit(en),
                            'dauer': dauer_of(en), 'gebiete': gebiete_of(en)}
    # Fehlende Abholgebiete der EN-Fassung aus der DE-Fassung ziehen (gleiche Tour,
    # Uebersetzungsluecke). Preis und Dauer NIE aus der anderen Sprache: fehlt der
    # Wert, steht auf der Seite "auf Anfrage" und der Bericht nennt die Stelle.
    fehlt = []
    for slug, t in out.items():
        if not t['en']:
            continue
        if not t['en']['gebiete']:
            t['en']['gebiete'] = t['de']['gebiete']
        for feld in ('preis_num', 'dauer'):
            if not t['en'][feld]:
                fehlt.append((slug, feld))
    touren_index.fehlt = fehlt
    return out


def area_of(path, slug):
    f = facts(path)
    a = f.get('Gebiet') or f.get('Area')
    if a:
        return a
    s = read(path)
    h = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    t = html.unescape(clean(h.group(1))) if h else ''
    for x in AREAS:
        if re.search(r'\bin ' + re.escape(x), t):
            return x
    for x in AREAS:
        if re.search(r'(liegt in|is in)\s+' + re.escape(x), s):
            return x
    for key, x in SLUGAREA:
        if key in slug:
            return x
    txt = re.sub(r'<[^>]+>', ' ', s)
    z = sorted(((txt.count(x), x) for x in AREAS), reverse=True)
    if z and z[0][0] >= 2:
        return z[0][1]
    return ''


def auswahl(idx, gebiet, maxn=6):
    reg = REGION.get(gebiet, 'hurghada')
    k = []
    for slug, t in idx.items():
        d = t['de']
        if NICHT_TAGESTOUR.search(slug):
            continue
        if gebiet not in d['gebiete']:
            continue
        if region_of(d['titel'], d['gebiete']) != reg:
            continue
        im_titel = 0 if gebiet.lower() in d['titel'].lower() else 1
        minuten = d['gebiete'][gebiet] if d['gebiete'][gebiet] is not None else 999
        k.append((im_titel, prio(slug), minuten, d['titel'], slug))
    k.sort()
    return [x[-1] for x in k[:maxn]]


def dauer_text(d, lang):
    if not d:
        return TXT[lang]['dauer_auf_anfrage']
    return d if re.search(r'\d', d) else TXT[lang]['dauer_absprache']


def card(lang, hotel, gebiet, stand, slugs, idx):
    T = TXT[lang]
    zeilen, optionen = [], []
    for i, s in enumerate(slugs):
        t = idx[s][lang]
        url = '/' + t['path'] if lang == 'de' else '/' + t['path']
        lab = kurz(t['titel'])
        p = t['preis_html'] or T['preis_anfrage']
        zeilen.append('<tr><td><a href="%s">%s</a></td><td class="hb-preis">%s</td><td>%s</td>'
                      '<td><a class="hb-anfrage" href="#buchung" data-tour="%s">%s</a></td></tr>'
                      % (url, html.escape(lab), p, html.escape(dauer_text(t['dauer'], lang)),
                         html.escape(lab), T['anfrage']))
        optionen.append('<option value="%s" data-preis="%s" data-einheit="%s"%s>%s</option>'
                        % (html.escape(lab), t['preis_num'], t['einheit'],
                           ' selected' if i == 0 else '', html.escape(lab)))
    erster = idx[slugs[0]][lang]
    form = form_of(erster['path'])
    form = re.sub(r'data-preis="[^"]*"', 'data-preis="%s"' % erster['preis_num'], form, count=1)
    form = re.sub(r'data-einheit="[^"]*"', 'data-einheit="%s"' % erster['einheit'], form, count=1)
    form = re.sub(r'data-tour="[^"]*"', 'data-tour="%s"' % html.escape(kurz(erster['titel'])), form, count=1)
    form = form.replace('id="buchung"', 'id="anfrage"')
    form = re.sub(r'(<option value="%s")' % re.escape(gebiet), r'\1 selected', form, count=1)
    form = re.sub(r'(<input type="text" name="hotel"[^>]*?)>', r'\1 value="%s">' % html.escape(hotel), form, count=1)
    form = re.sub(r'(<form class="tr-form"[^>]*>)',
                  lambda m: m.group(1) + '\n<label>%s<select name="tour">%s</select></label>'
                  % (T['form_tour'], '\n'.join(optionen)), form, count=1)

    stil = ''
    ts = read(erster['path'])
    for m in re.finditer(r'<style>(.*?)</style>', ts, re.S):
        if '.booking-request' in m.group(1) or '.preis-live' in m.group(1):
            stil = m.group(1).strip()
            break
    return f"""<!-- hotel-buchung:v1 -->
<div class="card hotel-buchung" id="buchung">
<h2>{html.escape(T['h2'].format(hotel=hotel))}</h2>
<p>{html.escape(T['lead'].format(hotel=hotel))}</p>
<table class="hb-tabelle">
<thead><tr><th>{T['th_tour']}</th><th>{T['th_preis']}</th><th>{T['th_dauer']}</th><th></th></tr></thead>
<tbody>
{chr(10).join(zeilen)}
</tbody></table>
<p class="small">{html.escape(T['note'].format(stand=stand))}</p>
<p><a class="button" href="{AREA_PAGE[lang].get(gebiet, AREA_PAGE[lang]['Hurghada'])}">{html.escape(T['alle'].format(gebiet=gebiet))}</a></p>
<div class="booking-request">
<h3>{html.escape(T['form_h2'].format(hotel=hotel))}</h3>
<p>{html.escape(T['form_lead'])}</p>
{form}
</div>
<script>(function(){{var f=document.getElementById('anfrage');if(!f)return;var s=f.querySelector('[name=tour]');var l=document.querySelectorAll('.hb-anfrage');for(var i=0;i<l.length;i++){{l[i].addEventListener('click',function(){{var v=this.getAttribute('data-tour');if(s){{for(var j=0;j<s.options.length;j++){{if(s.options[j].value===v){{s.selectedIndex=j;}}}}s.dispatchEvent(new Event('change',{{bubbles:true}}));}}}});}}}})();</script>
</div>
<style>
{stil}
.hotel-buchung .booking-request{{padding:0}}
.hotel-buchung .hb-tabelle{{width:100%;border-collapse:collapse;margin:14px 0 8px;font-size:.95rem}}
.hotel-buchung .hb-tabelle th{{text-align:left;font-weight:600;color:#023e8a;padding:8px 6px;border-bottom:2px solid #e3ecf5}}
.hotel-buchung .hb-tabelle td{{padding:8px 6px;border-bottom:1px solid #eef3f8;vertical-align:top}}
.hotel-buchung .hb-preis{{white-space:nowrap}}
.hotel-buchung .hb-anfrage{{white-space:nowrap;font-weight:600}}
.hotel-buchung h3{{margin-top:22px}}
@media(max-width:640px){{.hotel-buchung .hb-tabelle{{font-size:.9rem}}
.hotel-buchung .hb-tabelle th:nth-child(3),.hotel-buchung .hb-tabelle td:nth-child(3){{display:none}}}}
</style>
"""


def strip_old(s):
    s = re.sub(r'\s*<div class="card hotel-touren">.*?</div>\s*(?=</main>)', '\n', s, flags=re.S)
    s = re.sub(r'\s*<!-- hotel-buchung:v1 -->.*?</style>\s*', '\n', s, flags=re.S)
    return s


def kartenende(s, start):
    tiefe, i = 0, start
    while True:
        o, c = s.find('<div', i), s.find('</div>', i)
        if c < 0:
            return -1
        if 0 <= o < c:
            tiefe += 1
            i = o + 4
        else:
            tiefe -= 1
            i = c + 6
            if tiefe == 0:
                return i


def einsetzen(path, block, lang):
    s = strip_old(read(path))
    ziel = None
    for m in re.finditer(r'<div class="card">\s*<h2>([^<]*)</h2>', s):
        t = m.group(1)
        if t.startswith(('Ausflüge ab dem', 'Tours from ', 'Trips from ', 'Welche Touren', 'Which tours')):
            ziel = m.start()
            break
    if ziel is None:
        return False
    ende = kartenende(s, ziel)
    if ende < 0:
        return False
    s = s[:ende] + '\n' + block + s[ende:]
    if '/buchung.js' not in s:
        s = s.replace('</body>', '<script src="/buchung.js?v=20261229g"></script>\n</body>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    return True


def hotel_name(path, lang):
    t = h1_of(path)
    t = re.sub(r'^(Ausflüge ab|Tours from)\s*', '', t).strip()
    if ' in ' in t:
        t = t.split(' in ')[0].strip()
    if ':' in t and len(t.split(':')[0]) > 3:
        t = t.split(':')[0].strip()
    return t



# ---------------------------------------------------------------- Ruecklinks

def hotel_index():
    """slug -> {name, area, minuten, lang: [..]} aus den Hotelseiten."""
    out = {}
    for p in sorted(glob.glob('hotels/*.html')):
        if p.endswith('index.html'):
            continue
        slug = os.path.basename(p)[:-5]
        f = facts(p)
        minuten = f.get('Fahrt zum Boot') or f.get('Drive to the boat') or ''
        m = re.search(r'(\d+)', minuten)
        out[slug] = {'name': hotel_name(p, 'de'), 'area': area_of(p, slug),
                     'min': int(m.group(1)) if m else 999}
    return out


def rueck_link(idx, slug, prio_slugs, hotels, lang='de'):
    t = idx[slug]
    gebiete = t['de']['gebiete']
    kandidaten = [(0 if s in prio_slugs else 1, h['min'], h['name'], s)
                  for s, h in hotels.items() if h['area'] in gebiete]
    kandidaten.sort()
    aus = kandidaten[:10]
    if not aus:
        return None
    zeilen = []
    for _, mins, name, s in aus:
        zeit = f', etwa {mins} Minuten zum Boot' if mins < 999 else ''
        zeilen.append(f'<li><a href="/hotels/{s}.html">{html.escape(name)}</a>'
                      f'<span class="small"> &ndash; {html.escape(hotels[s]["area"])}{zeit}</span></li>')
    gebiet = hotels[aus[0][3]]['area']
    if lang == 'de':
        kopf = ('<h2>Hotels, die auf dieser Tour abholen</h2>\n'
                '<p>Diese Häuser liegen im Abholgebiet dieser Tour. Auf der Seite des Hauses stehen '
                'Fahrzeit und Ablauf der Abholung, hier geht es zur Anfrage.</p>\n')
        fuss = (f'<p><a href="/hotels/">Alle Hotels am Roten Meer</a> &middot; '
                f'<a href="{AREA_PAGE["de"].get(gebiet, "/touren-hurghada.html")}">Alle Touren in {gebiet}</a></p>\n')
    else:
        kopf = ('<h2>Hotels that this tour picks up from</h2>\n'
                '<p>These hotels are in the pickup area of this tour. Each hotel page shows the drive time '
                'and how pickup works; the enquiry form is on this page.</p>\n')
        fuss = (f'<p><a href="/en/hotels/">All hotels on the Red Sea</a> &middot; '
                f'<a href="{AREA_PAGE["en"].get(gebiet, "/en/tours-hurghada.html")}">All tours in {gebiet}</a></p>\n')
    zeilen = [z.replace('/hotels/', '/en/hotels/') if lang == 'en' else z for z in zeilen]
    return ('<!-- hotel-links:v1 -->\n<div class="card hotel-links">\n' + kopf +
            '<ul class="clean">\n' + '\n'.join(zeilen) + '\n</ul>\n' + fuss + '</div>\n')


def touren_setzen(slugs, prio_slugs):
    idx = touren_index()
    hotels = hotel_index()
    gebraucht = set()
    for slug in slugs:
        gebiet = area_of(f'hotels/{slug}.html', slug)
        for t in auswahl(idx, gebiet):
            gebraucht.add(t)
    n = 0
    for t in sorted(gebraucht):
        for lang in ('de', 'en'):
            eintrag = idx[t].get(lang)
            if not eintrag:
                continue
            p = eintrag['path']
            if not os.path.exists(p):
                continue
            block = rueck_link(idx, t, prio_slugs, hotels, lang)
            if not block:
                continue
            s = read(p)
            s = re.sub(r'\s*<!-- hotel-links:v1 -->.*?</div>\s*', '\n', s, flags=re.S)
            s = s.replace('</main>', block + '</main>', 1)
            open(p, 'w', encoding='utf-8').write(s)
            n += 1
    print('Tourseiten mit Ruecklink:', n, 'von', len(gebraucht))


def main():
    args = sys.argv[1:]
    dry = '--dry' in args
    if '--touren' in args:
        slugs = [a for a in args if not a.startswith('--')]
        touren_setzen(slugs, set(slugs))
        return
    slugs = [a for a in args if not a.startswith('--')]
    idx = touren_index()
    for slug in slugs:
        for lang, basis in (('de', 'hotels'), ('en', 'en/hotels')):
            p = f'{basis}/{slug}.html'
            if not os.path.exists(p):
                print(slug, lang, 'FEHLT')
                continue
            gebiet = area_of(p, slug)
            aus = auswahl(idx, gebiet) if gebiet else []
            namen = ' | '.join(kurz(idx[s][lang]['titel']) for s in aus)
            print(f'{slug:45s} {lang} {gebiet or "?":14s} {len(aus)}: {namen}')
            if dry or not aus:
                continue
            hotel = hotel_name(p, lang)
            stand = '29. Dezember 2026' if lang == 'de' else '29 December 2026'
            ok = einsetzen(p, card(lang, hotel, gebiet, stand, aus, idx), lang)
            if not ok:
                print('  Karte nicht gefunden:', p)


if __name__ == '__main__':
    main()
