import re, json, os, unicodedata

cat = json.load(open('/tmp/pyr/cat_de.json'))
d = json.load(open('/tmp/tourpages.json'))

def norm(s):
    s = s.replace('\u00a0', ' ')
    s = re.sub(r'&amp;', '&', s)
    s = re.sub(r'&middot;', '.', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip().lower()

BADGE = {
    'Privat': [r'\bprivat', r'nur f\u00fcr dich', r'nur f\u00fcr euch', r'exklusiv f\u00fcr dich', r'private'],
    'Hoteltransfer': [r'hoteltransfer', r'abholung vom hotel', r'hotelabholung', r'abholung ab hurghada', r'transfer ab hurghada', r'abholung und r\u00fcckfahrt vom hotel', r'abholung am hotel'],
    'Mit Guide': [r'\bguide\b', r'\u00e4gyptologe', r'reiseleiter'],
}

bad = 0
for t in cat['tours']:
    href = t['href']
    v = d.get(href)
    if not v:
        print('MISSING PAGE', href)
        bad += 1
        continue
    raw = open('/tmp/pyr/' + v['file'], encoding='utf-8').read()
    page = norm(raw)
    # price number must appear
    num = re.search(r'([\d.]+)\s*\u20ac', t['price']).group(1)
    if num not in page.replace(' ', '') and num not in page:
        print('PRICE MISSING', href, t['price'])
        bad += 1
    for h in t['hl']:
        hn = norm(h)
        if hn not in page:
            # allow digits/spacing variants
            alt = re.sub(r'[^a-z0-9]', '', hn)
            if alt not in re.sub(r'[^a-z0-9]', '', page):
                print('HL MISSING', href, '|', h)
                bad += 1
    pats = BADGE[t['badge']]
    if not any(re.search(p, page) for p in pats):
        print('BADGE UNSUPPORTED', href, t['badge'])
        bad += 1
print('---- checked', len(cat['tours']), 'problems', bad)

# category counts
from collections import Counter
c = Counter(t['cat'] for t in cat['tours'])
print(dict(c))
print('hreflang en available:', sum(1 for t in cat['tours'] if d.get(t['href'], {}).get('en')))
