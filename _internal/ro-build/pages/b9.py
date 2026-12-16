# -*- coding: utf-8 -*-
def card(href, img, alt, title, price=''):
    p = f'<p>{price}</p>' if price else '<p></p>'
    return (f'<a class="tcard" href="{href}"><img src="{img}" alt="{alt}" loading="lazy" decoding="async">'
            f'<div class="tcard-b"><h3>{title}</h3>{p}</div></a>')

INSELN = {
 'slug': 'insule-si-bancuri-de-nisip-hurghada.html',
 'de': 'inseln-hurghada.html',
 'title': 'Insule și bancuri de nisip din Hurghada | Prețuri și durate',
 'desc': 'Insule și bancuri de nisip din Hurghada: White Island, Orange Bay, Magawish, Eden, Utopia, Waves, Ozirea și Amwaj, cu preț și durată pentru fiecare excursie.',
 'h1': 'Insule și bancuri de nisip din Hurghada',
 'breadcrumb': [('Acasă', '/'), ('Excursii cu barca și insule', '/bootstouren-inseln-hurghada.html'), ('Insule și bancuri de nisip', None)],
 'tgrid': True,
 'wa': 'Bună, mă interesează o excursie la o insulă din Hurghada.',
 'sections': [
  {'html': '''
<p>În fața Hurghadei sunt zeci de insule și bancuri de nisip, fiecare cu caracterul lui: bancul alb de la Insula White, laguna de la Orange Bay, coralii din fața insulei Magawish. Majoritatea excursiilor urmează același tipar: preluare dimineața, ieșire cu barca, una sau două opriri de snorkeling, timp pe plajă, masa la bord la amiază, întoarcere după-amiaza.</p>
<p>Diferența stă în barcă, în mărimea grupului și în cât timp petreceți efectiv pe plajă. De aceea la fiecare excursie scrie cât durează și prin ce se deosebește de celelalte. Prețul și data sunt pe pagina fiecărei excursii.</p>'''},
  {'h2': 'Excursiile', 'html': '<div class="tgrid">' + ''.join([
   card('/ro/excursie-insula-white-hurghada.html','/images/white-island-hurghada/white-island-speedboot-hero-aerial.jpg','Insula White Hurghada – bancul de nisip alb din Marea Roșie','Insula White Hurghada – bancul de nisip alb din Marea Roșie','de la 25 € de persoană'),
   card('/ro/excursie-orange-bay-hurghada.html','/images/orange-bay-hurghada/orange-bay-lagune-hurghada.jpg','Excursie Orange Bay Hurghada 2027','Excursie Orange Bay Hurghada 2027','de la 25 € de persoană'),
   card('/ro/excursie-giftun-cu-barca-rapida.html','/images/giftun-speedboot/giftun-hero.jpg','Excursie cu barca rapidă la Giftun 2027','Excursie cu barca rapidă la Giftun 2027',''),
   card('/ro/excursie-insula-hula-hula-hurghada.html','/images/hula-hula-island-hurghada/hero-alt.jpg','Insula Hula Hula Hurghada','Insula Hula Hula Hurghada – excursie cu barca, snorkeling și timp pe plajă','de la 25 € de persoană · cca. 8 h'),
   card('/ro/excursie-insula-magawish-hurghada.html','/images/magawish-island-hurghada/hero-alt.jpg','Insula Magawish Hurghada','Insula Magawish Hurghada – excursie de snorkeling cu bufet la bord','de la 30 € de persoană · cca. 8 h'),
   card('/ro/excursie-insula-eden-hurghada.html','/images/eden-island-hurghada/eden-schild.jpg','Insula Eden Hurghada','Insula Eden Hurghada – excursie liniștită de snorkeling la insula Giftun','de la 70 € de persoană · cca. 8 h'),
   card('/ro/excursie-insula-paradise-hurghada.html','/images/paradise-island-hurghada/hero.jpg','Insula Paradise Hurghada','Insula Paradise Hurghada – banc de nisip, recif și o zi pe barcă','de la 45 € de persoană · cca. 8 h'),
   card('/ro/excursie-insula-utopia-hurghada.html','/images/utopia-island-hurghada/hero.jpg','Insula Utopia','Insula Utopia – două recife și o zi pe plajă, cu barca','de la 60 € de persoană · cca. 8 h'),
   card('/ro/excursie-insula-waves-hurghada.html','/images/waves-island-hurghada/waves-hero.jpg','Insula Waves Hurghada','Insula Waves Hurghada – excursie cu barca, snorkeling și prânz bufet','de la 40 € de persoană · cca. 8 h'),
   card('/ro/excursie-insula-ozirea-hurghada.html','/images/ozirea-island-hurghada/ozirea-hero.jpg','Insula Ozirea Hurghada','Insula Ozirea Hurghada – o zi pe insulă, cu piscină și snorkeling','de la 40 € de persoană · cca. 7 h'),
   card('/ro/excursie-insula-amwaj-hurghada.html','/images/amwaj-island-hurghada/amwaj-hero.jpg','Insula Amwaj Hurghada','Insula Amwaj Hurghada – excursie cu barca, snorkeling și prânz','de la 30 € de persoană · cca. 7 h'),
  ]) + '</div>'''},
  {'html': '''
<p>Face parte din grupul <a href="/ro/insule-si-excursii-cu-barca.html">Excursii cu barca și insule</a>. Alte categorii din același grup: <a href="/ro/excursii-de-snorkeling-hurghada.html">Excursii de snorkeling din Hurghada</a> &middot; <a href="/private-bootstouren-hurghada.html">Excursii private cu barca din Hurghada</a> &middot; <a href="/ro/excursie-insula-mahmya-hurghada.html">Insula Mahmya din Hurghada</a>.</p>'''},
 ],
}

