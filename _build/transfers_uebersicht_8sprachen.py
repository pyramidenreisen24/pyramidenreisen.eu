#!/usr/bin/env python3
"""Ergaenzt die deutsche Transfer-Uebersicht (flughafentransfer.html) um das,
was die sieben Sprachfassungen schon haben:

  * hreflang fuer alle acht Sprachen statt nur de + x-default
  * Sprachleiste, die auf die acht Uebersichten zeigt statt auf die Startseiten
  * Buchungsanfrage mit dem Formular der Tourseiten (data-einheit="fahrzeug")

Die Streckenseiten (transfer-*.html) bleiben unberuehrt: sie gibt es nur auf
Deutsch, dort bleibt hreflang bei de + x-default.

Nicht idempotent gedacht, sondern als Nachschritt: laeuft nach
_build/transfers.py, weil das die Uebersicht neu schreibt. Ein zweiter Lauf
aendert nichts mehr (jeder Schritt prueft, ob er schon erledigt ist).

Aufruf:
    python3 _build/transfers_uebersicht_8sprachen.py
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'
DATEI = 'flughafentransfer.html'

HUBS = {
    'de': '/flughafentransfer.html',
    'en': '/en/airport-transfer-hurghada.html',
    'fr': '/fr/transfert-aeroport-hurghada.html',
    'hu': '/hu/repuloteri-transzfer-hurgada.html',
    'nl': '/nl/luchthavenvervoer-hurghada.html',
    'pl': '/pl/transfer-lotnisko-hurghada.html',
    'ro': '/ro/transfer-aeroport-hurghada.html',
    'sv': '/sv/flygplatstransfer-hurghada.html',
}

STYLE_FORM = """<style>
.booking-request{padding:18px 20px}
.booking-request h2{font-size:1.12rem;margin:0 0 4px}
.booking-request form.tr-form{display:grid;grid-template-columns:1fr;gap:9px;margin-top:4px}
.booking-request .br-zwei{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.booking-request label{display:flex;flex-direction:column;font-size:13px;color:#33566f;gap:3px}
.booking-request input,.booking-request select,.booking-request textarea{padding:9px 10px;border:1px solid #cddced;border-radius:8px;font:inherit;font-size:15px;background:#fff;color:#12324f;width:100%;box-sizing:border-box}
.booking-request textarea{resize:vertical;min-height:56px}
.booking-request label[hidden]{display:none}
.booking-request .preis-live{margin:2px 0 0;font-weight:600;font-size:14px;color:#0b3a5a}
.booking-request button{margin-top:2px;padding:13px 18px;border:0;border-radius:10px;background:#0f7a3d;color:#fff;font-weight:bold;font-size:16px;cursor:pointer}
.booking-request .br-datenschutz{margin:0;font-size:12px;line-height:1.4;color:#5a7288}
</style>"""

KARTE = """<div class="card booking-request" id="buchungsanfrage">
<h2>Buchungsanfrage</h2>
<p class="tf-note">Wir holen Sie am Flughafen Hurghada (HRG) ab; bitte w&auml;hlen Sie das Zielgebiet Ihres Hotels. Die Flugnummer schreiben Sie in das Nachrichtenfeld.</p>
%s
</div>

"""


def deutsches_formular():
    h = open('buggy-makadi-privat.html', encoding='utf-8').read()
    f = re.search(r'(?s)<form class="tr-form".*?</form>', h).group(0)
    f = re.sub(r'data-preis="[^"]*"', 'data-preis="15"', f, count=1)
    f = re.sub(r'data-tour="[^"]*"', 'data-tour="Flughafentransfer ab Hurghada"', f, count=1)
    f, k = re.subn(r'(<label>)([^<>]+)(<select name="abholort">)',
                   lambda m: m.group(1) + 'Zielgebiet' + m.group(3), f, count=1)
    if k != 1:
        raise SystemExit('Zielgebiet im Formular nicht ersetzt')
    return f


def main():
    h = open(DATEI, encoding='utf-8').read()
    schritte = []

    # 1) hreflang auf acht Sprachen
    if 'hreflang="sv" href="%s%s"' % (BASE, HUBS['sv']) not in h:
        block = '\n'.join('<link rel="alternate" hreflang="%s" href="%s%s">' % (L, BASE, HUBS[L])
                          for L in ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv'])
        block += '\n<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, HUBS['de'])
        h, k = re.subn(r'(?s)<link rel="alternate" hreflang="de"[^>]*>\s*<link rel="alternate" hreflang="x-default"[^>]*>',
                       lambda m: block, h, count=1)
        if k != 1:
            raise SystemExit('hreflang-Block nicht gefunden')
        schritte.append('hreflang auf acht Sprachen')

    # 2) Sprachleiste auf die acht Uebersichten
    if 'href="%s%s" hreflang="sv"' % (BASE, HUBS['sv']) not in h and 'href="%s" hreflang="sv"' % HUBS['sv'] not in h:
        teile = []
        for L in ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']:
            cur = ' aria-current="true"' if L == 'de' else ''
            teile.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (HUBS[L], L, L, cur, L.upper()))
        neu = '<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">%s</div></nav>' % ''.join(teile)
        h, k = re.subn(r'(?s)<nav class="tr-langbar".*?</nav>', lambda m: neu, h, count=1)
        if k != 1:
            raise SystemExit('Sprachleiste nicht gefunden')
        schritte.append('Sprachleiste auf acht Uebersichten')

    # 3) Buchungsanfrage mit dem Formular der Tourseiten
    if 'booking-request' not in h:
        if 'booking-request{' not in h:
            h = h.replace('</head>', STYLE_FORM + '\n</head>', 1)
        anker = '<div class="card"><div class="cta-box"><a class="cta-wa"'
        if anker not in h:
            raise SystemExit('CTA-Karte nicht gefunden')
        h = h.replace(anker, (KARTE % deutsches_formular()) + anker, 1)
        if 'buchung.js' not in h:
            h = h.replace('</body>', '<script src="/buchung.js?v=20261229g" defer></script>\n</body>', 1)
        schritte.append('Buchungsanfrage mit Formular')

    if schritte:
        open(DATEI, 'w', encoding='utf-8').write(h)
    print('flughafentransfer.html:', ', '.join(schritte) if schritte else 'nichts zu tun')


if __name__ == '__main__':
    main()
