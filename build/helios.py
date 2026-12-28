# Helios-Auftrag: 1. Datum optional mit Hinweis, 2. Hotel-Feld mit Vorschlaegen,
# 3. Storno-Zusage in der festen Leiste. Nichts erfunden: die Storno-Saetze und die
# Hotelliste stammen aus den Seiten selbst.
import re, glob, os, sys, json

TROCKEN = '--schreiben' not in sys.argv

STOP = {
 'de': 'Kostenlose Stornierung bis 48 Std. vorher',
 'en': 'Free cancellation up to 48 h before',
 'fr': 'Annulation gratuite jusqu&#x27;à 48 h avant',
 'nl': 'Gratis annuleren tot 48 uur vooraf',
 'ro': 'Anulare gratuită până la 48 de ore înainte',
 'sv': 'Gratis avbokning upp till 48 timmar innan',
 'pl': 'Bezpłatne anulowanie do 48 godzin wcześniej',
 'hu': 'Ingyenes lemondás 48 órával előtte',
}
HINWEIS = {
 'de': 'Datum noch offen? Lassen Sie das Feld leer, den Termin stimmen wir mit der Bestätigung ab.',
 'en': 'Date still open? Leave the field empty, we agree the date with the confirmation.',
 'fr': 'Date encore ouverte ? Laissez le champ vide, nous fixons la date avec la confirmation.',
 'nl': 'Datum nog niet bekend? Laat het veld leeg, we stemmen de datum af bij de bevestiging.',
 'ro': 'Data încă nedecisă? Lăsați câmpul gol, stabilim data odată cu confirmarea.',
 'sv': 'Datum inte klart? Lämna fältet tomt, vi kommer överens om datumet i bekräftelsen.',
 'pl': 'Termin jeszcze nieustalony? Proszę zostawić pole puste, datę ustalimy przy potwierdzeniu.',
 'hu': 'Még nincs dátum? A mező üresen is maradhat, a dátumot a visszaigazolással egyeztetjük.',
}
CSS = ('<style>/* Helios: Datum optional, Storno in der Leiste */'
       '.datum-hinweis{display:block;font-size:12px;line-height:1.45;color:#33566f;margin-top:2px;font-weight:400}'
       '.tr-bar-info{display:flex;flex-direction:column;gap:1px;min-width:0;flex:1 1 auto}'
       '.tr-bar-s{font-size:11px;line-height:1.25;font-weight:600;color:#0b7a3b}'
       '</style>')

def lang_von(s):
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    l = m.group(1)[:2].lower() if m else 'de'
    return l if l in STOP else 'de'

# ---------- 1. Hotelliste aus den Hotelseiten ----------
hotels = []
for f in sorted(glob.glob('hotels/*.html')):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    if not m: continue
    t = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    t = t.split(':')[0].strip()
    t = re.sub(r'\s+in\s+[A-ZÄÖÜ][^,]*$', '', t).strip()
    if not t or t.lower().startswith('hotels am roten meer'): continue
    if t not in hotels: hotels.append(t)
hotels.sort(key=lambda x: x.lower())
print('Hotels:', len(hotels))
print('  ', '; '.join(hotels[:6]))

js = open('buchung.js', encoding='utf-8').read()
aend = 0

# Datum-offen-Saetze je Sprache in die Tabelle
OFFEN = {
 'de': 'noch offen – wird bei der Bestätigung abgestimmt',
 'en': 'still open – agreed with the confirmation',
 'fr': 'encore ouverte – fixée avec la confirmation',
 'nl': 'nog open – stemmen we af bij de bevestiging',
 'ro': 'încă nedecisă – se stabilește la confirmare',
 'sv': 'inte klart – kommer överens i bekräftelsen',
 'pl': 'jeszcze nieustalony – ustalimy przy potwierdzeniu',
 'hu': 'még nincs – a visszaigazolással egyeztetjük',
}
for l, txt in OFFEN.items():
    muster = "    %s: { wa: '" % l
    i = js.find(muster)
    if i < 0:
        print('  !! Sprachblock nicht gefunden:', l); continue
    if "dateOpen:" in js[i:i+3000]: continue
    j = js.find("subject: ", i)
    js = js[:j] + "dateOpen: '%s', " % txt + js[j:]
    aend += 1

# Hotelliste + Helfer
if 'TR_HOTELS' not in js:
    arr = ',\n    '.join("'%s'" % h.replace("'", "\\'") for h in hotels)
    block = ("  // Vorschlaege fuer das Hotel-Feld: die Hotelseiten dieser Website.\n"
             "  var TR_HOTELS = [\n    " + arr + "\n  ];\n")
    anker = "  var lang = (document.documentElement.lang || 'de')"
    js = js.replace(anker, block + anker, 1)
    aend += 1

