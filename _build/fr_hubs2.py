#!/usr/bin/env python3
"""Franzoesische Themenseiten: Tauchen und Nilkreuzfahrten."""
import re

donor = open('fr/excursions-hurghada-choisir.html', encoding='utf-8').read()

def kopf(titel, desc, pfad):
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

# ---------- Plongée & PADI
pfad = '/fr/plongee-padi-hurghada.html'
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Fil d\'Ariane"><a href="/fr/">Accueil</a> › <span>Plongée et PADI</span></nav>')
out.append('<h1>Plongée à Hurghada : baptême, Open Water, Advanced</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Trois offres, trois buts différents : essayer la plongée en une journée, passer le brevet, ou continuer après le brevet. '
           'Toutes se font depuis le bateau, sur les récifs au large de Hurghada.</p>')
out.append('''<div class="card"><h2>Les trois offres en un coup d'œil</h2>
<h3>Baptême de plongée : 45 € par personne</h3>
<p>Une journée d'environ 8 heures, avec l'équipement et le déjeuner compris. Vous plongez avec un moniteur, sans brevet et sans expérience préalable. C'est la formule pour savoir si la plongée vous plaît.</p>
<h3>PADI Open Water Diver : 300 € par personne</h3>
<p>Le brevet en trois jours. L'équipement et le certificat sont compris. À la fin, vous plongez seul avec un binôme, partout dans le monde, jusqu'à 18 mètres.</p>
<h3>PADI Advanced Open Water : 280 € par personne</h3>
<p>Deux jours et cinq plongées, pour ceux qui ont déjà l'Open Water. On y travaille la navigation, la profondeur et une spécialité que vous choisissez.</p>
<p style="font-size:.92rem;color:#4a627b">Prix par personne. Ce qui est compris est indiqué pour chaque offre.</p></div>''')
out.append('''<div class="card"><h2>Ce qui est pareil pour les trois</h2>
<ul>
<li>Prise en charge à l'hôtel à Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay et Safaga, avec le retour.</li>
<li>L'équipement de plongée est fourni.</li>
<li>Paiement sur place, sans acompte. Annulation gratuite jusqu'à 48 heures avant.</li>
<li>Les moins de 4 ans ne paient pas, à partir de 5 ans la moitié du prix. Pour les familles et les groupes, demandez-nous le prix pour votre groupe.</li>
<li>La langue de l'encadrement est confirmée à la réservation.</li>
</ul></div>''')
out.append('''<div class="card"><h2>Faut-il savoir nager ?</h2>
<p>Pour le baptême, savoir nager tranquillement suffit ; le moniteur reste avec vous. Pour l'Open Water, il faut pouvoir nager 200 mètres et rester 10 minutes à la surface sans matériel : c'est une exigence du brevet, pas de notre côté.</p>
<p>Si vous hésitez entre le baptême et le brevet, dites-le nous : nous vous expliquons ce que demande chaque formule avant que vous réserviez.</p></div>''')
out.append('''<div class="card"><h2>Questions fréquentes</h2>
<details><summary>Peut-on plonger sans brevet ?</summary><p>Oui, avec le baptême : vous plongez accompagné d'un moniteur, après une courte préparation sur le bateau.</p></details>
<details><summary>Combien de temps faut-il prévoir ?</summary><p>Une journée pour le baptême, trois jours pour l'Open Water, deux jours pour l'Advanced.</p></details>
<details><summary>Que se passe-t-il si la météo ne permet pas de sortir ?</summary><p>Nous vous prévenons et nous déplaçons la sortie ou vous remboursons. La décision se prend sur place, le matin.</p></details>
<details><summary>Peut-on plonger depuis Marsa Alam ?</summary><p>Oui, deux plongées sur une journée, à partir de 80 € par personne. Indiquez votre hôtel dans la demande, nous confirmons la prise en charge.</p></details>
</div>''')
out.append(WA)
out.append('<div class="card"><h2>À voir aussi</h2><ul class="clean">'
           '<li><a href="/fr/toutes-les-excursions.html">Toutes les excursions depuis Hurghada</a></li>'
           '<li><a href="/fr/excursions-marsa-alam.html">Excursions depuis Marsa Alam</a></li>'
           '<li><a href="/fr/excursions-hurghada-choisir.html">Quelle excursion me convient ?</a></li></ul></div>')
out.append('</main>')
pre, suf = kopf('Plongée à Hurghada : baptême, PADI Open Water, Advanced',
                'Les trois formules de plongée à Hurghada avec les prix : baptême 45 €, PADI Open Water 300 €, Advanced 280 €, et ce qui est compris.',
                pfad)
