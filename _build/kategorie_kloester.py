#!/usr/bin/env python3
"""Deutsche Kategorieseite Kloester und Tempel ab Hurghada."""
import re, json

donor = open('kultur-geschichte-hurghada.html', encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/kloester-und-tempel-hurghada.html'
TITEL = 'Klöster und Tempel ab Hurghada: Antonius, Paulus und Dendera'
DESC = ('Klöster St. Antonius und St. Paulus und der Hathor-Tempel von Dendera ab Hurghada: '
        'zwei Tagesausflüge mit Reiseleiter, Dauer, Preise und was sie unterscheidet.')

pre = donor[:donor.find('<main')]
suf = donor[donor.find('</main>') + len('</main>'):]

def s1(pat, rep, s):
    n = re.sub(pat, rep, s, count=1)
    assert n != s, pat
    return n

pre = s1(r'<title>.*?</title>', f'<title>{TITEL}</title>', pre)
pre = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', pre)
pre = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', pre)
pre = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITEL}">', pre)
pre = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', pre)
pre = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', pre)
pre = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', pre)
pre = pre.replace('</head>',
                  f'<link rel="alternate" hreflang="de" href="{URL}">\n'
                  f'<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/excursie-manastiri-si-temple-hurghada.html">\n'
                  f'<link rel="alternate" hreflang="x-default" href="{URL}">\n</head>')

# JSON-LD neu aufbauen
graph = None
for blk in re.findall(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', donor, re.S):
    try:
        d = json.loads(blk[1])
    except Exception:
        continue
    if isinstance(d, dict) and '@graph' in d:
        graph = d
        alt_block = blk[0] + blk[1] + blk[2]
        break
assert graph
behalten = []
for n in graph['@graph']:
    t = n.get('@type')
    if t in ('Organization', 'WebSite', 'TouristDestination'):
        behalten.append(n)
    elif t == 'TouristTrip' and (n.get('name', '').startswith('Klöster St. Antonius') or n.get('name', '').startswith('Dendera Tempel')):
        behalten.append(n)
neu = {'@context': 'https://schema.org', '@graph': behalten + [
    {'@type': 'CollectionPage', '@id': URL + '#page', 'url': URL, 'name': 'Klöster und Tempel ab Hurghada',
     'description': DESC, 'inLanguage': 'de', 'isPartOf': {'@id': 'https://pyramidenreisen.eu/#website'}},
    {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Start', 'item': 'https://pyramidenreisen.eu/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Kultur & Geschichte', 'item': 'https://pyramidenreisen.eu/kultur-geschichte-hurghada.html'},
        {'@type': 'ListItem', 'position': 3, 'name': 'Klöster und Tempel', 'item': URL}]},
    {'@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': 'Wie lange dauern die Ausflüge?',
         'acceptedAnswer': {'@type': 'Answer', 'text': 'Die Klöster dauern etwa 11 Stunden, Dendera etwa 8 Stunden. Beides sind Tagesausflüge mit Abholung am Hotel.'}},
        {'@type': 'Question', 'name': 'Ist ein Reiseleiter dabei?',
         'acceptedAnswer': {'@type': 'Answer', 'text': 'Ja, beide Touren sind mit Reiseleiter. Die Sprache wird bei der Buchung bestätigt.'}},
        {'@type': 'Question', 'name': 'Kann man beide an einem Tag machen?',
         'acceptedAnswer': {'@type': 'Answer', 'text': 'Nein. Beide Ziele sind eigene Tagesausflüge, die den ganzen Tag füllen.'}}]}]}
pre = pre.replace(alt_block, '<script type="application/ld+json">\n' + json.dumps(neu, ensure_ascii=False, indent=2) + '\n</script>')

out = ['<main class="container">']
out.append('<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Start</a></li>'
           '<li><a href="/kultur-geschichte-hurghada.html">Kultur &amp; Geschichte</a></li>'
           '<li aria-current="page">Klöster und Tempel</li></ol></nav>')
out.append('<h1>Klöster und Tempel ab Hurghada</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Zwei Ziele, die fast niemand auf der Liste hat: die Klöster St. Antonius und St. Paulus in der Wüste, '
           'der älteste Klosterort Ägyptens, und der Hathor-Tempel in Dendera mit den Reliefs an der Decke. Beide sind Tagesausflüge mit Reiseleiter, '
           'und beide sind Orte, durch die man nicht einfach durchläuft.</p>')
