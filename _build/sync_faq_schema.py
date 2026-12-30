#!/usr/bin/env python3
"""Gleicht die FAQPage-Auszeichnung (JSON-LD) an die sichtbaren FAQ-Karten an.

Was es tut: sucht je Seite die FAQ-Karte (Ueberschrift in acht Sprachen), liest die
sichtbaren Fragen und Antworten und schreibt sie in den FAQPage-Knoten des JSON-LD.
Es aendert ausschliesslich JSON-LD, keine sichtbare Zeile. Seiten ohne FAQPage-Knoten
werden nicht angefasst - es legt also kein neues Schema an.

Idempotent: ein zweiter Lauf meldet 0 Aenderungen.

Aufruf im Repo-Root:
    python3 _build/sync_faq_schema.py            # Trockenlauf, nennt nur die Zahl
    python3 _build/sync_faq_schema.py --apply    # schreibt, danach Selbstpruefung
"""
import json, os, re, sys

APPLY = '--apply' in sys.argv
FAQRX = re.compile(r'<h2[^>]*>([^<]*(?:Häufige Fragen|Frequently asked|Questions fréquentes|'
                   r'Veelgestelde|Gyakori|Vanliga frågor|Częste pytania|Întrebări frecvente)[^<]*)</h2>', re.I)


def karten_ende(h, start):
    """Ende der Karte, in der start liegt: ueber die div-Verschachtelung zaehlen."""
    tiefe = 0
    for m in re.finditer(r'<div\b|</div>', h[start:]):
        if m.group(0) == '</div>':
            tiefe -= 1
            if tiefe == 0:
                return start + m.end()
        else:
            tiefe += 1
    return len(h)


def sichtbar(h):
    m = FAQRX.search(h)
    if not m:
        return []
    kstart = h.rfind('<div class="card', 0, m.start())
    end = karten_ende(h, kstart) if kstart > 0 else h.find('</main>', m.end())
    seg = h[m.start():end]
    out = []
    for d in re.finditer(r'<details[^>]*>\s*<summary>([^<]+)</summary>\s*(.*?)</details>', seg, re.S):
        q = re.sub(r'\s+', ' ', d.group(1)).strip()
        a = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', d.group(2))).strip()
        if q and a:
            out.append((q, a))
    return out


def seiten():
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if f.endswith('.html'):
                yield os.path.join(root, f)


def main():
    geaendert = 0
    probleme = []
    for p in seiten():
        h = open(p, encoding='utf-8').read()
        if 'FAQPage' not in h:
            continue
        vis = sichtbar(h)
        if not vis:
            continue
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
            if [q['name'] for q in ziel.get('mainEntity', [])] == [q['name'] for q in main_entity]:
                break
            ziel['mainEntity'] = main_entity
            h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False) + h[m.end(2):]
            if APPLY:
                open(p, 'w', encoding='utf-8').write(h)
            geaendert += 1
            break
    print(('waeren geaendert' if not APPLY else 'geaendert'), geaendert)
    if APPLY:
        offen = 0
        for p in seiten():
            h = open(p, encoding='utf-8').read()
            if 'FAQPage' not in h:
                continue
            vis = [q for q, _ in sichtbar(h)]
            if not vis:
                continue
            for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
                try:
                    d = json.loads(b)
                except Exception:
                    probleme.append((p, 'JSON nicht lesbar'))
                    continue
                for k in (d.get('@graph') if isinstance(d, dict) and '@graph' in d else [d]):
                    if isinstance(k, dict) and k.get('@type') == 'FAQPage':
                        if [q['name'] for q in k.get('mainEntity', [])] != vis:
                            offen += 1
        print('nach dem Lauf noch abweichend:', offen)
        print('JSON-Probleme:', len(probleme))
        for x in probleme[:5]:
            print(' ', x)


if __name__ == '__main__':
    main()
