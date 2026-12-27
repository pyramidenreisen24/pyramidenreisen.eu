#!/usr/bin/env python3
"""Baut die Buchungsanfrage auf den deutschen Tourseiten neu auf.

Fassung 3 (27.12.2026): Preiskopf mit Vertrauenszeilen, Formular mit Abholort,
Kinderalter und Nachricht, und auf breiten Bildschirmen eine Spalte rechts, in
der die Anfrage beim Scrollen stehen bleibt. Es wird nichts berechnet und
nichts automatisch bestaetigt; der Preis ist eine Schaetzung aus den Preisen
der Seite.

Aufruf:
    python3 build/buchung.py                # alle deutschen Seiten im Wurzelordner
    python3 build/buchung.py seite1.html ...  # nur diese Seiten
"""
import re, os, sys, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

MARK = '<!-- buchung:v3 -->'
ALT_MARK = '<!-- buchung:v2 -->'

ABHOLORTE = ['Hurghada', 'El Gouna', 'Makadi Bay', 'Sahl Hasheesh', 'Soma Bay',
             'Safaga', 'El Quseir', 'Marsa Alam', 'Port Ghalib', 'Luxor', 'Kairo',
             'Anderer Ort']

STYLE = """<style>
.booking-request{padding:18px 20px}
.booking-request h2{font-size:1.12rem;margin:0 0 4px}
.br-preis{margin:0;display:flex;align-items:baseline;gap:7px;flex-wrap:wrap}
.br-preis strong{font-size:1.85rem;line-height:1.05;color:#0b3a5a;font-weight:700}
.br-ab{font-size:.85rem;color:#33566f}
.br-einheit{font-size:.95rem;color:#33566f}
.br-kind{margin:2px 0 0;font-size:.9rem;color:#33566f}
.br-vertrauen{list-style:none;margin:10px 0 12px;padding:0;display:grid;gap:4px;font-size:.86rem;line-height:1.35;color:#33566f}
.br-vertrauen li{padding-left:19px;position:relative}
.br-vertrauen li::before{content:"\\2713";position:absolute;left:0;top:0;color:#1a7f4b;font-weight:700}
.booking-request form.tr-form{display:grid;grid-template-columns:1fr;gap:9px;margin-top:4px}
.booking-request .br-zwei{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.booking-request label{display:flex;flex-direction:column;font-size:13px;color:#33566f;gap:3px}
.booking-request input,.booking-request select,.booking-request textarea{padding:9px 10px;border:1px solid #cddced;border-radius:8px;font:inherit;font-size:15px;background:#fff;color:#12324f;width:100%;box-sizing:border-box}
.booking-request textarea{resize:vertical;min-height:56px}
.booking-request .date-hint{display:none}
.booking-request label[hidden]{display:none}
.booking-request .preis-live{margin:2px 0 0;font-weight:600;font-size:14px;color:#0b3a5a}
.booking-request button{margin-top:2px;padding:13px 18px;border:0;border-radius:10px;background:#25D366;color:#fff;font-weight:bold;font-size:16px;cursor:pointer}
.booking-request button:hover{background:#1ebe5a}
.booking-request .br-datenschutz{margin:0;font-size:12px;line-height:1.4;color:#5a7288}
@media(min-width:1001px){
  main.tour{max-width:1180px;display:grid;grid-template-columns:minmax(0,1fr) 366px;column-gap:34px;align-items:start}
  main.tour::before{content:"";grid-column:1/-1;grid-row:1;height:0}
  main.tour>nav{grid-column:1/-1;grid-row:1}
  main.tour>h1{grid-column:1/-1;grid-row:2}
  main.tour>.card.hero{grid-column:1;grid-row:3}
  main.tour>*{grid-column:1;min-width:0}
  main.tour>.booking-request{grid-column:2;grid-row:3/span 200;position:sticky;top:84px;align-self:start;box-sizing:border-box;max-height:calc(100vh - 120px);overflow:auto}
}
@media(max-width:1000px){
  main.tour{display:flex;flex-direction:column}
  main.tour>*{order:5}
  main.tour>nav{order:1}
  main.tour>h1{order:2}
  main.tour>.card.hero{order:3}
  main.tour>.booking-request{order:4;position:static;max-height:none}
}
</style>"""