open('fr/plongee-padi-hurghada.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print('geschrieben: fr/plongee-padi-hurghada.html')

# ---------- Nilkreuzfahrten
pfad = '/fr/croisieres-nil-hurghada.html'
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Fil d\'Ariane"><a href="/fr/">Accueil</a> › <span>Croisières sur le Nil</span></nav>')
out.append('<h1>Croisières sur le Nil depuis Hurghada</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Entre Louxor et Assouan, le Nil se visite sur un bateau qui avance la nuit et s\'arrête le jour. '
           'Depuis Hurghada, cela commence par la route jusqu\'au fleuve, puis la croisière, puis le retour.</p>')
out.append('''<div class="card"><h2>Les deux croisières en un coup d'œil</h2>
<h3>Trois nuits, d'Assouan à Louxor : à partir de 531 € par personne</h3>
<p>Le sens classique : on rejoint Assouan, on embarque, et le bateau descend vers Louxor avec les arrêts du programme. Trois nuits à bord, repas compris selon la formule du bateau.</p>
<h3>Quatre nuits, de Louxor à Assouan : à partir de 616 € par personne</h3>
<p>Le même fleuve dans l'autre sens, avec une nuit de plus et donc plus de temps à terre. Pour ceux qui veulent voir sans courir.</p>
<p style="font-size:.92rem;color:#4a627b">Prix par personne en cabine double. Le prix exact dépend de la cabine et de la date ; nous le confirmons avec la réservation.</p></div>''')
out.append('''<div class="card"><h2>Ce qu'il faut savoir avant de réserver</h2>
<ul>
<li>Le trajet Hurghada – fleuve se fait par la route, avec prise en charge à l'hôtel. Il fait partie du programme, pas de la croisière elle-même.</li>
<li>Les visites à terre (Karnak, Vallée des Rois, Philae, Kom Ombo, Edfu selon le programme) se font avec un guide. Les droits d'entrée des sites sont indiqués séparément.</li>
<li>Paiement sur place, sans acompte. Annulation gratuite jusqu'à 48 heures avant.</li>
<li>Les cabines se réservent à l'avance : en haute saison, les bateaux se remplissent plusieurs semaines avant.</li>
<li>La langue du guide est confirmée à la réservation.</li>
</ul></div>''')
out.append('''<div class="card"><h2>Une croisière ou un circuit terrestre ?</h2>
<p>Louxor et Assouan se visitent aussi sans bateau, en voiture et à l'hôtel. La croisière prend le rythme du fleuve : on se lève tôt pour les visites, on avance l'après-midi. Le circuit terrestre permet de rester plus longtemps sur un site. Dites-nous ce que vous préférez, nous vous conseillons l'une ou l'autre formule.</p></div>''')
out.append('''<div class="card"><h2>Questions fréquentes</h2>
<details><summary>Combien de jours faut-il prévoir ?</summary><p>Quatre jours pour trois nuits, cinq jours pour quatre nuits, trajet depuis Hurghada compris.</p></details>
<details><summary>Peut-on partir de Marsa Alam ?</summary><p>Oui. Depuis Marsa Alam, les formules commencent à 400 € par personne pour deux jours avec une nuit, et vont jusqu'à 1 100 € pour cinq jours et quatre nuits. Écrivez-nous avec vos dates.</p></details>
<details><summary>Les repas sont-ils compris ?</summary><p>Selon la formule du bateau, la pension complète est en général comprise. Le détail est confirmé avec la réservation.</p></details>
<details><summary>Faut-il réserver longtemps à l'avance ?</summary><p>Oui, surtout de novembre à mars. Les cabines se vendent plusieurs semaines avant le départ.</p></details>
</div>''')
out.append(WA)
out.append('<div class="card"><h2>À voir aussi</h2><ul class="clean">'
           '<li><a href="/fr/culture-histoire-hurghada.html">Culture et histoire : Louxor, Le Caire, Dendera</a></li>'
           '<li><a href="/fr/toutes-les-excursions.html">Toutes les excursions depuis Hurghada</a></li>'
           '<li><a href="/fr/hotels/index.html">Les hôtels de la mer Rouge</a></li></ul></div>')
out.append('</main>')
pre, suf = kopf('Croisières sur le Nil depuis Hurghada : prix et formules',
                'Les croisières sur le Nil depuis Hurghada : trois nuits Assouan–Louxor à partir de 531 €, quatre nuits Louxor–Assouan à partir de 616 €.',
                pfad)
open('fr/croisieres-nil-hurghada.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print('geschrieben: fr/croisieres-nil-hurghada.html')
