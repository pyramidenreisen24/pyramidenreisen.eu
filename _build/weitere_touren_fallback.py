#!/usr/bin/env python3
"""Weitere-Touren-Block fuer Seiten ohne nutzbare Breadcrumb-Kategorie.

Nimmt den Hub, auf den die Seite selbst verlinkt (Breadcrumb oder Navigation),
und daraus dessen Tourseiten als Kandidaten. Drei Stueck, gleiche Sprache,
kein Selbstverweis, keine schon vorhandenen Links.
"""
import glob, re, json, collections

UEBERSCHRIFT = {'de': 'Weitere Touren', 'en': 'More tours', 'fr': 'Autres excursions',
                'nl': 'Meer tours', 'pl': 'Więcej wycieczek', 'hu': 'További túrák',
                'ro': 'Mai multe excursii', 'sv': 'Fler turer', 'ar': 'جولات أخرى'}
HUB_MUSTER = re.compile(r'(touren-|ausfluege|excursions|utflykter|excursii|ture-|kirandulas|wycieczk|uitstapjes|tours-)')

def sprache(p):
    t = p.split('/')[0]
    return t if t in ('en', 'fr', 'nl', 'pl', 'hu', 'ro', 'sv', 'ar', 'en-gb') else 'de'

def h1(p):
    try: s = open(p, encoding='utf-8', errors='ignore').read()
    except Exception: return None
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else None

def anker(titel):
    aus = []
    for t in titel:
        rest = t
        if ': ' in t: rest = t.split(': ', 1)[1].strip()
        elif ' – ' in t: rest = t.split(' – ', 1)[1].strip()
        aus.append(rest[:1].upper() + rest[1:] if rest else t)
    for _ in range(3):
        z = collections.Counter(aus)
        if all(v == 1 for v in z.values()): break
        aus = [(a if z[a] == 1 else t) for a, t in zip(aus, titel)]
    return aus

def main():
    seiten = [f for f in glob.glob('**/*.html', recursive=True) if not f.startswith(('_build/', 'images/'))]
    hub_ziele = {}
    for f in seiten:
        s = open(f, encoding='utf-8', errors='ignore').read()
        ziele = [h.lstrip('/') for h in re.findall(r'href="(/[^"#?]+\.html)"', s)]
        hub_ziele[f] = ziele
    gebaut = 0; links = 0
    for f in seiten:
        s = open(f, encoding='utf-8', errors='ignore').read()
        if '<form class="tr-form"' not in s or 'class="card weitere-touren"' in s: continue
        sp = sprache(f)
        # Hub: erst Breadcrumb, dann Navigation
        m = re.search(r'<nav class="breadcrumbs".*?</nav>', s, re.S)
        kandidaten_hubs = []
        if m:
            kandidaten_hubs += [h.lstrip('/') for h in re.findall(r'href="(/[^"#?]+\.html)"', m.group(0))]
        kandidaten_hubs += hub_ziele.get(f, [])
        pool = []
        for hub in kandidaten_hubs:
            if hub == f or sprache(hub) != sp: continue
            if not HUB_MUSTER.search(hub): continue
            ziele = [z for z in hub_ziele.get(hub, []) if sprache(z) == sp and z != f and z.endswith('.html')]
            if len(ziele) >= 3: pool = ziele; break
        if not pool: continue
        vorhanden = set(re.findall(r'href="/([^"#?]+)"', s))
        pool = [z for z in pool if z not in vorhanden]
        if len(pool) < 3: continue
        auswahl = pool[:3]
        titel = [h1(z) or z for z in auswahl]
        for a, t in zip(auswahl, anker(titel)):
            pass
        zeilen = '\n'.join('<li><a href="/%s">%s</a></li>' % (z, a) for z, a in zip(auswahl, anker(titel)))
        block = '\n<div class="card weitere-touren">\n<h2>%s</h2>\n<ul class="clean">\n%s\n</ul>\n</div>\n' % (UEBERSCHRIFT[sp], zeilen)
        if '</main>' not in s: continue
        s = s.replace('</main>', block + '</main>', 1)
        open(f, 'w', encoding='utf-8').write(s)
        gebaut += 1; links += len(auswahl)
    print('Seiten mit Fallback-Block:', gebaut, '| neue Links:', links)

if __name__ == '__main__':
    main()
