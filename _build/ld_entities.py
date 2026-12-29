#!/usr/bin/env python3
"""Loest HTML-Entities in JSON-LD-Werten auf (&amp; -> &). JSON-LD ist kein HTML."""
import glob, html, json, re, sys

SKIP = ('_build/', 'images/', '_internal/')
HALT = ('hu/', 'nl/', 'pl/')          # diese Ordner baut der Sprachseiten-Agent

def walk(o, treffer):
    if isinstance(o, dict):  return {k: walk(v, treffer) for k, v in o.items()}
    if isinstance(o, list):  return [walk(v, treffer) for v in o]
    if isinstance(o, str) and re.search(r'&(amp|quot|apos|lt|gt|nbsp|#\d+|#x[0-9a-fA-F]+|[a-zA-Z]+);', o):
        neu = html.unescape(o)
        if neu != o:
            treffer.append((o, neu)); return neu
    return o

def main(trocken=False, halt=True):
    seiten = werte = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith(SKIP): continue
        if halt and f.startswith(HALT): continue
        s = open(f, encoding='utf-8').read()
        if 'application/ld+json' not in s: continue
        treffer = []
        neu_s = s
        for m in reversed(list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, flags=re.S))):
            try: o = json.loads(m.group(2))
            except Exception: continue
            t = []
            o2 = walk(o, t)
            if t:
                treffer += t
                neu_s = neu_s[:m.start(2)] + json.dumps(o2, ensure_ascii=False) + neu_s[m.end(2):]
        if treffer:
            seiten += 1; werte += len(treffer)
            if not trocken: open(f, 'w', encoding='utf-8').write(neu_s)
            print(f'{f}: {len(treffer)}')
    print(f'{"trocken: " if trocken else ""}Seiten: {seiten} | Werte: {werte}')

if __name__ == '__main__':
    main(trocken='--dry' in sys.argv, halt='--mit-sprachseiten' not in sys.argv)
