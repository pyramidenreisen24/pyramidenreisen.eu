#!/usr/bin/env python3
"""Baut /hurghada-ausfluege.html als echte Zielseite (deutsch) nach der
Memnon-Bauanleitung. Inhalte nur aus eigenen Seiten."""
import json, re, html

daten = json.load(open('_build/hurghada-touren.json', encoding='utf-8'))
donor = open('touren-hurghada.html', encoding='utf-8').read()

GRUPPEN = [('inseln', 'Inseln und Bootstouren', 'bootstouren-inseln-hurghada.html'),
           ('kultur', 'Kairo, Luxor und Kultur', 'kultur-geschichte-hurghada.html'),
           ('wueste', 'Wüste, Quad und Reiten', 'wuestensafaris-hurghada.html'),
           ('tauchen', 'Tauchen und Schnorcheln', 'schnuppertauchen-hurghada.html'),
           ('privat', 'Privat buchbare Touren', 'private-ausfluege-aegypten.html'),
           ('pakete', 'Pakete aus mehreren Touren', 'pakete-hurghada.html')]

def titel(t):
    x = re.sub(r'\s*\|.*$', '', t)
    x = re.sub(r'\s*(ab\s*)?\d+([.,]\d+)?\s*€.*$', '', x).strip()
    return x

def preis(d):
    p = d.get('preis') or ''
    if not p: return ''
    try:
        v = float(p)
        return ('%.0f' % v) + ' €'
    except ValueError:
        return ''

def gruppe(name):
    return [d for d in daten if d.get('gruppe') == name]

# --- Gaestestimmen: vorhandene Karten uebernehmen, nichts umschreiben
figuren = re.findall(r'<figure class="review-card">.*?</figure>', donor, re.S)
# Fallback: aus gaestestimmen.html
if len(figuren) < 4:
    g = open('gaestestimmen.html', encoding='utf-8').read()
    figuren = re.findall(r'<figure class="review-card">.*?</figure>', g, re.S)
zitate = []
for f in figuren:
    if 'review-card' in f and f not in zitate:
        zitate.append(f)
    if len(zitate) == 4: break

out = []
out.append('<main class="container">')
out.append('<nav class="breadcrumb" aria-label="Brotkrumen"><a href="/">Startseite</a> › <span>Hurghada Ausflüge</span></nav>')
out.append('<h1>Welcher Ausflug ab Hurghada passt zu mir?</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Abholung in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay und Safaga. Diese Seite hilft bei der Entscheidung – die vollständige Liste mit Preis und Dauer steht auf <a href="/touren-hurghada.html">allen Touren ab Hurghada</a>.</p>')
out.append('''<div class="card">
<p>Hurghada ist unser Ausgangspunkt: Von hier fahren wir die Inseln im Roten Meer an, die Wüste hinter der Stadt, und die langen Tagestouren nach Kairo und Luxor. Abgeholt wird am Hotel, und zwar nicht nur in Hurghada selbst, sondern auch in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay und Safaga. Bezahlt wird erst vor Ort, nach der Tour.</p>
<p>Diese Seite hilft bei der Entscheidung: welche Art von Ausflug zu Ihnen passt, was sie kostet, wie lange Sie unterwegs sind und was Sie mitnehmen sollten. Die vollständige Liste aller Touren mit Preis und Dauer steht auf einer eigenen Seite; hier führen die sechs Gruppen dorthin, und was auf einer Tour enthalten ist, steht auf ihrer Tourseite.</p>
<p>Gebucht wird über WhatsApp: Sie schreiben uns Termin, Personenzahl und Hotel, wir bestätigen Abholzeit und Preis. Eine Anzahlung verlangen wir nicht.</p>
</div>''')

# Themennavigation
out.append('<nav class="card" aria-label="Themen"><h2>Themen auf dieser Seite</h2><ul style="columns:2;margin:0;padding-left:18px;line-height:1.8">')
for key, name, hub in GRUPPEN:
    n = len(gruppe(key))
    if n: out.append(f'<li><a href="#{key}">{name} ({n})</a></li>')
out.append('<li><a href="#abholung">Abholung am Hotel</a></li><li><a href="#planung">Planungshilfe</a></li><li><a href="#tipps">Tipps</a></li><li><a href="#fragen">Häufige Fragen</a></li></ul></nav>')

