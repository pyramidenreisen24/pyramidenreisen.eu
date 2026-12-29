#!/usr/bin/env python3
"""Sechs fehlende franzoesische Tourenseiten."""
import re

vorlage = open('fr/glasbodenboot-hurghada.html', encoding='utf-8').read()
mstart = vorlage.find('<div class="card booking-request"')
mform = vorlage.find('</form>', mstart)
mend = vorlage.find('<div class="card"', mform)
BLOCK = vorlage[mstart:mend]

def kopf(titel, desc, pfad, tourname, preis, kind=None):
    pre = vorlage[:vorlage.find('<main')]
    suf = vorlage[vorlage.find('</main>') + len('</main>'):]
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
    pre = pre.replace('"name": "Bateau à fond de verre Hurghada : le récif sans se mouiller"', f'"name": "{tourname}"')
    pre = re.sub(r'"description": "Bateau à fond de verre à Hurghada[^"]*"', f'"description": "{desc}"', pre)
    blk = BLOCK
    blk = blk.replace('data-tour="Bateau à fond de verre Hurghada : le récif sans se mouiller"', f'data-tour="{tourname}"')
    blk = blk.replace('data-preis="20"', f'data-preis="{preis}"')
    blk = blk.replace('<strong>20 €</strong>', f'<strong>{preis} €</strong>')
    if kind is None:
        blk = re.sub(r'\s*<p class="br-kind">[^<]*</p>', '', blk)
        blk = re.sub(r'\s*data-kind="[^"]*"', '', blk)
    else:
        blk = blk.replace('data-kind="10"', f'data-kind="{kind}"')
        blk = re.sub(r'<p class="br-kind">[^<]*</p>', f'<p class="br-kind">Enfants {kind} €</p>', blk)
    return pre, blk, suf

WA = ('<div class="card"><h2>Une question ?</h2><p>Écrivez-nous sur WhatsApp. Nous répondons en français.</p>'
      '<p>WhatsApp : +20 128 175 8065<br>24 heures sur 24 (heure égyptienne).</p></div>')

