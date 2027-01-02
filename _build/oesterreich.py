#!/usr/bin/env python3
"""Baut die neuen Österreich-Seiten und vertieft die acht bestehenden.

Neu: Städteseiten ohne eigenen Flughafen (Innsbruck, Klagenfurt, Bregenz, Eisenstadt,
St. Pölten) und die Themenseite Winter. Gerüst, Kopf und Fußzeile kommen aus einer
vorhandenen Seite des Baums, damit Navigation und Fußzeile nicht auseinanderlaufen.

Vertiefung: jede der acht bestehenden Österreich-Seiten bekommt zwei Karten (die fünf
Touren, Tagesablauf und Abholung), acht Fragen sichtbar und im FAQPage-Schema, und
Verweise auf die neuen Seiten. Die Karten stehen zwischen den Marken
<!-- at-vertiefung:start --> und <!-- at-vertiefung:ende -->, damit ein zweiter Lauf
sie ersetzt und nicht verdoppelt.

Aufruf:
    python3 _build/oesterreich.py --probe     # zeigt nur, was geschrieben würde
    python3 _build/oesterreich.py             # schreibt die Seiten und den Sitemap-Eintrag
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oesterreich_inhalt as I

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu/'
GERUEST = 'hurghada-ab-wien.html'
STAND = '2027-01-02'
SITEMAP = 'sitemap-de.xml'

HERO = ('/images/private-boot-hurghada/private-boot-hurghada-boot',
        'Boot auf dem Roten Meer vor Hurghada')

LANGS = [('de', '/', 'DE'), ('en', '/en/', 'EN'), ('fr', '/fr/', 'FR'), ('hu', '/hu/', 'HU'),
         ('nl', '/nl/', 'NL'), ('pl', '/pl/', 'PL'), ('ro', '/ro/', 'RO'), ('sv', '/sv/', 'SV')]

TF_CSS = ('<style>\n'
          '.tf-tab{width:100%;border-collapse:collapse;margin:14px 0 6px;font-size:15px}\n'
          '.tf-tab th,.tf-tab td{text-align:left;padding:11px 12px;border-bottom:1px solid #e3ecf5;vertical-align:top}\n'
          '.tf-tab thead th{font-size:13px;color:#5a7a8c;font-weight:600;border-bottom:1px solid #cddced}\n'
          '.tf-tab td b{color:#0b3a5a;font-size:17px;white-space:nowrap}\n'
          '.tf-tab a{color:#0b3a5a;font-weight:600}\n'
          '.tf-tab tbody tr:hover{background:#f7fcff}\n'
          'ul.clean{margin:6px 0 0;padding-left:18px}\n'
          '@media(max-width:700px){\n'
          '  .tf-tab,.tf-tab tbody,.tf-tab tr,.tf-tab td{display:block;width:100%}\n'
          '  .tf-tab thead{display:none}\n'
          '  .tf-tab tr{border:1px solid #e3ecf5;border-radius:12px;margin:0 0 12px;padding:4px 0;background:#fff}\n'
          '  .tf-tab td{border:0;padding:6px 14px}\n'
          '  .tf-tab td[data-label]::before{content:attr(data-label);display:block;font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:#7d95a6}\n'
          '  .tf-tab td:first-child{padding-top:12px;font-size:17px}\n'
          '  .tf-tab td:first-child::before{display:none}\n'
          '}\n'
          '</style>')

FAKTEN = ('<div class="facts">'
          '<div class="fact"><b>Hotelabholung</b>inklusive</div>'
          '<div class="fact"><b>Keine Anzahlung</b>Zahlung erst vor Ort</div>'
          '<div class="fact"><b>Deutschsprachige Betreuung</b>Sprache bei der Buchung bestaetigt</div>'
          '</div>'
          '<div class="cta-box" style="margin-top:18px">\n'
          '<a class="cta-wa" href="https://wa.me/201026134719?text=Hallo%2C%20ich%20habe%20eine%20Frage%20zu%20einer%20Tour%20in%20Hurghada." '
          'target="_blank" rel="noopener noreferrer"><img decoding="async" loading="lazy" class="btn-wa-ico" '
          'src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Unverbindlich anfragen</a>\n'
          '</div>')


def lies(p):
    return open(p, encoding='utf-8').read()


def schreib(p, s):
    open(p, 'w', encoding='utf-8').write(s)


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def tabelle(kopf, zeilen):
    out = ['<table class="tf-tab">']
    if kopf:
        out.append('<thead><tr>%s</tr></thead>' % ''.join('<th>%s</th>' % k for k in kopf))
    out.append('<tbody>')
    for z in zeilen:
        zellen = []
        for i, c in enumerate(z):
            label = ' data-label="%s"' % kopf[i] if kopf and i < len(kopf) else ''
            zellen.append('<td%s>%s</td>' % (label, c))
        out.append('<tr>%s</tr>' % ''.join(zellen))
    out.append('</tbody></table>')
    return ''.join(out)


def produkte_html():
    out = []
    for p in I.PRODUKTE:
        out.append('<h3><a href="%s">%s</a></h3>\n<p>%s</p>' % (p['href'], p['h3'], p['text']))
    return '\n'.join(out)


def readnext_html(links):
    return ('<div class="readnext">\n'
            + '\n'.join('<a href="%s"><b>%s</b><span>%s</span></a>' % tuple(x) for x in links)
            + '\n</div>')


def blocks_html(blocks):
    out = []
    for b in blocks:
        art = b[0]
        if art == 'p':
            out.append('<p>%s</p>' % b[1])
        elif art == 'h3':
            out.append('<h3>%s</h3>' % b[1])
        elif art == 'small':
            out.append('<p><small>%s</small></p>' % b[1])
        elif art == 'table':
            out.append(tabelle(b[1], b[2]))
        elif art == 'ul':
            out.append('<ul class="clean">%s</ul>' % ''.join('<li>%s</li>' % x for x in b[1]))
        elif art == 'ol':
            out.append('<ol class="steps">%s</ol>' % ''.join('<li>%s</li>' % x for x in b[1]))
        elif art == 'readnext':
            out.append(readnext_html(b[1]))
        elif art == 'produkte':
            out.append(produkte_html())
        else:
            raise SystemExit('unbekannter Block: %r' % (art,))
    return '\n'.join(out)


def karte(titel, blocks):
    return '<div class="card">\n<h2>%s</h2>\n%s\n</div>\n' % (titel, blocks_html(blocks))


def faq_karte(faq, titel='Häufige Fragen'):
    inner = '\n'.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in faq)
    return '<div class="card faq">\n<h2>%s</h2>\n%s\n</div>\n' % (titel, inner)


def hero():
    pfad, alt = HERO
    return ('<div class="card hero article-hero">\n'
            '<img srcset="%s-480.webp 480w, %s-720.webp 720w, %s-960.webp 960w, %s.webp 1200w" '
            'sizes="100vw" src="%s.webp" width="760" height="438" fetchpriority="high" '
            'decoding="async" alt="%s">\n</div>' % (pfad, pfad, pfad, pfad, pfad, alt))


def jsonld(seite, url):
    graph = [{
        '@type': 'Article',
        '@id': url + '#article',
        'headline': seite['h1'],
        'description': seite['description'],
        'inLanguage': 'de-DE',
        'datePublished': STAND,
        'dateModified': STAND,
        'author': {'@id': BASE + '#organization'},
        'publisher': {'@id': BASE + '#organization'},
        'mainEntityOfPage': {'@type': 'WebPage', '@id': url},
    }]
    if seite.get('faq'):
        graph.append({
            '@type': 'FAQPage',
            '@id': url + '#faq',
            'mainEntity': [{'@type': 'Question', 'name': q,
                            'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                           for q, a in seite['faq']],
        })
    kette = [{'@type': 'ListItem', 'position': 1, 'name': 'Startseite', 'item': BASE}]
    for i, (name, ziel) in enumerate(seite['krumen'], start=2):
        eintrag = {'@type': 'ListItem', 'position': i, 'name': name}
        if ziel:
            eintrag['item'] = BASE + ziel.lstrip('/')
        kette.append(eintrag)
    graph.append({'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': kette})
    return json.dumps({'@context': 'https://schema.org', '@graph': graph},
                      ensure_ascii=False, separators=(', ', ': '))


def langbar(slug):
    teile = []
    for code, ziel, label in LANGS:
        if code == 'de':
            teile.append('<a href="/%s.html" hreflang="de" lang="de" aria-current="true">DE</a>' % slug)
        else:
            teile.append('<a href="%s" hreflang="%s" lang="%s">%s</a>' % (ziel, code, code, label))
    return ('<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">%s</div></nav>'
            % ''.join(teile))


def head_bauen(head, seite, url):
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(seite['title']), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="%s">' % seite['description'], head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">',
                  '<link rel="canonical" href="%s">' % url, head, count=1)
    head = re.sub(r'\n<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', head)
    head = head.replace('<link rel="canonical" href="%s">' % url,
                        '<link rel="canonical" href="%s">\n'
                        '<link rel="alternate" hreflang="de" href="%s">\n'
                        '<link rel="alternate" hreflang="x-default" href="%s">' % (url, url, url), 1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">',
                  '<meta property="og:title" content="%s">' % esc(seite['title']), head, count=1)
    head = re.sub(r'<meta property="og:description" content="[^"]*">',
                  '<meta property="og:description" content="%s">' % seite['description'], head, count=1)
    head = re.sub(r'<meta property="og:url" content="[^"]*">',
                  '<meta property="og:url" content="%s">' % url, head, count=1)
    head = re.sub(r'<meta property="og:image:alt" content="[^"]*">',
                  '<meta property="og:image:alt" content="%s">' % esc(seite['title']), head, count=1)
    head = re.sub(r'<meta name="twitter:title" content="[^"]*">',
                  '<meta name="twitter:title" content="%s">' % esc(seite['title']), head, count=1)
    head = re.sub(r'<meta name="twitter:description" content="[^"]*">',
                  '<meta name="twitter:description" content="%s">' % seite['description'], head, count=1)
    head = re.sub(r'<nav class="tr-langbar".*?</nav>', langbar(seite['slug']), head, count=1, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  '<script type="application/ld+json">%s</script>' % jsonld(seite, url),
                  head, count=1, flags=re.S)
    return head


def krumen_nav(krumen):
    teile = ['<a href="/">Startseite</a>']
    for name, ziel in krumen:
        teile.append('<a href="%s">%s</a>' % (ziel, name) if ziel else '<span>%s</span>' % name)
    return '<nav class="breadcrumbs" aria-label="Breadcrumb">%s</nav>' % ' &rsaquo; '.join(teile)


def main_bauen(seite):
    teile = ['<main id="main" class="container">\n', krumen_nav(seite['krumen']), '\n',
             '<h1>%s</h1>\n' % seite['h1'],
             '<p class="article-meta">%s</p>\n' % seite['meta'],
             hero(), '\n',
             '<div class="card">\n%s\n</div>\n' % '\n'.join('<p>%s</p>' % p for p in seite['intro'])]
    for k in seite['karten']:
        teile.append(karte(k['h2'], k['blocks']))
    teile.append(faq_karte(seite['faq']))
    teile.append('<div class="card">\n<h2>Weiterlesen</h2>\n%s\n%s\n</div>\n'
                 % (readnext_html(seite['weiter']), FAKTEN))
    teile.append('</main>')
    return ''.join(teile)


def quellenkopf(seite):
    zeilen = ['<!--', '  %s' % seite['h1'], '  Stand: 2. Jänner 2027', '']
    for q in seite['quellen']:
        zeilen.append('  Quelle: %s' % q)
    zeilen += ['', '  Gebaut mit _build/oesterreich.py aus _build/oesterreich_inhalt.py.',
               '  Sichtbare FAQ und FAQPage-Schema stammen aus derselben Liste.', '-->', '']
    return '\n'.join(zeilen)


# ------------------------------------------------------------------ Vertiefung

def karten_ende(h, start):
    """Index direkt hinter dem </div>, das das div bei start schliesst."""
    tiefe = 0
    for m in re.finditer(r'<div\b|</div>', h[start:]):
        if m.group(0) == '</div>':
            tiefe -= 1
            if tiefe == 0:
                return start + m.end()
        else:
            tiefe += 1
    raise SystemExit('kein Ende gefunden ab %d' % start)


def vertiefung_html(cfg, hat_weiterlesen):
    teile = ['<!-- at-vertiefung:start -->\n']
    bloecke = [('p', cfg['produkte_intro']), ('produkte', None)]
    bloecke += cfg.get('produkte_note', [])
    teile.append(karte(cfg['produkte_titel'], bloecke))
    ta = [('p', 'Alle Touren laufen gleich ab, nur die Abholzeit unterscheidet sich.')]
    ta += I.TAGESABLAUF
    ta += cfg.get('tagesablauf_extra', [])
    teile.append(karte(cfg.get('tagesablauf_titel', 'Tagesablauf und Abholung'), ta))
    if cfg.get('weiter_extra'):
        titel = cfg.get('weiter_titel', 'Mehr zu Österreich')
        teile.append('<div class="card">\n<h2>%s</h2>\n%s\n</div>\n'
                     % (titel, readnext_html(cfg['weiter_extra'])))
    teile.append('<!-- at-vertiefung:ende -->\n')
    return ''.join(teile)


def jsonld_aktualisieren(h, faq, url):
    def ersetze(m):
        try:
            d = json.loads(m.group(1))
        except Exception:
            return m.group(0)
        knoten = d.get('@graph') if isinstance(d, dict) and '@graph' in d else [d]
        gefunden = False
        for k in knoten:
            if not isinstance(k, dict):
                continue
            if k.get('@type') == 'Article':
                k['dateModified'] = STAND
            if k.get('@type') == 'FAQPage':
                k['mainEntity'] = [{'@type': 'Question', 'name': q,
                                    'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                   for q, a in faq]
                k.setdefault('@id', url + '#faq')
                gefunden = True
        if not gefunden:
            knoten.append({'@type': 'FAQPage', '@id': url + '#faq',
                           'mainEntity': [{'@type': 'Question', 'name': q,
                                           'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                          for q, a in faq]})
        if isinstance(d, dict) and '@graph' in d:
            d['@graph'] = knoten
        return '<script type="application/ld+json">%s</script>' % json.dumps(
            d, ensure_ascii=False, separators=(', ', ': '))
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', ersetze, h, flags=re.S)


def vertiefen(slug, cfg, probe):
    f = slug + '.html'
    h = lies(f)
    if '<!-- at-vertiefung:start -->' in h and '--force' not in sys.argv:
        print('  schon vertieft, übersprungen (--force ersetzt):', f)
        return f
    vorher = h
    for alt, neu in cfg.get('korrekturen', []):
        if alt in h:
            h = h.replace(alt, neu)
        elif neu not in h:
            print('  WARNUNG %s: Korrektur nicht gefunden: %s' % (f, alt[:60]))
    h = re.sub(r'<!-- at-vertiefung:start -->.*?<!-- at-vertiefung:ende -->\n?', '', h, flags=re.S)
    url = BASE + f
    hat_weiter = '<h2>Weiterlesen</h2>' in h
    neu = vertiefung_html(cfg, hat_weiter)

    faq_pos = h.find('<div class="card faq">')
    if faq_pos >= 0:
        ende = karten_ende(h, faq_pos)
        h = h[:faq_pos] + neu + faq_karte(cfg['faq'], cfg.get('faq_titel', 'Häufige Fragen')) + h[ende:]
    else:
        # Seite ohne FAQ: vor der letzten Karte einsetzen
        ende_main = h.rindex('</main>')
        letzte = h.rindex('<div class="card">', 0, ende_main)
        h = h[:letzte] + neu + faq_karte(cfg['faq'], cfg.get('faq_titel', 'Häufige Fragen')) + h[letzte:]
    h = jsonld_aktualisieren(h, cfg['faq'], url)
    if h == vorher:
        print('  unverändert:', f)
    else:
        print('  %s: %d -> %d Bytes' % (f, len(vorher), len(h)))
        if not probe:
            schreib(f, h)
    return f


def sitemap(neue, geaenderte, probe):
    zeilen = lies(SITEMAP).split('\n')
    vorhanden = set(re.findall(r'<loc>([^<]+)</loc>', '\n'.join(zeilen)))
    for slug in neue:
        u = BASE + slug + '.html'
        if u in vorhanden:
            continue
        eintrag = '<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, STAND)
        ziel = len(zeilen) - 1
        for i, z in enumerate(zeilen):
            m = re.search(r'<loc>([^<]+)</loc>', z)
            if m and m.group(1) > u:
                ziel = i
                break
        zeilen.insert(ziel, eintrag)
        print('  Sitemap: +', u)
    text = '\n'.join(zeilen)
    for slug in geaenderte:
        u = BASE + slug + '.html'
        text = re.sub(r'<url><loc>%s</loc><lastmod>[^<]*</lastmod></url>' % re.escape(u),
                      '<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, STAND), text)
    if not probe:
        schreib(SITEMAP, text)
    else:
        print('  (probe) Sitemap würde geschrieben')
    # Index-Sitemap: lastmod für sitemap-de.xml nachziehen
    idx = lies('sitemap.xml')
    neu_idx = re.sub(r'<sitemap><loc>%ssitemap-de\.xml</loc><lastmod>[^<]*</lastmod></sitemap>' % BASE,
                     '<sitemap><loc>%ssitemap-de.xml</loc><lastmod>%s</lastmod></sitemap>' % (BASE, STAND),
                     idx)
    if neu_idx != idx and not probe:
        schreib('sitemap.xml', neu_idx)


def main():
    probe = '--probe' in sys.argv
    geruest = lies(GERUEST)
    i = geruest.find('<main')
    head, tail = geruest[:i], geruest[geruest.find('</main>') + 7:]
    # Quellenkopf der Spenderspalte entfernen, sonst stehen zwei Köpfe übereinander
    head = re.sub(r'^\s*<!--.*?-->\s*', '', head, count=1, flags=re.S)
    if '.tf-tab' not in head:
        head = head.replace('</head>', TF_CSS + '\n</head>', 1)

    print('Neue Seiten:')
    for seite in I.NEUE_SEITEN:
        url = BASE + seite['slug'] + '.html'
        html = quellenkopf(seite) + head_bauen(head, seite, url) + main_bauen(seite) + tail
        ziel = seite['slug'] + '.html'
        print('  %s (%d Bytes)' % (ziel, len(html)))
        if not probe:
            schreib(ziel, html)

    print('Vertiefung:')
    for slug, cfg in sorted(I.VERTIEFUNG.items()):
        vertiefen(slug, cfg, probe)

    print('Sitemap:')
    sitemap([s['slug'] for s in I.NEUE_SEITEN], sorted(I.VERTIEFUNG), probe)
    return 0


if __name__ == '__main__':
    sys.exit(main())
