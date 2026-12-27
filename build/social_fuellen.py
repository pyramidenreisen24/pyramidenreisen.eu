#!/usr/bin/env python3
"""Fuellt leere Social-Zeilen im Footer (alte Vorlagen) mit YouTube, Facebook
und Instagram. Deutsch und Arabisch bleiben unberuehrt."""
import glob, re

BLOCK = ('<a class="tr-social tr-social-youtube" href="https://www.youtube.com/@Hurghada.Marsa.Alam.Touren" target="_blank" rel="noopener me" aria-label="YouTube"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="2" y="5" width="20" height="14" rx="4" fill="#f22d39"/><path d="m10 8.5 6 3.5-6 3.5z" fill="#fff"/></svg></a>'
 '<a class="tr-social tr-social-facebook" href="https://www.facebook.com/Hurghada.Marsa.Alam.Touren" target="_blank" rel="noopener me" aria-label="Facebook"><svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.42c0-3.03 1.79-4.7 4.53-4.7 1.31 0 2.69.24 2.69.24v2.97h-1.52c-1.49 0-1.95.93-1.95 1.88v2.26h3.32l-.53 3.49h-2.79V24C19.61 23.1 24 18.1 24 12.07Z"/></svg></a>'
 '<a class="tr-social tr-social-instagram" href="https://www.instagram.com/visit___egypt" target="_blank" rel="noopener me" aria-label="Instagram"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".9" fill="currentColor" stroke="none"/></svg></a>')
LEER = '<span class="tr-footer-social"></span>'

n = 0
for f in glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/*/*.html') + glob.glob('*/*/*/*.html'):
    s = open(f, encoding='utf-8').read()
    if LEER not in s:
        continue
    m = re.search(r'<html lang="([a-z]{2})"', s)
    lang = m.group(1) if m else 'de'
    if lang in ('de', 'ar'):
        continue
    s = s.replace(LEER, '<span class="tr-footer-social">' + BLOCK + '</span>')
    open(f, 'w', encoding='utf-8').write(s)
    n += 1
print("Seiten mit gefuellter Social-Zeile:", n)
