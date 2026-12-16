# -*- coding: utf-8 -*-
def tcard(href, img, alt, title, sub, price):
    return (f'<a class="tour-card" href="{href}"><picture><source srcset="{img}" type="image/webp">'
            f'<img src="{img}" width="760" height="507" loading="lazy" decoding="async" alt="{alt}"></picture>'
            f'<div class="tour-card-b"><h3>{title}</h3><span>{sub}</span><b>{price}</b></div></a>')

def tlist(items):
    return '<ul class="tour-list">' + ''.join(
        f'<li><a href="{h}">{t}</a><span>{p}</span></li>' for h, t, p in items) + '</ul>'

PRE = '''<p><a href="/touren-hurghada.html">Toate excursiile din Hurghada</a> &middot; <a href="/wuestensafaris-hurghada.html">Safari în deșert</a> &middot; <a href="/bootstouren-inseln-hurghada.html">Excursii cu barca și insule</a></p>'''

EL_GOUNA = {
 'slug': 'excursii-din-el-gouna.html',
 'de': 'el-gouna-ausfluege.html',
 'title': 'Excursii din El Gouna | Catamaran, turul orașului, deșert',
 'desc': 'Excursii din El Gouna: catamaran din portul El Gouna, tur al orașului, safari cu jeepul și excursii la insule, cu preluare de la hotel. De la 18 € de persoană.',
 'h1': 'Excursii din El Gouna',
 'breadcrumb': [('Acasă', '/'), ('Excursii din El Gouna', None)],
 'css_from': 'el-gouna-ausfluege.html',
 'facts': [('de la 18 €', 'de persoană'), ('1–8 h', 'în funcție de tur'), ('Hotel', 'preluare inclusă'), ('0 €', 'plată în avans')],
 'wa': 'Bună, mă interesează o excursie din El Gouna.',
 'sections': [
  {'h2': 'El Gouna: ce se poate face de aici', 'html': '''
<p>El Gouna se află la nord de Hurghada, pe coastă, și are propriul port, propriile plaje și o bază de navigație. De aceea două excursii pornesc direct de aici, nu din Hurghada: turul cu catamaranul și turul orașului El Gouna.</p>
<p>Pentru orice altceva sunteți preluați de la hotel și mergeți cu noi la Hurghada sau în deșert. Preluarea este inclusă în preț, iar plata se face la fața locului, după excursie.</p>'''},
  {'h2': 'Excursii din El Gouna', 'html': '<div class="tour-grid">' + ''.join([
   tcard('/ro/excursie-catamaran-el-gouna.html','/images/katamaran-el-gouna/hero.webp','Catamaran în largul coastei El Gouna','Catamaran El Gouna','Tur cu pânze din portul El Gouna','de la 70 € de persoană'),
   tcard('/ro/excursie-el-gouna-oras.html','/images/el-gouna-stadtfuehrung/hero.webp','Străzi și canale din El Gouna','Turul orașului El Gouna','Orașul în sine, pe jos','de la 18 € de persoană'),
   tcard('/ro/safari-jeep-om-dalfa.html','/images/um-dalfa-jeep-safari/hero.webp','Peisaj de deșert lângă Hurghada, în safari cu jeepul','Safari cu jeepul la Om Dalfa','O zi în deșert cu jeepul','de la 40 € de persoană'),
  ]) + '</div>' + tlist([
   ('/ro/excursie-insula-paradise-hurghada.html','Insula Paradise','de la 45 €'),
   ('/ro/excursie-sharm-el-naga-hurghada.html','Sharm El Naga','de la 35 €'),
   ('/ro/excursie-insula-utopia-hurghada.html','Insula Utopia','de la 60 €'),
   ('/ro/excursie-templul-dendera.html','Templul Dendera','de la 70 €'),
   ('/ro/excursie-calarie-hurghada.html','Călărie pe plajă','de la 25 €'),
   ('/buggytour/','Tur cu buggy în Makadi Bay','de la 50 €'),
  ])},
  {'h2': 'Cum se desfășoară ziua din El Gouna', 'html': '''
<p>Două excursii pornesc chiar din El Gouna: turul cu catamaranul din port și turul orașului. La ambele nu este nevoie de transfer la Hurghada.</p>
<p>Toate celelalte excursii vă preiau de la hotelul din El Gouna. El Gouna este la nord de Hurghada, deci drumul este mai lung decât de la un hotel din Hurghada. Pentru excursii de o zi ca Luxor sau Cairo asta înseamnă o plecare mai devreme. Ora exactă de preluare o stabilim la rezervare, nu este fixă pe pagină.</p>
<p>Transfer aeroport: <a href="/transfer-hurghada.html">transfer aeroportul Hurghada</a> de la 15 € de persoană.</p>'''},
  {'h2': 'Păreri de la oaspeți din El Gouna', 'html': '''
<p>Reacții reale de la oaspeți care au făcut această excursie cu noi.</p>
<p>„O excursie foarte frumoasă la El Gouna. Ghidul a fost mereu amabil, atent și săritor. Vorbea germană. Ne-am simțit foarte bine. Dacă vreți o excursie reușită, alegeți ghidul nostru. Ne vedem cu siguranță din nou.”</p>'''},
  {'h2': 'Plata', 'html': '<p>Plata se face la fața locului, după excursie.</p>'},
  {'h2': 'Întrebări frecvente', 'faq': True, 'html': '''
<details><summary>Cine mă preia în El Gouna?</summary><p>Vă preluăm de la hotelul din El Gouna, preluarea este inclusă în prețul excursiilor. Spuneți-ne la cerere hotelul și numărul camerei.</p></details>
<details><summary>Care excursie pornește direct din El Gouna?</summary><p>Turul cu catamaranul din port și turul orașului El Gouna.</p></details>
<details><summary>Trebuie să mă trezesc devreme pentru excursiile de o zi?</summary><p>El Gouna este la nord de Hurghada, deci drumul este mai lung. Ora exactă de preluare o stabilim la rezervare.</p></details>
<details><summary>Cât costă o excursie din El Gouna?</summary><p>Turul orașului de la 18 € de persoană, turul cu catamaranul de la 70 €, safariul cu jeepul de la 40 €. Plata se face la fața locului.</p></details>'''},
  {'h2': 'De citit înainte de rezervare', 'html': '''
<ul><li><a href="/ratgeber/hurghada-inseln-vergleich-2027.html">Comparația insulelor din Hurghada</a></li><li><a href="/ratgeber/privates-speedboot-oder-gruppenboot-2027.html">Barcă rapidă privată sau barcă de grup?</a></li></ul>
''' + PRE},
 ],
}

