#!/usr/bin/env python3
"""Sprachleiste eindeutig machen: je Sprache genau ein Eintrag.

Ursache der Doppelungen: eine aeltere Leiste hatte fuer eine Sprache noch den
Hub (/hu/, /nl/) oder die Planungsseite stehen, ein spaeterer Lauf hat den
richtigen Seitenverweis an das Ende gehaengt, statt den alten zu ersetzen.
sprach_seiten.py kopiert solche Leisten auf die Uebersetzungen, deshalb stand
der Fehler auf vier Seiten.

Regel: je Sprache gewinnt der Seitenverweis aus <link rel="alternate">,
sonst der letzte Eintrag, der kein Hub ist, sonst der Hub.
"""
import re, glob, sys

REIHEN = ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']
HUBS = {'de': '/', 'en': '/en/', 'fr': '/fr/', 'hu': '/hu/', 'nl': '/nl/', 'pl': '/pl/', 'ro': '/ro/', 'sv': '/sv/'}


def alternates(s):
    out = {}
    for l, u in re.findall(r'<link rel="alternate" hreflang="([a-z]{2})" href="https://pyramidenreisen\.eu([^"]*)">', s):
        out.setdefault(l, u or '/')
    return out


def dedupe(f, apply=False):
    s = open(f, encoding='utf-8', errors='replace').read()
    nav = re.search(r'<nav class="tr-langbar"[^>]*><div class="tr-langbar-in">(.*?)</div></nav>', s, re.S)
    if not nav:
        return False
    links = re.findall(r'<a href="([^"]+)" hreflang="([a-z-]+)"[^>]*>([A-Z]+)</a>', nav.group(1))
    codes = [l for _, l, _ in links]
    if len(codes) == len(set(codes)):
        return False
    alt = alternates(s)
    cur = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    cur = cur.group(1).lower()[:2] if cur else ''
    best = {}
    for href, code, label in links:
        if code in alt and href == alt[code]:
            best[code] = href
        elif code not in best:
            best[code] = href
        elif best[code] in (HUBS.get(code),) and href not in (HUBS.get(code),):
            best[code] = href
    label = {l: lb for _, l, lb in links}
    teile = []
    for code in [c for c in REIHEN if c in best] + [c for c in best if c not in REIHEN]:
        a = ' aria-current="true"' if code == cur else ''
        teile.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (best[code], code, code, a, label[code]))
    neue_nav = nav.group(0).replace(nav.group(1), ''.join(teile))
    neu = s.replace(nav.group(0), neue_nav, 1)
    if apply and neu != s:
        open(f, 'w', encoding='utf-8').write(neu)
    return True


if __name__ == '__main__':
    apply = '--apply' in sys.argv
    n = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('_build') or f.startswith('_internal'):
            continue
        if dedupe(f, apply):
            n += 1
            print(('geschrieben: ' if apply else 'waere geaendert: ') + f)
    print('Seiten mit doppelten Sprachen:', n)
