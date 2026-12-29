# Audit E, F, H: twitter/og ergaenzen, Bilder unter dem Falz lazy + Masse, Aufraeumen.
import re, glob, os, sys
from PIL import Image
TROCKEN = '--schreiben' not in sys.argv

def masse(pfad):
    try:
        with Image.open(pfad) as im: return im.size
    except Exception:
        return None

n_tw = n_og = n_lazy = n_dec = n_mass = 0
n_tour = n_li = n_datum = 0

for f in sorted(glob.glob('**/*.html', recursive=True)):
    s = open(f, encoding='utf-8').read(); o = s

    # --- E: twitter-Karten, wo sie fehlen ---
    if 'name="twitter:card"' not in s:
        m = re.search(r'<meta property="og:image" content="([^"]*)"', s)
        t = re.search(r'<meta property="og:title" content="([^"]*)"', s)
        d = re.search(r'<meta property="og:description" content="([^"]*)"', s)
        if m:
            block = ('<meta name="twitter:card" content="summary_large_image">\n'
                     + ('<meta name="twitter:title" content="%s">\n' % t.group(1) if t else '')
                     + ('<meta name="twitter:description" content="%s">\n' % d.group(1) if d else '')
                     + '<meta name="twitter:image" content="%s">\n' % m.group(1))
            s = s.replace('<meta property="og:image"', block + '<meta property="og:image"', 1)
            n_tw += 1

    # --- E: og:image fehlt (kontakt.html) ---
    if 'property="og:image"' not in s:
        erstes = None
        for mm in re.finditer(r'<img[^>]*src="([^"]+)"', s):
            if '/brand/' in mm.group(1) or not mm.group(1).startswith('/'): continue
            erstes = mm.group(1); break
        if erstes:
            pfad = erstes.lstrip('/')
            gr = masse(pfad)
            url = 'https://pyramidenreisen.eu' + erstes
            typ = 'image/webp' if pfad.endswith('.webp') else ('image/jpeg' if pfad.endswith(('.jpg','.jpeg')) else 'image/png')
            block = ('<meta property="og:image" content="%s">\n' % url
                     + ('<meta property="og:image:width" content="%d">\n<meta property="og:image:height" content="%d">\n' % gr if gr else '')
                     + '<meta property="og:image:type" content="%s">\n' % typ)
            s = s.replace('<meta property="og:title"', block + '<meta property="og:title"', 1)
            n_og += 1

    # --- F: Bilder unter dem Falz ---
    def bild(mo):
        global n_lazy, n_dec, n_mass
        tag = mo.group(0)
        if '/brand/' in tag: return tag
        neu = tag
        if 'loading=' not in neu and 'fetchpriority="high"' not in neu:
            neu = neu.replace('<img', '<img loading="lazy"', 1); n_lazy += 1
        if 'decoding=' not in neu:
            neu = neu.replace('<img', '<img decoding="async"', 1); n_dec += 1
        if not ('width=' in neu and 'height=' in neu):
            sm = re.search(r'\ssrc="(/[^"]+)"', neu)
            if sm:
                gr = masse(sm.group(1).lstrip('/'))
                if gr:
                    neu = neu.replace('<img', '<img width="%d" height="%d"' % gr, 1); n_mass += 1
        return neu
    s = re.sub(r'<img[^>]*>', bild, s)

    # --- H: Aufraeumen ---
    if '<p>1 Touren.</p>' in s:
        s = s.replace('<p>1 Touren.</p>', '<p>1 Tour.</p>'); n_tour += 1
    if '<li></li>' in s:
        s = s.replace('<li></li>', ''); n_li += 1
    if re.search(r'(December 2027|decembrie 2027|Dezember 2027)', s) and f.startswith('egypt-2027/'):
        s = re.sub(r'December 2027', 'December 2026', s)
        s = re.sub(r'decembrie 2027', 'decembrie 2026', s)
        n_datum += 1

    if s != o and not TROCKEN:
        open(f, 'w', encoding='utf-8').write(s)

print('twitter-Karten: %d | og:image: %d | lazy: %d | decoding: %d | Masse: %d' % (n_tw, n_og, n_lazy, n_dec, n_mass))
print('"1 Tour": %d | leeres li: %d | Datum korrigiert: %d' % (n_tour, n_li, n_datum))
