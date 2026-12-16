# -*- coding: utf-8 -*-
"""Second hub pass: sub-category links per section, a regional section, and the all-tours list."""
import re

SUBCATS = {
 'excursii-cu-barca': [
  ('/ro/insule-si-bancuri-de-nisip-hurghada.html', 'Insule și bancuri de nisip'),
  ('/ro/excursii-de-snorkeling-hurghada.html', 'Excursii de snorkeling'),
  ('/ro/excursii-private-cu-barca-hurghada.html', 'Excursii private cu barca'),
  ('/ro/excursie-insula-mahmya-hurghada.html', 'Insula Mahmya'),
 ],
 'safari-in-desert': [
  ('/ro/tururi-atv-hurghada.html', 'Tururi cu ATV-ul'),
  ('/ro/tur-atv-si-buggy-makadi-bay.html', 'ATV și buggy în Makadi Bay'),
  ('/ro/safari-cu-jeep-hurghada.html', 'Safari cu jeepul'),
 ],
 'cultura-si-istorie': [
  ('/ro/excursii-la-cairo-din-hurghada.html', 'Excursii la Cairo'),
  ('/ro/excursii-la-luxor-din-hurghada.html', 'Excursii la Luxor'),
  ('/ro/excursie-manastiri-si-temple-hurghada.html', 'Mănăstiri și temple'),
 ],
}

REGIONAL = [
 ('/ro/excursii-din-el-gouna.html', 'Excursii din El Gouna', 'de la 18 € de persoană', '/images/el-gouna-stadtfuehrung/hero.webp', 'Străzi și canale în El Gouna'),
 ('/ro/excursii-din-makadi-bay.html', 'Excursii din Makadi Bay', 'de la 25 € de persoană', '/images/quad-makadi-bay/quad-makadi-bay-gruppe-1200.webp', 'Grup cu ATV-uri în deșertul de lângă Makadi Bay'),
 ('/ro/excursii-din-sahl-hasheesh.html', 'Excursii din Sahl Hasheesh', 'de la 25 € de persoană', '/images/quad-safari-hurghada/quad-strand-hurghada.webp', 'ATV pe plaja de lângă Hurghada'),
 ('/ro/excursii-din-soma-bay.html', 'Excursii din Soma Bay', 'de la 25 € de persoană', '/images/wueste-hurghada/wueste-hurghada-3.webp', 'Deșert lângă Hurghada'),
 ('/ro/excursii-din-marsa-alam.html', 'Excursii din Marsa Alam', 'preț la cerere', '/images/abu-dabbab-marsa-alam/hero.webp', 'Golful Abu Dabbab, cu apă mică și iarbă de mare'),
]

NEW_SECTION = '''<section id="excursii-din-statiuni">
<h2>Excursii din stațiunile din jur</h2>
<div class="tgrid">%s</div>
<p class="more-tours">Preluarea de la hotel este inclusă în preț la toate excursiile.</p>
</section>
'''

def card(slug, title, price, img, alt):
    return (f'<a class="tcard" href="{slug}"><picture><source srcset="{img}" type="image/webp">'
            f'<img src="{img}" alt="{alt}" loading="lazy" width="400" height="200" decoding="async"></picture>'
            f'<div class="tcard-b"><h3>{title}</h3><p>{price}</p></div></a>')

s = open('ro/index.html', encoding='utf-8').read()

# 1. sub-category links in each section's more-tours line
for sec, subs in SUBCATS.items():
    i = s.index('<section id="%s">' % sec); j = s.index('</section>', i)
    body = s[i:j]
    m = re.search(r'(<p class="more-tours">)(.*?)(</p>)', body, re.S)
    para = m.group(2)
    extra = ''
    for href, label in subs:
        if f'href="{href}"' not in para:
            extra += f' &middot; <a href="{href}">{label}</a>'
    if extra:
        newpara = para + extra
        body = body[:m.start(2)] + newpara + body[m.end(2):]
        s = s[:i] + body + s[j:]

# 2. regional section before "Toate excursiile"
if 'id="excursii-din-statiuni"' not in s:
    cards = ''.join(card(*r) for r in REGIONAL)
    sec_html = NEW_SECTION % cards
    k = s.index('<section id="toate-excursiile">')
    s = s[:k] + sec_html + s[k:]

# 3. hub nav: add the new section anchor
if 'href="#excursii-din-statiuni"' not in s:
    s = s.replace('<a href="#toate-excursiile">Toate excursiile</a>',
                  '<a href="#excursii-din-statiuni">Din stațiunile din jur</a><a href="#toate-excursiile">Toate excursiile</a>', 1)

# 4. all-tours list
i = s.index('<p class="more-tours">', s.index('<section id="toate-excursiile">'))
j = s.index('</p>', i)
para = s[i:j]
extra = ''
for href, label in [(h, t) for h, t, p, i2, a in REGIONAL] + [
    ('/ro/insule-si-bancuri-de-nisip-hurghada.html', 'Insule și bancuri de nisip din Hurghada'),
    ('/ro/excursii-de-snorkeling-hurghada.html', 'Excursii de snorkeling din Hurghada'),
    ('/ro/excursii-private-cu-barca-hurghada.html', 'Excursii private cu barca din Hurghada'),
    ('/ro/excursie-insula-mahmya-hurghada.html', 'Insula Mahmya din Hurghada'),
    ('/ro/tururi-atv-hurghada.html', 'Tururi cu ATV-ul din Hurghada'),
    ('/ro/tur-atv-si-buggy-makadi-bay.html', 'ATV și buggy în Makadi Bay'),
    ('/ro/safari-cu-jeep-hurghada.html', 'Safari cu jeepul din Hurghada'),
    ('/ro/excursii-la-cairo-din-hurghada.html', 'Excursii la Cairo din Hurghada'),
    ('/ro/excursii-la-luxor-din-hurghada.html', 'Excursii la Luxor din Hurghada'),
    ('/ro/excursie-manastiri-si-temple-hurghada.html', 'Mănăstiri și temple din Hurghada'),
    ('/ro/croaziere-pe-nil-hurghada.html', 'Croaziere pe Nil din Hurghada'),
]:
    if f'href="{href}"' not in para:
        extra += f' &middot; <a href="{href}">{label}</a>'
if extra:
    s = s[:j] + extra + s[j:]

open('ro/index.html', 'w', encoding='utf-8').write(s)

# 5. sitemap
sm = open('sitemap.xml', encoding='utf-8').read()
added = 0
for href in [r[0] for r in REGIONAL] + [
    '/ro/insule-si-bancuri-de-nisip-hurghada.html', '/ro/excursii-de-snorkeling-hurghada.html',
    '/ro/excursii-private-cu-barca-hurghada.html', '/ro/excursie-insula-mahmya-hurghada.html',
    '/ro/tururi-atv-hurghada.html', '/ro/tur-atv-si-buggy-makadi-bay.html', '/ro/safari-cu-jeep-hurghada.html',
    '/ro/excursii-la-cairo-din-hurghada.html', '/ro/excursii-la-luxor-din-hurghada.html',
    '/ro/excursie-manastiri-si-temple-hurghada.html']:
    url = 'https://pyramidenreisen.eu' + href
    if f'<loc>{url}</loc>' in sm: continue
    entry = f'<url><loc>{url}</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>\n'
    idx = sm.rindex('ro/'); line_end = sm.index('\n', sm.index('</url>', idx)) + 1
    sm = sm[:line_end] + entry + sm[line_end:]
    added += 1
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print('sitemap entries added:', added)
