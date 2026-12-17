import re, json, os

ROOT = '/tmp/pyr'
cat = json.load(open('/tmp/pyr/cat_de.json'))
pages = json.load(open('/tmp/tourpages.json'))
encards = json.load(open('/tmp/en_cards.json'))
for t in cat['tours']:
    en = pages[t['href']].get('en')
    if not en:
        continue
    rel = en.replace('https://pyramidenreisen.eu/en/', '')
    path = os.path.join(ROOT, 'en', rel)
    h = open(path, encoding='utf-8').read()
    x = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x))
    h1 = re.search(r'<h1>(.*?)</h1>', h, re.S)
    h1 = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', h1.group(1))).strip() if h1 else ''
    prices = sorted(set(re.findall(r'[^.]{0,20}\d[\d.]* ?\u20ac[^.<|]{0,24}', flat)))[:6]
    low = flat.lower()
    flags = []
    for k, pats in [('private', ['private boat', 'private transfer', 'private guide', 'private tour', 'private speedboat', 'only for you', 'exclusively']),
                    ('hotel', ['hotel transfer', 'hotel pick-up', 'pick-up from hurghada', 'pick-up and return']),
                    ('guide', ['guide', 'egyptologist'])]:
        if any(p in low for p in pats):
            flags.append(k)
    card = encards.get('/en/' + rel)
    print('### en/%s' % rel)
    print('   H1: %s' % h1[:90])
    print('   CARD: %s' % (card['title'][:80] if card else 'NOT ON A HUB CARD'))
    print('   PRICES: %s' % prices[:3])
    print('   FLAGS: %s' % flags)
