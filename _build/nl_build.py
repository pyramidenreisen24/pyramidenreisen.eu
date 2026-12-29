#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build Polish tour pages from the Polish content files.

Chrome (head, nav, footer) comes from pl_chrome_probe.html, which is a German page with
its UI strings already translated to Polish. Body text comes from the content JSON.
Each German source page gets the reciprocal hreflang="nl" link; that is metadata only,
no German copy and no German price is touched.

Usage: python3 build_pl.py pl_content_1.json [pl_content_2.json ...]
"""
import json, re, sys, urllib.parse

CHROME = 'nl/index.html'
BASE = 'https://pyramidenreisen.eu/nl/'
WA_PHONE = '201281758065'


def build(pg):
    chrome = open(CHROME, encoding='utf-8').read()
    slug = pg['slug']
    url = BASE + slug
    de_url = 'https://pyramidenreisen.eu/' + pg['de']

    s = chrome
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % pg['title'], s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % pg['desc'], s, count=1)
    for prop in ('og:title', 'twitter:title'):
        s = re.sub(r'<meta (?:property|name)="%s" content="[^"]*">' % prop,
                   lambda m: m.group(0).split('content=')[0] + 'content="%s">' % pg['title'], s, count=1)
    for prop in ('og:description', 'twitter:description'):
        s = re.sub(r'<meta (?:property|name)="%s" content="[^"]*">' % prop,
                   lambda m: m.group(0).split('content=')[0] + 'content="%s">' % pg['desc'], s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, s, count=1)
    # hreflang: this Polish page points at its German source; the German page gets the pl link separately
    s = re.sub(r'<link rel="alternate" hreflang="[a-z-]+" href="[^"]*">\s*', '', s)
    hl = ('<link rel="alternate" hreflang="nl" href="%s">\n'
          '<link rel="alternate" hreflang="de" href="%s">\n'
          '<link rel="alternate" hreflang="x-default" href="%s">\n') % (url, de_url, de_url)
    s = s.replace('<link rel="canonical"', hl + '<link rel="canonical"', 1)

    price = pg['price']
    trip = {"@context": "https://schema.org", "@graph": [
        {"@type": "TouristTrip", "@id": url + "#trip", "name": pg['title'], "description": pg['desc'],
         "url": url, "inLanguage": "nl", "touristType": "Toeristen in Hurghada",
         "provider": {"@type": "Organization", "name": "Pyramiden Reisen24", "url": "https://pyramidenreisen.eu/"},
         "offers": {"@type": "Offer", "price": str(price), "priceCurrency": "EUR",
                    "availability": "https://schema.org/InStock", "url": url}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": pg['crumb'], "item": url}]}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in pg['faq']]}
    blocks = [json.dumps(trip, ensure_ascii=False, indent=1), json.dumps(faq, ensure_ascii=False, indent=1)]
    it = iter(blocks)
    s = re.sub(r'(<script type="application/ld\+json">).*?(</script>)',
               lambda m: m.group(1) + next(it) + m.group(2), s, count=2, flags=re.S)

    wa = 'https://wa.me/%s?text=%s' % (WA_PHONE, urllib.parse.quote(
        'Hallo, ik ben geinteresseerd in %s (vanaf %d euro per persoon).' % (pg['h1'], price), safe=''))
    facts = ''.join('<div class="fact"><b>%s</b>%s</div>' % (a, b) for a, b in
                    [['vanaf %d euro' % price, 'per persoon']] + [list(x) for x in pg['facts']])
    about = '\n'.join('<p>%s</p>' % p for p in pg['about'])
    inc_items = ''.join('<li>%s</li>' % x for x in pg['includes'])
    inc_note = '<p>%s</p>' % pg['includes_note'] if pg.get('includes_note') else ''
    exc_items = ''.join('<li>%s</li>' % x for x in pg['excludes'])
    bring = ''.join('<li>%s</li>' % x for x in pg['bring'])
    faqs = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in pg['faq'])
    xs = ''.join('<a class="xsell-card" href="%s"><div class="xsell-b"><h3>%s</h3><p class="xsell-price">%s</p></div></a>'
                 % (h, t, p) for h, t, p in pg['xsell'])

    body = '''<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/nl/">Home</a></li><li aria-current="page">%s</li></ol></nav>
<h1>%s</h1>
<p class="tour-loc">%s</p>
<div class="price-hero">
<p class="price-hero-kicker">Prijs per persoon</p>
<div class="price-hero-row" style="grid-template-columns:1fr">
<div class="price-hero-cell"><span class="price-hero-amount">vanaf %d euro</span><span class="price-hero-unit">per persoon</span></div>
</div>
</div>
<div class="facts">%s</div>
<p class="price-note">%s<br><b>Gezin en groep:</b> speciale prijs, geef bij je aanvraag het aantal personen door.</p>
<div class="cta-box"><a class="cta-wa" href="%s" target="_blank" rel="noopener noreferrer">Vraag de excursie aan</a>
<p class="cta-note">Elke dag van 6:00 tot 22:00. De datum, het aantal personen en je hotel zijn genoeg.</p></div>

<div class="card">
<h2>Wat de excursie is</h2>
%s
</div>

<div class="card">
<h2>Inbegrepen</h2>
%s<ul>%s</ul>
<h2>Niet inbegrepen</h2>
<ul>%s</ul>
<p>Betalen ter plaatse, een aanbetaling is niet nodig.</p>
</div>

<div class="card">
<h2>Wat mee te nemen</h2>
<ul>%s</ul>
</div>

<div class="card faq">
<h2>Veelgestelde vragen</h2>
%s
</div>

<div class="card">
<h2>Past hier ook bij</h2>
<div class="xsell-grid">%s</div>
</div>
''' % (pg['crumb'], pg['h1'], pg['loc'], price, facts, pg['children_note'], wa, about,
       inc_note, inc_items, exc_items, bring, faqs, xs)

    head = s[:s.index('<div class="container">') + len('<div class="container">')]
    post = s[s.index('<footer'):]
    return head + '\n' + body + '\n</div>\n' + post


def add_pl_hreflang(de_file, slug):
    s = open(de_file, encoding='utf-8').read()
    line = '<link rel="alternate" hreflang="nl" href="%s">' % (BASE + slug)
    if line in s:
        return
    m = re.search(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', s)
    if m:
        s = s[:m.start()] + line + '\n' + s[m.start():]
    else:
        s = s.replace('</head>', line + '\n</head>', 1)
    open(de_file, 'w', encoding='utf-8').write(s)


def main():
    for path in sys.argv[1:]:
        for pg in json.load(open(path, encoding='utf-8')):
            if pg.get('price') is None:
                print('SKIP (no price yet):', pg['slug'])
                continue
            open('nl/' + pg['slug'], 'w', encoding='utf-8').write(build(pg))
            add_pl_hreflang(pg['de'], pg['slug'])
            print('wrote nl/%s and nl hreflang on %s' % (pg['slug'], pg['de']))


if __name__ == '__main__':
    main()
