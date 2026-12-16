# -*- coding: utf-8 -*-
from importlib.machinery import SourceFileLoader
b9 = SourceFileLoader('b9', '_internal/ro-build/pages/b9.py').load_module()
card = b9.card

PRIVATE_BOOT = {
 'slug': 'excursii-private-cu-barca-hurghada.html',
 'de': 'private-bootstouren-hurghada.html',
 'title': 'Excursii private cu barca și bărci rapide din Hurghada',
 'desc': 'Excursie privată cu barca din Hurghada: închiriați toată barca, cu căpitan și echipaj, și decideți unde mergeți. Barca rapidă pentru grupuri mici, de la 340 € pe barcă.',
 'h1': 'Excursii private cu barca și bărci rapide din Hurghada',
 'breadcrumb': [('Acasă', '/'), ('Excursii cu barca și insule', '/bootstouren-inseln-hurghada.html'), ('Excursii private cu barca', None)],
 'tgrid': True,
 'wa': 'Bună, mă interesează o excursie privată cu barca în Hurghada.',
 'sections': [
  {'html': '''
<p>La o excursie privată cu barca închiriați toată barca, cu căpitan și echipaj, și decideți singuri unde mergeți. Fără program fix, fără alți treizeci de oaspeți, fără să așteptați ultimul snorkeler. Pe cap de locuitor devine clar mai ieftin de la șase sau opt persoane.</p>
<p>Bărcile rapide sunt varianta rapidă: grup mai mic, mai mult timp la destinație, pentru că drumul este mai scurt.</p>'''},
  {'h2': 'Excursiile', 'html': '<div class="tgrid">' + ''.join([
   card('/ro/excursie-privata-cu-barca-hurghada.html','/images/private-boot-hurghada/private-boot-privat.jpg','Excursie privată cu barca Hurghada','Excursie privată cu barca Hurghada – o zi întreagă pe barca dumneavoastră','de la 340 € pe barcă · cca. 8 h'),
   card('/ro/tur-cu-barca-rapida-hurghada.html','/images/private-boot-hurghada/hero.jpg','Tur cu barca rapidă în Hurghada','Tur cu barca rapidă în Hurghada 2027',''),
   card('/ro/tur-cu-barca-rapida-la-insule-hurghada.html','/images/giftun-speedboot/giftun-hero.jpg','Tururi cu barca rapidă la insule','Tururi cu barca rapidă și la insule în Hurghada','3–6 h'),
   card('/ro/excursie-giftun-cu-barca-rapida.html','/images/giftun-speedboot/giftun-hero.jpg','Excursie cu barca rapidă la Giftun','Excursie cu barca rapidă la Giftun 2027',''),
   card('/ro/excursie-orange-bay-hurghada.html','/images/orange-bay-hurghada/orange-bay-lagune-hurghada.jpg','Excursie Orange Bay','Excursie Orange Bay Hurghada 2027','de la 25 € de persoană'),
   card('/ro/excursie-barca-rapida-delfini-hurghada.html','/images/delfin-tour/delfin-schnorcheln-hurghada.jpg','Barcă rapidă cu delfini','Barcă rapidă cu delfini în Hurghada – experiență în natură 2027',''),
  ]) + '</div>'''},
  {'html': '''
<p>Face parte din grupul <a href="/ro/insule-si-excursii-cu-barca.html">Excursii cu barca și insule</a>. Alte categorii din același grup: <a href="/ro/insule-si-bancuri-de-nisip-hurghada.html">Insule și bancuri de nisip din Hurghada</a> &middot; <a href="/ro/excursii-de-snorkeling-hurghada.html">Excursii de snorkeling din Hurghada</a> &middot; <a href="/ro/excursie-insula-mahmya-hurghada.html">Insula Mahmya din Hurghada</a>.</p>'''},
 ],
}

