#!/usr/bin/env python3
"""Rumänische Planungsseite /ro/ce-excursie-hurghada.html"""
import re
donor = open('ro/excursie-orange-bay-hurghada.html', encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/ro/ce-excursie-hurghada.html'
ALT = {'de':'https://pyramidenreisen.eu/hurghada-ausfluege.html','en':'https://pyramidenreisen.eu/en/hurghada-excursions.html',
 'nl':'https://pyramidenreisen.eu/nl/excursies-hurghada-keuze.html','fr':'https://pyramidenreisen.eu/fr/excursions-hurghada-choisir.html',
 'hu':'https://pyramidenreisen.eu/hu/hurgadai-kirandulas-valasztas.html','sv':'https://pyramidenreisen.eu/sv/valja-utflykt-hurghada.html',
 'pl':'https://pyramidenreisen.eu/pl/jaka-wycieczka-hurghada.html'}
L='ro/toate-paginile.html'
G=[('insule','Insule și excursii cu barca',
  "Majoritatea excursiilor merg spre insulele și bancurile de nisip din larg. Sunt în mare parte excursii de grup cu prânzul la bord, câteva se fac cu barca privată. Dacă vreți doar o jumătate de zi, alegeți barca cu fund de sticlă sau excursia de două ore spre bancul de nisip.",
  [('Orange Bay','25','ro/excursie-orange-bay-hurghada.html'),('insula Hula Hula','25','ro/excursie-insula-hula-hula-hurghada.html'),('Mahmya','80','ro/excursie-insula-mahmya-hurghada.html')]),
 ('cultura','Cairo, Luxor și cultură',
  "Luxor este la aproximativ patru ore de mers pe drum într-o parte, Cairo ceva mai mult. În schimb vedeți marile morminte și temple. Există excursii de o zi și variante cu avionul; în două zile le puteți combina pe amândouă.",
  [('Excursie la Luxor','80','ro/excursie-o-zi-luxor-marsa-alam.html'),('Piramidele din Giza','95','ro/excursie-cairo-piramide-muzeu.html'),('Cairo în două zile','155','ro/excursie-cairo-doua-zile.html')]),
 ('deșert','Deșert, quad și cai',
  "Plecați în deșertul din spatele Hurghadei cu quadul, buggy-ul, jeep-ul sau călare. Două ore de quad încep de la 25 € de persoană, safari-urile mai lungi cu sat beduin și cină costă mai mult. Copiii merg ca pasageri, gratuit sub patru ani.",
  [('Quad în Makadi Bay','25','ro/tur-atv-makadi-bay-dimineata.html'),('Quad la apus','25','ro/tur-atv-doua-ore-hurghada.html'),('Safari cu jeep-ul','40','ro/safari-cu-jeep-hurghada.html')]),
 ('scufundari','Scufundări și snorkeling',
  "Pentru scufundători există scufundări de probă și cursuri PADI, pentru snorkeling excursii ghidate pe recif. Dacă preferați să rămâneți uscat, vedeți reciful de pe barca cu fund de sticlă sau din submarin.",
  [('Excursie cu delfini','30','ro/excursie-delfin-hurghada.html'),('Barca cu fund de sticlă','20','ro/excursie-barca-fund-de-sticla-hurghada.html')]),
 ('privat','Excursii private',
  "Unele excursii sunt doar ale dumneavoastră: barca rapidă privată, excursia privată la Mahmya, turul cu quadul în Makadi Bay și turul orașului El Gouna. La acestea plătiți pe barcă sau pe vehicul, nu de persoană.",
  [('Delfini cu barca rapidă','25','ro/excursie-barca-rapida-delfini-hurghada.html'),('Giftun cu barca rapidă','40','ro/excursie-giftun-cu-barca-rapida.html')]),
 ('pachete','Pachete cu mai multe excursii',
  "Cinci pachete adună mai multe experiențe într-o singură rezervare. Sunt potrivite pentru cei care vor să vadă mult într-o săptămână fără să rezerve în fiecare zi separat.",
  [('Pachet trei insule','110','ro/pachet-trei-insule.html'),('Pachet familie','80','ro/pachet-familie.html'),('Luxor și Cairo','160','ro/pachet-luxor-si-cairo.html')])]
out=['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Firimituri"><a href="/ro/">Acasă</a> › <span>Excursii din Hurghada</span></nav>')
out.append('<h1>Ce excursie din Hurghada mi se potrivește?</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Preluare în Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay și Safaga. Această pagină vă ajută să alegeți – lista completă cu preț și durată este la <a href="/ro/toate-paginile.html">toate excursiile</a>.</p>')
out.append('''<div class="card">
<p>Hurghada este punctul de plecare: de aici mergem spre insulele din Marea Roșie, în deșertul din spatele orașului și în lungile zile la Cairo și Luxor. Vă preluăm de la hotel, nu doar în Hurghada, ci și în El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay și Safaga. Plătiți la fața locului, după excursie.</p>
<p>Această pagină vă ajută să alegeți: ce fel de excursie vi se potrivește, cât costă, cât timp sunteți plecat și ce să luați cu dumneavoastră. Lista completă cu preț și durată este pe pagina ei; cele șase grupuri de mai jos vă duc acolo, iar ce include o excursie scrie pe pagina ei.</p>
<p>Rezervarea se face prin WhatsApp: trimiteți data, numărul de persoane și hotelul, iar noi confirmăm ora de preluare și prețul. Nu cerem avans.</p>
</div>''')
out.append('<nav class="card" aria-label="Cuprins"><h2>Pe această pagină</h2><ul style="columns:2;margin:0;padding-left:18px;line-height:1.8">')
for k,t,x,l in G: out.append(f'<li><a href="#{k}">{t}</a></li>')
out.append('<li><a href="#preluare">Preluare de la hotel</a></li><li><a href="#alegere">Ajutor la alegere</a></li><li><a href="#sfaturi">Sfaturi</a></li><li><a href="#intrebari">Întrebări frecvente</a></li></ul></nav>')
for k,t,x,links in G:
    out.append(f'<section class="card" id="{k}"><h2>{t}</h2><p>{x}</p>')
    if links: out.append('<p>De exemplu: '+' · '.join(f'<a href="/{u}">{n} de la {p} €</a>' for n,p,u in links)+'</p>')
    out.append(f'<p><a href="/{L}">Toate paginile cu excursii</a></p></section>')
out.append('''<section class="card" id="preluare"><h2>Preluare de la hotel</h2>
<p>Vă preluăm de la hotel și vă ducem înapoi. Preluarea este inclusă în preț, fără taxă de transfer, și în afara Hurghadei.</p>
<ul>
<li><strong>Hurghada:</strong> preluare de la hotel, inclusă în preț.</li>
<li><strong>El Gouna:</strong> la aproximativ 25 km nord de Hurghada, circa 35 de minute până la port, preluare inclusă.</li>
<li><strong>Sahl Hasheesh:</strong> la aproximativ 30 km sud de Hurghada, circa 40 de minute până la port, preluare inclusă.</li>
<li><strong>Soma Bay:</strong> la aproximativ 20 km sud de Hurghada, circa 30 de minute până la port, preluare inclusă.</li>
<li><strong>Safaga:</strong> la aproximativ 45 km sud de Hurghada, circa 50 de minute până la port, preluare inclusă.</li>
<li><strong>El Quseir și Port Ghalib:</strong> peste o oră de la Hurghada. La unele excursii preluarea este inclusă, la altele se adaugă o taxă – pagina excursiei spune care.</li>
</ul>
<p>Ora exactă depinde de hotelul dumneavoastră și de ordinea preluărilor. O primiți pe WhatsApp cu o zi înainte.</p></section>''')
out.append('''<section class="card" id="alegere"><h2>Ajutor la alegere</h2>
<h3>Cât costă o excursie din Hurghada?</h3>
<p>Cele mai ieftine excursii încep de la 18 € de persoană, de exemplu turul orașului El Gouna. Excursiile cu barca spre insule sunt în general între 25 € și 45 € de persoană, Abu Dabbab cu broaște țestoase și dugong costă 85 €. Cairo și Luxor încep de la 80 € până la 95 € de persoană, excursiile de mai multe zile și croazierele pe Nil costă mai mult. Prețul fiecărei excursii este pe pagina ei și încă o dată în caseta de cerere.</p>
<h3>Privat sau în grup?</h3>
<p>Excursiile de grup sunt mai ieftine pentru că prețul se împarte. Private sunt, între altele, barca rapidă privată, excursia privată la Mahmya, turul cu quadul în Makadi Bay și turul orașului El Gouna. La excursiile private plătiți pe barcă sau pe vehicul, nu de persoană.</p>
<h3>Luxor sau Cairo – care merită mai mult?</h3>
<p>Luxor este mai aproape: aproximativ patru ore într-o parte, cu Valea Regilor și Karnak în program. Cairo este mai departe, cu piramidele din Giza și Marele Muzeu Egiptean. Cu o singură zi și o primă vizită în Egipt, majoritatea oaspeților aleg Cairo; cei care au mai fost aleg mai des Luxor.</p>
<h3>Ce încape într-o săptămână de vacanță?</h3>
<p>Două sau trei excursii pe săptămână sunt realiste dacă vreți zile de plajă între ele. Un amestec funcționează bine: o excursie cu barca la o insulă, o zi în deșert și o zi de cultură. Două excursii lungi una după alta obosesc, pentru că încep devreme.</p>
<h3>Excursii cu copii</h3>
<p>Excursiile scurte cu barca și plajă se potrivesc cel mai bine cu copiii mici, la fel barca cu fund de sticlă, unde nimeni nu se udă. La quaduri copiii merg ca pasageri; gratuit sub patru ani, jumătate de preț de la cinci ani. Pe drumurile lungi spre Cairo și Luxor copiii stau multe ore în vehicul.</p>
<h3>Asistență în limba română</h3>
<p>Suntem o echipă în Hurghada și răspundem în română. Ghidul de la fața locului: limba se confirmă la rezervare, astfel încât știți dinainte la ce să vă așteptați.</p>
<h3>Să rezervați dinainte sau la fața locului?</h3>
<p>Nu cerem avans, așa că puteți rezerva și în scurt timp. Pentru intervalele cerute – apus, weekend, sărbători – merită să întrebați cu o zi sau două înainte. Anulare gratuită până la 48 de ore înainte de preluare.</p></section>''')
out.append('''<section class="card" id="sfaturi"><h2>Sfaturi pentru excursiile dumneavoastră</h2>
<ol>
<li>Rezervați excursia cu barca la începutul vacanței: dacă se schimbă vremea, rămâne timp pentru altă dată.</li>
<li>Luați mai multă apă decât credeți. La bord există băuturi, în deșert nu întotdeauna.</li>
<li>Pentru templele din Luxor și Cairo: pantofi comozi, nu costum de baie. Pământul este fierbinte și denivelat.</li>
<li>Folosiți cremă solară prietenoasă cu reciful, sau mai bine niciuna chiar înainte de snorkeling – purtați un tricou din lycra.</li>
<li>Luați bani cash pentru extra: fotografii, băuturi pe insulă, bacșiș. Plătiți la fața locului.</li>
<li>Întrebați din nou ora de preluare cu o zi înainte dacă v-ați schimbat telefonul.</li>
<li>Dacă sunteți sensibil la mișcare, luați ceva împotriva răului de mare înainte de excursia de dimineață.</li>
</ol>
<h3>Listă de bagaj</h3>
<ul><li>Prosop și costum de baie</li><li>Cremă cu factor ridicat și pălărie</li><li>Sticlă de apă</li><li>Bani cash în euro sau lire egiptene</li><li>Aparat foto sau telefon, pe barcă mai bine în husă impermeabilă</li><li>O jachetă ușoară pentru drumul de întoarcere seara</li><li>Pentru zilele de cultură: pantaloni lungi, pantofi comozi</li></ul></section>''')
ZIT=[('&bdquo;Am avut o excursie cu delfini și snorkeling foarte frumoasă! S-a ținut cont de dorințele noastre, toți au fost foarte amabili, iar mâncarea a fost din belșug și gustoasă. Cu siguranță am să rezerv din nou!&ldquo;','Tini','Excursie cu delfini și snorkeling','ro/excursie-delfin-hurghada.html'),
 ('&bdquo;O excursie minunată la El Gouna. Ghidul a fost mereu amabil, atent și de ajutor. În engleză. Ne-am simțit foarte bine îngrijiți. Dacă vreți o excursie frumoasă, alegeți-o pe aceasta.&ldquo;','Sabine','Turul orașului El Gouna','ro/toate-paginile.html'),
 ('&bdquo;Zile private la Cairo și Luxor, plus o excursie cu barca și snorkeling la Orange Bay. Șoferii noștri au fost punctuali, foarte amabili și au făcut drumul plăcut cu conversații interesante.&ldquo;','Anja','Excursii private','ro/toate-paginile.html'),
 ('&bdquo;Ghidul este cel mai drăgălaș om de pe pământ și îți împlinește orice dorință. Prețurile sunt cele mai mici, iar eu am fost de multe ori în Egipt. Serviciul este încă excelent.&ldquo;','Petra','Excursii din Hurghada','ro/toate-paginile.html')]
out.append('<section class="card"><h2>Ce au scris oaspeții</h2><div class="review-grid review-grid-2">')
for q,n,t,l in ZIT: out.append(f'<figure class="review-card"><blockquote><p>{q}</p></blockquote><figcaption class="review-name">{n}</figcaption><p class="review-trip">Excursie: <a href="/{l}">{t}</a></p></figure>')
out.append('</div></section>')
FAQ=[('Cum rezerv o excursie din Hurghada?','Trimiteți data, numărul de persoane și hotelul pe WhatsApp. Vă răspundem cu ora de preluare și prețul. Fără avans, plătiți la fața locului după excursie.'),
 ('Mă preluați de la hotel?','Da. Preluarea de la hotel este inclusă la majoritatea excursiilor, și în El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay și Safaga. Unde se aplică o taxă, pagina excursiei spune.'),
 ('Cum plătesc?','În numerar la fața locului, în euro sau lire egiptene. Nu cerem plată în avans.'),
 ('Pot anula gratuit?','Cu mai mult de 48 de ore înainte de preluare, gratuit. După aceea se aplică pașii de pe pagina de anulare.'),
 ('Ce se întâmplă la vreme rea?','Dacă o barcă nu poate pleca din cauza vântului sau a valurilor, mutăm excursia în altă zi. Nu vă costă nimic.'),
 ('Care excursie se potrivește copiilor?','Excursiile scurte cu barca și plajă, barca cu fund de sticlă și quadul ca pasager funcționează bine. Copiii sub patru ani sunt de obicei gratuit, de la cinci ani plătesc jumătate.'),
 ('Trebuie să știu să înot?','Nu. Pentru snorkeling există veste de salvare, iar echipajul vă ajută să intrați în apă. Pe barca cu fund de sticlă și în submarin nu intrați deloc în apă.'),
 ('Cât durează excursiile?','Cele mai scurte durează aproximativ două ore, excursiile cu barca spre insule șase până la opt ore, iar Cairo și Luxor iau o zi întreagă cu plecare devreme. Durata este pe pagina fiecărei excursii.'),
 ('Ghidul vorbește română?','Noi vă sfătuim în română. Limba ghidului de la fața locului se confirmă la rezervare.'),
 ('Există reduceri pentru grupuri și familii?','Pentru grupuri de la șase persoane dăm un preț de grup. Scrieți numărul de persoane în cerere și vă spunem prețul.')]
out.append('<section class="card" id="intrebari"><h2>Întrebări frecvente despre excursiile din Hurghada</h2>')
for q,a in FAQ: out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
out.append('</section></main>')
title='Ce excursie din Hurghada mi se potrivește? Ghid 2027'
desc='Ce excursie din Hurghada vi se potrivește? Zone de preluare, preț, privat sau grup, Luxor sau Cairo, sfaturi și întrebări frecvente, plus drumul spre excursia potrivită.'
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
pre=pre.replace('</head>', links+f'<link rel="alternate" hreflang="ro" href="{URL}">\n<link rel="alternate" hreflang="x-default" href="{ALT["de"]}">\n</head>')
pre=pre.replace('</head>','<style>.container > .card:not(.hero), .wrap > .card:not(.hero){background:#fff;box-shadow:0 3px 10px rgba(0,0,0,0.08);border-radius:12px;border-top:0;padding:20px;margin-top:18px}</style>\n</head>')
pre=re.sub(r'<nav class="tr-langbar".*?</nav>\n?','',pre,flags=re.S)
bar=('<nav class="tr-langbar" aria-label="Limbă"><div class="tr-langbar-in">'
 '<a href="/hurghada-ausfluege.html" hreflang="de" lang="de">DE</a>'
 '<a href="/en/hurghada-excursions.html" hreflang="en" lang="en">EN</a>'
 '<a href="/fr/excursions-hurghada-choisir.html" hreflang="fr" lang="fr">FR</a>'
 '<a href="/hu/hurgadai-kirandulas-valasztas.html" hreflang="hu" lang="hu">HU</a>'
 '<a href="/nl/excursies-hurghada-keuze.html" hreflang="nl" lang="nl">NL</a>'
 '<a href="/pl/jaka-wycieczka-hurghada.html" hreflang="pl" lang="pl">PL</a>'
 '<a href="/ro/ce-excursie-hurghada.html" hreflang="ro" lang="ro" aria-current="true">RO</a>'
 '<a href="/sv/valja-utflykt-hurghada.html" hreflang="sv" lang="sv">SV</a>'
 '</div></nav>\n')
j=pre.find('</nav>'); pre=pre[:j+6]+'\n'+bar+pre[j+6:]
open('ro/ce-excursie-hurghada.html','w',encoding='utf-8').write(pre+'\n'.join(out)+suf)
print("RO geschrieben")