MAKADI = {
 'slug': 'excursii-din-makadi-bay.html',
 'de': 'makadi-bay-ausfluege.html',
 'title': 'Excursii din Makadi Bay | ATV, buggy și insule',
 'desc': 'Excursii din Makadi Bay: tururi cu ATV-ul și cu buggy direct din fața resortului, două până la patru ore, plus excursii la insulele din Marea Roșie.',
 'h1': 'Excursii din Makadi Bay',
 'breadcrumb': [('Acasă', '/'), ('Excursii din Makadi Bay', None)],
 'css_from': 'makadi-bay-ausfluege.html',
 'facts': [('de la 25 €', 'de persoană'), ('2–4 h', 'ATV și buggy'), ('Hotel', 'preluare inclusă'), ('0 €', 'plată în avans')],
 'wa': 'Bună, mă interesează o excursie din Makadi Bay.',
 'sections': [
  {'h2': 'Ce se poate face din Makadi Bay', 'html': '''
<p>Makadi Bay se află la sud de Hurghada, pe coastă, iar deșertul începe imediat în spatele resorturilor. De aceea tururile cu ATV-ul și cu buggy au aici cel mai scurt drum: sunteți preluați de la hotel și sunteți înapoi după două până la patru ore.</p>
<p>Cine are mai mult timp pleacă din Makadi Bay și spre insulele și locurile de scufundare din Marea Roșie. Preluarea este inclusă în prețul excursiilor, iar plata se face la fața locului, după excursie.</p>'''},
  {'h2': 'ATV și buggy din Makadi Bay', 'html': '<div class="tour-grid">' + ''.join([
   tcard('/ro/tur-atv-makadi-bay-dimineata.html','/images/quad-makadi-bay/quad-makadi-bay-gruppe-1200.jpg','Tur cu ATV-ul în Makadi Bay','Tur cu ATV-ul în Makadi Bay, dimineața','Aproximativ două ore prin deșert, grupuri mici','de la 25 € de persoană'),
   tcard('/buggytour/','/images/wueste-hurghada/wueste-hurghada-3.jpg','Deșert lângă Hurghada','Tur cu buggy în Makadi Bay','Trei-patru ore, opțional sat beduin și plimbare cu cămila','de la 50 € de persoană'),
   tcard('/ro/tur-atv-doua-ore-hurghada.html','/images/2-stunden-quadtour/quad-am-strand-hurghada.jpg','ATV pe plajă lângă Hurghada','Tur cu ATV-ul de două ore','Apus la mare, fără sat beduin','de la 25 € de persoană'),
  ]) + '</div>'},
  {'h2': 'De citit înainte de rezervare', 'html': '''
<ul><li><a href="/beste-quad-tour-makadi-bay-ohne-beduinendorf.html">Cel mai bun tur cu ATV-ul în Makadi Bay, fără sat beduin</a></li><li><a href="/quad-makadi-bay-ohne-beduinendorf-erfahrungen.html">ATV în Makadi Bay fără sat beduin: experiențe</a></li><li><a href="/quad-makadi-bay-sunset-oder-vormittag-vergleich.html">Apus sau dimineață: comparația</a></li></ul>'''},
  {'h2': 'Sosire și transfer', 'html': '''
<p>Preluarea de la hotelul din Makadi Bay este inclusă în prețul excursiilor. Spuneți-ne la cerere hotelul și numărul camerei, iar ora de preluare o stabilim împreună.</p>
<p>Dacă aveți nevoie doar de transferul de la aeroport: <a href="/transfer-makadi-bay.html">transfer aeroportul Hurghada – Makadi Bay</a> de la 15 € de persoană.</p>'''},
  {'h2': 'Plata', 'html': '<p>Plata se face la fața locului, după excursie.</p>'},
  {'h2': 'Întrebări frecvente', 'faq': True, 'html': '''
<details><summary>Cine mă preia în Makadi Bay?</summary><p>Vă preluăm de la hotelul din Makadi Bay, preluarea este inclusă în preț. Spuneți-ne la cerere hotelul și numărul camerei.</p></details>
<details><summary>Cât durează tururile?</summary><p>Turul de dimineață durează aproximativ două ore, turul cu buggy aproximativ trei până la patru ore.</p></details>
<details><summary>Cât costă?</summary><p>De la 25 € de persoană. Plata se face la fața locului, după excursie. Nu este nevoie de avans.</p></details>
<details><summary>Trebuie să aduc echipament?</summary><p>Nu, instructajul și echipamentul de siguranță sunt asigurate.</p></details>
<details><summary>Cum vă contactez?</summary><p>Pe WhatsApp, zilnic între 6:00 și 22:00.</p></details>'''},
  {'h2': 'Toate excursiile', 'html': '''
<p><a href="/touren-hurghada.html">Toate excursiile din Hurghada</a> &middot; <a href="/wuestensafaris-hurghada.html">Safari în deșert</a> &middot; <a href="/ro/safari-cu-atv-hurghada-2027.html">Safari cu ATV-ul în Hurghada</a> &middot; <a href="/bootstouren-inseln-hurghada.html">Excursii cu barca și insule</a></p>'''},
 ],
}

