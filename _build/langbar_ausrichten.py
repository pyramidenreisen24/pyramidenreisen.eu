#!/usr/bin/env python3
"""Sprachleiste an die hreflang-Verweise der Seite angleichen.

Quelle ist ausschliesslich, was die Seite selbst als Uebersetzung ankuendigt
(<link rel="alternate" hreflang=...>). Gibt es fuer eine Sprache keinen
Verweis, bleibt der Eintrag stehen - zeigt er aber auf eine Planungsseite,
wird er auf den Sprach-Hub gesetzt, damit der Umschalter nicht ohne Ansage
auf einer anderen Seite landet. Es werden keine Eintraege erfunden und keine
Uebersetzungen angelegt.

Aufruf: python3 _build/langbar_ausrichten.py [--apply]
"""
import re, glob, sys

HUBS = {'de': '/', 'en': '/en/', 'fr': '/fr/', 'hu': '/hu/', 'nl': '/nl/', 'pl': '/pl/', 'ro': '/ro/', 'sv': '/sv/'}
REIHEN = ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']
PLAN = {'/hurghada-ausfluege.html', '/en/hurghada-excursions.html', '/nl/excursies-hurghada-keuze.html',
        '/fr/excursions-hurghada-choisir.html', '/hu/hurgadai-kirandulas-valasztas.html',
        '/sv/valja-utflykt-hurghada.html', '/pl/jaka-wycieczka-hurghada.html', '/ro/ce-excursie-hurghada.html'}
NAV = re.compile(r'(<nav class="tr-langbar"[^>]*><div class="tr-langbar-in">)(.*?)(</div></nav>)', re.S)
LINK = re.compile(r'<a href="([^"]+)" hreflang="([a-z-]+)"[^>]*>([A-Z]+)</a>')


def alternates(s):
    out = {}
    for l, u in re.findall(r'<link rel="alternate" hreflang="([a-z]{2})" href="https://pyramidenreisen\.eu([^"]*)">', s):
        out.setdefault(l, u or '/')
    return out


def ausrichten(s):
    nav = NAV.search(s)
    if not nav:
        return s, []
    alt = alternates(s)
    if not alt:
        return s, []
    links = LINK.findall(nav.group(2))
    if not links:
        return s, []
    je = {}
    for href, code, label in links:
        if code in alt:
            ziel = alt[code]
        elif href in PLAN and href != HUBS.get(code):
            ziel = HUBS.get(code, href)
        else:
            ziel = href
        je.setdefault(code, (ziel, label))
    teile = []
    for code in [c for c in REIHEN if c in je] + [c for c in je if c not in REIHEN]:
        ziel, label = je[code]
        teile.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>'
                     % (ziel, code, code, ' aria-current="true"' if code == re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s).group(1).lower()[:2] else '', label))
    neu = nav.group(1) + ''.join(teile) + nav.group(3)
    geaendert = [l for l in je if l in alt and dict((c, h) for h, c, _ in links).get(l) != je[l][0]]
    geaendert += [l for l in je if l not in alt and dict((c, h) for h, c, _ in links).get(l) in PLAN and je[l][0] != dict((c, h) for h, c, _ in links).get(l)]
    return s.replace(nav.group(0), neu, 1), geaendert


if __name__ == '__main__':
    apply = '--apply' in sys.argv
    seiten = 0
    eintraege = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('_build') or f.startswith('_internal'):
            continue
        s = open(f, encoding='utf-8', errors='replace').read()
        neu, ch = ausrichten(s)
        if neu != s:
            seiten += 1
            eintraege += len(ch)
            if apply:
                open(f, 'w', encoding='utf-8').write(neu)
    print(('GESCHRIEBEN ' if apply else 'TROCKENLAUF ') + 'Seiten: %d, geaenderte Eintraege: %d' % (seiten, eintraege))
