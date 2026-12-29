# Niederlaendische Fassung des Bootstouren-Hubs.
# Regel (b): nur Touren, die es auf Niederlaendisch gibt. Titel aus den vorhandenen
# Seiten, Preise und Dauer aus der deutschen Hub-Seite, weil die gelten.
import re, glob
import hub_sprachen

schale = open('nl/index.html', encoding='utf-8').read()
kopf = schale[:schale.find('<main class="container">')]
fuss = schale[schale.find('</main>') + len('</main>'):]

# Rueckverweise de -> nl
rueck = {}
for f in glob.glob('nl/**/*.html', recursive=True):
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'<link rel="alternate" hreflang="de" href="https://pyramidenreisen\.eu(/[^"]*)"', t):
        rueck.setdefault(m.group(1), f)

quelle = open('bootstouren-inseln-hurghada.html', encoding='utf-8').read()
rows = re.findall(r'<tr>(.*?)</tr>', quelle, re.S)

DAUER = {'nach Wunsch': 'in overleg', 'Dauer nach Wunsch': 'in overleg', '—': '—'}
def dauer(t):
    t = t.strip()
    if t in DAUER: return DAUER[t]
    t = t.replace('ca. ', 'ca. ').replace('Std', 'uur')
    return t
def preis(t):
    t = re.sub(r'\s+', ' ', t).strip()
    t = t.replace('ab ', 'vanaf ').replace('p. P.', 'p.p.').replace('pro Boot', 'per boot').replace('pro Person', 'p.p.').replace('Kind', 'kind')
    return t
def art(t):
    return {'Gruppe': 'groep', 'privat': 'privé', 'privat buchbar': 'privé', '—': '—'}.get(t.strip(), t.strip())
def mittag(t):
    return {'an Bord': 'aan boord', 'Menü an Bord': 'menu aan boord', 'Buffet': 'buffet',
            'Buffet an Bord': 'buffet aan boord',
            'Buffet auf der Insel': 'buffetmiddag op het eiland',
            'Buffet im Inselrestaurant': 'buffet in het eilandrestaurant',
            'Lunch an Bord': 'lunch aan boord', 'Mittagessen': 'lunch',
            'nein': 'nee', '—': '—'}.get(t.strip(), t.strip())
def abholung(t):
    return {'Hotel': 'hotel', 'hotel': 'hotel', 'auf Anfrage': 'op aanvraag', '—': '—'}.get(t.strip(), t.strip())

def label(titel, liste, quelle):
    """Deutscher Zeilentitel -> Titel in der Zielsprache. Fehlt die Uebersetzung,
    ist der deutsche Hub geaendert worden: dann abbrechen statt Deutsch zu schreiben."""
    if titel not in liste:
        raise SystemExit("keine Uebersetzung fuer die Zeile %r (%s)" % (titel, quelle))
    return liste[titel]

LABEL = {'Mahmya, Gruppenboot': 'Mahmya, groepboot', 'Mahmya, privates Boot': 'Mahmya, privé boot',
         'Giftun, Speedboot': 'Giftun, speedboot', 'Delfin, Speedboot': 'Dolfijn, speedboot',
         'Glasbodenboot': 'Glasbodem boot', 'Private Bootstour': 'Privé-boot',
         'Submarine und Magawish': 'Submarine en Magawish', 'Delfin Tour': 'Dolfijntocht',
         'Katamaran El Gouna': 'Catamaran El Gouna', 'Angeln': 'Vissen', 'Speedboot': 'Speedboot',
         'White Island': 'White Island',
         'Orange Bay': 'Orange Bay',
         'Hula Hula Island': 'Hula Hula Island',
         'Paradise Island': 'Paradise Island',
         'Utopia Island': 'Utopia Island',
         'Magawish Island': 'Magawish Island',
         'Eden Island': 'Eden Island',
         'Amwaj Island': 'Amwaj Island',
         'Ozirea Island': 'Ozirea Island',
         'Waves Island': 'Waves Island',
         'Sharm El Naga': 'Sharm El Naga',
         'Abu Dabbab': 'Abu Dabbab'}

