#!/usr/bin/env python3
"""Feste Mobil-Leiste mit drei Knoepfen: Anrufen | WhatsApp | Anfragen.

Aufruf aus dem Repo-Wurzelverzeichnis:
    python3 _build/mobil_leiste_drei.py --apply

Ohne --apply nur Trockenlauf (zaehlt, was sich aendern wuerde).

Was das Skript macht
- Jede Seite mit Buchungsformular (buchung.js) bekommt unten die Leiste:
  Anrufen (tel:), WhatsApp, Anfragen (Anker auf das Formular der Seite).
- Telefonnummer und WhatsApp-Text werden aus dem Link uebernommen, der auf der
  Seite schon steht. Nichts global, keine fremde Nummer.
- Seiten ohne Formular bekommen zwei Knoepfe (Anrufen, WhatsApp); es wird kein
  Anker auf ein Formular gesetzt, das es dort nicht gibt.
- Die frueheren Leisten (Preis + WhatsApp-Kreis + "Anfrage senden" aus
  _build/mobil_leiste.py) und ihr Seiten-Style werden entfernt. Das CSS steht
  danach einmal in brand.css.
- brand.css-Version auf allen Seiten hochgezaehlt (Cache).

Idempotent: der zweite Lauf meldet 0 geaenderte Seiten.
"""
import os
import re
import sys
import glob
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

APPLY = '--apply' in sys.argv
MARK_AN = '<!-- tr-mobibar:v1 -->'
MARK_AUS = '<!-- /tr-mobibar -->'
CSS_MARK = '/* Mobil-Leiste v1 (30.12.2026)'
CSS_VER = 'brand.css?v=20261230-css15'

TEXTE = {
    'de': ('Anrufen', 'WhatsApp', 'Anfragen', 'Schnellzugriff', 'Hallo, ich interessiere mich für eine Tour.'),
    'en': ('Call', 'WhatsApp', 'Enquire', 'Quick contact', 'Hello, I am interested in a tour.'),
    'ro': ('Sună', 'WhatsApp', 'Întreabă', 'Contact rapid', 'Bună ziua, mă interesează o excursie.'),
    'fr': ('Appeler', 'WhatsApp', 'Demander', 'Contact rapide', 'Bonjour, une excursion m’intéresse.'),
    'nl': ('Bellen', 'WhatsApp', 'Aanvragen', 'Snel contact', 'Hallo, ik heb interesse in een excursie.'),
    'pl': ('Zadzwoń', 'WhatsApp', 'Zapytaj', 'Szybki kontakt', 'Dzień dobry, interesuje mnie wycieczka.'),
    'sv': ('Ring', 'WhatsApp', 'Fråga', 'Snabbkontakt', 'Hej, jag är intresserad av en utflykt.'),
    'hu': ('Hívás', 'WhatsApp', 'Kérdés', 'Gyorskapcsolat', 'Jó napot, érdekel egy túra.'),
    'ar': ('اتصال', 'واتساب', 'استفسار', 'اتصال سريع', 'مرحبًا، أنا مهتم برحلة.'),
}

SVG_TEL = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.6 10.8c1.4 2.8 3.8 5.1 '
           '6.6 6.6l2.2-2.2c.3-.3.7-.4 1.1-.2 1.1.4 2.3.6 3.5.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 '
           '13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.2.2 2.4.6 3.5.1.4 0 .8-.2 1.1l-2.3 2.2z"/></svg>')
