import json
p = '/tmp/pyr/cat_en.json'
d = json.load(open(p))
for t in d['tours']:
    if t['href'] in ('/en/luxor-day-trip-hurghada.html', '/en/cairo-day-trip-hurghada.html'):
        t['strip'] = False
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print(sum(1 for t in d['tours'] if t.get('strip', True)), 'strip-eligible of', len(d['tours']))
