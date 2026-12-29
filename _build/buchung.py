#!/usr/bin/env python3
"""Baut die Buchungsanfrage auf den deutschen Tourseiten neu auf.

Fassung 3 (27.12.2026): Preiskopf mit Vertrauenszeilen, Formular mit Abholort,
Kinderalter und Nachricht, und auf breiten Bildschirmen eine Spalte rechts, in
der die Anfrage beim Scrollen stehen bleibt. Es wird nichts berechnet und
nichts automatisch bestaetigt; der Preis ist eine Schaetzung aus den Preisen
der Seite.

Aufruf:
    python3 _build/buchung.py                # alle deutschen Seiten im Wurzelordner
    python3 _build/buchung.py seite1.html ...  # nur diese Seiten
"""
import re, os, sys, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

MARK = '<!-- buchung:v3 -->'
ALT_MARK = '<!-- buchung:v2 -->'

ABHOLORTE = ['Hurghada', 'El Gouna', 'Makadi Bay', 'Sahl Hasheesh', 'Soma Bay',
             'Safaga', 'El Quseir', 'Marsa Alam', 'Port Ghalib', 'Luxor', 'Kairo',
             'Anderer Ort']


# Beschriftungen je Sprache. Die dritte Vertrauenszeile verspricht in keiner
# Sprache einen deutschsprachigen Guide; auf Deutsch steht dort die Betreuung,
# in allen anderen die Sprache bei der Buchung.
L = {
 'de': dict(h2='Buchungsanfrage', datum='Datum', erw='Erwachsene', kind='Kinder',
   alter='Alter der Kinder', alter_ph='z. B. 4 und 7', ort='Abholort', ort_ph='Bitte wählen',
   hotel='Hotel', hotel_ph='Hotelname', name='Name', tel='Telefon', mail='E-Mail',
   msg='Nachricht (optional)', btn='Anfrage senden',
   trust=['Zahlung vor Ort, keine Vorauszahlung', 'Kostenlose Stornierung bis 48 Stunden vorher', 'Deutschsprachige Betreuung'],
   datum_hint='Datum noch offen? Lassen Sie das Feld leer, den Termin stimmen wir mit der Bestätigung ab.',
   stufe='Kinder: 0–5 Jahre frei, 6–11 Jahre halber Preis, ab 12 Jahren voller Preis.',
   unit={'person': 'pro Person', 'boot': 'pro Boot', 'gruppe': 'pro Gruppe'},
   ds='Ihre Angaben verwenden wir nur für diese Anfrage.', ds_link='Datenschutz', ds_href='/datenschutz.html'),
 'en': dict(h2='Booking request', datum='Date', erw='Adults', kind='Children',
   alter="Children's ages", alter_ph='e.g. 4 and 7', ort='Pickup', ort_ph='Please choose',
   hotel='Hotel', hotel_ph='Hotel name', name='Name', tel='Phone', mail='Email',
   msg='Message (optional)', btn='Send request',
   trust=['Payment on site, no prepayment', 'Free cancellation up to 48 hours before', 'Language confirmed at booking'],
   datum_hint='Date still open? Leave the field empty, we agree the date with the confirmation.',
   stufe='Children: 0–5 free, 6–11 half price, from 12 full price.',
   unit={'person': 'per person', 'boot': 'per boat', 'gruppe': 'per group'},
   ds='We use your details only for this request.', ds_link='Privacy', ds_href='/en/privacy.html'),
 'ro': dict(h2='Cerere de rezervare', datum='Data', erw='Adulți', kind='Copii',
   alter='Vârsta copiilor', alter_ph='de ex. 4 și 7', ort='Locul de preluare', ort_ph='Alegeți',
   hotel='Hotel', hotel_ph='Numele hotelului', name='Nume', tel='Telefon', mail='E-mail',
   msg='Mesaj (opțional)', btn='Trimiteți cererea',
   trust=['Plata la fața locului, fără avans', 'Anulare gratuită până la 48 de ore înainte', 'Limba confirmată la rezervare'],
   datum_hint='Data încă nedecisă? Lăsați câmpul gol, stabilim data odată cu confirmarea.',
   stufe='Copii: 0–5 ani gratuit, 6–11 ani jumătate de preț, de la 12 ani preț întreg.',
   unit={'person': 'pe persoană', 'boot': 'pe barcă', 'gruppe': 'pe grup'},
   ds='Folosim datele dumneavoastră doar pentru această cerere.', ds_link='Confidențialitate', ds_href='/datenschutz.html'),
 'fr': dict(h2='Demande de réservation', datum='Date', erw='Adultes', kind='Enfants',
   alter='Âge des enfants', alter_ph='p. ex. 4 et 7', ort='Lieu de prise en charge', ort_ph='Choisir',
   hotel='Hôtel', hotel_ph="Nom de l'hôtel", name='Nom', tel='Téléphone', mail='E-mail',
   msg='Message (facultatif)', btn='Envoyer la demande',
   trust=['Paiement sur place, sans acompte', 'Annulation gratuite jusqu\'à 48 heures avant', 'Langue confirmée à la réservation'],
   datum_hint='Date encore ouverte ? Laissez le champ vide, nous fixons la date avec la confirmation.',
   stufe='Enfants : 0–5 ans gratuit, 6–11 ans demi-tarif, à partir de 12 ans plein tarif.',
   unit={'person': 'par personne', 'boot': 'par bateau', 'gruppe': 'par groupe'},
   ds='Nous utilisons vos données uniquement pour cette demande.', ds_link='Confidentialité', ds_href='/datenschutz.html'),
 'hu': dict(h2='Foglalási kérés', datum='Dátum', erw='Felnőttek', kind='Gyerekek',
   alter='Gyerekek életkora', alter_ph='pl. 4 és 7', ort='Felvétel helye', ort_ph='Válasszon',
   hotel='Szálloda', hotel_ph='Szálloda neve', name='Név', tel='Telefon', mail='E-mail',
   msg='Üzenet (nem kötelező)', btn='Kérés elküldése',
   trust=['Fizetés a helyszínen, előleg nélkül', 'Ingyenes lemondás 48 óráig', 'A nyelv a foglaláskor megerősítve'],
   datum_hint='Még nincs dátum? A mező üresen is maradhat, a dátumot a visszaigazolással egyeztetjük.',
   stufe='Gyerekek: 0–5 év ingyenes, 6–11 év fél ár, 12 évtől teljes ár.',
   unit={'person': 'személyenként', 'boot': 'hajónként', 'gruppe': 'csoportonként'},
   ds='Adatait csak erre a kérésre használjuk.', ds_link='Adatvédelem', ds_href='/datenschutz.html'),
 'sv': dict(h2='Bokningsförfrågan', datum='Datum', erw='Vuxna', kind='Barn',
   alter='Barnens ålder', alter_ph='t.ex. 4 och 7', ort='Upphämtning', ort_ph='Välj',
   hotel='Hotell', hotel_ph='Hotellets namn', name='Namn', tel='Telefon', mail='E-post',
   msg='Meddelande (valfritt)', btn='Skicka förfrågan',
   trust=['Betalning på plats, ingen förskottsbetalning', 'Gratis avbokning upp till 48 timmar innan', 'Språk bekräftas vid bokning'],
   datum_hint='Datum inte klart? Lämna fältet tomt, vi kommer överens om datumet i bekräftelsen.',
   stufe='Barn: 0–5 år gratis, 6–11 år halva priset, från 12 år fullt pris.',
   unit={'person': 'per person', 'boot': 'per båt', 'gruppe': 'per grupp'},
   ds='Vi använder era uppgifter endast för denna förfrågan.', ds_link='Dataskydd', ds_href='/datenschutz.html'),
 'nl': dict(h2='Boekingsaanvraag', datum='Datum', erw='Volwassenen', kind='Kinderen',
   alter='Leeftijd van de kinderen', alter_ph='bv. 4 en 7', ort='Ophaalplaats', ort_ph='Kies',
   hotel='Hotel', hotel_ph='Naam van het hotel', name='Naam', tel='Telefoon', mail='E-mail',
   msg='Bericht (optioneel)', btn='Aanvraag versturen',
   trust=['Betaling ter plaatse, geen vooruitbetaling', 'Gratis annuleren tot 48 uur vooraf', 'Taal bij boeking bevestigd'],
   datum_hint='Datum nog niet bekend? Laat het veld leeg, we stemmen de datum af bij de bevestiging.',
   stufe='Kinderen: 0–5 jaar gratis, 6–11 jaar halve prijs, vanaf 12 jaar volle prijs.',
   unit={'person': 'per persoon', 'boot': 'per boot', 'gruppe': 'per groep'},
   ds='We gebruiken uw gegevens alleen voor deze aanvraag.', ds_link='Privacy', ds_href='/datenschutz.html'),
 'pl': dict(h2='Zapytanie o rezerwację', datum='Data', erw='Dorośli', kind='Dzieci',
   alter='Wiek dzieci', alter_ph='np. 4 i 7', ort='Miejsce odbioru', ort_ph='Wybierz',
   hotel='Hotel', hotel_ph='Nazwa hotelu', name='Imię', tel='Telefon', mail='E-mail',
   msg='Wiadomość (opcjonalnie)', btn='Wyślij zapytanie',
   trust=['Płatność na miejscu, bez zaliczki', 'Bezpłatna anulacja do 48 godzin wcześniej', 'Język potwierdzany przy rezerwacji'],
   datum_hint='Termin jeszcze nieustalony? Proszę zostawić pole puste, datę ustalimy przy potwierdzeniu.',
   stufe='Dzieci: 0–5 lat bezpłatnie, 6–11 lat pół ceny, od 12 lat pełna cena.',
   unit={'person': 'za osobę', 'boot': 'za łódź', 'gruppe': 'za grupę'},
   ds='Używamy Twoich danych tylko do tego zapytania.', ds_link='Prywatność', ds_href='/datenschutz.html'),
}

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


