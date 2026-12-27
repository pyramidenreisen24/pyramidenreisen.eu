#!/usr/bin/env python3
"""Polnische Planungsseite /pl/jaka-wycieczka-hurghada.html"""
import re
donor = open('pl/wyspa-hula-hula-hurghada.html', encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/pl/jaka-wycieczka-hurghada.html'
ALT = {'de':'https://pyramidenreisen.eu/hurghada-ausfluege.html','en':'https://pyramidenreisen.eu/en/hurghada-excursions.html',
 'nl':'https://pyramidenreisen.eu/nl/excursies-hurghada-keuze.html','fr':'https://pyramidenreisen.eu/fr/excursions-hurghada-choisir.html',
 'hu':'https://pyramidenreisen.eu/hu/hurgadai-kirandulas-valasztas.html','sv':'https://pyramidenreisen.eu/sv/valja-utflykt-hurghada.html'}
L='pl/wszystkie-wycieczki.html'
G=[('wyspy','Wyspy i rejsy',
  "Większość wycieczek płynie na wyspy i piaszczyste łachy przed wybrzeżem. To głównie rejsy grupowe z obiadem na pokładzie, kilka jest prywatnymi łodziami. Jeśli chcesz tylko pół dnia, wybierz łódź z przeszklonym dnem albo dwugodzinny rejs na łachę.",
  [('Orange Bay','25','pl/wyspa-orange-bay-hurghada.html'),('Hula Hula Island','25','pl/wyspa-hula-hula-hurghada.html'),('Mahmya','80','pl/wyspa-mahmya-hurghada.html')]),
 ('kultura','Kair, Luksor i kultura',
  "Luksor jest około czterech godzin drogi w jedną stronę, Kair nieco dalej. W zamian zobaczysz wielkie grobowce i świątynie. Są wycieczki jednodniowe i warianty z przelotem; w dwa dni można połączyć oba miasta.",
  [('Wycieczka do Luksoru','80','pl/wycieczka-do-luksoru-hurghada.html'),('Piramidy w Gizie','95','pl/wycieczka-do-piramid-hurghada.html'),('Kair w dwa dni','155','pl/kair-dwa-dni.html')]),
 ('pustynia','Pustynia, quad i konie',
  "Wyjeżdżasz na pustynię za Hurghadą quadem, buggy, jeepem albo konno. Dwie godziny na quadzie zaczynają się od 25 € za osobę, dłuższe safari z wioską beduińską i kolacją kosztują więcej. Dzieci jadą jako pasażerowie, do czterech lat bezpłatnie.",
  [('Quad w Makadi Bay','25','pl/quad-makadi-bay-przed-poludniem.html'),('Quad o zachodzie słońca','25','pl/quad-2-godziny-hurghada.html')]),
 ('nurkowanie','Nurkowanie i snorkeling',
  "Dla nurków są nurkowania próbne i kursy PADI, dla snorkelingowców wycieczki z przewodnikiem po rafie. Jeśli wolisz zostać sucho, rafę zobaczysz z łodzi z przeszklonym dnem albo z łodzi podwodnej.",
  [('Wycieczka z delfinami','30','pl/wycieczka-delfiny-hurghada.html'),('Łódź z przeszklonym dnem','20','pl/rejs-lodzia-szklane-dno-hurghada.html')]),
 ('prywatne','Wycieczki prywatne',
  "Niektóre wycieczki są tylko dla Ciebie: prywatna motorówka, prywatny rejs na Mahmyę, quad w Makadi Bay i zwiedzanie El Gouny. Przy nich płacisz za łódź albo za pojazd, nie za osobę.",
  [('Delfiny motorówką','25','pl/wycieczka-delfiny-hurghada.html'),('Giftun motorówką','40','pl/giftun-motorowka-hurghada.html')]),
 ('pakiety','Pakiety z kilkoma wycieczkami',
  "Pięć pakietów łączy kilka wrażeń w jednej rezerwacji. Pasują osobom, które chcą dużo zobaczyć w ciągu tygodnia, nie rezerwując każdego dnia osobno.",
  [])]
out=['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Ścieżka"><a href="/pl/">Strona główna</a> › <span>Wycieczki z Hurghady</span></nav>')
out.append('<h1>Która wycieczka z Hurghady pasuje do mnie?</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Odbiór w Hurghadzie, El Gounie, Makadi Bay, Sahl Hasheesh, Soma Bay i Safadze. Ta strona pomaga wybrać – pełna lista z ceną i czasem trwania jest na <a href="/pl/wszystkie-wycieczki.html">wszystkich wycieczkach</a>.</p>')
out.append('''<div class="card">
<p>Hurghada to punkt wyjścia: stąd płyniemy na wyspy Morza Czerwonego, wyjeżdżamy na pustynię za miastem i ruszamy na długie dni do Kairu i Luksoru. Odbieramy Cię z hotelu, nie tylko w Hurghadzie, ale też w El Gounie, Makadi Bay, Sahl Hasheesh, Soma Bay i Safadze. Płacisz na miejscu, po wycieczce.</p>
<p>Ta strona pomaga wybrać: jaki rodzaj wycieczki do Ciebie pasuje, ile kosztuje, jak długo jesteś poza hotelem i co zabrać. Pełna lista z ceną i czasem trwania jest na osobnej stronie; sześć grup poniżej prowadzi właśnie tam, a co zawiera wycieczka, stoi na jej stronie.</p>
<p>Rezerwacja odbywa się przez WhatsApp: wyślij datę, liczbę osób i hotel, a potwierdzimy godzinę odbioru i cenę. Nie prosimy o zaliczkę.</p>
</div>''')
out.append('<nav class="card" aria-label="Spis treści"><h2>Na tej stronie</h2><ul style="columns:2;margin:0;padding-left:18px;line-height:1.8">')
for k,t,x,l in G: out.append(f'<li><a href="#{k}">{t}</a></li>')
out.append('<li><a href="#odbior">Odbiór z hotelu</a></li><li><a href="#wybor">Pomoc w wyborze</a></li><li><a href="#wskazowki">Wskazówki</a></li><li><a href="#faq">Częste pytania</a></li></ul></nav>')
for k,t,x,links in G:
    out.append(f'<section class="card" id="{k}"><h2>{t}</h2><p>{x}</p>')
    if links: out.append('<p>Na przykład: '+' · '.join(f'<a href="/{u}">{n} od {p} €</a>' for n,p,u in links)+'</p>')
    out.append(f'<p><a href="/{L}">Wszystkie wycieczki z Hurghady i Marsa Alam</a></p></section>')
out.append('''<section class="card" id="odbior"><h2>Odbiór z hotelu</h2>
<p>Odbieramy Cię z hotelu i przywozimy z powrotem. Odbiór jest w cenie, bez dopłaty za transfer, także poza Hurghadą.</p>
<ul>
<li><strong>Hurghada:</strong> odbiór z hotelu, w cenie.</li>
<li><strong>El Gouna:</strong> około 25 km na północ od Hurghady, mniej więcej 35 minut do portu, odbiór w cenie.</li>
<li><strong>Sahl Hasheesh:</strong> około 30 km na południe od Hurghady, mniej więcej 40 minut do portu, odbiór w cenie.</li>
<li><strong>Soma Bay:</strong> około 20 km na południe od Hurghady, mniej więcej 30 minut do portu, odbiór w cenie.</li>
<li><strong>Safaga:</strong> około 45 km na południe od Hurghady, mniej więcej 50 minut do portu, odbiór w cenie.</li>
<li><strong>El Quseir i Port Ghalib:</strong> ponad godzina od Hurghady. Przy części wycieczek odbiór jest w cenie, przy innych obowiązuje dopłata – napisano to na stronie wycieczki.</li>
</ul>
<p>Dokładna godzina zależy od Twojego hotelu i kolejności odbiorów. Dostaniesz ją przez WhatsApp dzień wcześniej.</p></section>''')
out.append('''<section class="card" id="wybor"><h2>Pomoc w wyborze</h2>
<h3>Ile kosztuje wycieczka z Hurghady?</h3>
<p>Najtańsze wycieczki zaczynają się od 18 € za osobę, na przykład zwiedzanie El Gouny. Rejsy na wyspy kosztują najczęściej od 25 € do 45 € za osobę, Abu Dabbab z żółwiami i dugongiem 85 €. Kair i Luksor zaczynają się od 80 € do 95 € za osobę, wycieczki kilkudniowe i rejsy po Nilu kosztują więcej. Cena każdej wycieczki jest na jej stronie i jeszcze raz w ramce zgłoszenia.</p>
<h3>Prywatnie czy w grupie?</h3>
<p>Wycieczki grupowe są tańsze, bo koszt się dzieli. Prywatnie są między innymi prywatna motorówka, prywatny rejs na Mahmyę, quad w Makadi Bay i zwiedzanie El Gouny. Przy wycieczkach prywatnych płacisz za łódź albo za pojazd, nie za osobę.</p>
<h3>Luksor czy Kair – co daje więcej?</h3>
<p>Luksor jest bliżej: około czterech godzin w jedną stronę, z Doliną Królów i Karnakiem w programie. Kair jest dalej, z piramidami w Gizie i Wielkim Muzeum Egipskim. Przy jednym dniu i pierwszym pobycie w Egipcie większość gości wybiera Kair; kto już tu był, częściej wybiera Luksor.</p>
<h3>Co zmieści się w tygodniu wakacji?</h3>
<p>Dwie lub trzy wycieczki w tygodniu to realny plan, jeśli chcesz między nimi dni na plaży. Dobrze działa mieszanka: jeden rejs na wyspę, jeden dzień na pustyni i jeden dzień kultury. Dwie długie wycieczki pod rząd są męczące, bo zaczynają się wcześnie.</p>
<h3>Wycieczki z dziećmi</h3>
<p>Najlepiej sprawdzają się krótkie rejsy z plażą, podobnie łódź z przeszklonym dnem, gdzie nikt się nie moczy. Na quadach dzieci jadą jako pasażerowie; do czterech lat bezpłatnie, od pięciu lat połowa ceny. Na długich trasach do Kairu i Luksoru dzieci spędzają wiele godzin w pojeździe.</p>
<h3>Obsługa po polsku</h3>
<p>Jesteśmy zespołem w Hurghadzie i odpowiadamy po polsku. Jeśli chodzi o przewodnika na miejscu: język potwierdzamy przy rezerwacji, więc z góry wiesz, na czym stoisz.</p>
<h3>Rezerwować wcześniej czy na miejscu?</h3>
<p>Nie prosimy o zaliczkę, więc możesz zarezerwować także w krótkim terminie. Przy popularnych godzinach – zachód słońca, weekend, święta – warto zapytać dzień lub dwa wcześniej. Bezpłatne anulowanie do 48 godzin przed odbiorem.</p></section>''')
out.append('''<section class="card" id="wskazowki"><h2>Wskazówki do wycieczek</h2>
<ol>
<li>Rejs zarezerwuj na początku urlopu: jeśli pogoda się zmieni, zostanie czas na inny termin.</li>
<li>Weź więcej wody, niż myślisz. Na pokładzie są napoje, na pustyni nie zawsze.</li>
<li>Do świątyń w Luksorze i Kairze: mocne buty, nie strój kąpielowy. Ziemia jest gorąca i nierówna.</li>
<li>Używaj kremu przyjaznego rafie, a najlepiej żadnego tuż przed snorkelingiem – załóż koszulkę lycra.</li>
<li>Weź gotówkę na dodatki: zdjęcia, napoje na wyspie, napiwki. Płacisz na miejscu.</li>
<li>Zapytaj ponownie o godzinę odbioru dzień wcześniej, jeśli zmieniłeś telefon.</li>
<li>Jeśli masz chorobę lokomocyjną, weź coś przed porannym rejsem.</li>
</ol>
<h3>Lista rzeczy</h3>
<ul><li>Ręcznik i strój kąpielowy</li><li>Krem z wysokim filtrem i kapelusz</li><li>Butelka wody</li><li>Gotówka w euro lub funtach egipskich</li><li>Aparat lub telefon, na łodzi najlepiej w wodoodpornym etui</li><li>Lekka kurtka na wieczorny powrót</li><li>Na dni kultury: długie spodnie, mocne buty</li></ul></section>''')
ZIT=[('&bdquo;Mieliśmy naprawdę piękną wycieczkę z delfinami i snorkelingiem! Wysłuchano naszych życzeń, wszyscy byli bardzo mili, a jedzenie obfite i dobre. Zarezerwowalibyśmy jeszcze raz.&ldquo;','Tini','Wycieczka z delfinami i snorkelingiem','pl/wycieczka-delfiny-hurghada.html'),
 ('&bdquo;Wspaniała wycieczka do El Gouny. Przewodnik był zawsze uprzejmy, uważny i pomocny. Po angielsku. Czuliśmy się bardzo dobrze zaopiekowani. Jeśli chcesz pięknej wycieczki, wybierz tę.&ldquo;','Sabine','Zwiedzanie El Gouny','pl/wszystkie-wycieczki.html'),
 ('&bdquo;Prywatne dni w Kairze i Luksorze plus rejs ze snorkelingiem na Orange Bay. Nasi kierowcy byli punktualni, bardzo mili i umilali drogę ciekawymi rozmowami.&ldquo;','Anja','Wycieczki prywatne','pl/wszystkie-wycieczki.html'),
 ('&bdquo;Przewodnik to najmilsza osoba na świecie i spełnia każde życzenie. Ceny są najniższe, jakie można dostać, a bywałem w Egipcie wiele razy. Obsługa nadal jest znakomita.&ldquo;','Petra','Wycieczki z Hurghady','pl/wszystkie-wycieczki.html')]
out.append('<section class="card"><h2>Co napisali goście</h2><div class="review-grid review-grid-2">')
for q,n,t,l in ZIT: out.append(f'<figure class="review-card"><blockquote><p>{q}</p></blockquote><figcaption class="review-name">{n}</figcaption><p class="review-trip">Wycieczka: <a href="/{l}">{t}</a></p></figure>')
out.append('</div></section>')
FAQ=[('Jak zarezerwować wycieczkę z Hurghady?','Wyślij datę, liczbę osób i hotel przez WhatsApp. Odpowiadamy godziną odbioru i ceną. Bez zaliczki, płacisz na miejscu po wycieczce.'),
 ('Czy odbierzecie mnie z hotelu?','Tak. Odbiór z hotelu jest w cenie większości wycieczek, także w El Gounie, Makadi Bay, Sahl Hasheesh, Soma Bay i Safadze. Gdzie obowiązuje dopłata, napisano to na stronie wycieczki.'),
 ('Jak płacę?','Gotówką na miejscu, w euro lub funtach egipskich. Nie prosimy o przedpłatę.'),
 ('Czy mogę anulować bezpłatnie?','Ponad 48 godzin przed odbiorem bezpłatnie. Później obowiązują zasady ze strony o anulowaniu.'),
 ('Co się dzieje przy złej pogodzie?','Jeśli łódź nie może wypłynąć z powodu wiatru lub fal, przenosimy wycieczkę na inny dzień. Nic to Cię nie kosztuje.'),
 ('Która wycieczka pasuje dzieciom?','Krótkie rejsy z plażą, łódź z przeszklonym dnem i quad jako pasażer sprawdzają się dobrze. Dzieci do czterech lat są zwykle bezpłatnie, od pięciu lat płacą połowę.'),
 ('Czy muszę umieć pływać?','Nie. Do snorkelingu są kamizelki, a załoga pomaga wejść do wody. Na łodzi z przeszklonym dnem i w łodzi podwodnej w ogóle nie wchodzisz do wody.'),
 ('Jak długo trwają wycieczki?','Najkrótsze trwają około dwóch godzin, rejsy na wyspy od sześciu do ośmiu godzin, a Kair i Luksor zajmują cały dzień z wczesnym wyjazdem. Czas trwania jest na każdej stronie wycieczki.'),
 ('Czy przewodnicy mówią po polsku?','Doradzamy po polsku. Język przewodnika na miejscu potwierdzamy przy rezerwacji.'),
 ('Czy są zniżki dla grup i rodzin?','Dla grup od sześciu osób podajemy cenę grupową. Napisz liczbę osób w zgłoszeniu, a podamy cenę.')]
out.append('<section class="card" id="faq"><h2>Częste pytania o wycieczki z Hurghady</h2>')
for q,a in FAQ: out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
out.append('</section></main>')
title='Która wycieczka z Hurghady pasuje do mnie? Przewodnik 2027'
desc='Która wycieczka z Hurghady pasuje do Ciebie? Rejony odbioru, cena, prywatnie czy w grupie, Luksor czy Kair, wskazówki i częste pytania oraz droga do właściwej wycieczki.'
pre=donor[:donor.find('<main')]; suf=donor[donor.find('</main>')+len('</main>'):]
def s1(p,r,t): return re.sub(p,r,t,count=1,flags=re.S)
pre=s1(r'<title>.*?</title>',f'<title>{title}</title>',pre)
pre=s1(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',pre)
pre=s1(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{URL}">',pre)
pre=s1(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{title}">',pre)
pre=s1(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{desc}">',pre)
pre=s1(r'<meta property="og:url" content="[^"]*">',f'<meta property="og:url" content="{URL}">',pre)
pre=re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*','',pre)
links=''.join(f'<link rel="alternate" hreflang="{k}" href="{v}">\n' for k,v in ALT.items())
pre=pre.replace('</head>', links+f'<link rel="alternate" hreflang="pl" href="{URL}">\n<link rel="alternate" hreflang="x-default" href="{ALT["de"]}">\n</head>')
pre=pre.replace('</head>','<style>.container > .card:not(.hero), .wrap > .card:not(.hero){background:#fff;box-shadow:0 3px 10px rgba(0,0,0,0.08);border-radius:12px;border-top:0;padding:20px;margin-top:18px}</style>\n</head>')
pre=re.sub(r'<nav class="tr-langbar".*?</nav>\n?','',pre,flags=re.S)
bar=('<nav class="tr-langbar" aria-label="Język"><div class="tr-langbar-in">'
 '<a href="/hurghada-ausfluege.html" hreflang="de" lang="de">DE</a>'
 '<a href="/en/hurghada-excursions.html" hreflang="en" lang="en">EN</a>'
 '<a href="/fr/excursions-hurghada-choisir.html" hreflang="fr" lang="fr">FR</a>'
 '<a href="/hu/hurgadai-kirandulas-valasztas.html" hreflang="hu" lang="hu">HU</a>'
 '<a href="/nl/excursies-hurghada-keuze.html" hreflang="nl" lang="nl">NL</a>'
 '<a href="/pl/jaka-wycieczka-hurghada.html" hreflang="pl" lang="pl" aria-current="true">PL</a>'
 '<a href="/sv/valja-utflykt-hurghada.html" hreflang="sv" lang="sv">SV</a>'
 '</div></nav>\n')
j=pre.find('</nav>'); pre=pre[:j+6]+'\n'+bar+pre[j+6:]
open('pl/jaka-wycieczka-hurghada.html','w',encoding='utf-8').write(pre+'\n'.join(out)+suf)
print("PL geschrieben")
