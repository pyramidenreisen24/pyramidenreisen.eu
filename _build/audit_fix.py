# Audit-Bundle: kaputte Sprachlinks, alt-Muell, og:title, kaputtes HTML,
# Lazy-Loading auf dem Hero-Bild. Nichts erfunden: nur reparieren, was nachweisbar kaputt ist.
import re, glob, sys
TROCKEN = '--schreiben' not in sys.argv
seiten = sorted(glob.glob('**/*.html', recursive=True))

n_link = n_alt = n_og = n_hero = 0
pyr = 0
for f in seiten:
    s = open(f, encoding='utf-8').read(); o = s

    # A) Protokoll-relative Sprachlinks //en/ -> /en/
    def link(mo):
        global n_link
        ziel = mo.group(1)
        if ziel in ('en','fr','nl','ro','sv','pl','hu','de','ar'):
            n_link += 1
            return 'href="/%s/"' % ziel
        return mo.group(0)
    s = re.sub(r'href="//([a-z]{2})/"', link, s)

    # B) alt=width="18" -> alt="" width="18"
    if 'alt=width=' in s:
        n_alt += s.count('alt=width=')
        s = s.replace('alt=width="18"', 'alt="" width="18"')

    # C) og:title="website" -> echter Seitentitel
    if 'property="og:title" content="website"' in s:
        m = re.search(r'<title>(.*?)</title>', s, re.S)
        if m:
            titel = re.sub(r'\s+', ' ', m.group(1)).strip()
            s = s.replace('property="og:title" content="website"',
                          'property="og:title" content="%s"' % titel.replace('"', '&quot;'), 1)
            n_og += 1

    # E) Hero-Bild: erstes echtes Bild ohne lazy, mit fetchpriority
    imgs = [m for m in re.finditer(r'<img[^>]*>', s) if '/brand/' not in m.group(0)]
    if imgs:
        m = imgs[0]
        tag = m.group(0)
        if 'loading="lazy"' in tag:
            neu = tag.replace(' loading="lazy"', '')
            if 'fetchpriority' not in neu:
                neu = neu.replace('<img', '<img fetchpriority="high"', 1)
            s = s[:m.start()] + neu + s[m.end():]
            n_hero += 1

    if s != o and not TROCKEN:
        open(f, 'w', encoding='utf-8').write(s)

print('Sprachlinks: %d | alt: %d | og:title: %d | Hero lazy: %d' % (n_link, n_alt, n_og, n_hero))

# D) pyramidenausflug.html: abgeschnittener Absatz mitten im Text
f = 'pyramidenausflug.html'
s = open(f, encoding='utf-8').read()
alt = '</figure></div></div>hren frei,'
neu = '</figure></div></div>\n<div class="card">\n<p>Kinder bis 4 Jahre fahren frei,'
if alt in s:
    s = s.replace(alt, neu, 1); pyr += 1
    if not TROCKEN: open(f, 'w', encoding='utf-8').write(s)
print('pyramidenausflug repariert:', pyr)

# F) buchung.js: Leiste und schwimmender WhatsApp-Knopf weg, sobald die Bestaetigung steht
js = open('buchung.js', encoding='utf-8').read()
alt_f = "      form.style.display = 'none';\n      form.parentNode.insertBefore(box, form.nextSibling);"
neu_f = ("      form.style.display = 'none';\n"
         "      box.style.marginBottom = '96px';\n"
         "      form.parentNode.insertBefore(box, form.nextSibling);\n"
         "      /* Die feste Leiste und der schwimmende WhatsApp-Knopf lagen ueber den\n"
         "         Absende-Knoepfen der Bestaetigung. Auf der Bestaetigung sind sie aus. */\n"
         "      var leiste = document.querySelector('.tr-bar');\n"
         "      if (leiste) { leiste.style.display = 'none'; }\n"
         "      var waKnopf = document.querySelector('.whatsapp-button');\n"
         "      if (waKnopf) { waKnopf.style.display = 'none'; }")
alt_f8 = alt_f.replace('      ', '        ')
neu_f8 = neu_f.replace('      ', '        ')
k = js.count(alt_f) + js.count(alt_f8)
js = js.replace(alt_f, neu_f).replace(alt_f8, neu_f8)
if k and not TROCKEN:
    open('buchung.js', 'w', encoding='utf-8').write(js)
print('buchung.js: Bestaetigungsstellen gefunden', k)
