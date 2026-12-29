#!/usr/bin/env python3
"""Baut das Aegypten-Lexikon: den Hub aegypten-lexikon.html und die Eintraege
unter /aegypten-lexikon/.

Ein Eintrag = eine eigene Seite mit eigenem Titel und eigener Beschreibung.
Texte und Belege stehen in _build/lexikon_texte.py.

Aufruf: python3 _build/lexikon.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lexikon_texte import BEGRIFFE, BEGRIFF_EINTRAAG, THEMEN, EINTRAEGE  # noqa: E402

ROOT = os.path.dirname(HERE)
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'
VORLAGE = 'memnonkolosse.html'
ORDNER = 'aegypten-lexikon'
STAND = '2026-12-29'

STIL = '''<style>
.article-meta{font-size:13px;color:#5a7a8c;text-align:center;margin:-6px 0 14px}
.answer-box{background:#e8f4fb;border-left:5px solid #0077b6;border-radius:8px;padding:14px 16px;margin:0 0 6px}
.answer-box h2{margin:0 0 8px;font-size:19px}
.answer-box ul{list-style:none;padding-left:0;margin:0}
.answer-box li{padding:5px 0 5px 24px;position:relative;font-size:15px;line-height:1.5}
.answer-box li::before{content:"\\2192";position:absolute;left:0;color:#0077b6;font-weight:bold}
.readnext{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px}
.readnext a{display:block;background:#f2f8fc;border:1px solid #d8e7f1;border-radius:9px;padding:11px 13px;font-size:14px;line-height:1.4}
.readnext a b{display:block;color:#023e8a;font-size:14.5px}
.readnext a span{color:#5a7a8c;font-size:12.5px}
.lex-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.lex-entry{border:1px solid #e3ecf5;border-radius:12px;padding:16px 18px;background:#fff}
.lex-entry h3{font-size:1.05rem;color:#023e8a;margin:0 0 6px;line-height:1.35}
.lex-entry h3 a{color:#023e8a;text-decoration:none}
.lex-entry h3 a:hover{text-decoration:underline}
.lex-entry p{margin:0;color:#24384a;font-size:.96rem;line-height:1.65}
.lex-entry p.lex-more{margin:10px 0 0;font-size:.92rem}
.lex-entry p.lex-more a{color:#0f5c86}
.lex-item{border:1px solid #e3ecf5;border-radius:12px;padding:14px 16px;background:#fff}
.lex-item h3{font-size:1.02rem;color:#023e8a;margin:0 0 6px;line-height:1.35}
.lex-item p{margin:0;color:#24384a;font-size:.96rem;line-height:1.65}
.lex-item p.lex-more{margin:8px 0 0;font-size:.92rem}
.lex-item p.lex-more a{color:#0f5c86}
.lexaz{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 0}
.lexaz a{display:inline-block;border:1px solid #dce8f1;border-radius:8px;padding:3px 8px;font-size:.88rem;color:#0f5c86;text-decoration:none}
.lexkopf{margin:0 0 4px;font-size:.92rem;color:#4d6875}
@media(max-width:760px){.lex-grid{grid-template-columns:1fr}.readnext{grid-template-columns:1fr}}
</style>
'''

WA = ('https://wa.me/201026134719?text=Hallo%2C%20ich%20habe%20eine%20Frage%20zu%20einer%20Tour.')


def schale():
    h = open(VORLAGE, encoding='utf-8').read()
    kopf = h[:h.index('<body>')]
    # Der Skip-Link steht zwischen <body> und der Markenzeile; er gehoert zur Huelle.
    nav_start = h.find('<a class="skip-link"', h.index('<body>'))
    if nav_start == -1:
        nav_start = h.index('<div class="tr-brandbar">')
    nav = h[nav_start:h.index('<main')]
    nav = re.sub(r'(?s)<nav class="tr-langbar".*?</nav>\s*', '', nav)
    start = open('index.html', encoding='utf-8').read()
    nav = re.sub(r'(?s)<nav class="tr-nav">.*?</nav>',
                 re.search(r'(?s)<nav class="tr-nav">.*?</nav>', start).group(0), nav, count=1)
    rest = h[h.index('</main>') + len('</main>'):]
    rest = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', rest)
    # Der schwebende WhatsApp-Knopf der Vorlage traegt einen Text zu den Memnonkolossen.
    rest = rest.replace(
        'Hallo%2C%20ich%20interessiere%20mich%20f%C3%BCr%20die%20Memnonkolosse.%20Haltet%20ihr%20dort%20auf%20der%20Tour%3F',
        'Hallo%2C%20ich%20habe%20eine%20Frage%20zu%20einer%20Tour.')
    rest = rest.replace('aria-label="WhatsApp Kontakt"', 'aria-label="WhatsApp"')
    return kopf, nav, rest


def kopf_anpassen(kopf, titel, desc, url, og_typ='article'):
    def setz(muster, ersatz):
        return re.sub(muster, ersatz, kopf, count=1, flags=re.S)
    kopf = setz(r'<title>.*?</title>', '<title>%s</title>' % titel)
    kopf = setz(r'<meta name="description" content="[^"]*">',
                '<meta name="description" content="%s">' % desc)
    kopf = setz(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url)
    kopf = setz(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url)
    kopf = setz(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel)
    kopf = setz(r'<meta property="og:description" content="[^"]*">',
                '<meta property="og:description" content="%s">' % desc)
    kopf = setz(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="%s">' % og_typ)
    kopf = setz(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel)
    kopf = setz(r'<meta name="twitter:description" content="[^"]*">',
                '<meta name="twitter:description" content="%s">' % desc)
    kopf = re.sub(r'\s*<link rel="alternate" hreflang="(en|ro|fr|hu|sv|nl|pl)"[^>]*>', '', kopf)
    kopf = setz(r'<link rel="alternate" hreflang="de" href="[^"]*">',
                '<link rel="alternate" hreflang="de" href="%s">' % url)
    kopf = setz(r'<link rel="alternate" hreflang="x-default" href="[^"]*">',
                '<link rel="alternate" hreflang="x-default" href="%s">' % url)
    kopf = re.sub(r'\s*<meta property="og:image[^>]*>', '', kopf)
    kopf = re.sub(r'\s*<meta name="twitter:image"[^>]*>', '', kopf)
    bild = ('\n<meta property="og:image" content="%s/images/brand/og-card.png">'
            '\n<meta property="og:image:width" content="1200">'
            '\n<meta property="og:image:height" content="630">'
            '\n<meta property="og:image:type" content="image/png">'
            '\n<meta property="og:image:alt" content="Tünnes Reisen by Pyramiden Reisen EU">'
            '\n<meta name="twitter:image" content="%s/images/brand/og-card.png">'
            '\n<meta name="twitter:card" content="summary_large_image">') % (BASE, BASE)
    kopf = kopf.replace('</head>', bild + '\n' + STIL + '</head>', 1)
    kopf = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', kopf)
    return kopf


def lds(*objekte):
    return ''.join('<script type="application/ld+json">%s</script>\n'
                   % json.dumps(o, ensure_ascii=False) for o in objekte)


def org():
    return {'@id': BASE + '/#organization', '@type': 'Organization',
            'name': 'Tünnes Reisen by Pyramiden Reisen EU', 'url': BASE + '/',
            'legalName': 'Pyramiden Reisen EU'}


def crumb(*stationen):
    items = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u}
             for i, (n, u) in enumerate(stationen)]
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}


def eintrag_url(slug):
    return '%s/%s/%s.html' % (BASE, ORDNER, slug)


def pruefen():
    fehlt = []
    for e in EINTRAEGE:
        for pfad, _, _ in e['touren']:
            if not os.path.exists(pfad.lstrip('/')):
                fehlt.append(pfad)
        for s in e['verwandt']:
            if s not in [x['slug'] for x in EINTRAEGE]:
                fehlt.append('verwandt:' + s)
    for _, _, pfad, _ in BEGRIFFE:
        if pfad and not os.path.exists(pfad.lstrip('/')):
            fehlt.append(pfad)
    assert not fehlt, 'Ziel fehlt: %s' % sorted(set(fehlt))


def eintrag_seite(e):
    url = eintrag_url(e['slug'])
    kopf0, nav, rest = schale()
    kopf = kopf_anpassen(kopf0, e['seitentitel'], e['desc'], url, og_typ='article')

    fakten = '\n'.join('<li><b>%s:</b> %s</li>' % (b, t) for b, t in e['fakten'])
    intro = '\n'.join('<p>%s</p>' % p for p in e['intro'])

    abschnitte = ''
    for h2, paras in e['abschnitte']:
        inhalt = ''
        for p in paras:
            if isinstance(p, tuple) and p[0] == 'ul':
                inhalt += '<ul class="clean">%s</ul>\n' % ''.join(
                    '<li><b>%s</b> %s</li>' % (b, t) for b, t in p[1])
            elif isinstance(p, tuple) and p[0] == 'table':
                inhalt += '<table class="prakt">%s</table>\n' % ''.join(
                    '<tr><th>%s</th><td>%s</td></tr>' % (b, t) for b, t in p[1])
            else:
                inhalt += '<p>%s</p>\n' % p
        abschnitte += '<div class="card">\n<h2>%s</h2>\n%s</div>\n\n' % (h2, inhalt)

    touren = '\n'.join(
        '<a href="%s"><b>%s</b><span>%s</span></a>' % (pfad, name, satz)
        for pfad, name, satz in e['touren'])
    nach_slug = {x['slug']: x for x in EINTRAEGE}
    alle = ' &middot; '.join(
        '<a href="/%s/%s.html">%s</a>' % (ORDNER, x['slug'], x['titel']) for x in EINTRAEGE)
    verwandt = '\n'.join(
        '<a href="/%s/%s.html"><b>%s</b><span>%s</span></a>'
        % (ORDNER, s, nach_slug[s]['titel'], nach_slug[s]['teaser'])
        for s in e['verwandt'])

    main = f'''<main id="main" class="container">

<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li><a href="/aegypten-lexikon.html">Ägypten-Lexikon</a></li>
<li aria-current="page">{e['titel']}</li>
</ol>
</nav>

<h1>{e['titel']}</h1>

<p class="article-meta">Ägypten-Lexikon &middot; Aktualisiert im Dezember 2026 &middot; Lesezeit: etwa {e['lesezeit']} Minuten</p>

<div class="card">
{intro}
</div>

<div class="card">
<div class="answer-box">
<h2>Das Wichtigste in Kürze</h2>
<ul>
{fakten}
</ul>
</div>
</div>

{abschnitte}<div class="card">
<h2>{e.get('touren_titel', 'Touren, bei denen Sie das sehen')}</h2>
<div class="readnext">
{touren}
</div>
</div>

<div class="card">
<h2>Verwandte Einträge</h2>
<div class="readnext">
{verwandt}
</div>
</div>

<div class="card">
<h2>Alle Einträge im Lexikon</h2>
<p class="more-tours">{alle}</p>
</div>

</main>

'''

    artikel = {'@context': 'https://schema.org', '@type': 'Article',
               '@id': url + '#article', 'headline': e['titel'], 'description': e['desc'],
               'inLanguage': 'de-DE', 'mainEntityOfPage': {'@type': 'WebPage', '@id': url},
               'author': {'@id': BASE + '/#organization'}, 'publisher': org(),
               'datePublished': STAND, 'dateModified': STAND,
               'isPartOf': {'@type': 'CollectionPage', '@id': BASE + '/aegypten-lexikon.html'}}
    seite = kopf + '<body>\n' + nav + main + rest
    seite = seite.replace('</body>', lds(artikel, crumb(
        ('Startseite', BASE + '/'), ('Ägypten-Lexikon', BASE + '/aegypten-lexikon.html'),
        (e['titel'], url))) + '</body>', 1)
    ziel = os.path.join(ORDNER, e['slug'] + '.html')
    os.makedirs(ORDNER, exist_ok=True)
    open(ziel, 'w', encoding='utf-8').write(seite)
    return ziel


def hub_seite():
    url = BASE + '/aegypten-lexikon.html'
    titel = 'Ägypten-Lexikon: Land, Geschichte und Meer'
    desc = ('Das Ägypten-Lexikon: %d Einträge zu Rotem Meer, Korallenriff, Wüste, Beduinen, Nil, '
            'Hieroglyphen und Göttern, dazu %d Begriffe von A bis Z.' % (len(EINTRAEGE), len(BEGRIFFE)))
    kopf0, nav, rest = schale()
    kopf = kopf_anpassen(kopf0, titel, desc, url, og_typ='website')

    # Themen-Navigation
    nav_themen = ''.join('<a href="#%s">%s</a>' % (k, n) for k, n, _ in THEMEN)

    themenblock = ''
    for key, name, satz in THEMEN:
        karten = ''
        for e in [x for x in EINTRAEGE if x['thema'] == key]:
            karten += ('<div class="lex-entry">\n<h3><a href="/%s/%s.html">%s</a></h3>\n'
                       '<p>%s</p>\n<p class="lex-more"><a href="/%s/%s.html">Zum Eintrag</a></p>\n</div>\n'
                       % (ORDNER, e['slug'], e['titel'], e['teaser'], ORDNER, e['slug']))
        themenblock += ('<div class="card" id="%s">\n<h2>%s</h2>\n<p class="lexkopf">%s</p>\n'
                        '<div class="lex-grid">\n%s</div>\n</div>\n\n' % (key, name, satz, karten))

    # Begriffe von A bis Z
    def schluessel(wort):
        return wort.replace('Ä', 'A').replace('Ö', 'O').replace('Ü', 'U')[0]

    items = ''
    gesetzt = set()
    for begriff, text, pfad, ltext in BEGRIFFE:
        k = schluessel(begriff)
        anker = '' if k in gesetzt else ' id="%s"' % k
        gesetzt.add(k)
        mehr = ('<p class="lex-more">Mehr dazu: <a href="%s">%s</a></p>' % (pfad, ltext)) if pfad else ''
        if begriff in BEGRIFF_EINTRAAG:
            ziel = '/%s/%s.html' % (ORDNER, BEGRIFF_EINTRAAG[begriff])
            mehr += ('<p class="lex-more">Ausführlich: <a href="%s">%s</a></p>'
                     % (ziel, [x['titel'] for x in EINTRAEGE
                               if x['slug'] == BEGRIFF_EINTRAAG[begriff]][0]))
        items += ('<div class="lex-item"%s>\n<h3>%s</h3>\n<p>%s</p>\n%s\n</div>\n'
                  % (anker, begriff, text, mehr))

    buchstaben = sorted({schluessel(b[0]) for b in BEGRIFFE if b[0].isalpha()})
    az = ''.join('<a href="#%s">%s</a>' % (b, b) for b in buchstaben)

    anzahl = len(EINTRAEGE)
    main = f'''<main id="main" class="container">

<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li aria-current="page">Ägypten-Lexikon</li>
</ol>
</nav>

<h1>Ägypten-Lexikon</h1>

<div class="card">
<p>Wer nach Hurghada oder Marsa Alam fliegt, sieht mehr als Hotel und Strand: eine Wüste, die bis ans Meer reicht, ein Riff direkt vor der Küste, Städte, die in wenigen Jahrzehnten gewachsen sind, und eine Geschichte, die über drei Jahrtausende zurückreicht. Dieses Lexikon erklärt die Begriffe und Zusammenhänge, die auf unseren Touren vorkommen.</p>
<p>Auf dieser Seite stehen {anzahl} Einträge in vier Themen: Land und Leute, Geschichte, Meer und Küste, Wüste und Fluss. Jeder Eintrag hat eine eigene Seite, weil ein Thema mehr Platz braucht als zwei Sätze. Darunter folgen {len(BEGRIFFE)} Begriffe von A bis Z, kurz erklärt: die kleinen Wörter, die unterwegs fallen, von Bakschisch bis Wadi.</p>
<p class="lexkopf">Zu den Themen:</p>
<div class="lexaz">{nav_themen}</div>
</div>

{themenblock}<div class="card" id="begriffe">
<h2>Begriffe von A bis Z</h2>
<p>Kurze Erklärungen für Wörter, die auf den Touren vorkommen und die man vorher nicht unbedingt kennt. Wo es eine Seite dazu gibt, steht der Link darunter.</p>
<div class="lexaz">{az}</div>
<div class="lex-grid">
{items}</div>
</div>

<div class="card">
<h2>Weiterlesen</h2>
<p><a href="/sehenswuerdigkeiten-fayum.html">Sehenswürdigkeiten</a> &middot; <a href="/ratgeber/">Alle Ratgeber</a> &middot; <a href="/haeufige-fragen.html">Häufige Fragen</a> &middot; <a href="/vergleiche.html">Alle Vergleiche</a></p>
<p>Ein Begriff fehlt? Schreiben Sie uns; wir nehmen ihn auf, sobald er sich belegen lässt.</p>
</div>

</main>

'''

    liste = {'@type': 'ItemList', 'numberOfItems': len(EINTRAEGE), 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': e['titel'], 'url': eintrag_url(e['slug'])}
        for i, e in enumerate(EINTRAEGE)]}
    sammlung = {'@context': 'https://schema.org', '@type': 'CollectionPage', '@id': url + '#page',
                'name': titel, 'description': desc, 'url': url, 'inLanguage': 'de-DE',
                'mainEntity': liste}
    begriffe = {'@context': 'https://schema.org', '@type': 'DefinedTermSet',
                '@id': url + '#begriffe', 'name': 'Ägypten-Lexikon: Begriffe von A bis Z',
                'url': url, 'inLanguage': 'de',
                'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': b, 'description': t}
                                   for b, t, _, _ in BEGRIFFE]}
    seite = kopf + '<body>\n' + nav + main + rest
    seite = seite.replace('</body>', lds(sammlung, begriffe, crumb(
        ('Startseite', BASE + '/'), ('Ägypten-Lexikon', url))) + '</body>', 1)
    open('aegypten-lexikon.html', 'w', encoding='utf-8').write(seite)
    return 'aegypten-lexikon.html'


def sitemap():
    p = 'sitemap-de.xml'
    t = open(p, encoding='utf-8').read()
    neu = ['%s/%s/%s.html' % (BASE, ORDNER, e['slug']) for e in EINTRAEGE]
    fehlend = [u for u in neu if '<loc>%s</loc>' % u not in t]
    if not fehlend:
        return 0
    block = ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (u, STAND) for u in fehlend)
    anker = '<url><loc>%s/aegypten-lexikon.html</loc>' % BASE
    i = t.index(anker)
    j = t.index('</url>', i) + len('</url>')
    t = t[:j] + '\n' + block.rstrip('\n') + t[j:]
    open(p, 'w', encoding='utf-8').write(t)
    return len(fehlend)


if __name__ == '__main__':
    pruefen()
    for e in EINTRAEGE:
        print('geschrieben:', eintrag_seite(e))
    print('geschrieben:', hub_seite())
    print('Sitemap ergaenzt:', sitemap())
