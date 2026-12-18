#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build Marsa Alam multi-day product pages from the verified template page.
Usage: python3 build_ma15.py data.json
Each entry in the JSON list is one page. Facts, prices and inclusions come from
the partner's own product page (recorded in /tmp/ma_src); wording is ours.
"""
import json, re, sys, html, urllib.parse

ROOT = '.'
SKEL = 'drei-tage-luxor-assuan-abu-simbel-marsa-alam.html'
BASE = 'https://pyramidenreisen.eu/'

def esc(t):
    return html.escape(t, quote=False)

def build(d, skel):
    slug = d['slug']
    url = BASE + slug
    title = d['title_tag']
    desc = d['meta']
    ogimg = BASE + d['og'][0].lstrip('/')
    ogalt = d['og'][1]

    s = skel
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(title), s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content=".*?">',
               '<meta name="description" content="%s">' % html.escape(desc, quote=True), s, count=1, flags=re.S)
    s = re.sub(r'(<link rel="alternate" hreflang="de" href=")[^"]*(">)', r'\g<1>%s\g<2>' % url, s, count=1)
    s = re.sub(r'(<link rel="alternate" hreflang="x-default" href=")[^"]*(">)', r'\g<1>%s\g<2>' % url, s, count=1)
    s = re.sub(r'(<link rel="canonical" href=")[^"]*(">)', r'\g<1>%s\g<2>' % url, s, count=1)
    s = re.sub(r'<meta property="og:title" content=".*?">',
               '<meta property="og:title" content="%s">' % html.escape(title, quote=True), s, count=1, flags=re.S)
    s = re.sub(r'<meta property="og:description" content=".*?">',
               '<meta property="og:description" content="%s">' % html.escape(desc, quote=True), s, count=1, flags=re.S)
    s = re.sub(r'<meta property="og:image" content=".*?">',
               '<meta property="og:image" content="%s">' % ogimg, s, count=1, flags=re.S)
    s = re.sub(r'<meta property="og:image:alt" content=".*?">',
               '<meta property="og:image:alt" content="%s">' % html.escape(ogalt, quote=True), s, count=1, flags=re.S)
    s = re.sub(r'<meta property="og:url" content=".*?">',
               '<meta property="og:url" content="%s">' % url, s, count=1, flags=re.S)

    trip = {
        "@context": "https://schema.org",
        "@type": "TouristTrip",
        "@id": url + "#trip",
        "name": d['schema_name'],
        "description": desc,
        "url": url,
        "image": [ogimg],
        "inLanguage": "de",
        "touristType": "Urlauber in Marsa Alam",
        "provider": {"@type": "Organization", "name": "Pyramiden Reisen24", "url": BASE},
        "offers": {"@type": "Offer", "price": str(d['price']), "priceCurrency": "EUR",
                   "availability": "https://schema.org/InStock", "url": url},
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": url + "#faq",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d['faq']],
    }
    blocks = [json.dumps(trip, ensure_ascii=False, indent=1), json.dumps(faq, ensure_ascii=False, indent=1)]
    parts = re.split(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, flags=re.S)
    idx = 0
    out = []
    for p in parts:
        if p == '<script type="application/ld+json">':
            out.append(p); continue
        out.append(p)
    # simpler: replace script bodies in order
    it = iter(blocks)
    s = re.sub(r'(<script type="application/ld\+json">).*?(</script>)',
               lambda m: m.group(1) + next(it) + m.group(2), s, count=2, flags=re.S)

    wa = 'https://wa.me/201026134719?text=' + urllib.parse.quote(
        'Hallo, ich interessiere mich für "%s".' % re.sub(r'\s+', ' ', d['wa']), safe='')

    facts = ''.join('<div class="fact"><b>%s</b>%s</div>' % (esc(a), esc(b)) for a, b in d['facts'])
    overview = ''.join('<li><b>%s:</b> %s</li>' % (esc(a), esc(b)) for a, b in d['overview'])
    days = ''.join('<div class="card">\n<h2>%s</h2>\n%s\n</div>\n\n' % (
        esc(h), '\n'.join('<p>%s</p>' % esc(p) for p in paras)) for h, paras in d['days'])
    inc = ''.join('<li>%s</li>' % esc(x) for x in d['included'])
    exc = ''.join('<li>%s</li>' % esc(x) for x in d['excluded'])
    bring = ''.join('<li>%s</li>' % esc(x) for x in d['bring'])
    faqs = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in d['faq'])
    xs = ''.join('<a class="xsell-card" href="%s"><div class="xsell-b"><h3>%s</h3><p class="xsell-price">%s</p></div></a>'
                 % (h, esc(t), esc(p)) for h, t, p in d['xsell'])

    if d.get('gallery'):
        figs = ''.join(
            '<figure><picture><source srcset="%s.webp" type="image/webp"><img src="%s.jpg" width="1200" height="800" loading="lazy" decoding="async" alt="%s"></picture><figcaption>%s</figcaption></figure>'
            % (p, p, esc(a), esc(c)) for p, a, c in d['gallery'])
        galnote = '<p class="price-note">%s</p>' % esc(d['gallery_note']) if d.get('gallery_note') else ''
        gallery = '<div class="card">\n<h2>Bilder</h2>\n<div class="gallery">\n%s\n</div>\n%s\n</div>\n\n' % (figs, galnote)
    else:
        gallery = '<div class="card">\n<h2>Bilder</h2>\n<p class="price-note">%s</p>\n</div>\n\n' % esc(d['gallery_note'])

    why = '\n'.join('<p>%s</p>' % esc(p) for p in d['why'])
    extra = ''
    if d.get('notes'):
        extra = '<div class="card">\n<h2>%s</h2>\n%s\n</div>\n\n' % (
            esc(d['notes'][0]), '\n'.join('<p>%s</p>' % esc(p) for p in d['notes'][1]))
    if d.get('options'):
        extra += '<div class="card">\n<h2>%s</h2>\n<ul class="clean">%s</ul>\n</div>\n\n' % (
            esc(d['options'][0]), ''.join('<li>%s</li>' % esc(x) for x in d['options'][1]))

    content = '''<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Startseite</a></li><li><a href="/marsa-alam-ausfluege.html">Marsa Alam</a></li><li aria-current="page">%s</li></ol></nav>
<h1>%s</h1>

<div class="card hero">
<div class="facts">%s</div>
<p class="price-note"><b>Wer führt die Reise durch:</b> unser Partner in Marsa Alam. %s laufen über ihn. Wir nehmen deine Anfrage auf, stimmen den Ablauf mit dir ab und bleiben dein Ansprechpartner vor und während der Reise.</p>
<div class="cta-box"><a class="cta-wa" href="%s" target="_blank" rel="noopener noreferrer">Jetzt per WhatsApp anfragen</a></div>
</div>

<div class="card">
<h2>Der Ablauf auf einen Blick</h2>
<ul class="clean">%s</ul>
</div>

%s<div class="card">
<h2>Warum diese Reise</h2>
%s
</div>

%s<div class="card">
<h2>Im Preis enthalten</h2>
<ul class="clean">%s</ul>
<h2>Nicht im Preis enthalten</h2>
<ul class="clean">%s</ul>
</div>

<div class="card">
<h2>Preis</h2>
<div class="price-box">Preis ab <span>%s €</span> pro Person</div>
<p style="margin-top:16px;">%s</p>
<p>Für die Anfrage genügen Termin, Personenzahl und Hotel. Erreichbar sind wir täglich von 6 bis 22 Uhr per WhatsApp.</p>
<div class="cta-box"><a class="cta-wa" href="%s" target="_blank" rel="noopener noreferrer">Termin anfragen</a></div>
</div>

%s<div class="card">
<h2>Mitbringen</h2>
<ul class="clean">%s</ul>
</div>

<div class="card faq">
<h2>Häufige Fragen</h2>
%s
</div>

<div class="card">
<h2>Das passt auch dazu</h2>
<div class="xsell-grid">%s</div>
</div>

''' % (esc(d['bc']), esc(d['h1']), facts, d.get('who_note', 'Fahrzeug, Hotel, der Reiseleiter und alle Transfers'), wa, overview, days, why, extra, inc, exc,
       d['price'], d.get('price_note', 'Der genaue Preis hängt von der Personenzahl ab; du bekommst ihn mit der Bestätigung. Bezahlt wird vor Ort, eine Vorauszahlung ist nicht nötig.'), wa, gallery, bring, faqs, xs)

    pre = s[:s.index('<div class="container">') + len('<div class="container">')]
    post = s[s.index('<footer'):]
    page = pre + '\n' + content + '\n</div>\n\n' + post
    return page

def main():
    data = json.load(open(sys.argv[1], encoding='utf-8'))
    skel = open(SKEL, encoding='utf-8').read()
    for d in data:
        p = d['slug']
        open(p, 'w', encoding='utf-8').write(build(d, skel))
        print('wrote', p, len(open(p, encoding='utf-8').read()))

if __name__ == '__main__':
    main()
