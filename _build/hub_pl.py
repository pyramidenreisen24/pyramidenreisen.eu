# Polska wersja huba rejsow lodzia.
# Zasada (b): tylko wycieczki, ktore istnieja po polsku. Tytuly z istniejacych stron,
# ceny i czas trwania z niemieckiej strony huba, bo te obowiazuja.
import re, glob
import hub_sprachen

schale = open('pl/index.html', encoding='utf-8').read()
kopf = schale[:schale.find('<main class="container">')]
fuss = schale[schale.find('</main>') + len('</main>'):]

rueck = {}
for f in glob.glob('pl/**/*.html', recursive=True):
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'<link rel="alternate" hreflang="de" href="https://pyramidenreisen\.eu(/[^"]*)"', t):
        rueck.setdefault(m.group(1), f)

quelle = open('bootstouren-inseln-hurghada.html', encoding='utf-8').read()
rows = re.findall(r'<tr>(.*?)</tr>', quelle, re.S)

DAUER = {'nach Wunsch': 'do ustalenia', 'Dauer nach Wunsch': 'do ustalenia', '—': '—'}
def dauer(t):
    t = t.strip()
    if t in DAUER: return DAUER[t]
    return t.replace('ca. ', 'ok. ').replace('Std', 'godz.')
def preis(t):
    t = re.sub(r'\s+', ' ', t).strip()
    return (t.replace('ab ', 'od ').replace('p. P.', 'za os.')
             .replace('pro Boot', 'za łódź').replace('pro Person', 'za os.').replace('Kind', 'dziecko'))
def art(t):
    return {'Gruppe': 'grupa', 'privat': 'prywatnie', 'privat buchbar': 'prywatnie', '—': '—'}.get(t.strip(), t.strip())
def mittag(t):
    return {'an Bord': 'na pokładzie', 'Menü an Bord': 'menu na pokładzie', 'Buffet': 'bufet',
            'Buffet an Bord': 'bufet na pokładzie',
            'Buffet auf der Insel': 'bufet na wyspie',
            'Buffet im Inselrestaurant': 'bufet w restauracji na wyspie',
            'Lunch an Bord': 'lunch na pokładzie', 'Mittagessen': 'obiad',
            'nein': 'nie', '—': '—'}.get(t.strip(), t.strip())
def abholung(t):
    return {'Hotel': 'hotel', 'hotel': 'hotel', 'auf Anfrage': 'na zapytanie', '—': '—'}.get(t.strip(), t.strip())

def label(titel, liste, quelle):
    """Deutscher Zeilentitel -> Titel in der Zielsprache. Fehlt die Uebersetzung,
    ist der deutsche Hub geaendert worden: dann abbrechen statt Deutsch zu schreiben."""
    if titel not in liste:
        raise SystemExit("keine Uebersetzung fuer die Zeile %r (%s)" % (titel, quelle))
    return liste[titel]

