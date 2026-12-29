#!/usr/bin/env python3
"""Schwedische Planungsseite /sv/valja-utflykt-hurghada.html"""
import re
donor = open('sv/orange-bay-hurghada.html', encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/sv/valja-utflykt-hurghada.html'
ALT = {'de':'https://pyramidenreisen.eu/hurghada-ausfluege.html','en':'https://pyramidenreisen.eu/en/hurghada-excursions.html',
 'nl':'https://pyramidenreisen.eu/nl/excursies-hurghada-keuze.html','fr':'https://pyramidenreisen.eu/fr/excursions-hurghada-choisir.html',
 'hu':'https://pyramidenreisen.eu/hu/hurgadai-kirandulas-valasztas.html'}
L='sv/alla-utflykter.html'
G=[('oar','Öar och båtturer',
  "De flesta turer går till öarna och sandbankarna utanför kusten. Det är mest gruppturer med lunch ombord, några går med privat båt. Vill du bara ha en halvdag tar du glasbottenbåten eller den två timmar långa turen till sandbanken.",
  [('Orange Bay','25','sv/orange-bay-hurghada.html'),('Hula Hula Island','25','sv/hula-hula-island-hurghada.html'),('Mahmya','80','sv/mahmya-on-hurghada.html')]),
 ('kultur','Kairo, Luxor och kultur',
  "Luxor ligger ungefär fyra timmar bort per väg, Kairo något mer. I gengäld får du de stora gravarna och templen. Det finns dagsturer och varianter med flyg; på två dagar kan du kombinera båda.",
  [('Luxor-utflykt','80','sv/luxor-utflykt-hurghada.html'),('Pyramiderna i Giza','95','sv/pyramidutflykt-hurghada.html'),('Kairo på två dagar','155','sv/kairo-tva-dagar.html')]),
 ('oken','Öken, quad och ridning',
  "Du åker ut i öknen bakom Hurghada med quad, buggy, jeep eller till häst. Två timmar quad börjar på 25 € per person, längre safaris med beduinby och middag kostar mer. Barn åker med som passagerare, gratis under fyra år.",
  [('Quad i Makadi Bay','25','sv/quad-makadi-bay-morgon.html'),('Quad vid solnedgång','25','sv/quad-makadi-bay-solnedgang.html')]),
 ('dykning','Dykning och snorkling',
  "För dykare finns prova-på-dyk och PADI-kurser, för snorklare guidade revturer. Vill du hellre hålla dig torr ser du revet från glasbottenbåten eller ubåten.",
  [('Delfintur med snorkling','30','sv/delfintur-hurghada.html'),('Glasbottenbåt','20','sv/glasbottenbat-hurghada.html')]),
 ('privat','Turer du bokar privat',
  "Några turer är bara dina: den privata speedbåten, den privata Mahmya-turen, quadturen i Makadi Bay och stadsrundturen i El Gouna. På dem betalar du per båt eller per fordon, inte per person.",
  [('Delfiner med speedbåt','25','sv/delfin-speedboat-hurghada.html'),('Giftun med speedbåt','40','sv/giftun-speedboot.html')]),
 ('paket','Paket med flera turer',
  "Fem paket samlar flera upplevelser i en bokning. De passar dig som vill se mycket under en vecka utan att boka varje dag separat.",
  [])]
out=['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Brödsmulor"><a href="/sv/">Hem</a> › <span>Utflykter från Hurghada</span></nav>')
out.append('<h1>Vilken utflykt från Hurghada passar mig?</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Upphämtning i Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay och Safaga. Den här sidan hjälper dig att välja – hela listan med pris och längd finns på <a href="/sv/alla-utflykter.html">alla utflykter</a>.</p>')
out.append('''<div class="card">
<p>Hurghada är utgångspunkten: härifrån åker vi till öarna i Röda havet, ut i öknen bakom staden och på de långa dagsturerna till Kairo och Luxor. Du hämtas på hotellet, inte bara i Hurghada utan också i El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay och Safaga. Du betalar på plats, efter turen.</p>
<p>Sidan hjälper dig att välja: vilken sorts tur som passar dig, vad den kostar, hur länge du är borta och vad du ska ta med. Hela listan med pris och längd finns på sin egen sida; de sex grupperna här leder dig dit, och vad en tur innehåller står på turerns egen sida.</p>
<p>Bokningen går via WhatsApp: skicka datum, antal personer och hotell, så bekräftar vi upphämtningstid och pris. Vi begär ingen förskottsbetalning.</p>
</div>''')
out.append('<nav class="card" aria-label="Innehåll"><h2>På den här sidan</h2><ul style="columns:2;margin:0;padding-left:18px;line-height:1.8">')
for k,t,x,l in G: out.append(f'<li><a href="#{k}">{t}</a></li>')
out.append('<li><a href="#hamtning">Upphämtning på hotellet</a></li><li><a href="#planering">Hjälp att välja</a></li><li><a href="#tips">Tips</a></li><li><a href="#fragor">Vanliga frågor</a></li></ul></nav>')
for k,t,x,links in G:
    out.append(f'<section class="card" id="{k}"><h2>{t}</h2><p>{x}</p>')
    if links: out.append('<p>Till exempel: '+' · '.join(f'<a href="/{u}">{n} från {p} €</a>' for n,p,u in links)+'</p>')
    out.append(f'<p><a href="/{L}">Alla utflykter från Hurghada och Marsa Alam</a></p></section>')
out.append('''<section class="card" id="hamtning"><h2>Upphämtning på hotellet</h2>
<p>Vi hämtar dig på hotellet och kör dig tillbaka. Upphämtningen ingår i priset, utan transfertillägg, även utanför Hurghada.</p>
<ul>
<li><strong>Hurghada:</strong> upphämtning på hotellet, ingår i priset.</li>
<li><strong>El Gouna:</strong> cirka 25 km norr om Hurghada, ungefär 35 minuter till hamnen, upphämtning ingår.</li>
<li><strong>Sahl Hasheesh:</strong> cirka 30 km söder om Hurghada, ungefär 40 minuter till hamnen, upphämtning ingår.</li>
<li><strong>Soma Bay:</strong> cirka 20 km söder om Hurghada, ungefär 30 minuter till hamnen, upphämtning ingår.</li>
<li><strong>Safaga:</strong> cirka 45 km söder om Hurghada, ungefär 50 minuter till hamnen, upphämtning ingår.</li>
<li><strong>El Quseir och Port Ghalib:</strong> drygt en timme från Hurghada. På några turer ingår upphämtningen, på andra tillkommer ett tillägg – det står på turnes sida.</li>
</ul>
<p>Exakt tid beror på ditt hotell och ordningen för upphämtningarna. Du får den via WhatsApp dagen innan.</p></section>''')
out.append('''<section class="card" id="planering"><h2>Hjälp att välja</h2>
<h3>Vad kostar en utflykt från Hurghada?</h3>
<p>De billigaste turerna börjar på 18 € per person, till exempel stadsrundturen i El Gouna. Båtturerna till öarna ligger oftast mellan 25 € och 45 € per person, Abu Dabbab med sköldpaddor och dugong kostar 85 €. Kairo och Luxor börjar på 80 € till 95 € per person, turer över flera dagar och Nilkryssningar kostar mer. Priset för varje tur står på dess sida och igen i förfrågningsrutan.</p>
<h3>Privat eller i grupp?</h3>
<p>Gruppturer är billigare eftersom kostnaden delas. Privat är bland annat den privata speedbåten, den privata Mahmya-turen, quadturen i Makadi Bay och stadsrundturen i El Gouna. På privata turer betalar du per båt eller per fordon, inte per person.</p>
<h3>Luxor eller Kairo – vilket är värt mer?</h3>
<p>Luxor ligger närmare: ungefär fyra timmar per väg, med Konungarnas dal och Karnak på programmet. Kairo ligger längre bort, med pyramiderna i Giza och Grand Egyptian Museum. Med en dag och ett första besök i Egypten väljer de flesta Kairo; den som varit här förut väljer oftare Luxor.</p>
<h3>Vad hinner man på en vecka?</h3>
<p>Två eller tre turer i veckan är realistiskt om du vill ha stranddagar emellan. En blandning fungerar bra: en båttur till en ö, en dag i öknen och en kulturdag. Två långa dagsturer efter varandra är tröttsamt eftersom de börjar tidigt.</p>
<h3>Turer med barn</h3>
<p>Korta båtturer med strand passar bäst med små barn, liksom glasbottenbåten där ingen blir blöt. På quadturer åker barnen med som passagerare; gratis under fyra år, halva priset från fem. På de långa resorna till Kairo och Luxor sitter barnen många timmar i fordonet.</p>
<h3>Hjälp på svenska</h3>
<p>Vi är ett team i Hurghada och svarar på svenska. Guiden på plats: språket bekräftas vid bokningen, så du vet i förväg vad som gäller.</p>
<h3>Boka i förväg eller på plats?</h3>
<p>Vi begär ingen förskottsbetalning, så du kan boka med kort varsel. För populära tider – solnedgång, helg, helgdagar – är det ändå värt att fråga en dag eller två innan. Gratis avbokning fram till 48 timmar före upphämtningen.</p></section>''')
out.append('''<section class="card" id="tips"><h2>Tips för dina turer</h2>
<ol>
<li>Boka båtturen tidigt under semestern: blir vädret sämre finns tid för ett annat datum.</li>
<li>Ta med mer vatten än du tror. Ombord finns dryck, i öknen inte alltid.</li>
<li>Till templen i Luxor och Kairo: stadiga skor, ingen badklädsel. Marken är het och ojämn.</li>
<li>Använd revvänlig solkräm, eller ännu hellre ingen precis före snorklingen – ta på en lycratröja.</li>
<li>Ta med kontanter till extra: foton, dryck på ön, dricks. Du betalar på plats.</li>
<li>Fråga igen om upphämtningstiden dagen innan om du bytt telefon.</li>
<li>Är du känslig för rörelse, ta något mot åksjuka före morgonens båttur.</li>
</ol>
<h3>Packlista</h3>
<ul><li>Handduk och badkläder</li><li>Hög solskyddsfaktor och hatt</li><li>Vattenflaska</li><li>Kontanter i euro eller egyptiska pund</li><li>Kamera eller telefon, helst i vattentätt fodral på båten</li><li>En lätt jacka för kvällsresan hem</li><li>Till kulturdagar: långbyxor, stadiga skor</li></ul></section>''')
ZIT=[('&bdquo;Vi hade en riktigt fin delfin- och snorkeltur! De lyssnade på vad vi ville, alla var väldigt trevliga och maten var riklig och god. Vi skulle boka igen när som helst.&ldquo;','Tini','Delfintur med snorkling','sv/delfintur-hurghada.html'),
 ('&bdquo;En underbar tur till El Gouna. Guiden var alltid vänlig, uppmärksam och hjälpsam. På engelska. Vi kände oss mycket väl omhändertagna. Vill du ha en fin tur, välj den här.&ldquo;','Sabine','Stadsrundtur i El Gouna','sv/el-gouna-stadsrundtur.html'),
 ('&bdquo;Privata dagsturer till Kairo och Luxor plus en båttur med snorkling till Orange Bay. Våra chaufförer var punktliga, mycket trevliga och gjorde restiden angenäm med intressanta samtal.&ldquo;','Anja','Privata turer','sv/alla-utflykter.html'),
 ('&bdquo;Guiden är den raraste människan på jorden och uppfyller alla önskemål. Priserna är de lägsta som finns, och jag har varit i Egypten många gånger. Servicen är fortfarande utmärkt.&ldquo;','Petra','Turer från Hurghada','sv/alla-utflykter.html')]
out.append('<section class="card"><h2>Vad gästerna skrev</h2><div class="review-grid review-grid-2">')
for q,n,t,l in ZIT: out.append(f'<figure class="review-card"><blockquote><p>{q}</p></blockquote><figcaption class="review-name">{n}</figcaption><p class="review-trip">Tur: <a href="/{l}">{t}</a></p></figure>')
out.append('</div></section>')
FAQ=[('Hur bokar jag en utflykt från Hurghada?','Skicka datum, antal personer och hotell via WhatsApp. Du får upphämtningstid och pris tillbaka. Ingen förskottsbetalning, du betalar på plats efter turen.'),
 ('Blir jag hämtad på mitt hotell?','Ja. Upphämtning på hotellet ingår i de flesta turer, även i El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay och Safaga. Där ett tillägg gäller står det på turnes sida.'),
 ('Hur betalar jag?','Kontant på plats, i euro eller egyptiska pund. Vi begär ingen förskottsbetalning.'),
 ('Kan jag avboka gratis?','Mer än 48 timmar före upphämtningen gratis. Därefter gäller stegen på avbokningssidan.'),
 ('Vad händer vid dåligt väder?','Kan en båt inte gå ut på grund av vind eller vågor flyttar vi turen till en annan dag. Det kostar dig inget.'),
 ('Vilken tur passar barn?','Korta båtturer med strand, glasbottenbåten och quadturen som passagerare fungerar bra. Barn under fyra år är oftast gratis, från fem betalar de halva priset.'),
 ('Måste jag kunna simma?','Nej. Till snorklingen finns flytvästar och besättningen hjälper dig i. På glasbottenbåten och ubåten går du inte i vattnet alls.'),
 ('Hur länge varar turerna?','De kortaste varar ungefär två timmar, båtturerna till öarna sex till åtta timmar, och Kairo och Luxor tar en hel dag med tidig start. Längden står på varje turns sida.'),
 ('Talar guiderna svenska?','Vi ger råd på svenska. Guidens språk på plats bekräftas vid bokningen.'),
 ('Finns rabatt för grupper och familjer?','För grupper från sex personer ger vi ett gruppris. Skriv antalet personer i din förfrågan så anger vi priset.')]
out.append('<section class="card" id="fragor"><h2>Vanliga frågor om utflykter från Hurghada</h2>')
for q,a in FAQ: out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
out.append('</section></main>')
title='Vilken utflykt från Hurghada passar mig? Guide 2027'
desc='Vilken utflykt från Hurghada passar dig? Upphämtningsområden, pris, privat eller grupp, Luxor eller Kairo, tips och vanliga frågor, och vägen till rätt tur.'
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
pre=pre.replace('</head>', links+f'<link rel="alternate" hreflang="sv" href="{URL}">\n<link rel="alternate" hreflang="x-default" href="{ALT["de"]}">\n</head>')
pre=pre.replace('</head>','<style>.container > .card:not(.hero), .wrap > .card:not(.hero){background:#fff;box-shadow:0 3px 10px rgba(0,0,0,0.08);border-radius:12px;border-top:0;padding:20px;margin-top:18px}</style>\n</head>')
pre=re.sub(r'<nav class="tr-langbar".*?</nav>\n?','',pre,flags=re.S)
bar=('<nav class="tr-langbar" aria-label="Språk"><div class="tr-langbar-in">'
 '<a href="/hurghada-ausfluege.html" hreflang="de" lang="de">DE</a>'
 '<a href="/en/hurghada-excursions.html" hreflang="en" lang="en">EN</a>'
 '<a href="/fr/excursions-hurghada-choisir.html" hreflang="fr" lang="fr">FR</a>'
 '<a href="/hu/hurgadai-kirandulas-valasztas.html" hreflang="hu" lang="hu">HU</a>'
 '<a href="/nl/excursies-hurghada-keuze.html" hreflang="nl" lang="nl">NL</a>'
 '<a href="/sv/valja-utflykt-hurghada.html" hreflang="sv" lang="sv" aria-current="true">SV</a>'
 '</div></nav>\n')
j=pre.find('</nav>'); pre=pre[:j+6]+'\n'+bar+pre[j+6:]
open('sv/valja-utflykt-hurghada.html','w',encoding='utf-8').write(pre+'\n'.join(out)+suf)
print("SV geschrieben")
