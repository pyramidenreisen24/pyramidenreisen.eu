#!/usr/bin/env python3
"""Listet alle Textknoten einer deutschen Quelle, die in der gemeinsamen
schwedischen Liste noch fehlen."""
import json,re,sys
de=open(sys.argv[1],encoding='utf-8').read()
common=json.load(open('_build/'+sys.argv[3]+'-common.json',encoding='utf-8'))
cfg=json.load(open(sys.argv[2],encoding='utf-8')) if len(sys.argv)>2 else {}
tmap=dict(common); tmap.update(cfg.get('map') or {})
dm=re.search(r'<main[^>]*>(.*)</main>',de,re.S).group(1)
parts=re.split(r'(<[^>]+>)',dm)
seen=[]
for p in parts:
    if p.startswith('<') or not p.strip(): continue
    if '{' in p and '}' in p: continue
    k=p.strip()
    if k not in tmap and k not in seen: seen.append(k)
print(f"fehlend: {len(seen)}")
for i,k in enumerate(seen): print(f"[{i}] {k}")
