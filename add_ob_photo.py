import re

alt = 'Orange Bay bei Hurghada: türkisfarbene Lagune mit Holzsteg, badenden Gästen und Booten am Strand'
alt_en = 'Orange Bay near Hurghada: turquoise lagoon with a wooden jetty, swimmers and boats off the beach'

for f, alttext in [('orange-bay-hurghada.html', alt), ('en/orange-bay-hurghada.html', alt_en)]:
    c = open(f, encoding='utf-8').read()
    if 'orange-bay-lagune-hurghada' in c:
        print(f, 'already has photo')
        continue
    m = re.search(r'<div class="card hero">\s*', c)
    assert m, f
    pic = ('<picture><source srcset="/images/orange-bay-hurghada/orange-bay-lagune-hurghada.webp" type="image/webp">'
           '<img src="/images/orange-bay-hurghada/orange-bay-lagune-hurghada.jpg"\n width="690" height="459" '
           'fetchpriority="high" decoding="async"\n alt="%s"></picture>\n\n') % alttext
    c = c[:m.end()] + pic + c[m.end():]
    og = ('<meta property="og:image" content="https://pyramidenreisen.eu/images/orange-bay-hurghada/orange-bay-lagune-hurghada.jpg">\n'
          '<meta property="og:image:width" content="690">\n'
          '<meta property="og:image:height" content="459">\n'
          '<meta property="og:image:alt" content="%s">\n') % alttext
    i = c.find('<meta property="og:url"')
    if i > 0:
        j = c.find('\n', i) + 1
        c = c[:j] + og + c[j:]
    open(f, 'w', encoding='utf-8').write(c)
    print(f, 'inserted')
