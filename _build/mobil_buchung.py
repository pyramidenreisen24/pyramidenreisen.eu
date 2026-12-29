#!/usr/bin/env python3
"""Buchung auf dem Handy: drei Zusaetze im vorhandenen Stilblock, additiv.

1. Sprachleiste: Trefferflaechen von 23x20 auf mindestens 44 px Hoehe.
2. Formularfelder: 16 px Schrift, damit iOS beim Antippen nicht hineinzoomt.
3. Der schwebende WhatsApp-Knopf ist auf 1.571 Seiten auf Mobil ausgeblendet;
   er kommt zurueck, damit der Weg zur Anfrage ein Tipp ist.

Nichts Bestehendes wird umgeschrieben, nur ein Block am Ende des letzten
<style>-Elements ergaenzt. Preis, Branding und Texte bleiben unberuehrt.
"""
import os
import sys

BLOCK = """
/* Mobil: Buchung erreichbar und bedienbar */
@media(max-width:640px){
.tr-langbar-in a{display:inline-flex;align-items:center;min-height:44px;padding:0 8px}
.booking-request input,.booking-request select,.booking-request textarea,
.tr-form input,.tr-form select,.tr-form textarea{font-size:16px}
.whatsapp-button{display:flex!important;align-items:center;justify-content:center}
}
"""


def main():
    apply = '--apply' in sys.argv
    n = 0
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f).lstrip('./')
            s = open(p, encoding='utf-8').read()
            if '.tr-langbar' not in s or 'Mobil: Buchung erreichbar' in s:
                continue
            i = s.rfind('</style>')
            if i < 0:
                continue
            neu = s[:i] + BLOCK + s[i:]
            n += 1
            if apply:
                open(p, 'w', encoding='utf-8').write(neu)
    print('Seiten:', n, '|', 'GESCHRIEBEN' if apply else 'TROCKENLAUF')


if __name__ == '__main__':
    main()
