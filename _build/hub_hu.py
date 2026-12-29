# Magyar verzió: hajós kirándulások hub.
# (b) szabály: csak olyan túrák, amelyek magyarul is megvannak. Címek a meglévő
# magyar oldalakról, árak és időtartam a német hub oldalról, mert azok érvényesek.
import re, glob
import hub_sprachen

schale = open('hu/index.html', encoding='utf-8').read()
kopf = schale[:schale.find('<main class="container">')]
fuss = schale[schale.find('</main>') + len('</main>'):]

rueck = {}
for f in glob.glob('hu/**/*.html', recursive=True):
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'<link rel="alternate" hreflang="de" href="https://pyramidenreisen\.eu(/[^"]*)"', t):
        rueck.setdefault(m.group(1), f)

quelle = open('bootstouren-inseln-hurghada.html', encoding='utf-8').read()
rows = re.findall(r'<tr>(.*?)</tr>', quelle, re.S)

DAUER = {'nach Wunsch': 'egyeztetés szerint', 'Dauer nach Wunsch': 'egyeztetés szerint', '—': '—'}
def dauer(t):
    t = t.strip()
    if t in DAUER: return DAUER[t]
    return t.replace('ca. ', 'kb. ').replace('Std', 'óra')
def preis(t):
    t = re.sub(r'\s+', ' ', t).strip()
    von = t.startswith('ab ')
    if von:
        t = t[3:]
    t = (t.replace('p. P.', 'személyenként').replace('pro Boot', 'hajónként')
          .replace('pro Person', 'személyenként').replace('Kind', 'gyerek'))
    # Das deutsche ab heisst im Ungarischen -tól am Preis, nicht ein Wort davor.
    if von:
        t = t.replace(' € ', ' €-tól ', 1)
    return t
def art(t):
    return {'Gruppe': 'csoport', 'privat': 'privát', 'privat buchbar': 'privát', '—': '—'}.get(t.strip(), t.strip())
def mittag(t):
    return {'an Bord': 'a fedélzeten', 'Menü an Bord': 'menü a fedélzeten', 'Buffet': 'büfé',
            'Buffet an Bord': 'büfé a fedélzeten',
            'Buffet auf der Insel': 'büfé a szigeten',
            'Buffet im Inselrestaurant': 'büfé a szigeti étteremben',
            'Lunch an Bord': 'ebéd a fedélzeten', 'Mittagessen': 'ebéd',
            'nein': 'nincs', '—': '—'}.get(t.strip(), t.strip())
def abholung(t):
    return {'Hotel': 'szálloda', 'hotel': 'szálloda', 'auf Anfrage': 'kérésre', '—': '—'}.get(t.strip(), t.strip())

def label(titel, liste, quelle):
    """Deutscher Zeilentitel -> Titel in der Zielsprache. Fehlt die Uebersetzung,
    ist der deutsche Hub geaendert worden: dann abbrechen statt Deutsch zu schreiben."""
    if titel not in liste:
        raise SystemExit("keine Uebersetzung fuer die Zeile %r (%s)" % (titel, quelle))
    return liste[titel]