# Tourenlisten
TEXTE = {
 'inseln': ('Inseln und Bootstouren',
   'Die meisten Touren führen zu den Inseln und Sandbänken vor der Küste. Die meisten sind Gruppentouren mit Mittagessen an Bord, einige auch als privates Boot. Wer nur einen halben Tag möchte, nimmt das Glasbodenboot oder die zweistündige Fahrt zur Sandbank.',
   'bootstouren-inseln-hurghada.html', 'Alle Bootstouren und Inseln ab Hurghada'),
 'kultur': ('Kairo, Luxor und Kultur',
   'Nach Luxor sind es rund vier Stunden Fahrt pro Strecke, in die Hauptstadt mehr. Dafür stehen dort die großen Grab- und Tempelanlagen auf dem Programm. Es gibt Tagesfahrten und Varianten mit Flug; wer zwei Tage Zeit hat, kombiniert beide Ziele.',
   'kultur-geschichte-hurghada.html', 'Alle Kultur- und Geschichtstouren'),
 'wueste': ('Wüste, Quad und Reiten',
   'In die Wüste hinter Hurghada geht es mit Quad, Buggy, Jeep oder zu Pferd. Zwei Stunden Quad beginnen bei 25 € pro Person, die längeren Safari-Touren mit Beduinendorf und Abendessen kosten mehr. Kinder fahren als Beifahrer mit, bis vier Jahre frei.',
   'wuestensafaris-hurghada.html', 'Alle Wüstensafaris ab Hurghada'),
 'tauchen': ('Tauchen und Schnorcheln',
   'Für Taucher gibt es Schnuppertauchen und PADI-Kurse, für Schnorchler geführte Ausflüge zum Riff. Wer gar nicht ins Wasser will, sieht das Riff vom Glasbodenboot oder vom U-Boot aus.',
   'schnuppertauchen-hurghada.html', 'Tauchen und Schnorcheln ab Hurghada'),
 'privat': ('Privat buchbare Touren',
   'Einige Touren buchst du als ganze Gruppe: das private Speedboot, die private Mahmya-Tour, die Quad-Tour in Makadi Bay und die Stadtführung durch El Gouna. Bei diesen Touren zahlst du pro Boot oder pro Fahrzeug, nicht pro Person.',
   'private-ausfluege-aegypten.html', 'Alle privaten Ausflüge'),
 'pakete': ('Pakete aus mehreren Touren',
   'Fünf Pakete verbinden mehrere Erlebnisse in einem Angebot. Sie sind für Gäste gedacht, die in einer Woche mehrere Dinge sehen wollen, ohne jeden Tag einzeln zu buchen.',
   'touren-hurghada.html', 'Alle Touren mit Preis und Dauer'),
}
for key, name, hub in GRUPPEN:
    ds = gruppe(key)
    if not ds: continue
    t, text, ziel, linktext = TEXTE[key]
    out.append(f'<section class="card" id="{key}"><h2>{t}</h2>')
    out.append(f'<p>{text}</p>')
    out.append(f'<p>{len(ds)} Touren in dieser Gruppe. <a href="/{ziel}">{linktext}</a></p>')
    out.append('</section>')

# Abholung
out.append('''<section class="card" id="abholung"><h2>Abholung an Ihrem Hotel</h2>
<p>Wir holen Sie am Hotel ab und bringen Sie zurück. Die Abholung ist im Preis enthalten, ohne Transferzuschlag – auch außerhalb von Hurghada.</p>
<ul>
<li><strong>Hurghada:</strong> Abholung am Hotel, im Preis enthalten.</li>
<li><strong>El Gouna:</strong> rund 25 km nördlich von Hurghada, rund 35 Minuten zum Bootshafen, Abholung im Preis enthalten.</li>
<li><strong>Sahl Hasheesh:</strong> rund 30 km südlich von Hurghada, etwa 40 Minuten zum Bootshafen, Abholung im Preis enthalten.</li>
<li><strong>Soma Bay:</strong> rund 20 km südlich von Hurghada, rund 30 Minuten zum Bootshafen, Abholung im Preis enthalten.</li>
<li><strong>Safaga:</strong> rund 45 km südlich von Hurghada, rund 50 Minuten zum Bootshafen, Abholung im Preis enthalten.</li>
<li><strong>El Quseir und Port Ghalib:</strong> gut eine Stunde von Hurghada. Bei einzelnen Touren ist die Abholung dort im Preis enthalten, bei anderen kommt ein Transferzuschlag dazu – das steht auf der jeweiligen Tourseite.</li>
</ul>
<p>Die genaue Abholzeit hängt von Ihrem Hotel und der Reihenfolge der Abholungen ab. Sie bekommen sie am Vortag per WhatsApp bestätigt.</p>
</section>''')

