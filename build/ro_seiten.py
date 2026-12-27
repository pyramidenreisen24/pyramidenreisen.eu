#!/usr/bin/env python3
"""Zwei fehlende rumänische Seiten: Tourenliste und Flüge."""
import re, json

donor = open('ro/ce-excursie-hurghada.html', encoding='utf-8').read()
touren = json.load(open('/tmp/ro_touren.json', encoding='utf-8'))
GRUPPEN = [('inseln', 'Insule și excursii cu barca'), ('kultur', 'Cairo, Luxor și cultură'),
           ('wueste', 'Deșert, quad și cai'), ('tauchen', 'Scufundări și snorkeling'),
           ('privat', 'Excursii private'), ('pakete', 'Pachete cu mai multe excursii')]

def kopf(title, desc, url, extra=''):
    pre = donor[:donor.find('<main')]
    def s1(p, r, t): return re.sub(p, r, t, count=1, flags=re.S)
    pre = s1(r'<title>.*?</title>', f'<title>{title}</title>', pre)
    pre = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
    pre = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', pre)
    pre = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', pre)
    pre = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
    pre = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', pre)
    pre = pre.replace('</head>', '<style>.container > .card:not(.hero), .wrap > .card:not(.hero){background:#fff;'
                              'box-shadow:0 3px 10px rgba(0,0,0,0.08);border-radius:12px;border-top:0;padding:20px;margin-top:18px}</style>\n</head>')
    return pre, donor[donor.find('</main>') + len('</main>'):]

# --- Seite 1: Liste aller Touren
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Firimituri"><a href="/ro/">Acasă</a> › <span>Toate excursiile</span></nav>')
out.append('<h1>Toate excursiile din Hurghada și Marsa Alam</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Lista completă, pe grupe. Prețul este cel de pe pagina fiecărei excursii, de persoană. '
           'Dacă nu știți ce să alegeți, <a href="/ro/ce-excursie-hurghada.html">ghidul de alegere</a> vă duce pas cu pas prin cele șase grupe.</p>')
for key, titel in GRUPPEN:
    ds = sorted([t for t in touren if t['gruppe'] == key], key=lambda x: int(x['preis']) if x['preis'].isdigit() else 9999)
    if not ds: continue
    out.append(f'<section class="card" id="{key}"><h2>{titel}</h2><p>{len(ds)} excursii.</p><ul class="clean">')
    for t in ds:
        p = f" – de la {t['preis']} €" if t['preis'] else ''
        out.append(f'<li><a href="{t["url"]}">{t["name"]}</a>{p}</li>')
    out.append('</ul></section>')
out.append('<section class="card"><h2>Ce nu este pe listă</h2><p>Excursiile care există doar în altă limbă nu apar aici. '
           'Dacă nu găsiți o excursie anume, întrebați-ne pe WhatsApp.</p></section>')
out.append('</main>')
pre, suf = kopf('Toate excursiile din Hurghada și Marsa Alam 2027',
                'Lista completă a excursiilor din Hurghada și Marsa Alam, pe grupe, cu prețul de pe pagina fiecăreia.',
                'https://pyramidenreisen.eu/ro/toate-excursiile.html')