SVG_WA = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path d="M19.11 17.37c-.27-.14-1.6-.79-1.85-.88'
          '-.25-.09-.43-.14-.61.14-.18.27-.7.88-.86 1.06-.16.18-.32.2-.59.07-.27-.14-1.13-.42-2.15-1.33-.8-.71-1.34-1.58'
          '-1.5-1.85-.16-.27-.02-.42.12-.56.12-.12.27-.32.41-.48.14-.16.18-.27.27-.45.09-.18.05-.34-.02-.48-.07-.14-.61-1.47'
          '-.84-2.01-.22-.53-.45-.46-.61-.47-.16-.01-.34-.01-.52-.01-.18 0-.48.07-.73.34-.25.27-.95.93-.95 2.27s.98 2.63 1.11 2.81'
          'c.14.18 1.92 2.93 4.65 4.11.65.28 1.16.45 1.56.57.65.21 1.24.18 1.71.11.52-.08 1.6-.65 1.83-1.28.23-.63.23-1.17'
          '.16-1.28-.07-.11-.25-.18-.52-.32z"/><path d="M16.02 3C8.84 3 3 8.84 3 16.02c0 2.29.6 4.52 1.74 6.49L3 29l6.66-1.7a12.97 '
          '12.97 0 0 0 6.36 1.67h.01C23.2 28.97 29 23.13 29 16.02 29 8.84 23.2 3 16.02 3zm0 23.77h-.01c-2.02 0-4-.54-5.73-1.56'
          'l-.41-.24-3.95 1.01 1.05-3.85-.27-.4a10.74 10.74 0 0 1-1.65-5.71c0-5.94 4.84-10.78 10.8-10.78 2.88 0 5.59 1.12 '
          '7.63 3.16a10.72 10.72 0 0 1 3.15 7.64c0 5.96-4.84 10.73-10.61 10.73z"/></svg>')
SVG_ASK = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 '
           '2H9l-5 4v-4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zm3 6h10v1.8H7V9zm0-3.2h10v1.8H7V5.8z"/></svg>')

CSS_BLOCK = CSS_MARK + '''): Anrufen | WhatsApp | Anfragen, nur auf dem Handy.
   Eine Quelle fuer alle Seiten. Der gruene WhatsApp-Kreis verschwindet, wo die
   Leiste steht (Regel weiter oben in dieser Datei). consent.js schiebt die
   Leiste ueber die Cookie-Leiste, solange die zu sehen ist. */
@media (max-width:640px){
  .tr-bar{position:fixed;left:0;right:0;bottom:0;z-index:2147482000;display:flex;align-items:stretch;gap:6px;background:#fff;border-top:1px solid #cddced;padding:7px 8px calc(7px + env(safe-area-inset-bottom,0px));box-shadow:0 -2px 10px rgba(0,0,0,.12);box-sizing:border-box}
  .tr-bar-b{flex:1 1 0;min-width:0;display:flex;align-items:center;justify-content:center;gap:6px;min-height:46px;padding:6px 8px;border-radius:9px;font-family:Arial,Helvetica,sans-serif;font-size:14px;font-weight:700;line-height:1.1;text-decoration:none;text-align:center;white-space:nowrap;box-sizing:border-box}
  .tr-bar-b svg{width:19px;height:19px;flex:0 0 auto;fill:currentColor}
  .tr-bar-b:hover,.tr-bar-b:focus{text-decoration:none}
  .tr-bar-call{background:#eef5fb;border:1px solid #cfe0ee;color:#0b3a5a}
  .tr-bar-wa{background:#0f7a3d;color:#fff}
  .tr-bar-ask{background:#ffb703;color:#0b3a5a}
  body:has(.tr-bar){padding-bottom:calc(66px + env(safe-area-inset-bottom,0px))}
  body:has(.tr-bar) .tr-footer{padding-bottom:calc(120px + env(safe-area-inset-bottom,0px))}
}
@media (min-width:641px){.tr-bar{display:none!important}}
'''


def lang_von(s):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', s)
    return m.group(1).lower()[:2] if m else 'de'


def div_ende(s, start):
    i, tiefe = start, 0
    muster = re.compile(r'<div\b|</div>')
    while True:
        m = muster.search(s, i)
        if not m:
            return None
        if m.group(0) == '</div>':
            tiefe -= 1
            if tiefe == 0:
                return m.end()
        else:
            tiefe += 1
        i = m.end()


