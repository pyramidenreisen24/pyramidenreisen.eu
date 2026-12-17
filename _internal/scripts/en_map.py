import re, json, os

ROOT = '/tmp/pyr'
cat = json.load(open('/tmp/pyr/cat_de.json'))
tours = cat['tours'] + [
    {"href": "/buggytour/", "title": "Buggytour Makadi Bay", "price": "ab 50 € pro Person", "cat": "wueste", "place": "quad", "badge": "Mit Guide", "hl": ["", ""]},
    {"href": "/tagesausflug-nach-luxor/", "title": "Luxor Tagesausflug", "price": "ab 75 € pro Person", "cat": "kultur", "place": "luxor", "badge": "Hoteltransfer", "hl": ["", ""]},
]
pages = json.load(open('/tmp/tourpages.json'))
out = []
for t in tours:
    de = pages.get(t['href'], {})
    en = de.get('en')
    if not en:
        out.append((t['href'], 'NO EN TWIN', '', '', ''))
        continue
    rel = en.replace('https://pyramidenreisen.eu/en/', '')
    path = os.path.join(ROOT, 'en', rel)
    if not os.path.exists(path):
        out.append((t['href'], 'EN FILE MISSING ' + rel, '', '', ''))
        continue
    h = open(path, encoding='utf-8').read()
    x = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x))
    prices = sorted(set(re.findall(r'from \d[\d.]* ?\u20ac[^.<|]{0,22}', flat)))[:2]
    lis = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip() for s in re.findall(r'<li[^>]*>(.*?)</li>', x, re.S)]
    seen = []
    for s in lis:
        if s and len(s) <= 52 and s not in seen:
            seen.append(s)
    print('### %s -> en/%s' % (t['href'], rel))
    print('    PRICES: ' + str(prices))
    print('    LI: ' + ' | '.join(seen[:10]))
