#!/usr/bin/env python3
"""Drei Mobil-Bausteine.

1. Schwebender WhatsApp-Knopf auf den Seiten, denen das Element fehlt
   (die Klasse steht dort nur im CSS). Ziel und Text werden aus dem
   vorhandenen cta-wa-Link der Seite uebernommen, damit Nummer und
   Sprache stimmen.
2. Feste Leiste unten auf Seiten mit Buchungsformular: Preisangabe und
   Knopf zum Formular. Preis und Knopftext werden aus der Seite selbst
   uebernommen, nichts uebersetzt oder erfunden.
"""
import os
import re
import sys

SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M19.11 17.37c-.27-.14-1.6-.79-1.85-.88-.25-.09-.43-.14-.61.14-.18.27-.7.88-.86 1.06-.16.18-.32.2-.59.07-.27-.14-1.13-.42-2.15-1.33-.8-.71-1.34-1.58-1.5-1.85-.16-.27-.02-.42.12-.56.12-.12.27-.32.41-.48.14-.16.18-.27.27-.45.09-.18.02-.33-.02-.47-.05-.14-.5-1.21-.68-1.65-.18-.43-.36-.37-.5-.38h-.43c-.14 0-.38.05-.58.27-.2.22-.75.73-.75 1.78s.77 2.06.88 2.2c.11.14 1.51 2.42 3.68 3.3.51.22.92.35 1.23.45.52.16.99.14 1.36.09.42-.06 1.29-.53 1.47-1.04.18-.51.18-.94.13-1.03-.05-.09-.18-.14-.38-.24z"/><path d="M16.04 3C9.4 3 4 8.4 4 15.04c0 2.12.55 4.19 1.6 6.01L4 29l8.15-1.56a12 12 0 0 0 3.89.65h.01c6.63 0 12.03-5.4 12.03-12.04C28.08 8.4 22.68 3 16.04 3zm0 21.94h-.01a10 10 0 0 1-3.35-.63l-.24-.09-4.84.93.94-4.72-.16-.25a9.94 9.94 0 0 1-1.52-5.3c0-5.5 4.48-9.98 9.99-9.98a9.98 9.98 0 0 1 0 19.96z"/></svg>')

LEISTE = """
<div class="tr-bar" data-tr-base-bottom="0"><span class="tr-bar-p">%(preis)s</span><a class="tr-bar-b" href="#buchung">%(knopf)s</a></div>
<style>@media(max-width:640px){.tr-bar{position:fixed;left:0;right:0;bottom:0;z-index:2147482000;display:flex;align-items:center;justify-content:space-between;gap:10px;background:#fff;border-top:1px solid #cddced;padding:8px 12px;box-shadow:0 -2px 10px rgba(0,0,0,.12)}.tr-bar-p{font-size:13px;line-height:1.3;font-weight:700;color:#0b3a5a}.tr-bar-b{background:#25D366;color:#fff;border-radius:8px;padding:10px 14px;font-size:14px;font-weight:700;text-decoration:none;white-space:nowrap}body{padding-bottom:70px}}@media(min-width:641px){.tr-bar{display:none}}</style>
"""


def main():
    apply = '--apply' in sys.argv
    knopf_neu = leiste_neu = 0
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f).lstrip('./')
            s = open(p, encoding='utf-8').read()
            neu = s
            # 1 Knopf
            if not re.search(r'<a[^>]*class="[^"]*whatsapp-button', neu):
                m = re.search(r'<a[^>]*class="[^"]*cta-wa[^"]*"[^>]*href="(https://wa\.me/[^"]+)"', neu)
                if not m:
                    m = re.search(r'<a[^>]*href="(https://wa\.me/[^"]+)"[^>]*class="[^"]*cta-wa', neu)
                sp = p.split('/')[0] if '/' in p else 'de'
                if m:
                    ziel = m.group(1)
                elif sp == 'de':
                    ziel = 'https://wa.me/201026134719'
                else:
                    ziel = 'https://wa.me/201281758065'
                tag = ('<a href="%s" class="whatsapp-button" target="_blank" rel="noopener noreferrer"'
                       ' aria-label="WhatsApp Kontakt" title="Per WhatsApp anfragen">%s</a>' % (ziel, SVG))
                neu = neu.replace('</body>', tag + '\n</body>')
                knopf_neu += 1
            # 2 Leiste
            if 'class="tr-bar"' not in neu and 'id="buchung"' in neu:
                fm = re.search(r'<form[^>]*id="buchung"[^>]*data-preis="([0-9.,]+)"', neu)
                preis = re.search(r'(ab|from|vanaf|à partir|od|de la|från)\s*\d+(?:[.,]\d+)?\s*€[^<]{0,40}', neu)
                knopf = re.search(r'<button[^>]*>([^<]{3,40})</button>', neu)
                if fm and knopf:
                    text = preis.group(0).strip() if preis else ('ab %s €' % fm.group(1))
                    neu = neu.replace('</body>', LEISTE % {'preis': text, 'knopf': knopf.group(1).strip()} + '</body>')
                    leiste_neu += 1
            if neu != s and apply:
                open(p, 'w', encoding='utf-8').write(neu)
    print('WhatsApp-Knopf ergaenzt:', knopf_neu)
    print('feste Leiste ergaenzt:', leiste_neu)
    print('GESCHRIEBEN' if apply else 'TROCKENLAUF')


if __name__ == '__main__':
    main()