def euro(v):
    s = ('%.2f' % v).rstrip('0').rstrip('.')
    return s.replace('.', ',') + ' €'


def preis_daten(h):
    preis = None
    for blk in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', h):
        try:
            d = json.loads(blk)
        except Exception:
            continue
        for o in (d if isinstance(d, list) else [d]):
            if isinstance(o, dict) and o.get('@type') == 'TouristTrip':
                off = o.get('offers') or {}
                if isinstance(off, list):
                    off = off[0]
                v = off.get('price') or off.get('lowPrice')
                if v is not None:
                    try:
                        preis = float(str(v).replace(',', '.'))
                    except ValueError:
                        pass
    if preis is None:
        m = re.search(r'ab (\d[\d.,]*) ?€', h)
        if m:
            preis = float(m.group(1).replace('.', '').replace(',', '.'))
    einheit = 'person'
    b = re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)
    b = re.sub(r'(?s)<[^>]+>', ' ', b)
    if preis is not None:
        pv = ('%g' % preis).replace('.', ',')
        m = re.search(r'ab ' + re.escape(pv) + r' ?€\s*pro (?:Boot|Fahrzeug|Gruppe)', b)
        if m:
            einheit = 'boot' if 'Boot' in m.group(0) or 'Fahrzeug' in m.group(0) else 'gruppe'
    m = re.search(r'(\d[\d.,]*) ?€\s*pro Kind', h)
    kind = None
    if m:
        kind = float(m.group(1).replace('.', '').replace(',', '.'))
    return preis, einheit, kind


def baue(h):
    preis, einheit, kind = preis_daten(h)
    if preis is None:
        return None
    tour = re.search(r'(?is)<title[^>]*>(.*?)</title>', h)
    tour = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', tour.group(1))).split('|')[0].strip() if tour else ''
    attrs = 'data-preis="%g" data-einheit="%s"' % (preis, einheit)
    if kind:
        attrs += ' data-kind="%g"' % kind
    attrs += ' data-tour="%s"' % tour.replace('"', '')

    einheit_text = {'person': 'pro Person', 'boot': 'pro Boot', 'gruppe': 'pro Gruppe'}[einheit]
    kind_zeile = '<p class="br-kind">Kinder %s</p>\n' % euro(kind) if kind else ''
    opts = '\n'.join('<option value="%s">%s</option>' % (o, o) for o in ABHOLORTE)

    block = MARK + '''
<div class="card booking-request" id="buchungsanfrage">
<h2>Buchungsanfrage</h2>
<p class="br-preis"><span class="br-ab">ab</span><strong>%(preis)s</strong><span class="br-einheit">%(einheit)s</span></p>
%(kind)s<ul class="br-vertrauen">
<li>Zahlung vor Ort, keine Vorauszahlung</li>
<li>Kostenlose Stornierung bis 48 Stunden vorher</li>
<li>Deutschsprachige Betreuung</li>
</ul>
<form class="tr-form" id="buchung" style="scroll-margin-top:96px" %(attrs)s>
<label>Datum<input type="date" name="datum" required></label>
<div class="br-zwei">
<label>Erwachsene<input type="number" name="erwachsene" min="1" max="20" value="2" required></label>
<label>Kinder<input type="number" name="kinder" min="0" max="10" value="0"></label>
</div>
<label class="kinderalter-feld" hidden>Alter der Kinder<input type="text" name="kinderalter" placeholder="z. B. 4 und 7" inputmode="numeric"></label>
<label>Abholort<select name="abholort" required><option value="">Bitte wählen</option>
%(opts)s
</select></label>
<label>Hotel<input type="text" name="hotel" placeholder="Hotelname" required></label>
<div class="br-zwei">
<label>Name<input type="text" name="name" autocomplete="name" required></label>
<label>Telefon<input type="tel" name="telefon" autocomplete="tel" required></label>
</div>
<label>E-Mail<input type="email" name="email" autocomplete="email" required></label>
<label>Nachricht (optional)<textarea name="nachricht" rows="2"></textarea></label>
<p class="preis-live" aria-live="polite"></p>
<button type="submit">Anfrage senden</button>
<p class="br-datenschutz">Ihre Angaben verwenden wir nur für diese Anfrage. <a href="/datenschutz.html">Datenschutz</a></p>
</form>
</div>
''' % {'preis': euro(preis), 'einheit': einheit_text, 'kind': kind_zeile, 'attrs': attrs, 'opts': opts}
    return block + STYLE