def _preis_aus_json(d, treffer):
    if isinstance(d, dict):
        off = d.get('offers')
        if isinstance(off, dict):
            v = off.get('price') or off.get('lowPrice')
            if v is not None:
                treffer.append(str(v))
        for k, v in d.items():
            if k in ('offers',):
                continue
            _preis_aus_json(v, treffer)
    elif isinstance(d, list):
        for v in d:
            _preis_aus_json(v, treffer)


def preis_daten(h):
    """Preis, Einheit und Kinderpreis einer Seite.

    Reihenfolge: strukturierte Daten (auch verschachtelt), dann der Text,
    dann die Angaben am vorhandenen Formular. So kommt der Preis aus derselben
    Quelle wie auf der Seite, egal in welcher Sprache.
    """
    preis = None
    treffer = []
    for blk in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', h):
        try:
            _preis_aus_json(json.loads(blk), treffer)
        except Exception:
            continue
    for t in treffer:
        try:
            preis = float(str(t).replace(',', '.'))
            break
        except ValueError:
            continue
    if preis is None:
        m = re.search(r'(?i)(?:ab|from|vanaf|à partir de|od|från|de la|kezdve|incep[a-z]*)\s*(\d[\d.,]*)\s*€', h)
        if m:
            preis = float(m.group(1).replace('.', '').replace(',', '.'))
    if preis is None:
        m = re.search(r'data-preis="([\d.]+)"', h)
        if m:
            preis = float(m.group(1))

    einheit = 'person'
    m = re.search(r'data-einheit="([a-z]+)"', h)
    if m and m.group(1) in ('person', 'boot', 'gruppe'):
        einheit = m.group(1)
    else:
        b = re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)
        b = re.sub(r'(?s)<[^>]+>', ' ', b)
        if preis is not None:
            pv = ('%g' % preis).replace('.', ',')
            if re.search(r'(?:ab|from|vanaf) ' + re.escape(pv) + r' ?€\s*(?:pro|per|par|za|pe) (?:Boot|boat|bateau|barca|łódź|Fahrzeug)', b):
                einheit = 'boot'
            elif re.search(r'(?:ab|from|vanaf) ' + re.escape(pv) + r' ?€\s*(?:pro|per|par|za|pe) (?:Gruppe|group|groupe|grup|gruppo)', b):
                einheit = 'gruppe'

    kind = None
    m = re.search(r'data-kind="([\d.]+)"', h)
    if m:
        kind = float(m.group(1))
    else:
        m = re.search(r'(?i)(?:Kinder|children|kids|enfants|copii|gyerekek|barn|kinderen|dzieci)[^€]{0,30}?(\d[\d.,]*)\s*€', h)
        if m:
            kind = float(m.group(1).replace('.', '').replace(',', '.'))
    return preis, einheit, kind