JEEP = {
 'slug': 'safari-cu-jeep-hurghada.html',
 'de': 'jeep-safari-hurghada.html',
 'title': 'Safari cu jeepul din Hurghada | Deșert, cămile și cină',
 'desc': 'Safari cu jeepul din Hurghada: spre satele beduine din deșert, cu ceai, pâine și plimbare cu cămila, sau spre orașele abandonate. De la 40 € de persoană.',
 'h1': 'Safari cu jeepul din Hurghada',
 'breadcrumb': [('Acasă', '/'), ('Safari în deșert', '/wuestensafaris-hurghada.html'), ('Safari cu jeepul', None)],
 'tgrid': True,
 'wa': 'Bună, mă interesează un safari cu jeepul în Hurghada.',
 'sections': [
  {'html': '''
<p>Cine nu vrea să conducă stă în jeep și se lasă dus. Safariul duce la satele beduine din deșert, cu ceai, pâine și o plimbare cu cămila, sau la locurile abandonate unde nu ajunge nimeni altcineva.</p>
<p>Sunt zilele mai liniștite de deșert: mai puțină acțiune decât pe ATV, mai mult peisaj și mai mult timp pentru oamenii care trăiesc acolo.</p>'''},
  {'h2': 'Excursiile', 'html': '<div class="tgrid">' + ''.join([
   card('/ro/safari-jeep-om-dalfa.html','/images/um-dalfa-jeep-safari/hero.jpg','Safari cu jeepul la Om Dalfa','Safari cu jeepul la Om Dalfa – deșert, cămile și cină','de la 40 € de persoană · cca. 6 h'),
   card('/ro/excursie-umm-al-huwaytat.html','/images/geisterstadt-umm-al-huwaytat/hero.jpg','Umm Al Huwaytat','Umm Al Huwaytat – un oraș abandonat în deșert','de la 40 € de persoană · cca. 5 h'),
  ]) + '</div>'''},
  {'html': '''
<p>Face parte din grupul <a href="/ro/safari-in-desert-hurghada.html">Safari în deșert</a>. Alte categorii din același grup: <a href="/ro/tururi-atv-hurghada.html">Tururi cu ATV-ul din Hurghada</a> &middot; <a href="/ro/tur-atv-si-buggy-makadi-bay.html">ATV și buggy în Makadi Bay</a>.</p>'''},
 ],
}

