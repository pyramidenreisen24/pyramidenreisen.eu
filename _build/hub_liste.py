#!/usr/bin/env python3
"""Traegt in eine Kategorieseite die Liste aller Touren ein, die es in dieser
Sprache gibt. Quelle ist die deutsche Kategorieseite: jede dort verlinkte Tour
wird ueber ihren hreflang-Alternate der Zielsprache zugeordnet. Titel und Preis
kommen aus der Zielseite selbst, damit nichts erfunden oder uebersetzt geraten wird.
Aufruf: python3 _build/hub_liste.py <de-hub> <lang-hub> <lang> <h2> <lead>"""
import re, sys, os
de_hub, lang_hub, lang, h2, lead = sys.argv[1:6]
de = open(de_hub, encoding='utf-8').read()
out = open(lang_hub, encoding='utf-8').read()
out_ohne = re.sub(r'<div class="card" id="kategoriturer">.*?</div>\n', '', out, flags=re.S)
hrefs = []
for m in re.finditer(r'<a class="(?:tcard|tour-card)[^"]*" href="([^"]+)"', de):
    h = m.group(1)
    if h not in hrefs:
        hrefs.append(h)
rows = []
for h in hrefs:
    p = h.lstrip('/')
    if not p.endswith('.html') or not os.path.exists(p):
        continue
    t = open(p, encoding='utf-8').read()
    alt = re.search(r'<link rel="alternate" hreflang="%s" href="https://pyramidenreisen\.eu/([^"]+)">' % lang, t)
    if not alt:
        continue
    lp = alt.group(1)
    if not os.path.exists(lp):
        continue
    if ('href="/%s"' % lp) in out_ohne:
        continue
    lt = open(lp, encoding='utf-8').read()
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', lt, re.S)
    if not h1:
        continue
    title = re.sub(r'<[^>]+>', '', h1.group(1)).strip()
    pr = re.search(r'<p class="br-preis"><span class="br-ab">([^<]*)</span><strong>([^<]*)</strong>(?:<span class="br-einheit">([^<]*)</span>)?', lt)
    price = ('%s %s %s' % (pr.group(1), pr.group(2), pr.group(3) or '')).strip() if pr else ''
    rows.append((lp, title, price))
block = ['<div class="card" id="kategoriturer">', '<h2>%s</h2>' % h2, '<p>%s</p>' % lead,
         '<ul class="clean">']
for lp, title, price in rows:
    block.append('<li><a href="/%s">%s</a>%s</li>' % (lp, title, (' &ndash; ' + price) if price else ''))
block.append('</ul>')
block.append('</div>')
new = "\n".join(block)
if 'id="kategoriturer"' in out:
    out = re.sub(r'<div class="card" id="kategoriturer">.*?</div>\n', new + "\n", out, flags=re.S)
else:
    i = out.rfind('</main>')
    out = out[:i] + new + "\n" + out[i:]
open(lang_hub, 'w', encoding='utf-8').write(out)
print(f"{lang_hub}: {len(rows)} Touren eingetragen")
