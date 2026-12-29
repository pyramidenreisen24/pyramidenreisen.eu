#!/usr/bin/env python3
"""Drei franzoesische Themenseiten: Kultur, Marsa Alam, Fluesse."""
import re, json, os

de_fr = json.load(open('/tmp/de_fr.json', encoding='utf-8'))
preise = json.load(open('_build/preise.json', encoding='utf-8'))['touren']
donor = open('fr/excursions-hurghada-choisir.html', encoding='utf-8').read()


def preis(slug):
    p = preise.get(slug)
    return p['preis'] if p else None


def liste(paare):
    out = ['<ul class="clean">']
    for de_slug, fr_datei in paare:
        s = open(fr_datei, encoding='utf-8').read()
        h = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        titel = re.sub(r'<[^>]+>', '', h.group(1)).strip() if h else fr_datei
        p = preis(de_slug)
        ptxt = f' – à partir de {int(p)} € par personne' if p else ''
        out.append(f'<li><a href="/{fr_datei}">{titel}</a>{ptxt}</li>')
    out.append('</ul>')
    return ''.join(out)


KULTUR = [('luxor-ausflug-tal-der-koenige-karnak', 'fr/excursion-louxor-hurghada.html'),
          ('pyramidenausflug', 'fr/excursions-pyramides.html'),
          ('kairo-zwei-tage', 'fr/le-caire-en-deux-jours.html'),
          ('grand-musee-egyptien', 'fr/grand-musee-egyptien.html'),
          ('dendera-tempel-hurghada', 'fr/temple-de-dendera-hurghada.html'),
          ('kloester-antonius-paulus-hurghada', 'fr/monasteres-saint-antoine-paul.html'),
          ('hurghada-grand-aquarium', 'fr/aquarium-hurghada.html'),
          ('mini-egypt-park-hurghada', 'fr/mini-egypt-park-hurghada.html'),
          ('el-gouna-stadtfuehrung', 'fr/visite-el-gouna.html')]

def kopf(titel, desc, pfad, main_id):
    pre = donor[:donor.find('<main')]
    suf = donor[donor.find('</main>') + len('</main>'):]
    def s1(pat, rep, s):
        n = re.sub(pat, rep, s, count=1)
        assert n != s, pat
        return n
    pre = s1(r'<title>.*?</title>', f'<title>{titel}</title>', pre)
    pre = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
    pre = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://pyramidenreisen.eu{pfad}">', pre)
    pre = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{titel}">', pre)
    pre = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
    pre = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://pyramidenreisen.eu{pfad}">', pre)
    pre = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', pre)
    pre = pre.replace('</head>', f'<link rel="alternate" hreflang="fr" href="https://pyramidenreisen.eu{pfad}">\n</head>')
    return pre, suf


WA = ('<div class="card"><h2>Une question ?</h2>'
      '<p>Écrivez-nous sur WhatsApp. Nous répondons en français.</p>'
      '<p>WhatsApp : +20 128 175 8065<br>24 heures sur 24 (heure égyptienne).</p></div>')

# ---------- 1. Kultur
pfad = '/fr/culture-histoire-hurghada.html'
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Fil d\'Ariane"><a href="/fr/">Accueil</a> › <span>Culture et histoire</span></nav>')
out.append('<h1>Culture et histoire : Louxor, Le Caire, Dendera</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Les sites de l\'Égypte ancienne ne sont pas tous à côté de Hurghada. Louxor est à quatre heures de route, '
           'Le Caire se rejoint en avion ou en voiture, Dendera et les monastères sont plus proches. Cette page montre ce qui est possible depuis Hurghada '
           'et combien de temps chaque sortie demande.</p>')
out.append('<div class="card"><h2>Les sorties culturelles en un coup d\'œil</h2>'
           + liste(KULTUR) +
           '<p style="font-size:.92rem;color:#4a627b">Prix par personne, indiqués sur chaque page avec ce qui est compris. Les droits d\'entrée des sites '
           'sont mentionnés séparément quand ils se paient sur place.</p></div>')