SAHL = {
 'slug': 'excursii-din-sahl-hasheesh.html',
 'de': 'sahl-hasheesh-ausfluege.html',
 'title': 'Excursii din Sahl Hasheesh | ATV, buggy, insule',
 'desc': 'Excursii din Sahl Hasheesh: tururi cu ATV-ul și cu buggy cu plecare directă de la hotel, excursii la insule și la temple, cu preluare inclusă.',
 'h1': 'Excursii din Sahl Hasheesh',
 'breadcrumb': [('Acasă', '/'), ('Excursii din Sahl Hasheesh', None)],
 'css_from': 'sahl-hasheesh-ausfluege.html',
 'facts': [('de la 25 €', 'de persoană'), ('2–8 h', 'în funcție de tur'), ('Hotel', 'preluare inclusă'), ('0 €', 'plată în avans')],
 'wa': 'Bună, mă interesează o excursie din Sahl Hasheesh.',
 'sections': [
  {'h2': 'Sahl Hasheesh: ce se poate face de aici', 'html': '''
<p>Sahl Hasheesh se află la sud de Hurghada, într-un golf propriu, cu plajă lungă și promenadă. Tururile cu ATV-ul și cu buggy pornesc și de aici, deci drumul este scurt și sunteți înapoi la hotel după două până la patru ore.</p>
<p>Pentru insule și excursii de o zi vă preluăm de la hotel și mergem la Hurghada, la barcă. Preluarea este inclusă în preț, iar plata se face la fața locului.</p>'''},
  {'h2': 'Excursii din Sahl Hasheesh', 'html': tlist([
   ('/ro/tur-atv-makadi-bay-dimineata.html','Tur cu ATV-ul în Makadi Bay (dimineața)','de la 25 €'),
   ('/ro/tur-atv-doua-ore-hurghada.html','Tur cu ATV-ul de două ore (apus)','de la 25 €'),
   ('/buggytour/','Tur cu buggy în Makadi Bay','de la 50 €'),
   ('/ro/excursie-insula-paradise-hurghada.html','Insula Paradise','de la 45 €'),
   ('/ro/excursie-calarie-hurghada.html','Călărie pe plajă','de la 25 €'),
   ('/ro/excursie-templul-dendera.html','Templul Dendera','de la 70 €'),
   ('/ro/curs-padi-open-water-hurghada.html','Curs PADI Open Water','preț la cerere'),
  ])},
  {'h2': 'Cum se desfășoară ziua din Sahl Hasheesh', 'html': '''
<p>Tururile cu ATV-ul și cu buggy menționează Sahl Hasheesh ca loc de plecare, deci sunteți preluați de la hotel și mergeți direct în deșert, nu mai întâi la Hurghada.</p>
<p>La excursiile cu barca se merge la portul din Hurghada, deci ziua începe cu transferul. Cât durează transferul nu scrie pe nicio pagină; ora de preluare o stabilim la rezervare.</p>
<p>Transfer aeroport: <a href="/transfer-sahl-hasheesh.html">transfer aeroportul Hurghada – Sahl Hasheesh</a> de la 15 € de persoană.</p>'''},
  {'h2': 'Plata', 'html': '<p>Plata se face la fața locului.</p>'},
  {'h2': 'Întrebări frecvente', 'faq': True, 'html': '''
<details><summary>Cine mă preia?</summary><p>Vă preluăm de la hotel, preluarea este inclusă în preț. Spuneți-ne la cerere hotelul și numărul camerei.</p></details>
<details><summary>Tururile cu ATV-ul pornesc din Sahl Hasheesh?</summary><p>Da, tururile cu ATV-ul și cu buggy menționează Sahl Hasheesh ca loc de preluare.</p></details>
<details><summary>Cum ajung la excursiile cu barca?</summary><p>Cu transferul la portul din Hurghada. Preluarea este inclusă în preț, ora de preluare o stabilim la rezervare.</p></details>
<details><summary>Cât costă o excursie din Sahl Hasheesh?</summary><p>ATV-ul și turul cu buggy de la 25 €, turul cu buggy de la 50 € de persoană. Plata se face la fața locului.</p></details>'''},
  {'h2': 'De citit înainte de rezervare', 'html': '''
<ul><li><a href="/ratgeber/hurghada-inseln-vergleich-2027.html">Comparația insulelor din Hurghada</a></li><li><a href="/ratgeber/privates-speedboot-oder-gruppenboot-2027.html">Barcă rapidă privată sau barcă de grup?</a></li></ul>
''' + PRE},
 ],
}

