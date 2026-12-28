#!/usr/bin/env python3
"""Deutsche Seite: privates Boot ab Marsa Alam (drei Routen, Preise von marsaalamtours.com)."""
import re

vorlage = open('private-boot-hurghada.html', encoding='utf-8').read()
mstart = vorlage.find('<div class="card booking-request"')
mform = vorlage.find('</form>', mstart)
mend = vorlage.find('<div class="card"', mform)
BLOCK = vorlage[mstart:mend]
URL = 'https://pyramidenreisen.eu/privates-boot-marsa-alam.html'
TITEL = 'Privates Boot ab Marsa Alam: drei Routen, ein Boot für Sie'
DESC = ('Privates Boot ab Marsa Alam für Ihre Gruppe: Dolphin House 1.100 €, Hamata 1.301 €, Sataya 1.400 € pro Boot. '
        'Abfahrt vom Hafen, Transfer vom Hotel.')

pre = vorlage[:vorlage.find('<main')]
suf = vorlage[vorlage.find('</main>') + len('</main>'):]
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
pre = pre.replace('</head>', f'<link rel="alternate" hreflang="de" href="{URL}">\n</head>')

blk = BLOCK
blk = re.sub(r'data-tour="[^"]*"', 'data-tour="Privates Boot ab Marsa Alam: drei Routen, ein Boot für Sie"', blk)
blk = re.sub(r'data-preis="[^"]*"', 'data-preis="1100"', blk)
blk = re.sub(r'<strong>\d+ €</strong>', '<strong>1.100 €</strong>', blk)
blk = re.sub(r'\s*<p class="br-kind">[^<]*</p>', '', blk)
blk = re.sub(r'\s*data-kind="[^"]*"', '', blk)

out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Brotkrumen"><a href="/">Start</a> › <a href="/marsa-alam-ausfluege.html">Marsa Alam</a> › <span>Privates Boot</span></nav>')
out.append('<h1>Privates Boot ab Marsa Alam</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Ein Boot nur für Ihre Gruppe, ab dem Hafen bei Marsa Alam. Sie fahren dorthin, wo die Gruppe hinwill, '
           'und niemand sonst ist an Bord. Drei Routen stehen zur Wahl, alle mit Kapitän, Crew und Transfer vom Hotel.</p>')
out.append('''<div class="card"><h2>Die drei Routen</h2>
<table>
<thead><tr><th>Route</th><th>Dauer</th><th>Preis</th></tr></thead>
<tbody>
<tr><td>Dolphin House (Shaab Samadai)</td><td data-label="Dauer">ca. 8 Std</td><td data-label="Preis">1.100 € pro Boot</td></tr>
<tr><td>Hamata-Inseln</td><td data-label="Dauer">ca. 8 Std</td><td data-label="Preis">1.301 € pro Boot</td></tr>
<tr><td>Sataya-Delfinriff</td><td data-label="Dauer">ca. 13 Std</td><td data-label="Preis">1.400 € pro Boot</td></tr>
</tbody></table>
<p style="font-size:.92rem;color:#4a627b">Preise pro Boot, nicht pro Person, und ohne die 5 USD Nationalparkgebühr pro Person, die am Hamata-Eingang dazukommt. '
           'Was auf jeder Route enthalten ist, steht unten.</p></div>''')
out.append('''<div class="card"><h2>Was auf allen drei Routen dabei ist</h2>
<ul>
<li>Abholung am Hotel in Marsa Alam und Fahrt zum Hafen, mit Rückfahrt.</li>
<li>Das Boot mit Kapitän und Crew, nur für Ihre Gruppe.</li>
<li>Schnorchelausrüstung an Bord.</li>
<li>Mittagessen an Bord, Wasser und Softdrinks.</li>
<li>Zwei bis drei Schnorchelstopps, je nach Route.</li>
</ul>
<p>Die Hamata-Route enthält zusätzlich zwei Stunden Angeln am Morgen. Für den Nationalpark Hamata kommt eine Gebühr von 5 USD pro Person am Eingang dazu.</p></div>''')
out.append('''<div class="card"><h2>Welche Route für wen</h2>
<ul>
<li><strong>Dolphin House:</strong> die kürzeste der drei, gut mit Kindern, und die günstigste. Delfine sind dort regelmäßig, aber nie garantiert.</li>
<li><strong>Hamata:</strong> drei Inseln im Nationalpark, flaches Wasser, weiße Strände, und wer will, angelt am Morgen mit.</li>
<li><strong>Sataya:</strong> der lange Tag. Ein Riff weit draußen, an dem sich große Delfingruppen sammeln. Für Gäste, die früh aufstehen und viel Zeit auf dem Wasser verbringen wollen.</li>
</ul></div>''')
out.append(blk.rstrip())
out.append('''<div class="card"><h2>Häufige Fragen</h2>
<details><summary>Gilt der Preis pro Person oder pro Boot?</summary><p>Pro Boot. Sie zahlen einmal für die Gruppe, unabhängig davon, wie viele mitkommen, solange das Boot für Ihre Gruppengröße zugelassen ist.</p></details>
<details><summary>Wie viele Personen passen auf das Boot?</summary><p>Das hängt von der Gruppengröße ab, die Sie anfragen. Schreiben Sie uns die Personenzahl, dann bestätigen wir das passende Boot.</p></details>
<details><summary>Kann man die Route ändern?</summary><p>Der Kapitän entscheidet am Tag nach Wind und Wetter. Wenn eine Route nicht geht, sagt er es vor der Abfahrt, und wir sprechen die Alternative mit Ihnen ab.</p></details>
<details><summary>Sind Delfine garantiert?</summary><p>Nein. Die Tiere leben frei im Meer, und niemand kann sie versprechen. Auf der Sataya-Route sind die Gruppen groß, auf Dolphin House kleiner.</p></details>
</div>''')
out.append('<div class="card"><h2>Fragen?</h2><p>Schreiben Sie uns auf WhatsApp. Wir antworten auf Deutsch.</p>'
           '<p>WhatsApp: +20 102 613 4719<br>Rund um die Uhr (ägyptische Zeit).</p></div>')
out.append('<div class="card"><h2>Das passt auch dazu</h2><ul class="clean">'
           '<li><a href="/marsa-alam-ausfluege.html">Alle Ausflüge ab Marsa Alam</a></li>'
           '<li><a href="/hochseeangeln-marsa-alam.html">Hochseeangeln ab Marsa Alam</a></li>'
           '<li><a href="/sataya-delfinriff-marsa-alam.html">Sataya-Delfinriff als Gruppentour</a></li>'
           '<li><a href="/hamata-inseln-marsa-alam.html">Hamata-Inseln als Gruppentour</a></li></ul></div>')
out.append('</main>')
open('privates-boot-marsa-alam.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print('geschrieben: privates-boot-marsa-alam.html')
