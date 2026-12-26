import glob
import re

# ---------------- SVG neu, passend zum OG-Emblem ----------------
SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 100" role="img" aria-label="Pyramiden Reisen EU">
<circle cx="50" cy="50" r="36" fill="#1e88c7"/>
<path d="M50 14a36 36 0 0 1 0 72 36 36 0 0 1 0-72z" fill="none"/>
<ellipse cx="50" cy="50" rx="18" ry="36" fill="none" stroke="#ffffff" stroke-width="4"/>
<ellipse cx="50" cy="50" rx="36" ry="18" fill="none" stroke="#ffffff" stroke-width="4"/>
<path d="M18 74a42 42 0 0 1-2-46" fill="none" stroke="#f7941e" stroke-width="7" stroke-linecap="round"/>
<text x="104" y="62" font-family="Arial,Helvetica,sans-serif" font-size="33" font-weight="700" letter-spacing="-0.6" fill="#0b3a5a">Pyramiden Reisen <tspan fill="#1e88c7">EU</tspan></text>
</svg>
'''
open('images/brand/pyramiden-reisen-eu.svg', 'w', encoding='utf-8').write(SVG)

ALT_PICTURE = [
 '<picture><source srcset="/images/brand/pyramiden-reisen-eu.webp" type="image/webp"><img class="tr-brandbar-logo" src="/images/brand/pyramiden-reisen-eu.png" alt="Pyramiden Reisen EU" width="160" height="165" loading="eager"></picture>',
 '<picture><source srcset="/images/brand/pyramiden-reisen-eu.webp" type="image/webp"><img class="tr-brandbar-logo" src="/images/brand/pyramiden-reisen-eu.png" alt="Pyramiden Reisen EU" width="160" height="165" loading="eager" fetchpriority="high"></picture>',
 '<picture><source srcset="/images/brand/pyramiden-reisen-eu.webp" type="image/webp"><img class="tr-brandbar-logo" src="/images/brand/pyramiden-reisen-eu.png" alt="Pyramiden Reisen EU" width="160" height="165" loading="lazy"></picture>',
]
NEU_IMG = '<img class="tr-brandbar-logo" src="/images/brand/pyramiden-reisen-eu.svg" alt="Pyramiden Reisen EU" width="420" height="100" loading="eager">'

kopf = 0
fuss = 0
dateien = 0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    neu = s
    for a in ALT_PICTURE:
        neu = neu.replace(a, NEU_IMG)
    neu = neu.replace('<span class="tr-brandbar-name">Pyramiden Reisen EU</span>', '')
    if neu != s:
        kopf += 1
    # Fusszeile: Logo vor die Copyright-Zeile
    if '<footer class="tr-footer">' in neu and 'pyramiden-reisen-eu.svg' not in neu.split('<footer')[1][:600]:
        neu = neu.replace('<footer class="tr-footer">',
                          '<footer class="tr-footer">\n<p class="tr-footer-logo" style="margin:0 0 8px"><img src="/images/brand/pyramiden-reisen-eu.svg" alt="Pyramiden Reisen EU" width="420" height="100" style="height:34px;width:auto"></p>',
                          1)
        fuss += 1
    if neu != s:
        open(f, 'w', encoding='utf-8').write(neu)
        dateien += 1
print('Seiten mit neuem Kopf:', kopf, '| Footer-Logo ergaenzt:', fuss, '| Dateien geaendert:', dateien)
