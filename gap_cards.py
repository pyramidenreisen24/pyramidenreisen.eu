import re, json, os

cat = json.load(open('/tmp/pyr/cat_de.json'))
have = {t['href'] for t in cat['tours']}
hubs = ['touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'wuestensafaris-hurghada.html',
        'kultur-geschichte-hurghada.html', 'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html']
for h in hubs:
    t = open('/tmp/pyr/' + h, encoding='utf-8').read()
    hrefs = re.findall(r'<a class="tcard" href="([^"]+)"', t)
    miss = [x for x in hrefs if x not in have]
    print('%-40s cards=%2d  missing=%s' % (h, len(hrefs), miss))
print()
for d in ['buggytour', 'tagesausflug-nach-luxor', 'luxor-ausflug']:
    p = '/tmp/pyr/' + d
    print(d, os.path.isdir(p), os.listdir(p)[:6] if os.path.isdir(p) else '')
