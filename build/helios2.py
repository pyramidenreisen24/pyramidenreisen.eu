# Helios, zweiter Teil: Telefon ist das wichtigste Feld. Telefon zuerst und Pflicht,
# Name Pflicht, alles andere optional. Pruefung der Nummer, Hinweis darunter.
import re, glob, sys
TROCKEN = '--schreiben' not in sys.argv

BSP = {'de':'+49 170 1234567','en':'+44 7700 900123','fr':'+33 6 12 34 56 78','nl':'+31 6 12345678',
       'ro':'+40 712 345 678','sv':'+46 70 123 45 67','pl':'+48 601 234 567','hu':'+36 30 123 4567'}
NOTE = {
 'de': 'Bitte mit Ländervorwahl. Wir bestätigen per WhatsApp, keine Vorauszahlung.',
 'en': 'Please include the country code. We confirm by WhatsApp, no prepayment.',
 'fr': 'Merci d’indiquer l’indicatif. Nous confirmons par WhatsApp, aucun acompte.',
 'nl': 'Graag met landcode. We bevestigen via WhatsApp, geen vooruitbetaling.',
 'ro': 'Vă rugăm cu prefix. Confirmăm prin WhatsApp, fără avans.',
 'sv': 'Ange landskod. Vi bekräftar via WhatsApp, ingen förskottsbetalning.',
 'pl': 'Proszę podać numer kierunkowy. Potwierdzamy przez WhatsApp, bez zaliczki.',
 'hu': 'Kérjük országhívószámmal. WhatsAppon visszaigazoljuk, előleg nélkül.',
}
FEHLT = {
 'de': 'Bitte geben Sie eine Telefonnummer mit Ländervorwahl an.',
 'en': 'Please enter a phone number with country code.',
 'fr': 'Merci d’indiquer un numéro avec indicatif.',
 'nl': 'Vul een telefoonnummer met landcode in.',
 'ro': 'Vă rugăm să introduceți un număr cu prefix.',
 'sv': 'Ange ett telefonnummer med landskod.',
 'pl': 'Proszę podać numer z numerem kierunkowym.',
 'hu': 'Kérjük, adjon meg egy telefonszámot országhívószámmal.',
}

# ---------- HTML: Pflichtfelder und Telefon-Attribute ----------
seiten = sorted(glob.glob('**/*.html', recursive=True))
n_tel = n_pflicht = 0
for f in seiten:
    s = open(f, encoding='utf-8').read(); o = s
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    lang = m.group(1)[:2].lower() if m else 'de'
    if lang not in BSP: lang = 'de'

    # nur innerhalb des Buchungsformulars arbeiten
    fm = re.search(r'<form class="tr-form".*?</form>', s, re.S)
    if not fm:
        if s != o and not TROCKEN: open(f, 'w', encoding='utf-8').write(s)
        continue
    block = fm.group(0)

    # Telefon: Tastatur, Beispiel, Muster
    def tel(mo):
        global n_tel
        tag = mo.group(0)
        if 'name="telefon"' not in tag: return tag
        neu = tag
        if 'inputmode=' not in neu: neu = neu.replace('<input', '<input inputmode="tel"', 1)
        if 'pattern=' not in neu: neu = neu.replace('<input', '<input pattern="[+0-9() ./-]{7,}"', 1)
        if 'placeholder=' not in neu: neu = neu.replace('>', ' placeholder="%s">' % BSP[lang], 1)
        if neu != tag: n_tel += 1
        return neu
    block = re.sub(r'<input[^>]*name="telefon"[^>]*>', tel, block)

    # Pflicht nur bei Name und Telefon
    def pflicht(mo):
        global n_pflicht
        tag = mo.group(0)
        if re.search(r'name="(name|telefon)"', tag): return tag
        if 'required' in tag:
            n_pflicht += 1
            return re.sub(r'\s+required', '', tag)
        return tag
    block = re.sub(r'<(?:input|select|textarea)[^>]*>', pflicht, block)
    s = s[:fm.start()] + block + s[fm.end():]

    if s != o and not TROCKEN:
        open(f, 'w', encoding='utf-8').write(s)
print('HTML: Telefon-Attribute %d, Pflicht entfernt %d' % (n_tel, n_pflicht))

# ---------- buchung.js ----------
js = open('buchung.js', encoding='utf-8').read()
def ersetze(alt, neu, name):
    global js
    if alt not in js:
        print('  !! Anker fehlt:', name); return
    js = js.replace(alt, neu, 1)

# 1. Sprachtexte
for l in BSP:
    i = js.find("    %s: { wa: '" % l)
    if i < 0: print('  !! Block fehlt:', l); continue
    j = js.find('subject: ', i)
    if 'phoneNote' in js[i:j]: continue
    js = js[:j] + ("phoneBeispiel: '%s', phoneNote: '%s', phoneFehlt: '%s', "
                   % (BSP[l], NOTE[l], FEHLT[l])) + js[j:]

