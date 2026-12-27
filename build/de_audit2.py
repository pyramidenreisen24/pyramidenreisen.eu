#!/usr/bin/env python3
"""Strengere Suche nach deutschem Text im sichtbaren Teil nicht-deutscher Seiten."""
import re, glob, collections
STRIKT = re.compile(r"\b(ich|nicht|und|für|ist|sind|gibt|kann|muss|zum|zur|beim|ihnen|bitte|uhr|preis|preise|ausflug|ausflüge|kinder|anzahlung|vorauszahlung|betreuung|abholung|abfahrt|rückfahrt|reiseleiter|eintritt|inklusive|bezahlt|bezahlen|kostet|wann|warum|auch|oder|ohne|wird|werden|ihre|ihren|keine|tage|tagen|nacht|möchte|möchten|des|dem|den|von|am|eine|einen|einer|wie|was|wo|wir|sie|ihr|dauert|hinfährt|abgeholt)\b", re.I)
WEICH = re.compile(r"\b(der|die|das|mit|pro|person|personen|hotel|stunden|frei|enthalten|vor|nach|bei|aus|auf|erst|ganzen|nur|schon|immer|sehr)\b", re.I)
AUS = re.compile(r"^(impressum|datenschutz|agb|widerruf|kontakt|startseite|zurück|weiter|suchen|menü|schließen|cookie|cookies|akzeptieren|ablehnen|einstellungen)$", re.I)
def ist_de(t, lang):
    n = len(set(w.lower() for w in STRIKT.findall(t)))
    if lang != 'nl': n += len(set(w.lower() for w in WEICH.findall(t)))
    return n >= 2
rows = []
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith('_internal'): continue
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    if not m or m.group(1).lower()[:2] == 'de': continue
    lang = m.group(1).lower()[:2]
    s2 = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', s, flags=re.S|re.I)
    stuecke = [(x, 'text') for x in re.findall(r'>([^<>]{4,})<', s2)]
    for attr in ('alt', 'placeholder', 'title', 'aria-label', 'content'):
        stuecke += [(x, attr) for x in re.findall(attr + r'="([^"]{4,})"', s, re.I)]
    for t, art in stuecke:
        t = re.sub(r'\s+', ' ', t).strip()
        if not t or AUS.match(t) or not re.search(r'[a-zA-ZäöüÄÖÜß]', t): continue
        if ist_de(t, lang):
            rows.append((lang, f, art, t[:200]))
with open('/tmp/de_audit2.csv', 'w', encoding='utf-8') as fh:
    fh.write('sprache;datei;art;text\n')
    for r in rows: fh.write(';'.join(x.replace('\n', ' ') for x in r) + '\n')
print("Treffer:", len(rows))
for l, c in collections.Counter(r[0] for r in rows).most_common(): print(f"  {l}: {c}")
for r in rows[:15]: print("  ", r[0], r[1], '|', r[3][:110])
