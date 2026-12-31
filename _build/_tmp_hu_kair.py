import json
import re

src = open('hu/nagy-egyiptomi-muzeum.html', encoding='utf-8').read()
main_start = src.find('<main')
chrome = src[:main_start]
suffix = src[src.find('</main>'):]

pre = chrome[:chrome.find('<title>')]
styles_from = chrome.find('<link rel="stylesheet"')
rest = chrome[styles_from:]

title = "Kairó két nap alatt: piramisok, Nagy Egyiptomi Múzeum és bazár"
desc = ("Két nap Kairóban Hurghadából: gízai piramisok, Nagy Egyiptomi Múzeum és este a Khan el-Khalili bazárban. "
        "155 €-tól személyenként, átvétel a szállodától, előleg nélkül.")
canon = "https://pyramidenreisen.eu/hu/kair-ket-nap.html"

jsonld = {"@context": "https://schema.org", "@graph": [
    {"@type": "TouristTrip", "@id": canon + "#trip", "name": title, "description": desc,
     "provider": {"@type": "TravelAgency", "name": "Pyramiden Reisen EU", "url": "https://pyramidenreisen.eu/hu/"},
     "offers": {"@type": "Offer", "price": "155", "priceCurrency": "EUR",
                "availability": "https://schema.org/InStock", "url": canon}},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Főoldal", "item": "https://pyramidenreisen.eu/hu/"},
        {"@type": "ListItem", "position": 2, "name": "Kairó két nap alatt", "item": canon}]},
    {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": "Mennyibe kerül a kétnapos kairói túra?",
         "acceptedAnswer": {"@type": "Answer", "text": "155 €-tól személyenként, transzferekkel, idegenvezetővel, belépőkkel, két ebéddel és itallal a buszon. Fizetés a helyszínen."}},
        {"@type": "Question", "name": "Benne van a kairói szálloda az árban?",
         "acceptedAnswer": {"@type": "Answer", "text": "Nem. Az éjszaka kb. 25 € kétágyas szobában, az ár a szezontól és a szállodától függ. Kérésre párat ajánlunk."}},
        {"@type": "Question", "name": "Mennyi az út Hurghadából Kairóig?",
         "acceptedAnswer": {"@type": "Answer", "text": "Oda-vissza öt-hat óra, pihenőkkel."}},
        {"@type": "Question", "name": "A piramisok és a Nagy Egyiptomi Múzeum is benne van?",
         "acceptedAnswer": {"@type": "Answer", "text": "Igen. Az első napon a piramisok a szfinxszel, a másodikon a múzeum."}},
        {"@type": "Question", "name": "Be lehet menni a piramisba?",
         "acceptedAnswer": {"@type": "Answer", "text": "Igen, a belső belépőt a helyszínen kell fizetni, és nincs a túra árában."}},
        {"@type": "Question", "name": "Megéri a felár az egynapos túrához képest?",
         "acceptedAnswer": {"@type": "Answer", "text": "Igen, ha nyugodtan meg akarod nézni a piramisokat és a múzeumot is. Egy nap alatt kevés idő marad rá."}},
        {"@type": "Question", "name": "Mennyit fizetnek a gyerekek?",
         "acceptedAnswer": {"@type": "Answer", "text": "4 éves korig ingyenes, 5 éves kortól fél ár."}}]}]}

head = f'''{pre}<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="alternate" hreflang="hu" href="{canon}">
<link rel="alternate" hreflang="de" href="https://pyramidenreisen.eu/kairo-zwei-tage.html">
<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/kairo-zwei-tage.html">
<link rel="alternate" hreflang="pl" href="https://pyramidenreisen.eu/pl/kair-dwa-dni.html">
<link rel="alternate" hreflang="ro" href="https://pyramidenreisen.eu/ro/excursie-cairo-doua-zile.html">
<link rel="alternate" hreflang="x-default" href="https://pyramidenreisen.eu/kairo-zwei-tage.html">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://pyramidenreisen.eu/images/kairo-zwei-tage/kairo-sphinx-pyramiden-panorama.webp">
<meta property="og:site_name" content="Pyramiden Reisen EU">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="hu_HU">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://pyramidenreisen.eu/images/kairo-zwei-tage/kairo-sphinx-pyramiden-panorama.webp">
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
'''

