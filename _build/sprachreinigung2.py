#!/usr/bin/env python3
"""Inhaltsstellen, Datumsformate und Bild-Alt-Texte auf nicht-deutschen Seiten."""
import re, glob
from collections import defaultdict

def lang(s):
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    return m.group(1).lower()[:2] if m else '?'

# 1. Inhaltsstellen: (Sprache, deutscher Text, Ersatz)
INHALT = [
 ('ro','Mittagessen an beiden Tagen','Prânz în ambele zile'),
 ('ro','Mittagessen an allen drei Tagen','Prânz în toate cele trei zile'),
 ('ro','Mittagessen in Assuan an beiden Tagen','Prânz la Assuan în ambele zile'),
 ('ro','Mittagessen in einem Restaurant','Prânz la restaurant'),
 ('ro','Mittagessen','Prânz'),
 ('ro','Abendessen','Cină'),
 ('ro','Getränke','Băuturi'),
 ('ro','Privater Reiseleiter an allen drei Tagen','Ghid privat în toate cele trei zile'),
 ('ro','Privater Reiseleiter','Ghid privat'),
 ('ro','Reiseleiter an beiden Tagen','Ghid în ambele zile'),
 ('ro','Luxor Tagesausflug ab Marsa Alam','Excursie de o zi la Luxor din Marsa Alam'),
 ('ro','Assuan Tagesausflug ab Marsa Alam','Excursie de o zi la Assuan din Marsa Alam'),
 ('ro','Luxor Tagesausflug','Excursie de o zi la Luxor'),
 ('ro','Kairo Ausflug – Pyramiden &amp; Grand Egyptian Museum','Excursie la Cairo – Piramide &amp; Grand Egyptian Museum'),
 ('ro','Quad Ausflug Hurghada','Excursie cu quad în Hurghada'),
 ('ro','Dendera-Tempel ab Hurghada','Templul Dendera din Hurghada'),
 ('ro','79 € pro Person für o zi întreagă, inklusive Privattour, Reiseleiter, Eintritten und Mittagessen.',
       '79 € de persoană pentru o zi întreagă, inclusiv tur privat, ghid, bilete de intrare și prânz.'),
 ('en','Orange Bay Hurghada: so läuft der 8-Stunden-Ausflug ab','Orange Bay Hurghada: how the 8-hour trip runs'),
 ('en','8–16 Uhr','8 am–4 pm'),
 ('pl','Reiten am Strand und in der Wüste','Jazda konna po plaży i pustyni'),
 ('en','Hurghada für Gäste aus Deutschland','Hurghada for guests from Germany'),
 ('en','Hurghada für Gäste aus Österreich','Hurghada for guests from Austria'),
 ('en','Hurghada für Gäste aus der Schweiz','Hurghada for guests from Switzerland'),
 ('fr','Hurghada für Gäste aus Deutschland','Hurghada pour les voyageurs d’Allemagne'),
 ('fr','Hurghada für Gäste aus Österreich','Hurghada pour les voyageurs d’Autriche'),
 ('fr','Hurghada für Gäste aus der Schweiz','Hurghada pour les voyageurs de Suisse'),
 ('nl','Hurghada für Gäste aus Deutschland','Hurghada voor gasten uit Duitsland'),
 ('nl','Hurghada für Gäste aus Österreich','Hurghada voor gasten uit Oostenrijk'),
 ('nl','Hurghada für Gäste aus der Schweiz','Hurghada voor gasten uit Zwitserland'),
]
# 2. Datumsformate je Sprache
MON = {'en':['January','February','March','April','May','June','July','August','September','October','November','December'],
       'ro':['ianuarie','februarie','martie','aprilie','mai','iunie','iulie','august','septembrie','octombrie','noiembrie','decembrie'],
       'fr':['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],
       'sv':['januari','februari','mars','april','maj','juni','juli','augusti','september','oktober','november','december'],
       'pl':['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca','sierpnia','września','października','listopada','grudnia'],
       'nl':['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december'],
       'hu':['január','február','március','április','május','június','július','augusztus','szeptember','október','november','december']}

def datum(s, L):
    if L not in MON: return s
    def ers(m):
        d, mo, y = int(m.group(1)), int(m.group(2)), m.group(3)
        if not (1 <= mo <= 12): return m.group(0)
        if L == 'en': return f"{d} {MON['en'][mo-1]} {y}"
        if L in ('fr','ro'): return f"{d} {MON[L][mo-1]} {y}"
        return f"{d} {MON[L][mo-1]} {y}"
    return re.sub(r'\b(\d{1,2})\.(\d{1,2})\.(\d{4})\b', ers, s)

# 3. Alt-Texte: gleiche Bildquelle in derselben Sprache mit richtigem Alt übernehmen
def ist_deutsch(t, L):
    if not t or 'Tünnes Reisen' in t: return False
    return bool(re.search(r'\b(der|die|das|und|für|mit|bei|im|am|von|nach|ohne|über|unter|zum|zur|auf|aus|dem|den|des|einer|eines)\b', t))

n = 0
seiten = [f for f in glob.glob('**/*.html', recursive=True) if not f.startswith('egypt-2027/ar')]
for f in seiten:
    s = open(f, encoding='utf-8').read()
    L = lang(s)
    if L == 'de': continue
    vorher = s
    for sp, alt, neu in INHALT:
        if sp == L: s = s.replace(alt, neu)
    s = datum(s, L)
    if s != vorher:
        open(f, 'w', encoding='utf-8').write(s)
        n += 1
print("Inhalt/Datum geändert:", n)

# Alt-Texte über die Bildquelle
gut = defaultdict(dict)
for f in seiten:
    s = open(f, encoding='utf-8').read(); L = lang(s)
    for m in re.finditer(r'<img[^>]*src="([^"]+)"[^>]*alt="([^"]*)"', s):
        if m.group(2) and not ist_deutsch(m.group(2), L):
            gut[L].setdefault(m.group(1), m.group(2))
n2 = 0; offen = 0
for f in seiten:
    s = open(f, encoding='utf-8').read(); L = lang(s)
    if L == 'de': continue
    neu = s
    for m in re.finditer(r'(<img[^>]*src="([^"]+)"[^>]*alt=")([^"]*)(")', s):
        src, alt = m.group(2), m.group(3)
        if ist_deutsch(alt, L):
            if src in gut[L]:
                neu = neu.replace(m.group(0), m.group(1) + gut[L][src] + m.group(4))
            else:
                offen += 1
    if neu != s:
        open(f, 'w', encoding='utf-8').write(neu); n2 += 1
print("Alt-Texte ersetzt auf", n2, "Seiten | ohne Vorlage:", offen)