if 'trHotelVorschlaege' not in js:
    helfer = """
  // Hotel-Feld: Vorschlaege aus der eigenen Hotelliste, Freitext bleibt moeglich.
  function trHotelVorschlaege(form) {
    var inp = form.querySelector('[name="hotel"]');
    if (!inp || inp.tagName !== 'INPUT') return;
    if (!document.getElementById('tr-hotels')) {
      var dl = document.createElement('datalist');
      dl.id = 'tr-hotels';
      for (var i = 0; i < TR_HOTELS.length; i++) {
        var o = document.createElement('option');
        o.value = TR_HOTELS[i];
        dl.appendChild(o);
      }
      document.body.appendChild(dl);
    }
    inp.setAttribute('list', 'tr-hotels');
    inp.setAttribute('autocomplete', 'off');
  }
"""
    js = js.replace("  function init(form) {", helfer + "\n  function init(form) {", 1)
    aend += 1

if 'trHotelVorschlaege(form);' not in js:
    anker = "    if (form.getAttribute('onsubmit')) { form.removeAttribute('onsubmit'); }"
    js = js.replace(anker, anker + "\n    trHotelVorschlaege(form);\n    if (form.datum) { form.datum.removeAttribute('required'); }", 1)
    aend += 1

alt = "datum_anzeige: p.length === 3 ? p[2] + '.' + p[1] + '.' + p[0] : d,"
neu = "datum_anzeige: p.length === 3 ? p[2] + '.' + p[1] + '.' + p[0] : (d ? d : L.dateOpen),"
if alt in js:
    js = js.replace(alt, neu, 1); aend += 1
elif neu not in js:
    print('  !! datum_anzeige-Anker fehlt')

if not TROCKEN and aend:
    open('buchung.js', 'w', encoding='utf-8').write(js)
print('buchung.js-Aenderungen:', aend, '(trocken)' if TROCKEN else '(geschrieben)')

# ---------- 2./3. Seiten ----------
seiten = sorted(glob.glob('**/*.html', recursive=True))
n_datum = n_bar = n_css = n_js = n_neu = 0
beispiele = []
for f in seiten:
    s = open(f, encoding='utf-8').read()
    o = s
    lang = lang_von(s)

    # Datum optional + Hinweis
    m = re.search(r'<input[^>]*name="datum"[^>]*>', s)
    if m:
        tag = m.group(0)
        neu_tag = re.sub(r'\s+required', '', tag)
        if neu_tag != tag:
            s = s[:m.start()] + neu_tag + s[m.end():]; n_datum += 1
        if 'datum-hinweis' not in s[m.start():m.start()+len(neu_tag)+600]:
            e = m.start() + len(neu_tag)
            s = s[:e] + '<span class="datum-hinweis">%s</span>' % HINWEIS[lang] + s[e:]
            n_datum += 1

    # Storno-Zusage in der Leiste
    m = re.search(r'(<div class="tr-bar"[^>]*>\s*)(<span class="tr-bar-p">[^<]*</span>)', s)
    if m and 'tr-bar-info' not in s:
        s = (s[:m.start(2)] + '<span class="tr-bar-info">' + m.group(2)
             + '<span class="tr-bar-s">%s</span></span>' % STOP[lang] + s[m.end(2):])
        n_bar += 1

    # CSS
    if ('datum-hinweis' in s or 'tr-bar-info' in s) and 'Helios: Datum optional' not in s:
        if '</head>' in s:
            s = s.replace('</head>', CSS + '</head>', 1); n_css += 1

    # buchung.js-Version hochziehen und fehlende Einbindung ergaenzen
    if '/buchung.js' in s:
        s2 = re.sub(r'(/buchung\.js\?v=)[0-9a-z]+', r'\g<1>20261229a', s)
        if s2 != s: s = s2; n_js += 1
    elif '<form class="tr-form"' in s:
        s = s.replace('</body>', '<script src="/buchung.js?v=20261229a" defer></script>\n</body>', 1)
        n_neu += 1

    if s != o and not TROCKEN:
        open(f, 'w', encoding='utf-8').write(s)
    if s != o and len(beispiele) < 3: beispiele.append(f)

print('Seiten geaendert: Datum %d, Leiste %d, CSS %d, JS-Version %d, JS neu %d' % (n_datum, n_bar, n_css, n_js, n_neu))
print('Beispiele:', beispiele)
