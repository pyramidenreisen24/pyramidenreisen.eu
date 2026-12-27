#!/usr/bin/env python3
"""Ersetzt deutsche FAQ-JSON-LD-Texte durch die sichtbaren FAQ-Texte derselben Seite."""
import re, glob, json, sys

DE_STRICT = re.compile(r"\b(ich|nicht|und|für|ist|sind|gibt|kann|muss|zum|zur|beim|ihnen|bitte|uhr|preis|preise|ausflug|ausflüge|kinder|anzahlung|vorauszahlung|betreuung|abholung|abfahrt|rückfahrt|reiseleiter|eintritt|inklusive|bezahlt|bezahlen|kostet|wann|warum|auch|oder|ohne|wird|werden|ihre|ihren|keine|tage|tagen|nacht|nöchte|möchten|des|dem|den|von|am|eine|einen|einer)\b", re.I)
DE_WEICH = re.compile(r"\b(der|die|das|mit|pro|person|personen|hotel|stunden|frei|enthalten|vor|nach|bei|aus|auf|erst|ganzen)\b", re.I)


def ist_de(t, lang):
    n = len(set(w.lower() for w in DE_STRICT.findall(t)))
    if lang != 'nl':
        n += len(set(w.lower() for w in DE_WEICH.findall(t)))
    return n >= 2


def sichtbare_faq(s):
    """Liste (frage, antwort) aus dem sichtbaren FAQ-Bereich."""
    paare = []
    for m in re.finditer(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', s, re.S):
        q = re.sub(r'<[^>]+>', ' ', m.group(1))
        a = re.sub(r'<[^>]+>', ' ', m.group(2))
        q = re.sub(r'\s+', ' ', q).strip()
        a = re.sub(r'\s+', ' ', a).strip()
        if q and a:
            paare.append((q, a))
    if not paare:
        for m in re.finditer(r'<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>', s, re.S):
            q = re.sub(r'<[^>]+>', ' ', m.group(1))
            a = re.sub(r'<[^>]+>', ' ', m.group(2))
            q = re.sub(r'\s+', ' ', q).strip()
            a = re.sub(r'\s+', ' ', a).strip()
            if q and a:
                paare.append((q, a))
    return paare


def saetze(o, acc):
    if isinstance(o, dict):
        for k, v in o.items():
            saetze(v, acc)
    elif isinstance(o, list):
        for v in o:
            saetze(v, acc)
    elif isinstance(o, str):
        acc.append(o)


trocken = '--apply' not in sys.argv
stat = {'seiten': 0, 'bloecke': 0, 'qa': 0, 'uebersprungen': [], 'deutsch_sichtbar': [], 'rest': []}

for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith('_internal'):
        continue
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    if not m:
        continue
    lang = m.group(1).lower()[:2]
    if lang == 'de':
        continue
    neu = s
    geaendert = False
    for b in re.finditer(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', s, re.S):
        try:
            d = json.loads(b.group(2))
        except Exception:
            continue
        if not isinstance(d, dict):
            continue
        knoten = [d] + [x for x in (d.get('@graph') or []) if isinstance(x, dict)]
        faq = [x for x in knoten if x.get('@type') == 'FAQPage']
        if not faq:
            continue
        acc = []
        saetze(d, acc)
        if not any(ist_de(t, lang) for t in acc):
            continue
        paare = sichtbare_faq(s)
        qs = faq[0].get('mainEntity') or []
        if len(paare) < len(qs):
            stat['uebersprungen'].append(f + f" (sichtbar {len(paare)} / ld {len(qs)})")
            continue
        if any(ist_de(q, lang) or ist_de(a, lang) for q, a in paare[:len(qs)]):
            stat['deutsch_sichtbar'].append(f)
            continue
        for i, q in enumerate(qs):
            q['name'] = paare[i][0]
            q.setdefault('acceptedAnswer', {})['text'] = paare[i][1]
            stat['qa'] += 1
        stat['bloecke'] += 1
        geaendert = True
        neu = neu.replace(b.group(0), b.group(1) + json.dumps(d, ensure_ascii=False, indent=2) + b.group(3), 1)
    if geaendert:
        stat['seiten'] += 1
        if not trocken:
            open(f, 'w', encoding='utf-8').write(neu)

print(("TROCKENLAUF " if trocken else "GESCHRIEBEN ") + f"Seiten: {stat['seiten']} | FAQ-Blöcke: {stat['bloecke']} | Fragen/Antworten: {stat['qa']}")
print("übersprungen (sichtbar weniger als LD):", len(stat['uebersprungen']))
for x in stat['uebersprungen'][:8]:
    print("   ", x)
print("sichtbar noch deutsch:", len(stat['deutsch_sichtbar']))
for x in stat['deutsch_sichtbar'][:12]:
    print("   ", x)
