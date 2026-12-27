#!/usr/bin/env python3
"""Zweiter Durchgang: Seiten ohne </nav> (Brandbar-Layout) und Seiten ohne
Sprachfassungen. Fallback: Links auf die Sprachstartseiten."""
import glob, re

CSS = (".tr-langbar{background:#f7fbfd;border-bottom:1px solid #e2edf3}"
       ".tr-langbar-in{max-width:1100px;margin:0 auto;padding:5px 14px;display:flex;"
       "flex-wrap:wrap;gap:2px 10px;font-size:.76rem;line-height:1.5}"
       ".tr-langbar-in a{color:#4a6b80;text-decoration:none;padding:1px 3px;border-radius:4px}"
       ".tr-langbar-in a:hover{color:#0f5c86;text-decoration:underline}"
       ".tr-langbar-in a[aria-current]{color:#0f5c86;font-weight:700;background:#e8f3fa}")
HOME = {'de': '/', 'en': '/en/', 'fr': '/fr/', 'ro': '/ro/', 'hu': '/hu/', 'nl': '/nl/', 'sv': '/sv/', 'pl': '/pl/'}

def brandbar_ende(s, start):
    i = start
    depth = 0
    while True:
        a = s.find('<div', i)
        b = s.find('</div>', i)
        if b < 0:
            return -1
        if 0 <= a < b:
            depth += 1
            i = a + 4
        else:
            if depth == 0:
                return b
            depth -= 1
            i = b + 6

def baue(f):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<html lang="([a-z]{2})"', s)
    if not m:
        return 0
    cur = m.group(1)
    alts = re.findall(r'<link rel="alternate" hreflang="([a-z]{2})" href="https://pyramidenreisen\.eu/([^"]*)">', s)
    seen = {}
    for lang, url in alts:
        seen.setdefault(lang, url)
    if len(seen) < 2:
        seen = dict(HOME)
    parts = []
    for lang in ('de', 'en', 'fr', 'ro', 'hu', 'nl', 'sv', 'pl'):
        if lang not in seen:
            continue
        url = ('/' + seen[lang]) if seen[lang] else '/'
        cur_attr = ' aria-current="true"' if lang == cur else ''
        parts.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (url, lang, lang, cur_attr, lang.upper()))
    changed = 0
    if 'class="tr-langbar"' not in s and len(parts) >= 2:
        bar = ('<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">'
               + ''.join(parts) + '</div></nav>\n')
        head_end = s.find('</head>')
        st = s.find('<style')
        if 0 < st < head_end:
            gt = s.find('>', st) + 1
            s = s[:gt] + CSS + s[gt:]
        else:
            s = s[:head_end] + '<style>' + CSS + '</style>\n' + s[head_end:]
        j = s.find('</nav>')
        if j >= 0:
            s = s[:j + 6] + '\n' + bar + s[j + 6:]
        else:
            b = s.find('<div class="tr-brandbar">')
            if b >= 0:
                e = brandbar_ende(s, b)
                if e > 0:
                    s = s[:e + 6] + '\n' + bar + s[e + 6:]
                    changed = 1
        if not changed and 'class="tr-langbar"' in s:
            changed = 1
    k = s.find('<span class="tr-langs">')
    if k > 0:
        e = s.find('</span>', k)
        s = s[:k] + s[e + 7:]
        changed = 1
    if changed:
        open(f, 'w', encoding='utf-8').write(s)
    return changed

if __name__ == '__main__':
    n = 0
    for f in glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/*/*.html') + glob.glob('*/*/*/*.html'):
        n += baue(f)
    print("Seiten geaendert:", n)