def entferne_alte_stile(h):
    """Entfernt alle vom Generator geschriebenen <style>-Bloecke (auch Dubletten)."""
    return re.sub(r'(?s)<style>\s*\.booking-request form\.tr-form\{display:grid.*?</style>\s*', '', h)


def alter_block(h):
    """Start und Ende des alten Anfrageblocks, oder None.

    Der Block wird an der Karte selbst erkannt, nicht am Kommentar davor: auf
    mehreren Seiten steht der alte Marker vor der Hero-Karte.
    """
    m = re.search(r'(?s)(<!-- buchung:v\d+ -->\s*)?<div class="card booking-request"[^>]*>.*?</form>\s*</div>\s*', h)
    if not m:
        return None
    return m.start(), m.end()


def entferne_marker(h):
    """Entfernt verwaiste Marker-Kommentare."""
    return re.sub(r'(?m)^<!-- buchung:v\d+ -->\s*$\n?', '', h)


def setze_tour_klasse(h):
    m = re.search(r'<main([^>]*)>', h)
    if not m:
        return h, False
    attrs = m.group(1)
    if re.search(r'class="[^"]*\btour\b', attrs):
        return h, True
    if 'class="' in attrs:
        neu = attrs.replace('class="', 'class="tour ', 1)
    else:
        neu = attrs + ' class="tour"'
    return h[:m.start()] + '<main' + neu + '>' + h[m.end():], True


def main():
    ziel = sys.argv[1:] or sorted(glob.glob('*.html'))
    n = 0
    for f in ziel:
        h = open(f, encoding='utf-8', errors='replace').read()
        if 'booking-request' not in h:
            continue
        if f.startswith('paket-'):
            continue
        if 'class="card booking-request"' not in h and MARK not in h:
            print('FORM NICHT GEFUNDEN:', f, file=sys.stderr)
            continue
        grenze = alter_block(h)
        if not grenze:
            print('FORM NICHT GEFUNDEN:', f, file=sys.stderr)
            continue
        start, ende = grenze
        # Die Anfrage muss in <main> liegen, sonst gibt es keine Spalte dafuer.
        mi = h.find('<main')
        me = h.find('</main>', mi) if mi >= 0 else -1
        if mi < 0 or me < 0 or not (mi < start < me):
            print('ANFRAGE AUSSERHALB MAIN, uebersprungen:', f, file=sys.stderr)
            continue
        neu = baue(h)
        if not neu:
            print('KEIN PREIS:', f, file=sys.stderr)
            continue
        h2 = entferne_alte_stile(h)
        h2 = entferne_marker(h2)
        grenze = alter_block(h2)
        start, ende = grenze
        h2 = h2[:start] + neu + h2[ende:]
        h2, ok = setze_tour_klasse(h2)
        if '<script src="/buchung.js' not in h2:
            h2 = h2.replace('</body>', '<script src="/buchung.js" defer></script>\n</body>', 1)
        if h2 != h:
            open(f, 'w', encoding='utf-8').write(h2)
            n += 1
    print('Seiten mit neuer Buchungsanfrage:', n)


if __name__ == '__main__':
    main()
