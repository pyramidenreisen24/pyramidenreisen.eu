# og:image geradeziehen: Pfad, der auf keine Datei zeigt, auf die naechste vorhandene Datei
# umbiegen, und og:image:width/height/type aus der echten Datei setzen.
import glob, os, re, sys
from PIL import Image

BASE='https://pyramidenreisen.eu/'

def kandidaten(pfad):
    stamm, ext = os.path.splitext(pfad)
    tests=[pfad]
    for e in ('.jpg','.jpeg','.webp','.png'):
        tests.append(stamm+e)
    # Varianten ohne Groessen-Suffix, z.B. -900
    ohne=re.sub(r'-\d{3,4}$','',stamm)
    for e in ('.jpg','.webp','.png'):
        tests.append(ohne+e)
    for t in tests:
        if os.path.exists(t.lstrip('/')): return t
    return None

def fixe(f, trocken):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'<meta property="og:image" content="([^"]*)"', s)
    if not m: return None
    url=m.group(1)
    pfad=url.replace(BASE,'').lstrip('/')
    if not pfad: return None
    neu=None
    if not os.path.exists(pfad):
        k=kandidaten(pfad)
        if not k: return ('kaputt_ohne_ersatz', f, url)
        neu=BASE+k.lstrip('/')
        s=s.replace('og:image" content="%s"' % url, 'og:image" content="%s"' % neu, 1)
        pfad=k
    try:
        with Image.open(pfad) as im: b,h=im.size
    except Exception:
        return ('unlesbar', f, pfad)
    typ='image/webp' if pfad.endswith('.webp') else ('image/png' if pfad.endswith('.png') else 'image/jpeg')
    # SVG und andere Nicht-Fotoformate sind als og:image untauglich: dann das Hero-Bild der Seite nehmen
    if pfad.endswith('.svg'):
        h=re.search(r'<div class="card hero">.*?<img[^>]*src="([^"]*)"', s, flags=re.S)
        if not h: return ('svg_ohne_hero', f, pfad)
        k=h.group(1).replace(BASE,'').lstrip('/')
        if not os.path.exists(k): return ('hero_fehlt', f, k)
        s=s.replace('og:image" content="%s"' % url, 'og:image" content="%s"' % (BASE+k.lstrip('/')), 1)
        pfad=k
    # Masse und Typ ergaenzen bzw. korrigieren
    geaendert=False
    def setze(prop, wert):
        nonlocal s, geaendert
        muster='<meta property="%s" content="[^"]*">' % prop
        neu_tag='<meta property="%s" content="%s">' % (prop, wert)
        if re.search(muster, s):
            if neu_tag not in s:
                s=re.sub(muster, neu_tag, s, count=1); geaendert=True
        else:
            s=s.replace('<meta property="og:image"', neu_tag+'\n<meta property="og:image"', 1); geaendert=True
    setze('og:image:width', b); setze('og:image:height', h)
    if not geaendert and neu is None:
        return ('unveraendert', f, '')
    if not trocken: open(f,'w',encoding='utf-8').write(s)
    return ('geaendert', f, '%dx%d %s' % (b,h,typ))

if __name__=='__main__':
    trocken='--dry' in sys.argv
    z=0; probleme=[]
    for f in sys.argv[1:]:
        if f=='--dry': continue
        r=fixe(f, trocken)
        if not r: continue
        if r[0]=='geaendert': z+=1
        else: probleme.append(r)
    print(('trocken: ' if trocken else '')+'Seiten geaendert:', z, '| offene Faelle:', len(probleme))
    for p in probleme[:10]: print('  ', p)