AB = {'de':'ab','en':'from','fr':'à partir de','nl':'vanaf','pl':'od','ro':'de la','sv':'från'}


def baue(h, lang='de'):
    lb = dict(L[lang])
    lb['ab'] = AB.get(lang, 'ab')
    # Ungarisch haengt das Suffix an den Preis: 25 €-tól személyenként
    lb['ab_span'] = '' if lang == 'hu' else '<span class="br-ab">%s</span>' % lb['ab']
    lb['ab_suffix'] = '-tól' if lang == 'hu' else ''
    preis, einheit, kind = preis_daten(h)
    if preis is None:
        return None
    tour = re.search(r'(?is)<title[^>]*>(.*?)</title>', h)
    tour = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', tour.group(1))).split('|')[0].strip() if tour else ''
    attrs = 'data-preis="%g" data-einheit="%s"' % (preis, einheit)
    if kind:
        attrs += ' data-kind="%g"' % kind
    attrs += ' data-tour="%s"' % tour.replace('"', '')

    kind_zeile = '<p class="br-stufe">%s</p>\n' % lb.get('stufe', '') if lb.get('stufe') else ''
    opts = '\n'.join('<option value="%s">%s</option>' % (o, o) for o in ABHOLORTE)
    trust = '\n'.join('<li>%s</li>' % t for t in lb['trust'])

    block = MARK + """
<div class="card booking-request" id="buchungsanfrage">
<h2>%(h2)s</h2>
<p class="br-preis">%(ab_span)s<strong>%(preis)s%(ab_suffix)s</strong><span class="br-einheit">%(einheit)s</span></p>
%(kind)s<ul class="br-vertrauen">
%(trust)s
</ul>
<form class="tr-form" id="buchung" style="scroll-margin-top:96px" %(attrs)s>
<label>%(datum)s<input type="date" name="datum"><span class="datum-hinweis">%(datum_hint)s</span></label>
<div class="br-zwei">
<label>%(erw)s<input type="number" name="erwachsene" min="1" max="20" value="2" required></label>
<label>%(kind_l)s<input type="number" name="kinder" min="0" max="10" value="0"></label>
</div>
<label class="kinderalter-feld" hidden>%(alter)s<input type="text" name="kinderalter" placeholder="%(alter_ph)s" inputmode="numeric"></label>
<label>%(ort)s<select name="abholort" required><option value="">%(ort_ph)s</option>
%(opts)s
</select></label>
<label>%(hotel)s<input type="text" name="hotel" placeholder="%(hotel_ph)s" required></label>
<div class="br-zwei">
<label>%(name)s<input type="text" name="name" autocomplete="name" required></label>
<label>%(tel)s<input type="tel" name="telefon" autocomplete="tel" required></label>
</div>
<label>%(mail)s<input type="email" name="email" autocomplete="email" required></label>
<label>%(msg)s<textarea name="nachricht" rows="2"></textarea></label>
<p class="preis-live" aria-live="polite"></p>
<button type="submit">%(btn)s</button>
<p class="br-datenschutz">%(ds)s <a href="%(ds_href)s">%(ds_link)s</a></p>
</form>
</div>
""" % {'h2': lb['h2'], 'preis': euro(preis), 'einheit': lb['unit'][einheit], 'kind': kind_zeile,
       'trust': trust, 'attrs': attrs, 'datum': lb['datum'], 'erw': lb['erw'], 'kind_l': lb['kind'],
       'alter': lb['alter'], 'alter_ph': lb['alter_ph'], 'ort': lb['ort'], 'ort_ph': lb['ort_ph'],
       'opts': opts, 'hotel': lb['hotel'], 'hotel_ph': lb['hotel_ph'], 'name': lb['name'],
       'tel': lb['tel'], 'mail': lb['mail'], 'msg': lb['msg'], 'btn': lb['btn'],
       'ds': lb['ds'], 'ds_link': lb['ds_link'], 'ds_href': lb['ds_href'],
       'ab_span': lb['ab_span'], 'ab_suffix': lb['ab_suffix'], 'datum_hint': lb.get('datum_hint', '')}
    return block + STYLE



