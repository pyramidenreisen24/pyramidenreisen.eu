#!/usr/bin/env python3
"""Ungarische Boots- und Inselseite."""
import re, json

de_hu = json.load(open('/tmp/de_hu.json', encoding='utf-8'))
preise = json.load(open('_build/preise.json', encoding='utf-8'))['touren']
donor = open('hu/hurgadai-kirandulas-valasztas.html', encoding='utf-8').read()
PFAD = '/hu/hajo-es-szigetek-hurgada.html'

INSELN = [('mahmya-insel-hurghada', 'hu/mahmya-sziget-hurgada.html'),
          ('hula-hula-island-hurghada', 'hu/hula-hula-sziget-hurgada.html'),
          ('orange-bay-hurghada', 'hu/orange-bay-hurgada.html'),
          ('paradise-island-hurghada', 'hu/paradise-island-hurgada.html'),
          ('magawish-island-hurghada', 'hu/magawish-sziget-hurgada.html'),
          ('white-island-hurghada', 'hu/feher-sziget-hurgada.html'),
          ('amwaj-island-hurghada', 'hu/amwaj-sziget-hurgada.html'),
          ('hula-hula-island-hurghada', 'hu/hula-hula-sziget-hurgada.html')]
DELFINE = [('delfin-tour', 'hu/delfintura-hurgada.html'),
           ('delfin-speedboot-hurghada', 'hu/delfin-speedboat-hurgada.html')]
BOOTE = [('katamaran-el-gouna', 'hu/katamaran-el-gouna.html'),
         ('glasbodenboot-hurghada', 'hu/uvegalju-hajo-hurgada.html'),
         ('fishing-hurghada', 'hu/horgaszat-hurgada.html')]


def liste(paare, gesehen=None):
    gesehen = gesehen or set()
    out = ['<ul class="clean">']
    for de_slug, datei in paare:
        if datei in gesehen:
            continue
        gesehen.add(datei)
        s = open(datei, encoding='utf-8').read()
        h = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        titel = re.sub(r'<[^>]+>', '', h.group(1)).strip() if h else datei
        p = preise.get(de_slug)
        ptxt = f' – {int(p["preis"])} €-tól {"hajónként" if p["einheit"] == "boot" else "személyenként"}' if p else ''
        out.append(f'<li><a href="/{datei}">{titel}</a>{ptxt}</li>')
    out.append('</ul>')
    return ''.join(out)


pre = donor[:donor.find('<main')]
suf = donor[donor.find('</main>') + len('</main>'):]
def s1(pat, rep, s):
    n = re.sub(pat, rep, s, count=1)
    assert n != s, pat
    return n
titel = 'Hajóutak és szigetek Hurgadában: árak és indulás'
desc = 'A hurgadai hajóutak és szigetkirándulások egy oldalon: Mahmya, Hula Hula, Orange Bay, Paradise, Magawish, White Island, delfintúrák, katamarán, üvegaljú hajó.'
pre = s1(r'<title>.*?</title>', f'<title>{titel}</title>', pre)
pre = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
pre = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://pyramidenreisen.eu{PFAD}">', pre)
pre = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{titel}">', pre)
pre = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
pre = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://pyramidenreisen.eu{PFAD}">', pre)

out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Morzsamenü"><a href="/hu/">Főoldal</a> › <span>Hajóutak és szigetek</span></nav>')
out.append('<h1>Hajóutak és szigetek Hurgadában</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Hurgadából a legtöbb nap a vízen telik: a szigetek homokpadja, a zátonyok és a delfinek mind hajóval érhetők el. '
           'Ez az oldal a tizenöt hajós programot gyűjti egy helyre, árral és azzal, mit tartalmaz.</p>')
out.append('<div class="card"><h2>Szitgekirándulások</h2>' + liste(INSELN) +
           '<p style="font-size:.92rem;color:#4a627b">Az ár személyenként értendő. A részletek, a benne foglaltak és a nap menete az egyes oldalakon szerepel.</p></div>')
out.append('<div class="card"><h2>Delfinek</h2>' + liste(DELFINE) +
           '<p>Mindkét túra a nyílt tengerre visz, ahol a delfinek a természetes közegükben élnek. Delfint látni nem lehet garantálni: a tenger nem színház.</p></div>')
out.append('<div class="card"><h2>Hajózás és horgászat</h2>' + liste(BOOTE) + '</div>')
out.append('''<div class="card"><h2>Amit minden hajóútnál tudni érdemes</h2>
<ul>
<li>Felvétel a szállodától Hurgadán, El Gounában, Makadi Bayben, Sahl Hasheeshen, Soma Bayben és Safagában.</li>
<li>Fizetés a helyszínen, előleg nélkül. Ingyenes lemondás 48 órával előtte.</li>
<li>4 év alatt ingyenes, 5 évtől fél ár. A hajónként bérelhető programoknál nincs gyerekár.</li>
<li>Napozásra, snorkelezésre és váltásra érdemes felkészülni: törölköző, naptej, ivóvíz.</li>
<li>Az idegenvezetés nyelvét a foglaláskor erősítjük meg.</li>
</ul></div>''')
out.append('''<div class="card"><h2>Melyik sziget melyik?</h2>
<p><strong>Mahmya</strong> a legnagyobb és a legdrágább: széles homokpad, büfé, egész napos program. <strong>Orange Bay</strong> a türkiz lagúna, rövid hajóúttal. <strong>Hula Hula</strong> és <strong>Paradise</strong> a középkategória, jó snorkelezéssel. <strong>Magawish</strong> és <strong>Amwaj</strong> közelebb van, rövidebb az út. A <strong>White Island</strong> nem sziget, hanem homokpad a nyílt tengeren: sekély víz, fehér homok, és a nap nagy részében víz veszi körül.</p>
<p>Ha nem tudod, melyik illik hozzád, írd meg, kivel utazol és mennyi időt szánnál rá, és javaslunk egyet.</p></div>''')
out.append('<div class="card"><h2>Kérdésed van?</h2><p>Írj WhatsAppon. Magyarul válaszolunk.</p>'
           '<p>WhatsApp: +20 128 175 8065<br>0–24 (egyiptomi idő).</p></div>')
out.append('<div class="card"><h2>Ezt is nézd meg</h2><ul class="clean">'
           '<li><a href="/hu/osszes-kirandulas.html">Összes kirándulás Hurgadóból</a></li>'
           '<li><a href="/hu/hurgadai-kirandulas-valasztas.html">Melyik kirándulást válasszam?</a></li>'
           '<li><a href="/hu/hotelek/index.html">Hotelek a Vörös-tengernél</a></li></ul></div>')
out.append('</main>')
open(PFAD.lstrip('/'), 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print('geschrieben:', PFAD)
