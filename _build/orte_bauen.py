#!/usr/bin/env python3
"""Legt _build/orte.json an: je Ort die Seite, ihre Sprachfassungen, die Touren,
die sie verlinkt, und die Nachbarorte. Grundlage sind die Seiten selbst."""
import glob, json, re, os

ORTE = [
    ("Hurghada", "touren-hurghada.html"),
    ("Makadi Bay", "makadi-bay-ausfluege.html"),
    ("Sahl Hasheesh", "sahl-hasheesh-ausfluege.html"),
    ("Soma Bay", "soma-bay-ausfluege.html"),
    ("El Gouna", "el-gouna-ausfluege.html"),
    ("Safaga", "safaga-ausfluege.html"),
    ("El Quseir", "el-quseir-ausfluege.html"),
    ("Port Ghalib", "port-ghalib-ausfluege.html"),
    ("Marsa Alam", "marsa-alam-ausfluege.html"),
    ("Luxor", "luxor-ausfluege-hurghada.html"),
    ("Kairo", "kairo-ausfluege-hurghada.html"),
]
NACHBARN = {
    "Hurghada": ["Makadi Bay", "Sahl Hasheesh", "Soma Bay", "El Gouna"],
    "Makadi Bay": ["Hurghada", "Sahl Hasheesh", "Soma Bay"],
    "Sahl Hasheesh": ["Hurghada", "Makadi Bay", "Soma Bay"],
    "Soma Bay": ["Hurghada", "Safaga", "Sahl Hasheesh"],
    "El Gouna": ["Hurghada"],
    "Safaga": ["Soma Bay", "El Quseir"],
    "El Quseir": ["Safaga", "Port Ghalib"],
    "Port Ghalib": ["El Quseir", "Marsa Alam"],
    "Marsa Alam": ["Port Ghalib", "El Quseir"],
    "Luxor": ["Assuan", "Kairo"],
    "Kairo": ["Alexandria", "Luxor"],
}
# Seiten, die keine Tourseiten sind
KEINE_TOUR = re.compile(r'(ausfluege|alle-|preise|impressum|datenschutz|agb|widerruf|kontakt|ratgeber|hotels|index|'
                        r'links|sehenswuerdigkeiten|reiseplaner|tagesplaner|bootswetter|quad-touren|bootstouren|'
                        r'seereisen|tauch|schnorchelausfluege|makadi-bay-ausfluege|ausfluege-|flughafen|staedte)')

def sprachen(f):
    s = open(f, encoding='utf-8').read()
    out = {}
    for l, u in re.findall(r'<link rel="alternate" hreflang="([a-z]{2})" href="https://pyramidenreisen\.eu/([^"]*)">', s):
        out.setdefault(l, '/' + u)
    return out

ORTS_SEITEN = {'/' + s for _, s in ORTE}
daten = {}
for name, seite in ORTE:
    if not os.path.exists(seite):
        print("  fehlt:", seite); continue
    s = open(seite, encoding='utf-8').read()
    m = re.search(r'<main[^>]*>(.*)</main>', s, re.S)
    links = []
    for h in re.findall(r'href="(/[^"#?]+\.html)"', m.group(1) if m else ''):
        p = h.lstrip('/')
        if p in links or not os.path.exists(p) or KEINE_TOUR.search(p) or ('/' + p) in ORTS_SEITEN:
            continue
        t = open(p, encoding='utf-8').read()
        if 'data-preis' in t or '"TouristTrip"' in t:
            links.append(p)
    daten[name] = {"seite": "/" + seite, "sprachen": sprachen(seite),
                   "touren": sorted(links), "nachbarn": NACHBARN.get(name, [])}
json.dump(daten, open('_build/orte.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
print("Orte:", len(daten), "| Touren insgesamt:", sum(len(v['touren']) for v in daten.values()))
for k, v in daten.items():
    print(f"  {k:14} {len(v['sprachen'])} Spr | {len(v['touren']):2} Touren | {v['seite']}")
