#!/usr/bin/env python3
"""Misst, wie viele Seiten je Sprache vorher weniger als acht Sprachen in der Leiste hatten."""
import re, glob, subprocess, collections, sys

REIHEN = ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']
def sprache(f):
    m = re.match(r'(en|fr|hu|nl|pl|ro|sv)/', f)
    return m.group(1) if m else 'de'

def leiste(s):
    m = re.search(r'<nav class="tr-langbar".*?</nav>', s, re.S)
    if not m:
        return 0
    return len(set(re.findall(r'hreflang="([^"]+)"', m.group(0))))

vorher = collections.Counter(); vorher_wenig = collections.Counter(); nachher = collections.Counter(); nachher_wenig = collections.Counter()
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith('_internal'):
        continue
    s = open(f, encoding='utf-8', errors='replace').read()
    if not re.search(r'<html[^>]*lang="[a-z]{2}', s):
        continue
    lang = sprache(f)
    alt = subprocess.run(['git', 'show', f'HEAD~1:{f}'], capture_output=True, text=True)
    s_alt = alt.stdout if alt.returncode == 0 else s
    vorher[lang] += 1
    if leiste(s_alt) < 8:
        vorher_wenig[lang] += 1
    nachher[lang] += 1
    if leiste(s) < 8:
        nachher_wenig[lang] += 1
print("Sprache | geprüft | vorher < 8 | jetzt < 8")
for l in REIHEN:
    print(f"{l:3} {vorher[l]:7} {vorher_wenig[l]:11} {nachher_wenig[l]:9}")