def baue(pfad, titel, desc, h1, lead, karten, faq, preis, kind, tourname, siehe):
    pre, blk, suf = kopf(titel, desc, pfad, tourname, preis, kind)
    out = ['<main class="container">']
    kr = re.sub(r'[^a-z-]', '', pfad.split('/')[1].replace('.html', '')).replace('-', ' ')
    out.append(f'<nav class="breadcrumb" aria-label="Fil d\'Ariane"><a href="/fr/">Accueil</a> › <span>{h1}</span></nav>')
    out.append(f'<h1>{h1}</h1>')
    out.append(f'<p style="font-size:1.05rem;margin:0 0 10px">{lead}</p>')
    out.append(karten)
    out.append(blk.rstrip())
    f = ['<div class="card"><h2>Questions fréquentes</h2>']
    for q, a in faq:
        f.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
    f.append('</div>')
    out.append(''.join(f))
    out.append(WA)
    out.append('<div class="card"><h2>À voir aussi</h2><ul class="clean">' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in siehe) + '</ul></div>')
    out.append('</main>')
    open(pfad.lstrip('/'), 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
    print('geschrieben:', pfad)

STD = ('<ul><li>Prise en charge à l\'hôtel, avec le retour.</li>'
       '<li>Paiement sur place, sans acompte. Annulation gratuite jusqu\'à 48 heures avant.</li>'
       '<li>La langue de l\'encadrement est confirmée à la réservation.</li></ul>')

baue('/fr/bapteme-plongee-hurghada.html',
     'Baptême de plongée à Hurghada : premier plongeon au récif',
     'Baptême de plongée à Hurghada : une journée, environ 8 heures, matériel et déjeuner compris, à partir de 45 € par personne.',
     'Baptême de plongée à Hurghada',
     'Une journée sur le bateau, un moniteur avec vous dans l\'eau, et le récif vu d\'en bas pour la première fois. Aucun brevet n\'est demandé.',
     '''<div class="card"><h2>La journée</h2>
<ul><li>Prise en charge à l'hôtel le matin, retour en fin d'après-midi.</li>
<li>Environ 8 heures au total, dont la traversée et le déjeuner à bord.</li>
<li>Une préparation courte sur le bateau, puis le plongeon accompagné par le moniteur.</li>
<li>Matériel de plongée et déjeuner compris.</li></ul>
<p>Savoir nager tranquillement suffit : le moniteur reste à côté de vous et gère la descente.</p></div>''',
     [('Faut-il un brevet ?', 'Non. Le baptême est justement la formule sans brevet, accompagnée par un moniteur.'),
      ('Combien de temps sous l\'eau ?', 'Le temps dépend de vous et des conditions. Le moniteur adapte la durée à votre aise.'),
      ('Peut-on venir avec des enfants ?', 'Les moins de 4 ans ne paient pas, à partir de 5 ans la moitié du prix. Dites-nous l\'âge au moment de la demande.')],
     45, 22, 'Baptême de plongée à Hurghada : premier plongeon au récif',
     [('/fr/plongee-padi-hurghada.html', 'Plongée à Hurghada : les trois formules'), ('/fr/padi-open-water-hurghada.html', 'PADI Open Water : le brevet en trois jours'), ('/fr/toutes-les-excursions.html', 'Toutes les excursions depuis Hurghada')])

baue('/fr/padi-open-water-hurghada.html',
     'PADI Open Water Diver à Hurghada : le brevet en trois jours',
     'PADI Open Water Diver à Hurghada : trois jours, matériel et certificat compris, à partir de 300 € par personne.',
     'PADI Open Water Diver à Hurghada',
     'Le brevet qui permet de plonger partout dans le monde, jusqu\'à 18 mètres, avec un binôme. Trois jours, matériel et certificat compris.',
     '''<div class="card"><h2>Les trois jours</h2>
<ul><li>Jour 1 : théorie et premiers exercices en eau peu profonde.</li>
<li>Jour 2 : plongées sur le récif depuis le bateau.</li>
<li>Jour 3 : les dernières plongées et l'examen, puis le certificat.</li>
<li>Matériel de plongée et certificat compris.</li></ul>
<p>Pour l'Open Water, il faut pouvoir nager 200 mètres et rester 10 minutes à la surface sans matériel : c'est une exigence du brevet PADI.</p></div>''',
     [('Le brevet est-il reconnu ailleurs ?', 'Oui. Le PADI Open Water est reconnu dans le monde entier et ne se refait pas à chaque voyage.'),
      ('Combien de temps par jour ?', 'Comptez la journée, avec la sortie en bateau et le retour à l\'hôtel.'),
      ('Et si je n\'ai jamais plongé ?', 'C\'est le cas de la plupart des participants. Les deux premières plongées se font en eau peu profonde.')],
     300, 150, 'PADI Open Water Diver à Hurghada : le brevet en trois jours',
     [('/fr/bapteme-plongee-hurghada.html', 'Baptême de plongée : essayer en une journée'), ('/fr/padi-advanced-hurghada.html', 'PADI Advanced : après le brevet'), ('/fr/plongee-padi-hurghada.html', 'Plongée à Hurghada : les trois formules')])

baue('/fr/padi-advanced-hurghada.html',
     'PADI Advanced Open Water à Hurghada : cinq plongées en deux jours',
     'PADI Advanced Open Water à Hurghada : deux jours, cinq plongées comprises, à partir de 280 € par personne.',
     'PADI Advanced Open Water à Hurghada',
     'Le cours qui suit l\'Open Water : deux jours, cinq plongées, et une spécialité que vous choisissez. On y travaille la navigation et la profondeur.',
     '''<div class="card"><h2>Le programme</h2>
<ul><li>Deux jours sur le bateau, cinq plongées au total.</li>
<li>Deux plongées imposées : navigation et profondeur.</li>
<li>Trois plongées de spécialité, choisies avec le moniteur.</li>
<li>Matériel et certificat compris.</li></ul>
<p>Le cours suppose le brevet Open Water. Si vous ne l'avez pas encore, commencez par l'Open Water.</p></div>''',
     [('Faut-il l\'Open Water d\'abord ?', 'Oui. L\'Advanced est le niveau suivant et demande le brevet Open Water.'),
      ('Combien de plongées ?', 'Cinq plongées sur deux jours, dont la navigation et la profondeur.'),
      ('Peut-on choisir les spécialités ?', 'Oui, trois plongées de spécialité se choisissent avec le moniteur, selon les conditions et vos envies.')],
     280, 140, 'PADI Advanced Open Water à Hurghada : cinq plongées en deux jours',
     [('/fr/padi-open-water-hurghada.html', 'PADI Open Water : le brevet en trois jours'), ('/fr/plongee-padi-hurghada.html', 'Plongée à Hurghada : les trois formules'), ('/fr/toutes-les-excursions.html', 'Toutes les excursions depuis Hurghada')])

baue('/fr/plongee-marsa-alam.html',
     'Plongée à Marsa Alam : deux plongées en une journée',
     'Plongée à Marsa Alam : une journée, deux plongées, à partir de 80 € par personne. Prise en charge à l\'hôtel.',
     'Plongée à Marsa Alam',
     'Deux plongées sur une journée, au départ de votre hôtel à Marsa Alam. Les récifs du sud sont plus calmes et moins fréquentés que ceux de Hurghada.',
     '''<div class="card"><h2>La journée</h2>
<ul><li>Prise en charge à l'hôtel à Marsa Alam, transfert vers le port.</li>
<li>Deux plongées dans la journée, avec une pause entre les deux.</li>
<li>Retour à l'hôtel en fin d'après-midi.</li>
<li>Paiement sur place, sans acompte.</li></ul>
<p>Indiquez votre hôtel dans la demande : le temps de route dépend de l'endroit où vous logez, et nous confirmons l'heure de prise en charge pour ce trajet.</p></div>''',
     [('Faut-il un brevet ?', 'Oui, pour deux plongées autonomes. Sans brevet, le baptême est la bonne formule.'),
      ('Le matériel est-il compris ?', 'Demandez-le dans la demande : nous confirmons ce qui est fourni et ce que vous apportez.'),
      ('Et si je logez à Port Ghalib ou El Quseir ?', 'Écrivez-nous avec votre hôtel, nous vérifions la prise en charge depuis ces localités.')],
     80, 40, 'Plongée à Marsa Alam : deux plongées en une journée',
     [('/fr/excursions-marsa-alam.html', 'Excursions depuis Marsa Alam'), ('/fr/plongee-padi-hurghada.html', 'Plongée et cours PADI à Hurghada'), ('/fr/toutes-les-excursions.html', 'Toutes les excursions')])

baue('/fr/croisiere-nil-trois-nuits.html',
     'Croisière sur le Nil, trois nuits d\'Assouan à Louxor',
     'Croisière sur le Nil de trois nuits d\'Assouan à Louxor depuis Hurghada, à partir de 531 € par personne.',
     'Croisière sur le Nil : trois nuits, Assouan – Louxor',
     'Le sens classique du fleuve : on rejoint Assouan, on embarque, et le bateau descend vers Louxor avec les arrêts du programme.',
     '''<div class="card"><h2>Le déroulement</h2>
<ul><li>Route de Hurghada à Assouan, avec prise en charge à l'hôtel.</li>
<li>Trois nuits à bord, en cabine double.</li>
<li>Les visites du programme se font à terre avec un guide.</li>
<li>Retour de Louxor à Hurghada en fin de croisière.</li></ul>
<p>Le prix exact dépend de la cabine et de la date ; nous le confirmons avec la réservation. Les droits d'entrée des sites sont indiqués séparément.</p></div>''',
     [('Les repas sont-ils compris ?', 'Selon la formule du bateau, la pension complète est en général comprise. Le détail est confirmé à la réservation.'),
      ('Combien de jours en tout ?', 'Quatre jours, trajet depuis Hurghada compris.'),
      ('Faut-il réserver tôt ?', 'Oui, surtout de novembre à mars : les cabines se vendent plusieurs semaines avant le départ.')],
     531, None, 'Croisière sur le Nil : trois nuits, Assouan – Louxor',
     [('/fr/croisiere-nil-quatre-nuits.html', 'Croisière de quatre nuits, Louxor – Assouan'), ('/fr/croisieres-nil-hurghada.html', 'Croisières sur le Nil depuis Hurghada'), ('/fr/culture-histoire-hurghada.html', 'Culture et histoire : Louxor, Le Caire, Dendera')])

baue('/fr/croisiere-nil-quatre-nuits.html',
     'Croisière sur le Nil, quatre nuits de Louxor à Assouan',
     'Croisière sur le Nil de quatre nuits de Louxor à Assouan depuis Hurghada, à partir de 616 € par personne.',
     'Croisière sur le Nil : quatre nuits, Louxor – Assouan',
     'Le même fleuve dans l\'autre sens, avec une nuit de plus : plus de temps à terre, et un rythme plus calme.',
     '''<div class="card"><h2>Le déroulement</h2>
<ul><li>Route de Hurghada à Louxor, avec prise en charge à l'hôtel.</li>
<li>Quatre nuits à bord, en cabine double.</li>
<li>Les visites du programme se font à terre avec un guide.</li>
<li>Retour d'Assouan à Hurghada en fin de croisière.</li></ul>
<p>Le prix exact dépend de la cabine et de la date ; nous le confirmons avec la réservation. Les droits d'entrée des sites sont indiqués séparément.</p></div>''',
     [('Pourquoi une nuit de plus ?', 'Pour voir les mêmes sites sans courir, avec une matinée de plus à terre.'),
      ('Combien de jours en tout ?', 'Cinq jours, trajet depuis Hurghada compris.'),
      ('Peut-on partir de Marsa Alam ?', 'Oui, les formules depuis Marsa Alam existent aussi. Écrivez-nous avec vos dates.')],
     616, None, 'Croisière sur le Nil : quatre nuits, Louxor – Assouan',
     [('/fr/croisiere-nil-trois-nuits.html', 'Croisière de trois nuits, Assouan – Louxor'), ('/fr/croisieres-nil-hurghada.html', 'Croisières sur le Nil depuis Hurghada'), ('/fr/culture-histoire-hurghada.html', 'Culture et histoire : Louxor, Le Caire, Dendera')])
