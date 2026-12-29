#!/usr/bin/env python3
"""Prueft die ausgelieferte Seite, nicht das Repo.

Holt eine Liste von URLs mit curl und zeigt je Seite: og:site_name,
Marken-Zeile, Lizenznummer, ob "Pyramiden Reisen24" oder 4952 noch drin steht.
"""
import re, subprocess, sys, json

ZEILE = 'Tünnes Reisen by Pyramiden Reisen EU'
BASIS = 'https://pyramidenreisen.eu/'

def hole(pfad):
    r = subprocess.run(['curl', '-sS', '--max-time', '25', '-o', '-', BASIS + pfad.lstrip('/')],
                       capture_output=True, text=True)
    return r.stdout

def pruefe(pfad):
    h = hole(pfad)
    if not h:
        return {'seite': pfad, 'fehler': 'leer'}
    m = re.search(r'property="og:site_name"\s+content="([^"]*)"', h)
    d = {'seite': pfad, 'bytes': len(h),
         'og_site_name': m.group(1) if m else '(fehlt)',
         'marke_im_html': ZEILE in h,
         'lizenz_2466': '2466' in h,
         'lizenz_4952': '4952' in h,
         'reisen24': bool(re.search(r'Pyramiden Reisen ?24', h))}
    return d

def main():
    pfade = sys.argv[1:] or ['index.html']
    erg = [pruefe(p) for p in pfade]
    if '--json' in pfade:
        print(json.dumps(erg, ensure_ascii=False, indent=1)); return
    print('%-34s %-38s %-6s %-5s %-5s %-6s' % ('Seite', 'og:site_name', 'Marke', '2466', '4952', 'Reis24'))
    for e in erg:
        if 'fehler' in e:
            print('%-34s FEHLER %s' % (e['seite'], e['fehler'])); continue
        print('%-34s %-38s %-6s %-5s %-5s %-6s' % (
            e['seite'][:34], e['og_site_name'][:38],
            'ja' if e['marke_im_html'] else 'NEIN',
            'ja' if e['lizenz_2466'] else '-',
            'JA' if e['lizenz_4952'] else '-',
            'JA' if e['reisen24'] else '-'))

if __name__ == '__main__':
    main()
