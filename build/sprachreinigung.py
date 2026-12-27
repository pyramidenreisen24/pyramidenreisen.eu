#!/usr/bin/env python3
"""Entfernt deutschen Text aus nicht-deutschen Seiten. Läuft über alle HTML-Dateien."""
import re, glob, sys

def lang(s):
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    return m.group(1).lower()[:2] if m else '?'

MENUE = {'sv': 'Varför vi', 'nl': 'Waarom wij', 'pl': 'Dlaczego my', 'ro': 'De ce noi', 'fr': 'Pourquoi nous', 'en': 'Why us'}
RECHT = {'en': 'Legal notice', 'ro': 'Date legale', 'nl': 'Juridische informatie',
         'sv': 'Juridisk information', 'pl': 'Nota prawna', 'fr': 'Mentions légales', 'hu': 'Jogi információk'}
WA = {'en': 'Enquire on WhatsApp', 'ro': 'Solicită pe WhatsApp', 'pl': 'Zapytaj przez WhatsApp',
      'sv': 'Fråga via WhatsApp', 'fr': 'Demander sur WhatsApp', 'nl': 'Aanvragen via WhatsApp',
      'hu': 'Érdeklődj a WhatsAppon'}
PH = {'pl': 'np. 4 i 7', 'en': 'e.g. 4 and 7', 'nl': 'bijv. 4 en 7', 'sv': 't.ex. 4 och 7',
      'ro': 'ex. 4 și 7', 'fr': 'p. ex. 4 et 7', 'hu': 'pl. 4 és 7'}

def bearbeite(f):
    s = open(f, encoding='utf-8').read()
    L = lang(s)
    if L == 'de' or L not in RECHT:
        return 0
    vorher = s
    # 1. Menüpunkt
    if L in MENUE:
        s = s.replace('>Warum wir<', '>' + MENUE[L] + '<')
    # 2. Fußzeile: deutsches Wort in Klammern raus
    s = re.sub(r'\((?:Impressum)\)', '', s)
    s = re.sub(r'\s{2,}</a>', '</a>', s)
    # nur "Impressum" als Linktext
    s = s.replace('>Impressum<', '>' + RECHT[L] + '<')
    # Verweise in fremdsprachigen Sätzen
    s = s.replace('Dovada în Impressum.', 'Dovada în Date legale.')
    s = s.replace('Dovada este în Impressum.', 'Dovada este în Date legale.')
    s = s.replace('Toate excursiile · Impressum', 'Toate excursiile · Date legale')
    s = s.replace('Bevis i Impressum.', 'Bevis i Juridisk information.')
    # 3. WhatsApp-Tooltip
    if L in WA:
        s = s.replace('title="Per WhatsApp anfragen"', 'title="' + WA[L] + '"')
        s = s.replace('title="Tour per WhatsApp anfragen"', 'title="' + WA[L] + '"')
        s = s.replace('aria-label="Per WhatsApp anfragen"', 'aria-label="' + WA[L] + '"')
    # 6. Platzhalter
    if L in PH:
        s = s.replace('z. B. 4 und 7', PH[L])
    if s != vorher:
        open(f, 'w', encoding='utf-8').write(s)
        return 1
    return 0

n = 0
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith('egypt-2027/ar'):
        continue
    n += bearbeite(f)
print("geänderte Seiten:", n)
