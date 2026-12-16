import re,json,sys
# usage: build_hub.py <de-file> <ro-slug> <title> <desc> <de-hub-url> <en-hub-url> <map-module>
de_file, slug, title, desc, de_url, en_url, mapfile = sys.argv[1:8]
src=open(de_file,encoding='utf-8').read()
ns={}
exec(open(mapfile,encoding='utf-8').read(),ns)
M=ns['M'] if 'M' in ns else ns['FIX']
s=src
s=s.replace('<html lang="de">','<html lang="ro">',1)
s=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',s,1,flags=re.S)
s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',s,1)
s=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{desc}">',s,1)
s=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{title}">',s,1)
s=re.sub(r'<meta property="og:locale" content="[^"]*">','<meta property="og:locale" content="ro_RO">',s,1)
ro='https://pyramidenreisen.eu/ro/'+slug
s=re.sub(r'<meta property="og:url" content="[^"]*">',f'<meta property="og:url" content="{ro}">',s,1)
s=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{ro}">',s,1)
if 'hreflang="ro"' not in s:
    m=re.search(r'(<link rel="alternate" hreflang="(?:en|de)"[^>]*>)',s)
    if m: s=s[:m.end()]+f'\n<link rel="alternate" hreflang="ro" href="{ro}">'+s[m.end():]
# sichtbare Texte
for k in sorted(M,key=len,reverse=True): s=s.replace(k,M[k])
def price(m):
    return f"de la {m.group(1)} € {'de persoană' if 'Person' in m.group(2) else 'de barcă'} · cca. {m.group(3)} h"
s=re.sub(r'ab ([\d.,]+) € pro (Person|Boot) · ca\. ([\d.,]+) Std',price,s)
s=s.replace('ab 25 € pro Person · Nach Wunsch','de la 25 € de persoană · la cerere')
s=re.sub(r'· (\d+) Tage', r'· \1 zile', s)
s=re.sub(r'· (\d+) Tag\b', r'· \1 zi', s)
s=re.sub(r'· (\d+)[–-](\d+) Std', r'· \1–\2 h', s)
s=re.sub(r'· ca\. (\d+) Std', r'· cca. \1 h', s)
s=re.sub(r'ab (\d+) € pro Person', r'de la \1 € de persoană', s)
s=re.sub(r'· (\d+) Std', r'· \1 h', s)
# JSON-LD: nur Site-Ebene + FAQPage behalten
def fix_json(m):
    try: d=json.loads(m.group(1))
    except Exception: return m.group(0)
    graph=d.get('@graph',[])
    keep=[]
    for n in graph:
        t=n.get('@type')
        if t=='TouristTrip': continue
        for f in ('name','description','alternateName'):
            if f in n and isinstance(n[f],str):
                v=n[f]
                for k in sorted(M,key=len,reverse=True): v=v.replace(k,M[k])
                v=re.sub(r'ab ([\d.,]+) € pro (Person|Boot)','de la \\1 €',v)
                n[f]=v
        if 'inLanguage' in n: n['inLanguage']='ro'
        keep.append(n)
    d['@graph']=keep
    return '<script type="application/ld+json">\n'+json.dumps(d,ensure_ascii=False,indent=1)+'\n</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',fix_json,s,flags=re.S)
# Footer
foot=re.search(r'<footer class="tr-footer">.*?</footer>',s,re.S).group(0)
from pathlib import Path
social = (Path(__file__).resolve().parents[1] / 'footer-social.inc').read_text(encoding='utf-8').strip()
newfoot=f'''<footer class="tr-footer">
<p>© 2026 Tünnes Reisen · Sheraton Street, Hurghada</p>
<p><a href="/impressum.html">Date legale (Impressum)</a>\u00a0· <a href="/stornierung.html">Anulare</a>\u00a0· <a href="/datenschutz.html">Confidențialitate</a>\u00a0· <a href="{de_url}" hreflang="de" lang="de">Deutsch</a>\u00a0· <a href="{en_url}" hreflang="en" lang="en">English</a>\u00a0· {social}\u00a0· <a href="https://www.auswaertiges-amt.de" target="_blank" rel="noopener noreferrer">Ministerul de Externe</a>\u00a0· <a href="https://visa2egypt.gov.eg/eVisa/Home" target="_blank" rel="noopener noreferrer">Viză</a>\u00a0· <a href="/alle-seiten.html">Toate paginile</a></p>
</footer>'''
s=s.replace(foot,newfoot,1)
s=s.replace('href="/brand.css"','href="/brand.css?v=20261216-social"')
open('ro/'+slug,'w',encoding='utf-8').write(s)
# Kontrolle
b=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S)
txt=re.sub(r'<[^>]+>',' ',b)
js=' '.join(re.findall(r'"(?:name|description|text)": "([^"]*)"',s))
nav=re.search(r'<nav class="tr-nav".*?</nav>',s,re.S)
navtxt=re.sub(r'<[^>]+>',' ',nav.group(0)) if nav else ''
navbad=[w for w in ['Kultur','Tauchen','Wüstensafaris','Bootstouren','Nilkreuzfahrten','Alle Touren','Menü'] if w in navtxt]
bad=[w for w in [' und ',' der ',' die ',' das ',' mit ',' ab ',' ist ','Küste','Preis','Boot','Insel','Euro pro'] if w in txt or w in js]
if navbad: bad=bad+['NAV:'+x for x in navbad]
print('geschrieben:', 'ro/'+slug, '| deutsche Reste:', bad)