out.append('''<div class="card"><h2>Une journée ou deux : ce qui change</h2>
<p>Louxor et Le Caire se visitent en une longue journée, avec un départ tôt le matin et un retour le soir. En deux jours, le programme est plus calme : on dort sur place et on voit le site au moment où il y a le moins de monde.</p>
<ul>
<li><strong>Louxor en une journée :</strong> Karnak et la Vallée des Rois, avec le trajet aller et retour dans la même journée.</li>
<li><strong>Louxor en deux jours :</strong> en plus, la rive ouest et le temple d'Hatchepsout, avec une nuit à Louxor.</li>
<li><strong>Le Caire en une journée :</strong> les pyramides de Gizeh et le Grand Musée égyptien, en avion ou par la route.</li>
<li><strong>Dendera et les monastères :</strong> des sorties plus courtes, dans la journée, sans nuit sur place.</li>
</ul>
<p>Le détail du programme, les heures de départ et ce qui est compris se trouvent sur la page de chaque sortie.</p></div>''')
out.append('''<div class="card"><h2>Bon à savoir</h2>
<ul>
<li>Le prix affiché est par personne. Ce qui est compris est indiqué sur chaque page, ligne par ligne.</li>
<li>Nous venons vous chercher à votre hôtel à Hurghada, Makadi Bay, Sahl Hasheesh, Soma Bay ou El Gouna. Dites-nous votre hôtel au moment de la demande.</li>
<li>Le paiement se fait sur place, sans acompte.</li>
<li>La langue du guide est confirmée à la réservation. Nous ne promettons pas un guide francophone sur chaque sortie.</li>
<li>Les droits d'entrée de certains sites se paient sur place, en livres égyptiennes. Chaque page le précise.</li>
</ul></div>''')
out.append('''<div class="card"><h2>Questions fréquentes</h2>
<details><summary>Peut-on visiter Louxor et Le Caire dans le même voyage ?</summary><p>Oui, en deux jours, avec un vol intérieur. La page « Le Caire en deux jours » décrit ce programme.</p></details>
<details><summary>Faut-il réserver à l'avance ?</summary><p>Pour Louxor et Le Caire, oui : les vols intérieurs et les guides se réservent. Écrivez-nous avec vos dates, nous confirmons ce qui est encore possible.</p></details>
<details><summary>Les enfants paient-ils le prix plein ?</summary><p>Les moins de 4 ans ne paient pas, à partir de 5 ans la moitié du prix. La règle exacte est indiquée sur la page de chaque sortie.</p></details>
<details><summary>Que faut-il emporter ?</summary><p>De l'eau, un chapeau, des chaussures fermées pour les temples et, pour Louxor, une veste légère si vous partez avant le lever du soleil.</p></details>
</div>''')
out.append(WA)
out.append('<div class="card"><h2>À voir aussi</h2><ul class="clean">'
           '<li><a href="/fr/toutes-les-excursions.html">Toutes les excursions depuis Hurghada</a></li>'
           '<li><a href="/fr/excursions-hurghada-choisir.html">Quelle excursion me convient ?</a></li>'
           '<li><a href="/fr/hotels/index.html">Les hôtels de la mer Rouge</a></li></ul></div>')
out.append('</main>')
pre, suf = kopf('Culture et histoire à Hurghada : Louxor, Le Caire, Dendera',
                'Les sorties culturelles depuis Hurghada : Louxor, Le Caire, Dendera et les monastères, avec les prix et ce que demande chaque journée.',
                pfad, 'kultur')
open('fr/culture-histoire-hurghada.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print('geschrieben: fr/culture-histoire-hurghada.html')

# ---------- 2. Marsa Alam
pfad = '/fr/excursions-marsa-alam.html'
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Fil d\'Ariane"><a href="/fr/">Accueil</a> › <span>Excursions depuis Marsa Alam</span></nav>')
out.append('<h1>Excursions depuis Marsa Alam</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Marsa Alam se trouve au sud de Hurghada. Certaines sorties partent directement d\'ici, '
           'd\'autres demandent la route jusqu\'à Hurghada. Pour voir toutes les sorties, consultez <a href="/fr/toutes-les-excursions.html">toutes les excursions</a>.</p>')
