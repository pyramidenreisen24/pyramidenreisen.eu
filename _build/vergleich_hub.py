#!/usr/bin/env python3
"""Baut vergleiche.html: eine Eingangsseite für alle Vergleiche der Website.

Jeder Eintrag verlinkt eine Seite, die es schon gibt. Es wird kein neuer
Inhalt über die Touren geschrieben, nur eingeordnet, wann welcher Vergleich
hilft. Die Saetze stammen aus den Seiten selbst (Einordnung, Meta-Beschreibung,
Uebersicht der Ratgeber).
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'
VORLAGE = 'memnonkolosse.html'

GRUPPEN = [
    ('Inseln und Bootstage', [
        ('/ratgeber/orange-bay-oder-mahmya-2027.html', 'Orange Bay oder Mahmya',
         'Wenn Sie zwischen den zwei bekanntesten Bootstagen schwanken: Gruppentour gegen privates Boot, mit Ablauf und Abrechnung.'),
        ('/ratgeber/hurghada-inseln-vergleich-2027.html', 'Hurghada Inseln im Vergleich',
         'Wenn die Insel noch offen ist: zwölf Inseln und Sandbänke mit Dauer, Preisen und der Frage, welcher Tag zu wem passt.'),
        ('/ratgeber/schnorcheln-in-hurghada-2027.html', 'Schnorcheln in Hurghada',
         'Wenn Sie zwischen Bootstour, Strandriff und Tagesausflug wählen: drei Wege zum Riff, mit allem, was drin ist.'),
        ('/ratgeber/inseltour-mit-kindern-hurghada-2027.html', 'Inseltour mit Kindern',
         'Wenn Kinder mitfahren: kurze Fahrt, flaches Wasser und Kinderpreise ab 15 Euro.'),
        ('/ratgeber/schnorchelstopps-inseltour-2027.html', 'Schnorcheln beim Inseltag',
         'Wenn das Riff wichtiger ist als die Insel: welche Tour wirklich am Riff hält und wie viele Stopps sie nennt.'),
        ('/ratgeber/privates-speedboot-oder-gruppenboot-2027.html', 'Privates Boot oder Gruppenboot',
         'Wenn Sie überlegen, ob sich ein eigenes Boot lohnt: was eine Gruppenfahrt leistet und was ein eigenes Boot kostet.'),
        ('/ratgeber/riff-ohne-nass-zu-werden-2027.html', 'Riff ohne nass zu werden',
         'Wenn niemand ins Wasser will: Glasbodenboot gegen U-Boot, zwei Touren für denselben Wunsch.'),
    ]),
    ('Wüste und Quad', [
        ('/ratgeber/buggy-oder-quad-hurghada.html', 'Buggy oder Quad',
         'Wenn Sie nur eine Wüstenfahrt machen wollen: zwei Stunden Fahrgefühl gegen einen halben Tag draußen.'),
        ('/ratgeber/wuestentour-hurghada-quad-buggy-jeep.html', 'Wüstentour: Quad, Buggy oder Jeep',
         'Wenn Sie zwischen drei Fahrzeugen wählen: welcher Ausflug zu wem passt, mit Preisen.'),
        ('/quad-makadi-bay-sunset-oder-vormittag-vergleich.html', 'Quad Makadi: Sunset oder Vormittag',
         'Wenn nur der Termin offen ist: der Vormittag ist ruhiger, der Sonnenuntergang spektakulärer.'),
    ]),
    ('Reiten', [
        ('/ratgeber/reiten-hurghada-strand-oder-wueste.html', 'Reiten: Strand oder Wüste',
         'Wenn Sie reiten wollen und die Strecke wählen: zwei Stunden, ab 25 Euro, die Strecke entscheiden Sie vor Ort.'),
    ]),
    ('Nil und Kultur', [
        ('/ratgeber/nilkreuzfahrt-oder-landreise.html', 'Nilkreuzfahrt oder Landreise',
         'Wenn Sie überlegen, ob drei Nächte auf dem Schiff oder Tagesausflüge ab Hurghada besser zu Ihrem Urlaub passen.'),
        ('/ratgeber/kairo-ab-hurghada-flug-oder-bus.html', 'Kairo: Flug oder Bus',
         'Wenn Sie den Kairo-Tag planen: 450 Kilometer Straße gegen eine Stunde Flug, und was das für den Tag bedeutet.'),
    ]),
    ('Buchen', [
        ('/ratgeber/hotel-reiseleitung-oder-online-buchen.html', 'Reiseleitung, Strandverkäufer oder direkt buchen',
         'Wenn Sie wissen wollen, wo Sie buchen und wann Sie zahlen: was die drei Wege leisten und wann welcher der bessere ist.'),
    ]),
]

STIL = '''<style>
.hub-group{margin:0 0 6px}
.hub-group h2{font-size:1.08rem;color:#023e8a;margin:0 0 8px;letter-spacing:.01em}
.hub-list{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:760px){.hub-list{grid-template-columns:1fr}}
a.hub-item{display:block;text-decoration:none;border:1px solid #e3ecf5;border-radius:12px;padding:14px 16px;background:#fff}
a.hub-item:hover{border-color:#bcd7e8;background:#f7fbfd}
a.hub-item b{display:block;color:#023e8a;font-size:1rem;line-height:1.35;margin:0 0 4px}
a.hub-item span{display:block;color:#40596b;font-size:.92rem;line-height:1.6}
.az{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0}
</style>
'''


def schale():
    h = open(VORLAGE, encoding='utf-8').read()
    kopf = h[:h.index('<body>')]
    nav = h[h.index('<div class="tr-brandbar">'):h.index('<main')]
    nav = re.sub(r'(?s)<nav class="tr-langbar".*?</nav>\s*', '', nav)
    start = open('index.html', encoding='utf-8').read()
    nav = re.sub(r'(?s)<nav class="tr-nav">.*?</nav>', re.search(r'(?s)<nav class="tr-nav">.*?</nav>', start).group(0), nav, count=1)
    rest = h[h.index('</main>'):]
    rest = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', rest)
    return kopf, nav, rest


def kopf_anpassen(kopf, titel, desc, url):
    kopf = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, kopf, flags=re.S)
    kopf = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc, kopf)
    kopf = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, kopf)
    kopf = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, kopf)
    kopf = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, kopf)
    kopf = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc, kopf)
    kopf = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, kopf)
    kopf = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % desc, kopf)
    kopf = re.sub(r'\s*<link rel="alternate" hreflang="(en|ro|fr|hu|sv|nl|pl)"[^>]*>', '', kopf)
    kopf = re.sub(r'<link rel="alternate" hreflang="de" href="[^"]*">', '<link rel="alternate" hreflang="de" href="%s">' % url, kopf)
    kopf = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', '<link rel="alternate" hreflang="x-default" href="%s">' % url, kopf)
    kopf = re.sub(r'\s*<meta property="og:image[^>]*>', '', kopf)
    kopf = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', kopf)
    kopf = kopf.replace('</head>', STIL + '</head>')
    return kopf


def lds(*objekte):
    return ''.join('<script type="application/ld+json">%s</script>\n'
                   % json.dumps(o, ensure_ascii=False) for o in objekte)


def baue():
    url = BASE + '/vergleiche.html'
    titel = 'Vergleiche: welche Tour zu Ihnen passt'
    desc = ('Alle Vergleiche auf einer Seite: Inseln, Boote, Wüste, Reiten, Nil und Buchen. '
            'Jeder Vergleich sagt, wann welche Variante die bessere ist.')
    kopf0, nav, rest = schale()
    kopf = kopf_anpassen(kopf0, titel, desc, url)

    gruppen = ''
    for name, eintraege in GRUPPEN:
        items = '\n'.join('<a class="hub-item" href="%s"><b>%s</b><span>%s</span></a>' % e
                          for e in eintraege)
        gruppen += '<div class="card hub-group">\n<h2>%s</h2>\n<div class="hub-list">\n%s\n</div>\n</div>\n\n' % (name, items)

    anzahl = sum(len(e) for _, e in GRUPPEN)

    main = f'''<main class="container">

<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li aria-current="page">Vergleiche</li>
</ol>
</nav>

<h1>Vergleiche: welche Tour zu Ihnen passt</h1>

<div class="card">
<p>Hier stehen alle Vergleiche dieser Website an einer Stelle, {anzahl} an der Zahl. Jeder Vergleich nimmt zwei oder mehr Möglichkeiten auseinander, die sich ähnlich anhören: zwei Inseln, zwei Boote, zwei Tageszeiten, zwei Arten zu buchen. Wer schon weiß, welche Tour er will, findet sie über die Themenseiten. Wer zwischen zwei Möglichkeiten steht, findet hier die Entscheidung.</p>
<p>Die Vergleiche stützen sich auf unsere eigenen Tourseiten: Dauer, Ablauf, was im Preis steckt und was nicht. Die Preise sind die Preise der Tourseiten, Stand Dezember 2026.</p>
</div>

{gruppen}<div class="card">
<h2>Wo die Vergleiche herkommen</h2>
<p>Jeder Vergleich verlinkt auf eine Seite, die es schon gibt. Wenn Sie direkt weiterwollen:</p>
<p><a href="/ratgeber/">Alle Ratgeber</a> &middot; <a href="/touren-hurghada.html">Alle Touren ab Hurghada</a> &middot; <a href="/preise.html">Preisliste</a> &middot; <a href="/haeufige-fragen.html">Häufige Fragen</a></p>
<p>Wenn ein Vergleich fehlt, den Sie brauchen, schreiben Sie uns; wir nehmen ihn auf, sobald er belegbar ist.</p>
</div>

'''

    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Vergleiche", "item": url}]}
    liste = []
    pos = 1
    for _, eintraege in GRUPPEN:
        for pfad, name, _t in eintraege:
            liste.append({"@type": "ListItem", "position": pos, "name": name, "url": BASE + pfad})
            pos += 1
    page = {"@context": "https://schema.org", "@type": "CollectionPage",
            "name": titel, "description": desc, "url": url,
            "inLanguage": "de", "isPartOf": {"@type": "WebSite", "name": "Pyramiden Reisen EU", "url": BASE + "/"},
            "mainEntity": {"@type": "ItemList", "numberOfItems": anzahl, "itemListElement": liste}}

    seite = kopf + '<body>\n' + nav + main + rest
    seite = seite.replace('</body>', lds(crumb, page) + '</body>', 1)
    open('vergleiche.html', 'w', encoding='utf-8').write(seite)
    return anzahl


if __name__ == '__main__':
    print('geschrieben: vergleiche.html, Eintraege:', baue())
