#!/usr/bin/env python3
"""Traegt den hu-Alternate in alle Sprachfassungen einer Tourseite ein.
Sprachen und Dateien kommen aus der Alternate-Liste der deutschen Seite selbst."""
import re, sys
de, hu_url = sys.argv[1], sys.argv[2]
LANG = sys.argv[3] if len(sys.argv) > 3 else "hu"
s = open(de, encoding='utf-8').read()
urls = re.findall(r'<link rel="alternate" hreflang="([a-z-]+)" href="([^"]+)">', s)
line = '<link rel="alternate" hreflang="%s" href="%s">' % (LANG, hu_url)
seen = 0
for lang, u in urls:
    if lang in (LANG, 'x-default'):
        continue
    path = u.replace('https://pyramidenreisen.eu/', '') or 'index.html'
    try:
        t = open(path, encoding='utf-8').read()
    except FileNotFoundError:
        print("  !! fehlt:", path); continue
    if re.search(r'<link rel="alternate" hreflang="%s" href=' % LANG, t):
        t2 = re.sub(r'<link rel="alternate" hreflang="%s" href="[^"]*">' % LANG, line, t)
    else:
        m = re.search(r'<link rel="alternate" hreflang="[a-z-]+" href="[^"]*">\n(?=<link rel="canonical")', t)
        if not m:
            print("  !! kein Anker in", path); continue
        t2 = t[:m.end()] + line + "\n" + t[m.end():]
    if t2 != t:
        open(path, 'w', encoding='utf-8').write(t2); print("  hu-Alternate in", path); seen += 1
print("  Dateien geaendert:", seen)