out.append('''<div class="card"><h2>Ce qui part de Marsa Alam</h2>
<p>Abu Dabbab, la baie peu profonde avec ses herbiers marins, se trouve au sud de Marsa Alam. La route y est nettement plus courte que depuis Hurghada, et le prix plus bas. Dites-nous dans quel hôtel vous logez, nous vous donnons le prix avant la réservation.</p>
<p>Les sorties depuis Marsa Alam démarrent sur place, sans le transfert depuis Hurghada. À la réservation, nous vous disons quels hôtels nous venons chercher et à quelle heure. Ce qui part de Hurghada est décrit sur la page de chaque sortie.</p>
</div>''')
out.append('''<div class="card"><h2>Temps de route : combien dure le transfert</h2>
<p>Marsa Alam est une longue bande côtière, et le temps de route dépend de l'hôtel. Pour les sorties d'ici :</p>
<ul>
<li>Abu Dabbab se trouve au sud de Marsa Alam, la route est nettement plus courte que depuis Hurghada, où elle prend quatre heures par trajet.</li>
<li>Pour Hamata et le récif de Sataya, comptez environ 111 kilomètres depuis Marsa Alam, un peu plus d'une heure. Depuis Port Ghalib environ 173 kilomètres, depuis El Quseir environ 245.</li>
<li>Pour Louxor, Edfu et Assouan, la route part vers l'intérieur des terres. Les sorties culturelles commencent donc tôt et rentrent le soir.</li>
</ul>
<p>Indiquez votre hôtel dans la demande, nous vous donnons l'heure de prise en charge pour ce trajet précis.</p>
</div>''')
out.append('''<div class="card"><h2>Sorties d'ici</h2>
<ul class="clean">
<li><a href="/fr/le-caire-depuis-marsa-alam.html">Le Caire depuis Marsa Alam – une journée en avion</a> – à partir de 300 € par personne</li>
<li><a href="/fr/hotels/index.html">Les hôtels de la mer Rouge, y compris à Marsa Alam</a></li>
</ul>
<p>D'autres sorties depuis Marsa Alam se réservent sur demande. Écrivez-nous avec votre hôtel et vos dates, nous vous disons ce qui est possible et combien cela coûte.</p>
</div>''')
out.append(WA)
out.append('</main>')
pre, suf = kopf('Excursions depuis Marsa Alam : ce qui part d\'ici',
                'Les sorties possibles depuis Marsa Alam, la durée des transferts et comment réserver. Les hôtels de la région et Le Caire en avion.',
                pfad, 'marsa')
