from PIL import Image
import re

src = Image.open('/downloads/lux/img/mahmya-8.webp').convert('RGB')
w, h = src.size
src.save('images/mahmya-insel-hurghada/mahmya-strand-hurghada.jpg', quality=84, optimize=True, progressive=True)
src.save('images/mahmya-insel-hurghada/mahmya-strand-hurghada.webp', quality=82, method=6)
print('mahmya image', w, h)

alt = 'Sandstrand mit Schutzdächern aus Schilf und türkisfarbenem Flachwasser an der Mahmya-Insel bei Hurghada'
alt_en = 'Sandy beach with thatched sun shades and shallow turquoise water on Mahmya Island near Hurghada'

for f, a in [('mahmya-insel-hurghada-private-speedboot.html', alt), ('en/mahmya-island-hurghada.html', alt_en)]:
    c = open(f, encoding='utf-8').read()
    if 'mahmya-strand-hurghada' in c:
        print(f, 'already')
        continue
    pic = ('<picture><source srcset="/images/mahmya-insel-hurghada/mahmya-strand-hurghada.webp" type="image/webp">'
           '<img src="/images/mahmya-insel-hurghada/mahmya-strand-hurghada.jpg"\n width="%d" height="%d" '
           'style="max-width:%dpx;width:100%%;height:auto;display:block;margin:0 auto"\n fetchpriority="high" decoding="async"\n alt="%s"></picture>\n\n') % (w, h, w, a)
    m = re.search(r'<div class="card hero">\s*', c)
    if m:
        c = c[:m.end()] + pic + c[m.end():]
    else:
        m = re.search(r'<div class="facts">', c)
        assert m, f
        c = c[:m.start()] + pic + c[m.start():]
    og = ('<meta property="og:image" content="https://pyramidenreisen.eu/images/mahmya-insel-hurghada/mahmya-strand-hurghada.jpg">\n'
          '<meta property="og:image:width" content="%d">\n<meta property="og:image:height" content="%d">\n'
          '<meta property="og:image:alt" content="%s">\n') % (w, h, a)
    i = c.find('<meta property="og:url"')
    if i > 0:
        j = c.find('\n', i) + 1
        c = c[:j] + og + c[j:]
    open(f, 'w', encoding='utf-8').write(c)
    print(f, 'inserted')
