import re, json, os, shutil, sys

ROOT = '/tmp/pyr'
cat = json.load(open('/tmp/pyr/cat_de.json'))
tours = cat['tours']

# --- add the two directory tours that are hub cards but were not in the first list
extra = [
    {"href": "/buggytour/", "title": "Buggytour Makadi Bay – Wüste und Rotes Meer", "price": "ab 50 € pro Person",
     "cat": "wueste", "place": "quad", "badge": "Mit Guide", "hl": ["Buggy-Fahrt durch Sanddünen", "Deutschsprachiger Guide"]},
    {"href": "/tagesausflug-nach-luxor/", "title": "Luxor Tagesausflug", "price": "ab 75 € pro Person",
     "cat": "kultur", "place": "luxor", "badge": "Hoteltransfer", "hl": ["Hotelabholung", "Deutschsprachiger Guide"]},
]
have = {t['href'] for t in tours}
for e in extra:
    if e['href'] not in have:
        tours.append(e)

def file_for(href):
    return ROOT + href + ('index.html' if href.endswith('/') else '')

# ---- pictures: from hub cards first
PIC = {}
for hub in ['touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'wuestensafaris-hurghada.html',
            'kultur-geschichte-hurghada.html', 'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html']:
    h = open(os.path.join(ROOT, hub), encoding='utf-8').read()
    for m in re.finditer(r'<a class="tcard" href="([^"]+)">\s*(<picture>.*?</picture>)', h, re.S):
        href, pic = m.group(1), m.group(2)
        if href not in PIC:
            PIC[href] = re.sub(r'\s+', ' ', pic).strip()

def absify(u):
    if u.startswith('http') or u.startswith('/'):
        return u
    return '/' + u

def pic_from_page(path):
    t = open(path, encoding='utf-8').read()
    h1 = t.find('<h1')
    body = t[h1:] if h1 > 0 else t
    m = None
    for cand in re.finditer(r'<picture>(.*?)</picture>', body, re.S):
        if '/images/brand/' in cand.group(1) or 'tuennes-reisen' in cand.group(1):
            continue
        m = cand
        break
    if not m:
        og = re.search(r'<meta property="og:image" content="([^"]+)"', t)
        if og:
            return ('<picture><img src="%s" alt="" loading="lazy" width="400" height="200" decoding="async"></picture>'
                    % absify(og.group(1)))
        return None
    if not m:
        return None
    inner = m.group(1)
    src = re.search(r'<img[^>]*src="([^"]+)"', inner)
    srcset = re.search(r'srcset="([^"]+)"', inner)
    alt = re.search(r'<img[^>]*alt="([^"]*)"', inner)
    if not src:
        return None
    out = '<picture>'
    if srcset:
        out += '<source srcset="%s" type="image/webp">' % absify(srcset.group(1))
    out += '<img src="%s" alt="%s" loading="lazy" width="400" height="200" decoding="async"></picture>' % (
        absify(src.group(1)), alt.group(1) if alt else '')
    return out

for t in tours:
    if t['href'] not in PIC:
        p = pic_from_page(file_for(t['href']))
        if p:
            PIC[t['href']] = p
        else:
            print('NO PICTURE', t['href'])

# normalise pictures: force lazy + 400x200 and absolute src
def norm_pic(pic):
    pic = pic.replace('fetchpriority="high"', '')
    pic = re.sub(r'\s+', ' ', pic)
    pic = re.sub(r'src="(?!http|/)([^"]+)"', lambda m: 'src="/%s"' % m.group(1), pic)
    pic = re.sub(r'srcset="(?!http|/)([^"]+)"', lambda m: 'srcset="/%s"' % m.group(1), pic)
    if 'loading=' not in pic:
        pic = pic.replace('<img ', '<img loading="lazy" ')
    pic = re.sub(r'width="\d+"', 'width="400"', pic)
    pic = re.sub(r'height="\d+"', 'height="200"', pic)
    if 'width=' not in pic:
        pic = pic.replace('<img ', '<img width="400" height="200" ')
    return pic

PIC = {k: norm_pic(v) for k, v in PIC.items()}

CATCOUNT = {}
for t in tours:
    CATCOUNT[t['cat']] = CATCOUNT.get(t['cat'], 0) + 1

PLACE_ORDER = {}
by_href = {t['href']: t for t in tours}

