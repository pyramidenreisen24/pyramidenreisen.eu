#!/usr/bin/env python3
"""Ungarische Planungsseite /hu/hurgadai-kirandulas-valasztas.html"""
import re

donor = open('hu/orange-bay-hurgada.html', encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/hu/hurgadai-kirandulas-valasztas.html'
DE = 'https://pyramidenreisen.eu/hurghada-ausfluege.html'
EN = 'https://pyramidenreisen.eu/en/hurghada-excursions.html'
NL = 'https://pyramidenreisen.eu/nl/excursies-hurghada-keuze.html'
FR = 'https://pyramidenreisen.eu/fr/excursions-hurghada-choisir.html'
L = 'hu/osszes-kirandulas.html'

G = [
 ('szigetek', 'Szigetek és hajóutak',
  "A legtöbb út a part előtti szigetekre és homokpadokra visz. Többnyire csoportos utak ebéddel a fedélzeten, néhány privát hajóval. Ha csak fél napot szeretnél, válaszd az üvegaljú hajót vagy a kétórás utat a homokpadhoz.",
  [('Orange Bay', '25', 'hu/orange-bay-hurgada.html'), ('Hula Hula Island', '25', 'hu/hula-hula-sziget-hurgada.html'), ('Mahmya', '80', 'hu/mahmya-sziget-hurgada.html')]),
 ('kultura', 'Kairó, Luxor és kultúra',
  "Luxor oda-vissza körülbelül négy óra, Kairó valamivel több. Cserébe a nagy sírok és templomok várnak. Vannak egynapos utak és repülős változatok; két nap alatt mindkettőt össze lehet kötni.",
  [('Luxor kirándulás', '80', 'hu/luxor-kirandulas-hurgada.html'), ('Gízai piramisok', '95', 'hu/piramis-kirandulas.html'), ('Kairó két nap alatt', '155', 'hu/kair-ket-nap.html')]),
 ('sivatag', 'Sivatag, quad és lovaglás',
  "A város mögötti sivatagba indulsz quaddal, buggyval, jeepel vagy lóháton. A kétórás quad 25 €-tól indul fejenként, a hosszabb szafarik beduin faluval és vacsorával többe kerülnek. A gyerekek utasként ülnek fel, négy év alatt ingyenes.",
  [('Quad Makadi Bay', '25', 'hu/quad-makadi-bay-delelott.html'), ('Quad naplementekor', '25', 'hu/quad-makadi-naplemente.html')]),
 ('buvarkodas', 'Búvárkodás és snorkelezés',
  "Búvároknak próbabúvárkodás és PADI-tanfolyamok vannak, snorkelezőknek vezetett zátonyutak. Ha inkább szárazon maradnál, az üvegaljú hajóról vagy a tengeralattjáróról látod a zátonyt.",
  [('Delfintúra snorkelezéssel', '30', 'hu/delfintura-hurgada.html'), ('Üvegaljú hajó', '20', 'hu/uvegalju-hajo-hurgada.html')]),
 ('privát', 'Privát kirándulások',
  "Néhány út csak a tiéd: a privát motorcsónak, a privát Mahmya-út, a quad Makadi Bayben és az el-gounai városnézés. Ezeknél hajónként vagy járművenként fizetsz, nem fejenként.",
  [('Delfinek motorcsónakkal', '25', 'hu/delfin-speedboat-hurgada.html'), ('Giftun motorcsónakkal', '40', 'hu/giftun-speedboat-hurgada.html')]),
 ('csomagok', 'Csomagok több kirándulással',
  "Öt csomag több élményt köt egy foglalásba. Azoknak jó, akik egy hét alatt sokat akarnak látni anélkül, hogy minden nap külön foglalnának.",
  []),
]
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Morzsamenü"><a href="/hu/">Főoldal</a> › <span>Kirándulások Hurghadából</span></nav>')
out.append('<h1>Melyik kirándulás Hurghadából illik hozzám?</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Elvitel Hurghadában, El Gounában, Makadi Bayen, Sahl Hasheeshen, Soma Bayben és Safagában. Ez az oldal segít választani – a teljes lista árral és időtartammal <a href="/hu/osszes-kirandulas.html">az összes kirándulás</a> oldalán van.</p>')
out.append('''<div class="card">
<p>Hurghada a kiindulópont: innen indulunk a Vörös-tenger szigeteire, a város mögötti sivatagba, és a hosszú napos utakra Kairóba és Luxorba. A szállodádtól visznek el, nemcsak Hurghadában, hanem El Gounában, Makadi Bayen, Sahl Hasheeshen, Soma Bayben és Safagában is. Fizetni a helyszínen fizetsz, a kirándulás után.</p>
<p>Ez az oldal segít választani: milyen kirándulás illik hozzád, mennyibe kerül, mennyi ideig vagy úton és mit vigyél magaddal. A teljes lista árral és időtartammal a saját oldalán van; a hat csoport innen oda vezet, és hogy egy út mit tartalmaz, az a kirándulás oldalán áll.</p>
<p>A foglalás WhatsAppon megy: küldd el a dátumot, a létszámot és a szállodát, mi visszaigazoljuk az elvitel idejét és az árat. Előleget nem kérünk.</p>
</div>''')
out.append('<nav class="card" aria-label="Tartalom"><h2>Ezen az oldalon</h2><ul style="columns:2;margin:0;padding-left:18px;line-height:1.8">')
for k, t, x, l in G: out.append(f'<li><a href="#{k}">{t}</a></li>')
out.append('<li><a href="#elvitel">Elvitel a szállodából</a></li><li><a href="#valasztas">Segítség a választáshoz</a></li><li><a href="#tippek">Tippek</a></li><li><a href="#gyik">Gyakori kérdések</a></li></ul></nav>')
for k, t, x, links in G:
    out.append(f'<section class="card" id="{k}"><h2>{t}</h2><p>{x}</p>')
    if links:
        out.append('<p>Például: ' + ' · '.join(f'<a href="/{u}">{n} {p} €-tól</a>' for n, p, u in links) + '</p>')
    out.append(f'<p><a href="/{L}">Összes kirándulás Hurghadából és Marsa Alamból</a></p></section>')
out.append('''<section class="card" id="elvitel"><h2>Elvitel a szállodádból</h2>
<p>A szállodától viszünk el és oda is hozunk vissza. Az elvitel az árban van, transzferfelár nélkül, Hurghadán kívül is.</p>
<ul>
<li><strong>Hurghada:</strong> elvitel a szállodától, az árban.</li>
<li><strong>El Gouna:</strong> mintegy 25 km-re északra Hurghadától, körülbelül 35 perc a kikötőig, az elvitel az árban.</li>
<li><strong>Sahl Hasheesh:</strong> mintegy 30 km-re délre Hurghadától, körülbelül 40 perc a kikötőig, az elvitel az árban.</li>
<li><strong>Soma Bay:</strong> mintegy 20 km-re délre Hurghadától, körülbelül 30 perc a kikötőig, az elvitel az árban.</li>
<li><strong>Safaga:</strong> mintegy 45 km-re délre Hurghadától, körülbelül 50 perc a kikötőig, az elvitel az árban.</li>
<li><strong>El Quseir és Port Ghalib:</strong> több mint egy óra Hurghadától. Egyes utaknál az elvitel az árban van, másoknál felár – ezt a kirándulás oldala írja.</li>
</ul>
<p>A pontos elviteli idő a szállodádtól és az elvitelek sorrendjétől függ. Előző nap WhatsAppon kapod meg.</p></section>''')
out.append('''<section class="card" id="valasztas"><h2>Segítség a választáshoz</h2>
<h3>Mennyibe kerül egy kirándulás Hurghadából?</h3>
<p>A legolcsóbb utak 18 €-tól indulnak fejenként, például az el-gounai városnézés. A szigetekre induló hajóutak többnyire 25 € és 45 € között vannak fejenként, Abu Dabbab teknősökkel és dugonggal 85 €. Kairó és Luxor 80 € és 95 € között indul fejenként, a többnapos utak és a nílusi hajóutak többe kerülnek. Minden út árát a saját oldala és még egyszer az ajánlatkérő doboz mutatja.</p>
<h3>Privát vagy csoportos?</h3>
<p>A csoportos utak olcsóbbak, mert a költség megoszlik. Privát többek között a privát motorcsónak, a privát Mahmya-út, a quad Makadi Bayben és az el-gounai városnézés. A privát utaknál hajónként vagy járművenként fizetsz, nem fejenként.</p>
<h3>Luxor vagy Kairó – melyik éri meg jobban?</h3>
<p>Luxor közelebb van: oda-vissza körülbelül négy óra, a Királyok völgyével és Karnakkal a programban. Kairó messzebb van, a gízai piramisokkal és a Nagy Egyiptomi Múzeummal. Egy nappal és első egyiptomi utazással a legtöbb vendég Kairót választja; aki már járt itt, gyakrabban választja Luxort.</p>
<h3>Mi fér bele egy hét nyaralásba?</h3>
<p>Heti két-három út reális, ha közte strandnapokat is szeretnél. Egy keverék jól működik: egy hajóút egy szigetre, egy nap a sivatagban és egy kulturális nap. Két hosszú nap egymás után fárasztó, mert korán indulnak.</p>
<h3>Utak gyerekekkel</h3>
<p>A rövid, strandos hajóutak a legjobbak kisgyerekekkel, ahogy az üvegaljú hajó is, ahol senki nem lesz vizes. A quadutaknál a gyerekek utasként ülnek fel; négy év alatt ingyenes, öt évtől fél ár. A Kairóba és Luxorba vezető hosszú utakon a gyerekek sok órát töltenek a járműben.</p>
<h3>Magyar nyelvű segítség</h3>
<p>Hurghadában dolgozó csapat vagyunk, és magyarul válaszolunk. A helyszíni idegenvezető nyelvét a foglalásnál visszaigazoljuk, így előre tudod, mire számíthatsz.</p>
<h3>Előre foglalj vagy a helyszínen?</h3>
<p>Előleget nem kérünk, így rövid időn belül is foglalhatsz. A népszerű időpontoknál – naplemente, hétvége, ünnepnapok – érdemes egy-két nappal előbb kérdezni. Ingyenesen lemondható az elvitel előtt 48 óráig.</p></section>''')
out.append('''<section class="card" id="tippek"><h2>Tippek a kirándulásaidhoz</h2>
<ol>
<li>A hajóutat a nyaralás elejére tedd: ha fordul az idő, még marad hely egy másik dátumra.</li>
<li>Vigyél több vizet, mint gondolnád. A fedélzeten van ital, a sivatagban nem mindig.</li>
<li>A luxori és kairói templomokhoz: zárt cipő, nem fürdőruha. A talaj forró és egyenetlen.</li>
<li>Használj zátonybarát naptejet, vagy még jobb, ha snorkelezés előtt egyáltalán nem kensz: vegyél fel lycra pólót.</li>
<li>Vigyél készpénzt az extrákra: fotók, ital a szigeten, borravaló. A helyszínen fizetsz.</li>
<li>Egy nappal előbb kérdezz rá újra az elviteli időre, ha telefont váltottál.</li>
<li>Ha érzékeny vagy a mozgásra, a reggeli hajóút előtt vegyél be valamit hányinger ellen.</li>
</ol>
<h3>Csomaglista</h3>
<ul><li>Törölköző és fürdőruha</li><li>Magas faktorszámú naptej és kalap</li><li>Vizespalack</li><li>Készpénz euróban vagy egyiptomi fontban</li><li>Fényképező vagy telefon, hajón inkább vízálló tokban</li><li>Könnyű dzseki az esti visszaútra</li><li>Kulturális napokra: hosszú nadrág, zárt cipő</li></ul></section>''')
ZIT = [('&bdquo;Nagyon szép delfines és snorkelezős túránk volt! Figyelembe vették, amit szerettünk volna, mindenki nagyon kedves volt, és az étel is bőséges és finom. Bármikor újra foglalnánk!&ldquo;', 'Tini', 'Delfintúra snorkelezéssel', 'hu/delfintura-hurgada.html'),
       ('&bdquo;Gyönyörű út El Gounába. Az idegenvezető mindig kedves, figyelmes és segítőkész volt. Angolul. Nagyon jó kezekben éreztük magunkat. Ha szép utat szeretnél, ezt válaszd.&ldquo;', 'Sabine', 'El Gouna városnézés', 'hu/el-gouna-varosnezes.html'),
       ('&bdquo;Privát napok Kairóban és Luxorban, plusz hajóút snorkelezéssel az Orange Bayre. A sofőrjeink pontosak és nagyon kedvesek voltak, az utat érdekes beszélgetésekkel tették kellemessé.&ldquo;', 'Anja', 'Privát utak', 'hu/osszes-kirandulas.html'),
       ('&bdquo;Az idegenvezető a legkedvesebb ember a földön, és minden kívánságodat teljesíti. Az árak a legalacsonyabbak, és én már sokszor jártam Egyiptomban. A szolgáltatás még mindig kiváló.&ldquo;', 'Petra', 'Utak Hurghadából', 'hu/osszes-kirandulas.html')]
out.append('<section class="card"><h2>Amit a vendégek írtak</h2><div class="review-grid review-grid-2">')
for q, n, t, l in ZIT:
    out.append(f'<figure class="review-card"><blockquote><p>{q}</p></blockquote><figcaption class="review-name">{n}</figcaption><p class="review-trip">Út: <a href="/{l}">{t}</a></p></figure>')
out.append('</div></section>')
FAQ = [('Hogyan foglalok kirándulást Hurghadából?', 'Küldd el a dátumot, a létszámot és a szállodát WhatsAppon. Válaszolunk az elviteli idővel és az árral. Nincs előleg, a helyszínen fizetsz a kirándulás után.'),
 ('Elvisznek a szállodámból?', 'Igen. A szállodai elvitel a legtöbb útnál az árban van, El Gounában, Makadi Bayen, Sahl Hasheeshen, Soma Bayben és Safagában is. Ahol felár van, azt a kirándulás oldala írja.'),
 ('Hogyan fizetek?', 'Készpénzzel a helyszínen, euróban vagy egyiptomi fontban. Előre nem kérünk pénzt.'),
 ('Ingyen lemondhatom?', 'Az elvitel előtt több mint 48 órával ingyen. Utána a lemondási oldal lépései érvényesek.'),
 ('Mi történik rossz idő esetén?', 'Ha egy hajó szél vagy hullámok miatt nem tud kifutni, más napra tesszük át az utat. Ez neked nem kerül pénzbe.'),
 ('Melyik út jó gyerekekkel?', 'A rövid, strandos hajóutak, az üvegaljú hajó és a quad utasként jól működnek. A négy év alatti gyerekek általában ingyenesek, öt évtől fél árat fizetnek.'),
 ('Tudnom kell úszni?', 'Nem. A snorkelezéshez van mentőmellény, és a személyzet segít be a vízbe. Az üvegaljú hajón és a tengeralattjárón nem is mész vízbe.'),
 ('Mennyi ideig tartanak az utak?', 'A legrövidebbek körülbelül két órásak, a szigetekre induló hajóutak hat-nyolc órásak, Kairó és Luxor pedig egy egész napot vesz igénybe korai indulással. Az időtartam minden kirándulás oldalán áll.'),
 ('Az idegenvezetők beszélnek magyarul?', 'Mi magyarul adunk tanácsot. A helyszíni idegenvezető nyelvét a foglalásnál igazoljuk vissza.'),
 ('Van kedvezmény csoportoknak és családoknak?', 'Hat főtől csoportárat adunk. Írd meg a létszámot az ajánlatkérőben, és megmondjuk az árat.')]
out.append('<section class="card" id="gyik"><h2>Gyakori kérdések a hurghadai kirándulásokról</h2>')
for q, a in FAQ: out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
out.append('</section></main>')

title = 'Melyik kirándulás Hurghadából illik hozzám? Választási útmutató 2027'
desc = 'Melyik kirándulás illik hozzád Hurghadából? Elviteli területek, ár, privát vagy csoportos, Luxor vagy Kairó, tippek és gyakori kérdések, és az út a megfelelő kiránduláshoz.'
pre = donor[:donor.find('<main')]; suf = donor[donor.find('</main>') + len('</main>'):]
def s1(p, r, t): return re.sub(p, r, t, count=1, flags=re.S)
pre = s1(r'<title>.*?</title>', f'<title>{title}</title>', pre)
pre = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
pre = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', pre)
pre = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', pre)
pre = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
pre = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', pre)
pre = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', pre)
pre = pre.replace('</head>', f'<link rel="alternate" hreflang="de" href="{DE}">\n<link rel="alternate" hreflang="en" href="{EN}">\n<link rel="alternate" hreflang="nl" href="{NL}">\n<link rel="alternate" hreflang="fr" href="{FR}">\n<link rel="alternate" hreflang="hu" href="{URL}">\n<link rel="alternate" hreflang="x-default" href="{DE}">\n</head>')
pre = pre.replace('</head>', '<style>.container > .card:not(.hero), .wrap > .card:not(.hero){background:#fff;box-shadow:0 3px 10px rgba(0,0,0,0.08);border-radius:12px;border-top:0;padding:20px;margin-top:18px}</style>\n</head>')
pre = re.sub(r'<nav class="tr-langbar".*?</nav>\n?', '', pre, flags=re.S)
bar = ('<nav class="tr-langbar" aria-label="Nyelv"><div class="tr-langbar-in">'
       '<a href="/hurghada-ausfluege.html" hreflang="de" lang="de">DE</a>'
       '<a href="/en/hurghada-excursions.html" hreflang="en" lang="en">EN</a>'
       '<a href="/fr/excursions-hurghada-choisir.html" hreflang="fr" lang="fr">FR</a>'
       '<a href="/hu/hurgadai-kirandulas-valasztas.html" hreflang="hu" lang="hu" aria-current="true">HU</a>'
       '<a href="/nl/excursies-hurghada-keuze.html" hreflang="nl" lang="nl">NL</a>'
       '</div></nav>\n')
j = pre.find('</nav>')
pre = pre[:j + 6] + '\n' + bar + pre[j + 6:]
open('hu/hurgadai-kirandulas-valasztas.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print("HU geschrieben")
