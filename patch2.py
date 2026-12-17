import re, os, json

ROOT = '/tmp/pyr'

strip_files = []
for line in open('/tmp/pages.txt'):
    p = line.strip()
    if p:
        strip_files.append(p)
for line in open('/tmp/en_pages.txt'):
    p = line.strip()
    if p:
        strip_files.append(p)
strip_files.append('quad-ausflug-hurghada24.html')

DE_OLD = 'Jeder Preis ist der Preis der jeweiligen Tour; die Zahl nennt alle Touren dieser Kategorie.'
DE_NEW = 'Jeder Preis ist der Preis der jeweiligen Tour.'
EN_OLD = 'Each price is the price of that tour; the number counts all the tours in that category.'
EN_NEW = 'Each price is the price of that tour.'

changed = 0
problems = []
for p in strip_files:
    path = os.path.join(ROOT, p)
    if not os.path.exists(path):
        problems.append('missing ' + p)
        continue
    t = open(path, encoding='utf-8').read()
    if 'class="xsell"' not in t:
        continue
    orig = t
    t = re.sub(r'<p class="xsell-count">[^<]*</p>', '', t)
    t = re.sub(r'\.xsell-count\{[^}]*\}\n', '', t)
    t = t.replace(DE_OLD, DE_NEW).replace(EN_OLD, EN_NEW)
    if t != orig:
        open(path, 'w', encoding='utf-8').write(t)
        changed += 1
print('strip pages patched:', changed)

HUBS = ['touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'wuestensafaris-hurghada.html',
        'kultur-geschichte-hurghada.html', 'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html',
        'en/tours-hurghada.html', 'en/boat-trips-hurghada.html', 'en/desert-safaris-hurghada.html',
        'en/culture-history-hurghada.html', 'en/diving-padi-hurghada.html', 'en/nile-cruises-hurghada.html']
PLAIN_CSS = '.tcard-plain .tcard-b{display:flex;flex-direction:column;justify-content:center}\n'
for hub in HUBS:
    path = os.path.join(ROOT, hub)
    t = open(path, encoding='utf-8').read()
    n = [0]

    def repl(m):
        cls, href, body = m.group(1), m.group(2), m.group(3)
        if '<picture' in body or 'tcard-plain' in cls:
            return m.group(0)
        n[0] += 1
        return '<a class="%s tcard-plain" href="%s">%s</a>' % (cls, href, body)
    t2 = re.sub(r'<a class="(tcard[^"]*)" href="([^"]+)">((?:(?!</a>).)*?)</a>', repl, t, flags=re.S)
    if PLAIN_CSS not in t2:
        t2 = t2.replace('.tcard-hl li::before{', PLAIN_CSS + '.tcard-hl li::before{', 1)
    if t2 != t:
        open(path, 'w', encoding='utf-8').write(t2)
    print(hub, 'plain cards marked:', n[0])
print('problems:', problems)
