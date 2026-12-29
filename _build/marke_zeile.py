#!/usr/bin/env python3
"""Eine Marken-Zeile im ganzen Baum.

name und og:site_name tragen "Tünnes Reisen by Pyramiden Reisen EU",
legalName bleibt "Pyramiden Reisen EU". og:title bleibt der Seitentitel.
"""
import glob, json, re, sys

ZEILE = 'Tünnes Reisen by Pyramiden Reisen EU'
RECHT = 'Pyramiden Reisen EU'
MARKEN_TYPEN = {'Organization', 'TravelAgency', 'LocalBusiness', 'WebSite'}

def typen(knoten):
    t = knoten.get('@type')
    if isinstance(t, str): return {t}
    if isinstance(t, list): return set(t)
    return set()

def setze(knoten, zaehler):
    if isinstance(knoten, dict):
        ts = typen(knoten)
        if ts & MARKEN_TYPEN and 'name' in knoten:
            if knoten['name'] != ZEILE:
                knoten['name'] = ZEILE; zaehler['name'] += 1
        if ts & (MARKEN_TYPEN - {'WebSite'}):
            if knoten.get('legalName') != RECHT:
                knoten['legalName'] = RECHT; zaehler['legal'] += 1
        for v in knoten.values(): setze(v, zaehler)
    elif isinstance(knoten, list):
        for v in knoten: setze(v, zaehler)

def main():
    z = {'name': 0, 'legal': 0, 'site': 0, 'site_neu': 0, 'seiten': 0}
    for f in glob.glob('**/*.html', recursive=True):
        if f.startswith(('_build/', 'images/')): continue
        s = open(f, encoding='utf-8').read(); orig = s
        def block(m):
            roh = m.group(1)
            try: d = json.loads(roh)
            except Exception: return m.group(0)
            setze(d, z)
            if '\n' in roh:
                neu = json.dumps(d, ensure_ascii=False, indent=1)
            else:
                neu = json.dumps(d, ensure_ascii=False)
            return '<script type="application/ld+json">' + neu + '</script>'
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', block, s, flags=re.S)
        # og:site_name
        if re.search(r'property="og:site_name"', s):
            s = re.sub(r'(property="og:site_name"\s+content=")[^"]*(")', lambda m: m.group(1)+ZEILE+m.group(2), s)
            z['site'] += 1
        else:
            meta = '<meta property="og:site_name" content="%s">' % ZEILE
            m = re.search(r'<meta property="og:type"[^>]*>', s)
            if m:
                s = s[:m.end()] + '\n' + meta + s[m.end():]; z['site_neu'] += 1
            else:
                m = re.search(r'<meta charset="[^"]*">', s)
                if m: s = s[:m.end()] + '\n' + meta + s[m.end():]; z['site_neu'] += 1
        if s != orig:
            open(f, 'w', encoding='utf-8').write(s); z['seiten'] += 1
    print(json.dumps(z, ensure_ascii=False))

if __name__ == '__main__':
    main()
