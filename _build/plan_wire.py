#!/usr/bin/env python3
"""Neue Planungsseite verdrahten: hreflang, Sprachleiste, Link von der Liste, Sitemap."""
import re, sys, glob

URL, LANG, HUB = sys.argv[1], sys.argv[2], sys.argv[3]
ALT = {'de': 'https://pyramidenreisen.eu/hurghada-ausfluege.html',
       'en': 'https://pyramidenreisen.eu/en/hurghada-excursions.html',
       'nl': 'https://pyramidenreisen.eu/nl/excursies-hurghada-keuze.html',
       'fr': 'https://pyramidenreisen.eu/fr/excursions-hurghada-choisir.html',
       'hu': 'https://pyramidenreisen.eu/hu/hurgadai-kirandulas-valasztas.html',
       'sv': 'https://pyramidenreisen.eu/sv/valja-utflykt-hurghada.html',
       'pl': 'https://pyramidenreisen.eu/pl/jaka-wycieczka-hurghada.html',
       'ro': 'https://pyramidenreisen.eu/ro/ce-excursie-hurghada.html'}
LABEL = {'en': 'Want to know which trip suits you?', 'nl': 'Nog niet zeker?', 'fr': 'Vous hésitez encore ?',
         'hu': 'Még nem tudod, melyiket?', 'sv': 'Vill du veta vilken utflykt som passar?',
         'pl': 'Nie wiesz, którą wybrać?', 'ro': 'Nu știi ce excursie să alegi?'}
TEXT = {'en': 'The decision guide goes through islands, desert, culture and diving, with pickup times, prices and what suits children:',
        'nl': 'De keuzegids loopt langs eilanden, woestijn, cultuur en duiken, met ophaaltijden, prijzen en wat bij kinderen past:',
        'fr': 'Le guide de choix passe en revue les îles, le désert, la culture et la plongée, avec les heures de prise en charge, les prix et ce qui convient aux enfants :',
        'hu': 'A választási útmutató végigveszi a szigeteket, a sivatagot, a kultúrát és a búvárkodást, elviteli időkkel, árakkal és azzal, mi jó gyerekekkel:',
        'sv': 'Valguiden går igenom öar, öken, kultur och dykning, med upphämtningstider, priser och vad som passar barn:',
        'pl': 'Przewodnik wyboru omawia wyspy, pustynię, kulturę i nurkowanie, z godzinami odbioru, cenami i tym, co pasuje dzieciom:',
        'ro': 'Ghidul de alegere trece prin insule, deșert, cultură și scufundări, cu orele de preluare, prețurile și ce se potrivește copiilor:'}
TITLE = {'en': 'Which excursion from Hurghada suits me?', 'nl': 'Welke excursie vanuit Hurghada past bij mij?',
         'fr': 'Quelle excursion depuis Hurghada me convient ?', 'hu': 'Melyik kirándulás Hurghadából illik hozzám?',
         'sv': 'Vilken utflykt från Hurghada passar mig?', 'pl': 'Która wycieczka z Hurghady pasuje do mnie?',
         'ro': 'Ce excursie din Hurghada mi se potrivește?'}

# 1. hreflang und Leiste auf allen Planungsseiten nachziehen
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    lg = m.group(1).lower()[:2] if m else '?'
    if lg != 'de' and f not in ('hurghada-ausfluege.html',) and not re.search(r'<link rel="canonical" href="https://pyramidenreisen\.eu/[^"]*(hurghada-excursions|excursies-hurghada-keuze|excursions-hurghada-choisir|hurgadai-kirandulas-valasztas|valja-utflykt-hurghada|jaka-wycieczka-hurghada|ce-excursie-hurghada)\.html"', s) and f != 'hurghada-ausfluege.html':
        continue
    if URL not in s:
        s = re.sub(r'(<link rel="alternate" hreflang="x-default" href="[^"]*">)',
                   f'<link rel="alternate" hreflang="{LANG}" href="{URL}">\n\\1', s, count=1)
    a = f'<a href="/{URL.split("pyramidenreisen.eu/")[1]}" hreflang="{LANG}" lang="{LANG}">{LANG.upper()}</a>'
    if 'class="tr-langbar"' in s and a not in s:
        s = re.sub(r'(<nav class="tr-langbar".*?</div>)', lambda m2: m2.group(1).replace('</div>', a + '</div>'), s, count=1, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s)

# 2. Link von der Liste
s = open(HUB, encoding='utf-8').read()
if URL.split('eu/')[1] not in s:
    k = s.find('<h1')
    block = (f'<div class="card" style="margin:0 0 18px"><p style="margin:0"><strong>{LABEL[LANG]}</strong> '
             f'{TEXT[LANG]} <a href="/{URL.split("eu/")[1]}">{TITLE[LANG]}</a></p></div>\n')
    open(HUB, 'w', encoding='utf-8').write(s[:k] + block + s[k:])

# 3. Sitemap
t = open('sitemap.xml', encoding='utf-8').read()
if URL not in t:
    open('sitemap.xml', 'w', encoding='utf-8').write(t.replace('</urlset>', f'<url><loc>{URL}</loc></url>\n</urlset>'))
print("verdrahtet:", URL)