open('fr/excursions-marsa-alam.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print('geschrieben: fr/excursions-marsa-alam.html')

# ---------- 3. Fluesse
pfad = '/fr/vols-vers-legypte.html'
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Fil d\'Ariane"><a href="/fr/">Accueil</a> › <span>Vols vers l\'Égypte</span></nav>')
out.append('<h1>Vols vers Hurghada et Marsa Alam</h1>')
out.append('''<div class="card">
<p>Vous préparez des vacances à la mer Rouge et il vous manque le vol ? Choisissez l'aéroport de départ et d'arrivée dans la recherche de Skyscanner. Nous n'indiquons volontairement aucun prix sur cette page : les tarifs aériens changent chaque heure et chaque chiffre ici serait faux demain.</p>
<p><a class="cta-wa" style="background:#0077b6" href="https://www.skyscanner.fr/" target="_blank" rel="noopener noreferrer">Chercher un vol sur Skyscanner ↗</a></p>
<p style="font-size:.92rem;color:#4a627b">La recherche s'ouvre chez skyscanner.fr dans un nouvel onglet. C'est un site externe que nous ne gérons pas : prix, disponibilité et réservation sont chez Skyscanner et les compagnies aériennes. Nous ne recevons ni les prix ni les données de réservation.</p>
</div>''')
out.append('''<div class="card"><h2>Vol régulier ou vol charter : la différence</h2>
<p>Les deux apparaissent dans la même recherche. La différence décide de votre souplesse si le programme change.</p>
<h3>Vol régulier</h3>
<ul><li>La compagnie suit un horaire fixe, toute l'année, que l'avion soit plein ou non.</li>
<li>Le contrat est avec la compagnie. Modification et annulation suivent les conditions de votre billet.</li>
<li>Depuis de nombreuses villes, avec escale, par exemple via Le Caire, Istanbul ou Munich.</li></ul>
<h3>Vol charter</h3>
<ul><li>Un voyagiste affrète l'avion entier pour son programme. Il vole donc souvent seulement en saison, et souvent sans escale.</li>
<li>Les places se vendent surtout en forfait avec l'hôtel, parfois aussi en vol seul.</li>
<li>Les dates sont fixes, le prix souvent plus bas. Si le vol est annulé, le voyagiste propose une solution de remplacement.</li></ul>
<p>L'existence d'un vol direct vers Hurghada depuis votre aéroport dépend de l'aéroport et de la saison. Vers Marsa Alam, il y a nettement moins de liaisons que vers Hurghada. La recherche montre les deux, y compris avec escale.</p>
</div>''')
out.append('''<div class="card"><h2>Arrivée : visa, transfert, premier jour</h2>
<ul>
<li>Passeport : valable au moins six mois après l'entrée.</li>
<li>Visa : 30 USD à l'arrivée à l'aéroport ou à l'avance en e-visa sur visa2egypt.gov.eg. Les détails et les tarifs en vigueur sont sur le site officiel.</li>
<li>Transfert : de l'aéroport de Hurghada à l'hôtel, comptez environ 20 à 45 minutes selon la situation. Quand vous réservez une sortie chez nous, nous venons vous chercher à l'hôtel ; le transfert aéroport se règle avec votre hôtel ou votre voyagiste.</li>
</ul>
</div>''')
out.append('''<div class="card"><h2>Qui réserve le vol</h2>
<p>Nous sommes un voyagiste à Hurghada et organisons des sorties, des sorties en bateau et des journées à la mer. Nous ne vendons pas de billets d'avion et n'émettons pas de factures pour le vol.</p>
<p>La réservation se fait directement chez Skyscanner, chez la compagnie ou dans une agence. Le contrat du vol vous lie au prestataire, pas à nous.</p>
</div>''')
out.append('''<div class="card"><h2>Questions fréquentes</h2>
<details><summary>Pourquoi aucun prix sur cette page ?</summary><p>Parce que les prix des vols changent en permanence. Un chiffre ici serait vite faux et vous induirait en erreur. Le prix actuel s'affiche dans la recherche Skyscanner.</p></details>
<details><summary>Réservez-vous les vols pour moi ?</summary><p>Non. Nous ne réservons pas de vols et ne vendons pas de billets. Pour une question de réservation, Skyscanner ou votre agence vous aident.</p></details>
<details><summary>Peut-on réserver le vol et les sorties ensemble ?</summary><p>Les sorties se réservent chez nous, le vol séparément. Envoyez-nous vos dates de voyage, nous plaçons les sorties en fonction de votre arrivée et de votre départ.</p></details>
<details><summary>Quand réserver le vol ?</summary><p>Pour la haute saison, c'est-à-dire Noël, Pâques et les vacances d'été, cela vaut la peine de regarder tôt. Personne ne peut garantir que le prix montera ou baissera ensuite.</p></details>
</div>''')
out.append(WA)
out.append('<div class="card"><h2>À voir aussi</h2><ul class="clean">'
           '<li><a href="/fr/toutes-les-excursions.html">Toutes les excursions depuis Hurghada et Marsa Alam</a></li>'
           '<li><a href="/fr/excursions-hurghada-choisir.html">Quelle excursion me convient ?</a></li>'
           '<li><a href="/fr/hotels/index.html">Les hôtels de la mer Rouge</a></li></ul></div>')
out.append('</main>')
pre, suf = kopf('Vols vers Hurghada et Marsa Alam : chercher et réserver',
                'Comment trouver un vol vers Hurghada ou Marsa Alam, la différence entre vol régulier et charter, le visa et le transfert à l\'arrivée.',
                pfad, 'flug')
open('fr/vols-vers-legypte.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print('geschrieben: fr/vols-vers-legypte.html')
