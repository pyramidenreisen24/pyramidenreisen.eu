import re, json, sys

d = json.load(open('/tmp/tourpages.json'))
res = {}
for u, v in d.items():
    t = open(v['file'], encoding='utf-8').read()
    txt = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = re.sub(r'\s+', ' ', txt)
    prices = sorted(set(re.findall(r'ab \d[\d.]* ?\u20ac[^.<]{0,30}', txt)))
    dur = sorted(set(re.findall(r'ca\. ?[\d,]+ ?(?:Std|Stunden)[^.<]{0,8}', txt)))
    low = txt.lower()
    def has(*ws):
        return any(w.lower() in low for w in ws)
    res[u] = dict(
        prices=prices[:4], dur=dur[:2],
        transfer=has('Hoteltransfer', 'Abholung vom Hotel', 'Abholung im Hotel', 'Abholung inklusive'),
        lunch=has('Mittagessen', 'Lunch', 'Buffet'),
        snorkel=bool(re.search(r'Schnorchelstopp', txt, re.I)),
        priv=has('private tour', 'privat', 'nur f\u00fcr euch'),
        grp=has('Gruppentour', 'Gruppenausflug', 'in der Gruppe'),
        hotel=has('Hotel'),
    )
    print('%-50s %-58s %-20s T=%d L=%d S=%d P=%d G=%d' % (
        u[:48], str(prices[:2])[:56], str(dur[:1])[:18],
        res[u]['transfer'], res[u]['lunch'], res[u]['snorkel'], res[u]['priv'], res[u]['grp']))
json.dump(res, open('/tmp/facts.json', 'w'), ensure_ascii=False, indent=1)