LABEL = {'Mahmya, Gruppenboot': 'Mahmya, csoportos hajó', 'Mahmya, privates Boot': 'Mahmya, privát hajó',
         'Giftun, Speedboot': 'Giftun, speedboat', 'Delfin, Speedboot': 'Delfin, speedboat',
         'Glasbodenboot': 'Üvegaljú hajó', 'Private Bootstour': 'Privát hajó',
         'Submarine und Magawish': 'Submarine és Magawish', 'Delfin Tour': 'Delfintúra',
         'Katamaran El Gouna': 'Katamarán El Gouna', 'Angeln': 'Horgászat', 'Speedboot': 'Speedboat',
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
    hu = rueck.get(link.group(1))
    if not hu: continue
    zeilen.append('<tr><td data-label="Túra"><a href="/%s">%s</a></td><td data-label="Időtartam">%s</td>'
                  '<td data-label="Csoport vagy privát">%s</td><td data-label="Ár">%s</td>'
                  '<td data-label="Ebéd">%s</td><td data-label="Felvétel">%s</td></tr>'
                  % (hu, label(zellen[0], LABEL, '_build/hub_hu.py'), dauer(zellen[1]), art(zellen[2]),
                     preis(zellen[3]), mittag(zellen[4]), abholung(zellen[5])))

main = '''<main class="container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/hu/">Kezdőlap</a></li><li aria-current="page">Hajós túrák Hurghada</li></ol></nav>
<h1>Hajós kirándulások és szigettúrák Hurghadából</h1>
<p class="tr-trust-lead">Magyar nyelvű segítség, fizetés a helyszínen, előleg nélkül.</p>
<ul class="tr-trust"><li>Turisztikai engedély nr. 2466</li><li>8 nyelv</li><li>Fizetés a helyszínen</li><li>Szállodai felvétel</li></ul>
<p>A fehér homokpad White Islandtól az Orange Bay lagúnájáig: itt egymás mellett látja azokat a hajós túrákat, amelyeket Hurghadából kínálunk, időtartammal, árral és azzal, ami benne van. Minden túra szállodai felvétellel indul, fizetni csak a helyszínen kell.</p>
<div class="cta-box"><a class="cta-wa" href="https://wa.me/201281758065?text=J%C3%B3%20napot%2C%20k%C3%A9rd%C3%A9sem%20van%20egy%20hurghadai%20haj%C3%B3s%20t%C3%BAr%C3%A1val%20kapcsolatban." target="_blank" rel="noopener noreferrer"><img decoding="async" loading="lazy" class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Kérdezzen kötelezettség nélkül</a></div>
<h2>Az összes hajós túra összehasonlítva</h2>
<table><thead><tr><th>Túra</th><th>Időtartam</th><th>Csoport vagy privát</th><th>Ár</th><th>Ebéd</th><th>Felvétel</th></tr></thead>
<tbody>
''' + '\n'.join(zeilen) + '''
</tbody></table>
<h2>Gyakori kérdések</h2>
<h3>Melyik hajós túra jó gyerekekkel?</h3>
<p>Rövid és tengeribetegség nélkül az üvegaljú hajó, két óra hajózás. Egész napos strandoláshoz a Paradise Island és a Magawish a legnyugodtabb, mert a hajó ott közvetlenül a homokhoz áll.</p>
<h3>Mennyibe kerül egy privát speedboat Hurghadában?</h3>
<p>A privát speedboat 25 €-tól indul személyenként, az időtartam egyeztetés szerint. Egy egész nap saját hajóval 340 € hajónként. Ebben a kapitány, az üzemanyag és a szállodai transzfer benne van.</p>
<h3>Mennyi ideig tartanak a hajós túrák?</h3>
<p>Két órától az üvegaljú hajónál egészen egy nyolcórás napig a Paradise Islanden és az Eden Islanden. A szigettúrák reggel nyolc és kilenc között indulnak, és kora délután érnek vissza.</p>
<h3>Hogyan foglalhatok?</h3>
<p>Válassza ki a túrát, a túra oldalán adja meg a dátumot, a létszámot és a szállodát, majd küldje el a kérést. A felvétel időpontját visszaigazoljuk, fizetni a helyszínen kell.</p>
</main>'''

titel = 'Hajós kirándulások és szigettúrák Hurghadából 2027'
beschr = ('Hajós túrák Hurghadából egy táblázatban: White Island, Orange Bay, Mahmya, Hula Hula, '
          'Paradise Island és több, időtartammal, árral és szállodai felvétellel.')
url = 'https://pyramidenreisen.eu/hu/hajos-turak-hurghada.html'
kopf = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, kopf, flags=re.S)
kopf = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % beschr, kopf, count=1)
kopf = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, kopf, count=1)
kopf = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, kopf, count=1)
kopf = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, kopf, count=1)
kopf = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % beschr, kopf, count=1)
kopf = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, kopf, count=1)
kopf = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % beschr, kopf, count=1)
kopf = hub_sprachen.kopf_fertig(kopf, 'hu')

open('hu/hajos-turak-hurghada.html', 'w', encoding='utf-8').write(kopf + main + fuss)
print('hu/hajos-turak-hurghada.html geschrieben, Zeilen:', len(zeilen))
