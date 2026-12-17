import re, json

cat = json.load(open('/tmp/pyr/cat_de.json'))
d = json.load(open('/tmp/tourpages.json'))
for t in cat['tours']:
    v = d[t['href']]
    raw = open('/tmp/pyr/' + v['file'], encoding='utf-8').read()
    x = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S)
    lis = re.findall(r'<li[^>]*>(.*?)</li>', x, re.S)
    lis = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip() for s in lis]
    keep = []
    for s in lis:
        if s and len(s) <= 48 and s not in keep:
            keep.append(s)
    print('### ' + t['href'])
    print('   ' + ' | '.join(keep[:12]))
