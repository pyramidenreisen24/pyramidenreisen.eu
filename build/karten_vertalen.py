#!/usr/bin/env python3
"""Vertaalt de teksten in het kaartblok (aria-label en de data-map JSON) per taal."""
import re, sys, html, json

NAMEN = {
 "hu": {
  "Karte der Route": "Az útvonal térképe",
  "Hotelabholung in Hurghada": "Átvétel a szállodától Hurghadában",
  "Marina Hurghada": "Hurghada marina",
  "Ablegen mit dem Speedboot": "Indulás a speedboattal",
  "Dolphin House, Shaab El Erg": "Dolphin House, Shaab El Erg",
  "Riffgebiet nördlich von Hurghada": "Zátonyterület Hurghadától északra",
  "Route: Hotel, Marina und Magawish Island": "Útvonal: szálloda, marina és Magawish sziget",
  "Ablegen": "Indulás",
  "Magawish Island": "Magawish sziget",
  "Insel mit Strand und Riff davor": "Sziget strandra és előtte zátony",
  "Route: Giftun-Nationalpark und Eden Island": "Útvonal: Giftun nemzeti park és Eden sziget",
  "Giftun-Nationalpark": "Giftun nemzeti park",
  "Riff- und Schnorchelgebiet": "Zátony- és snorkelterület",
  "Eden Island": "Eden sziget",
  "Strand mit Liegen und Buffet": "Strand napozóágyakkal és büfével",
  "Lage: Hotel und Mini Egypt Park": "Fekvés: szálloda és Mini Egypt Park",
  "Ägyptens Sehenswürdigkeiten im Miniaturformat": "Egyiptom nevezetességei kicsinyítve",
  "Lage: Hotel und Hurghada Grand Aquarium": "Fekvés: szálloda és Hurghada Grand Aquarium",
  "Aquarium, Unterwassertunnel, Zoo und Wadi Al Hitan Museum": "Akvárium, üvegalagút, állatkert és Wadi Al Hitan Múzeum",
  "Route: Hotel, Abu Tig Marina und der Segeltörn": "Útvonal: szálloda, Abu Tig Marina és a vitorlás út",
  "Abu Tig Marina, El Gouna": "Abu Tig Marina, El Gouna",
  "Einschiffen auf den Katamaran": "Beszállás a katamaránra",
  "Route: die beiden Klöster in der Wüste": "Útvonal: a két kolostor a sivatagban",
  "Abholung am Hotel in Hurghada": "Átvétel a szállodától Hurghadában",
  "Kloster St. Antonius": "Szent Antal-kolostor",
  "Das älteste Kloster Ägyptens": "Egyiptom legrégebbi kolostora",
  "Kloster St. Paulus": "Szent Pál-kolostor",
  "Rund 30 Kilometer südlich": "Körülbelül 30 kilométerre délre",
  "Route: über Qena zum Tempel von Dendera": "Útvonal: Qenán át a denderai templomhoz",
  "Qena": "Qena",
  "Durchfahrt am Nil": "Áthaladás a Nílusnál",
  "Tempel von Dendera": "Denderai templom",
  "Die besterhaltene Tempelanlage Ägyptens": "Egyiptom legjobb állapotban fennmaradt temploma",
  "Route: Hotel, Abu Tig Marina und Downtown El Gouna": "Útvonal: szálloda, Abu Tig Marina és Downtown El Gouna",
  "Hafen mit Yachten und Promenade": "Kikötő jachtokkal és sétány",
  "Downtown El Gouna": "Downtown El Gouna",
  "Zentrum mit Läden, Plätzen und Lagunen": "Központ üzletekkel, terekkel és lagúnákkal",
 },
}

def run(path, lang):
    m = NAMEN.get(lang)
    if not m: print("  !! geen woordenlijst voor", lang); return
    t = open(path, encoding='utf-8').read(); o = t
    for a, b in m.items():
        t = t.replace('aria-label="%s"' % a, 'aria-label="%s"' % b)
    def fix(mm):
        d = json.loads(html.unescape(mm.group(1)))
        rest = []
        for s in d.get("stops", []):
            for k in ("name", "note"):
                if k in s:
                    if s[k] in m: s[k] = m[s[k]]
                    else: rest.append(s[k])
        return 'data-map="%s"' % html.escape(json.dumps(d, ensure_ascii=False), quote=True)
    t = re.sub(r'data-map="([^"]+)"', fix, t)
    if t != o: open(path, 'w', encoding='utf-8').write(t)
    offen = [x for x in re.findall(r'"name": "([^"]+)"', t) if x not in m.values()]
    print("  kaart vertaald:", t != o, "| onvertaald:", offen[:5])

if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2])
