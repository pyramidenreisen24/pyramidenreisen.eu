import re, subprocess

HUBS = ['touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'wuestensafaris-hurghada.html',
        'kultur-geschichte-hurghada.html', 'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html',
        'en/tours-hurghada.html', 'en/boat-trips-hurghada.html', 'en/desert-safaris-hurghada.html',
        'en/culture-history-hurghada.html', 'en/diving-padi-hurghada.html', 'en/nile-cruises-hurghada.html']
BASE = '9b01296'  # commit before the plain-card patch

CARD = re.compile(r'<a class="(tcard[^"]*)" href="([^"]+)">((?:(?!</a>).)*?)</a>', re.S)

for hub in HUBS:
    path = '/tmp/pyr/' + hub
    cur = open(path, encoding='utf-8').read()
    orig = subprocess.run(['git', '-C', '/tmp/pyr', 'show', '%s:%s' % (BASE, hub)],
                          capture_output=True, text=True).stdout
    orig_plain = set()
    for m in CARD.finditer(orig):
        if 'tcard-plain' in m.group(1):
            orig_plain.add((m.group(2), m.group(3)[:60]))
    out = []
    for m in CARD.finditer(cur):
        cls, href, body = m.group(1), m.group(2), m.group(3)
        has_img = '<img' in body
        was_plain = any(h == href and b[:60] == body[:60] for h, b in orig_plain)
        want_plain = (not has_img) or was_plain
        base_cls = ' '.join(c for c in cls.split() if c != 'tcard-plain')
        new_cls = base_cls + (' tcard-plain' if want_plain else '')
        changed = new_cls != cls
        if changed:
            out.append((href, cls, new_cls, 'img' if has_img else 'no-img', 'orig-plain' if was_plain else ''))
        cur = cur.replace('<a class="%s" href="%s">%s</a>' % (cls, href, body),
                          '<a class="%s" href="%s">%s</a>' % (new_cls, href, body), 1)
    if out:
        open(path, 'w', encoding='utf-8').write(cur)
    print('==', hub)
    for o in out:
        print('   ', o)