LABEL = {'Mahmya, Gruppenboot': 'Mahmya, łódź grupowa', 'Mahmya, privates Boot': 'Mahmya, prywatna łódź',
         'Eden Island': 'Wyspa Eden',
         'Giftun, Speedboot': 'Giftun, speedboat', 'Delfin, Speedboot': 'Delfiny, speedboat',
         'Glasbodenboot': 'Łódź ze szklanym dnem', 'Private Bootstour': 'Prywatna łódź',
         'Submarine und Magawish': 'Submarine i Magawish', 'Delfin Tour': 'Wycieczka z delfinami',
         'Katamaran El Gouna': 'Katamaran El Gouna', 'Angeln': 'Wędkowanie', 'Speedboot': 'Speedboat',
         'White Island': 'White Island',
         'Orange Bay': 'Orange Bay',
         'Hula Hula Island': 'Hula Hula Island',
         'Paradise Island': 'Paradise Island',
         'Utopia Island': 'Utopia Island',
         'Magawish Island': 'Magawish Island',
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
    nl = rueck.get(link.group(1))
    if not nl: continue
    zeilen.append('<tr><td data-label="Wycieczka"><a href="/%s">%s</a></td><td data-label="Czas trwania">%s</td>'
                  '<td data-label="Grupa lub prywatnie">%s</td><td data-label="Cena">%s</td>'
                  '<td data-label="Obiad">%s</td><td data-label="Odbiór">%s</td></tr>'
                  % (nl, label(zellen[0], LABEL, '_build/hub_pl.py'), dauer(zellen[1]), art(zellen[2]),
                     preis(zellen[3]), mittag(zellen[4]), abholung(zellen[5])))

main = '''<main class="container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/pl/">Strona główna</a></li><li aria-current="page">Rejsy łodzią Hurghada</li></ol></nav>
<h1>Rejsy łodzią i wycieczki na wyspy z Hurghady</h1>
<p class="tr-trust-lead">Obsługa po polsku, płatność na miejscu, bez zaliczki.</p>
<ul class="tr-trust"><li>Licencja turystyczna nr 2466</li><li>8 języków</li><li>Płatność na miejscu</li><li>Odbiór z hotelu w cenie</li></ul>
<p>Od białej piaszczystej łachy White Island po lagunę Orange Bay: tutaj zestawiamy rejsy łodzią, które oferujemy z Hurghady, z czasem trwania, ceną i tym, co jest w cenie. Każda wycieczka zaczyna się od odbioru z hotelu, płatność dopiero na miejscu.</p>
<div class="cta-box"><a class="cta-wa" href="https://wa.me/201281758065?text=Dzie%C5%84%20dobry%2C%20mam%20pytanie%20o%20rejs%20%C5%82odzi%C4%85%20z%20Hurghady." target="_blank" rel="noopener noreferrer"><img decoding="async" loading="lazy" class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Zapytaj bez zobowiązań</a></div>
<h2>Wszystkie rejsy w porównaniu</h2>
<table><thead><tr><th>Wycieczka</th><th>Czas trwania</th><th>Grupa lub prywatnie</th><th>Cena</th><th>Obiad</th><th>Odbiór</th></tr></thead>
<tbody>
''' + '\n'.join(zeilen) + '''
</tbody></table>
<h2>Najczęstsze pytania</h2>
<h3>Który rejs jest odpowiedni dla dzieci?</h3>
<p>Krótki i bez choroby morskiej jest rejs łodzią ze szklanym dnem, dwie godziny pływania. Na cały dzień na plaży najspokojniejsze są Paradise Island i Magawish, bo łódź podchodzi tam prosto do piasku.</p>
<h3>Ile kosztuje prywatny speedboat w Hurghadzie?</h3>
<p>Prywatny speedboat zaczyna się od 25 € za osobę, czas do ustalenia. Cały dzień własną łodzią to 340 € za łódź. W cenie są kapitan, paliwo i transfer z hotelu.</p>
<h3>Jak długo trwają rejsy?</h3>
<p>Od dwóch godzin na łodzi ze szklanym dnem do całego dnia, osiem godzin, na Paradise Island i Eden Island. Rejsy na wyspy startują rano między ósmą a dziewiątą i wracają po południu.</p>
<h3>Jak zarezerwować?</h3>
<p>Wybierz wycieczkę, wpisz na jej stronie datę, liczbę osób i hotel, wyślij zapytanie. Potwierdzamy godzinę odbioru, płatność następuje na miejscu.</p>
</main>'''

titel = 'Rejsy łodzią i wycieczki na wyspy z Hurghady 2027'
beschr = ('Rejsy łodzią z Hurghady w zestawieniu: White Island, Orange Bay, Mahmya, Hula Hula, '
          'Paradise Island i więcej, z czasem trwania, ceną i odbiorem z hotelu.')
url = 'https://pyramidenreisen.eu/pl/rejsy-lodzia-hurghada.html'
kopf = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, kopf, flags=re.S)
kopf = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % beschr, kopf, count=1)
kopf = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, kopf, count=1)
kopf = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, kopf, count=1)
kopf = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, kopf, count=1)
kopf = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % beschr, kopf, count=1)
kopf = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, kopf, count=1)
kopf = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % beschr, kopf, count=1)
kopf = hub_sprachen.kopf_fertig(kopf, 'pl')

open('pl/rejsy-lodzia-hurghada.html', 'w', encoding='utf-8').write(kopf + main + fuss)
print('pl/rejsy-lodzia-hurghada.html geschrieben, Zeilen:', len(zeilen))
