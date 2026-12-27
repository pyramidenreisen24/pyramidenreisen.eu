#!/usr/bin/env python3
"""Weiterleitungs-Seiten: Titel in der Sprache der Seite."""
import re, glob

TIT = {'en': 'Redirecting', 'ro': 'Redirecționare', 'sv': 'Omdirigering',
       'fr': 'Redirection', 'nl': 'Doorverwijzing', 'pl': 'Przekierowanie', 'hu': 'Átirányítás'}
n = 0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else '?'
    if L not in TIT: continue
    t = re.search(r'<title>([^<]*)</title>', s)
    if not t: continue
    if re.fullmatch(r'\s*(Weiterleitung|Redirect|Redirecting|Umleitung)\s*', t.group(1)):
        s = s[:t.start(1)] + TIT[L] + s[t.end(1):]
        open(f, 'w', encoding='utf-8').write(s); n += 1
print("Weiterleitungstitel übersetzt:", n)
