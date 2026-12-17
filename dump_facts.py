import re, json

d = json.load(open('/tmp/tourpages.json'))
cards = json.load(open('/tmp/cards.json'))
cardby = {}
for c in cards:
    cardby.setdefault(c['href'], c)

def text_of(path):
    t = open(path, encoding='utf-8').read()
    x = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    x = re.sub(r'<[^>]+>', ' ', x)
    x = re.sub(r'&nbsp;', ' ', x)
    x = re.sub(r'\s+', ' ', x)
    return t, x

PAT = {
    'TR': r'[^.]{0,110}(?:Hoteltransfer|Abholung (?:vom|im) Hotel|Abholung inklusive|Transfer inklusive)[^.]{0,90}\.',
    'LU': r'[^.]{0,110}(?:Mittagessen|Lunch|Buffet)[^.]{0,90}\.',
    'SN': r'[^.]{0,90}Schnorchelstopp[^.]{0,90}\.',
    'PR': r'[^.]{0,80}\b(?:privat|Privat|Privattour|nur f\u00fcr euch)\b[^.]{0,80}\.',
    'DU': r'[^.]{0,40}ca\. ?[\d,]+\s*(?:Std|Stunden)[^.]{0,60}\.',
}
for u, v in sorted(d.items()):
    t, x = text_of(v['file'])
    c = cardby.get(u, {})
    print('=' * 100)
    print(u, '| hubprice:', c.get('price', '-'))
    ab = sorted(set(re.findall(r'ab \d[\d.]*\s*\u20ac[^.<|]{0,25}', x)))
    print('  AB:', ab[:3])
    for k, p in PAT.items():
        m = re.findall(p, x)
        m = [s.strip()[:150] for s in m[:2]]
        if m:
            print('  %s: %s' % (k, ' || '.join(m)))