SOMA = {
 'slug': 'excursii-din-soma-bay.html',
 'de': 'soma-bay-ausfluege.html',
 'title': 'Excursii din Soma Bay | ATV, buggy, călărie',
 'desc': 'Excursii din Soma Bay: tururi cu ATV-ul și cu buggy cu preluare de la hotel, călărie pe plajă și excursii la insule. De la 25 € de persoană.',
 'h1': 'Excursii din Soma Bay',
 'breadcrumb': [('Acasă', '/'), ('Excursii din Soma Bay', None)],
 'css_from': 'soma-bay-ausfluege.html',
 'facts': [('de la 25 €', 'de persoană'), ('2–4 h', 'în funcție de tur'), ('Hotel', 'preluare inclusă'), ('0 €', 'plată în avans')],
 'wa': 'Bună, mă interesează o excursie din Soma Bay.',
 'sections': [
  {'h2': 'Soma Bay: ce se poate face de aici', 'html': '''
<p>Soma Bay se află la sud de Hurghada, pe o peninsulă proprie, cu recif chiar în fața hotelului. Tururile cu ATV-ul și cu buggy menționează Soma Bay ca loc de preluare, deci mergeți direct de acolo în deșert.</p>
<p>Pentru orice altceva vă preluăm de la hotel. Preluarea este inclusă în preț, iar plata se face la fața locului.</p>'''},
  {'h2': 'Excursii din Soma Bay', 'html': tlist([
   ('/ro/tur-atv-makadi-bay-dimineata.html','Tur cu ATV-ul în Makadi Bay (dimineața)','de la 25 €'),
   ('/ro/tur-atv-doua-ore-hurghada.html','Tur cu ATV-ul de două ore (apus)','de la 25 €'),
   ('/buggytour/','Tur cu buggy în Makadi Bay','de la 50 €'),
   ('/ro/excursie-calarie-hurghada.html','Călărie pe plajă','de la 25 €'),
  ])},
  {'h2': 'Cum se desfășoară ziua din Soma Bay', 'html': '''
<p>Tururile cu ATV-ul și cu buggy menționează Soma Bay ca loc de preluare. Sunteți preluați de la hotel și mergeți în deșert, fără să treceți mai întâi prin Hurghada.</p>
<p>Soma Bay se află la sud de Hurghada, deci drumul până la excursiile cu barca este mai lung. Cât de lung nu scrie pe nicio pagină; ora de preluare o stabilim la rezervare.</p>'''},
  {'h2': 'Plata', 'html': '<p>Plata se face la fața locului.</p>'},
  {'h2': 'Întrebări frecvente', 'faq': True, 'html': '''
<details><summary>Cine mă preia în Soma Bay?</summary><p>Vă preluăm de la hotel, preluarea este inclusă în preț. Spuneți-ne la cerere hotelul și numărul camerei.</p></details>
<details><summary>Turul cu ATV-ul pornește din Soma Bay?</summary><p>Da, tururile cu ATV-ul și cu buggy menționează Soma Bay ca loc de preluare.</p></details>
<details><summary>Există transfer de la aeroport la Soma Bay?</summary><p>Pe pagină nu există încă un transfer dedicat. Scrieți-ne și îl organizăm.</p></details>
<details><summary>Cât costă o excursie din Soma Bay?</summary><p>ATV-ul de la 25 €, turul cu buggy de la 50 €, călăria de la 25 € de persoană. Plata se face la fața locului.</p></details>'''},
  {'h2': 'De citit înainte de rezervare', 'html': '''
<ul><li><a href="/ratgeber/hurghada-inseln-vergleich-2027.html">Comparația insulelor din Hurghada</a></li><li><a href="/ratgeber/privates-speedboot-oder-gruppenboot-2027.html">Barcă rapidă privată sau barcă de grup?</a></li></ul>
''' + PRE},
 ],
}

