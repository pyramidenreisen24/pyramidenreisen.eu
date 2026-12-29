#!/usr/bin/env python3
"""Fuenf ungarische Themenseiten."""
import re, json, os

de_hu = json.load(open('/tmp/de_hu.json', encoding='utf-8'))
preise = json.load(open('_build/preise.json', encoding='utf-8'))['touren']
donor = open('hu/hurgadai-kirandulas-valasztas.html', encoding='utf-8').read()
kairo = open('hu/kair-marsa-alambol.html', encoding='utf-8').read()
kstart = kairo.find('<div class="card booking-request"')
kform = kairo.find('</form>', kstart)
kend = kairo.find('<div class="card"', kform)
KAJRO_BLOCK = kairo[kstart:kend]
WA = ('<div class="card"><h2>Kérdésed van?</h2><p>Írj WhatsAppon. Magyarul válaszolunk.</p>'
      '<p>WhatsApp: +20 128 175 8065<br>0–24 (egyiptomi idő).</p></div>')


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
    pre = pre.replace('</head>', f'<link rel="alternate" hreflang="hu" href="https://pyramidenreisen.eu{pfad}">\n</head>')
    return pre, suf


def liste(paare):
    out = ['<ul class="clean">']
    for de_slug, hu_datei in paare:
        s = open(hu_datei, encoding='utf-8').read()
        h = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        titel = re.sub(r'<[^>]+>', '', h.group(1)).strip() if h else hu_datei
        p = preise.get(de_slug)
        ptxt = f' – {int(p["preis"])} €-tól személyenként' if p else ''
        out.append(f'<li><a href="/{hu_datei}">{titel}</a>{ptxt}</li>')
    out.append('</ul>')
    return ''.join(out)


