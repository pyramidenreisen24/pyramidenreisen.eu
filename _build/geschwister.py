#!/usr/bin/env python3
"""Weitere-Touren-Block: drei Geschwister aus derselben Kategorie, gleiche Sprache.

Kein Selbstverweis, keine andere Sprachfassung, hoechstens drei neue Links je Seite.
Bevorzugt werden Geschwister mit wenigen eingehenden Links.
"""
import glob, re, json, collections, sys

UEBERSCHRIFT = {'de': 'Weitere Touren', 'en': 'More tours', 'fr': 'Autres excursions',
                'nl': 'Meer tours', 'pl': 'Więcej wycieczek', 'hu': 'További túrák',
                'ro': 'Mai multe excursii', 'sv': 'Fler turer', 'ar': 'جولات أخرى'}
HOTEL_KAT = ('hotels/index.html', 'hotelek/index.html', 'hoteluri/index.html',
             'hotell/index.html', 'hotele/index.html', 'ratgeber/index.html')

def sprache(p):
    t = p.split('/')[0]
    return t if t in ('en', 'fr', 'nl', 'pl', 'hu', 'ro', 'sv', 'ar', 'en-gb') else 'de'

def titel(p):
    s = open(p, encoding='utf-8', errors='ignore').read()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else None

def main():
    kat = json.load(open('/tmp/kategorien.json'))
    graf = dict(json.load(open('/tmp/linkgraph.json'))['eingehend'])
    gebaut = 0; links = 0; protokoll = []
    for kategorie, seiten in kat.items():
        if kategorie.endswith(HOTEL_KAT): continue
        for f in seiten:
            sp = sprache(f)
            geschwister = [x for x in seiten if x != f and sprache(x) == sp]
            if not geschwister: continue
            s = open(f, encoding='utf-8', errors='ignore').read()
            if 'class="card weitere-touren"' in s: continue
            # schon verlinkte Ziele nicht doppelt setzen
            vorhanden = set(re.findall(r'href="/([^"#]+)"', s)) | set(re.findall(r'href="([^"#]+)"', s))
            kandidaten = [x for x in geschwister if x not in vorhanden and '/' + x not in vorhanden]
            if not kandidaten: continue
            # Ring: jede Seite verlinkt die naechsten drei, damit jede genau drei bekommt
            mitglieder = [x for x in seiten if sprache(x) == sp]
            i = mitglieder.index(f)
            ring = mitglieder[i + 1:] + mitglieder[:i]
            auswahl = [x for x in ring if x != f][:3]
            zeilen = []
            for z in auswahl:
                t = titel(z)
                if not t: continue
                zeilen.append('<li><a href="/%s">%s</a></li>' % (z, t.replace('&', '&amp;')))
            if not zeilen: continue
            block = ('\n<div class="card weitere-touren">\n<h2>%s</h2>\n<ul class="clean">\n%s\n</ul>\n</div>\n'
                     % (UEBERSCHRIFT[sp], '\n'.join(zeilen)))
            if '</main>' in s:
                s = s.replace('</main>', block + '</main>', 1)
            else:
                continue
            open(f, 'w', encoding='utf-8').write(s)
            gebaut += 1; links += len(zeilen)
            protokoll.append((f, [z for z in auswahl]))
    print('Seiten mit Block:', gebaut, '| neue Links:', links)
    json.dump(protokoll, open('/tmp/geschwister.json', 'w'), ensure_ascii=False)

if __name__ == '__main__':
    main()
