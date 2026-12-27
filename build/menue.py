#!/usr/bin/env python3
"""Menü in allen sieben Nicht-Deutsch-Sprachen auf neun Punkte bringen.
Vorhandene Themenseite wird verlinkt, sonst die Liste der Sprache."""
import re, glob

DE_ZIELE = ['bootstouren-inseln-hurghada.html', 'wuestensafaris-hurghada.html', 'kultur-geschichte-hurghada.html',
            'tauchen-padi-hurghada.html', 'nilkreuzfahrten-hurghada.html', 'marsa-alam-ausfluege.html',
            'touren-hurghada.html', 'sonnenfinsternis-2027-luxor.html', 'fluege-aegypten.html']
LISTE = {'en': '/en/tours-hurghada.html', 'nl': '/nl/alle-excursies.html', 'fr': '/fr/toutes-les-excursions.html',
         'hu': '/hu/osszes-kirandulas.html', 'sv': '/sv/alla-utflykter.html', 'pl': '/pl/wszystkie-wycieczki.html',
         'ro': '/ro/toate-paginile.html'}
LABEL = {
 'en': ['Boat trips & islands', 'Desert safaris', 'Culture & history', 'Diving & PADI', 'Nile cruises',
        'Marsa Alam', 'All tours', 'Solar eclipse 2027', 'Flights'],
 'nl': ['Boottochten & eilanden', 'Woestijnsafari’s', 'Cultuur & geschiedenis', 'Duiken & PADI', 'Nijlreizen',
        'Marsa Alam', 'Alle excursies', 'Zonsverduistering 2027', 'Vluchten'],
 'fr': ['Excursions en bateau', 'Safaris dans le désert', 'Culture & histoire', 'Plongée & PADI', 'Croisières sur le Nil',
        'Marsa Alam', 'Toutes les excursions', 'Éclipse 2027', 'Vols'],
 'hu': ['Hajóutak és szigetek', 'Sivatagi szafarik', 'Kultúra és történelem', 'Búvárkodás és PADI', 'Nílusi hajóutak',
        'Marsa Alam', 'Összes kirándulás', 'Napfogyatkozás 2027', 'Repülőjáratok'],
 'sv': ['Båtturer & öar', 'Ökensafari', 'Kultur & historia', 'Dykning & PADI', 'Nilkryssningar',
        'Marsa Alam', 'Alla utflykter', 'Solrörmörkelse 2027', 'Flyg'],
 'pl': ['Rejsy i wyspy', 'Safari po pustyni', 'Kultura i historia', 'Nurkowanie i PADI', 'Rejsy po Nilu',
        'Marsa Alam', 'Wszystkie wycieczki', 'Zaćmienie 2027', 'Loty'],
 'ro': ['Excursii cu barca și insule', 'Safari în deșert', 'Cultură și istorie', 'Scufundări și PADI', 'Croaziere pe Nil',
        'Marsa Alam', 'Toate excursiile', 'Eclipsa 2027', 'Zboruri'],
}
LABEL['sv'][7] = 'Solformörkelse 2027'

# vorhandene Seiten je Sprache
vorhanden = {}
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else '?'
    if L not in LISTE: continue
    d = re.search(r'<link rel="alternate" hreflang="de" href="https://pyramidenreisen\.eu/([^"]*)"', s)
    if d and d.group(1) in DE_ZIELE:
        vorhanden.setdefault((L, d.group(1)), '/' + f)

n = 0
for L in LISTE:
    teile = []
    for i, ziel in enumerate(DE_ZIELE):
        href = vorhanden.get((L, ziel), LISTE[L])
        teile.append(f'<a href="{href}">{LABEL[L][i]}</a>')
    inhalt = ''.join(teile)
    for f in glob.glob('**/*.html', recursive=True):
        s = open(f, encoding='utf-8', errors='replace').read()
        m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
        if not m or m.group(1).lower()[:2] != L: continue
        if 'class="tr-nav-in"' not in s: continue
        neu = re.sub(r'(<div class="tr-nav-in">).*?(</div>)', lambda mm: mm.group(1) + inhalt + mm.group(2), s, count=1, flags=re.S)
        if neu != s:
            open(f, 'w', encoding='utf-8').write(neu); n += 1
    print(L, "Menü:", [t.split('>')[0] for t in teile][:2], "...")
print("Seiten mit neuem Menü:", n)
