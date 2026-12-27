#!/usr/bin/env python3
"""Findet Seiten, bei denen ein Inhaltsblock ueber der H1 steht."""
import re, glob, collections

def sprache(f):
    m = re.match(r'(en|fr|hu|nl|pl|ro|sv|ar)/', f)
    if m: return m.group(1)
    if f.startswith('egypt-2027/'): return 'egypt-2027'
    return 'de'

def typ(f, s):
    if re.search(r'/(hotels|hotelek|hotell|hoteluri)/', f): return 'Hotel'
    if re.search(r'impressum|datenschutz|privacy|confidentialite|adatvedelem|conditions|agb|termeni|feltetelek|annulation|stornierung|widerruf|terms|confidentialite|politique', f): return 'Rechtstext'
    if '/guides/' in f: return 'Ratgeber'
    if 'booking-request' in s: return 'Tourseite'
    if re.search(r'(touren-hurghada|toutes-les-excursions|osszes-kirandulas|alla-utflykter|wszystkie-wycieczki|toate-excursiile|alle-excursies|tours-hurghada|alle-pages|toutes-les-pages|alla-sidor)', f): return 'Listenseite'
    return 'Seite'

treffer = collections.Counter(); typen = collections.Counter(); muster = collections.Counter(); beispiele = {}
gesamt = collections.Counter()
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith('_internal'):
        continue
    s = open(f, encoding='utf-8', errors='replace').read()
    if not re.search(r'<html[^>]*lang="[a-z]{2}', s):
        continue
    i = s.find('<main')
    j = s.find('<h1', i)
    if i < 0 or j < 0:
        continue
    lang = sprache(f); t = typ(f, s)
    gesamt[lang] += 1
    vor = s[i:j]
    vor = re.sub(r'<(script|style|svg|nav)\b.*?</\1>', ' ', vor, flags=re.S | re.I)
    vor = re.sub(r'<[^>]+>', ' ', vor)
    vor = re.sub(r'&[a-z]+;', ' ', vor)
    text = re.sub(r'\s+', ' ', vor).strip()
    bloecke = re.findall(r'<(div|section|p|ul|table)[^>]*class="([^"]*)"', s[i:j])
    inhalt = [b for b in bloecke if re.search(r'card|grid|box|wrap|intro|hero', b[1])]
    if len(text) > 3 or inhalt:
        treffer[lang] += 1
        typen[(lang, t)] += 1
        m = inhalt[0] if inhalt else ('p', '-')
        muster[(m[0], m[1].split()[0] if m[1] else '-')] += 1
        beispiele.setdefault((lang, t), f)

print("Sprache | Seiten | Block über H1")
for l in sorted(gesamt):
    print(f"{l:11} {gesamt[l]:6} {treffer[l]:6}")
print("\nSeitentyp | Anzahl")
for (l, t), c in sorted(typen.items(), key=lambda x: -x[1])[:14]:
    print(f"{t:12} {l:4} {c:5}   z.B. {beispiele[(l, t)]}")
print("\nMuster (Tag, Klasse):")
for k, v in muster.most_common(8):
    print("  ", k, v)
