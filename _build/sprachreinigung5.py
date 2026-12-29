#!/usr/bin/env python3
"""Deutsche Eigennamen in Fußzeilen nicht-deutscher Seiten eindeutschen."""
import re, glob

ER = {'pl': 'Niemieckie Ministerstwo Spraw Zagranicznych'}
n = 0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else '?'
    if L in ER and '>Auswärtiges Amt<' in s:
        s = s.replace('>Auswärtiges Amt<', '>' + ER[L] + '<')
        open(f, 'w', encoding='utf-8').write(s); n += 1
print("Fußzeilen-Eigennamen geändert:", n)
