#!/usr/bin/env python3
"""Baut die Zuordnung deutsche Seite -> vorhandene Fassungen in den anderen Sprachen.

Quelle sind die hreflang-Verweise der Seiten selbst, nicht eine gepflegte Liste.
Ergebnis: _build/sprachgruppen.json  {"/de-seite.html": {"de": "/...", "nl": "/...", ...}}
Wird fuer die Uebersetzungsarbeit gebraucht: Titel einer Tour werden aus der
vorhandenen Seite der Zielsprache uebernommen, nicht neu uebersetzt.
"""
import re, glob, json, collections

gruppen = collections.defaultdict(dict)
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    lang = m.group(1)[:2].lower() if m else 'de'
    alt = {x.group(1): x.group(2) for x in re.finditer(
        r'<link rel="alternate" hreflang="([a-z-]+)" href="https://pyramidenreisen\.eu(/[^"]*)"', s)}
    if not alt:
        continue
    gruppen[alt.get('de') or ('/' + f)][lang] = '/' + f

with open('_build/sprachgruppen.json', 'w', encoding='utf-8') as fh:
    json.dump(gruppen, fh, ensure_ascii=False, indent=0, sort_keys=True)
print('Gruppen:', len(gruppen))
