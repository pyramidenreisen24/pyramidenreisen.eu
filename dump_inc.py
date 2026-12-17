import re, json

d = json.load(open('/tmp/tourpages.json'))
priced = ['/2-stunden-quadtour.html', '/abu-dabbab-marsa-alam.html', '/amwaj-island-hurghada.html',
          '/ballonfahrt-luxor.html', '/delfin-tour.html', '/dendera-tempel-hurghada.html',
          '/eden-island-hurghada.html', '/fishing-hurghada.html', '/geisterstadt-umm-al-huwaytat.html',
          '/glasbodenboot-hurghada.html', '/hula-hula-island-hurghada.html',
          '/kairo-alexandria-zwei-tage.html', '/kairo-ausflug-pyramiden-grand-museum.html',
          '/kairo-kloester-zwei-tage.html', '/kairo-zwei-tage.html', '/katamaran-el-gouna.html',
          '/kloester-antonius-paulus-hurghada.html', '/luxor-ausflug-tal-der-koenige-karnak.html',
          '/luxor-zwei-tage.html', '/magawish-island-hurghada.html',
          '/mahmya-insel-hurghada-private-speedboot.html', '/mahmya-privates-speedboot.html',
          '/orange-bay-hurghada.html', '/ozirea-island-hurghada.html', '/paradise-island-hurghada.html',
          '/private-boot-hurghada.html', '/quad-ausflug-hurghada24.html',
          '/quad-ausflug-makadi-bay-vormittag-wueste.html', '/quad-ausflug.html',
          '/sakkara-memphis-dahshur.html', '/sakkara-serapeum.html', '/schnuppertauchen-hurghada.html',
          '/submarine-magawish-hurghada.html', '/utopia-island-hurghada.html', '/waves-island-hurghada.html']
for u in priced:
    t = open(d[u]['file'], encoding='utf-8').read()
    x = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    lis = re.findall(r'<li[^>]*>(.*?)</li>', x, re.S)
    lis = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip() for s in lis]
    seen = []
    for s in lis:
        if s and len(s) < 150 and s not in seen:
            seen.append(s)
    print('### ' + u)
    print(' | '.join(seen[:8]))
