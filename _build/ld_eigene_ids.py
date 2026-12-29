# Jede Seite soll im strukturierten Datum sich selbst beschreiben.
# Regeln:
#  A  TouristTrip auf einer Produktseite (nicht Hub): @id und url auf die eigene Seite,
#     Name und Beschreibung aus der Seite selbst, Preis bleibt.
#  B  WebPage/CollectionPage/ItemPage/Article: @id und url auf die eigene Seite.
#  C  TouristAttraction, die auf eine andere Seite zeigt: entfernen (beschreibt einen
#     anderen Ort und steht auf dieser Seite nicht im sichtbaren Text).
#  D  Knoten ohne @id/url: eigene @id und url ergaenzen.
import glob, re, json, sys
BASE='https://pyramidenreisen.eu/'
HUB_AB=4   # ab so vielen TouristTrip-Knoten gilt eine Seite als Uebersichtsseite

def seite_url(f):
    return BASE+(f[:-10] if f.endswith('index.html') else f)

def aus_seite(s):
    h1=re.search(r'<h1[^>]*>(.*?)</h1>', s, flags=re.S)
    name=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',h1.group(1))).strip() if h1 else None
    d=re.search(r'<meta name="description" content="([^"]*)"', s)
    return name, (d.group(1) if d else None)

def fixe(f, trocken=False):
    s=open(f,encoding='utf-8').read()
    url=seite_url(f); name, desc = aus_seite(s)
    geaendert={'A':0,'B':0,'C':0,'D':0}
    treffer=list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, flags=re.S))
    # von hinten nach vorn ersetzen, damit die Positionen der frueheren Bloecke gueltig bleiben
    for m in reversed(treffer):
        blk=m.group(2)
        if '"@type"' not in blk: continue
        try: o=json.loads(blk)
        except Exception: continue
        knoten=o.get('@graph') if isinstance(o,dict) and '@graph' in o else [o]
        if not isinstance(knoten,list): knoten=[knoten]
        trips=[k for k in knoten if isinstance(k,dict) and k.get('@type')=='TouristTrip']
        hub=len(trips)>=HUB_AB
        neu_knoten=[]
        for k in knoten:
            if not isinstance(k,dict): neu_knoten.append(k); continue
            t=k.get('@type'); t=t[0] if isinstance(t,list) and t else t
            u=k.get('url') or (k.get('@id') or '').split('#')[0]
            fremd = bool(u) and u.rstrip('/')!=url.rstrip('/')
            if t=='TouristTrip' and not hub and (fremd or not u):
                k['@id']=url+'#trip'; k['url']=url
                if name: k['name']=name
                if desc: k['description']=desc
                offs=k.get('offers')
                for x in ([offs] if isinstance(offs,dict) else (offs or [])):
                    if isinstance(x,dict) and 'url' in x: x['url']=url
                geaendert['A']+=1
            elif t in ('WebPage','CollectionPage','ItemPage','Article') and fremd:
                k['@id']=url+'#page'; k['url']=url
                if name: k['name']=name
                geaendert['B']+=1
            elif t=='TouristAttraction' and fremd:
                geaendert['C']+=1
                continue
            neu_knoten.append(k)
        if not neu_knoten:
            # nur dieser eine Knoten stand im Block und er gehoert nicht hierher
            s=s[:m.start()]+s[m.end():]
            continue
        if isinstance(o,dict) and '@graph' in o: o['@graph']=neu_knoten
        elif isinstance(o,dict): o=neu_knoten[0]
        neu_json=json.dumps(o, ensure_ascii=False)
        if neu_json!=blk:
            s=s[:m.start(2)]+neu_json+s[m.end(2):]
    if any(geaendert.values()) and not trocken:
        open(f,'w',encoding='utf-8').write(s)
    return geaendert

if __name__=='__main__':
    trocken='--dry' in sys.argv
    summe={'A':0,'B':0,'C':0,'D':0}; seiten=0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith(('_build/','images/')): continue
        g=fixe(f, trocken)
        if any(g.values()):
            seiten+=1
            for k in summe: summe[k]+=g[k]
    print(('trocken: ' if trocken else '')+'Seiten:', seiten, '| Knoten:', summe)