# Planungsbloecke
out.append('''<section class="card" id="planung"><h2>Planungshilfe</h2>
<h3>Was kostet ein Ausflug ab Hurghada?</h3>
<p>Die günstigsten Touren beginnen bei 18 € pro Person, zum Beispiel die Stadtführung durch El Gouna. Die Bootstouren zu den Inseln liegen meist zwischen 25 € und 45 € pro Person, Abu Dabbab mit Schildkröten und Dugong bei 85 €. Nach Kairo und Luxor geht es ab 80 € bis 95 € pro Person, die Mehrtagestouren und Nilkreuzfahrten kosten entsprechend mehr. Der Preis jeder Tour steht auf ihrer Seite und noch einmal in der Anfragekarte.</p>
<h3>Privat oder in der Gruppe?</h3>
<p>Gruppentouren sind günstiger, weil die Kosten auf mehrere Gäste verteilt sind. Privat buchbar sind bei uns unter anderem das private Speedboot, die private Mahmya-Tour, die Quad-Tour in Makadi Bay und die Stadtführung durch El Gouna. Bei privaten Touren zahlen Sie pro Boot oder pro Fahrzeug, nicht pro Person.</p>
<h3>Luxor oder Kairo – was lohnt sich mehr?</h3>
<p>Luxor ist näher: rund vier Stunden Fahrt pro Strecke, dafür stehen das Tal der Könige und der Karnak-Tempel auf dem Programm. Kairo ist weiter, mit den Pyramiden von Gizeh und dem Großen Ägyptischen Museum. Wer nur einen Tag hat und zum ersten Mal in Ägypten ist, nimmt meist Kairo; wer schon einmal dort war, oft Luxor.</p>
<h3>Was passt in eine Urlaubswoche?</h3>
<p>Realistisch sind zwei bis drei Ausflüge pro Woche, wenn Sie dazwischen Strandtage wollen. Bewährt hat sich die Mischung: eine Bootstour zu einer Insel, ein Tag in der Wüste, und ein Kulturtag. Zwei lange Tagestouren hintereinander sind anstrengend, weil die Fahrten früh beginnen.</p>
<h3>Ausflüge mit Kindern</h3>
<p>Kurze Bootstouren mit Strandzeit funktionieren mit kleinen Kindern am besten, ebenso die Glasbodenboot-Tour, bei der niemand nass werden muss. Bei den Quadtouren fahren Kinder als Beifahrer mit; bis vier Jahre frei, ab fünf Jahren zum halben Preis. Bei den langen Fahrten nach Kairo und Luxor sitzen Kinder viele Stunden im Fahrzeug.</p>
<h3>Deutschsprachige Betreuung</h3>
<p>Wir sind ein Team in Hurghada und beraten Sie auf Deutsch. Für die Reiseleitung vor Ort gilt: Die Sprache wird bei der Buchung bestätigt, damit Sie vorher wissen, woran Sie sind.</p>
<h3>Vorher buchen oder vor Ort?</h3>
<p>Eine Anzahlung verlangen wir nicht, Sie können also auch kurzfristig buchen. Bei beliebten Terminen – Sonnenuntergang, Wochenenden, Feiertage – lohnt es sich trotzdem, ein bis zwei Tage vorher anzufragen. Stornieren können Sie kostenlos bis 48 Stunden vor der Abholung.</p>
</section>''')

# Tipps
out.append('''<section class="card" id="tipps"><h2>Tipps für Ihre Ausflüge</h2>
<ol>
<li>Buchen Sie die Bootstour auf den Anfang Ihres Urlaubs: Wenn das Wetter nicht mitspielt, bleibt Zeit für einen Ersatztermin.</li>
<li>Nehmen Sie mehr Wasser mit, als Sie denken. An Bord gibt es Getränke, in der Wüste nicht immer.</li>
<li>Für die Tempel in Luxor und Kairo: feste Schuhe, keine Badesachen. Der Boden ist heiß und uneben.</li>
<li>Riffschonende Sonnencreme benutzen, am besten gar keine direkt vor dem Schnorcheln, sondern ein Lycra-Shirt.</li>
<li>Bargeld für Extras mitnehmen: Fotos, Getränke auf der Insel, Trinkgeld. Bezahlt wird vor Ort.</li>
<li>Fragen Sie am Vortag noch einmal nach der Abholzeit, wenn Sie Ihr Handy gewechselt haben.</li>
<li>Wer empfindlich auf Bewegungen reagiert, nimmt für die Bootstour am Morgen etwas gegen Reiseübelkeit.</li>
</ol>
<h3>Packliste</h3>
<ul>
<li>Handtuch und Badekleidung</li>
<li>Krem mit hohem Lichtschutzfaktor und Kopfbedeckung</li>
<li>Wasserflasche</li>
<li>Bargeld in Euro oder ägyptischen Pfund</li>
<li>Kamera oder Handy, bei Bootstouren besser in einer wasserdichten Hülle</li>
<li>Leichte Jacke für die Rückfahrt am Abend</li>
<li>Für Kulturtouren: lange Hose, feste Schuhe</li>
</ul>
</section>''')