form = open('/tmp/pl_kair_form.html', encoding='utf-8').read()
swaps = [
    ('Zapytanie o rezerwację', 'Foglalási kérés'),
    ('Data, liczba osób i hotel wystarczą, do tego imię i nazwisko, telefon i adres e-mail, abyśmy mogli odpowiedzieć. Przed wysłaniem widzą Państwo cenę podaną na tej stronie; potwierdzamy ją wraz z godziną odbioru. Nic nie jest rezerwowane automatycznie, a płatność następuje na miejscu.',
     'A dátum, a létszám és a szálloda elég, ezen kívül a név, a telefonszám és az e-mail cím, hogy válaszolni tudjunk. Küldés előtt látod az ezen az oldalon álló árat; az átvétel idejével együtt erősítjük meg. Semmi nem foglalódik automatikusan, a fizetés a helyszínen történik.'),
    ('Płatność na miejscu gotówką, w euro lub funtach egipskich. Bez zaliczki.', 'Fizetés a helyszínen készpénzben, euróban vagy egyiptomi fontban. Előleg nélkül.'),
    ('Bezpłatne anulowanie więcej niż 48 godzin przed wycieczką.', 'Ingyenes lemondás több mint 48 órával a túra előtt.'),
    ('<label>Data<input', '<label>Dátum<input'),
    ('<label>Dorośli<input', '<label>Felnőttek<input'),
    ('<label>Dzieci<input', '<label>Gyerekek<input'),
    ('<label>Hotel<input type="text" name="hotel" placeholder="Państwa hotel w Hurghadzie, El Gounie, Makadi Bay, Sahl Hasheesh, Soma Bay lub Safadze" required></label>',
     '<label>Szálloda<input type="text" name="hotel" placeholder="A szállodád Hurghadában, El Gounában, Makadi Bayben, Sahl Hasheeshben, Soma Bayben vagy Safagában" required></label>'),
    ('Grupa od 6 osób', 'Csoport 6 főtől'),
    ('Wyślij zapytanie przez WhatsApp', 'Kérés küldése WhatsAppon'),
    ("var m='Dzień dobry Pyramiden Reisen, interesuje mnie: '", "var m='Jó napot, a Pyramiden Reisennél érdeklődöm: '"),
    ("'\\nData: '+df+'\\nDorośli: '+e+'\\nDzieci: '+k+'\\nHotel: '+ho", "'\\nDátum: '+df+'\\nFelnőttek: '+e+'\\nGyerekek: '+k+'\\nSzálloda: '+ho"),
]
for a, b in swaps:
    if a not in form:
        print('NICHT GEFUNDEN:', a[:60])
    form = form.replace(a, b)

main = open('/tmp/hu_kair_main.html', encoding='utf-8').read().replace('FORMBLOCK', form)

if '/buchung.js' not in suffix:
    suffix = suffix.replace('</body>', '<script src="/buchung.js?v=20261230d" defer></script>\n</body>')

page = head + rest + main + suffix
assert '\u2014' not in page
open('hu/kair-ket-nap.html', 'w', encoding='utf-8').write(page)
b = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', page, flags=re.S)
print('css:', len(re.findall(r'<link rel="stylesheet"', page)), '| head/body/html:', page.count('</head>'), page.count('<body'), page.count('</html>'))
print('buchung.js:', '/buchung.js' in page, '| brandbar:', re.search(r'tr-brandbar-in" href="([^"]*)"', page).group(1))
print('words', len(re.sub(r'<[^>]+>', ' ', b).split()))
print('h2:', [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<h2[^>]*>(.*?)</h2>', b, re.S)])