KAIRO = {
 'slug': 'excursii-la-cairo-din-hurghada.html',
 'de': 'kairo-ausfluege-hurghada.html',
 'title': 'Excursii la Cairo din Hurghada | Piramide, muzeu, Alexandria',
 'desc': 'Excursii la Cairo din Hurghada: piramidele din Giza, Sfinxul și Marele Muzeu Egiptean, în una sau două zile, cu Alexandria, mănăstirile, Sakkara și Dahshur.',
 'h1': 'Excursii la Cairo din Hurghada',
 'breadcrumb': [('Acasă', '/'), ('Cultură și istorie', '/kultur-geschichte-hurghada.html'), ('Excursii la Cairo', None)],
 'tgrid': True,
 'wa': 'Bună, mă interesează o excursie la Cairo din Hurghada.',
 'sections': [
  {'html': '''
<p>Cairo este cealaltă mare călătorie din Hurghada: piramidele din Giza, Sfinxul, Marele Muzeu Egiptean. Se poate face într-o zi, dar în două zile este mai relaxat, pentru că muzeul și orașul nu sunt strivite în câteva ore.</p>
<p>Se adaugă variantele cu Alexandria și cu mănăstirile, plus piramidele de la Sakkara și Dahshur, mai vechi decât cele din Giza, în fața cărora majoritatea vizitatorilor stau fără să știe că au fost primele.</p>'''},
  {'h2': 'Excursiile', 'html': '<div class="tgrid">' + ''.join([
   card('/ro/excursie-cairo-piramide-muzeu.html','/images/kairo-zwei-tage/hero.jpg','Excursie la Cairo – piramide și Marele Muzeu','Excursie la Cairo – piramidele și Marele Muzeu Egiptean','de la 90 € de persoană'),
   card('/ro/excursie-cairo-doua-zile.html','/images/kairo-zwei-tage/hero-alt.jpg','Cairo în două zile','Cairo în două zile – piramide, Marele Muzeu Egiptean și bazar','de la 155 € de persoană · 2 zile'),
   card('/ro/excursie-cairo-alexandria-doua-zile.html','/images/kairo-alexandria/hero.jpg','Cairo și Alexandria','Cairo și Alexandria – două zile de la piramide la Mediterană','de la 150 € de persoană · 2 zile'),
   card('/ro/excursie-cairo-manastiri-doua-zile.html','/images/kairo-kloester/hero.jpg','Cairo și mănăstirile','Cairo și mănăstirile – două zile, două fețe ale Egiptului','de la 145 € de persoană · 2 zile'),
   card('/ro/excursie-saqqara-memphis-dahshur.html','/images/sakkara-memphis-dahshur/hero.jpg','Sakkara, Memphis și Dahshur','Sakkara, Memphis și Dahshur – piramidele dinaintea celor de la Giza','de la 80 € de persoană · cca. 16 h'),
   card('/ro/excursie-saqqara-serapeum.html','/images/sakkara-serapeum/hero.jpg','Sakkara și Serapeumul','Sakkara și Serapeumul – piramida în trepte și mormintele taurilor sacri','de la 80 € de persoană · cca. 18 h'),
  ]) + '</div>'''},
  {'html': '''
<p>Face parte din grupul <a href="/ro/cultura-si-istorie-hurghada.html">Cultură și istorie</a>. Alte categorii din același grup: <a href="/luxor-ausfluege-hurghada.html">Excursii la Luxor din Hurghada</a> &middot; <a href="/ro/excursie-manastiri-si-temple-hurghada.html">Mănăstiri și temple din Hurghada</a>.</p>'''},
 ],
}

LUXOR = {
 'slug': 'excursii-la-luxor-din-hurghada.html',
 'de': 'luxor-ausfluege-hurghada.html',
 'title': 'Excursii la Luxor din Hurghada | Valea Regilor, Karnak, balon',
 'desc': 'Excursii la Luxor din Hurghada: Valea Regilor și templul Karnak într-o zi, două zile fără grabă sau zbor cu balonul la răsărit. De la 90 € de persoană.',
 'h1': 'Excursii la Luxor din Hurghada',
 'breadcrumb': [('Acasă', '/'), ('Cultură și istorie', '/kultur-geschichte-hurghada.html'), ('Excursii la Luxor', None)],
 'tgrid': True,
 'wa': 'Bună, mă interesează o excursie la Luxor din Hurghada.',
 'sections': [
  {'html': '''
<p>Luxor este la patru ore de Hurghada și rămâne totuși excursia pe care majoritatea o fac măcar o dată: Valea Regilor, templul Karnak, Nilul. Ca excursie de o zi este o zi lungă, cu plecare dimineața devreme și întoarcere seara.</p>
<p>Cine vrea mai mult timp alege cele două zile. Cine vrea să vadă Luxorul de sus zboară cu balonul peste Valea Regilor.</p>'''},
  {'h2': 'Excursiile', 'html': '<div class="tgrid">' + ''.join([
   card('/ro/excursie-luxor-valea-regilor-karnak.html','/images/luxor-zwei-tage/karnak-tempel.jpg','Excursie la Luxor – Valea Regilor și Karnak','Excursie la Luxor – Valea Regilor și templul Karnak','de la 90 € de persoană · o zi întreagă'),
   card('/ro/excursie-luxor-doua-zile.html','/images/luxor-zwei-tage/hero.jpg','Luxor în două zile','Luxor în două zile – orașul templelor, fără grabă','de la 135 € de persoană · 2 zile'),
   card('/ro/zbor-cu-balonul-luxor.html','/images/ballonfahrt-luxor/hero.jpg','Zbor cu balonul peste Luxor','Zbor cu balonul peste Luxor – răsărit deasupra Văii Regilor','de la 210 € de persoană · 1 zi'),
  ]) + '</div>'''},
  {'html': '''
<p>Face parte din grupul <a href="/ro/cultura-si-istorie-hurghada.html">Cultură și istorie</a>. Alte categorii din același grup: <a href="/ro/excursii-la-cairo-din-hurghada.html">Excursii la Cairo din Hurghada</a> &middot; <a href="/ro/excursie-manastiri-si-temple-hurghada.html">Mănăstiri și temple din Hurghada</a>.</p>'''},
 ],
}
PAGES = [PRIVATE_BOOT, KAIRO, LUXOR]