def alternatives(href, n=6):
    me = by_href[href]
    others = [t for t in tours if t['href'] != href]
    same_place = [t for t in others if t['place'] == me['place']]
    same_cat = [t for t in others if t['cat'] == me['cat'] and t['place'] != me['place']]
    rest = [t for t in others if t['cat'] != me['cat']]
    def key(t):
        m = re.search(r'([\d.]+)\s*\u20ac', t['price'])
        return float(m.group(1).replace('.', '')) if m else 0
    out = sorted(same_place, key=key) + sorted(same_cat, key=key) + sorted(rest, key=key)
    return out[:n]

STRIP_CSS = """<style>
.xsell{padding:34px 0;border-top:1px solid #e3ecf5}
.card.hero + .xsell,.xsell:first-child{border-top:0;padding-top:30px}
.xsell h2{font-size:1.4rem;line-height:1.3;color:#023e8a;margin:0 0 6px;letter-spacing:-.01em}
.xsell-sub{font-size:.95rem;line-height:1.6;color:#33566f;margin:0 0 16px;max-width:68ch}
.xsell-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px}
.xsell-card{display:flex;flex-direction:column;border:1px solid #e3ecf5;border-radius:14px;overflow:hidden;background:#fff;text-decoration:none;color:#12324f;transition:box-shadow .15s}
.xsell-card:hover{box-shadow:0 6px 18px rgba(20,60,100,.12)}
.xsell-card picture{display:block}
.xsell-card img{width:100%;height:110px;object-fit:cover;display:block}
.xsell-b{padding:10px 12px 12px;flex:1 1 auto;display:flex;flex-direction:column;gap:5px}
.xsell-b h3{font-size:.88rem;line-height:1.3;margin:0;font-weight:600;color:#12324f}
.xsell-price{margin:0;color:#0a7f5a;font-weight:700;font-size:.88rem}
.xsell-count{margin:0;color:#4a6b88;font-size:.78rem;margin-top:auto}
@media(max-width:600px){.xsell{padding:26px 0}.xsell h2{font-size:1.2rem}.xsell-grid{grid-template-columns:repeat(2,1fr);gap:10px}.xsell-card img{height:82px}.xsell-b{padding:8px 9px 10px}.xsell-b h3{font-size:.8rem}.xsell-price{font-size:.82rem}}
</style>
"""

def strip_html(href):
    cards = []
    for t in alternatives(href):
        cards.append(
            '<a class="xsell-card" href="%s">%s<div class="xsell-b"><h3>%s</h3>'
            '<p class="xsell-price">%s</p><p class="xsell-count">%d Optionen</p></div></a>'
            % (t['href'], PIC[t['href']], t['title'], t['price'], CATCOUNT[t['cat']]))
    return (STRIP_CSS +
            '<div class="xsell">\n<h2>W\u00e4hlen Sie Ihr Erlebnis</h2>\n'
            '<p class="xsell-sub">Andere Touren zum selben Ziel oder f\u00fcr denselben Tag. '
            'Jeder Preis ist der Preis der jeweiligen Tour; die Zahl nennt alle Touren dieser Kategorie.</p>\n'
            '<div class="xsell-grid">\n' + '\n'.join(cards) + '\n</div>\n</div>\n')

# ---------- insertion into a tour page
def hero_end(t):
    i = t.find('<div class="card hero')
    if i < 0:
        return None
    depth = 0
    for m in re.finditer(r'<div\b|</div>', t[i:]):
        if m.group(0) == '</div>':
            depth -= 1
            if depth == 0:
                return i + m.end()
        else:
            depth += 1
    return None

def insert_point(t):
    e = hero_end(t)
    if e is not None:
        pos = e
        for _ in range(3):
            rest = t[pos:]
            m = re.match(r'\s*<main>', rest)
            if m:
                return pos
            m = re.match(r'\s*(<div class="card">(?:.|\n)*?</div>\s*</div>)', rest)
            if m and 'class="facts"' in m.group(1) and len(m.group(1)) < 700:
                pos = pos + m.end()
                continue
            m = re.match(r'\s*<div class="card">\s*<p>(?:.|\n)*?</p>', rest)
            if m and len(m.group(0)) < 500 and '<h2' not in m.group(0):
                return pos + m.start()
            return pos
        return pos
    h1 = t.find('</h1>')
    m = re.search(r'<div class="card', t[h1:])
    if m:
        return h1 + m.start()
    m = re.search(r'</picture>', t[h1:])
    if m:
        return h1 + m.end()
    return h1 + 5

