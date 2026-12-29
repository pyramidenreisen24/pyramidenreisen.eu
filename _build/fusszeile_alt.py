#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Die aeltere Fusszeilen-Generation auf den aktuellen Stand ziehen.

Betroffen sind Seiten, deren Fusszeile gegenueber der aktuellen Fassung ihrer
Sprache fehlt:
  - leere Social-Zeile (11 deutsche Seiten), und
  - die zwei externen Links Auswaertiges Amt und Visa (rund 47 Seiten).

Quelle fuer die fehlenden Teile ist die Fusszeile der Artikeluebersicht
derselben Sprache - die ist aktuell und hat beides.

Aufruf im Repo-Wurzelverzeichnis:
    python3 _build/fusszeile_alt.py            # schreiben
    python3 _build/fusszeile_alt.py --check    # nur zaehlen
"""
import glob
import os
import re
import sys

# Referenz wird aus dem Repo bestimmt: die haeufigste Fusszeile je Sprache,
# die Adresszeile, Social-Icons und die beiden externen Links enthaelt.
REFERENZ = {}


def footer_of(html):
    m = re.search(r'<footer class="tr-footer">.*?</footer>', html, re.S)
    return m.group(0) if m else None


def teile(footer):
    social = re.search(r'<span class="tr-footer-social">.*?</span>', footer, re.S)
    aa = re.search(r'<a href="https://www\.auswaertiges-amt\.de"[^>]*>.*?</a>', footer, re.S)
    visa = re.search(r'<a href="https://visa2egypt\.gov\.eg/eVisa/Home"[^>]*>.*?</a>', footer, re.S)
    return (social.group(0) if social else None,
            aa.group(0) if aa else None,
            visa.group(0) if visa else None)


def main():
    check = '--check' in sys.argv
    import collections
    haeufig = {}
    for path in glob.glob('**/*.html', recursive=True):
        if path.replace(os.sep, '/').startswith(('ar/', '_build/', '.git/')):
            continue
        s = open(path, encoding='utf-8').read()
        if 'class="tr-footer"' not in s:
            continue
        m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', s)
        L = m.group(1).lower()[:2] if m else None
        if not L:
            continue
        f = footer_of(s)
        if not f or 'Sheraton Street' not in f or 'auswaertiges-amt.de' not in f:
            continue
        haeufig.setdefault(L, collections.Counter())[f] += 1

    ref = {}
    for L, zaehler in haeufig.items():
        f, n = zaehler.most_common(1)[0]
        social, aa, visa = teile(f)
        assert social and aa and visa, (L, n)
        ref[L] = dict(social=social, aa=aa, visa=visa)
        print('Referenz %s: %d Seiten mit dieser Fusszeile' % (L, n))

    stats = {}
    changed = []
    for path in glob.glob('**/*.html', recursive=True):
        p = path.replace(os.sep, '/')
        if p.startswith(('ar/', '_build/', '.git/')):
            continue
        s = open(path, encoding='utf-8').read()
        if 'class="tr-footer"' not in s:
            continue
        m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', s)
        L = m.group(1).lower()[:2] if m else None
        if L not in ref:
            continue
        foot = footer_of(s)
        if not foot:
            continue
        neu = foot
        tat = []
        # 1) leere Social-Zeile fuellen - das ist der echte Altstand
        if re.search(r'<span class="tr-footer-social"></span>', neu):
            neu = re.sub(r'<span class="tr-footer-social"></span>',
                         ref[L]['social'], neu, count=1)
            tat.append('social')
        # 2) Auswaertiges Amt und Visa NICHT automatisch ergaenzen: Seiten mit
        #    eigener Fusszeilen-Variante (Sprachlink statt AA/Visa) bleiben, wie
        #    sie sind - das waere eine Inhaltsentscheidung, keine Reparatur.
        if 'auswaertiges-amt.de' not in neu and 'social' not in tat:
            tat.append('ohne-aa-variante')
        if neu != foot:
            s2 = s.replace(foot, neu, 1)
            changed.append(p)
            key = L + ':' + '+'.join(tat)
            stats[key] = stats.get(key, 0) + 1
            if not check:
                open(path, 'w', encoding='utf-8').write(s2)
        else:
            stats[L + ':unveraendert'] = stats.get(L + ':unveraendert', 0) + 1
    for k in sorted(stats):
        if 'unveraendert' in k:
            continue
        print('%-22s %d' % (k, stats[k]))
    print('%s: %d Seiten' % ('WUERDE-AENDERN' if check else 'GEAENDERT', len(changed)))
    for p in changed[:6]:
        print('   ', p)


if __name__ == '__main__':
    main()
