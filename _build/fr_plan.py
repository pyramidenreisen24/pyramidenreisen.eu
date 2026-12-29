#!/usr/bin/env python3
"""Französische Planungsseite /fr/excursions-hurghada-choisir.html"""
import re

donor = open('fr/orange-bay-hurghada.html', encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/fr/excursions-hurghada-choisir.html'
DE = 'https://pyramidenreisen.eu/hurghada-ausfluege.html'
EN = 'https://pyramidenreisen.eu/en/hurghada-excursions.html'
NL = 'https://pyramidenreisen.eu/nl/excursies-hurghada-keuze.html'
L = 'fr/toutes-les-excursions.html'

G = [
 ('iles', 'Îles et sorties en bateau',
  "La plupart des sorties vont vers les îles et les bancs de sable au large. Ce sont surtout des sorties en groupe avec déjeuner à bord, quelques-unes se font en bateau privé. Si vous ne voulez qu'une demi-journée, prenez le bateau à fond de verre ou la sortie de deux heures vers le banc de sable.",
  [('Orange Bay', '25', 'fr/orange-bay-hurghada.html'), ('Hula Hula Island', '25', 'fr/hula-hula-island-hurghada.html'), ('Mahmya', '80', 'fr/ile-de-mahmya-hurghada.html')]),
 ('culture', 'Le Caire, Louxor et la culture',
  "Louxor est à environ quatre heures de route par trajet, Le Caire un peu plus. En échange, vous voyez les grands tombeaux et les temples. Il existe des excursions d'une journée et des variantes en avion ; en deux jours, vous pouvez combiner les deux.",
  [('Excursion à Louxor', '80', 'fr/excursion-louxor-hurghada.html'), ('Pyramides de Gizeh', '95', 'fr/excursions-pyramides.html'), ('Le Caire en deux jours', '155', 'fr/le-caire-en-deux-jours.html')]),
 ('desert', 'Désert, quad et cheval',
  "On part dans le désert derrière Hurghada en quad, en buggy, en jeep ou à cheval. Deux heures de quad commencent à 25 € par personne ; les safaris plus longs avec village bédouin et repas coûtent davantage. Les enfants montent comme passagers, gratuit avant quatre ans.",
  [('Quad à Makadi Bay', '25', 'fr/quad-makadi-bay-matin.html'), ('Quad au coucher du soleil', '25', 'fr/quad-makadi-bay-coucher-du-soleil.html'), ('Safari en jeep à Om Dalfa', '40', 'fr/safari-jeep-om-dalfa.html')]),
 ('plongee', 'Plongée et snorkeling',
  "Pour les plongeurs, il y a des baptêmes et des cours PADI ; pour les snorkeleurs, des sorties encadrées sur le récif. Si vous préférez rester au sec, vous voyez le récif depuis le bateau à fond de verre ou le sous-marin.",
  [('Sortie dauphins', '30', 'fr/delfin-tour.html'), ('Bateau à fond de verre', '20', 'fr/glasbodenboot-hurghada.html')]),
 ('prive', 'Sorties à réserver en privé',
  "Certaines sorties sont rien qu'à vous : le bateau rapide privé, la sortie privée à Mahmya, la sortie en quad à Makadi Bay et la visite d'El Gouna. Pour celles-ci, vous payez par bateau ou par véhicule, pas par personne.",
  [('Dauphins en bateau rapide', '25', 'fr/delfin-speedboot-hurghada.html'), ('Giftun en bateau rapide', '40', 'fr/giftun-speedboot.html')]),
 ('forfaits', 'Forfaits combinant plusieurs sorties',
  "Cinq forfaits réunissent plusieurs expériences en une seule réservation. Ils conviennent à ceux qui veulent voir beaucoup en une semaine sans réserver chaque jour séparément.",
  []),
]

out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Fil d’Ariane"><a href="/fr/">Accueil</a> › <span>Excursions depuis Hurghada</span></nav>')
out.append('<h1>Quelle excursion depuis Hurghada me convient ?</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Prise en charge à Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay et Safaga. Cette page vous aide à choisir ; la liste complète avec prix et durée se trouve sur <a href="/fr/toutes-les-excursions.html">toutes les excursions</a>.</p>')
out.append('''<div class="card">
<p>Hurghada est le point de départ : de là, nous partons vers les îles de la mer Rouge, dans le désert derrière la ville, et pour les longues journées au Caire et à Louxor. Vous êtes pris en charge à votre hôtel, pas seulement à Hurghada même mais aussi à El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay et Safaga. Vous payez sur place, après l’excursion.</p>
<p>Cette page vous aide à choisir : quel type de sortie vous convient, ce qu’elle coûte, combien de temps vous êtes absent et quoi emporter. La liste complète avec prix et durée se trouve sur sa propre page ; les six groupes ci-dessous vous y mènent, et ce qu’une sortie comprend figure sur sa page.</p>
<p>La réservation se fait par WhatsApp : envoyez la date, le nombre de personnes et votre hôtel, nous confirmons l’heure de prise en charge et le prix. Nous ne demandons pas d’acompte.</p>
</div>''')
out.append('<nav class="card" aria-label="Sommaire"><h2>Sur cette page</h2><ul style="columns:2;margin:0;padding-left:18px;line-height:1.8">')
for k, t, x, l in G: out.append(f'<li><a href="#{k}">{t}</a></li>')
out.append('<li><a href="#prise">Prise en charge à l’hôtel</a></li><li><a href="#preparer">Aide au choix</a></li><li><a href="#conseils">Conseils</a></li><li><a href="#faq">Questions fréquentes</a></li></ul></nav>')
for k, t, x, links in G:
    out.append(f'<section class="card" id="{k}"><h2>{t}</h2><p>{x}</p>')
    if links:
        out.append('<p>Par exemple : ' + ' · '.join(f'<a href="/{u}">{n} à partir de {p} €</a>' for n, p, u in links) + '</p>')
    out.append(f'<p><a href="/{L}">Toutes les excursions à Hurghada et Marsa Alam</a></p></section>')
out.append('''<section class="card" id="prise"><h2>Prise en charge à votre hôtel</h2>
<p>Nous venons vous chercher à l’hôtel et vous ramenons. La prise en charge est comprise dans le prix, sans supplément de transfert, y compris en dehors de Hurghada.</p>
<ul>
<li><strong>Hurghada :</strong> prise en charge à l’hôtel, comprise dans le prix.</li>
<li><strong>El Gouna :</strong> à environ 25 km au nord de Hurghada, comptez 35 minutes jusqu’au port, prise en charge comprise.</li>
<li><strong>Sahl Hasheesh :</strong> à environ 30 km au sud de Hurghada, comptez 40 minutes jusqu’au port, prise en charge comprise.</li>
<li><strong>Soma Bay :</strong> à environ 20 km au sud de Hurghada, comptez 30 minutes jusqu’au port, prise en charge comprise.</li>
<li><strong>Safaga :</strong> à environ 45 km au sud de Hurghada, comptez 50 minutes jusqu’au port, prise en charge comprise.</li>
<li><strong>El Quseir et Port Ghalib :</strong> à plus d’une heure de Hurghada. Pour certaines sorties la prise en charge est comprise, pour d’autres un supplément s’applique : la page de la sortie le précise.</li>
</ul>
<p>L’heure exacte dépend de votre hôtel et de l’ordre des prises en charge. Vous la recevez par WhatsApp la veille.</p></section>''')
out.append('''<section class="card" id="preparer"><h2>Aide au choix</h2>
<h3>Combien coûte une excursion depuis Hurghada ?</h3>
<p>Les sorties les moins chères commencent à 18 € par personne, par exemple la visite d’El Gouna. Les sorties en bateau vers les îles se situent surtout entre 25 € et 45 € par personne ; Abu Dabbab avec tortues et dugong coûte 85 €. Le Caire et Louxor commencent à 80 € et 95 € par personne, les circuits de plusieurs jours et les croisières sur le Nil coûtent davantage. Le prix de chaque sortie figure sur sa page et de nouveau dans le formulaire de demande.</p>
<h3>En privé ou en groupe ?</h3>
<p>Les sorties en groupe coûtent moins cher parce que le prix est partagé. En privé, il y a notamment le bateau rapide privé, la sortie privée à Mahmya, la sortie en quad à Makadi Bay et la visite d’El Gouna. Pour les sorties privées, vous payez par bateau ou par véhicule, pas par personne.</p>
<h3>Louxor ou Le Caire : lequel vaut davantage ?</h3>
<p>Louxor est plus proche : environ quatre heures par trajet, avec la Vallée des Rois et Karnak au programme. Le Caire est plus loin, avec les pyramides de Gizeh et le Grand Musée égyptien. Avec une journée et une première visite en Égypte, la plupart des clients choisissent Le Caire ; ceux qui connaissent déjà prennent souvent Louxor.</p>
<h3>Que faire en une semaine de vacances ?</h3>
<p>Deux ou trois sorties par semaine sont réalistes si vous voulez des journées de plage entre les deux. Un mélange fonctionne bien : une sortie en bateau vers une île, une journée dans le désert et une journée de culture. Deux longues journées de suite sont fatigantes, car elles commencent tôt.</p>
<h3>Sorties avec des enfants</h3>
<p>Les sorties courtes en bateau avec plage conviennent le mieux aux petits, comme le bateau à fond de verre où personne ne se mouille. En quad, les enfants montent comme passagers ; gratuit avant quatre ans, moitié prix à partir de cinq ans. Sur les longs trajets vers Le Caire et Louxor, les enfants passent beaucoup d’heures dans le véhicule.</p>
<h3>Accompagnement en français</h3>
<p>Nous sommes une équipe à Hurghada et nous répondons en français. Pour le guide sur place : la langue est confirmée à la réservation, vous savez donc à quoi vous en tenir à l’avance.</p>
<h3>Réserver à l’avance ou sur place ?</h3>
<p>Nous ne demandons pas d’acompte, vous pouvez donc aussi réserver à court terme. Pour les créneaux demandés (coucher du soleil, week-end, jours fériés), cela vaut la peine de demander un jour ou deux avant. L’annulation est gratuite jusqu’à 48 heures avant la prise en charge.</p></section>''')
out.append('''<section class="card" id="conseils"><h2>Conseils pour vos sorties</h2>
<ol>
<li>Réservez la sortie en bateau en début de séjour : si le temps change, il reste du temps pour une autre date.</li>
<li>Emportez plus d’eau que vous ne le pensez. Il y a des boissons à bord, pas toujours dans le désert.</li>
<li>Pour les temples de Louxor et du Caire : chaussures fermées, pas de maillot. Le sol est chaud et inégal.</li>
<li>Utilisez une crème solaire respectueuse des récifs, ou mieux, pas de crème juste avant le snorkeling : portez un lycra.</li>
<li>Prenez du liquide pour les extras : photos, boissons sur l’île, pourboires. Vous payez sur place.</li>
<li>Redemandez l’heure de prise en charge la veille si vous avez changé de téléphone.</li>
<li>Si vous êtes sensible au mouvement, prenez quelque chose contre le mal de mer avant la sortie matinale.</li>
</ol>
<h3>Liste à emporter</h3>
<ul><li>Serviette et maillot</li><li>Crème solaire indice élevé et chapeau</li><li>Bouteille d’eau</li><li>Liquide en euros ou en livres égyptiennes</li><li>Appareil photo ou téléphone, plutôt dans une pochette étanche en bateau</li><li>Une veste légère pour le retour en soirée</li><li>Pour les journées de culture : pantalon long, chaussures fermées</li></ul></section>''')
ZIT = [('&bdquo;Nous avons fait une très belle sortie dauphins et snorkeling ! On a tenu compte de nos envies, tout le monde était très gentil et le repas était copieux et bon. Nous réserverions sans hésiter.&ldquo;', 'Tini', 'Sortie dauphins et snorkeling', 'fr/delfin-tour.html'),
       ('&bdquo;Une très belle sortie à El Gouna. Le guide était toujours aimable, attentionné et serviable. En anglais. Nous avons été très bien accompagnés. Si vous voulez une belle sortie, prenez celle-ci.&ldquo;', 'Sabine', 'Visite d’El Gouna', 'fr/visite-el-gouna.html'),
       ('&bdquo;Des journées privées au Caire et à Louxor, plus une sortie en bateau avec snorkeling à Orange Bay. Nos chauffeurs étaient ponctuels, très gentils et rendaient le trajet agréable par des conversations intéressantes.&ldquo;', 'Anja', 'Sorties privées', 'fr/toutes-les-excursions.html'),
       ('&bdquo;Le guide est la personne la plus aimable du monde et exauce tous vos souhaits. Les prix sont les plus bas qui soient, et je suis allée souvent en Égypte. Le service reste excellent.&ldquo;', 'Petra', 'Sorties depuis Hurghada', 'fr/toutes-les-excursions.html')]
out.append('<section class="card"><h2>Ce que les clients ont écrit</h2><div class="review-grid review-grid-2">')
for q, n, t, l in ZIT:
    out.append(f'<figure class="review-card"><blockquote><p>{q}</p></blockquote><figcaption class="review-name">{n}</figcaption><p class="review-trip">Sortie : <a href="/{l}">{t}</a></p></figure>')
out.append('</div></section>')
FAQ = [('Comment réserver une excursion depuis Hurghada ?', 'Envoyez la date, le nombre de personnes et votre hôtel par WhatsApp. Nous répondons avec l’heure de prise en charge et le prix. Pas d’acompte, vous payez sur place après la sortie.'),
 ('Est-ce que je suis pris en charge à mon hôtel ?', 'Oui. La prise en charge à l’hôtel est comprise pour la plupart des sorties, aussi à El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay et Safaga. Lorsqu’un supplément s’applique, la page de la sortie le précise.'),
 ('Comment payer ?', 'En liquide sur place, en euros ou en livres égyptiennes. Nous ne demandons pas d’avance.'),
 ('Puis-je annuler gratuitement ?', 'Plus de 48 heures avant la prise en charge, gratuitement. Ensuite, les conditions de la page d’annulation s’appliquent.'),
 ('Que se passe-t-il en cas de mauvais temps ?', 'Si un bateau ne peut pas sortir à cause du vent ou des vagues, nous déplaçons la sortie à un autre jour. Cela ne vous coûte rien.'),
 ('Quelle sortie convient aux enfants ?', 'Les sorties courtes en bateau avec plage, le bateau à fond de verre et le quad comme passager conviennent bien. Les enfants de moins de quatre ans sont en général gratuits, à partir de cinq ans ils paient moitié prix.'),
 ('Faut-il savoir nager ?', 'Non. Pour le snorkeling, il y a des gilets et l’équipage vous aide à entrer dans l’eau. Sur le bateau à fond de verre et le sous-marin, vous ne vous baignez pas.'),
 ('Combien de temps durent les sorties ?', 'Les plus courtes durent environ deux heures, les sorties en bateau vers les îles six à huit heures, et Le Caire comme Louxor prennent une journée entière avec un départ matinal. La durée figure sur chaque page de sortie.'),
 ('Les guides parlent-ils français ?', 'Nous vous conseillons en français. La langue du guide sur place est confirmée à la réservation.'),
 ('Y a-t-il des réductions pour les groupes et les familles ?', 'Pour les groupes de six personnes et plus, nous établissons un prix de groupe. Indiquez le nombre de personnes dans votre demande et nous vous donnerons le prix.')]
out.append('<section class="card" id="faq"><h2>Questions fréquentes sur les excursions depuis Hurghada</h2>')
for q, a in FAQ: out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
out.append('</section></main>')

title = 'Quelle excursion depuis Hurghada me convient ? Guide 2027'
desc = "Quelle excursion depuis Hurghada vous convient ? Zones de prise en charge, prix, privé ou groupe, Louxor ou Le Caire, conseils et questions fréquentes, et le chemin vers la bonne sortie."
pre = donor[:donor.find('<main')]; suf = donor[donor.find('</main>') + len('</main>'):]
def s1(p, r, t): return re.sub(p, r, t, count=1, flags=re.S)
pre = s1(r'<title>.*?</title>', f'<title>{title}</title>', pre)
pre = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
pre = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', pre)
pre = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', pre)
pre = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
pre = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', pre)
pre = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', pre)
pre = pre.replace('</head>', f'<link rel="alternate" hreflang="de" href="{DE}">\n<link rel="alternate" hreflang="en" href="{EN}">\n<link rel="alternate" hreflang="nl" href="{NL}">\n<link rel="alternate" hreflang="fr" href="{URL}">\n<link rel="alternate" hreflang="x-default" href="{DE}">\n</head>')
pre = pre.replace('</head>', '<style>.container > .card:not(.hero), .wrap > .card:not(.hero){background:#fff;box-shadow:0 3px 10px rgba(0,0,0,0.08);border-radius:12px;border-top:0;padding:20px;margin-top:18px}</style>\n</head>')
pre = re.sub(r'<nav class="tr-langbar".*?</nav>\n?', '', pre, flags=re.S)
bar = ('<nav class="tr-langbar" aria-label="Langue"><div class="tr-langbar-in">'
       '<a href="/hurghada-ausfluege.html" hreflang="de" lang="de">DE</a>'
       '<a href="/en/hurghada-excursions.html" hreflang="en" lang="en">EN</a>'
       f'<a href="/fr/excursions-hurghada-choisir.html" hreflang="fr" lang="fr" aria-current="true">FR</a>'
       '<a href="/nl/excursies-hurghada-keuze.html" hreflang="nl" lang="nl">NL</a>'
       '</div></nav>\n')
j = pre.find('</nav>')
pre = pre[:j + 6] + '\n' + bar + pre[j + 6:]
open('fr/excursions-hurghada-choisir.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print("FR geschrieben")
