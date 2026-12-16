# -*- coding: utf-8 -*-
"""Add new Romanian cards to ro/index.html and entries to sitemap.xml (idempotent)."""
import re, sys, os, json

CARDS = {
 'excursii-cu-barca': [
  ('/ro/excursie-barca-rapida-delfini-hurghada.html', 'Barcă rapidă cu delfini în Hurghada – experiență în natură 2027', 'preț la cerere',
   '/images/delfin-tour/delfin-schnorcheln-hurghada.webp', 'Delfin sub un snorkeler, în Marea Roșie lângă Hurghada'),
  ('/ro/excursie-privata-snorkeling-barca-rapida-orange-bay.html', 'Excursie privată de snorkeling cu barca rapidă și insula Orange Bay', 'de la 180 € pe barcă',
   '/images/privater-schnorchelausflug-speedboat/hero.webp', 'Barca rapidă pe apă turcoază, lângă Hurghada'),
  ('/ro/tur-cu-barca-rapida-la-insule-hurghada.html', 'Tururi cu barca rapidă și la insule în Hurghada', 'de la 40 € de persoană',
   '/images/private-boot-hurghada/hero.webp', 'Barcă pe Marea Roșie, lângă Hurghada'),
  ('/ro/excursie-mahmya-cu-barca-rapida-privata.html', 'Insula Mahmya cu barca rapidă privată', 'de la 80 € de persoană',
   '/images/mahmya-insel-hurghada/mahmya-strand-hurghada.webp', 'Plaja insulei Mahmya, cu umbrare din stuf'),
  ('/ro/tur-mahmya-cu-barca-rapida.html', 'Tur Mahmya cu barca rapidă 2027', 'preț la cerere',
   '/images/mahmya-insel-hurghada/mahmya-strand-hurghada.webp', 'Plaja insulei Mahmya, cu umbrele din stuf și apă turcoază'),
  ('/ro/excursie-mahmya-ghid-complet.html', 'Ghid complet al insulei Mahmya (Hurghada)', 'de la cca. 40 € de persoană',
   '/images/mahmya-insel-hurghada/mahmya-strand-hurghada.webp', 'Plaja insulei Mahmya, cu umbrele din stuf și apă turcoază'),
  ('/ro/tur-cu-barca-rapida-hurghada.html', 'Tur cu barca rapidă în Hurghada 2027', 'preț la cerere',
   '/images/private-boot-hurghada/hero.webp', 'Barcă pe Marea Roșie, lângă Hurghada'),
 ],
 'safari-in-desert': [
  ('/ro/safari-cu-atv-hurghada-2027.html', 'Safari cu ATV-ul în Hurghada 2027', 'de la 20 € de persoană',
   '/images/quad-safari-hurghada/quad-strand-hurghada.webp', 'ATV roșu pe plaja de lângă Hurghada'),
 ],
 'croaziere-pe-nil': [
  ('/ro/croaziera-nil-5-zile-luxor-assuan.html', 'Croazieră pe Nil de la Luxor la Assuan – cinci zile, patru nopți', 'de la 1.000 € de persoană',
   '/images/nilkreuzfahrt-5-tage/hero-alt.webp', 'Templul Philae pe malul Nilului la Assuan'),
  ('/ro/croaziere-pe-nil-hurghada.html', 'Croaziere pe Nil din Hurghada – toate variantele', 'de la 750 € de persoană',
   '/images/nilkreuzfahrt-3-naechte/hero.webp', 'Navă de croazieră pe Nil'),
 ],
}

def card_html(slug, title, price, img, alt):
    return (f'<a class="tcard" href="{slug}"><picture><source srcset="{img}" type="image/webp">'
            f'<img src="{img}" alt="{alt}" loading="lazy" width="400" height="200" decoding="async"></picture>'
            f'<div class="tcard-b"><h3>{title}</h3><p>{price}</p></div></a>')

def update_hub(path='ro/index.html'):
    s = open(path, encoding='utf-8').read()
    added = []
    for sec, cards in CARDS.items():
        m = re.search(r'<section id="%s">' % sec, s)
        if not m: print('MISSING SECTION', sec); continue
        start = m.start()
        end = s.index('</section>', start)
        body = s[start:end]
        new = ''
        for slug, title, price, img, alt in cards:
            if f'href="{slug}"' in s:
                continue
            new += card_html(slug, title, price, img, alt)
            added.append(slug)
        if not new: continue
        k = body.find('<p class="more-tours">')
        if k > 0:
            close = body.rindex('</div>', 0, k)
        else:
            close = body.rindex('</div>')
        body = body[:close] + new + body[close:]
        s = s[:start] + body + s[end:]
    # "Toate excursiile" list: append any new pages that are not listed yet
    i = s.index('<p class="more-tours">', s.index('<section id="toate-excursiile">'))
    j = s.index('</p>', i)
    para = s[i:j]
    extra = ''
    for sec, cards in CARDS.items():
        for slug, title, price, img, alt in cards:
            if f'href="{slug}"' not in para:
                extra += f' &middot; <a href="{slug}">{title}</a>'
    if extra:
        s = s[:j] + extra + s[j:]
    open(path, 'w', encoding='utf-8').write(s)
    return added

def update_sitemap(path='sitemap.xml'):
    s = open(path, encoding='utf-8').read()
    added = []
    for sec, cards in CARDS.items():
        for slug, title, price, img, alt in cards:
            url = 'https://pyramidenreisen.eu' + slug
            if f'<loc>{url}</loc>' in s: continue
            entry = f'<url><loc>{url}</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>\n'
            # insert after the last ro/ entry
            idx = s.rindex('ro/')
            line_end = s.index('\n', s.index('</url>', idx)) + 1
            s = s[:line_end] + entry + s[line_end:]
            added.append(slug)
    open(path, 'w', encoding='utf-8').write(s)
    return added

if __name__ == '__main__':
    print('hub cards added:', update_hub())
    print('sitemap entries added:', update_sitemap())
