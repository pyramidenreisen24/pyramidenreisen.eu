#!/usr/bin/env python3
"""Deutscher Text in JSON-LD-Bloecken auf nicht-deutschen Seiten."""
import re, glob, json, collections
DE_STRONG = re.compile(r"\b(und|ist|nicht|wir|ihre|ihren|keine|für|wird|werden|können|bitte|abholung|abfahrt|ankunft|preis|preise|anfrage|anfragen|stornierung|betreuung|zahlung|bezahlt|tagesausflug|ausflug|ausflüge|kinder|erwachsene|dauer|inklusive|zzgl|uhr|anzahlung|vorauszahlung|fahrzeit|hinweis|startseite|rückfahrt|abholzeit|treffpunkt|reiseleiter|sehenswürdigkeiten|eintritte|frühstück|mittagessen|abendessen|vormittag|nachmittag|öffnungszeiten|ermäßigung|ausgebucht|bestätigung|gebühren|entfernung|sie|ihnen|auch|oder|sind|mit|von|der|die|das)\b")
def saetze(o, acc):
    if isinstance(o, dict):
        for k, v in o.items(): saetze(v, acc)
    elif isinstance(o, list):
        for v in o: saetze(v, acc)
    elif isinstance(o, str):
        acc.append(o)
rows = []
per = collections.Counter(); pages = collections.Counter()
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith('_internal'): continue
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    if not m: continue
    lang = m.group(1).lower()[:2]
    if lang == 'de': continue
    for blk in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', s, re.S|re.I):
        try: data = json.loads(blk)
        except Exception: continue
        acc = []; saetze(data, acc)
        for t in acc:
            t2 = t.strip()
            if len(t2) < 8: continue
            hits = set(w.lower() for w in DE_STRONG.findall(t2))
            if len(hits) >= 3:
                rows.append((lang, f, t2[:160])); per[lang] += 1
                pages[(lang, f)] = 1
print("Sprache | deutsche JSON-LD-Sätze | betroffene Seiten")
for l in sorted(per):
    print(f"{l:4} {per[l]:6} {sum(1 for (x, _) in pages if x == l):6}")
print("gesamt:", sum(per.values()))
with open('/tmp/de_jsonld.csv','w',encoding='utf-8') as fh:
    fh.write("sprache;datei;satz\n")
    for r in rows: fh.write(';'.join(x.replace('\n',' ') for x in r) + '\n')
for r in rows[:8]: print(r[0], r[1], '|', r[2])
