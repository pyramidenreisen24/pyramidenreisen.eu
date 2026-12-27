#!/usr/bin/env python3
"""Instagram zurueck auf allen nicht-deutschen Seiten, neues Konto.
Deutsche Seiten bleiben ohne Icon, dort wird auch der sameAs-Eintrag entfernt.
Arbeitet mit exakten Ankern."""
import glob, re

NEU = 'https://www.instagram.com/visit___egypt'
ALT = 'https://www.instagram.com/hurghada_marsa_alam_touren'
ICON = ('<a class="tr-social tr-social-instagram" href="%s" target="_blank" rel="noopener me" '
        'aria-label="Instagram"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" aria-hidden="true" focusable="false"><rect x="3" y="3" '
        'width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".9" '
        'fill="currentColor" stroke="none"/></svg></a>' % NEU)
FB_END = 'aria-label="Facebook">'

de_ohne = 0
gesetzt = 0
for f in glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/*/*.html') + glob.glob('*/*/*/*.html'):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<html lang="([a-z]{2})"', s)
    lang = m.group(1) if m else 'de'
    o = s
    if lang == 'de':
        # sameAs-Eintrag mit dem alten Konto entfernen
        s = s.replace('"%s"' % ALT, '""')
        s = re.sub(r'\s*""\s*,?', '', s)
        s = re.sub(r',\s*]', ']', s)
    else:
        if 'tr-social-instagram' not in s:
            i = s.find(FB_END)
            if i > 0:
                j = s.find('</a>', i) + 4
                s = s[:j] + ICON + s[j:]
        else:
            s = s.replace(ALT, NEU)
        s = s.replace('"%s"' % ALT, '"%s"' % NEU)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)
        if lang == 'de':
            de_ohne += 1
        else:
            gesetzt += 1
print("nicht-deutsche Seiten mit Instagram:", gesetzt, "| deutsche Seiten bereinigt:", de_ohne)
