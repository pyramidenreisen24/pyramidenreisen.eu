#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prueft das JSON-LD des ganzen Baums. Exit 1 bei Befunden.

Regeln (jede aus einem echten Fehler entstanden):
1. Je Seite hoechstens ein Marken-Knoten mit Feldern (Organization oder TravelAgency). Weitere nur als @id-Referenz.
2. Je Seite hoechstens eine BreadcrumbList.
3. TouristTrip darf mehrfach vorkommen, wenn es verschiedene Touren sind - aber
   kein Knoten darf auf eine andere Seite zeigen (@id fremder Seite = Vorlagenknoten).
4. WebSite.inLanguage muss die Sprache der Seite sein (html lang).
5. Kein deutscher Text im JSON-LD einer nicht-deutschen Seite. Die Wortliste meidet
   Woerter, die es in den Zielsprachen auch gibt (Hotel, Transfer, Ticket, inklusive),
   sonst schlaegt die Pruefung bei richtigen Uebersetzungen an und wird abgeschaltet.
"""
import glob, json, re, sys

DEUTSCH = re.compile(
    r"(?<![\wÄÖÜäöüß])("
    r"und|für|nicht|oder|auch|wird|werden|sind|Sie|Ihre|Ihnen|Abholung|Abholzeit|"
    r"Abfahrt|Dauer|Preis|Preise|Kinder|Erwachsene|zum|zur|beim|über|ohne|"
    r"können|müssen|sowie|zwischen|während|ganzjährig|täglich|morgens|abends|"
    r"Buchung|Anfrage|persönlich|Rückfahrt|Hinweise|Wichtig|Stunde|Stunden|Wüste|"
    r"Fahrt|Bootsfahrt|Abenteuer|Inseln|Hafen|Tage|Dünen|Schnorchelstopp|"
    r"Schnorchelgänge|Buchten|Mittagessen|Frühstück|Abendessen|Übungen|Theorie"
    r")(?![\wÄÖÜäöüß])")
TEXTFELDER = {'name', 'description', 'text', 'headline', 'alternateName', 'caption',
              'abstract', 'slogan', 'disambiguatingDescription', 'answerExplanation'}


def knoten(o, typ, acc):
    if isinstance(o, dict):
        if o.get('@type') == typ:
            acc.append(o)
        for v in o.values():
            knoten(v, typ, acc)
    elif isinstance(o, list):
        for v in o:
            knoten(v, typ, acc)


def texte(o, acc):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                if k in TEXTFELDER:
                    acc.append(v)
            else:
                texte(v, acc)
    elif isinstance(o, list):
        for v in o:
            texte(v, acc)


def main():
    befunde = []
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith(('_build/', 'images/', '_seo/', '_internal/')):
            continue
        s = open(f, encoding='utf-8', errors='ignore').read()
        m = re.search(r'<html[^>]*lang="([^"]+)"', s)
        lang = (m.group(1) if m else 'de').split('-')[0]
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        canon = canon.group(1) if canon else ''
        orgs, oben, crumbs, trips, websites = [], [], [], [], []
        for mm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                b = json.loads(mm.group(1))
            except ValueError:
                befunde.append((f, 'JSON-LD nicht parsebar'))
                continue
            for typ in ('Organization', 'TravelAgency'):
                gefunden = []
                knoten(b, typ, gefunden)
                orgs.extend(gefunden)
                if isinstance(b, dict):
                    if b.get('@type') == typ:
                        oben.append(b)
                    for x in b.get('@graph', []) if isinstance(b.get('@graph'), list) else []:
                        if isinstance(x, dict) and x.get('@type') == typ:
                            oben.append(x)
            knoten(b, 'BreadcrumbList', crumbs)
            knoten(b, 'TouristTrip', trips)
            knoten(b, 'WebSite', websites)
            if lang != 'de':
                acc = []
                texte(b, acc)
                for t in acc:
                    if t.startswith('http') or '.html' in t:
                        continue
                    if DEUTSCH.search(t):
                        befunde.append((f, 'deutscher Text im JSON-LD: %s' % t[:60]))
        # Nur Knoten auf oberster Ebene zaehlen (Blockwurzel oder direkt in @graph).
        # Ein Organization-Knoten, der in einem TouristTrip als Veranstalter steckt,
        # ist keine Doppelung: er beschreibt dort ein anderes Ding.
        # Sprachleiste: kein Knopf darf auf die Seite selbst zeigen und dabei eine
        # andere Sprache behaupten. Ein DE-Knopf auf einer englischen Seite, der
        # auf die englische Seite fuehrt, ist ein Knopf, der nichts tut.
        lb = re.search(r'<nav[^>]*class="[^"]*langbar[^"]*"[^>]*>(.*?)</nav>', s, re.S)
        if lb:
            for a in re.finditer(r'<a\s[^>]*>', lb.group(1)):
                tag = a.group(0)
                h = re.search(r'href="([^"]+)"', tag)
                hl = re.search(r'hreflang="([^"]+)"', tag)
                if not h or not hl:
                    continue
                ziel = h.group(1).replace('https://pyramidenreisen.eu', '').lstrip('/')
                if ziel in (f, f.replace('index.html', '')) and hl.group(1) != lang:
                    befunde.append((f, 'Sprachknopf %s zeigt auf die Seite selbst' % hl.group(1).upper()))
        voll = [o for o in oben if len([k for k in o if not k.startswith('@')]) > 2]
        if len(voll) > 1:
            befunde.append((f, '%d Marken-Knoten auf oberster Ebene' % len(voll)))
        if len(crumbs) > 1:
            befunde.append((f, '%d BreadcrumbList' % len(crumbs)))
        for t in trips:
            i = str(t.get('@id', ''))
            if i and canon and not i.startswith(canon):
                befunde.append((f, 'TouristTrip zeigt auf fremde Seite: %s' % i))
        for w in websites:
            if (w.get('inLanguage') or '').split('-')[0] != lang:
                befunde.append((f, 'WebSite.inLanguage %r, Seite ist %r' % (w.get('inLanguage'), lang)))
    for f, was in befunde[:40]:
        print('%-58s %s' % (f, was))
    print('Befunde: %d' % len(befunde))
    return 1 if befunde else 0


if __name__ == '__main__':
    sys.exit(main())
