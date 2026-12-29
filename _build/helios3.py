# Korrektur: einziges Pflichtfeld ist die Telefonnummer, auch der Name ist optional.
import re, glob, sys
TROCKEN = '--schreiben' not in sys.argv

# --- HTML: required ueberall im Buchungsformular weg, ausser bei telefon ---
n = 0
for f in sorted(glob.glob('**/*.html', recursive=True)):
    s = open(f, encoding='utf-8').read(); o = s
    fm = re.search(r'<form class="tr-form".*?</form>', s, re.S)
    if not fm: continue
    block = fm.group(0)
    def pflicht(mo):
        global n
        tag = mo.group(0)
        if 'name="telefon"' in tag: return tag
        if re.search(r'\srequired', tag):
            n += 1
            return re.sub(r'\s+required', '', tag)
        return tag
    block = re.sub(r'<(?:input|select|textarea)[^>]*>', pflicht, block)
    s = s[:fm.start()] + block + s[fm.end():]
    if s != o and not TROCKEN:
        open(f, 'w', encoding='utf-8').write(s)
print('HTML: required entfernt bei', n, 'Feldern')

# --- buchung.js ---
js = open('buchung.js', encoding='utf-8').read()
def ers(alt, neu, name):
    global js
    if alt not in js:
        print('  !! Anker fehlt:', name); return
    js = js.replace(alt, neu, 1)

ers("  // Pflicht bleiben nur Telefon und Name.\n  function trPflichtNurTelefonName(form) {",
    "  // Einziges Pflichtfeld ist die Telefonnummer.\n  function trPflichtNurTelefon(form) {", 'Funktionsname')
ers("      if (n !== 'name' && n !== 'telefon') { felder[i].removeAttribute('required'); }",
    "      if (n !== 'telefon') { felder[i].removeAttribute('required'); }", 'Bedingung')
ers("    trPflichtNurTelefonName(form);", "    trPflichtNurTelefon(form);", 'Aufruf')
ers("      inp.type = type; inp.name = name; inp.required = (name === 'name' || name === 'telefon'); inp.autocomplete = ac;",
    "      inp.type = type; inp.name = name; inp.required = (name === 'telefon'); inp.autocomplete = ac;", 'addField')
ers("      var z = [L.hello + d.tour, L.date + ': ' + d.datum_anzeige, L.name + ': ' + d.name, L.phone + ': ' + d.telefon];",
    "      var z = [L.hello + d.tour, L.date + ': ' + d.datum_anzeige];\n      if (d.name) z.push(L.name + ': ' + d.name);\n      z.push(L.phone + ': ' + d.telefon);", 'Nachricht Name optional')
# Name im Formular nicht mehr Pflicht setzen
ers("    if (nameEl) nameEl.setAttribute('required', '');", "", 'Name nicht Pflicht')

if not TROCKEN:
    open('buchung.js', 'w', encoding='utf-8').write(js)
print('buchung.js:', 'geschrieben' if not TROCKEN else 'trocken')