MARSA = {
 'slug': 'excursii-din-marsa-alam.html',
 'de': 'marsa-alam-ausfluege.html',
 'title': 'Excursii din Marsa Alam | Abu Dabbab, țestoase și dugong',
 'desc': 'Excursii din Marsa Alam: Abu Dabbab, golful mic cu iarbă de mare, cu țestoase și dugong, la un drum mai scurt decât din Hurghada. Prețul se confirmă înainte de rezervare.',
 'h1': 'Excursii din Marsa Alam',
 'breadcrumb': [('Acasă', '/'), ('Excursii din Marsa Alam', None)],
 'css_from': 'marsa-alam-ausfluege.html',
 'facts': [('la cerere', 'preț'), ('Hotel', 'preluare inclusă'), ('0 €', 'plată în avans')],
 'wa': 'Bună, stau în Marsa Alam și mă interesează o excursie.',
 'sections': [
  {'h2': 'Marsa Alam: ce se poate face de aici', 'html': '''
<p>Abu Dabbab, golful mic cu iarbă de mare, se află la sud de Marsa Alam. De aici drumul este clar mai scurt decât din Hurghada, iar prețul mai mic. Spuneți-ne unde locuiți și vă spunem prețul înainte de rezervare.</p>
<p>Ce pornește din Hurghada este pe paginile excursiilor. Dacă locuiți în Marsa Alam, scrieți-ne oricum: vă spunem ce se poate face de acolo și ce nu.</p>'''},
  {'h2': 'Excursii din Marsa Alam', 'html': tlist([
   ('/ro/excursie-abu-dabbab-marsa-alam.html','Abu Dabbab – țestoase și dugong','de la 85 € din Hurghada'),
   ('/hurghada-private-transfer.html','Transfer privat (și pentru Marsa Alam)','preț la cerere'),
  ])},
  {'h2': 'Cum se desfășoară ziua din Marsa Alam', 'html': '''
<p>Din Marsa Alam drumul până la Abu Dabbab este scurt, deci ziua este mai relaxată decât din Hurghada.</p>'''},
  {'h2': 'Plata', 'html': '<p>Plata se face la fața locului, fără plată în avans.</p>'},
  {'h2': 'Întrebări frecvente', 'faq': True, 'html': '''
<details><summary>Cât costă o excursie din Marsa Alam?</summary><p>Abu Dabbab de la 85 € de persoană, plecând din Hurghada. Din Marsa Alam drumul este mai scurt și prețul mai mic; spuneți-ne unde locuiți și vă spunem prețul dinainte.</p></details>
<details><summary>Unde se află Abu Dabbab?</summary><p>Într-un golf mic la sud de Marsa Alam, cu iarbă de mare chiar în fața plajei.</p></details>
<details><summary>Se văd sigur dugongi și țestoase?</summary><p>Dugongii și țestoasele sunt animale sălbatice. Este probabil să le vedeți, dar nu este garantat.</p></details>
<details><summary>Cine mă preia?</summary><p>Vă preluăm de la hotel. Spuneți-ne la cerere hotelul și numărul camerei.</p></details>
<details><summary>Cum plătesc?</summary><p>La fața locului, fără plată în avans.</p></details>'''},
  {'h2': 'De citit înainte de rezervare', 'html': '''
<ul><li><a href="/ratgeber/hurghada-inseln-vergleich-2027.html">Comparația insulelor din Hurghada</a></li><li><a href="/ratgeber/privates-speedboot-oder-gruppenboot-2027.html">Barcă rapidă privată sau barcă de grup?</a></li></ul>
''' + PRE},
 ],
}
PAGES = [EL_GOUNA, MAKADI, SAHL, SOMA, MARSA]
