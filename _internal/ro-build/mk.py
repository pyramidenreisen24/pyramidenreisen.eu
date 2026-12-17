"""Build Romanian tour pages from structured page data.

Usage: python3 _internal/ro-build/mk.py _internal/ro-build/pages/<file>.py
Each page module defines PAGES = [ {...}, ... ] with the fields documented below.
Head pattern, nav, brandbar, CSS, footer and the WhatsApp button are copied from
ro/tur-atv-doua-ore-hurghada.html so every new page matches the existing ones.
"""
import re, sys, json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = open(os.path.join(ROOT, 'ro/tur-atv-doua-ore-hurghada.html'), encoding='utf-8').read()

# --- fixed pieces taken from the existing page -------------------------------
_i = BASE.index('<style>'); _j = BASE.index('</head>')
CSS = re.sub(r'<script type="application/ld\+json">.*?</script>', '', BASE[_i:_j], flags=re.S)
ORG = re.search(r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@graph".*?</script>', BASE, re.S).group(0)
FOOTER = re.search(r'<footer class="tr-footer">.*?</footer>', BASE, re.S).group(0)
WA_BUTTON = BASE[BASE.index('<a href="https://wa.me/'):BASE.index('</a>', BASE.index('</svg>\n\n</a>')) + 4]
BRANDBAR = re.search(r'<div class="tr-brandbar">.*?</div>', BASE, re.S).group(0)

NAV_ITEMS = [
    ('/ro/', 'Toate excursiile în română'),
    ('/bootstouren-inseln-hurghada.html', 'Excursii cu barca și insule'),
    ('/wuestensafaris-hurghada.html', 'Safari în deșert'),
    ('/kultur-geschichte-hurghada.html', 'Cultură și istorie'),
    ('/tauchen-padi-hurghada.html', 'Scufundări și PADI'),
    ('/nilkreuzfahrten-hurghada.html', 'Croaziere pe Nil'),
    ('/touren-hurghada.html', 'Toate excursiile'),
    ('/ro/eclipsa-solara-2027-luxor.html', 'Eclipsa 2027'),
]
NAV = ('<nav class="tr-nav"><input type="checkbox" id="tr-navtoggle" class="tr-navtoggle">'
       '<label for="tr-navtoggle" class="tr-navburger">Meniu</label><div class="tr-nav-in">'
       + ''.join(f'<a href="{h}">{t}</a>' for h, t in NAV_ITEMS) + '</div></nav>')


def wa_link(text):
    from urllib.parse import quote
    return 'https://wa.me/201026134719?text=' + quote(text, safe='')


def build(p):
    ro = 'https://pyramidenreisen.eu/ro/' + p['slug']
    de = 'https://pyramidenreisen.eu/' + p['de']
    alts = []
    if p.get('en'):
        alts.append(f'<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/{p["en"]}">')
    alts.append(f'<link rel="alternate" hreflang="ro" href="{ro}">')
    alts.append(f'<link rel="alternate" hreflang="de" href="{de}">')
    alts.append(f'<link rel="alternate" hreflang="x-default" href="{de}">')
    if p.get('en') is None:
        alts = [a for a in alts if 'hreflang="en"' not in a]

    graph = [json.loads(ORG[ORG.index('{'):ORG.rindex('</script>')])]
    # TouristTrip for tour pages with a price
    trip = None
    if p.get('trip'):
        trip = {
            "@type": "TouristTrip",
            "@id": ro + "#trip",
            "name": p['trip']['name'],
            "url": ro,
            "description": p['trip']['description'],
            "provider": {"@id": "https://pyramidenreisen.eu/#organization"},
        }
        if p['trip'].get('price'):
            trip["offers"] = {
                "@type": "Offer", "price": p['trip']['price'], "priceCurrency": "EUR",
                "availability": "https://schema.org/InStock", "url": ro,
            }
    crumb = {
        "@type": "BreadcrumbList", "@id": ro + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": href}
            for i, (name, href) in enumerate(p['breadcrumb'])
        ],
    }
    g = graph[0]
    g['@graph'] = [n for n in g['@graph'] if n.get('@type') in ('Organization', 'WebSite')]
    for n in g['@graph']:
        if n.get('@type') == 'WebSite':
            n['inLanguage'] = 'ro'
    if trip:
        g['@graph'].append(trip)
    g['@graph'].append(crumb)

    extra_css = ''
    if p.get('css_from'):
        src = open(os.path.join(ROOT, p['css_from']), encoding='utf-8').read()
        extra_css = '\n'.join(re.findall(r'<style>.*?</style>', src, re.S)) + '\n'
    if p.get('tgrid'):
        extra_css = ('<style>\n.tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin:20px 0;align-items:stretch}\n'
                     '.tcard{display:flex;flex-direction:column;height:100%;border:1px solid #e3ecf5;border-radius:14px;overflow:hidden;background:#fff;text-decoration:none;color:#12324f;transition:box-shadow .15s}\n'
                     '.tcard:hover{box-shadow:0 6px 18px rgba(20,60,100,.12)}\n'
                     '.tcard img{width:100%;height:150px;object-fit:cover;display:block}\n'
                     '.tcard-b{padding:12px 14px;flex:1 1 auto}\n'
                     '.tcard-b h3{font-size:1rem;margin:0 0 6px;line-height:1.3}\n'
                     '.tcard-b p{margin:0;color:#4a6b88;font-size:.9rem}\n'
                     '.more-tours{margin:6px 0 0;line-height:1.9;color:#33566f}\n'
                     '.more-tours a{color:#0b6aa2;text-decoration:none}\n'
                     '</style>\n')
    faq_ld = ''
    if p.get('faq'):
        faq_ld = ('<script type="application/ld+json">\n' + json.dumps({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']],
        }, ensure_ascii=False, indent=1) + '\n</script>\n')

    yt = ''
    if p.get('yt'):
        yt = ('<script type="application/ld+json">\n' + json.dumps({
            "@context": "https://schema.org", "@type": "VideoObject",
            "name": p['yt']['name'], "description": p['yt']['description'],
            "thumbnailUrl": f"https://pyramidenreisen.eu/images/video/{p['yt']['id']}.jpg",
            "uploadDate": p['yt']['upload'], "duration": p['yt'].get('duration', 'PT30S'),
            "contentUrl": f"https://www.youtube.com/watch?v={p['yt']['id']}",
            "embedUrl": f"https://www.youtube-nocookie.com/embed/{p['yt']['id']}",
            "publisher": {"@type": "Organization", "name": "Pyramiden Reisen24",
                          "url": "https://pyramidenreisen.eu/"},
        }, ensure_ascii=False) + '\n</script>\n')

    head = f'''<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<meta name="robots" content="index, follow">
{chr(10).join(alts)}
<link rel="canonical" href="{ro}">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pyramiden Reisen24">
<meta property="og:url" content="{ro}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:locale" content="ro_RO">
<script type="application/ld+json">
{json.dumps(g, ensure_ascii=False, indent=1)}
</script><link rel="stylesheet" href="/brand.css?v=20261216-min">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16.png">
<link rel="icon" type="image/png" sizes="48x48" href="/icons/favicon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/icons/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icons/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#023e8a">
{faq_ld}{extra_css}{CSS}{yt}</head>
<body>
'''

    crumbs = '<nav class="breadcrumbs" aria-label="Calea de navigare"><ol>' + ''.join(
        f'<li><a href="{h}">{n}</a></li>' if h else f'<li aria-current="page">{n}</li>'
        for n, h in p['breadcrumb']) + '</ol></nav>'

    hero = ''
    if p.get('hero') or p.get('facts'):
        pic = f'''<picture><source srcset="{p['hero']['webp']}" type="image/webp"><img src="{p['hero']['img']}" width="{p['hero'].get('w',1200)}" height="{p['hero'].get('h',735)}" loading="lazy" decoding="async" alt="{p['hero']['alt']}" style="width:100%;height:auto;aspect-ratio:{p['hero'].get('ar','3/2')};object-fit:cover;border-radius:12px;display:block"></picture>''' if p.get('hero') else ''
        hero = f'''<div class="card hero">
{pic}

{('<div class="facts">' + chr(10).join(f'<div class="fact"><b>{b}</b>{t}</div>' for b, t in p['facts']) + '</div>') if p.get('facts') else ''}

<div class="cta-box">
<a class="cta-wa" href="{wa_link(p['wa'])}" target="_blank" rel="noopener noreferrer">Solicitați acum pe WhatsApp</a>
</div>
'''
        if p.get('yt'):
            hero += f'''
<p><a class="yt-link" href="https://www.youtube.com/watch?v={p['yt']['id']}" target="_blank" rel="noopener">Vezi videoclipul: {p['yt']['link']}</a></p>
'''
        hero += '\n</div>\n'

    body = ''
    for sec in p['sections']:
        cls = 'card faq' if sec.get('faq') else 'card'
        body += f'<div class="{cls}">\n'
        if sec.get('h2'):
            body += f'<h2>{sec["h2"]}</h2>\n'
        if sec.get('html'):
            body += sec['html'].strip() + '\n'
        body += '</div>\n\n'

    foot = FOOTER.replace('href="/2-stunden-quadtour.html"', 'href="/%s"' % p['de'])
    if p.get('en'):
        foot = foot.replace('</a> · <span class="tr-footer-social">',
                            '</a> · <a href="/en/%s" hreflang="en" lang="en">English</a> · <span class="tr-footer-social">' % p['en'], 1)
    after = p.get('after') or ''
    tail = f'''
</div>
{after}

{WA_BUTTON.replace('https://wa.me/201026134719?text=Bun%C4%83%2C+m%C4%83+intereseaz%C4%83+turul+cu+ATV-ul+de+dou%C4%83+ore+%C3%AEn+Hurghada%2C+la+apus.', wa_link(p['wa']))}

{foot}
</body>
</html>
'''
    page = (head + BRANDBAR + '\n\n' + NAV + '\n\n<div class="container">\n\n' + crumbs +
            f'\n\n<h1>{p["h1"]}</h1>\n' + (f'<p class="small">{p["sub"]}</p>\n' if p.get('sub') else '') +
            '\n' + hero + '\n' + body + tail)

    out = os.path.join(ROOT, 'ro', p['slug'])
    open(out, 'w', encoding='utf-8').write(page)

    # --- checks --------------------------------------------------------------
    plain = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', page, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', plain)
    txt = html.unescape(txt)
    german = [' und ', ' der ', ' die ', ' das ', ' mit ', ' für ', ' ab ', ' ist ', 'Küste',
              'Preis', 'Inklusive', 'Abfahrt', 'Dauer', 'Std', 'Tage', 'Häufige', 'Weitere',
              'Jetzt', 'Zahlung', 'Leistungen', 'Boot pro', 'pro Person', 'Euro pro', 'ca. ',
              'Insel', 'Strand', 'Wüste', 'Schnorchel', 'Tauchen', 'Buchen', 'Erwachsene']
    bad = [w for w in german if w in txt]
    nav_txt = re.sub(r'<[^>]+>', ' ', NAV)
    bad += ['NAV:' + w for w in ['Bootstouren', 'Kultur', 'Tauchen', 'Menü'] if w in nav_txt]
    print(f"{p['slug']}: {len(page)} bytes, words={len(txt.split())}, german-left={bad if bad else 'none'}")


if __name__ == '__main__':
    ns = {}
    exec(open(sys.argv[1], encoding='utf-8').read(), ns)
    for page in ns['PAGES']:
        build(page)
