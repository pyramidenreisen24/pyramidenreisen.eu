#!/usr/bin/env python3
"""Baut die Buchungsanfrage auf den deutschen Tourseiten neu auf:
Datum, Erwachsene, Kinder, Hotel, Gruppe ab 6, Preis live aus den Preisen
der Seite. Es wird nichts berechnet und nichts automatisch bestaetigt."""
import re, os, sys, glob, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
MARK = '<!-- buchung:v2 -->'
STYLE = '<style>\n.booking-request form.tr-form{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin-top:8px}\n.booking-request label{display:flex;flex-direction:column;font-size:14px;color:#33566f;gap:4px}\n.booking-request input[type=date],.booking-request input[type=number],.booking-request input[type=text]{padding:9px 10px;border:1px solid #cddced;border-radius:8px;font:inherit;background:#fff;color:#12324f}\n.booking-request .gruppe-zeile{flex-direction:row;align-items:center;gap:8px;grid-column:1/-1;font-size:14px;color:#33566f}\n.booking-request .gruppe-zeile input{width:18px;height:18px}\n.booking-request .preis-live{grid-column:1/-1;margin:2px 0 0;font-weight:600;color:#0b3a5a}\n.booking-request button{grid-column:1/-1;margin-top:4px;padding:13px 18px;border:0;border-radius:10px;background:#25D366;color:#fff;font-weight:bold;font-size:16px;cursor:pointer}\n.booking-request button:hover{background:#1ebe5a}\n@media(max-width:600px){.booking-request form.tr-form{grid-template-columns:1fr}}\n</style>\n'

def preis_daten(h):
    preis = None
    for blk in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', h):
        try: d = json.loads(blk)
        except Exception: continue
        for o in (d if isinstance(d, list) else [d]):
            if isinstance(o, dict) and o.get('@type') == 'TouristTrip':
                off = o.get('offers') or {}
                if isinstance(off, list): off = off[0]
                v = off.get('price') or off.get('lowPrice')
                if v is not None:
                    try: preis = float(str(v).replace(',', '.'))
                    except ValueError: pass
    if preis is None:
        m = re.search(r'ab (\d[\d.,]*) ?€', h)
        if m: preis = float(m.group(1).replace('.', '').replace(',', '.'))
    einheit = 'person'
    b = re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)
    b = re.sub(r'(?s)<[^>]+>', ' ', b)
    if preis is not None:
        pv = ('%g' % preis).replace('.', ',')
        m = re.search(r'ab ' + re.escape(pv) + r' ?€\s*pro (?:Boot|Fahrzeug|Gruppe)', b)
        if m: einheit = 'boot'
    m = re.search(r'(\d[\d.,]*) ?€\s*pro Kind', h)
    kind = None
    if m: kind = float(m.group(1).replace('.', '').replace(',', '.'))
    return preis, einheit, kind

def baue(h):
    preis, einheit, kind = preis_daten(h)
    if preis is None: return None
    tour = re.search(r'(?is)<title[^>]*>(.*?)</title>', h)
    tour = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', tour.group(1))).split('|')[0].strip() if tour else ''
    attrs = 'data-preis="%g" data-einheit="%s"' % (preis, einheit)
    if kind: attrs += ' data-kind="%g"' % kind
    attrs += ' data-tour="%s"' % tour.replace('"', '')
    block = (MARK + '\n<div class="card booking-request">\n<h2>Buchungsanfrage</h2>\n'
      '<p>Datum, Personenzahl und Hotel genügen. Sie sehen hier den Preis, der auf dieser Seite steht; '
      'bestätigt wird er von uns zusammen mit der Abholzeit. Der Knopf öffnet WhatsApp mit Ihrer Anfrage, '
      'abgeschickt wird sie erst mit dem Senden dort. Gebucht wird nichts automatisch, und bezahlt wird erst vor Ort.</p>\n'
      '<form class="tr-form" ' + attrs + '>\n'
      '<label>Datum<input type="date" name="datum" required></label>\n'
      '<label>Erwachsene<input type="number" name="erwachsene" min="1" max="20" value="2" required></label>\n'
      '<label>Kinder<input type="number" name="kinder" min="0" max="10" value="0"></label>\n'
      '<label>Hotel oder Abholort<input type="text" name="hotel" placeholder="Hotel in Hurghada, Marsa Alam oder Abholort" required></label>\n'
      '<label class="gruppe-zeile"><input type="checkbox" name="gruppe"> Gruppe ab 6 Personen</label>\n'
      '<p class="preis-live" aria-live="polite"></p>\n'
      '<button type="submit">Anfrage per WhatsApp senden</button>\n</form>\n</div>\n' + STYLE)
    return block

def main():
    ziel = sys.argv[1:] or [f for f in glob.glob('*.html')]
    n = 0
    for f in ziel:
        h = open(f, encoding='utf-8', errors='replace').read()
        if 'booking-request' not in h: continue
        if f.startswith('paket-'):
            continue  # Pakete haben eigene Preislogik (pro Person, pro Paar)
        neu = baue(h)
        if not neu:
            print('KEIN PREIS:', f, file=sys.stderr); continue
        if MARK in h:
            h2 = re.sub(r'(?s)' + re.escape(MARK) + r'.*?</div>\s*', neu, h, count=1)
        else:
            m = re.search(r'(?s)<div class="card booking-request">.*?</form>\s*</div>', h)
            if not m:
                print('FORM NICHT GEFUNDEN:', f, file=sys.stderr); continue
            h2 = h[:m.start()] + neu + h[m.end():]
        if '<script src="/buchung.js"' not in h2:
            h2 = h2.replace('</body>', '<script src="/buchung.js" defer></script>\n</body>', 1)
        open(f, 'w', encoding='utf-8').write(h2); n += 1
    print('Seiten mit neuer Buchungsanfrage:', n)

if __name__ == '__main__':
    main()
