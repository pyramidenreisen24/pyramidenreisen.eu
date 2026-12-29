#!/usr/bin/env python3
"""Drei Nacharbeiten an den Breadcrumbs:
 1  Seiten, deren sichtbare Spur aus der deutschen Vorlage stammt, bekommen die Spur
    ihrer Sprachfassung (erster und zweiter Kruemel aus der Sprache, letzter auf die Seite).
 2  Seiten, deren letzter Kruemel nicht die Seite selbst ist, bekommen ihn dazu.
 3  Seiten mit sichtbarer Spur, aber ohne BreadcrumbList im JSON, bekommen den Knoten.
"""
import glob, json, re, sys, importlib.util

BASE = 'https://pyramidenreisen.eu'
SKIP = ('_build/', 'images/', '_internal/')

spec = importlib.util.spec_from_file_location('bc', '/home/sandbox/site2/_build/ld_breadcrumb.py')
bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)

# Spur je Sprachfassung: (Name, Ziel) fuer den Anfang, aus den Seiten derselben Sprache
SPUR = {
    'en': [('Home', '/en/'), ('Trips from Marsa Alam', '/en/marsa-alam-trips.html')],
    'ro': [('Acasă', '/ro/'), ('Marsa Alam', '/ro/excursii-din-marsa-alam.html')],
}

def h1(s):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, flags=re.S)
    if not m: return None
    t = re.sub(r'<[^>]+>', '', m.group(1))
    t = re.sub(r'\s+', ' ', t).strip()
    return re.split(r'\s+[–—]\s+', t)[0] if re.search(r'\s+[–—]\s+', t) else t

def nav_bauen(krumen, aria='Breadcrumb', klasse='breadcrumbs'):
    z = [f'<nav class="{klasse}" aria-label="{aria}">', '<ol>']
    for i, (name, ziel) in enumerate(krumen):
        if ziel is None or i == len(krumen) - 1:
            z.append(f'<li aria-current="page">{name}</li>')
        else:
            z.append(f'<li><a href="{ziel}">{name}</a></li>')
    z += ['</ol>', '</nav>']
    return '\n'.join(z)

def spur_setzen(f, krumen, trocken=False):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<nav[^>]*class="[^"]*breadcrumb[^"]*"[^>]*>.*?</nav>', s, flags=re.S | re.I)
    if not m: return False
    attrs = re.search(r'aria-label="([^"]*)"', m.group(0))
    klasse = re.search(r'class="([^"]*)"', m.group(0)).group(1)
    neu = nav_bauen(krumen, attrs.group(1) if attrs else 'Breadcrumb', klasse)
    if not trocken: open(f, 'w', encoding='utf-8').write(s[:m.start()] + neu + s[m.end():])
    return True

def json_ergaenzen(f, trocken=False):
    s = open(f, encoding='utf-8').read()
    if 'BreadcrumbList' in s: return False
    vis = bc.sichtbare_krumen(s)
    if not vis: return False
    knoten = {'@type': 'BreadcrumbList',
              'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': bc.absolut(h, f)}
                                  for i, (n, h) in enumerate(vis)]}
    bloecke = list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, flags=re.S))
    ziel = None
    for m in bloecke:
        try: o = json.loads(m.group(2))
        except Exception: continue
        if isinstance(o, dict) and isinstance(o.get('@graph'), list):
            o['@graph'].append(knoten)
            ziel = (m.start(2), m.end(2), json.dumps(o, ensure_ascii=False)); break
    if ziel is None:
        neu = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': [knoten]}, ensure_ascii=False) + '</script>'
        if bloecke:
            p = bloecke[-1].end(); s = s[:p] + '\n' + neu + s[p:]
        else:
            p = s.lower().find('</head>'); s = s[:p] + neu + '\n' + s[p:]
        if not trocken: open(f, 'w', encoding='utf-8').write(s)
        return True
    s = s[:ziel[0]] + ziel[2] + s[ziel[1]:]
    if not trocken: open(f, 'w', encoding='utf-8').write(s)
    return True

if __name__ == '__main__':
    trocken = '--dry' in sys.argv
    neu_spur = ['en/combined-desert-tour-marsa-alam.html', 'en/deep-sea-fishing-marsa-alam.html',
                'en/marsa-mubarak-marsa-shoona-marsa-alam.html', 'en/padi-open-water-marsa-alam.html',
                'en/three-islands-marsa-alam.html', 'en/try-diving-marsa-alam.html',
                'ro/marsa-mubarak-marsa-shoona-marsa-alam.html', 'ro/padi-open-water-marsa-alam.html',
                'ro/scufundare-de-initiere-marsa-alam.html']
    for f in neu_spur:
        s = open(f, encoding='utf-8').read()
        lang = f.split('/')[0]
        krumen = SPUR[lang] + [(h1(s) or '', None)]
        print(('trocken ' if trocken else '') + f, '->', [k[0] for k in krumen])
        spur_setzen(f, krumen, trocken)
    # 2  fr/le-caire: die Seite als letzter Kruemel
    f = 'fr/le-caire-en-deux-jours.html'
    s = open(f, encoding='utf-8').read()
    krumen = [('Accueil', '/fr/'), ('Toutes les excursions', '/fr/toutes-les-excursions.html'),
              ('Excursions pyramides', '/fr/excursions-pyramides.html'), (h1(s) or '', None)]
    print(('trocken ' if trocken else '') + f, '->', [k[0] for k in krumen])
    spur_setzen(f, krumen, trocken)
    # 3  JSON-Knoten ergaenzen
    n = 0
    for g in sorted(glob.glob('**/*.html', recursive=True)):
        if g.startswith(SKIP): continue
        if json_ergaenzen(g, trocken): n += 1
    print(('trocken: ' if trocken else '') + 'JSON-Knoten ergaenzt auf', n, 'Seiten')
