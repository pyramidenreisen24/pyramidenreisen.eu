#!/usr/bin/env python3
"""Ungarische Seiten: sechs Tourenseiten und fuenf Themenseiten."""
import re, json, os

de_hu = json.load(open('/tmp/de_hu.json', encoding='utf-8'))
preise = json.load(open('_build/preise.json', encoding='utf-8'))['touren']
vorlage = open('hu/paradise-island-hurgada.html', encoding='utf-8').read()
donor = open('hu/hurgadai-kirandulas-valasztas.html', encoding='utf-8').read()

mstart = vorlage.find('<div class="card booking-request"')
mform = vorlage.find('</form>', mstart)
mend = vorlage.find('<div class="card"', mform)
BLOCK = vorlage[mstart:mend]
WA = ('<div class="card"><h2>Kérdésed van?</h2><p>Írj WhatsAppon. Magyarul válaszolunk.</p>'
      '<p>WhatsApp: +20 128 175 8065<br>0–24 (egyiptomi idő).</p></div>')


def kopf(titel, desc, pfad, quelle):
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
    pre = pre.replace('</head>', f'<link rel="alternate" hreflang="hu" href="https://pyramidenreisen.eu{pfad}">\n</head>')
    pre = re.sub(r'"name": "[^"]{5,120}"', f'"name": "{titel}"', pre, count=1)
    return pre, suf


