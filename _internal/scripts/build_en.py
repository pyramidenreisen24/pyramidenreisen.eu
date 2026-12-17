import re, json, os

ROOT = '/tmp/pyr/en'
cat = json.load(open('/tmp/pyr/cat_en.json'))
tours = cat['tours']
by_href = {t['href']: t for t in tours}
eligible = [t for t in tours if t.get('strip', True)]
CATCOUNT = {}
for t in eligible:
    CATCOUNT[t['cat']] = CATCOUNT.get(t['cat'], 0) + 1

EN_HUBS = ['tours-hurghada.html', 'boat-trips-hurghada.html', 'desert-safaris-hurghada.html',
           'culture-history-hurghada.html', 'diving-padi-hurghada.html', 'nile-cruises-hurghada.html']

PIC = {}
for hub in EN_HUBS:
    h = open(os.path.join(ROOT, hub), encoding='utf-8').read()
    for m in re.finditer(r'<a class="tcard" href="([^"]+)">\s*(<picture>.*?</picture>)', h, re.S):
        href, pic = m.group(1), m.group(2)
        if href not in PIC:
            PIC[href] = re.sub(r'\s+', ' ', pic).strip()

def norm_pic(pic):
    pic = pic.replace('fetchpriority="high"', '')
    pic = re.sub(r'\s+', ' ', pic)
    if 'loading=' not in pic:
        pic = pic.replace('<img ', '<img loading="lazy" ')
    pic = re.sub(r'width="\d+"', 'width="400"', pic)
    pic = re.sub(r'height="\d+"', 'height="200"', pic)
    return pic

def pic_from_page(path):
    t = open(path, encoding='utf-8').read()
    h1 = t.find('<h1')
    body = t[h1:] if h1 > 0 else t
    for cand in re.finditer(r'<picture>(.*?)</picture>', body, re.S):
        inner = cand.group(1)
        if 'tuennes-reisen' in inner:
            continue
        src = re.search(r'<img[^>]*src="([^"]+)"', inner)
        alt = re.search(r'<img[^>]*alt="([^"]*)"', inner)
        ss = re.search(r'srcset="([^"]+)"', inner)
        if not src:
            continue
        out = '<picture>'
        if ss:
            out += '<source srcset="%s" type="image/webp">' % ss.group(1)
        out += '<img src="%s" alt="%s" loading="lazy" width="400" height="200" decoding="async"></picture>' % (
            src.group(1), alt.group(1) if alt else '')
        return out
    for cand in re.finditer(r'<img[^>]*src="([^"]+)"[^>]*>', body):
        if 'tuennes-reisen' in cand.group(1):
            continue
        alt = re.search(r'alt="([^"]*)"', cand.group(0))
        return ('<picture><img src="%s" alt="%s" loading="lazy" width="400" height="200" decoding="async"></picture>'
                % (cand.group(1), alt.group(1) if alt else ''))
    og = re.search(r'<meta property="og:image" content="([^"]+)"', t)
    if og:
        return ('<picture><img src="%s" alt="" loading="lazy" width="400" height="200" decoding="async"></picture>' % og.group(1))
    return None

for t in tours:
    if t['href'] not in PIC:
        p = pic_from_page(ROOT + t['href'][3:])
        if p:
            PIC[t['href']] = p
        else:
            print('NO PICTURE', t['href'])
PIC = {k: norm_pic(v) for k, v in PIC.items()}

def key(x):
    m = re.search(r'([\d.]+)\s*\u20ac', x['price'])
    return float(m.group(1).replace('.', '')) if m else 0

def alternatives(href, n=6):
    me = by_href[href]
    others = [t for t in eligible if t['href'] != href]
    same_place = [t for t in others if t['place'] == me['place']]
    same_cat = [t for t in others if t['cat'] == me['cat'] and t['place'] != me['place']]
    rest = [t for t in others if t['cat'] != me['cat']]
    return (sorted(same_place, key=key) + sorted(same_cat, key=key) + sorted(rest, key=key))[:n]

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
SUB = ('Other tours to the same place or for the same day. Each price is the price of that tour; '
       'the number counts all the tours in that category.')

def cards_html(sel):
    out = []
    for t in sel:
        out.append('<a class="xsell-card" href="%s">%s<div class="xsell-b"><h3>%s</h3>'
                   '<p class="xsell-price">%s</p><p class="xsell-count">%d options</p></div></a>'
                   % (t['href'], PIC[t['href']], t['title'], t['price'], CATCOUNT[t['cat']]))
    return '\n'.join(out)

def strip_html(href):
    sel = alternatives(href) if href in by_href else eligible[:6]
    return (STRIP_CSS + '<div class="xsell">\n<h2>Choose your experience</h2>\n'
            '<p class="xsell-sub">' + SUB + '</p>\n<div class="xsell-grid">\n'
            + cards_html(sel) + '\n</div>\n</div>\n')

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
            if re.match(r'\s*<main>', rest):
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

n = 0
for t in tours:
    path = ROOT + t['href'][3:]
    if not os.path.exists(path):
        print('MISSING PAGE', path)
        continue
    page = open(path, encoding='utf-8').read()
    if 'class="xsell"' in page:
        print('ALREADY', t['href'])
        continue
    pos = insert_point(page)
    open(path, 'w', encoding='utf-8').write(page[:pos] + '\n' + strip_html(t['href']) + page[pos:])
    n += 1
print('EN strip pages:', n)

CARD_CSS = """.tcard-badge{display:inline-block;background:#e8f4fb;color:#023e8a;border-radius:999px;padding:2px 9px;font-size:11px;font-weight:700;letter-spacing:.02em;margin:0 0 7px}
.tcard-hl{list-style:none;margin:7px 0 0;padding:0}
.tcard-hl li{position:relative;padding-left:14px;font-size:.82rem;color:#33566f;line-height:1.35;margin:3px 0}
.tcard-hl li::before{content:"";position:absolute;left:0;top:.52em;width:5px;height:5px;border-radius:50%;background:#0b6aa2}
"""
for hub in EN_HUBS:
    path = os.path.join(ROOT, hub)
    t = open(path, encoding='utf-8').read()
    if '.tcard-badge' in t:
        print('HUB ALREADY', hub)
        continue
    cnt = [0]

    def repl(m):
        href, body = m.group(1), m.group(2)
        tt = by_href.get(href)
        if not tt or 'class="tcard-badge"' in body:
            return m.group(0)
        hl = ''.join('<li>%s</li>' % h for h in tt['hl'])
        newbody = re.sub(r'(<div class="tcard-b">)(\s*)<h3>',
                         lambda mm: '%s%s<span class="tcard-badge">%s</span><h3>' % (mm.group(1), mm.group(2), tt['badge']),
                         body, count=1)
        newbody = re.sub(r'(</p>)', r'\1<ul class="tcard-hl">' + hl + '</ul>', newbody, count=1)
        cnt[0] += 1
        return '<a class="tcard" href="%s">%s</a>' % (href, newbody)
    t2 = re.sub(r'<a class="tcard" href="([^"]+)">((?:(?!</a>).)*?)</a>', repl, t, flags=re.S)
    m = re.search(r'(\.tcard-b p\{[^}]*\})', t2)
    if m:
        t2 = t2[:m.end()] + '\n' + CARD_CSS + t2[m.end():]
    else:
        print('NO TCARD CSS', hub)
    open(path, 'w', encoding='utf-8').write(t2)
    print(hub, 'cards updated:', cnt[0])
