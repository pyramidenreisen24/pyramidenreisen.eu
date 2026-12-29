#!/usr/bin/env python3
"""WhatsApp-Knopf in die feste Leiste holen, damit er keine Textzeile verdeckt.

Auf Seiten mit Anfrage-Leiste wandert der schwebende Knopf in die Leiste.
Auf Seiten ohne Leiste bleibt er schwebend, bekommt aber unten Platz, damit
er nicht auf der letzten Textzeile sitzt.
"""
import os
import re
import sys

CSS = """
/* Mobil: WhatsApp-Knopf in der Leiste, kein Ueberdecken von Text */
@media(max-width:640px){
.tr-bar{flex-wrap:nowrap}
.tr-bar .whatsapp-button{position:static!important;right:auto!important;bottom:auto!important;width:44px;height:44px;flex:0 0 auto;box-shadow:none;margin-right:2px}
.tr-bar .whatsapp-button svg{width:24px;height:24px}
body:not(:has(.tr-bar)):has(.whatsapp-button){padding-bottom:84px}
}
"""


def main():
    apply = '--apply' in sys.argv
    bewegt = platz = 0
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f).lstrip('./')
            s = open(p, encoding='utf-8').read()
            if 'WhatsApp-Knopf in der Leiste' in s:
                continue
            neu = s
            m = re.search(r'<a[^>]*class="[^"]*whatsapp-button[^"]*"[^>]*>.*?</a>', neu, re.S)
            if m and 'class="tr-bar"' in neu:
                tag = m.group(0)
                tag_neu = re.sub(r'style="[^"]*"', '', tag, count=1)
                tag_neu = re.sub(r'class="([^"]*)"', lambda x: 'class="%s tr-bar-wa"' % x.group(1), tag_neu, count=1)
                rest = neu[:m.start()] + neu[m.end():]
                rest = rest.replace('<a class="tr-bar-b"', tag_neu + '\n<a class="tr-bar-b"', 1)
                neu = rest.replace('</body>', CSS + '</body>', 1)
                bewegt += 1
            elif m:
                neu = neu.replace('</body>', CSS + '</body>', 1)
                platz += 1
            if neu != s and apply:
                open(p, 'w', encoding='utf-8').write(neu)
    print('Knopf in die Leiste:', bewegt)
    print('nur Abstand unten:', platz)
    print('GESCHRIEBEN' if apply else 'TROCKENLAUF')


if __name__ == '__main__':
    main()