zeilen = []
for r in rows[1:]:
    zellen = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', z)).strip() for z in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
    link = re.search(r'<a href="(/[^"]+)"', r)
    if not link or len(zellen) < 6: continue
    de = link.group(1)
    nl = rueck.get(de)
    if not nl: continue
    titel = label(zellen[0], LABEL, '_build/hub_nl.py')
    zeilen.append('<tr><td data-label="Tour"><a href="/%s">%s</a></td><td data-label="Duur">%s</td>'
                  '<td data-label="Groep of privé">%s</td><td data-label="Prijs">%s</td>'
                  '<td data-label="Lunch">%s</td><td data-label="Ophalen">%s</td></tr>'
                  % (nl, titel, dauer(zellen[1]), art(zellen[2]), preis(zellen[3]), mittag(zellen[4]), abholung(zellen[5])))

main = '''<main class="container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/nl/">Home</a></li><li aria-current="page">Boottochten Hurghada</li></ol></nav>
<h1>Boottochten en eilandtrips vanuit Hurghada</h1>
<p class="tr-trust-lead">Nederlandstalige begeleiding, betaling ter plaatse, geen aanbetaling.</p>
<ul class="tr-trust"><li>Toeristische vergunning nr. 2466</li><li>8 talen</li><li>Betalen op locatie</li><li>Ophalen bij het hotel inbegrepen</li></ul>
<p>Van de witte zandbank White Island tot de lagune van Orange Bay: hier staan de boottochten naast elkaar die wij vanuit Hurghada aanbieden, met duur, prijs en wat erbij inbegrepen is. Elke trip begint met ophalen bij je hotel, je betaalt pas ter plaatse.</p>
<div class="cta-box"><a class="cta-wa" href="https://wa.me/201281758065?text=Hallo%2C%20ik%20heb%20een%20vraag%20over%20een%20boottocht%20vanuit%20Hurghada." target="_blank" rel="noopener noreferrer"><img decoding="async" loading="lazy" class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Vraag het ons zonder verplichting</a></div>
<h2>Alle boottochten naast elkaar</h2>
<table><thead><tr><th>Tour</th><th>Duur</th><th>Groep of privé</th><th>Prijs</th><th>Lunch</th><th>Ophalen</th></tr></thead>
<tbody>
''' + '\n'.join(zeilen) + '''
</tbody></table>
<h2>Veelgestelde vragen</h2>
<h3>Welke boottocht is geschikt voor kinderen?</h3>
<p>Kort en zonder zeeziekte is de glasbodem boot met twee uur varen. Voor een hele dag op het strand zijn Paradise Island en Magawish het rustigst, omdat de boot daar direct aan het zand aanlegt.</p>
<h3>Wat kost een privé speedboot in Hurghada?</h3>
<p>Een privé speedboot begint bij 25 € per persoon, de duur in overleg. Een hele dag met eigen boot kost 340 € per boot. Daarbij zijn kapitein, brandstof en hoteltransfer inbegrepen.</p>
<h3>Hoe lang duren de boottochten?</h3>
<p>Van twee uur met de glasbodem boot tot een hele dag van acht uur bij Paradise Island en Eden Island. De eilandtrips starten 's ochtends tussen acht en negen uur en zijn aan het eind van de middag terug.</p>
<h3>Hoe boek ik?</h3>
<p>Kies de tour, vul op de tourpagina de datum, het aantal personen en je hotel in en verstuur de aanvraag. Wij bevestigen de ophaaltijd; betaald wordt ter plaatse.</p>
</main>'''

titel = 'Boottochten en eilandtrips vanuit Hurghada 2027'
beschr = ('Boottochten vanuit Hurghada naast elkaar: White Island, Orange Bay, Mahmya, Hula Hula, '
          'Paradise Island en meer, met duur, prijs en ophalen bij het hotel.')
kopf = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, kopf, flags=re.S)
kopf = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % beschr, kopf, count=1)
kopf = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://pyramidenreisen.eu/nl/boottochten-hurghada.html">', kopf, count=1)
kopf = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="https://pyramidenreisen.eu/nl/boottochten-hurghada.html">', kopf, count=1)
kopf = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, kopf, count=1)
kopf = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % beschr, kopf, count=1)
kopf = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, kopf, count=1)
kopf = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % beschr, kopf, count=1)
kopf = hub_sprachen.kopf_fertig(kopf, 'nl')

open('nl/boottochten-hurghada.html', 'w', encoding='utf-8').write(kopf + main + fuss)
print('nl/boottochten-hurghada.html geschrieben, Zeilen in der Tabelle:', len(zeilen))
