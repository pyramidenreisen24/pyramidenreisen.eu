#!/usr/bin/env python3
"""Tourseiten auf die Gliederung der Luxor-Seite bringen (nur Form, keine neuen Fakten).

Pro Seite: Ablaufkarte nach oben (hinter Kopf/Steckbrief), Satz zur Abholzeit in den Ablauf,
Preiszeile aus der eigenen Buchungskarte in die Preiskarte, CTA-Karte vor die Galerie.
Idempotent: was schon passt, bleibt unangetastet.

    python3 _build/luxor_niveau.py                      # Trockenlauf
    python3 _build/luxor_niveau.py --apply              # schreibt
    python3 _build/luxor_niveau.py --apply --page pferde-reiten-hurghada.html
"""
import re
import sys

TOK = re.compile(r'<div\b[^>]*>|</div>')
MARK = '<!-- luxor-niveau:v1 -->'
SATZ = 'Die genaue Abholzeit bestätigen wir bei der Buchung.'

SEITEN = {
    'quad-ausflug-makadi-bay-vormittag-wueste.html': dict(
        ablauf='So läuft der Tag ab', anker='<div class="card hero">',
        galerie='Bilder von der Quad Tour', preis='Preise'),
    'pferde-reiten-hurghada.html': dict(
        ablauf='So läuft es ab', anker='<div class="facts">',
        galerie='Bilder: Reiten in Hurghada', preis='Preis'),
    'hammam-massage-und-spa/index.html': dict(
        ablauf='Der Weg durch den Tag', anker='<div class="cta-box">',
        galerie='Bilder: Hammam &amp; Spa', preis=None),
    'orange-bay-hurghada.html': dict(
        ablauf='So läuft der Tag ab', anker='<div class="card hero">',
        galerie='Bilder von dieser Tour', preis=None),
    'mahmya-insel-hurghada.html': dict(
        ablauf='So läuft der Tag ab', anker='<div class="card hero">',
        galerie='Bilder von dieser Tour', preis='Preis'),
    'giftun-speedboot.html': dict(
        ablauf='So läuft der Tag ab', anker='<div class="card hero">',
        galerie=None, preis=None),
    'pyramidenausflug.html': dict(
        ablauf='Der Tag in Kairo, Schritt für Schritt', anker='<div class="card hero">',
        galerie='Bilder', preis=None),
}


def element_ende(s, start):
    """Endindex (nach </div>) des div-Elements, das bei start beginnt."""
    depth = 0
    for t in TOK.finditer(s, start):
        if t.group(0).startswith('</'):
            depth -= 1
            if depth == 0:
                return t.end()
        else:
            depth += 1
    return None


def karte_um(s, h2):
    """Spanne der Karte, die die Ueberschrift h2 enthaelt."""
    m = re.search(r'<h2[^>]*>\s*' + re.escape(h2), s)
    if not m:
        return None
    # rueckwaerts zur naechsten Karten-Oeffnung
    o = s.rfind('<div class="card', 0, m.start())
    if o < 0:
        return None
    return o, element_ende(s, o)


def satz_einfuegen(s, h2):
    m = re.search(r'(<h2[^>]*>\s*' + re.escape(h2) + r'\s*</h2>\s*<p>.*?</p>)', s, re.S)
    if not m:
        return s, None
    abschnitt = s[m.start():m.start() + 2500]
    # schon vorhanden? (auch in anderer Formulierung)
    if re.search(r'abholzeit', abschnitt, re.I):
        return s, None
    # Seite nennt bereits Uhrzeiten -> kein Satz noetig
    if re.search(r'\b\d{1,2}[:.]\d{2}\b', abschnitt):
        return s, None
    return s[:m.end()] + '\n<p>' + SATZ + '</p>' + s[m.end():], 'Abholzeit-Satz'


def preiszeile(s, h2):
    if not h2:
        return s, None
    m = re.search(r'<p class="br-preis">.*?</p>', s, re.S)
    if not m:
        return s, None
    zeile = m.group(0)
    mm = re.search(r'<h2[^>]*>\s*' + re.escape(h2) + r'\s*</h2>', s)
    if not mm:
        return s, None
    if s[mm.end():mm.end() + 400].find('br-preis') >= 0:
        return s, None
    return s[:mm.end()] + '\n' + zeile + s[mm.end():], 'Preiszeile'


def cta_vor_galerie(s, h2):
    if not h2:
        return s, None
    k = karte_um(s, h2)
    if not k:
        return s, None
    davor = s[max(0, k[0] - 500):k[0]]
    if 'cta-box' in davor:
        return s, None
    m = re.search(r'<a class="cta-wa" href="([^"]+)"', s)
    if not m:
        return s, None
    cta = ('<div class="card"><div class="cta-box"><p class="tr-trust-lead">Deutschsprachige Betreuung, '
           'Zahlung vor Ort, keine Anzahlung.</p><a class="cta-wa" href="%s" target="_blank" '
           'rel="noopener noreferrer">Unverbindlich anfragen</a></div></div>' % m.group(1))
    return s[:k[0]] + cta + '\n' + s[k[0]:], 'CTA vor Galerie'


