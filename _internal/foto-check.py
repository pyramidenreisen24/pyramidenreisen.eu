#!/usr/bin/env python3
"""Bildpruefung fuer pyramidenreisen.eu.

Aufruf im Repo-Wurzelverzeichnis:  python3 _internal/foto-check.py

Prueft:
  1. jede Bildreferenz (src/srcset) zeigt auf eine vorhandene Datei
  2. jede Titelflaeche (div.card hero) hat ein alt-Attribut
  3. keine Seite hat zwei og:image-Tags
  4. alt-Texte auf nicht-deutschen Seiten sind nicht deutsch
  5. Zuordnung der Titelflaechen zu den Quellen-Abschnitten des Registers
"""
import os, re, collections

REG = '_internal/bildquellen-zuordnung.md'
LANGS = ('ro', 'hu', 'sv', 'fr', 'nl', 'en', 'it', 'pl')
DE = re.compile(r'\b(der|die|das|und|bei|mit|im|vor|am|aus|Insel|Boot|Strand|Blick|Haus|Wueste|Wüste|Meer|Boote|Gaeste|Gäste|Tauch)\b')


def register():
    reg = open(REG, encoding='utf-8').read()
    proven, openf = set(), set()
    for sec in re.split(r'^## ', reg, flags=re.M):
        head = sec.split('\n', 1)[0].strip()
        files = set(re.findall(r'(images/[^\s|]+\.(?:jpg|webp|png|jpeg))', sec))
        if head.startswith('OFFEN'):
            openf |= files
        elif head:
            proven |= files
    return proven, openf - proven


def pages():
    for root, dirs, files in os.walk('.'):
        if '.git' in root or '_internal' in root:
            continue
        for fn in files:
            if fn.endswith('.html'):
                p = os.path.join(root, fn)
                if os.path.getsize(p) >= 3000:      # kleiner = Weiterleitungs-Stub
                    yield p.lstrip('./')


def main():
    proven, openf = register()
    missing, noalt, dupog, wronglang = collections.defaultdict(list), [], [], []
    hero_status = collections.Counter()
    for p in pages():
        s = open(p, encoding='utf-8').read()
        for ref in set(re.findall(r'(?:src|srcset)="/?((?:images|assets)/[^"\s,]+)', s)):
            if not os.path.exists(ref):
                missing[p].append(ref)
        for hero in re.findall(r'<div class="card hero">(.*?)</div>\s*<div class="facts"', s, re.S):
            m = re.search(r'<img[^>]*>', hero)
            if m and 'alt="' not in m.group(0):
                noalt.append(p)
        if len(re.findall(r'property="og:image" content="([^"]+)"', s)) > 1:
            dupog.append(p)
        i = s.find('<div class="card hero">')
        if i >= 0:
            m = re.search(r'<picture>(.*?)</picture>', s[i:], re.S)
            if m:
                mi = re.search(r'<img[^>]*src="([^"]+)"', m.group(1))
                if mi:
                    f = mi.group(1).lstrip('/')
                    hero_status['PROVEN' if f in proven else ('OFFEN' if f in openf else 'UNREG')] += 1
        lang = p.split('/')[0] if '/' in p else 'de'
        if lang in LANGS:
            for m in re.finditer(r'alt="([^"]+)"', s):
                if DE.search(m.group(1)):
                    wronglang.append((p, m.group(1)))

    print('Seiten geprueft:', sum(1 for _ in pages()))
    print('fehlende Bilddateien:', len(missing))
    for p, v in list(missing.items())[:10]:
        print('   ', p, v[:4])
    print('Titelflaeche ohne alt:', len(noalt), noalt[:5])
    print('doppeltes og:image:', len(dupog), dupog[:5])
    print('deutsche alt-Texte auf fremdsprachigen Seiten:', len(wronglang))
    for p, a in wronglang[:10]:
        print('   ', p, '::', a[:70])
    print('Titelflaechen nach Quelle:', dict(hero_status))


if __name__ == '__main__':
    main()