# Gaestestimmen
if zitate:
    out.append('<section class="card"><h2>Was Gäste geschrieben haben</h2><div class="review-grid review-grid-2">' + ''.join(zitate) + '</div><p><a href="/gaestestimmen.html">Alle Gästestimmen</a></p></section>')

# FAQ
FAQ = [
 ('Wie buche ich einen Ausflug ab Hurghada?',
  'Sie schreiben uns per WhatsApp Termin, Personenzahl und Hotel. Wir antworten mit Abholzeit und Preis. Eine Anzahlung ist nicht nötig, bezahlt wird vor Ort nach der Tour.'),
 ('Wird man vom Hotel abgeholt?',
  'Ja. Die Abholung am Hotel ist bei den meisten Touren im Preis enthalten, auch in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay und Safaga. Wo ein Zuschlag dazukommt, steht es auf der Tourseite.'),
 ('Wie bezahle ich?',
  'Bar vor Ort, in Euro oder ägyptischen Pfund. Eine Vorauszahlung verlangen wir nicht.'),
 ('Kann ich kostenlos stornieren?',
  'Mehr als 48 Stunden vor der Abholung kostenlos. Danach gelten die Stufen, die auf der Seite Stornierung und Rückerstattung stehen.'),
 ('Was passiert bei schlechtem Wetter?',
  'Kann ein Boot wegen Wind oder Wellen nicht fahren, verschieben wir die Tour auf einen anderen Tag. Kosten entstehen Ihnen dabei nicht.'),
 ('Welche Tour ist für Kinder geeignet?',
  'Kurze Bootstouren mit Strandzeit, das Glasbodenboot und die Quadtour als Beifahrer funktionieren gut. Kinder bis 4 Jahre fahren bei den meisten Touren frei, ab 5 Jahren zum halben Preis.'),
 ('Muss ich schwimmen können?',
  'Nein. Beim Schnorcheln gibt es Schwimmwesten und die Crew hilft beim Einstieg. Beim Glasbodenboot und beim U-Boot gehen Sie gar nicht ins Wasser.'),
 ('Wie lange dauern die Touren?',
  'Die kürzesten dauern rund zwei Stunden, die Bootstouren zu den Inseln sechs bis acht Stunden, die Fahrten nach Kairo und Luxor einen ganzen Tag mit früher Abfahrt. Die Dauer steht auf jeder Tourseite.'),
 ('Sprechen die Reiseleiter Deutsch?',
  'Wir beraten Sie auf Deutsch. Die Sprache der Reiseleitung vor Ort wird bei der Buchung bestätigt.'),
 ('Gibt es Rabatte für Gruppen und Familien?',
  'Für Gruppen ab sechs Personen rechnen wir einen Gruppenpreis aus. Sagen Sie uns bei der Anfrage die Personenzahl, dann nennen wir den Preis.'),
]
out.append('<section class="card" id="fragen"><h2>Häufige Fragen zu Ausflügen ab Hurghada</h2>')
for q, a in FAQ:
    out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
out.append('</section>')
out.append('</main>')

# --- Seite zusammensetzen: Kopf und Fuss von touren-hurghada, Inhalt ersetzen
pre = donor[:donor.find('<main')]
suf = donor[donor.find('</main>') + len('</main>'):]
url = 'https://pyramidenreisen.eu/hurghada-ausfluege.html'
title = 'Welcher Ausflug ab Hurghada passt zu mir? Entscheidungshilfe 2027'
desc = 'Welcher Ausflug ab Hurghada passt zu Ihnen? Abholgebiete, Kosten, Privat oder Gruppe, Luxor oder Kairo, Tipps und häufige Fragen, dazu der Weg zur passenden Tour.'
def sub1(pat, rep, s):
    new, n = re.subn(pat, rep, s, count=1, flags=re.S)
    return new
pre = sub1(r'<title>.*?</title>', f'<title>{title}</title>', pre)
pre = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
pre = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', pre)
pre = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', pre)
pre = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
pre = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', pre)
pre = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', pre)
pre = pre.replace('</head>', f'<link rel="alternate" hreflang="de" href="{url}">\n<link rel="alternate" hreflang="x-default" href="{url}">\n</head>')
page = pre + '\n'.join(out) + suf
open('hurghada-ausfluege.html', 'w', encoding='utf-8').write(page)
woerter = len(re.sub(r'<[^>]+>', ' ', '\n'.join(out)).split())
print("geschrieben:", len(page), "Bytes |", woerter, "Woerter | Zitate:", len(zitate))