def ablauf_nach_oben(s, h2, anker):
    k = karte_um(s, h2)
    a = s.find(anker)
    if not k or a < 0 or a > k[0]:
        return s, None
    anker_ende = element_ende(s, a)
    if not anker_ende or anker_ende > k[0]:
        return s, None
    if k[0] - anker_ende < 400:      # steht schon oben
        return s, None
    karte = s[k[0]:k[1]]
    rest = s[:k[0]] + s[k[1]:]
    return rest[:anker_ende] + '\n' + karte + rest[anker_ende:], 'Ablauf nach oben'



# --- Sonderfaelle, die sich nicht generisch beschreiben lassen -------------

def orange_bay_teilen(s):
    """'Was Orange Bay ist' aus der Ablaufkarte herausziehen, eigener Abschnitt davor."""
    if '<!-- orange-bay-teilen:v1 -->' in s:
        return s, None
    m = re.search(r'<h3>\s*Was Orange Bay ist\s*</h3>', s)
    if not m:
        return s, None
    nxt = re.search(r'<h3>', s[m.end():])
    if not nxt:
        return s, None
    block = s[m.start():m.end() + nxt.start()].strip()
    inner = re.sub(r'^<h3>\s*Was Orange Bay ist\s*</h3>', '', block).strip()
    karte = '<div class="card"><h2>Was Orange Bay ist</h2>' + inner + '</div>\n'
    # Ablaufkarte finden (enthaelt das h3)
    o = s.rfind('<div class="card', 0, m.start())
    if o < 0:
        return s, None
    s2 = s[:m.start()] + s[m.end() + nxt.start():]      # h3-Block aus der Karte entfernen
    o2 = s2.rfind('<div class="card', 0, o)
    return s2[:o] + '<!-- orange-bay-teilen:v1 -->\n' + karte + s2[o:], 'Was Orange Bay ist als eigener Abschnitt'


def giftun_zeitplan(s):
    """Zeitplan fuer giftun-speedboot.html aus dem, was die Seite selbst sagt."""
    if '<!-- giftun-zeitplan:v1 -->' in s:
        return s, None
    if 'So läuft der Tag ab' in s:
        return s, None
    karte = (
        '<!-- giftun-zeitplan:v1 -->\n'
        '<div class="card">\n<h2>So läuft der Tag ab</h2>\n'
        '<p>Die Tour dauert 7 bis 8 Stunden. Die genaue Abholzeit bestätigen wir bei der Buchung.</p>\n'
        '<ol>\n'
        '<li><b>Abholung am Hotel</b> – die Hotelabholung ist im Preis enthalten.</li>\n'
        '<li><b>Fahrt zur Marina Hurghada</b> – dort wartet das Speedboot.</li>\n'
        '<li><b>Mit dem Speedboot zur Giftun Insel</b> – raus aus der Marina, rüber zum Riffgebiet.</li>\n'
        '<li><b>Giftun-Insel: Sandstrand und Riff</b> – Schnorchelausrüstung ist im Preis enthalten, '
        'Zeit am Strand und im Wasser nach Absprache.</li>\n'
        '<li><b>Rückfahrt</b> – zurück zur Marina und Transfer zum Hotel.</li>\n'
        '</ol>\n</div>\n')
    m = re.search(r'<div class="card hero[^"]*"', s)
    if not m:
        return s, None
    ende = element_ende(s, m.start())
    if not ende:
        return s, None
    return s[:ende] + '\n' + karte + s[ende:], 'Zeitplan gebaut'


def main():
    apply_ = '--apply' in sys.argv
    nur = None
    if '--page' in sys.argv:
        nur = sys.argv[sys.argv.index('--page') + 1]
    for pfad, cfg in SEITEN.items():
        if nur and pfad != nur:
            continue
        s = open(pfad, encoding='utf-8').read()
        orig = s
        meldungen = []
        if pfad == 'giftun-speedboot.html':
            s, msg = giftun_zeitplan(s)
            if msg:
                meldungen.append(msg)
        if MARK not in s:
            for fn, arg in ((satz_einfuegen, cfg['ablauf']), (preiszeile, cfg['preis']),
                            (cta_vor_galerie, cfg['galerie']),
                            (ablauf_nach_oben, (cfg['ablauf'], cfg['anker']))):
                s, msg = fn(s, arg) if not isinstance(arg, tuple) else fn(s, *arg)
                if msg:
                    meldungen.append(msg)
        # Orange Bay zuletzt: der neue Abschnitt soll direkt vor der Ablaufkarte stehen,
        # nachdem die Ablaufkarte nach oben gewandert ist
        if pfad == 'orange-bay-hurghada.html':
            s, msg = orange_bay_teilen(s)
            if msg:
                meldungen.append(msg)
        if s != orig and MARK not in s:
            s = s.replace('<main', MARK + '\n<main', 1)
        bilanz = s.count('<div') - s.count('</div>')
        print('%-52s %-42s Bilanz %d' % (pfad, ', '.join(meldungen) or 'nichts zu tun', bilanz))
        if apply_ and s != orig and bilanz == 0:
            open(pfad, 'w', encoding='utf-8').write(s)
    print('FERTIG' if apply_ else 'TROCKENLAUF')


if __name__ == '__main__':
    main()
