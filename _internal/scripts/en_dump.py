import re, os, json

ROOT = '/tmp/pyr/en'
hubs = ['tours-hurghada.html', 'boat-trips-hurghada.html', 'desert-safaris-hurghada.html',
        'culture-history-hurghada.html', 'diving-padi-hurghada.html', 'nile-cruises-hurghada.html']
cards = {}
for h in hubs:
    p = os.path.join(ROOT, h)
    if not os.path.exists(p):
        print('MISSING HUB', h)
        continue
    t = open(p, encoding='utf-8').read()
    found = re.findall(r'<a class="tcard" href="([^"]+)">(.*?)</a>', t, re.S)
    print(h, 'cards', len(found), 'tgrid', t.count('class="tgrid"'), 'more-tours', t.count('more-tours'))
    for href, body in found:
        ttl = re.search(r'<h3>(.*?)</h3>', body, re.S)
        pr = re.search(r'<p>(.*?)</p>', body, re.S)
        pic = re.search(r'<picture>.*?</picture>', body, re.S)
        cards.setdefault(href, dict(href=href, title=re.sub('<[^>]+>', '', ttl.group(1)).strip() if ttl else '',
                                    price=re.sub('<[^>]+>', '', pr.group(1)).strip() if pr else '',
                                    pic=pic.group(0) if pic else '', hubs=[]))
        cards[href]['hubs'].append(h)
print('unique EN card hrefs:', len(cards))
json.dump(cards, open('/tmp/en_cards.json', 'w'), ensure_ascii=False, indent=1)
for href, c in sorted(cards.items()):
    print('%-52s %-46s %s' % (href, c['price'][:44], c['title'][:60]))