STRIP_PAGES = [t['href'] for t in tours] + ['/giftun-speedboot.html', '/mahmya-speedboot-tour.html',
                                             '/delfin-speedboot-hurghada.html', '/speedboot-tour-hurghada.html']

changed = []
for href in STRIP_PAGES:
    path = file_for(href)
    t = open(path, encoding='utf-8').read()
    if 'class="xsell"' in t:
        print('ALREADY', href)
        continue
    pos = insert_point(t)
    block = strip_html(href) if href in by_href else None
    if href not in by_href:
        # uncatalogued tour page: still show alternatives (its own entry is simply absent)
        cards = []
        me = {'cat': 'boot', 'place': 'giftun'}
        others = tours
        def key(x):
            m = re.search(r'([\d.]+)\s*\u20ac', x['price'])
            return float(m.group(1).replace('.', '')) if m else 0
        sel = sorted([x for x in others if x['place'] == me['place']], key=key)[:4] + \
              sorted([x for x in others if x['cat'] == 'boot' and x['place'] != me['place']], key=key)
        sel = sel[:6]
        for tt in sel:
            cards.append('<a class="xsell-card" href="%s">%s<div class="xsell-b"><h3>%s</h3>'
                         '<p class="xsell-price">%s</p><p class="xsell-count">%d Optionen</p></div></a>'
                         % (tt['href'], PIC[tt['href']], tt['title'], tt['price'], CATCOUNT[tt['cat']]))
        block = (STRIP_CSS + '<div class="xsell">\n<h2>W\u00e4hlen Sie Ihr Erlebnis</h2>\n'
                 '<p class="xsell-sub">Andere Touren zum selben Ziel oder f\u00fcr denselben Tag. '
                 'Jeder Preis ist der Preis der jeweiligen Tour; die Zahl nennt alle Touren dieser Kategorie.</p>\n'
                 '<div class="xsell-grid">\n' + '\n'.join(cards) + '\n</div>\n</div>\n')
    new = t[:pos] + '\n' + block + t[pos:]
    open(path, 'w', encoding='utf-8').write(new)
    changed.append(href)

print('strip pages:', len(changed))

# ---------- hub cards
CARD_CSS = """.tcard-badge{display:inline-block;background:#e8f4fb;color:#023e8a;border-radius:999px;padding:2px 9px;font-size:11px;font-weight:700;letter-spacing:.02em;margin:0 0 7px}
.tcard-hl{list-style:none;margin:7px 0 0;padding:0}
.tcard-hl li{position:relative;padding-left:14px;font-size:.82rem;color:#33566f;line-height:1.35;margin:3px 0}
.tcard-hl li::before{content:"";position:absolute;left:0;top:.52em;width:5px;height:5px;border-radius:50%;background:#0b6aa2}
"""

HUBS = ['touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'wuestensafaris-hurghada.html',
        'kultur-geschichte-hurghada.html', 'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html']
for hub in HUBS:
    path = os.path.join(ROOT, hub)
    t = open(path, encoding='utf-8').read()
    if '.tcard-badge' in t:
        print('HUB ALREADY', hub)
        continue
    n = 0
    def repl(m):
        global n
        whole, href, body = m.group(0), m.group(1), m.group(2)
        tt = by_href.get(href)
        if not tt:
            return whole
        if 'class="tcard-badge"' in body:
            return whole
        hl = ''.join('<li>%s</li>' % h for h in tt['hl'])
        newbody = re.sub(r'(<div class="tcard-b">)(\s*)<h3>',
                         lambda mm: '%s%s<span class="tcard-badge">%s</span><h3>' % (mm.group(1), mm.group(2), tt['badge']),
                         body, count=1)
        newbody = re.sub(r'(</p>)', r'\1<ul class="tcard-hl">' + hl + '</ul>', newbody, count=1)
        n += 1
        return '<a class="tcard" href="%s">%s</a>' % (href, newbody)
    t2 = re.sub(r'<a class="tcard" href="([^"]+)">((?:(?!</a>).)*?)</a>', repl, t, flags=re.S)
    # css: append to the style block that holds .tcard rules
    m = re.search(r'(\.tcard-b p\{[^}]*\})', t2)
    if m:
        t2 = t2[:m.end()] + '\n' + CARD_CSS + t2[m.end():]
    else:
        print('NO TCARD CSS', hub)
    open(path, 'w', encoding='utf-8').write(t2)
    print(hub, 'cards updated:', n)
