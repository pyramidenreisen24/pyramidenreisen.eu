#!/usr/bin/env python3
"""FAQ-Auszeichnung auf den sichtbaren Text ziehen, Doppel entfernen.

Arbeitet in Durchgaengen: je Durchgang wird pro Seite hoechstens ein Knoten
angefasst und die Datei neu geschrieben. So koennen sich Positionen nicht
verschieben. Wiederholt, bis nichts mehr zu tun ist.
"""
import os
import re
import json
import sys


def paare(s):
    out = []
    for m in re.finditer(r'<details[^>]*>\s*<summary>([^<]+)</summary>\s*(.*?)</details>', s, re.S):
        frage = re.sub(r'\s+', ' ', m.group(1)).strip()
        antwort = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(2))).strip()
        if frage and antwort:
            out.append((frage, antwort))
    if out:
        return out
    start = None
    for m in re.finditer(r'<h2[^>]*>([^<]*(?:FAQ|Fragen|Questions|Vragen|Kérdések|Pytania|Întrebări|Frågor)[^<]*)</h2>', s, re.I):
        start = m.end()
        break
    if start is None:
        return out
    ende = s.find('</main>', start)
    abschnitt = s[start:ende if ende > 0 else len(s)]
    for m in re.finditer(r'<h3[^>]*>([^<]+)</h3>\s*(?:<p>(.*?)</p>)?', abschnitt, re.S):
        frage = re.sub(r'\s+', ' ', m.group(1)).strip()
        antwort = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(2) or '')).strip()
        if frage and antwort:
            out.append((frage, antwort))
    return out


def seiten():
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if f.endswith('.html'):
                yield os.path.join(root, f).lstrip('./')


def ein_schritt(p):
    """Fasst hoechstens einen FAQPage-Knoten an. Rueckgabe: (art, fragen_vorher, fragen_nachher)"""
    s = open(p, encoding='utf-8').read()
    if 'FAQPage' not in s:
        return None
    sichtbar = paare(s)
    sichtbar_norm = set(q.lower() for q, _ in sichtbar)
    treffer = []
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S):
        try:
            d = json.loads(m.group(2))
        except Exception:
            continue
        knoten = d.get('@graph') if isinstance(d, dict) and '@graph' in d else [d]
        liste = knoten if isinstance(knoten, list) else [knoten]
        for k in liste:
            if isinstance(k, dict) and k.get('@type') == 'FAQPage':
                treffer.append((m, d, liste, k))
    if not treffer:
        return None
    # Reihenfolge: 1. Doppelte entfernen, wenn ein Knoten schon passt.
    # 2. Sonst den ersten unpassenden Knoten neu bauen.
    passend = None
    for i, (m, d, liste, k) in enumerate(treffer):
        fragen = [re.sub(r'\s+', ' ', q.get('name', '')).strip() for q in k.get('mainEntity', [])]
        unpassend = [q for q in fragen if q.lower() not in sichtbar_norm]
        if not unpassend and sichtbar:
            passend = i
            break
    ziel = None
    if passend is not None and len(treffer) > 1:
        for i, t in enumerate(treffer):
            if i != passend:
                ziel = t
                break
        if ziel is not None:
            m, d, liste, k = ziel
            if isinstance(d, dict) and '@graph' in d:
                liste.remove(k)
                d['@graph'] = liste
                neu = s[:m.start(2)] + json.dumps(d, ensure_ascii=False) + s[m.end(2):]
            else:
                # der Block ist selbst die FAQPage: ganzen Block entfernen
                neu = s[:m.start(0)] + s[m.end(0):]
            open(p, 'w', encoding='utf-8').write(neu)
            return ('doppelt', 0, 0)
    for i, (m, d, liste, k) in enumerate(treffer):
        fragen = [re.sub(r'\s+', ' ', q.get('name', '')).strip() for q in k.get('mainEntity', [])]
        if [q for q in fragen if q.lower() not in sichtbar_norm]:
            ziel = (m, d, liste, k)
            break
    if ziel is None:
        return None
    m, d, liste, k = ziel
    vorher = len(k.get('mainEntity', []))
    if sichtbar:
        k['mainEntity'] = [{'@type': 'Question', 'name': q,
                            'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in sichtbar]
        art = 'gebaut'
    else:
        art = 'entfernt'
        if not (isinstance(d, dict) and '@graph' in d):
            neu = s[:m.start(0)] + s[m.end(0):]
            open(p, 'w', encoding='utf-8').write(neu)
            return (art, vorher, 0)
        liste.remove(k)
    if isinstance(d, dict) and '@graph' in d:
        d['@graph'] = liste
    elif isinstance(d, list):
        d = liste
    neu = s[:m.start(2)] + json.dumps(d, ensure_ascii=False) + s[m.end(2):]
    open(p, 'w', encoding='utf-8').write(neu)
    return (art, vorher, len(k.get('mainEntity', [])))


def main():
    apply = '--apply' in sys.argv
    if not apply:
        offen = 0
        for p in seiten():
            s = open(p, encoding='utf-8').read()
            if 'FAQPage' not in s:
                continue
            sichtbar_norm = set(q.lower() for q, _ in paare(s))
            for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
                try:
                    d = json.loads(block)
                except Exception:
                    continue
                knoten = d.get('@graph') if isinstance(d, dict) and '@graph' in d else [d]
                for k in (knoten if isinstance(knoten, list) else [knoten]):
                    if isinstance(k, dict) and k.get('@type') == 'FAQPage':
                        if [q for q in k.get('mainEntity', []) if q['name'].lower() not in sichtbar_norm]:
                            offen += 1
        print('offene Knoten:', offen, '| TROCKENLAUF')
        return
    zaehler = {'gebaut': 0, 'entfernt': 0, 'doppelt': 0}
    vorher = nachher = 0
    for durchgang in range(1, 8):
        aenderungen = 0
        for p in seiten():
            r = ein_schritt(p)
            if not r:
                continue
            art, v, n = r
            zaehler[art] += 1
            vorher += v
            nachher += n
            aenderungen += 1
        print('Durchgang %d: %d Aenderungen' % (durchgang, aenderungen))
        if aenderungen == 0:
            break
    print('gebaut:', zaehler['gebaut'], '| entfernt:', zaehler['entfernt'])
    print('Fragen vorher:', vorher, 'nachher:', nachher)


if __name__ == '__main__':
    main()
