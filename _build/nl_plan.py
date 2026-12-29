#!/usr/bin/env python3
"""Niederländische Planungsseite /nl/excursies-hurghada-keuze.html"""
import re

donor = open('nl/orange-bay-hurghada.html', encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/nl/excursies-hurghada-keuze.html'
DE = 'https://pyramidenreisen.eu/hurghada-ausfluege.html'
EN = 'https://pyramidenreisen.eu/en/hurghada-excursions.html'
L = 'nl/alle-excursies.html'

G = [
 ('eilanden', 'Eilanden en boottochten',
  'De meeste tochten gaan naar de eilanden en zandbanken voor de kust. Het zijn groepstochten met lunch aan boord, een paar zijn privéboot. Wil je maar een halve dag, neem dan de glasbodem-boot of de tocht van twee uur naar de zandbank.',
  [('Orange Bay', '25', 'nl/orange-bay-hurghada.html'), ('Hula Hula Island', '25', 'nl/hula-hula-island-hurghada.html'), ('Mahmya', '80', 'nl/mahmya-eiland-hurghada.html')]),
 ('cultuur', 'Caïro, Luxor en cultuur',
  'Luxor is ongeveer vier uur rijden per kant, Caïro iets meer. Daar krijg je de grote graven en tempels voor terug. Er zijn dagtochten en varianten met een vlucht; met twee dagen kun je beide combineren.',
  [('Luxor dagtocht', '80', 'nl/luxor-excursie-hurghada.html'), ('Piramides van Gizeh', '95', 'nl/piramides-hurghada.html'), ('Caïro in twee dagen', '155', 'nl/kairo-twee-dagen.html')]),
 ('woestijn', 'Woestijn, quad en paardrijden',
  'Je gaat de woestijn in achter Hurghada: met de quad, buggy, jeep of te paard. Twee uur quad begint bij 25 € per persoon, langere safari\'s met een bedoeïenendorp en eten kosten meer. Kinderen rijden mee als passagier, onder de vier gratis.',
  [('Quad Makadi Bay', '25', 'nl/quad-makadi-bay-ochtend.html'), ('Quad bij zonsondergang', '25', 'nl/quad-makadi-zonsondergang.html')]),
 ('duiken', 'Duiken en snorkelen',
  'Voor duikers zijn er proefduiken en PADI-cursussen, voor snorkelaars begeleide riftochten. Wil je liever droog blijven, dan bekijk je het rif vanuit de glasbodem-boot of de duikboot.',
  [('Dolfijntocht met snorkelen', '30', 'nl/dolfijntocht-hurghada.html'), ('Glasbodem-boot', '20', 'nl/glasbodem-boot-hurghada.html')]),
 ('prive', 'Tochten die je privé boekt',
  'Sommige tochten zijn alleen voor jou: de privé-speedboot, de privétocht naar Mahmya, de quadtocht in Makadi Bay en de stadstour door El Gouna. Bij deze tochten betaal je per boot of per voertuig, niet per persoon.',
  [('Dolfijn met de speedboot', '25', 'nl/dolfijn-speedboot-hurghada.html'), ('Giftun met de speedboot', '40', 'nl/giftun-speedboot.html')]),
 ('pakketten', 'Pakketten met meerdere tochten',
  'Vijf pakketten combineren meerdere ervaringen in één boeking. Ze passen bij gasten die in één week veel willen zien zonder elke dag apart te boeken.',
  []),
]

out = []
out.append('<main class="container">')
out.append('<nav class="breadcrumb" aria-label="Kruimelpad"><a href="/nl/">Home</a> › <span>Excursies vanuit Hurghada</span></nav>')
out.append('<h1>Welke excursie vanuit Hurghada past bij mij?</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Ophalen in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay en Safaga. Deze pagina helpt je kiezen – de volledige lijst met prijs en duur staat op <a href="/nl/alle-excursies.html">alle excursies</a>.</p>')
out.append('''<div class="card">
<p>Hurghada is het vertrekpunt: van hier gaan we naar de eilanden in de Rode Zee, de woestijn achter de stad in, en op de lange dagtochten naar Caïro en Luxor. Je wordt bij je hotel opgehaald, niet alleen in Hurghada zelf maar ook in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay en Safaga. Je betaalt ter plaatse, na de tocht.</p>
<p>Deze pagina helpt je kiezen: wat voor tocht bij je past, wat het kost, hoe lang je weg bent en wat je meeneemt. De volledige lijst met prijs en duur staat op een eigen pagina; de zes groepen hieronder brengen je daar, en wat er in een tocht zit staat op de tochtpagina zelf.</p>
<p>Boeken gaat via WhatsApp: stuur de datum, het aantal personen en je hotel, dan bevestigen we ophaaltijd en prijs. We vragen geen aanbetaling.</p>
</div>''')
out.append('<nav class="card" aria-label="Onderwerpen"><h2>Op deze pagina</h2><ul style="columns:2;margin:0;padding-left:18px;line-height:1.8">')
for key, t, txt, links in G:
    out.append(f'<li><a href="#{key}">{t}</a></li>')
out.append('<li><a href="#ophalen">Ophalen bij het hotel</a></li><li><a href="#plannen">Hulp bij plannen</a></li><li><a href="#tips">Tips</a></li><li><a href="#faq">Veelgestelde vragen</a></li></ul></nav>')
for key, t, txt, links in G:
    out.append(f'<section class="card" id="{key}"><h2>{t}</h2><p>{txt}</p>')
    if links:
        out.append('<p>Bijvoorbeeld: ' + ' · '.join(f'<a href="/{u}">{n} vanaf {p} €</a>' for n, p, u in links) + '</p>')
    out.append(f'<p><a href="/{L}">Alle excursies in Hurghada en Marsa Alam</a></p></section>')
out.append('''<section class="card" id="ophalen"><h2>Ophalen bij je hotel</h2>
<p>We halen je bij het hotel op en brengen je terug. Ophalen zit in de prijs, zonder toeslag voor het vervoer – ook buiten Hurghada.</p>
<ul>
<li><strong>Hurghada:</strong> ophalen bij het hotel, inbegrepen in de prijs.</li>
<li><strong>El Gouna:</strong> ongeveer 25 km ten noorden van Hurghada, circa 35 minuten naar de haven, ophalen inbegrepen.</li>
<li><strong>Sahl Hasheesh:</strong> ongeveer 30 km ten zuiden van Hurghada, circa 40 minuten naar de haven, ophalen inbegrepen.</li>
<li><strong>Soma Bay:</strong> ongeveer 20 km ten zuiden van Hurghada, circa 30 minuten naar de haven, ophalen inbegrepen.</li>
<li><strong>Safaga:</strong> ongeveer 45 km ten zuiden van Hurghada, circa 50 minuten naar de haven, ophalen inbegrepen.</li>
<li><strong>El Quseir en Port Ghalib:</strong> ruim een uur van Hurghada. Bij sommige tochten is ophalen inbegrepen, bij andere geldt een toeslag – dat staat op de tochtpagina.</li>
</ul>
<p>De precieze ophaaltijd hangt af van je hotel en de volgorde van ophalen. Je krijgt hem de dag ervoor via WhatsApp.</p></section>''')
out.append('''<section class="card" id="plannen"><h2>Hulp bij plannen</h2>
<h3>Wat kost een excursie vanuit Hurghada?</h3>
<p>De goedkoopste tochten beginnen bij 18 € per persoon, bijvoorbeeld de stadstour door El Gouna. Boottochten naar de eilanden liggen meestal tussen 25 € en 45 € per persoon, Abu Dabbab met schildpadden en dugong is 85 €. Caïro en Luxor beginnen bij 80 € tot 95 € per persoon, meerdaagse tochten en Nijlreizen kosten meer. De prijs van elke tocht staat op de pagina en nog eens in het aanvraagvak.</p>
<h3>Privé of in een groep?</h3>
<p>Groepstochten zijn goedkoper omdat de kosten gedeeld worden. Privé zijn onder meer de privé-speedboot, de privétocht naar Mahmya, de quadtocht in Makadi Bay en de stadstour door El Gouna. Bij privétochten betaal je per boot of per voertuig, niet per persoon.</p>
<h3>Luxor of Caïro – wat is meer de moeite waard?</h3>
<p>Luxor is dichterbij: ongeveer vier uur per kant, met het Dal der Koningen en Karnak op het programma. Caïro is verder, met de piramides van Gizeh en het Groot Egyptisch Museum. Met één dag en een eerste bezoek aan Egypte kiezen de meeste gasten Caïro; wie er al was, kiest vaak Luxor.</p>
<h3>Wat past in een week vakantie?</h3>
<p>Twee of drie tochten per week is realistisch als je er stranddagen tussen wilt. Een mix werkt goed: één boottocht naar een eiland, één dag woestijn en één cultuurdag. Twee lange dagtochten achter elkaar zijn vermoeiend, want ze beginnen vroeg.</p>
<h3>Tochten met kinderen</h3>
<p>Korte boottochten met strand werken het best met kleine kinderen, net als de glasbodem-boot waar niemand nat wordt. Bij quadtochten rijden kinderen mee als passagier; onder de vier gratis, vanaf vijf half geld. Op de lange ritten naar Caïro en Luxor zitten kinderen veel uren in het voertuig.</p>
<h3>Begeleiding in het Nederlands</h3>
<p>Wij zijn een team in Hurghada en antwoorden in het Nederlands. Voor de gids ter plaatse: de taal wordt bij de boeking bevestigd, zodat je vooraf weet waar je aan toe bent.</p>
<h3>Vooraf boeken of ter plaatse?</h3>
<p>We vragen geen aanbetaling, dus je kunt ook kort van tevoren boeken. Voor populaire momenten – zonsondergang, weekend, feestdagen – is het wel slim om een dag of twee eerder te vragen. Gratis annuleren kan tot 48 uur voor het ophalen.</p></section>''')
out.append('''<section class="card" id="tips"><h2>Tips voor je tochten</h2>
<ol>
<li>Boek de boottocht vroeg in je vakantie: slaat het weer om, dan is er nog tijd voor een andere datum.</li>
<li>Neem meer water mee dan je denkt. Aan boord is drinken, in de woestijn niet altijd.</li>
<li>Voor de tempels in Luxor en Caïro: stevige schoenen, geen badkleding. De grond is heet en ongelijk.</li>
<li>Gebruik rifvriendelijke zonnebrand, of liever geen vlak voor het snorkelen – doe een lycra shirt aan.</li>
<li>Neem contant geld mee voor extra's: foto's, drinken op het eiland, fooi. Je betaalt ter plaatse.</li>
<li>Vraag de ophaaltijd de dag ervoor nog eens na als je van telefoon bent gewisseld.</li>
<li>Ben je gevoelig voor beweging, neem dan iets tegen reisziekte voor de ochtendboottocht.</li>
</ol>
<h3>Paklijst</h3>
<ul><li>Handdoek en badkleding</li><li>Zonnebrand met hoge factor en een hoed</li><li>Waterfles</li><li>Contant geld in euro of Egyptisch pond</li><li>Camera of telefoon, op de boot liever in een waterdicht hoesje</li><li>Een licht jack voor de terugrit in de avond</li><li>Voor cultuurdagen: lange broek, stevige schoenen</li></ul></section>''')
ZIT = [('&bdquo;We hebben een heel fijne dolfijnen- en snorkeltocht gehad! Er werd geluisterd naar wat we wilden, iedereen was heel aardig en het eten was volop en goed. We boeken zo weer.&ldquo;', 'Tini', 'Dolfijntocht met snorkelen', 'nl/dolfijntocht-hurghada.html'),
       ('&bdquo;Een prachtige tocht naar El Gouna. De gids was altijd vriendelijk, attent en behulpzaam. In het Engels. We voelden ons heel goed begeleid. Wil je een mooie tocht, neem dan deze.&ldquo;', 'Sabine', 'Stadstour El Gouna', 'nl/el-gouna-stadstour.html'),
       ('&bdquo;Privédagtochten naar Caïro en Luxor plus een boottocht met snorkelen naar Orange Bay. Onze chauffeurs waren op tijd, heel aardig en maakten de rijtijd prettig met boeiende gesprekken.&ldquo;', 'Anja', 'Privétochten', 'nl/alle-excursies.html'),
       ('&bdquo;De gids is de liefste persoon op aarde en vervult al je wensen. De prijzen zijn de laagste die er zijn, en ik ben vaak in Egypte geweest. De service is nog steeds uitstekend.&ldquo;', 'Petra', 'Tochten vanuit Hurghada', 'nl/alle-excursies.html')]
out.append('<section class="card"><h2>Wat gasten schreven</h2><div class="review-grid review-grid-2">')
for q, name, trip, link in ZIT:
    out.append(f'<figure class="review-card"><blockquote><p>{q}</p></blockquote><figcaption class="review-name">{name}</figcaption><p class="review-trip">Tocht: <a href="/{link}">{trip}</a></p></figure>')
out.append('</div></section>')
FAQ = [('Hoe boek ik een excursie vanuit Hurghada?', 'Stuur de datum, het aantal personen en je hotel via WhatsApp. Je krijgt de ophaaltijd en de prijs terug. Geen aanbetaling, je betaalt ter plaatse na de tocht.'),
 ('Word ik bij mijn hotel opgehaald?', 'Ja. Ophalen bij het hotel zit bij de meeste tochten in de prijs, ook in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay en Safaga. Waar een toeslag geldt, staat dat op de tochtpagina.'),
 ('Hoe betaal ik?', 'Contant ter plaatse, in euro of Egyptisch pond. We vragen geen vooruitbetaling.'),
 ('Kan ik gratis annuleren?', 'Meer dan 48 uur voor het ophalen gratis. Daarna gelden de stappen op de annuleringspagina.'),
 ('Wat gebeurt er bij slecht weer?', 'Kan een boot door wind of golven niet uitvaren, dan verplaatsen we de tocht naar een andere dag. Dat kost je niets.'),
 ('Welke tocht past bij kinderen?', 'Korte boottochten met strand, de glasbodem-boot en de quadtocht als passagier werken goed. Kinderen onder de vier zijn meestal gratis, vanaf vijf betalen ze de helft.'),
 ('Moet ik kunnen zwemmen?', 'Nee. Bij het snorkelen zijn er zwemvesten en helpt de bemanning je in het water. Op de glasbodem-boot en de duikboot kom je niet in het water.'),
 ('Hoe lang duren de tochten?', 'De kortste duren ongeveer twee uur, de boottochten naar de eilanden zes tot acht uur, en Caïro en Luxor kosten een hele dag met een vroege start. De duur staat op elke tochtpagina.'),
 ('Spreken de gidsen Nederlands?', 'Wij adviseren je in het Nederlands. De taal van de gids ter plaatse wordt bij de boeking bevestigd.'),
 ('Is er korting voor groepen en gezinnen?', 'Voor groepen vanaf zes personen maken we een groepprijs. Zet het aantal personen in je aanvraag, dan noemen we de prijs.')]
out.append('<section class="card" id="faq"><h2>Veelgestelde vragen over excursies vanuit Hurghada</h2>')
for q, a in FAQ:
    out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
out.append('</section></main>')

title = 'Welke excursie vanuit Hurghada past bij mij? Keuzegids 2027'
desc = 'Welke excursie vanuit Hurghada past bij jou? Ophaalgebieden, prijs, privé of groep, Luxor of Caïro, tips en veelgestelde vragen, plus de weg naar de juiste tocht.'
pre = donor[:donor.find('<main')]; suf = donor[donor.find('</main>') + len('</main>'):]
def s1(p, r, t): return re.sub(p, r, t, count=1, flags=re.S)
pre = s1(r'<title>.*?</title>', f'<title>{title}</title>', pre)
pre = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
pre = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', pre)
pre = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', pre)
pre = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
pre = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', pre)
pre = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', pre)
pre = pre.replace('</head>', f'<link rel="alternate" hreflang="de" href="{DE}">\n<link rel="alternate" hreflang="en" href="{EN}">\n<link rel="alternate" hreflang="nl" href="{URL}">\n<link rel="alternate" hreflang="x-default" href="{DE}">\n</head>')
# Karten wie auf der deutschen und englischen Planungsseite: die Spender-Regel
# .card:not(.hero) macht aus jeder Karte eine nackte Trennlinie mit 44px Luft.
SEL = '.container > .card:not(.hero), .wrap > .card:not(.hero)'
pre = pre.replace('</head>', '<style>' + SEL + '{background:#fff;box-shadow:0 3px 10px rgba(0,0,0,0.08);'
                   'border-radius:12px;border-top:0;padding:20px;margin-top:18px}</style>\n</head>')
pre = re.sub(r'<nav class="tr-langbar".*?</nav>\n?', '', pre, flags=re.S)
bar = ('<nav class="tr-langbar" aria-label="Taal"><div class="tr-langbar-in">'
       f'<a href="/hurghada-ausfluege.html" hreflang="de" lang="de">DE</a>'
       f'<a href="/en/hurghada-excursions.html" hreflang="en" lang="en">EN</a>'
       f'<a href="/nl/excursies-hurghada-keuze.html" hreflang="nl" lang="nl" aria-current="true">NL</a>'
       '</div></nav>\n')
j = pre.find('</nav>')
pre = pre[:j + 6] + '\n' + bar + pre[j + 6:]
open('nl/excursies-hurghada-keuze.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print("NL geschrieben")
