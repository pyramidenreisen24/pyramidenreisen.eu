#!/usr/bin/env python3
"""Build the "Waehlen Sie Ihr Erlebnis" / "Choose your experience" cross-sell strip.

The strip is one marked block per tour page. It is generated from the two
catalogue files next to this script, never typed by hand:

    <!-- xsell:start -->
    ... generated block ...
    <!-- xsell:end -->

Anything between those two markers is replaced on the next run, so a page
rewrite can carry the block through untouched, and this script can restore it
afterwards without redoing any research.

Usage (from the repository root):

    python3 _internal/xsell/build.py            # rebuild every strip page
    python3 _internal/xsell/build.py --check    # report what would change, write nothing
    python3 _internal/xsell/build.py --page orange-bay-hurghada.html
    python3 _internal/xsell/build.py --hubs     # re-apply the hub card badges and bullets

Rules the catalogue obeys, and this script assumes:
  * a card's price string appears word for word on the page it links to;
  * a card's two bullets appear word for word on the page it links to;
  * a tour with no price of its own ("strip": false) never becomes a card.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))

START = '<!-- xsell:start -->'
END = '<!-- xsell:end -->'

LANG = {
    'de': {
        'catalogue': 'cat_de.json',
        'heading': 'W\u00e4hlen Sie Ihr Erlebnis',
        'sub': 'Andere Touren zum selben Ziel oder f\u00fcr denselben Tag. '
               'Jeder Preis ist der Preis der jeweiligen Tour.',
        'badge_key': 'badge',
    },
    'en': {
        'catalogue': 'cat_en.json',
        'heading': 'Choose your experience',
        'sub': 'Other tours to the same place or for the same day. '
               'Each price is the price of that tour.',
        'badge_key': 'badge',
    },
}

CSS = """<style>
.xsell{padding:34px 0;border-top:1px solid #e3ecf5}
.card.hero + .xsell,.xsell:first-child{border-top:0;padding-top:30px}
.xsell h2{font-size:1.4rem;line-height:1.3;color:#023e8a;margin:0 0 6px;letter-spacing:-.01em}
.xsell-sub{font-size:.95rem;line-height:1.6;color:#33566f;margin:0 0 16px;max-width:68ch}
.xsell-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px}
.xsell-card{display:flex;flex-direction:column;border:1px solid #e3ecf5;border-radius:14px;overflow:hidden;background:#fff;text-decoration:none;color:#12324f;transition:box-shadow .15s}
.xsell-card:hover{box-shadow:0 6px 18px rgba(20,60,100,.12)}
.xsell-card picture{display:block}
.xsell-card img{width:100%;height:110px;object-fit:cover;display:block}
.xsell-b{padding:10px 12px 12px;flex:1 1 auto;display:flex;flex-direction:column;gap:5px}
.xsell-b h3{font-size:.88rem;line-height:1.3;margin:0;font-weight:600;color:#12324f}
.xsell-price{margin:0;color:#0a7f5a;font-weight:700;font-size:.88rem}
@media(max-width:600px){.xsell{padding:26px 0}.xsell h2{font-size:1.2rem}.xsell-grid{grid-template-columns:repeat(2,1fr);gap:10px}.xsell-card img{height:82px}.xsell-b{padding:8px 9px 10px}.xsell-b h3{font-size:.8rem}.xsell-price{font-size:.82rem}}
</style>
"""

CARD_CSS = """.tcard-badge{display:inline-block;background:#e8f4fb;color:#023e8a;border-radius:999px;padding:2px 9px;font-size:11px;font-weight:700;letter-spacing:.02em;margin:0 0 7px}
.tcard-hl{list-style:none;margin:7px 0 0;padding:0}
.tcard-hl li{position:relative;padding-left:14px;font-size:.82rem;color:#33566f;line-height:1.35;margin:3px 0}
.tcard-hl li::before{content:"";position:absolute;left:0;top:.52em;width:5px;height:5px;border-radius:50%;background:#0b6aa2}
.tcard-plain .tcard-b{display:flex;flex-direction:column;justify-content:center}
"""

HUBS = [
    'touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'wuestensafaris-hurghada.html',
    'kultur-geschichte-hurghada.html', 'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html',
    'en/tours-hurghada.html', 'en/boat-trips-hurghada.html', 'en/desert-safaris-hurghada.html',
    'en/culture-history-hurghada.html', 'en/diving-padi-hurghada.html', 'en/nile-cruises-hurghada.html',
]


def load(lang):
    path = os.path.join(HERE, LANG[lang]['catalogue'])
    with open(path, encoding='utf-8') as fh:
        tours = json.load(fh)['tours']
    for t in tours:
        t.setdefault('strip', True)
        t.setdefault('place', t['cat'])
    return tours


def path_for(href):
    rel = href.lstrip('/')
    if rel.endswith('/'):
        rel += 'index.html'
    return os.path.join(ROOT, rel)


def is_stub(text):
    return len(text) < 4000 and 'http-equiv="refresh"' in text


def pictures(tours):
    """Card photo: the tour's own hub card picture, else the first picture on its page."""
    pics = {}
    for hub in HUBS:
        p = os.path.join(ROOT, hub)
        if not os.path.exists(p):
            continue
        h = open(p, encoding='utf-8').read()
        for m in re.finditer(r'<a class="tcard[^"]*" href="([^"]+)">\s*(<picture>.*?</picture>)', h, re.S):
            pics.setdefault(m.group(1), re.sub(r'\s+', ' ', m.group(2)).strip())
    for t in tours:
        if t['href'] in pics:
            continue
        p = path_for(t['href'])
        if not os.path.exists(p):
            continue
        h = open(p, encoding='utf-8').read()
        h1 = h.find('<h1')
        for cand in re.finditer(r'<picture>(.*?)</picture>', h[h1:] if h1 > 0 else h, re.S):
            inner = cand.group(1)
            if 'tuennes-reisen' in inner:
                continue
            src = re.search(r'<img[^>]*src="([^"]+)"', inner)
            alt = re.search(r'<img[^>]*alt="([^"]*)"', inner)
            ss = re.search(r'srcset="([^"]+)"', inner)
            if not src:
                continue
            out = '<picture>'
            if ss:
                out += '<source srcset="%s" type="image/webp">' % ss.group(1)
            out += ('<img src="%s" alt="%s" loading="lazy" width="400" height="200" '
                    'decoding="async"></picture>') % (src.group(1), alt.group(1) if alt else '')
            pics[t['href']] = out
            break
    return pics


def price_key(t):
    m = re.search(r'([\d.]+)\s*\u20ac', t['price'])
    return float(m.group(1).replace('.', '')) if m else 0.0


def choose(page, pool, n=6):
    me = next((t for t in pool if t['href'] == page), None)
    others = [t for t in pool if t['href'] != page and t.get('strip', True)]
    if me is None:
        return sorted(others, key=price_key)[:n]
    same_place = [t for t in others if t['place'] == me['place']]
    same_cat = [t for t in others if t['cat'] == me['cat'] and t['place'] != me['place']]
    rest = [t for t in others if t['cat'] != me['cat']]
    return (sorted(same_place, key=price_key) + sorted(same_cat, key=price_key)
            + sorted(rest, key=price_key))[:n]



# Cards that must appear on specific pages even though the catalogue keeps them out of
# the automatic selection ("strip": false). Agreed page by page, never site-wide.
PROMOTE = {
    '/amwaj-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/eden-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/glasbodenboot-hurghada.html': ['/orange-bay-hurghada.html'],
    '/hula-hula-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/magawish-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/ozirea-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/paradise-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/submarine-magawish-hurghada.html': ['/orange-bay-hurghada.html'],
    '/utopia-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/waves-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/white-island-hurghada.html': ['/orange-bay-hurghada.html'],
    '/delfin-tour.html': ['/orange-bay-hurghada.html'],
    '/giftun-speedboot.html': ['/orange-bay-hurghada.html'],
    '/delfin-speedboot-hurghada.html': ['/orange-bay-hurghada.html'],
    '/en/amwaj-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/eden-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/glasbodenboot-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/hula-hula-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/magawish-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/ozirea-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/paradise-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/submarine-magawish-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/utopia-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/waves-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/white-island-hurghada.html': ['/en/orange-bay-hurghada.html'],
    '/en/dolphin-tour-hurghada.html': ['/en/orange-bay-hurghada.html'],
}

def block(page, lang, pool, pics):
    cards = []
    picked = choose(page, pool)
    forced = [t for t in pool if t['href'] in PROMOTE.get(page, [])]
    if forced:
        seen = {t['href'] for t in forced}
        picked = forced + [t for t in picked if t['href'] not in seen]
    for t in picked[:6]:
        if t['href'] not in pics:
            continue
        cards.append('<a class="xsell-card" href="%s">%s<div class="xsell-b"><h3>%s</h3>'
                     '<p class="xsell-price">%s</p></div></a>'
                     % (t['href'], pics[t['href']], t['title'], t['price']))
    body = (CSS + '<div class="xsell">\n<h2>%s</h2>\n<p class="xsell-sub">%s</p>\n'
            '<div class="xsell-grid">\n%s\n</div>\n</div>' % (LANG[lang]['heading'], LANG[lang]['sub'],
                                                              '\n'.join(cards)))
    return START + '\n' + body + '\n' + END


def marked_span(text):
    i = text.find(START)
    if i < 0:
        return None
    j = text.find(END, i)
    if j < 0:
        return None
    return i, j + len(END)


def legacy_span(text):
    """An unmarked strip block left by an earlier build: its <style> through the .xsell div."""
    i = text.find('<style>\n.xsell')
    if i < 0:
        return None
    d = text.find('<div class="xsell">', i)
    if d < 0:
        return None
    depth = 0
    for m in re.finditer(r'<div\b|</div>', text[d:]):
        depth += 1 if m.group(0) != '</div>' else -1
        if depth == 0:
            return i, d + m.end()
    return None


def hero_end(text):
    i = text.find('<div class="card hero')
    if i < 0:
        return None
    depth = 0
    for m in re.finditer(r'<div\b|</div>', text[i:]):
        depth += 1 if m.group(0) != '</div>' else -1
        if depth == 0:
            return i + m.end()
    return None


def insert_point(text):
    e = hero_end(text)
    if e is not None:
        pos = e
        for _ in range(3):
            rest = text[pos:]
            if re.match(r'\s*<main>', rest):
                return pos
            m = re.match(r'\s*(<div class="card">(?:.|\n)*?</div>\s*</div>)', rest)
            if m and 'class="facts"' in m.group(1) and len(m.group(1)) < 800:
                pos += m.end()
                continue
            m = re.match(r'\s*<div class="card">\s*<p>(?:.|\n)*?</p>', rest)
            if m and len(m.group(0)) < 600 and '<h2' not in m.group(0):
                return pos + m.start()
            return pos
        return pos
    h1 = text.find('</h1>')
    m = re.search(r'<div class="card', text[h1:])
    if m:
        return h1 + m.start()
    m = re.search(r'</picture>', text[h1:])
    if m:
        return h1 + m.end()
    return h1 + 5


def build_strips(langs, only=None, check=False):
    changed = []
    for lang in langs:
        pool = load(lang)
        pics = pictures(pool)
        for t in pool:
            page = t['href']
            if only and page.lstrip('/') not in only:
                continue
            path = path_for(page)
            if not os.path.exists(path):
                print('skip (missing)', page)
                continue
            text = open(path, encoding='utf-8').read()
            if is_stub(text):
                print('skip (redirect stub)', page)
                continue
            new = block(page, lang, pool, pics)
            span = marked_span(text)
            if span:
                out = text[:span[0]] + new + text[span[1]:]
            else:
                span = legacy_span(text)
                if span:
                    out = text[:span[0]] + new + text[span[1]:]
                else:
                    pos = insert_point(text)
                    out = text[:pos] + '\n' + new + '\n' + text[pos:]
            if out != text:
                changed.append(page)
                if not check:
                    open(path, 'w', encoding='utf-8').write(out)
    print(('would change: ' if check else 'changed: ') + str(len(changed)))
    for c in changed:
        print('  ', c)
    return changed


def build_hubs(langs, check=False):
    for lang in langs:
        pool = {t['href']: t for t in load(lang)}
        for hub in HUBS:
            p = os.path.join(ROOT, hub)
            if not os.path.exists(p):
                continue
            text = open(p, encoding='utf-8').read()
            if '.tcard-badge' in text:
                continue
            count = [0]

            def repl(m):
                href, body = m.group(1), m.group(2)
                t = pool.get(href)
                if not t or 'class="tcard-badge"' in body:
                    return m.group(0)
                hl = ''.join('<li>%s</li>' % h for h in t.get('hl', []))
                body = re.sub(r'(<div class="tcard-b">)(\s*)<h3>',
                              lambda mm: '%s%s<span class="tcard-badge">%s</span><h3>'
                              % (mm.group(1), mm.group(2), t[LANG[lang]['badge_key']]), body, count=1)
                body = re.sub(r'(</p>)', r'\1<ul class="tcard-hl">' + hl + '</ul>', body, count=1)
                count[0] += 1
                return '<a class="tcard" href="%s">%s</a>' % (href, body)

            out = re.sub(r'<a class="tcard" href="([^"]+)">((?:(?!</a>).)*?)</a>', repl, text, flags=re.S)
            m = re.search(r'(\.tcard-b p\{[^}]*\})', out)
            if m:
                out = out[:m.end()] + '\n' + CARD_CSS + out[m.end():]
            print(hub, 'cards updated:', count[0])
            if not check:
                open(p, 'w', encoding='utf-8').write(out)


def main(argv):
    check = '--check' in argv
    only = None
    if '--page' in argv:
        only = {argv[argv.index('--page') + 1].lstrip('/')}
    langs = [l for l in ('de', 'en') if l in argv] or ['de', 'en']
    if '--hubs' in argv:
        build_hubs(langs, check=check)
        return 0
    build_strips(langs, only=only, check=check)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
