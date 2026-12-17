import re, json, os

d = json.load(open('/tmp/tourpages.json'))

# EN hub files
hubs = [f for f in os.listdir('/tmp/pyr/en') if f.endswith('.html')]
print('EN top-level html:', len(hubs))
print([h for h in hubs if 'tour' in h or 'trip' in h or 'safari' in h or 'culture' in h or 'div' in h or 'cruise' in h])

# EN pages present as files
enfiles = set()
for root, dirs, files in os.walk('/tmp/pyr/en'):
    for f in files:
        if f.endswith('.html'):
            enfiles.add(os.path.relpath(os.path.join(root, f), '/tmp/pyr/en'))
print('EN html files:', len(enfiles))

missing = []
for u, v in d.items():
    if not v['en']:
        continue
    p = v['en'].replace('https://pyramidenreisen.eu/en/', '')
    ok = p in enfiles or (p.endswith('/') and p + 'index.html' in enfiles)
    if not ok:
        missing.append((u, p))
print('hreflang en targets missing as files:', missing)
