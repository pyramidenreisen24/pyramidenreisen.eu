#!/usr/bin/env python3
"""Widerspruchspruefung: vergleicht wiederkehrende Fakten ueber alle Seiten.
Meldet Seiten, die von der festgelegten Fassung abweichen. Aendert nichts.
Aufruf: python3 _build/consistency.py [--json]
"""
import re, os, sys, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ('_build/', '_internal/')
WA_OK = {'201026134719', '201281758065'}

def pages():
    for f in glob.glob(ROOT + '/**/*.html', recursive=True):
        p = os.path.relpath(f, ROOT).replace(os.sep, '/')
        if p.startswith(SKIP): continue
        yield p

def text(p):
    t = open(os.path.join(ROOT, p), encoding='utf-8', errors='ignore').read()
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', t, flags=re.S)
    # Blockende als Satzgrenze, damit Navigation und Fliesstext nicht verschmelzen
    t = re.sub(r'</(p|li|div|h[1-6]|td|th|details|summary|section|article)>|<br\s*/?>', '. ', t, flags=re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)

def main():
    issues = []
    for p in pages():
        t = open(os.path.join(ROOT, p), encoding='utf-8', errors='ignore').read()
        if re.search(r'http-equiv=["\']?refresh', t, re.I): continue
        x = text(p)
        # 1) Erreichbarkeit: kein Zeitfenster mehr, nur rund um die Uhr
        for m in re.finditer(r'(erreichbar|Erreichbarkeit|Reachable|reachable|non-stop|zilnic)[^.]{0,60}?(\d{1,2}[:.]\d{2})[^.]{0,40}?(\d{1,2}[:.]\d{2})', x):
            # Oeffnungszeiten Dritter sind kein Widerspruch zu unseren
            ctx = x[max(0, m.start()-140):m.end()+60]
            if re.search(r'laut|deren|ihrer Seite|auf ihrer|Quelle|zitiert', ctx, re.I): continue
            issues.append((p, 'Kontaktzeiten', m.group(0)[:110]))
        # 2) Lizenznummer
        for m in re.finditer(r'\b(Lizenz|Licen[țt]a|Licence|License)\b[^.]{0,30}?(\d{3,5})', x):
            if m.group(2) != '2466':
                issues.append((p, 'Lizenznummer', m.group(0)[:110]))
        # 3) Zahlungssatz
        if re.search(r'Zahlung vor Ort|Bezahlt wird vor Ort|Payment on site|Plata la fa|Betaling ter plaatse|Betalning p[åa] plats|Fizet[ée]s a helysz', x):
            # Bedeutung statt Wortlaut: jede Sprache darf den Satz anders formulieren.
            if not re.search(r'keine Vorauszahlung|ohne Vorauszahlung|keine Anzahlung|ohne Anzahlung|Anzahlung[^.]{0,30}(nicht|keine)|no prepayment|no deposit|no advance payment|f[ăa]r[ăa] avans|f[ăa]r[ăa] plat[ăa] [îi]n avans|fara avans|aucun acompte|sans acompte|geen vooruitbetaling|geen aanbetaling|zonder aanbetaling|ingen f[öo]rskottsbetalning|utan f[öo]rskott|bez zaliczki|bez zadatku|el[őo]leg n[ée]lk[üu]l|nincs el[őo]leg', x, re.I):
                issues.append((p, 'Zahlungssatz', 'Zahlung genannt, aber ohne "Keine Vorauszahlung"'))
        # 4) Stornofrist
        for s in re.split(r'(?<=[.!?])\s+', x):
            if re.search(r'Stornier|stornier|cancel|annul|anulare', s, re.I):
                # Entscheidend ist die Grenze fuer die kostenlose Stornierung, nicht jede Zahl im Satz
                frei = re.search(r'(kostenlos|kostenfrei|gratis|free|gratuit|gratuitement)[^.]{0,60}?(\d{1,3})\s*(?:Stunden|Std|hours|h)\b', s, re.I)
                if re.search(r'zwischen 48 und 24|24 bis 48|48 und 24|between 48 and 24', s, re.I):
                    continue
                if frei:
                    if frei.group(2) != '48':
                        issues.append((p, 'Stornofrist', s[:110]))
                elif not re.search(r'\b48\b', s):
                    for m in re.finditer(r'(\d{1,3})\s*(?:Stunden|Std|hours|h)\b', s, re.I):
                        if m.group(1) != '48':
                            issues.append((p, 'Stornofrist', s[:110]))
                            break
        # 5) Quad-Preis: 2-Stunden-Quad ab Hurghada = 25 (Safari-Seiten: 30 laut /preise.html)
        if re.search(r'quad', p, re.I) and not re.search(r'makadi|marsa|privat|safari|szafari', p, re.I):
            dp = re.search(r'class="tr-form"[^>]*data-preis="([\d.,]+)"[^>]*data-einheit="([^"]*)"', t)
            if dp and dp.group(2) != 'gruppe' and float(dp.group(1).replace(',', '.')) != 25:
                issues.append((p, 'Quad-Preis', 'data-preis=%s pro %s, erwartet 25 pro Person' % (dp.group(1), dp.group(2))))
        # 6) WhatsApp-Nummern
        for m in re.finditer(r'wa\.me/(\d{6,15})', t):
            if m.group(1) not in WA_OK:
                issues.append((p, 'WhatsApp-Nummer', m.group(1)))
        # 7) Markenname: Tünnes Reisen ist seit 24.12.2026 eine Marke von Pyramiden Reisen EU,
        #    erlaubt nur im Impressum (Markenordnung) und im Header-Logo.
        if re.search(r'T[üu]nnes', x) and p != 'impressum.html' and 'tr-brandbar' not in t:
            issues.append((p, 'Markenname', 'Tünnes ausserhalb von Impressum und Logo'))
    if '--json' in sys.argv:
        print(json.dumps(issues, ensure_ascii=False, indent=1)); return
    from collections import Counter
    c = Counter(k for _, k, _ in issues)
    print('Seiten geprueft. Abweichungen: %d' % len(issues))
    for k, v in c.most_common():
        print('  %-18s %d' % (k, v))
    for p, k, d in issues[:40]:
        print('   %-40s %-18s %s' % (p, k, d))

if __name__ == '__main__':
    main()
