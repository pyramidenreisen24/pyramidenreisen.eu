import re, json, os, html

cat = json.load(open('/tmp/pyr/cat_en.json'))
bad = 0
def norm(s):
    s = html.unescape(s)
    s = s.replace('\u00a0', ' ')
    s = re.sub(r'\s+', ' ', s)
    return s.strip().lower()

BADGE = {
    'Private': [r'\bprivate\b', r'only for you', r'your own boat'],
    'Hotel transfer': [r'hotel transfer', r'hotel pick-up', r'pick-up from hurghada', r'pick-up included', r'hotel pick-up included'],
    'With guide': [r'\bguide\b', r'egyptologist'],
}
for t in cat['tours']:
    path = '/tmp/pyr' + t['href']
    if not os.path.exists(path):
        print('MISSING', t['href'])
        bad += 1
        continue
    raw = open(path, encoding='utf-8').read()
    x = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S)
    page = norm(re.sub(r'<[^>]+>', ' ', x))
    if t.get('strip', True):
        num = re.search(r'([\d.]+)\s*\u20ac', t['price']).group(1)
        if num not in page.replace(' ', ''):
            print('PRICE MISSING', t['href'], t['price'])
            bad += 1
    for h in t['hl']:
        if norm(h) not in page:
            print('HL MISSING', t['href'], '|', h)
            bad += 1
    if not any(re.search(p, page) for p in BADGE[t['badge']]):
        print('BADGE UNSUPPORTED', t['href'], t['badge'])
        bad += 1
print('checked', len(cat['tours']), 'problems', bad)
from collections import Counter
print(dict(Counter(t['cat'] for t in cat['tours'] if t.get('strip', True))))