open('ro/toate-excursiile.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)

# --- Seite 2: Flüge
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Firimituri"><a href="/ro/">Acasă</a> › <span>Zboruri spre Egipt</span></nav>')
out.append('<h1>Zboruri spre Hurghada și Marsa Alam</h1>')
out.append('''<div class="card">
<p>Vă planificați vacanța la Marea Roșie și încă nu aveți zborul? Alegeți aeroportul de plecare și pe cel de destinație în căutarea Skyscanner. Prețuri pe această pagină nu dăm, intenționat: prețurile zborurilor se schimbă din oră în oră și orice cifră ar fi mâine greșită.</p>
<p><a class="cta-wa" style="background:#0077b6" href="https://www.skyscanner.de/" target="_blank" rel="noopener noreferrer">Căutați zboruri pe Skyscanner ↗</a></p>
<p style="font-size:.92rem;color:#4a627b">Căutarea se deschide pe skyscanner.de, într-o filă nouă. Este o pagină externă, pe care nu o administrăm: prețurile, disponibilitatea și rezervarea sunt la Skyscanner și la companiile aeriene. De acolo nu primim prețuri și nici date de rezervare.</p>
</div>''')
out.append('''<div class="card">
<h2>Zbor de linie sau charter: diferența</h2>
<p>Amândouă se găsesc în aceeași căutare. Diferența decide însă cât de flexibil sunteți dacă planurile se schimbă.</p>
<h3>Zbor de linie</h3>
<ul><li>Compania zboară după un orar fix, tot anul, indiferent cât de plin este avionul.</li>
<li>Contractul este cu compania aeriană. Modificarea și anularea se fac după condițiile tarifului dumneavoastră.</li>
<li>Din multe aeroporturi cu escală, de exemplu prin Cairo, Istanbul sau München.</li></ul>
<h3>Zbor charter</h3>
<ul><li>Un tour operator închiriază întregul avion pentru programul lui. De aceea zboară de obicei doar în sezon și des fără escală.</li>
<li>Locurile se vând în principal în pachet cu hotelul, uneori și ca „doar zbor”.</li>
<li>Datele sunt fixe, dar prețul este adesea mai mic. Dacă zborul este anulat, tour operatorul se ocupă de o soluție.</li></ul>
<p>Dacă există un zbor fără escală spre Hurghada de la aeroportul dumneavoastră depinde de aeroport și de sezon. Spre Marsa Alam există în general mult mai puține legături decât spre Hurghada. Căutarea le arată pe amândouă, și legăturile cu escală.</p>
</div>''')
out.append('''<div class="card">
<h2>Sosirea: viză, transfer, prima zi</h2>
<ul>
<li>Pașaport: valabil la intrare încă cel puțin șase luni.</li>
<li>Viză: 30 USD la intrare, în aeroport, sau în avans ca e-visa pe visa2egypt.gov.eg. Detalii și taxele actuale le găsiți pe site-ul oficial.</li>
<li>Transfer: de la aeroportul Hurghada la hotel sunt aproximativ 20 până la 45 de minute, în funcție de poziție. Când rezervați o excursie la noi, vă preluăm de la hotel; transferul de la aeroport îl organizați prin hotelul dumneavoastră sau prin tour operator.</li>
</ul>
</div>''')
out.append('''<div class="card">
<h2>Cine rezervă zborul</h2>
<p>Suntem un tour operator în Hurghada și organizăm excursii, plimbări cu barca și zile la mare. Nu vindem bilete de avion și nu emitem facturi pentru zboruri.</p>
<p>Rezervarea o încheiați direct la Skyscanner, la compania aeriană sau la o agenție de turism. Contractul pentru zbor se încheie între dumneavoastră și furnizor, nu cu noi.</p>
<p>Dacă doriți consultanță personală: partenerul nostru HG-Reisen din Wertingen vinde zboruri individuale, vacanțe la pachet, hoteluri și croaziere. Telefon 08272 993846, e-mail hg-reisen@gmx.de.</p>
</div>''')
out.append('''<div class="card">
<h2>Întrebări frecvente</h2>
<details><summary>De ce nu sunt prețuri pe această pagină?</summary><p>Pentru că prețurile zborurilor se schimbă continuu. O cifră aici ar fi repede depășită și v-ar induce în eroare. Prețul actual îl arată căutarea pe Skyscanner.</p></details>
<details><summary>Rezervați dumneavoastră zborurile?</summary><p>Nu. Nu rezervăm zboruri și nu vindem bilete. Pentru întrebări despre rezervarea unui zbor vă ajută Skyscanner sau partenerul nostru HG-Reisen.</p></details>
<details><summary>Pot rezerva zborul și excursiile împreună?</summary><p>Excursiile le rezervați la noi, zborul separat. Scrieți-ne datele călătoriei și așezăm excursiile astfel încât să se potrivească cu sosirea și plecarea dumneavoastră.</p></details>
<details><summary>Când ar trebui să rezerv zborul?</summary><p>Pentru sezonul de vârf, adică Crăciun, Paște și vacanța de vară, merită să căutați din timp. O garanție că prețul va crește sau va scădea mai târziu nu există.</p></details>
</div>''')
out.append('''<div class="card"><h2>Întrebări despre sejur?</h2>
<p>Scrieți-ne pe WhatsApp. Răspundem în română și vă spunem care excursii se potrivesc cu orele zborului dumneavoastră.</p>
<p>WhatsApp: +20 128 175 8065<br>Non-stop (ora Egiptului).</p></div>''')
out.append('<div class="card"><h2>Se potrivește și</h2><ul class="clean">'
           '<li><a href="/ro/toate-excursiile.html">Toate excursiile din Hurghada și Marsa Alam</a></li>'
           '<li><a href="/ro/ce-excursie-hurghada.html">Ce excursie mi se potrivește?</a></li>'
           '<li><a href="/ro/hoteluri/index.html">Hotelurile de la Marea Roșie</a></li></ul></div>')
out.append('</main>')
pre, suf = kopf('Zboruri spre Hurghada și Marsa Alam: căutare și rezervare',
                'Cum găsiți un zbor spre Hurghada sau Marsa Alam, diferența dintre zbor de linie și charter, viza și transferul la sosire.',
                'https://pyramidenreisen.eu/ro/zboruri-egipt.html')
open('ro/zboruri-egipt.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print("RO-Seiten geschrieben")