# 2. Helfer vor init()
helfer = """
  // Telefon ist das wichtigste Feld: zuerst, Pflicht, Tastatur, kurze Pruefung.
  function trTelefonZuerst(form) {
    var tel = form.querySelector('[name="telefon"]');
    if (!tel) return;
    var telLab = (tel.closest && tel.closest('label')) || tel.parentNode;
    var nameEl = form.querySelector('[name="name"]');
    var nameLab = nameEl && nameEl.closest ? nameEl.closest('label') : null;
    if (telLab && telLab.parentNode === form) { form.insertBefore(telLab, form.firstChild); }
    if (nameLab && nameLab.parentNode === form && telLab.parentNode === form) {
      form.insertBefore(nameLab, telLab.nextSibling);
    }
    tel.setAttribute('type', 'tel');
    tel.setAttribute('inputmode', 'tel');
    tel.setAttribute('autocomplete', 'tel');
    tel.setAttribute('required', '');
    if (!tel.getAttribute('placeholder')) { tel.setAttribute('placeholder', L.phoneBeispiel); }
    if (!tel.getAttribute('pattern')) { tel.setAttribute('pattern', '[+0-9() ./-]{7,}'); }
    if (telLab && !telLab.querySelector('.telefon-hinweis')) {
      var h = el('span', 'telefon-hinweis', L.phoneNote);
      h.style.cssText = 'display:block;font-size:12px;line-height:1.45;color:#33566f;margin-top:2px;font-weight:400';
      telLab.appendChild(h);
    }
  }
  // Pflicht bleiben nur Telefon und Name.
  function trPflichtNurTelefonName(form) {
    var felder = form.querySelectorAll('[required]');
    for (var i = 0; i < felder.length; i++) {
      var n = felder[i].name;
      if (n !== 'name' && n !== 'telefon') { felder[i].removeAttribute('required'); }
    }
  }
"""
if 'trTelefonZuerst' not in js:
    js = js.replace('  function init(form) {', helfer + '\n  function init(form) {', 1)

# 3. addField: nur Name und Telefon sind Pflicht
ersetze("      inp.type = type; inp.name = name; inp.required = true; inp.autocomplete = ac;",
        "      inp.type = type; inp.name = name; inp.required = (name === 'name' || name === 'telefon'); inp.autocomplete = ac;",
        'addField required')

# 4. Aufrufe nach addField
ersetze("    addField('email', 'email', L.mail, 'email');",
        "    addField('email', 'email', L.mail, 'email');\n    trTelefonZuerst(form);\n    trPflichtNurTelefonName(form);",
        'Aufrufe')

# 5. Fehlertext veraenderbar
ersetze("    function zeigeFehler() {\n      if (form.querySelector('.anfrage-err')) return;\n      var p = el('p', 'anfrage-err', L.err);",
        "    function zeigeFehler(txt) {\n      var alt = form.querySelector('.anfrage-err');\n      if (alt) { alt.parentNode.removeChild(alt); }\n      var p = el('p', 'anfrage-err', txt || L.err);",
        'zeigeFehler')

# 6. Pruefung im submit
ersetze("""    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var d = daten();""",
        """    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ziffern = String((form.telefon && form.telefon.value) || '').replace(/\\D/g, '');
      if (ziffern.length < 7) {
        zeigeFehler(L.phoneFehlt);
        if (form.telefon) { form.telefon.focus(); }
        return;
      }
      var d = daten();""",
        'submit-Pruefung')

# 7. Nachricht: leere Felder weglassen
alt_n = """    function nachricht(d) {
      var m = L.hello + d.tour + '\\n' + L.date + ': ' + d.datum_anzeige + '\\n' + L.adults + ': ' + d.erwachsene + '\\n' + L.children + ': ' + d.kinder + (d.kinderalter ? ' (' + d.kinderalter + ')' : '') + '\\n' + (L.abholort || 'Abholort') + ': ' + d.abholort + '\\n' + L.hotel + ': ' + d.hotel + '\\n' + L.name + ': ' + d.name + '\\n' + L.phone + ': ' + d.telefon + '\\n' + L.mail + ': ' + d.email;"""
neu_n = """    function nachricht(d) {
      var z = [L.hello + d.tour, L.date + ': ' + d.datum_anzeige, L.name + ': ' + d.name, L.phone + ': ' + d.telefon];
      if (d.erwachsene) z.push(L.adults + ': ' + d.erwachsene);
      if (d.kinder && parseInt(d.kinder, 10) > 0) z.push(L.children + ': ' + d.kinder + (d.kinderalter ? ' (' + d.kinderalter + ')' : ''));
      if (d.abholort) z.push((L.abholort || 'Abholort') + ': ' + d.abholort);
      if (d.hotel) z.push(L.hotel + ': ' + d.hotel);
      if (d.email) z.push(L.mail + ': ' + d.email);
      var m = z.join('\\n');"""
ersetze(alt_n, neu_n, 'nachricht')

# 8. Bestaetigung: leere Zeilen weglassen
alt_b = "      [d.tour, L.date + ': ' + d.datum_anzeige, L.adults + ': ' + d.erwachsene + (hatKinder ? ', ' + L.children + ': ' + d.kinder : ''), L.hotel + ': ' + d.hotel, d.abholort ? (L.abholort || 'Abholort') + ': ' + d.abholort : '', d.preis].forEach(function (x) {"
neu_b = "      [d.tour, L.date + ': ' + d.datum_anzeige, d.name ? L.name + ': ' + d.name : '', d.telefon ? L.phone + ': ' + d.telefon : '', d.erwachsene ? L.adults + ': ' + d.erwachsene : '', (hatKinder && parseInt(d.kinder, 10) > 0) ? L.children + ': ' + d.kinder : '', d.hotel ? L.hotel + ': ' + d.hotel : '', d.abholort ? (L.abholort || 'Abholort') + ': ' + d.abholort : '', d.preis].forEach(function (x) {"
ersetze(alt_b, neu_b, 'Bestaetigungsliste')

if not TROCKEN:
    open('buchung.js', 'w', encoding='utf-8').write(js)
print('buchung.js neu geschrieben:', not TROCKEN)
