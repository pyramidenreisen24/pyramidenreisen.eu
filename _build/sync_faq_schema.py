#!/usr/bin/env python3
"""Gleicht die FAQPage-Auszeichnung an die sichtbaren FAQ an. Aendert nur JSON-LD.

Aufruf im Repo-Root:
    python3 _build/sync_faq_schema.py            # Trockenlauf
    python3 _build/sync_faq_schema.py --apply    # schreibt und prueft danach selbst

Das Skript liest die FAQ-Karte (Karte, in der die FAQ-Ueberschrift steht), sammelt
die Fragen aus <details><summary> oder, wenn es keine gibt, aus <h3> mit <p>, und
setzt genau diese Fragen in den FAQPage-Knoten der Seite. Sichtbarer Text wird
nicht angefasst. Idempotent: ein zweiter Lauf meldet 0 Aenderungen.
"""
import json
import os
import re
import sys

APPLY = '--apply' in sys.argv
SKIP_DIRS = {'_build', '_internal', '.git', 'node_modules'}
FAQ_HEADING = re.compile(
    r'<h2[^>]*>([^<]*(?:Häufige Fragen|Häufig gestellte|Frequently asked|Questions fréquentes|'
    r'Veelgestelde|Gyakori|Vanliga frågor|Częste pytania|Întrebări frecvente|\bFAQ\b)[^<]*)</h2>', re.I)


def umschliessende_karte(h, pos):
    """(start, ende) der innersten div, die pos enthaelt."""
    stapel, treffer = [], (0, len(h))
    for m in re.finditer(r'<div\b|</div>', h):
        if m.group(0) == '</div>':
            if stapel:
                start = stapel.pop()
                if start < pos < m.end():
                    treffer = (start, m.end())
        else:
            stapel.append(m.start())
    return treffer


def sichtbar(h):
    """Liste (frage, antwort) aus der FAQ-Karte."""
    m = FAQ_HEADING.search(h)
    if not m:
        return []
    _, ende = umschliessende_karte(h, m.start())
    seg = h[m.start():ende]
    out = []
    for d in re.finditer(r'<details[^>]*>\s*<summary>([^<]+)</summary>\s*(.*?)</details>', seg, re.S):
        q = re.sub(r'\s+', ' ', d.group(1)).strip()
        a = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', d.group(2))).strip()
        if q and a:
            out.append((q, a))
    if not out:
        for d in re.finditer(r'<h3[^>]*>([^<]+)</h3>\s*<p[^>]*>(.*?)</p>', seg, re.S):
            q = re.sub(r'\s+', ' ', d.group(1)).strip()
            a = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', d.group(2))).strip()
            if q and a:
                out.append((q, a))
    return out


def seiten():
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            if f.endswith('.html'):
                yield os.path.join(root, f)


def sync(p, schreiben=True):
    """Setzt den FAQPage-Knoten auf die sichtbaren Fragen. Rueckgabe: 0/1/2 (nein/ja/kein Knoten)."""
    h = open(p, encoding='utf-8').read()
    if 'FAQPage' not in h:
        return 0
    vis = sichtbar(h)
    if not vis:
        return 0
    main_entity = [{'@type': 'Question', 'name': q,
                    'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in vis]
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S):
        try:
            d = json.loads(m.group(2))
        except Exception:
            continue
        knoten = d.get('@graph') if isinstance(d, dict) and '@graph' in d else ([d] if isinstance(d, dict) else [])
        ziel = None
        for k in knoten:
            if isinstance(k, dict) and k.get('@type') == 'FAQPage':
                ziel = k
                break
        if ziel is None:
            continue
        if [q.get('name', '') for q in ziel.get('mainEntity', [])] == [q['name'] for q in main_entity]:
            return 0
        ziel['mainEntity'] = main_entity
        if schreiben:
            neu = h[:m.start(2)] + json.dumps(d, ensure_ascii=False) + h[m.end(2):]
            open(p, 'w', encoding='utf-8').write(neu)
        return 1
    return 0


def zaehle():
    offen = 0
    for p in seiten():
        if sync(p, schreiben=False):
            offen += 1
    return offen


def main():
    geaendert = 0
    for p in seiten():
        geaendert += sync(p, schreiben=APPLY)
    print(('waeren geaendert' if not APPLY else 'geaendert') + ': %d' % geaendert)
    if APPLY:
        rest = zaehle()
        print('nach dem Lauf noch abweichend: %d' % rest)
        return 0 if rest == 0 else 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
