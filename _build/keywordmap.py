#!/usr/bin/env python3
"""Schreibt _seo/keyword-map.md aus den Seitentiteln. Eine Primaer-Keyword je Seite."""
import re,glob,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXED={'preise.html':'Hurghada Ausflüge Preise','orange-bay-hurghada.html':'Orange Bay Hurghada Ausflug',
 'private-speedboot-4-stunden-hurghada.html':'Privates Speedboot Hurghada','quad-ausflug-hurghada24.html':'Quad Safari Hurghada'}
def norm(s):
    s=re.sub(r'<[^>]+>','',s).replace('&amp;','&').replace('&nbsp;',' ')
    s=re.sub(r'[^0-9A-Za-zÄÖÜäöüß ]',' ',s)
    return re.sub(r'\s+',' ',s).strip()
rows=[]
for f in glob.glob(ROOT+'/**/*.html',recursive=True):
    p=os.path.relpath(f,ROOT).replace(os.sep,'/')
    if p.startswith(('_build/','_internal/')): continue
    t=open(f,encoding='utf-8',errors='ignore').read()
    if re.search(r'http-equiv=["\']?refresh',t,re.I): continue
    ti=re.search(r'<title>(.*?)</title>',t,re.S)
    if not ti: continue
    lang=p.split('/')[0] if '/' in p else 'de'
    key=re.split(r'[:|,–-]',norm(ti.group(1)))[0].strip()
    rows.append((lang,p,key))
lines=['# Keyword-Map','','Eine Primaer-Keyword je Seite, keine zwei Seiten auf denselben Begriff.','','Vorgaben von Dib:','']
for k,v in FIXED.items(): lines.append('- `/%s` -> **%s**'%(k,v))
lines+=['','| Seite | Sprache | Primaer-Keyword (aus dem Titel) |','|---|---|---|']
for lang,p,key in sorted(rows):
    if p in FIXED: continue
    lines.append('| `/%s` | %s | %s |'%(p,lang,key))
open(os.path.join(ROOT,'_seo/keyword-map.md'),'w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('_seo/keyword-map.md geschrieben:',len(rows),'Seiten')