def hub(pfad, titel, desc, h1, lead, inhalt, siehe):
    pre, suf = kopf(titel, desc, pfad)
    out = ['<main class="container">']
    out.append(f'<nav class="breadcrumb" aria-label="Morzsamenü"><a href="/hu/">Főoldal</a> › <span>{h1}</span></nav>')
    out.append(f'<h1>{h1}</h1>')
    out.append(f'<p style="font-size:1.05rem;margin:0 0 10px">{lead}</p>')
    out.append(inhalt)
    out.append(WA)
    out.append('<div class="card"><h2>Ezt is nézd meg</h2><ul class="clean">' +
               ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in siehe) + '</ul></div>')
    out.append('</main>')
    open(pfad.lstrip('/'), 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
    print('geschrieben:', pfad)


KULTUR = [('luxor-ausflug-tal-der-koenige-karnak', 'hu/luxor-kirandulas-hurgada.html'),
          ('pyramidenausflug', 'hu/piramis-kirandulas.html'),
          ('kairo-zwei-tage', 'hu/kair-ket-nap.html'),
          ('dendera-tempel-hurghada', 'hu/dendera-templom-hurgada.html'),
          ('kloester-antonius-paulus-hurghada', 'hu/kolostorok-antonius-paulus-hurgada.html'),
          ('hurghada-grand-aquarium', 'hu/hurghada-grand-aquarium.html'),
          ('mini-egypt-park-hurghada', 'hu/mini-egypt-park-hurgada.html'),
          ('el-gouna-stadtfuehrung', 'hu/el-gouna-varosnezes.html'),
          ('nagy-egyiptomi-muzeum', 'hu/nagy-egyiptomi-muzeum.html')]

hub('/hu/kultura-tortenelem-hurgada.html',
    'Kultúra és történelem Hurgadában: Luxor, Kairó, Dendera',
    'A hurgadai kulturális kirándulások: Luxor, Kairó, Dendera és a kolostorok, árakkal és azzal, mennyi időt kér minden nap.',
    'Kultúra és történelem: Luxor, Kairó, Dendera',
    'Az ókori Egyiptom helyszínei nincsenek mind Hurgada mellett. Luxor négy óra autóval, Kairó repülővel vagy autóval érhető el, Dendera és a kolostorok közelebb vannak. Ez az oldal megmutatja, mi lehetséges Hurgadából, és mennyi időt kér.',
    '<div class="card"><h2>A kulturális kirándulások egy pillantásra</h2>' + liste(KULTUR) +
    '<p style="font-size:.92rem;color:#4a627b">Az ár személyenként értendő, a részletek és a benne foglaltak az egyes oldalakon szerepelnek. A helyszíni belépőket külön tüntetjük fel.</p></div>'
    '<div class="card"><h2>Egy nap vagy kettő: mi a különbség</h2>'
    '<p>Luxor és Kairó egy hosszú nap alatt is megjárható, korai indulással és esti visszatéréssel. Két nap alatt nyugodtabb a program: a helyszínen alszol, és akkor látsz, amikor kevesebben vannak.</p>'
    '<ul><li><strong>Luxor egy nap:</strong> Karnak és a Királyok völgye, az oda- és visszautazással egy napban.</li>'
    '<li><strong>Luxor két nap:</strong> ezen felül a nyugati part és Hatsepszut temploma, egy éjszakával Luxorban.</li>'
    '<li><strong>Kairó egy nap:</strong> a gízai piramisok és a Nagy Egyiptomi Múzeum, repülővel vagy autóval.</li>'
    '<li><strong>Dendera és a kolostorok:</strong> rövidebb, egy napos utak, éjszaka nélkül.</li></ul></div>'
    '<div class="card"><h2>Jó tudni</h2><ul>'
    '<li>Az ár személyenként értendő. A benne foglaltak minden oldalon tételesen szerepelnek.</li>'
    '<li>Hurgadán, Makadi Bayben, Sahl Hasheeshen, Soma Bayben és El Gounában felvétel a szállodától. Írd meg a szállodát a kérésben.</li>'
    '<li>Fizetés a helyszínen, előleg nélkül.</li>'
    '<li>Az idegenvezetés nyelvét a foglaláskor erősítjük meg.</li>'
    '<li>Egyes helyszínek belépőjét a helyszínen, egyiptomi fontban kell fizetni. Erről minden oldal ír.</li></ul></div>'
    '<div class="card"><h2>Gyakori kérdések</h2>'
    '<details><summary>Megjárható Luxor és Kairó egy úton?</summary><p>Igen, két nap alatt, belföldi repülővel. A „Kairó két nap” oldal leírja a programot.</p></details>'
    '<details><summary>Kell előre foglalni?</summary><p>Luxorhoz és Kairóhoz igen: a belföldi járatokat és az idegenvezetőt előre kell lekötni. Írj nekünk az időpontokkal, megmondjuk, mi lehetséges.</p></details>'
    '<details><summary>A gyerekek teljes árat fizetnek?</summary><p>4 év alatt ingyenes, 5 évtől fél ár. A pontos szabály az egyes kirándulások oldalán szerepel.</p></details></div>',
    [('/hu/osszes-kirandulas.html', 'Összes kirándulás Hurgadából'),
     ('/hu/hurgadai-kirandulas-valasztas.html', 'Melyik kirándulást válasszam?'),
     ('/hu/hotelek/index.html', 'Hotelek a Vörös-tengernél')])

hub('/hu/buvarozas-padi-hurgada.html',
    'Búvárkodás Hurgadában: bevezető, Open Water, Advanced',
    'A három hurgadai búvárforma árakkal: bevezető búvárkodás 45 €, PADI Open Water 300 €, Advanced 280 €.',
    'Búvárkodás Hurgadában',
    'Három forma, három cél: kipróbálni egy nap alatt, megszerezni a vizsgát, vagy továbblépni utána. Mindegyik a hajóról indul, a hurgadai zátonyoknál.',
    '<div class="card"><h2>A három forma egy pillantásra</h2>'
    '<h3><a href="/hu/bevezeto-buvarozas-hurgada.html">Bevezető búvárkodás: 45 € személyenként</a></h3>'
    '<p>Körülbelül 8 óra, a felszerelés és az ebéd az árban. Oktatóval merülsz, vizsga és előzetes tapasztalat nélkül. Ez a forma mutatja meg, hogy tetszik-e a búvárkodás.</p>'
    '<h3><a href="/hu/padi-open-water-hurgada.html">PADI Open Water Diver: 300 € személyenként</a></h3>'
    '<p>A vizsga három nap alatt. A felszerelés és a bizonyítvány az árban. Utána társ mellett merülhetsz, a világ bármelyik tengerén, 18 méterig.</p>'
    '<h3><a href="/hu/padi-advanced-hurgada.html">PADI Advanced Open Water: 280 € személyenként</a></h3>'
    '<p>Két nap és öt merülés azoknak, akiknek már megvan az Open Water. Navigáció, mélység és egy általad választott szakterület.</p>'
    '<p style="font-size:.92rem;color:#4a627b">Az ár személyenként értendő, a benne foglaltak formánként szerepelnek.</p></div>'
    '<div class="card"><h2>Ami mindháromban közös</h2><ul>'
    '<li>Felvétel a szállodától Hurgadán, El Gounában, Makadi Bayben, Sahl Hasheeshen, Soma Bayben és Safagában, visszaszállítással.</li>'
    '<li>A búvárfelszerelést biztosítjuk.</li>'
    '<li>Fizetés a helyszínen, előleg nélkül. Ingyenes lemondás 48 órával előtte.</li>'
    '<li>4 év alatt ingyenes, 5 évtől fél ár. Családnak és csoportnak külön árat számolunk, írd meg a létszámot.</li>'
    '<li>Az oktatás nyelvét a foglaláskor erősítjük meg.</li></ul></div>'
    '<div class="card"><h2>Kell tudni úszni?</h2>'
    '<p>A bevezető búvárkodáshoz nyugodt úszástudás elég, az oktató végig melletted van. Az Open Waterhez 200 métert úszni és 10 percet felszínen lebegni kell felszerelés nélkül: ez a vizsga feltétele.</p>'
    '<p>Ha nem tudod, melyik forma neked való, írd meg: elmagyarázzuk, mit kér mindegyik, mielőtt foglalsz.</p></div>'
    '<div class="card"><h2>Gyakori kérdések</h2>'
    '<details><summary>Lehet vizsga nélkül merülni?</summary><p>Igen, a bevezető búvárkodással: oktató kíséretében, rövid eligazítás után a hajón.</p></details>'
    '<details><summary>Mennyi időt kell tervezni?</summary><p>Egy napot a bevezetőhöz, három napot az Open Waterhez, két napot az Advancedhez.</p></details>'
    '<details><summary>Mi van, ha az időjárás nem engedi a hajóutat?</summary><p>Szólunk, és vagy másik napra tesszük át, vagy visszatérítjük az árat. A döntés reggel, a helyszínen születik.</p></details>'
    '<details><summary>Lehet Marsa Alamból is búvárkodni?</summary><p>Igen, két merülés egy nap alatt, 80 €-tól személyenként. Lásd: <a href="/hu/buvarozas-marsa-alambol.html">búvárkodás Marsa Alamból</a>.</p></details></div>',
    [('/hu/osszes-kirandulas.html', 'Összes kirándulás Hurgadóból'),
     ('/hu/marsa-alam-kirandulasok.html', 'Kirándulások Marsa Alamból'),
     ('/hu/hurgadai-kirandulas-valasztas.html', 'Melyik kirándulást válasszam?')])

hub('/hu/nil-cruise-hurgada.html',
    'Nílusi hajóutak Hurgadából: árak és formák',
    'Nílusi hajóutak Hurgadóból: három éjszaka Asszuántól Luxorig 531 €-tól, négy éjszaka Luxortól Asszuánig 616 €-tól.',
    'Nílusi hajóutak Hurgadából',
    'Luxor és Asszuán között a Nílust hajóról nézi az ember: éjjel halad, nappal megáll. Hurgadából ez úttal kezdődik a folyóig, majd a hajóút, majd a visszaút.',
    '<div class="card"><h2>A két hajóút egy pillantásra</h2>'
    '<h3><a href="/hu/nil-cruise-harom-ej.html">Három éjszaka, Asszuántól Luxorig: 531 €-tól személyenként</a></h3>'
    '<p>A klasszikus irány: Asszuánba utazunk, beszállunk, és a hajó lefelé halad Luxor felé a program megállóival. Három éjszaka a fedélzeten, az étkezés a hajó csomagja szerint.</p>'
    '<h3><a href="/hu/nil-cruise-negy-ej.html">Négy éjszaka, Luxortól Asszuánig: 616 €-tól személyenként</a></h3>'
    '<p>Ugyanaz a folyó a másik irányban, egy éjszakával többel: több idő a parton, kapkodás nélkül.</p>'
    '<p style="font-size:.92rem;color:#4a627b">Az ár személyenként, kétágyas kabinban értendő. A pontos ár a kabintól és az időponttól függ; a foglalással együtt erősítjük meg.</p></div>'
    '<div class="card"><h2>Amit foglalás előtt tudni érdemes</h2><ul>'
    '<li>A Hurgada és a folyó közötti utat autóval tesszük meg, felvétellel a szállodától. Ez a program része, nem a hajóúté.</li>'
    '<li>A parton a program szerinti helyszíneket idegenvezetővel nézzük meg. A belépők külön szerepelnek.</li>'
    '<li>Fizetés a helyszínen, előleg nélkül. Ingyenes lemondás 48 órával előtte.</li>'
    '<li>A kabinokat előre kell lekötni: főszezonban hetekkel indulás előtt elfogynak.</li>'
    '<li>Az idegenvezetés nyelvét a foglaláskor erősítjük meg.</li></ul></div>'
    '<div class="card"><h2>Hajóút vagy szárazföldi körút?</h2>'
    '<p>Luxor és Asszuán hajó nélkül is bejárható, autóval és szállodával. A hajóút a folyó tempóját veszi fel: korán kelés a látnivalókhoz, délután hajózás. A szárazföldi körút hosszabb időt ad egy-egy helyszínen. Írd meg, melyik áll közelebb hozzád, és melyiket ajánljuk.</p></div>'
    '<div class="card"><h2>Gyakori kérdések</h2>'
    '<details><summary>Hány napot kell tervezni?</summary><p>Négy napot három éjszakához, öt napot négy éjszakához, a Hurgadából való utazással együtt.</p></details>'
    '<details><summary>Indulhatok Marsa Alamból?</summary><p>Igen. Marsa Alamból a formák 400 €-tól indulnak két napra, egy éjszakával, és 1 100 €-ig mennek öt napra, négy éjszakával. Írj nekünk az időpontokkal.</p></details>'
    '<details><summary>Az étkezés benne van?</summary><p>A hajó csomagjától függ, általában teljes ellátás. A részleteket a foglalással erősítjük meg.</p></details>'
    '<details><summary>Kell sokkal előre foglalni?</summary><p>Igen, főleg novembertől márciusig. A kabinok hetekkel indulás előtt elfogynak.</p></details></div>',
    [('/hu/kultura-tortenelem-hurgada.html', 'Kultúra és történelem: Luxor, Kairó, Dendera'),
     ('/hu/osszes-kirandulas.html', 'Összes kirándulás Hurgadóból'),
     ('/hu/hotelek/index.html', 'Hotelek a Vörös-tengernél')])

# Marsa Alam: Kairo-Tour mit Preis und Formular, Rest auf Anfrage
pre, suf = kopf('Kirándulások Marsa Alamból: mi indul innen',
                'Mely kirándulások indulnak Marsa Alamból, mennyi a menetidő, és hogyan foglalhatsz. A kairói út repülővel, árakkal.',
                '/hu/marsa-alam-kirandulasok.html')
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Morzsamenü"><a href="/hu/">Főoldal</a> › <span>Kirándulások Marsa Alamból</span></nav>')
out.append('<h1>Kirándulások Marsa Alamból</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Marsa Alam Hurgadától délre fekszik. Néhány kirándulás innen indul, másokhoz fel kell menni Hurgadáig. Az összes kirándulást a <a href="/hu/osszes-kirandulas.html">összes kirándulás</a> oldalon nézheted meg.</p>')
out.append('''<div class="card"><h2>Mi indul Marsa Alamból</h2>
<p>Abu Dabbab, a sekély öböl a tengerifű-mezőkkel, Marsa Alamtól délre van. Innen az út jóval rövidebb, mint Hurgadából, és az ár is alacsonyabb. Írd meg, melyik szállodában laksz, és az árat a foglalás előtt megmondjuk.</p>
<p>A Marsa Alamból induló kirándulások a helyszínen kezdődnek, nem a hurgadai átszállással. Foglaláskor megmondjuk, mely szállodáktól veszünk fel és mikor. Ami Hurgadából indul, az a kirándulások saját oldalán szerepel.</p>
</div>''')
out.append('''<div class="card"><h2>Menetidők: mennyi a transzfer</h2>
<p>Marsa Alam hosszú partvidék, a menetidő attól függ, hol van a szálloda. Az innen induló utakra:</p>
<ul>
<li>Abu Dabbab Marsa Alamtól délre van, az út jóval rövidebb, mint Hurgadából, ahol négy óra egy irányba.</li>
<li>Hamatához és a Sataya-zátonyhoz Marsa Alamtól körülbelül 111 kilométer, kicsit több mint egy óra. Port Ghalibból körülbelül 173 kilométer, El Quseirből körülbelül 245.</li>
<li>Luxor, Edfu és Asszuán felé az út az ország belseje felé megy. A kulturális utak ezért korán indulnak, és este érnek vissza.</li>
</ul>
<p>Írd meg a szállodát a kérésben, és megadjuk a felvétel idejét erre az útra.</p>
</div>''')
out.append('<div class="card"><h2>Kairó repülővel, egy nap</h2>'
           '<p>A gízai piramisok és a Nagy Egyiptomi Múzeum egy nap alatt, repülővel Marsa Alamból. A részletes program a kirándulás oldalán van: <a href="/hu/kair-marsa-alambol.html">Kairó Marsa Alamból</a>.</p></div>')
out.append(KAJRO_BLOCK.rstrip())
out.append('''<div class="card"><h2>A többi útvonal kérésre</h2>
<p>A Marsa Alamból induló további utak – a déli zátonyok, a sivatagi programok és a többnapos körutak – kérésre indulnak. Írd meg a szállodát, az időpontot és a létszámot, és megmondjuk, mi lehetséges, mennyi időt kér és mennyibe kerül.</p>
<p>Egy biztos: az árat a foglalás előtt megkapod, és a fizetés a helyszínen történik, előleg nélkül.</p></div>''')
out.append(WA)
out.append('<div class="card"><h2>Ezt is nézd meg</h2><ul class="clean">'
           '<li><a href="/hu/buvarozas-marsa-alambol.html">Búvárkodás Marsa Alamból – két merülés egy nap</a></li>'
           '<li><a href="/hu/hotelek/index.html">Hotelek a Vörös-tengernél, Marsa Alamban is</a></li>'
           '<li><a href="/hu/osszes-kirandulas.html">Összes kirándulás</a></li></ul></div>')
out.append('</main>')
open('hu/marsa-alam-kirandulasok.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print('geschrieben: hu/marsa-alam-kirandulasok.html')

# Fluege
hub('/hu/repulojarat-egyiptomba.html',
    'Repülőjáratok Hurgadába és Marsa Alamba',
    'Hogyan találsz repülőjáratot Hurgadába vagy Marsa Alamba, mi a különbség menetrend szerinti és charterjárat között, vízum és transzfer érkezéskor.',
    'Repülőjáratok Hurgadába és Marsa Alamba',
    'A Vörös-tengeri nyaralást tervezed, és hiányzik a repülőjárat? A Skyscanner keresőjében válaszd ki az induló és az érkező repülőteret. Ezen az oldalon szándékosan nem adunk meg árat: a repülőjegyárak óránként változnak, és bármelyik szám holnapra hibás lenne.',
    '<div class="card"><p><a class="cta-wa" style="background:#0077b6" href="https://www.skyscanner.hu/" target="_blank" rel="noopener noreferrer">Repülőjárat keresése a Skyscannernél ↗</a></p>'
    '<p style="font-size:.92rem;color:#4a627b">A keresés a skyscanner.hu oldalon nyílik meg, új lapon. Külső oldal, amelyet nem mi üzemeltetünk: az árak, az elérhetőség és a foglalás a Skyscanneré és a légitársaságoké. Onnan nem kapunk árat és foglalási adatot.</p></div>'
    '<div class="card"><h2>Menetrend szerinti vagy charterjárat</h2>'
    '<p>Mindkettő ugyanabban a keresésben szerepel. A különbség azt dönti el, mennyire vagy rugalmas, ha a terv változik.</p>'
    '<h3>Menetrend szerinti járat</h3>'
    '<ul><li>A légitársaság egész évben, fix menetrend szerint repül, akár tele van a gép, akár nem.</li>'
    '<li>A szerződés a légitársasággal van. Az átfoglalás és a lemondás a jegyed feltételei szerint megy.</li>'
    '<li>Sok városból átszállással, például Kairón, Isztambulon vagy Münchenen át.</li></ul>'
    '<h3>Charterjárat</h3>'
    '<ul><li>Egy utazási iroda az egész gépet bérelte a saját programjához. Ezért többnyire csak szezonban repül, és gyakran átszállás nélkül.</li>'
    '<li>A helyeket leginkább szállodával együtt, csomagban adják el, néha csak repülőjegyként is.</li>'
    '<li>A dátumok fixek, az ár gyakran alacsonyabb. Ha a járat kimarad, az iroda helyettesítő megoldást ad.</li></ul>'
    '<p>Hogy van-e közvetlen járat Hurgadába a te repülőteredről, a repülőtértől és a szezontól függ. Marsa Alamba összesen jóval kevesebb járat van, mint Hurgadába. A keresés mindkettőt mutatja, átszállással is.</p></div>'
    '<div class="card"><h2>Érkezés: vízum, transzfer, az első nap</h2><ul>'
    '<li>Útlevél: az belépéstől számítva legalább hat hónapig érvényes.</li>'
    '<li>Vízum: 30 USD a repülőtéren, vagy előre e-vízumként a visa2egypt.gov.eg oldalon. A részletek és a hatályos díjak a hivatalos oldalon vannak.</li>'
    '<li>Transzfer: a hurgadai repülőtértől a szállodáig körülbelül 20–45 perc, a fekvéstől függően. Ha nálunk foglalsz kirándulást, a szállodától veszünk fel; a repülőtéri transzfert a szállodáddal vagy az utazási irodáddal intézed.</li></ul></div>'
    '<div class="card"><h2>Ki foglalja a repülőjáratot</h2>'
    '<p>Hurgadai utazásszervező vagyunk, kirándulásokat, hajóutakat és tengerparti napokat szervezünk. Repülőjegyet nem árulunk, és repülőjáratról számlát nem állítunk ki.</p>'
    '<p>A foglalás közvetlenül a Skyscannernél, a légitársaságnál vagy egy utazási irodában történik. A repülőjárat szerződése téged és a szolgáltatót köti, nem minket.</p></div>'
    '<div class="card"><h2>Fizetés a repülőjáratnál és a programnál</h2>'
    '<p>A repülőjegyet előre kell kifizetni. A program többi részét a helyszínen fizeted, előleg nélkül.</p></div>'
    '<div class="card"><h2>Gyakori kérdések</h2>'
    '<details><summary>Miért nincs ár az oldalon?</summary><p>Mert a repülőjegyárak folyamatosan változnak. Egy itteni szám hamar elavulna és félrevezetne. A pillanatnyi árat a Skyscanner keresése mutatja.</p></details>'
    '<details><summary>Foglaltok helyettem repülőjáratot?</summary><p>Nem. Repülőjáratot nem foglalunk és jegyet nem árulunk. Jegyfoglalási kérdésben a Skyscanner vagy az utazási iroda segít.</p></details>'
    '<details><summary>Foglalható együtt a járat és a kirándulás?</summary><p>A kirándulásokat nálunk foglalod, a járatot külön. Írd meg az utazás dátumaid, és úgy tesszük a kirándulásokat, hogy illeszkedjenek az érkezéshez és az induláshoz.</p></details>'
    '<details><summary>Mikor foglaljam a járatot?</summary><p>A főszezonra, azaz karácsonyra, húsvétra és a nyári szünetre érdemes korán nézni. Senki nem tudja megígérni, hogy később drágább vagy olcsóbb lesz.</p></details></div>',
    [('/hu/osszes-kirandulas.html', 'Összes kirándulás Hurgadóból és Marsa Alamból'),
     ('/hu/hurgadai-kirandulas-valasztas.html', 'Melyik kirándulást válasszam?'),
     ('/hu/hotelek/index.html', 'Hotelek a Vörös-tengernél')])
