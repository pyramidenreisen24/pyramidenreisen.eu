#!/usr/bin/env python3
"""Hotelseiten: Block "Touren mit Abholung in diesem Hotel".

Nimmt die Abholgebiete aus den Tourseiten (Satz mit "Abholung"), ordnet jeder
Hotelseite ihr Gebiet zu (Dateiname, sonst Ueberschrift) und verlinkt bis zu
sechs Touren, die dort abholen, plus den Kategorie-Hub der Region.
"""
import glob, re, json, collections, sys

HUB = {'Hurghada': 'touren-hurghada.html', 'El Gouna': 'el-gouna-ausfluege.html',
       'Makadi Bay': 'makadi-bay-ausfluege.html', 'Sahl Hasheesh': 'sahl-hasheesh-ausfluege.html',
       'Soma Bay': 'soma-bay-ausfluege.html', 'Safaga': 'safaga-ausfluege.html',
       'El Quseir': 'el-quseir-ausfluege.html', 'Marsa Alam': 'marsa-alam-ausfluege.html',
       'Port Ghalib': 'marsa-alam-ausfluege.html', 'Abu Soma': 'soma-bay-ausfluege.html',
       'Abu Dabbab': 'marsa-alam-ausfluege.html', 'Coraya Bay': 'marsa-alam-ausfluege.html'}
PRIORITAET = ['white-island', 'quad-makadi', 'speedboot', 'reiten', 'pferde', 'hammam', 'spa', 'massage']

def h1(p):
    s = open(p, encoding='utf-8', errors='ignore').read()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else None

def kurz(titel, andere):
    worte = titel.split(); gem = []
    for i in range(min(len(w) for w in [worte] + [a.split() for a in andere])):
        k = {a.split()[i] for a in andere}
        if len(k) == 1 and worte[i] == k.pop(): gem.append(worte[i])
        else: break
    rest = ' '.join(worte[len(gem):]).strip(' –-,:')
    for tr in [' – ', ' - ', ': ']:
        if tr in rest:
            teil = rest.split(tr)[0].strip()
            if teil: rest = teil; break
    return rest or titel

def main():
    abholung = json.load(open('/tmp/abholung.json'))
    graf = json.load(open('/tmp/linkgraph.json'))['eingehend']
    gebiete = sorted({g for v in abholung.values() for g in v})
    gebaut = 0; links = 0; ohne_gebiet = 0
    for f in sorted(glob.glob('hotels/*.html')):
        s = open(f, encoding='utf-8', errors='ignore').read()
        if 'class="card hotel-touren"' in s: continue
        text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)))
        gefunden = None
        for g in gebiete:
            if g.lower().replace(' ', '-') in f.lower(): gefunden = g; break
        if not gefunden:
            for g in gebiete:
                if g in text[:1500]: gefunden = g; break
        if not gefunden:
            ohne_gebiet += 1; continue
        kandidaten = [t for t, gs in abholung.items()
                      if gefunden in gs and t != f and not re.search(r'(^|/)(hotels|hotelek|hoteluri|hotell|hotele)/', t)]
        if not kandidaten: ohne_gebiet += 1; continue
        def rang(t):
            prio = next((i for i, p in enumerate(PRIORITAET) if p in t), 99)
            return (prio, graf.get(t, 0), t)
        kandidaten.sort(key=rang)
        auswahl = kandidaten[:6]
        titel = [h1(t) or t for t in auswahl]
        anker = [kurz(x, [y for y in titel if y != x]) for x in titel]
        z = collections.Counter(anker)
        anker = [(a if z[a] == 1 else t) for a, t in zip(anker, titel)]
        zeilen = '\n'.join('<li><a href="/%s">%s</a></li>' % (t, a) for t, a in zip(auswahl, anker))
        hub = HUB.get(gefunden, 'touren-hurghada.html')
        block = ('\n<div class="card hotel-touren">\n<h2>Touren mit Abholung in diesem Hotel</h2>\n'
                 '<ul class="clean">\n%s\n</ul>\n<p><a href="/%s">Alle Touren ab %s</a></p>\n</div>\n'
                 % (zeilen, hub, gefunden))
        s = s.replace('</main>', block + '</main>', 1)
        open(f, 'w', encoding='utf-8').write(s)
        gebaut += 1; links += len(auswahl)
    print('Hotelseiten mit Block:', gebaut, '| Links auf Touren:', links, '| ohne Gebiet:', ohne_gebiet)

if __name__ == '__main__':
    main()
