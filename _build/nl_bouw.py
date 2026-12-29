#!/usr/bin/env python3
"""Bouwt een Nederlandse tourpagina uit een Duitse bron + vertaallijst (JSON-config)."""
import re, json, sys, collections, os

def build(cfg_path):
    cfg = json.load(open(cfg_path, encoding='utf-8'))
    de = open(cfg['de'], encoding='utf-8').read()
    donor = open(cfg['donor'], encoding='utf-8').read()
    dm = re.search(r'<main[^>]*>(.*)</main>', de, re.S).group(1)
    parts = re.split(r'(<[^>]+>)', dm)
    tr = cfg.get('segments')
    tmap = cfg.get('map')
    if cfg.get('common'):
        base = json.load(open(cfg['common'], encoding='utf-8'))
        if tmap is not None: base.update(tmap)
        tmap = base
    out = []; idx = 0; missing = []
    for p in parts:
        if p.startswith('<') or not p.strip():
            out.append(p); continue
        if '{' in p and '}' in p:
            out.append(p); idx += 1; continue
        key = p.strip()
        if tmap is not None:
            if key in tmap:
                lead = p[:len(p) - len(p.lstrip())]
                trail = p[len(p.rstrip()):]
                out.append(lead + tmap[key].strip() + trail)
            else:
                missing.append(key); out.append(p)
        elif tr is not None and idx < len(tr) and tr[idx] is not None:
            lead = p[:len(p) - len(p.lstrip())]
            trail = p[len(p.rstrip()):]
            out.append(lead + tr[idx].strip() + trail)
        else:
            missing.append(idx); out.append(p)
        idx += 1
    if tr is not None and idx != len(tr):
        print(f"  !! segmente DE {idx} vs lijst {len(tr)}")
    if missing:
        # Eine fehlende Uebersetzung ist kein Warnhinweis: der deutsche Text
        # landet sonst Wort fuer Wort in der niederlaendischen Seite.
        raise SystemExit("NIEDERLAENDISCHE FASSUNG FEHLT (%d):\n  " % len(missing)
                         + "\n  ".join(str(m) for m in missing[:20]))
    main = re.search(r'<main[^>]*>', de).group(0) + "".join(out) + "</main>"
    pre = donor[:donor.find('<main')]; suf = donor[donor.find('</main>')+len('</main>'):]
    title, desc, url, img = cfg['title'], cfg['desc'], cfg['url'], cfg['img']

    def sub1(pat, repl, s):
        new, n = re.subn(pat, repl, s, count=1, flags=re.S)
        if n == 0: print("  !! niet vervangen:", pat[:45])
        return new
    pre = sub1(r'<title>.*?</title>', f'<title>{title}</title>', pre)
    pre = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
    pre = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', pre)
    pre = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', pre)
    pre = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
    pre = sub1(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{img}">', pre)
    pre = sub1(r'<meta property="og:image:alt" content="[^"]*">', f'<meta property="og:image:alt" content="{cfg["og_alt"]}">', pre)
    pre = sub1(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{img}">', pre)
    _lang = cfg.get("lang", "nl")
    _hs = [(l, h) for l, h in re.findall(r'<link rel="alternate" hreflang="([a-z-]+)" href="([^"]+)">', de) if l != "x-default"]
    _block = []; _seen = set()
    for _l, _h in _hs:
        if _l == _lang: _h = url
        _block.append((_l, _h)); _seen.add(_l)
    if _lang not in _seen: _block.append((_lang, url))
    _block.append(("x-default", cfg["de_url"]))
    alts = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (l, h) for l, h in _block) + "\n"
    pre = sub1(r'(?:<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*)+', alts, pre)
    crumb = json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i+1, "name": n, "item": u} for i, (n, u) in enumerate(cfg['crumbs'])]}]}, ensure_ascii=False)
    def _replace_graph(s):
        out = []; done = False
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            if '"@graph"' in m.group(1) and not done:
                out.append((m.start(), m.end())); done = True
        if not done:
            print("  !! kein @graph-Block gefunden")
            return s
        a, b = out[0]
        return s[:a] + f'<script type="application/ld+json">{crumb}</script>' + s[b:]
    pre = _replace_graph(pre)
    trip = {"@context": "https://schema.org", "@type": "TouristTrip", "name": cfg['trip_name'],
            "description": cfg['trip_desc'], "url": url, "inLanguage": cfg.get("lang", "nl"),
            "touristType": cfg['trip_type'],
            "provider": {"@id": "https://pyramidenreisen.eu/#organization"},
            "offers": {"@type": "Offer", "price": cfg['price'], "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": url, "priceValidUntil": "2027-12-31"},
            "image": img}
    pre = pre.replace("</head>", f'<script type="application/ld+json">{json.dumps(trip, ensure_ascii=False)}</script>\n</head>')
    page = pre + main + suf
    lang = cfg.get("lang", "nl")
    page = page.replace('<html lang="de">', f'<html lang="{lang}">')
    for a, b in cfg.get('attrs', {}).items():
        page = page.replace(f'"{a}"', f'"{b}"')
    for a, b in cfg.get('links', {}).items():
        page = page.replace(f'href="{a}"', f'href="{b}"')
    page = page.replace('href="/"', f'href="/{lang}/"')
    page = page.replace('wa.me/201026134719', 'wa.me/201281758065')
    # xsell-grid: alleen kaarten met een Nederlands doel
    m = re.search(r'(<div class="xsell-grid">)(.*?)(\n</div>)', page, re.S)
    if m:
        blocks = re.findall(r'<a class="xsell-card" href="([^"]+)">(.*?)</a>', m.group(2), re.S)
        keep = [b for b in blocks if b[0].startswith('/%s/' % cfg.get('lang','nl'))]
        dropped = len(blocks) - len(keep)
        new = "\n" + "\n".join(f'<a class="xsell-card" href="{h}">{b}</a>' for h, b in keep)
        page = page[:m.start(2)] + new + page[m.end(2):]
        print(f"  kaarten: {len(blocks)} -> {len(keep)}")
        if not keep:
            start = page.find('<div class="xsell">')
            end = page.find('<!-- xsell:end -->')
            if start > 0 and end > start:
                page = page[:start] + page[end + len('<!-- xsell:end -->'):]
                print("  leere Empfehlungs-Sektion entfernt")
    keep_href = {"/impressum.html"}
    un = set()
    ms = re.search(r'<main[^>]*>(.*)</main>', page, re.S)
    def strip(mm):
        href, inner = mm.group(1), mm.group(2)
        if href in keep_href or href.startswith(f"/{cfg.get('lang','nl')}/") or href.startswith("#") or href.startswith("http"):
            return mm.group(0)
        un.add(href); return inner
    body = re.sub(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', strip, ms.group(1), flags=re.S)
    page = page[:ms.start(1)] + body + page[ms.end(1):]
    print("  ontlinkt:", sorted(un))
    for pat, rep in [(r'([^>\s])<a href=', r'\1 <a href='), (r'</a>([A-Za-zÀ-ÿ0-9])', r'</a> \1'),
                     (r'([^>\s])<b>', r'\1 <b>'), (r'</b>([A-Za-zÀ-ÿ0-9])', r'</b> \1'),
                     (r'([^>\s])<strong>', r'\1 <strong>'), (r'</strong>([A-Za-zÀ-ÿ0-9])', r'</strong> \1'),
                     (r'([^>\s])<em>', r'\1 <em>'), (r'</em>([A-Za-zÀ-ÿ0-9])', r'</em> \1')]:
        page = re.sub(pat, rep, page)
    open(cfg['out'], 'w', encoding='utf-8').write(page)
    # controles
    def counts(s):
        return collections.Counter(x.group(1).lower() for x in re.finditer(r'<(br|b|strong|em|i|p|div|a|span|h2|h3|li|ul|ol|details|summary|picture|source|img|table|tr|td|th)\b', s))
    nm = re.search(r'<main[^>]*>(.*)</main>', page, re.S).group(1)
    cd, cn = counts(dm), counts(nm)
    diff = {k: (cd.get(k, 0), cn.get(k, 0)) for k in set(cd) | set(cn) if cd.get(k, 0) != cn.get(k, 0)}
    print("  tag-diff:", diff)
    txt = re.sub(r'<(script|style)\b.*?</\1>', '', nm, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    de_words = [w for w in ("Startseite", "Buchungsanfrage", "Nicht inklusive", "Häufige Fragen", "Abholung",
                            "Preis berechnen", "Stornierung und", "Unverbindlich", "Impressum", "inklusive",
                            "pro Person,", "Kinder:", "Gruppen und Familien") if w in txt]
    print("  duitse resten:", de_words)
    print("  grootte:", len(page), "| wa-nummer:", set(re.findall(r'wa\.me/(\d+)', page)))
    return page

if __name__ == '__main__':
    build(sys.argv[1])