def entferne_preis_hero(h):
    """Entfernt den Preiskasten im Kopf der Seite: der Preis steht dann nur
    noch in der Anfrage. Die Kacheln daneben bleiben stehen."""
    start = h.find('<div class="price-hero">')
    if start < 0:
        return h
    i = start
    tiefe = 0
    while True:
        auf = h.find('<div', i)
        zu = h.find('</div>', i)
        if zu < 0:
            return h
        if auf >= 0 and auf < zu:
            tiefe += 1
            i = auf + 4
        else:
            tiefe -= 1
            i = zu + 6
            if tiefe == 0:
                ende = i
                break
    return h[:start] + h[ende:].lstrip('\n')



def entferne_preis_kachel(h):
    """Nimmt die Preiskachel aus der Kachelreihe, damit der Preis nur an einer
    Stelle steht: in der Anfrage. Die uebrigen Kacheln bleiben."""
    return re.sub(r'<div class="fact">(?:(?!</div>)[\s\S])*?€(?:(?!</div>)[\s\S])*?</div>\s*', '', h)


def entferne_alte_stile(h):
    """Entfernt alle vom Generator geschriebenen <style>-Bloecke (auch Dubletten)."""
    h = re.sub(r'(?s)<style>(?:(?!</style>)[\s\S])*?main\.tour>\.booking-request[\s\S]*?</style>\s*', '', h)
    return re.sub(r'(?s)<style>\s*\.booking-request form\.tr-form\{display:grid[\s\S]*?</style>\s*', '', h)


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
        teile = os.path.normpath(f).split(os.sep)
        lang = teile[0] if len(teile) > 1 and teile[0] in L else 'de'
        if lang not in L:
            continue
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
        neu = baue(h, lang)
        if not neu:
            print('KEIN PREIS:', f, file=sys.stderr)
            continue
        h2 = entferne_alte_stile(h)
        h2 = entferne_marker(h2)
        grenze = alter_block(h2)
        start, ende = grenze
        h2 = h2[:start] + neu + h2[ende:]
        h2 = entferne_preis_hero(h2)
        h2 = entferne_preis_kachel(h2)
        h2, ok = setze_tour_klasse(h2)
        if '<script src="/buchung.js' not in h2:
            h2 = h2.replace('</body>', '<script src="/buchung.js" defer></script>\n</body>', 1)
        if h2 != h:
            open(f, 'w', encoding='utf-8').write(h2)
            n += 1
    print('Seiten mit neuer Buchungsanfrage:', n)


if __name__ == '__main__':
    main()