def alte_leiste_raus(s):
    s = re.sub(re.escape(MARK_AN) + r'.*?' + re.escape(MARK_AUS) + r'\s*', '', s, flags=re.S)
    while True:
        i = s.find('<div class="tr-bar"')
        if i < 0:
            break
        ende = div_ende(s, i)
        if ende is None:
            break
        s = s[:i] + s[ende:]
    s = re.sub(r'\s*<style>\s*@media\(max-width:640px\)\{\.tr-bar\{position:fixed.*?</style>', '', s, flags=re.S)
    # nur Style-Bloecke, in denen ausser einem kurzen Kommentar nichts steht
    s = re.sub(r'[ \t]*\n?<style>\s*(?:/\*[^*]{0,120}\*/)?\s*</style>[ \t]*\n?', '\n', s)
    return s


def leiste(lang, tel, watext, anker):
    an, wa, frage, aria, _ = TEXTE.get(lang, TEXTE['de'])
    wa_href = 'https://wa.me/' + tel + ('?text=' + watext if watext else '')
    teile = [MARK_AN,
             '<nav class="tr-bar" data-tr-base-bottom="0" aria-label="%s">' % aria,
             '<a class="tr-bar-b tr-bar-call" href="tel:+%s">%s%s</a>' % (tel, SVG_TEL, an),
             '<a class="tr-bar-b tr-bar-wa" href="%s" target="_blank" rel="noopener noreferrer">%s%s</a>'
             % (wa_href, SVG_WA, wa)]
    if anker:
        teile.append('<a class="tr-bar-b tr-bar-ask" href="%s">%s%s</a>' % (anker, SVG_ASK, frage))
    teile += ['</nav>', MARK_AUS]
    return '\n'.join(teile)


def css_schreiben():
    pfad = 'brand.css'
    s = open(pfad, encoding='utf-8').read()
    if CSS_MARK in s:
        i = s.find(CSS_MARK)
        j = s.find('@media (min-width:641px){.tr-bar{display:none!important}}', i)
        if j > 0:
            j = s.find('\n', j) + 1
            neu = s[:i] + CSS_BLOCK + s[j:]
        else:
            neu = s[:i] + CSS_BLOCK
    else:
        neu = s.rstrip('\n') + '\n\n' + CSS_BLOCK
    if neu != s and APPLY:
        open(pfad, 'w', encoding='utf-8').write(neu)
    return neu != s


def main():
    geaendert = ohne_formular = 0
    ohne_nummer = []
    css = css_schreiben()
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('.git'):
            continue
        s = open(f, encoding='utf-8', errors='replace').read()
        if 'buchung.js' not in s:
            continue
        lang = lang_von(s)
        neu = re.sub(r'brand\.css\?v=[^"]+', CSS_VER, s)
        m = re.search(r'wa\.me/(\d{6,})', neu)
        if not m:
            ohne_nummer.append(f)
            continue
        tel = m.group(1)
        tm = re.search(r'wa\.me/' + tel + r'\?text=([^"\'&]+)', neu)
        watext = tm.group(1) if tm else urllib.parse.quote(TEXTE.get(lang, TEXTE['de'])[4], safe='')
        if 'id="buchung"' in neu:
            anker = '#buchung'
        elif 'id="buchungsanfrage"' in neu:
            anker = '#buchungsanfrage'
        else:
            anker = None
            ohne_formular += 1
        neu = alte_leiste_raus(neu)
        block = leiste(lang, tel, watext, anker)
        neu = neu.replace('</body>', block + '\n</body>', 1) if '</body>' in neu else neu + '\n' + block + '\n'
        if neu != s:
            geaendert += 1
            if APPLY:
                open(f, 'w', encoding='utf-8').write(neu)
    print(('GESCHRIEBEN' if APPLY else 'TROCKENLAUF'),
          '| Seiten mit Leiste neu:', geaendert,
          '| davon ohne Formular (zwei Knoepfe):', ohne_formular,
          '| brand.css geaendert:', css)
    if ohne_nummer:
        print('ohne WhatsApp-Nummer uebersprungen:', len(ohne_nummer), '->', ', '.join(ohne_nummer))


if __name__ == '__main__':
    main()
