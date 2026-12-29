#!/usr/bin/env python3
"""Sechs fehlende schwedische Tourenseiten."""
import re

vorlage = open('sv/paradise-island-hurghada.html', encoding='utf-8').read()
donor = open('sv/dykning-padi-hurghada.html', encoding='utf-8').read()

mstart = vorlage.find('<div class="card booking-request"')
mform = vorlage.find('</form>', mstart)
mend = vorlage.find('<div class="card"', mform)
BLOCK = vorlage[mstart:mend]
WA = ('<div class="card"><h2>Frågor?</h2><p>Skriv till oss på WhatsApp. Vi svarar på svenska.</p>'
      '<p>WhatsApp: +20 128 175 8065<br>Dygnet runt (egyptisk tid).</p></div>')


def kopf(titel, desc, pfad, tourname, preis, kind, quelle):
    pre = quelle[:quelle.find('<main')]
    suf = quelle[quelle.find('</main>') + len('</main>'):]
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
    pre = pre.replace('</head>', f'<link rel="alternate" hreflang="sv" href="https://pyramidenreisen.eu{pfad}">\n</head>')
    pre = re.sub(r'"name": "[^"]{5,120}"', f'"name": "{tourname}"', pre, count=1)
    return pre, suf


def baue(pfad, titel, desc, h1, lead, karten, faq, preis, kind, tourname, siehe):
    pre, suf = kopf(titel, desc, pfad, tourname, preis, kind, vorlage)
    blk = BLOCK
    blk = re.sub(r'data-tour="[^"]*"', f'data-tour="{tourname}"', blk)
    blk = re.sub(r'data-preis="[^"]*"', f'data-preis="{preis}"', blk)
    blk = re.sub(r'<strong>\d+ €</strong>', f'<strong>{preis} €</strong>', blk)
    if kind is None:
        blk = re.sub(r'\s*<p class="br-kind">[^<]*</p>', '', blk)
        blk = re.sub(r'\s*data-kind="[^"]*"', '', blk)
    else:
        blk = re.sub(r'data-kind="[^"]*"', f'data-kind="{kind}"', blk)
        blk = re.sub(r'<p class="br-kind">[^<]*</p>', f'<p class="br-kind">Barn {kind} €</p>', blk)
    out = ['<main class="container">']
    out.append(f'<nav class="breadcrumb" aria-label="Brödsmulor"><a href="/sv/">Hem</a> › <span>{h1}</span></nav>')
    out.append(f'<h1>{h1}</h1>')
    out.append(f'<p style="font-size:1.05rem;margin:0 0 10px">{lead}</p>')
    out.append(karten)
    out.append(blk.rstrip())
    f = ['<div class="card"><h2>Vanliga frågor</h2>']
    for q, a in faq:
        f.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
    f.append('</div>')
    out.append(''.join(f))
    out.append(WA)
    out.append('<div class="card"><h2>Passar också</h2><ul class="clean">' +
               ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in siehe) + '</ul></div>')
    out.append('</main>')
    open(pfad.lstrip('/'), 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
    print('geschrieben:', pfad)


baue('/sv/introduktionsdykning-hurghada.html',
     'Introduktionsdykning i Hurghada: första dyket vid revet',
     'Introduktionsdykning i Hurghada: en dag, cirka 8 timmar, utrustning och lunch ingår, från 45 € per person.',
     'Introduktionsdykning i Hurghada',
     'En dag på båten, en instruktör vid din sida i vattnet och revet sett underifrån för första gången. Ingen certifiering krävs.',
     '''<div class="card"><h2>Dagen</h2>
<ul><li>Upphämtning vid hotellet på morgonen, tillbaka sent på eftermiddagen.</li>
<li>Cirka 8 timmar totalt, inklusive överfarten och lunchen ombord.</li>
<li>Kort genomgång på båten, sedan dyker du tillsammans med instruktören.</li>
<li>Dykutrustning och lunch ingår.</li></ul>
<p>Det räcker att du kan simma lugnt: instruktören är med hela vägen och sköter nedstigningen.</p></div>''',
     [('Krävs certifikat?', 'Nej. Introduktionsdykning är just formen utan certifikat, med instruktör.'),
      ('Hur länge är man under vattnet?', 'Det beror på dig och förhållandena. Instruktören anpassar efter din takt.'),
      ('Kan barn följa med?', 'Under 4 år gratis, från 5 år halva priset. Skriv åldern i förfrågan.')],
     45, 22, 'Introduktionsdykning i Hurghada: första dyket vid revet',
     [('/sv/dykning-padi-hurghada.html', 'Dykning i Hurghada: de tre formerna'),
      ('/sv/padi-open-water-hurghada.html', 'PADI Open Water: certifikatet på tre dagar'),
      ('/sv/alla-utflykter.html', 'Alla utflykter')])

baue('/sv/padi-open-water-hurghada.html',
     'PADI Open Water Diver i Hurghada: certifikatet på tre dagar',
     'PADI Open Water Diver i Hurghada: tre dagar, utrustning och certifikat ingår, från 300 € per person.',
     'PADI Open Water Diver i Hurghada',
     'Certifikatet som låter dig dyka på vilket hav som helst, ner till 18 meter, med en partner. Tre dagar, utrustning och certifikat ingår.',
     '''<div class="card"><h2>De tre dagarna</h2>
<ul><li>Dag 1: teori och de första övningarna på grunt vatten.</li>
<li>Dag 2: dyk vid revet från båten.</li>
<li>Dag 3: de sista dyken och provet, sedan certifikatet.</li>
<li>Dykutrustning och certifikat ingår.</li></ul>
<p>För Open Water ska du kunna simma 200 meter och flyta 10 minuter utan utrustning: det är PADI:s krav, inte vårt.</p></div>''',
     [('Gäller certifikatet utomlands?', 'Ja. PADI Open Water gäller över hela världen och behöver inte göras om för varje resa.'),
      ('Hur lång är en dag?', 'Räkna med hela dagen, med båtturen och återkomsten till hotellet.'),
      ('Vad om jag aldrig dykt?', 'De flesta börjar så. De två första dyken sker på grunt vatten.')],
     300, 150, 'PADI Open Water Diver i Hurghada: certifikatet på tre dagar',
     [('/sv/introduktionsdykning-hurghada.html', 'Introduktionsdykning: prova på en dag'),
      ('/sv/padi-advanced-hurghada.html', 'PADI Advanced: nästa steg'),
      ('/sv/dykning-padi-hurghada.html', 'Dykning i Hurghada: de tre formerna')])

baue('/sv/padi-advanced-hurghada.html',
     'PADI Advanced Open Water i Hurghada: fem dyk på två dagar',
     'PADI Advanced Open Water i Hurghada: två dagar, fem dyk ingår, från 280 € per person.',
     'PADI Advanced Open Water i Hurghada',
     'Nivån efter Open Water: två dagar, fem dyk och en specialitet du väljer själv. Navigation och djup står i centrum.',
     '''<div class="card"><h2>Programmet</h2>
<ul><li>Två dagar på båten, fem dyk totalt.</li>
<li>Två obligatoriska dyk: navigation och djup.</li>
<li>Tre specialitetsdyk, valda tillsammans med instruktören.</li>
<li>Utrustning och certifikat ingår.</li></ul>
<p>Kursen förutsätter Open Water. Har du den inte än, börja med Open Water.</p></div>''',
     [('Krävs Open Water först?', 'Ja. Advanced är nästa nivå och kräver Open Water.'),
      ('Hur många dyk?', 'Fem dyk på två dagar, bland dem navigation och djup.'),
      ('Kan jag välja specialitet?', 'Ja, tre dyk väljs tillsammans med instruktören utifrån förhållandena.')],
     280, 140, 'PADI Advanced Open Water i Hurghada: fem dyk på två dagar',
     [('/sv/padi-open-water-hurghada.html', 'PADI Open Water: certifikatet på tre dagar'),
      ('/sv/dykning-padi-hurghada.html', 'Dykning i Hurghada: de tre formerna'),
      ('/sv/alla-utflykter.html', 'Alla utflykter')])

baue('/sv/dykning-marsa-alam.html',
     'Dykning från Marsa Alam: två dyk på en dag',
     'Dykning från Marsa Alam: en dag, två dyk, från 80 € per person. Upphämtning vid hotellet.',
     'Dykning från Marsa Alam',
     'Två dyk på en dag, med start från ditt hotell i Marsa Alam. Reven i söder är lugnare och mindre besökta än utanför Hurghada.',
     '''<div class="card"><h2>Dagen</h2>
<ul><li>Upphämtning vid hotellet i Marsa Alam, transfer till hamnen.</li>
<li>Två dyk under dagen, med paus mellan.</li>
<li>Tillbaka till hotellet sent på eftermiddagen.</li>
<li>Betalning på plats, ingen förskottsbetalning.</li></ul>
<p>Skriv hotellet i förfrågan: restiden beror på var du bor, och vi anger upphämtningstiden för just den sträckan.</p></div>''',
     [('Krävs certifikat?', 'För två självständiga dyk, ja. Utan certifikat är introduktionsdykning rätt form.'),
      ('Ingår utrustning?', 'Skriv det i förfrågan: vi bekräftar vad vi står för och vad du tar med.'),
      ('Om jag bor i Port Ghalib eller El Quseir?', 'Skriv till oss med hotellet, så kollar vi upphämtning därifrån.')],
     80, 40, 'Dykning från Marsa Alam: två dyk på en dag',
     [('/sv/marsa-alam-utflykter.html', 'Utflykter från Marsa Alam'),
      ('/sv/dykning-padi-hurghada.html', 'Dykning och PADI i Hurghada'),
      ('/sv/alla-utflykter.html', 'Alla utflykter')])

baue('/sv/nilkryssning-tre-natter.html',
     'Nilkryssning tre nätter: Assuan till Luxor',
     'Nilkryssning med tre nätter från Assuan till Luxor, från Hurghada, från 531 € per person.',
     'Nilkryssning: tre nätter, Assuan – Luxor',
     'Flodens klassiska riktning: vi åker till Assuan, går ombord och båten går norrut mot Luxor med programmets stopp.',
     '''<div class="card"><h2>Upplägget</h2>
<ul><li>Resa från Hurghada till Assuan, upphämtning vid hotellet.</li>
<li>Tre nätter ombord, i dubbelhytt.</li>
<li>Programmets platser besöks iland med guide.</li>
<li>Återresa från Luxor till Hurghada efter kryssningen.</li></ul>
<p>Exakt pris beror på hytt och datum; vi bekräftar det med bokningen. Entréer anges separat.</p></div>''',
     [('Ingår måltiderna?', 'Beroende på båtens paket, oftast helpension. Detaljerna bekräftas med bokningen.'),
      ('Hur många dagar totalt?', 'Fyra dagar, inklusive resan från Hurghada.'),
      ('Måste man boka tidigt?', 'Ja, särskilt november till mars: hytterna säljs slut veckor före avgång.')],
     531, None, 'Nilkryssning: tre nätter, Assuan – Luxor',
     [('/sv/nilkryssning-fyra-natter.html', 'Fyra nätter, Luxor – Assuan'),
      ('/sv/nilcruise-hurghada.html', 'Nilkryssningar från Hurghada'),
      ('/sv/kultur-historia-hurghada.html', 'Kultur och historia: Luxor, Kairo, Dendera')])

baue('/sv/nilkryssning-fyra-natter.html',
     'Nilkryssning fyra nätter: Luxor till Assuan',
     'Nilkryssning med fyra nätter från Luxor till Assuan, från Hurghada, från 616 € per person.',
     'Nilkryssning: fyra nätter, Luxor – Assuan',
     'Samma flod åt andra hållet, med en natt mer: mer tid iland och ett lugnare tempo.',
     '''<div class="card"><h2>Upplägget</h2>
<ul><li>Resa från Hurghada till Luxor, upphämtning vid hotellet.</li>
<li>Fyra nätter ombord, i dubbelhytt.</li>
<li>Programmets platser besöks iland med guide.</li>
<li>Återresa från Assuan till Hurghada efter kryssningen.</li></ul>
<p>Exakt pris beror på hytt och datum; vi bekräftar det med bokningen. Entréer anges separat.</p></div>''',
     [('Varför en natt mer?', 'För att se samma platser utan stress, med en förmiddag mer iland.'),
      ('Hur många dagar totalt?', 'Fem dagar, inklusive resan från Hurghada.'),
      ('Kan man åka från Marsa Alam?', 'Ja, det finns former även från Marsa Alam. Skriv till oss med datumen.')],
     616, None, 'Nilkryssning: fyra nätter, Luxor – Assuan',
     [('/sv/nilkryssning-tre-natter.html', 'Tre nätter, Assuan – Luxor'),
      ('/sv/nilcruise-hurghada.html', 'Nilkryssningar från Hurghada'),
      ('/sv/kultur-historia-hurghada.html', 'Kultur och historia: Luxor, Kairo, Dendera')])
