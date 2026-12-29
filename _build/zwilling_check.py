#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Findet unuebersetzte Texte im JSON-LD fremdsprachiger Seiten.

Verfahren: jede fremdsprachige Seite wird mit ihrer deutschen Zwillingsseite
(hreflang="de") verglichen. Eine Zeichenkette, die dort woertlich genauso steht
und laenger als acht Zeichen ist, ist nicht uebersetzt. Das braucht keine
Wortliste und keine Sprachkenntnis - nur den deutschen Zwilling, der im Baum
steht. Eine Wortliste faengt nur, was in ihr steht; dieser Vergleich faengt,
was da ist.

Eigennamen (Orte, Hotels, Tempel) stehen in AUSNAHME. Die Liste ist kurz und
pflegbar; alles, was dort landet, ist ein Name und kein Satz.
"""
import glob, json, os, re, sys

AUSNAHME = {
    'Tünnes Reisen by Pyramiden Reisen EU', 'Pyramiden Reisen EU', 'Sheraton Street',
    'Red Sea Governorate', 'Hurghada', 'Marsa Alam', 'Makadi Bay', 'Sahl Hasheesh',
    'El Gouna', 'Soma Bay', 'Safaga', 'Luxor', 'Assuan', 'Karnak', 'Dendera', 'Abydos',
    'Edfu', 'Kom Ombo', 'Nubien', 'Orange Bay', 'Giftun', 'Mahmya', 'White Island',
    'Abu Dabbab', 'Sataya', 'Hamata', 'Medinet Habu', 'Ramesseum', 'Deir el-Medina',
    'Grand Egyptian Museum', 'Tal der Könige', 'Hatschepsut-Tempel', 'Karnak-Tempel',
    'PADI Open Water Diver', 'PADI Advanced Open Water Diver', 'Jeep 4x4',
    'Baron Palace Sahl Hasheesh', 'Cleopatra Luxury Resort Makadi Bay',
    'Hilton Marsa Alam Nubian Resort', 'Jaz Aquamarine Resort', 'Jaz Aquaviva', 'Kempinski Hotel Soma Bay', 'Mövenpick Resort & Spa El Gouna', 'Premier Le Rêve Hotel & Spa', 'Rixos Premium Magawish Suites & Villas', 'Sheraton Miramar Resort El Gouna', 'Steigenberger Aqua Magic', 'Steigenberger Coraya Beach', 'richter immobilien, Daniel Richter', 'Khan el-Khalili', 'Abu Tig Marina', 'Downtown El Gouna', 'Assuan-Staudamm', 'Al-Muizz-Straße', 'Tempel von Edfu',
}
FELDER = {'name', 'description', 'text', 'headline', 'alternateName', 'caption',
          'abstract', 'slogan', 'touristType', 'disambiguatingDescription'}


def jld(f):
    if not os.path.isfile(f):
        return None
    s = open(f, encoding='utf-8', errors='ignore').read()
    out = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            out.append(json.loads(m.group(1)))
        except ValueError:
            continue
    return out


def texte(o, acc):
    if isinstance(o, dict):
        for k, v in o.items():
            if k.startswith('@'):
                continue
            if isinstance(v, str):
                if k in FELDER and not v.startswith('http') and '.html' not in v:
                    acc.append((k, v))
            elif k == 'touristType' and isinstance(v, list):
                for x in v:
                    if isinstance(x, str):
                        acc.append((k, x))
            else:
                texte(v, acc)
    elif isinstance(o, list):
        for v in o:
            texte(v, acc)


def main():
    treffer = []
    selbst = []
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith(('_build/', 'images/', '_seo/', '_internal/')):
            continue
        s = open(f, encoding='utf-8', errors='ignore').read()
        m = re.search(r'<html[^>]*lang="([^"]+)"', s)
        lang = (m.group(1) if m else 'de').split('-')[0]
        if lang == 'de':
            continue
        alt = re.search(r'<link rel="alternate" hreflang="de" href="https://pyramidenreisen\.eu/([^"]*)"', s)
        if not alt:
            continue
        de = alt.group(1) or 'index.html'
        if de == f:
            selbst.append(f)
            continue
        debl, mybl = jld(de), jld(f)
        if not debl or not mybl:
            continue
        deacc = []
        for b in debl:
            texte(b, deacc)
        deset = {x for _, x in deacc if len(x) > 8}
        myacc = []
        for b in mybl:
            texte(b, myacc)
        for k, x in myacc:
            if x in deset and x not in AUSNAHME:
                treffer.append((f, k, x))
    for f, k, x in treffer:
        print('%-56s %-12s %s' % (f, k, x[:70]))
    if selbst:
        print('\nhreflang de zeigt auf die Seite selbst: %d' % len(selbst))
        for f in selbst:
            print('   ' + f)
    print('\nunuebersetzte Texte: %d auf %d Seiten' % (len(treffer), len({f for f, _, _ in treffer})))
    return 1 if treffer else 0


if __name__ == '__main__':
    sys.exit(main())
