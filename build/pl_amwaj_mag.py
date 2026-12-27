#!/usr/bin/env python3
import json, re, os

def fehlend(src, common):
    s = open(src, encoding='utf-8').read()
    m = re.search(r'<main[^>]*>(.*)</main>', s, re.S)
    ks = []
    for p in re.split(r'(<[^>]+>)', m.group(1)):
        if p.startswith('<') or not p.strip(): continue
        if '{' in p and '}' in p: continue
        k = p.strip()
        if k not in ks: ks.append(k)
    return [k for k in ks if k not in common]

def ogimg(src, what):
    s = open(src, encoding='utf-8').read()
    return re.search(r'<meta property="og:image" content="([^"]+)"', s).group(1), \
           re.search(r'<meta property="og:image:alt" content="([^"]*)"', s).group(1)

def write(name, src, out, url, title, desc, price, trip_name, trip_desc, trip_type, crumb2, crumb3, links, TR):
    c = json.load(open('build/pl-common.json', encoding='utf-8'))
    f = fehlend(src, c)
    assert len(f) == len(TR), (name, len(f), len(TR))
    img, alt = ogimg(src, name)
    cfg = {"lang": "pl", "common": "build/pl-common.json", "de": src,
           "donor": "pl/wyspa-mahmya-hurghada.html", "out": out,
           "de_url": "https://pyramidenreisen.eu/" + src, "url": url,
           "title": title, "desc": desc, "img": img, "og_alt": alt, "price": price,
           "trip_name": trip_name, "trip_desc": trip_desc, "trip_type": trip_type,
           "crumbs": [["Strona główna", "https://pyramidenreisen.eu/pl/"],
                      [crumb2, "https://pyramidenreisen.eu/pl/wszystkie-wycieczki.html"],
                      [crumb3, url]],
           "links": links, "attrs": {}, "map": dict(zip(f, TR))}
    p = 'build/pl-cfg/%s.json' % name
    json.dump(cfg, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(name, "cfg ok, fehlend", len(f))
