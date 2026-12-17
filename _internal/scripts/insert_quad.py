import re, json, os, sys

ROOT = '/tmp/pyr'
cat = json.load(open('/tmp/pyr/cat_de.json'))
tours = cat['tours'] + [
    {"href": "/buggytour/", "title": "Buggytour Makadi Bay – Wüste und Rotes Meer", "price": "ab 50 € pro Person", "cat": "wueste", "place": "quad", "badge": "Mit Guide", "hl": ["Buggy-Fahrt durch Sanddünen", "Deutschsprachiger Guide"]},
    {"href": "/tagesausflug-nach-luxor/", "title": "Luxor Tagesausflug", "price": "ab 75 € pro Person", "cat": "kultur", "place": "luxor", "badge": "Hoteltransfer", "hl": ["Hotelabholung", "Deutschsprachiger Guide"]},
]
CATCOUNT = {}
for t in tours:
    CATCOUNT[t['cat']] = CATCOUNT.get(t['cat'], 0) + 1

PIC = {}
for hub in ['touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'wuestensafaris-hurghada.html',
            'kultur-geschichte-hurghada.html', 'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html']:
    h = open(os.path.join(ROOT, hub), encoding='utf-8').read()
    for m in re.finditer(r'<a class="tcard" href="([^"]+)">\s*(<picture>.*?</picture>)', h, re.S):
        PIC.setdefault(m.group(1), re.sub(r'\s+', ' ', m.group(2)).strip())

def pic_for(t):
    if t['href'] in PIC:
        return PIC[t['href']]
    path = ROOT + t['href'] + ('index.html' if t['href'].endswith('/') else '')
    h = open(path, encoding='utf-8').read()
    i = h.find('<h1')
    for cand in re.finditer(r'<picture>(.*?)</picture>', h[i:], re.S):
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
    raise SystemExit('no picture for ' + t['href'])

def key(x):
    m = re.search(r'([\d.]+)\s*\u20ac', x['price'])
    return float(m.group(1).replace('.', '')) if m else 0

me = {'cat': 'wueste', 'place': 'quad'}
others = tours
sel = (sorted([t for t in others if t['place'] == 'quad'], key=key)
       + sorted([t for t in others if t['cat'] == 'wueste' and t['place'] != 'quad'], key=key))[:6]

css = open('/tmp/pyr/strip_css.txt', encoding='utf-8').read()
cards = []
for t in sel:
    cards.append('<a class="xsell-card" href="%s">%s<div class="xsell-b"><h3>%s</h3>'
                 '<p class="xsell-price">%s</p><p class="xsell-count">%d Optionen</p></div></a>'
                 % (t['href'], pic_for(t), t['title'], t['price'], CATCOUNT[t['cat']]))
block = (css + '<div class="xsell">\n<h2>W\u00e4hlen Sie Ihr Erlebnis</h2>\n'
         '<p class="xsell-sub">Andere Touren zum selben Ziel oder f\u00fcr denselben Tag. '
         'Jeder Preis ist der Preis der jeweiligen Tour; die Zahl nennt alle Touren dieser Kategorie.</p>\n'
         '<div class="xsell-grid">\n' + '\n'.join(cards) + '\n</div>\n</div>\n')

path = ROOT + '/quad-ausflug-hurghada24.html'
page = open(path, encoding='utf-8').read()
assert 'class="xsell"' not in page
i = page.find('<div class="card hero')
depth = 0
end = None
for m in re.finditer(r'<div\b|</div>', page[i:]):
    if m.group(0) == '</div>':
        depth -= 1
        if depth == 0:
            end = i + m.end()
            break
    else:
        depth += 1
# skip the CTR-boost card and the facts card that follow the hero
pos = end
for _ in range(3):
    rest = page[pos:]
    m = re.search(r'<div class="card">\s*<div class="facts">(?:.|\n)*?</div>\s*</div>', rest)
    if m and len(m.group(0)) < 800 and m.start() < 400:
        pos = pos + m.end()
        break
    break
open(path, 'w', encoding='utf-8').write(page[:pos] + '\n' + block + page[pos:])
print('inserted at', pos, 'of', len(page))
print(repr(page[pos - 200:pos]))
print('CARDS', len(cards))
