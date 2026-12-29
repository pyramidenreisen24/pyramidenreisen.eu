#!/usr/bin/env python3
"""BreadcrumbList im JSON-LD auf die sichtbare Breadcrumb der Seite ziehen.
Der JSON nennt, was auf der Seite steht: Namen und Ziele kommen aus der Navigation,
das letzte Element ohne Link zeigt auf die Seite selbst."""
import glob, html, json, re, sys

BASE = 'https://pyramidenreisen.eu'
SKIP = ('_build/', 'images/', '_internal/')
HALT = ('hu/', 'nl/', 'pl/')          # baut der Sprachseiten-Agent, nur mit --mit-sprachseiten

def seite_url(f):
    return BASE + '/' + (f[:-10] if f.endswith('index.html') else f)

def sichtbare_krumen(s):
    m = re.search(r'<nav[^>]*class="[^"]*breadcrumb[^"]*"[^>]*>(.*?)</nav>', s, flags=re.S | re.I)
    if not m: return None
    inhalt = html.unescape(m.group(1))          # &rsaquo; ist auf einigen Seiten der Trenner
    if re.search(r'<ol', inhalt, flags=re.I):
        teile = re.findall(r'<li[^>]*>(.*?)</li>', inhalt, flags=re.S | re.I)
    else:
        teile = re.split(r'[›»]', inhalt)
    out = []
    for t in teile:
        href = re.search(r'<a[^>]*href="([^"]+)"', t, flags=re.I)
        txt = re.sub(r'<[^>]+>', ' ', t)
        txt = re.sub(r'\s+', ' ', html.unescape(txt)).strip()
        if not txt: continue
        out.append((txt, href.group(1) if href else None))
    return out or None

def absolut(h, f):
    if not h: return seite_url(f)
    if h.startswith('http'): return h
    if h.startswith('//'): return 'https:' + h
    if not h.startswith('/'): h = '/' + h
    return BASE + h

def fixe(f, trocken=False):
    s = open(f, encoding='utf-8').read()
    if 'BreadcrumbList' not in s: return None
    vis = sichtbare_krumen(s)
    if not vis: return 'keine sichtbare'
    url = seite_url(f)
    neu_liste = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absolut(h, f)}
                 for i, (n, h) in enumerate(vis)]
    geaendert = False
    for m in reversed(list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, flags=re.S))):
        try: o = json.loads(m.group(2))
        except Exception: continue
        g = False
        for k in (o.get('@graph') or [o]):
            if isinstance(k, dict) and k.get('@type') == 'BreadcrumbList':
                if k.get('itemListElement') != neu_liste:
                    k['itemListElement'] = neu_liste; g = True
        if g:
            geaendert = True
            s = s[:m.start(2)] + json.dumps(o, ensure_ascii=False) + s[m.end(2):]
    if geaendert and not trocken:
        open(f, 'w', encoding='utf-8').write(s)
    return 'geaendert' if geaendert else 'gleich'

if __name__ == '__main__':
    trocken = '--dry' in sys.argv
    mit = '--mit-sprachseiten' in sys.argv
    from collections import Counter
    z = Counter()
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith(SKIP) or (f.startswith(HALT) and not mit): continue
        r = fixe(f, trocken)
        if r:
            z[r] += 1
            if r == 'geaendert': print(f)
    print(('trocken: ' if trocken else '') + str(dict(z)))