def tourenseite(pfad, titel, desc, h1, lead, karten, faq, preis, kind, tourname, siehe):
    pre, suf = kopf(titel, desc, pfad, vorlage)
    blk = BLOCK
    blk = re.sub(r'data-tour="[^"]*"', f'data-tour="{tourname}"', blk)
    blk = re.sub(r'data-preis="[^"]*"', f'data-preis="{preis}"', blk)
    blk = re.sub(r'<strong>\d+ €-tól</strong>', f'<strong>{preis} €-tól</strong>', blk)
    if kind is None:
        blk = re.sub(r'\s*<p class="br-kind">[^<]*</p>', '', blk)
        blk = re.sub(r'\s*data-kind="[^"]*"', '', blk)
    else:
        blk = re.sub(r'data-kind="[^"]*"', f'data-kind="{kind}"', blk)
        blk = re.sub(r'<p class="br-kind">[^<]*</p>', f'<p class="br-kind">Gyerekek {kind} €</p>', blk)
    out = ['<main class="container">']
    out.append(f'<nav class="breadcrumb" aria-label="Morzsamenü"><a href="/hu/">Főoldal</a> › <span>{h1}</span></nav>')
    out.append(f'<h1>{h1}</h1>')
    out.append(f'<p style="font-size:1.05rem;margin:0 0 10px">{lead}</p>')
    out.append(karten)
    out.append(blk.rstrip())
    f = ['<div class="card"><h2>Gyakori kérdések</h2>']
    for q, a in faq:
        f.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
    f.append('</div>')
    out.append(''.join(f))
    out.append(WA)
    out.append('<div class="card"><h2>Ezt is nézd meg</h2><ul class="clean">' +
               ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in siehe) + '</ul></div>')
    out.append('</main>')
    open(pfad.lstrip('/'), 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
    print('geschrieben:', pfad)


def hub(pfad, titel, desc, h1, lead, inhalt, siehe, zusatz=None):
    pre, suf = kopf(titel, desc, pfad, donor)
    out = ['<main class="container">']
    out.append(f'<nav class="breadcrumb" aria-label="Morzsamenü"><a href="/hu/">Főoldal</a> › <span>{h1}</span></nav>')
    out.append(f'<h1>{h1}</h1>')
    out.append(f'<p style="font-size:1.05rem;margin:0 0 10px">{lead}</p>')
    out.append(inhalt)
    if zusatz:
        out.append(zusatz)
    out.append(WA)
    out.append('<div class="card"><h2>Ezt is nézd meg</h2><ul class="clean">' +
               ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in siehe) + '</ul></div>')
    out.append('</main>')
    open(pfad.lstrip('/'), 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
    print('geschrieben:', pfad)


# ---------- Tourenseiten
tourenseite('/hu/bevezeto-buvarozas-hurgada.html',
            'Bevezető búvárkodás Hurgadában: az első merülés a zátonynál',
            'Bevezető búvárkodás Hurgadában: egy nap, körülbelül 8 óra, felszerelés és ebéd az árban, 45 €-tól személyenként.',
            'Bevezető búvárkodás Hurgadában',
            'Egy nap a hajón, oktató mellett a vízben, és a zátony először alulról. Nem kell hozzá semmilyen bizonyítvány.',
            '''<div class="card"><h2>A nap menete</h2>
<ul><li>Reggel felvétel a szállodától, kora este visszaérkezés.</li>
<li>Körülbelül 8 óra összesen, az átkeléssel és az ebéddel együtt.</li>
<li>Rövid eligazítás a hajón, majd az oktatóval együtt merülsz.</li>
<li>A búvárfelszerelés és az ebéd az árban van.</li></ul>
<p>Nyugodt úszástudás elég: az oktató végig melletted van, és ő irányítja a merülést.</p></div>''',
            [('Kell hozzá búvárvizsga?', 'Nem. Ez a forma éppen vizsga nélküli, oktató kíséretében.'),
             ('Mennyi időt töltök a víz alatt?', 'Ez tőled és a körülményektől függ. Az oktató a te tempódhoz igazítja.'),
             ('Jöhet gyerek is?', '4 év alatt ingyenes, 5 évtől fél áron. Írd meg a kort a kérésben.')],
            45, 22, 'Bevezető búvárkodás Hurgadában: az első merülés a zátonynál',
            [('/hu/buvarozas-padi-hurgada.html', 'Búvárkodás Hurgadában: a három forma'),
             ('/hu/padi-open-water-hurgada.html', 'PADI Open Water: a vizsga három nap alatt'),
             ('/hu/osszes-kirandulas.html', 'Összes kirándulás')])

tourenseite('/hu/padi-open-water-hurgada.html',
            'PADI Open Water Diver Hurgadában: a búvárvizsga három nap alatt',
            'PADI Open Water Diver Hurgadában: három nap, felszerelés és bizonyítvány az árban, 300 €-tól személyenként.',
            'PADI Open Water Diver Hurgadában',
            'A vizsga, amellyel a világ bármelyik tengerén merülhetsz 18 méterig, társ mellett. Három nap, felszerelés és bizonyítvány az árban.',
            '''<div class="card"><h2>A három nap</h2>
<ul><li>1. nap: elmélet és az első gyakorlatok sekély vízben.</li>
<li>2. nap: merülések a zátonynál, a hajóról.</li>
<li>3. nap: az utolsó merülések és a vizsga, utána a bizonyítvány.</li>
<li>A búvárfelszerelés és a bizonyítvány az árban van.</li></ul>
<p>Az Open Waterhez 200 métert úszni és 10 percet felszínen lebegni kell felszerelés nélkül: ez a PADI vizsga feltétele.</p></div>''',
            [('Jó a vizsga külföldön is?', 'Igen. A PADI Open Watert világszerte elfogadják, nem kell minden útnál újra kezdeni.'),
             ('Mennyi idő egy nap?', 'Egész napos program, a hajóúttal és a szállodába való visszatéréssel.'),
             ('Mi van, ha még soha nem merültem?', 'A résztvevők többsége így kezdi. Az első két merülés sekély vízben van.')],
            300, 150, 'PADI Open Water Diver Hurgadában: a búvárvizsga három nap alatt',
            [('/hu/bevezeto-buvarozas-hurgada.html', 'Bevezető búvárkodás: kipróbálás egy nap alatt'),
             ('/hu/padi-advanced-hurgada.html', 'PADI Advanced: a vizsga után'),
             ('/hu/buvarozas-padi-hurgada.html', 'Búvárkodás Hurgadában: a három forma')])

tourenseite('/hu/padi-advanced-hurgada.html',
            'PADI Advanced Open Water Hurgadában: öt merülés két nap alatt',
            'PADI Advanced Open Water Hurgadában: két nap, öt merülés az árban, 280 €-tól személyenként.',
            'PADI Advanced Open Water Hurgadában',
            'Az Open Water utáni szint: két nap, öt merülés, és egy szakterület, amelyet te választasz. Navigáció és mélység a fő téma.',
            '''<div class="card"><h2>A program</h2>
<ul><li>Két nap a hajón, összesen öt merülés.</li>
<li>Két kötelező merülés: navigáció és mélység.</li>
<li>Három választható szakterület-merülés, az oktatóval egyeztetve.</li>
<li>A felszerelés és a bizonyítvány az árban van.</li></ul>
<p>A tanfolyam Open Water vizsgát feltételez. Ha még nincs meg, kezdd az Open Waterrel.</p></div>''',
            [('Kell előbb az Open Water?', 'Igen. Az Advanced a következő szint, Open Water vizsga kell hozzá.'),
             ('Hány merülés van?', 'Öt merülés két nap alatt, köztük a navigáció és a mélység.'),
             ('Választhatok szakterületet?', 'Igen, három merülést az oktatóval egyeztetve választasz, a körülményekhez igazodva.')],
            280, 140, 'PADI Advanced Open Water Hurgadában: öt merülés két nap alatt',
            [('/hu/padi-open-water-hurgada.html', 'PADI Open Water: a vizsga három nap alatt'),
             ('/hu/buvarozas-padi-hurgada.html', 'Búvárkodás Hurgadában: a három forma'),
             ('/hu/osszes-kirandulas.html', 'Összes kirándulás')])

tourenseite('/hu/buvarozas-marsa-alambol.html',
            'Búvárkodás Marsa Alamból: két merülés egy nap',
            'Búvárkodás Marsa Alamból: egy nap, két merülés, 80 €-tól személyenként. Felvétel a szállodától.',
            'Búvárkodás Marsa Alamból',
            'Két merülés egy nap alatt, a marsa alami szállodádból indulva. A déli zátonyok csendesebbek és kevésbé zsúfoltak, mint Hurgadánál.',
            '''<div class="card"><h2>A nap menete</h2>
<ul><li>Felvétel a szállodától Marsa Alamban, átszállás a kikötőbe.</li>
<li>Két merülés a nap folyamán, közöttük pihenő.</li>
<li>Visszaérkezés a szállodába kora este.</li>
<li>Fizetés a helyszínen, előleg nélkül.</li></ul>
<p>Írd meg a szállodát a kérésben: a menetidő attól függ, hol laksz, és a felvétel idejét erre az útra adjuk meg.</p></div>''',
            [('Kell búvárvizsga?', 'Két önálló merüléshez igen. Vizsga nélkül a bevezető búvárkodás a megfelelő forma.'),
             ('A felszerelés benne van?', 'Írd meg a kérésben: megmondjuk, mit adunk, és mit hozz magaddal.'),
             ('Mi van, ha Port Ghalibban vagy El Quseirben lakom?', 'Írj nekünk a szállodáddal, és megnézzük a felvételt onnan is.')],
            80, 40, 'Búvárkodás Marsa Alamból: két merülés egy nap',
            [('/hu/marsa-alam-kirandulasok.html', 'Kirándulások Marsa Alamból'),
             ('/hu/buvarozas-padi-hurgada.html', 'Búvárkodás és PADI Hurgadában'),
             ('/hu/osszes-kirandulas.html', 'Összes kirándulás')])

tourenseite('/hu/nil-cruise-harom-ej.html',
            'Nílusi hajóút három éjszaka: Asszuántól Luxorig',
            'Nílusi hajóút három éjszakával Asszuántól Luxorig, Hurgadából, 531 €-tól személyenként.',
            'Nílusi hajóút: három éjszaka, Asszuán – Luxor',
            'A folyó klasszikus iránya: Asszuánba utazunk, beszállunk, és a hajó lefelé halad Luxor felé, a program szerinti megállókkal.',
            '''<div class="card"><h2>A menet</h2>
<ul><li>Út Hurgadából Asszuánba, felvétel a szállodától.</li>
<li>Három éjszaka a hajón, kétágyas kabinban.</li>
<li>A program szerinti látnivalók a parton, idegenvezetővel.</li>
<li>A hajóút végén visszautazás Luxorból Hurgadába.</li></ul>
<p>A pontos ár a kabintól és az időponttól függ; a foglalással együtt erősítjük meg. A belépők külön szerepelnek.</p></div>''',
            [('Az étkezés benne van?', 'A hajó csomagjától függ, általában teljes ellátás. A részleteket a foglalással erősítjük meg.'),
             ('Összesen hány nap?', 'Négy nap, a Hurgadából való utazással együtt.'),
             ('Kell előre foglalni?', 'Igen, főleg novembertől márciusig: a kabinok hetekkel indulás előtt elfogynak.')],
            531, None, 'Nílusi hajóút: három éjszaka, Asszuán – Luxor',
            [('/hu/nil-cruise-negy-ej.html', 'Négy éjszakás hajóút, Luxor – Asszuán'),
             ('/hu/nil-cruise-hurgada.html', 'Nílusi hajóutak Hurgadából'),
             ('/hu/kultura-tortenelem-hurgada.html', 'Kultúra és történelem: Luxor, Kairó, Dendera')])

tourenseite('/hu/nil-cruise-negy-ej.html',
            'Nílusi hajóút négy éjszaka: Luxortól Asszuánig',
            'Nílusi hajóút négy éjszakával Luxortól Asszuánig, Hurgadából, 616 €-tól személyenként.',
            'Nílusi hajóút: négy éjszaka, Luxor – Asszuán',
            'Ugyanaz a folyó a másik irányban, egy éjszakával többel: több idő a parton, nyugodtabb tempó.',
            '''<div class="card"><h2>A menet</h2>
<ul><li>Út Hurgadából Luxorba, felvétel a szállodától.</li>
<li>Négy éjszaka a hajón, kétágyas kabinban.</li>
<li>A program szerinti látnivalók a parton, idegenvezetővel.</li>
<li>A hajóút végén visszautazás Asszuánból Hurgadába.</li></ul>
<p>A pontos ár a kabintól és az időponttól függ; a foglalással együtt erősítjük meg. A belépők külön szerepelnek.</p></div>''',
            [('Miért egy éjszakával több?', 'Hogy ugyanazokat a helyeket kapkodás nélkül lásd, egy délelőttel többel a parton.'),
             ('Összesen hány nap?', 'Öt nap, a Hurgadából való utazással együtt.'),
             ('Indulhatok Marsa Alamból is?', 'Igen, Marsa Alamból is vannak formák. Írj nekünk az időpontokkal.')],
            616, None, 'Nílusi hajóút: négy éjszaka, Luxor – Asszuán',
            [('/hu/nil-cruise-harom-ej.html', 'Három éjszakás hajóút, Asszuán – Luxor'),
             ('/hu/nil-cruise-hurgada.html', 'Nílusi hajóutak Hurgadából'),
             ('/hu/kultura-tortenelem-hurgada.html', 'Kultúra és történelem: Luxor, Kairó, Dendera')])