SCHNORCHEL = {
 'slug': 'excursii-de-snorkeling-hurghada.html',
 'de': 'schnorchelausfluege-hurghada.html',
 'title': 'Excursii de snorkeling din Hurghada | De la 25 €',
 'desc': 'Snorkeling în Hurghada, de pe barcă sau de la mal: Sharm El Naga, Abu Dabbab cu țestoase și dugong, tururi cu delfini și insule cu recif. De la 25 € de persoană.',
 'h1': 'Excursii de snorkeling din Hurghada',
 'breadcrumb': [('Acasă', '/'), ('Excursii cu barca și insule', '/bootstouren-inseln-hurghada.html'), ('Excursii de snorkeling', None)],
 'tgrid': True,
 'wa': 'Bună, mă interesează o excursie de snorkeling în Hurghada.',
 'sections': [
  {'html': '''
<p>În Hurghada se face snorkeling de pe barcă și de la mal. De pe barcă ajungeți la recifele mai îndepărtate, de la mal la recifele de lângă țărm, unde bărcile nu se opresc. Barca vă dă două sau trei locuri diferite într-o zi, malul vă dă liniște și niciun drum de făcut.</p>
<p>Cine vrea să vadă delfini rezervă una dintre cele două excursii cu delfini. Cine vrea doar să intre o dată în apă, fără barcă și fără trezire de dimineață, alege Sharm El Naga.</p>'''},
  {'h2': 'Excursiile', 'html': '<div class="tgrid">' + ''.join([
   card('/ro/excursie-sharm-el-naga-hurghada.html','/images/sharm-el-naga-hurghada/hero.jpg','Sharm El Naga','Sharm El Naga – snorkeling la reciful de lângă țărm, fără barcă','de la 35 € de persoană · cca. 7 h'),
   card('/ro/excursie-abu-dabbab-marsa-alam.html','/images/abu-dabbab-marsa-alam/hero.jpg','Abu Dabbab','Abu Dabbab – broaște țestoase, dugong și un golf plin de iarbă de mare','de la 85 € de persoană · cca. 12 h'),
   card('/ro/excursie-delfin-hurghada.html','/images/delfin-tour/delfin-schnorcheln-hurghada.jpg','Tur cu delfini Hurghada 2027','Tur cu delfini Hurghada 2027','de la 40 € de persoană · 5–7 h'),
   card('/ro/excursie-barca-rapida-delfini-hurghada.html','/images/delfin-tour/delfin-schnorcheln-hurghada.jpg','Barcă rapidă cu delfini','Barcă rapidă cu delfini în Hurghada – experiență în natură 2027',''),
   card('/ro/excursie-insula-magawish-hurghada.html','/images/magawish-island-hurghada/hero-alt.jpg','Insula Magawish','Insula Magawish Hurghada – excursie de snorkeling cu bufet la bord','de la 30 € de persoană · cca. 8 h'),
   card('/ro/excursie-insula-utopia-hurghada.html','/images/utopia-island-hurghada/hero.jpg','Insula Utopia','Insula Utopia – două recife și o zi pe plajă, cu barca','de la 60 € de persoană · cca. 8 h'),
   card('/ro/excursie-insula-paradise-hurghada.html','/images/paradise-island-hurghada/hero.jpg','Insula Paradise','Insula Paradise Hurghada – banc de nisip, recif și o zi pe barcă','de la 45 € de persoană · cca. 8 h'),
  ]) + '</div>'''},
  {'html': '''
<p>Face parte din grupul <a href="/ro/insule-si-excursii-cu-barca.html">Excursii cu barca și insule</a>. Alte categorii din același grup: <a href="/ro/insule-si-bancuri-de-nisip-hurghada.html">Insule și bancuri de nisip din Hurghada</a> &middot; <a href="/private-bootstouren-hurghada.html">Excursii private cu barca din Hurghada</a> &middot; <a href="/ro/excursie-insula-mahmya-hurghada.html">Insula Mahmya din Hurghada</a>.</p>'''},
 ],
}
PAGES = [INSELN, JEEP, SCHNORCHEL]