out.append('''<div class="card"><h2>Die Touren</h2>
<div class="tcard-wrap"><a class="tcard" href="/kloester-antonius-paulus-hurghada.html">
<picture><img srcset="/images/kloester-antonius-paulus/hero-480.webp 480w, /images/kloester-antonius-paulus/hero-720.webp 720w, /images/kloester-antonius-paulus/hero-960.webp 960w" sizes="(max-width: 700px) 340px, 480px" src="/images/kloester-antonius-paulus/hero.jpg" alt="Klöster St. Antonius und St. Paulus ab Hurghada" loading="lazy" width="960" height="640" decoding="async"></picture>
<div class="tcard-b"><span class="tcard-badge">Hoteltransfer</span><h3>Klöster St. Antonius und St. Paulus</h3><p>ab 50 € pro Person · ca. 11 Std</p></div>
</a></div>
<div class="tcard-wrap"><a class="tcard" href="/dendera-tempel-hurghada.html">
<picture><img srcset="/images/dendera-tempel-hurghada/dendera-dach-480.webp 480w" sizes="(max-width: 700px) 340px, 480px" src="/images/dendera-tempel-hurghada/dendera-dach.webp" alt="Hathor-Tempel von Dendera" loading="lazy" width="760" height="500" decoding="async"></picture>
<div class="tcard-b"><span class="tcard-badge">Hoteltransfer</span><h3>Dendera Tempel – der Hathor-Tempel am Nil</h3><p>ab 70 € pro Person · ca. 8 Std</p></div>
</a></div>
<p style="font-size:.92rem;color:#4a627b">Die Preise sind pro Person und stehen mit allem, was enthalten ist, auf der jeweiligen Tour-Seite.</p></div>''')
out.append('''<div class="card"><h2>Was die beiden unterscheidet</h2>
<ul>
<li><strong>Klöster:</strong> Der Tag führt in die Wüste östlich von Hurghada, zu zwei Klöstern, die im vierten Jahrhundert gegründet wurden. Es geht um Geschichte, um die Bibliothek und um die Ruhe des Ortes. Der Tag ist lang, weil die Fahrt weit ist.</li>
<li><strong>Dendera:</strong> Der Tempel der Göttin Hathor am Nil, mit Reliefs an der Decke und dem Dach, auf das man hinaufsteigen kann. Kürzer als die Klöster, und näher an Hurghada.</li>
</ul>
<p>Wer Ägypten nicht nur als Strand erleben will, findet hier die zwei ruhigsten Ziele der Region: keine Menschenschlangen, keine Show, sondern Orte, die ihren Alltag behalten haben.</p></div>''')
out.append('''<div class="card"><h2>Gruppen und Familien</h2>
<p>Für größere Gruppen und Familien rechnen wir einen Gruppenpreis aus. Sagen Sie uns bei der Anfrage, wie viele Personen mitkommen, dann nennen wir Ihnen den Preis für Ihre Gruppe.</p>
<p>Beide Touren holen Sie am Hotel ab. Die Abholzeit bestätigen wir mit der Buchung, weil sie davon abhängt, wo Sie wohnen.</p></div>''')
out.append('''<div class="card"><h2>Häufige Fragen</h2>
<details><summary>Wie lange dauern die Ausflüge?</summary><p>Die Klöster dauern etwa 11 Stunden, Dendera etwa 8 Stunden. Beides sind Tagesausflüge mit Abholung am Hotel.</p></details>
<details><summary>Ist ein Reiseleiter dabei?</summary><p>Ja, beide Touren sind mit Reiseleiter. Die Sprache wird bei der Buchung bestätigt.</p></details>
<details><summary>Kann man beide an einem Tag machen?</summary><p>Nein. Beide Ziele sind eigene Tagesausflüge, die den ganzen Tag füllen.</p></details>
</div>''')
out.append('<div class="card"><p>Diese Seite gehört zur Gruppe <a href="/kultur-geschichte-hurghada.html">Kultur &amp; Geschichte</a>. '
           'Andere Kategorien derselben Gruppe: <a href="/luxor-ausfluege-hurghada.html">Luxor ab Hurghada</a> · '
           '<a href="/kairo-ausfluege-hurghada.html">Kairo ab Hurghada</a>.</p></div>')
out.append('</main>')

seite = pre + '\n'.join(out) + suf
teile = ['<a href="/" hreflang="de" lang="de" aria-current="true">DE</a>',
         '<a href="/en/" hreflang="en" lang="en">EN</a>',
         '<a href="/fr/" hreflang="fr" lang="fr">FR</a>',
         '<a href="/hu/" hreflang="hu" lang="hu">HU</a>',
         '<a href="/nl/" hreflang="nl" lang="nl">NL</a>',
         '<a href="/pl/" hreflang="pl" lang="pl">PL</a>',
         '<a href="/ro/excursie-manastiri-si-temple-hurghada.html" hreflang="ro" lang="ro">RO</a>',
         '<a href="/sv/" hreflang="sv" lang="sv">SV</a>']
bar = '<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">' + ''.join(teile) + '</div></nav>'
seite = re.sub(r'<nav class="tr-langbar".*?</nav>', bar, seite, flags=re.S, count=1)
open('kloester-und-tempel-hurghada.html', 'w', encoding='utf-8').write(seite)
print('geschrieben: kloester-und-tempel-hurghada.html')
