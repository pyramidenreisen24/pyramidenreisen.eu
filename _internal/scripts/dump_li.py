import re, json

d = json.load(open('/tmp/tourpages.json'))
want = ['/pferde-reiten-hurghada.html', '/um-dalfa-jeep-safari.html', '/nilkreuzfahrt-3-naechte.html',
        '/nilkreuzfahrt-5-tage.html', '/mini-egypt-park-hurghada.html', '/hurghada-grand-aquarium.html',
        '/parasailing-hurghada.html', '/padi-open-water-hurghada.html', '/padi-advanced-hurghada.html',
        '/white-island-hurghada.html', '/glasbodenboot-hurghada.html', '/delfin-tour.html',
        '/el-gouna-stadtfuehrung.html', '/sharm-el-naga-hurghada.html']
for u in want:
    t = open(d[u]['file'], encoding='utf-8').read()
    x = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    lis = re.findall(r'<li[^>]*>(.*?)</li>', x, re.S)
    lis = [re.sub(r'<[^>]+>', '', s) for s in lis]
    lis = [re.sub(r'\s+', ' ', s).strip() for s in lis]
    lis = [s for s in lis if s and len(s) < 160]
    seen = []
    for s in lis:
        if s not in seen:
            seen.append(s)
    print('=' * 90)
    print(u)
    for s in seen[:14]:
        print('   -', s)
