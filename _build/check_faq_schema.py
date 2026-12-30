#!/usr/bin/env python3
"""Waechter: sichtbare FAQ und FAQPage-JSON-LD einer Seite muessen dasselbe sagen.

Google liest die strukturierten Daten, der Gast liest den sichtbaren Text. Laufen
beide auseinander, sagt die Seite etwas anderes als ihr Markup. Genau das ist in
diesem Baum 268-mal passiert: ein Skript hat "Was kostet die Tour für Kinder?" an
die sichtbare FAQ gehaengt und das Schema nicht mitgezogen.

Aufruf:
    python3 _build/check_faq_schema.py              # ganzer Baum
    python3 _build/check_faq_schema.py --changed    # nur Dateien, die sich gegen HEAD geaendert haben

Exit 0: keine Abweichung in der geprueften Menge.
Exit 1: mindestens eine Abweichung oder ein JSON-Fehler; das Protokoll nennt Seite,
Zahlen und die Fragen, die fehlen.

Das Skript schreibt nichts. Reparatur: python3 _build/sync_faq_schema.py --apply,
danach erneut pruefen.
"""
import json
import os
import re
import subprocess
import sys

SKIP_DIRS = {'_build', '_internal', '.git', 'node_modules'}
FAQ_HEADING = re.compile(
    r'<h2[^>]*>([^<]*(?:Häufige Fragen|Häufig gestellte|Frequently asked|Questions fréquentes|'
    r'Veelgestelde|Gyakori|Vanliga frågor|Częste pytania|Întrebări frecvente)[^<]*)</h2>', re.I)
DETAILS = re.compile(r'<details[^>]*>\s*<summary>([^<]+)</summary>', re.I)


def umschliessende_karte(h, pos):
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


def sichtbare_fragen(h):
    m = FAQ_HEADING.search(h)
    if not m:
        return []
    _, ende = umschliessende_karte(h, m.start())
    return [re.sub(r'\s+', ' ', q).strip() for q in DETAILS.findall(h[m.start():ende])]


def schema_fragen(h):
    fragen, fehler = None, []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            d = json.loads(block)
        except Exception as e:
            fehler.append(str(e))
            continue
        for k in (d.get('@graph') if isinstance(d, dict) and '@graph' in d else [d]):
            if isinstance(k, dict) and k.get('@type') == 'FAQPage' and fragen is None:
                fragen = [q.get('name', '') for q in k.get('mainEntity', [])]
    return fragen, fehler


def geaenderte_dateien():
    out = subprocess.run(['git', 'diff', '--name-only', 'HEAD'], capture_output=True, text=True).stdout.split()
    out += subprocess.run(['git', 'diff', '--name-only', '--cached'], capture_output=True, text=True).stdout.split()
    return sorted({f for f in out if f.endswith('.html') and os.path.exists(f)})


def alle_dateien():
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            if f.endswith('.html'):
                yield os.path.join(root, f)


def main():
    nur_geaendert = '--changed' in sys.argv
    dateien = geaenderte_dateien() if nur_geaendert else list(alle_dateien())
    abweichend, nur_schema, nur_sichtbar, kaputt = [], [], [], []
    for p in dateien:
        h = open(p, encoding='utf-8', errors='replace').read()
        if 'FAQPage' not in h and 'Häufige' not in h and 'Frequently' not in h:
            continue
        sichtbar = sichtbare_fragen(h)
        schema, fehler = schema_fragen(h)
        if fehler:
            kaputt.append((p, fehler[0]))
        if sichtbar and schema is None:
            nur_sichtbar.append((p, len(sichtbar)))
        elif schema is not None and not sichtbar:
            nur_schema.append((p, len(schema)))
        elif sichtbar and schema is not None and sichtbar != schema:
            abweichend.append((p, sichtbar, schema))
    print('geprueft:', len(dateien), 'Dateien' + (' (nur geaenderte)' if nur_geaendert else ''))
    for titel, liste in (('ABWEICHUNG', abweichend), ('NUR IM SCHEMA', nur_schema), ('NUR SICHTBAR', nur_sichtbar)):
        if liste:
            print('%s: %d Seiten' % (titel, len(liste)))
            for eintrag in liste[:10]:
                p = eintrag[0]
                if titel == 'ABWEICHUNG':
                    s, n = eintrag[1], eintrag[2]
                    fehlt = [q for q in s if q not in n]
                    print('  %s  sichtbar=%d schema=%d' % (p, len(s), len(n)))
                    for q in fehlt[:5]:
                        print('     fehlt im Schema:', q)
                else:
                    print('  %s  Fragen=%d' % (p, eintrag[1]))
            if len(liste) > 10:
                print('  ... und %d weitere' % (len(liste) - 10))
    if kaputt:
        print('JSON-FEHLER: %d' % len(kaputt))
        for p, msg in kaputt[:10]:
            print('  %s: %s' % (p, msg))
    if abweichend or nur_schema or nur_sichtbar or kaputt:
        print('Reparatur: python3 _build/sync_faq_schema.py --apply, dann erneut pruefen.')
        return 1
    print('OK: sichtbare FAQ und Schema stimmen ueberein.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
