#!/usr/bin/env python3
"""Buchungskasten ohne Formular: das Standardformular der jeweiligen Sprache einsetzen.

Nimmt das Formular einer Marsa-Alam-Referenzseite derselben Sprache, setzt nur
Preis und Tourname aus der Zielseite ein und laesst data-kind weg, wenn die
Zielseite keinen Kinderpreis nennt. Kein neues Formular, keine neuen Zahlen.
"""
import re, csv, sys

REF = {'DE': 'abu-dabbab-ab-marsa-alam.html',
       'EN': 'en/abu-dabbab-marsa-alam.html',
       'RO': 'ro/abu-dabbab-marsa-alam.html'}

def formular_und_style(pfad):
    s = open(pfad, encoding='utf-8').read()
    m = re.search(r'<form class="tr-form".*?</form>', s, re.S)
    if not m: sys.exit('kein Formular in ' + pfad)
    form = m.group(0)
    st = re.search(r'<style>\s*\.booking-request\{.*?</style>', s, re.S)
    return form, (st.group(0) if st else '')

def preis(seite):
    m = re.search(r'class="price-hero-amount"[^>]*>\s*(?:ab\s*)?([\d.]+)\s*€', seite)
    if m: return m.group(1).replace('.', '')
    m = re.search(r'data-preis="(\d+)"', seite)
    return m.group(1) if m else None

def main():
    zeilen = list(csv.DictReader(open('/downloads/buchungskasten-ohne-formular-8dd6fcfd.csv', encoding='utf-8')))
    refs = {sp: formular_und_style(p) for sp, p in REF.items()}
    ergebnis = []
    for z in zeilen:
        f, sp = z['seite'], z['sprache']
        s = open(f, encoding='utf-8').read()
        form, style = refs[sp]
        neu = form
        p = preis(s)
        neu = re.sub(r'data-preis="[^"]*"', 'data-preis="%s"' % p, neu) if p else re.sub(r'\s*data-preis="[^"]*"', '', neu)
        neu = re.sub(r'\s*data-kind="[^"]*"', '', neu)
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        titel = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h1.group(1))).strip() if h1 else ''
        neu = re.sub(r'data-tour="[^"]*"', 'data-tour="%s"' % titel.replace('"', '&quot;'), neu)
        # WhatsApp-Absatz im Kasten ersetzen
        i = s.find('class="card booking-request"')
        j = s.find('</div>', s.find('cta-wa', i))
        absatz = s.rfind('<p>', i, s.find('cta-wa', i))
        if i < 0 or absatz < 0:
            ergebnis.append((f, 'Kasten nicht gefunden', '-', '-', p, '-')); continue
        s2 = s[:absatz] + neu + style + s[s.find('</p>', s.find('cta-wa', i)) + 4:]
        # Ueberschrift
        h2 = re.search(r'(<div class="card booking-request">\s*<h2[^>]*>)(.*?)(</h2>)', s2, re.S)
        ueberschrift_alt = h2.group(2).strip() if h2 else ''
        ziel = {'DE': 'Buchungsanfrage', 'EN': 'Booking enquiry', 'RO': 'Cerere de rezervare'}[sp]
        if h2 and ueberschrift_alt != ziel:
            s2 = s2[:h2.start(2)] + ziel + s2[h2.end(2):]
        open(f, 'w', encoding='utf-8').write(s2)
        felder = len(re.findall(r'<(input|select|textarea)\b', neu))
        ergebnis.append((f, 'Formular eingesetzt', ueberschrift_alt + ' -> ' + ziel, felder, p or '-', 'ja'))
    print('%-52s %-24s %-34s %-7s %-6s %s' % ('Seite', 'Aktion', 'Ueberschrift', 'Felder', 'Preis', 'Formular'))
    for e in ergebnis:
        print('%-52s %-24s %-34s %-7s %-6s %s' % (e[0][:52], e[1][:24], e[2][:34], e[3], e[4], e[5]))

if __name__ == '__main__':
    main()
