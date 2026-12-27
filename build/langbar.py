#!/usr/bin/env python3
"""Sprachauswahl aus dem Footer in eine schmale Zeile direkt unter den Header.
Verlinkt wird dieselbe Seite in der jeweiligen Sprache (aus den hreflang-Angaben
der Seite selbst). Arbeitet mit exakten Ankern, kein offenes Regex."""
import glob, re, sys

CSS = (".tr-langbar{background:#f7fbfd;border-bottom:1px solid #e2edf3}"
       ".tr-langbar-in{max-width:1100px;margin:0 auto;padding:5px 14px;display:flex;"
       "flex-wrap:wrap;gap:2px 10px;font-size:.76rem;line-height:1.5}"
       ".tr-langbar-in a{color:#4a6b80;text-decoration:none;padding:1px 3px;border-radius:4px}"
       ".tr-langbar-in a:hover{color:#0f5c86;text-decoration:underline}"
       ".tr-langbar-in a[aria-current]{color:#0f5c86;font-weight:700;background:#e8f3fa}")

def baue(f):
    s = open(f, encoding='utf-8').read()
    if 'class="tr-langbar"' in s:
        return 0
    m = re.search(r'<html lang="([a-z]{2})"', s)
    if not m:
        return 0
    cur = m.group(1)
    alts = re.findall(r'<link rel="alternate" hreflang="([a-z-]+)" href="(https://pyramidenreisen\.eu/[^"]*)">', s)
    seen = {}
    for lang, url in alts:
        if lang == 'x-default' or len(lang) != 2:
            continue
        seen.setdefault(lang, url)
    if len(seen) < 2:
        return 0
    parts = []
    for lang in ('de', 'en', 'fr', 'ro', 'hu', 'nl', 'sv', 'pl'):
        if lang not in seen:
            continue
        url = seen[lang].replace('https://pyramidenreisen.eu', '') or '/'
        cur_attr = ' aria-current="true"' if lang == cur else ''
        parts.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (url, lang, lang, cur_attr, lang.upper()))
    if len(parts) < 2:
        return 0
    bar = ('<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">'
           + ''.join(parts) + '</div></nav>\n')
    # 1. CSS in den ersten Style-Block im Head
    head_end = s.find('</head>')
    st = s.find('<style')
    if 0 < st < head_end:
        gt = s.find('>', st) + 1
        s = s[:gt] + CSS + s[gt:]
    else:
        s = s[:head_end] + '<style>' + CSS + '</style>\n' + s[head_end:]
    # 2. Leiste direkt nach dem Header-Nav
    j = s.find('</nav>')
    if j < 0:
        return 0
    s = s[:j + 6] + '\n' + bar + s[j + 6:]
    # 3. Sprachauswahl aus dem Footer entfernen
    k = s.find('<span class="tr-langs">')
    if k > 0:
        e = s.find('</span>', k)
        s = s[:k] + s[e + 7:]
    open(f, 'w', encoding='utf-8').write(s)
    return 1



def neu_bauen(f):
    """Baut die Leiste einer Seite neu aus ihren eigenen hreflang-Angaben.
    Nach jedem Seitenbau aufrufen, damit die Leiste auf die neue Seite zeigt."""
    s = open(f, encoding='utf-8').read()
    i = s.find('<nav class="tr-langbar"')
    if i < 0:
        return baue(f)
    e = s.find('</nav>', i)
    if e < 0:
        return 0
    m = re.search(r'<html lang="([a-z]{2})"', s)
    cur = m.group(1) if m else 'de'
    alts = re.findall(r'<link rel="alternate" hreflang="([a-z]{2})" href="https://pyramidenreisen\.eu/([^"]*)">', s)
    seen = {}
    for lang, url in alts:
        seen.setdefault(lang, url)
    if len(seen) < 2:
        return 0
    parts = []
    for lang in ('de', 'en', 'fr', 'ro', 'hu', 'nl', 'sv', 'pl'):
        if lang not in seen:
            continue
        url = ('/' + seen[lang]) if seen[lang] else '/'
        cur_attr = ' aria-current="true"' if lang == cur else ''
        parts.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (url, lang, lang, cur_attr, lang.upper()))
    bar = ('<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">'
           + ''.join(parts) + '</div></nav>')
    open(f, 'w', encoding='utf-8').write(s[:i] + bar + s[e + 6:])
    return 1

if __name__ == '__main__':
    n = 0
    for f in glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/*/*.html') + glob.glob('*/*/*/*.html'):
        try:
            n += baue(f)
        except Exception as e:
            print("Fehler", f, e)
    print("Seiten mit Sprachleiste:", n)
