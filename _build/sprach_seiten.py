#!/usr/bin/env python3
"""Baut eine Sprachfassung einer Tourseite aus der deutschen Seite.

Aufruf:  python3 build/sprach_seiten.py _build/sprach/<name>.json [--check]

Die Schale (Kopf, Navigation, Fuss, feste Leiste, Skripte) kommt aus einer
bestehenden Seite derselben Sprache, der Inhalt aus der deutschen Seite.
Jeder Textknoten wird ueber die Uebersetzungstabelle der Spezifikation ersetzt;
fehlt ein Eintrag, bricht der Lauf ab und nennt den Knoten.
"""
import re, json, sys, os, collections, html
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANG_ORDER = ["de", "en", "fr", "hu", "nl", "pl", "ro", "sv"]
LOCALE = {"nl": "nl_NL", "pl": "pl_PL", "hu": "hu_HU", "de": "de_DE",
          "en": "en_GB", "fr": "fr_FR", "ro": "ro_RO", "sv": "sv_SE"}
CRUMB_LABEL = {"nl": "Kruimelpad", "pl": "\u015acie\u017cka", "hu": "Morzsamen\u00fc",
               "de": "Brotkrumen", "en": "Breadcrumb", "fr": "Fil d\u2019Ariane",
               "ro": "Firimituri", "sv": "Br\u00f6dsmulor"}
WA = {"de": "201026134719"}
WA_DEFAULT = "201281758065"
KEEP_HREF = {"/impressum.html"}
DE_WORDS = [r"\bund\b", r"\bSie\b", r"\bnicht\b", r"\bfür\b", r"\bIhre?\b",
            r"\bAbholung\b", r"\bAnfrage\b", r"\bStornierung\b", r"\binklusive\b",
            r"\bPreis\b", r"\bKinder\b", r"\bBitte\b", r"\bZahlung\b", r"\bwerden\b",
            r"\bwird\b", r"\bkönnen\b", r"\bHäufige\b", r"\bWeitere\b", r"\bUhr\b",
            r"\bStd\b", r"\bGäste\b", r"\bTourpreis\b"]


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(text)


def groups():
    sp = json.load(open(os.path.join(ROOT, "_build/sprachgruppen.json"), encoding="utf-8"))
    idx = {}
    for key, grp in sp.items():
        members = dict(grp)
        if "/" + key.lstrip("/") not in members.values():
            members.setdefault("de", "/" + key.lstrip("/"))
        for url in list(members.values()) + ["/" + key.lstrip("/")]:
            idx.setdefault(url, members)
    return sp, idx


SP, URL2GROUP = groups()
def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(text)


def groups():
    sp = json.load(open(os.path.join(ROOT, "_build/sprachgruppen.json"), encoding="utf-8"))
    idx = {}
    for key, grp in sp.items():
        members = dict(grp)
        if "/" + key.lstrip("/") not in members.values():
            members.setdefault("de", "/" + key.lstrip("/"))
        for url in list(members.values()) + ["/" + key.lstrip("/")]:
            idx.setdefault(url, members)
    return sp, idx


SP, URL2GROUP = groups()
_EXTRA = os.path.join(ROOT, "_build/sprach-links.json")
if os.path.exists(_EXTRA):
    for de, grp in json.load(open(_EXTRA, encoding="utf-8")).items():
        members = dict(URL2GROUP.get(de) or {})
        members.setdefault("de", de)
        members.update(grp)
        for url in list(members.values()) + [de]:
            URL2GROUP[url] = members


def split_main(main):
    """Liste (kind, text) mit kind: tag / text / raw (style, script)."""
    parts = re.split(r"(<[^>]+>)", main)
    out, stack = [], []
    for p in parts:
        if p.startswith("<"):
            m = re.match(r"<\s*(/?)\s*([a-zA-Z0-9]+)", p)
            if m:
                closing, name = m.group(1), m.group(2).lower()
                if name in ("style", "script"):
                    if closing:
                        if stack and stack[-1] == name:
                            stack.pop()
                    elif not p.rstrip().endswith("/>"):
                        stack.append(name)
            out.append(("tag", p))
        elif p.strip():
            out.append(("raw" if stack else "text", p))
        else:
            out.append(("space", p))
    return out



# Deutsch-Erkennung fuer Texte, die in eine fremdsprachige Seite wandern.
# Nur Woerter, die es in den Zielsprachen nicht gibt; "Hotel", "Transfer",
# "Ticket" und "inklusive" fehlen absichtlich, die sind auch niederlaendisch,
# schwedisch oder englisch.
DEUTSCH = re.compile(
    r"(?<![\wÄÖÜäöüß])("
    r"und|für|nicht|oder|auch|wird|werden|sind|Sie|Ihre|Ihnen|Abholung|Abholzeit|"
    r"Abfahrt|Dauer|Preis|Preise|Kinder|Erwachsene|zum|zur|beim|über|ohne|"
    r"können|müssen|sowie|zwischen|während|ganzjährig|täglich|morgens|abends|"
    r"Buchung|Anfrage|persönlich|Rückfahrt|Hinweise|Wichtig|Stunde|Stunden|Wüste|"
    r"Fahrt|Bootsfahrt|Abenteuer|Inseln|Hafen|Tage|Dünen|Schnorchelstopp|"
    r"Schnorchelgänge|Buchten|Mittagessen|Frühstück|Abendessen|Übungen|Theorie"
    r")(?![\wÄÖÜäöüß])")


def translate_main(main, spec):
    nodes = split_main(main)
    tmap = spec["text"]
    missing = []
    out = []
    for kind, p in nodes:
        if kind == "text":
            key = p.strip()
            if key in tmap:
                lead = p[: len(p) - len(p.lstrip())]
                trail = p[len(p.rstrip()):]
                out.append(lead + tmap[key].strip() + trail)
            else:
                missing.append(key)
                out.append(p)
        else:
            out.append(p)
    if missing:
        uniq = []
        for m in missing:
            if m not in uniq:
                uniq.append(m)
        raise SystemExit("FEHLENDE UEBERSETZUNGEN (%d):\n  " % len(uniq)
                         + "\n  ".join(uniq[:60]))
    page = "".join(out)
    for a, b in spec.get("attrs", {}).items():
        page = page.replace('alt="%s"' % a, 'alt="%s"' % b)
        page = page.replace('title="%s"' % a, 'title="%s"' % b)
        page = page.replace('aria-label="%s"' % a, 'aria-label="%s"' % b)
        page = page.replace('placeholder="%s"' % a, 'placeholder="%s"' % b)
        page = page.replace('data-tour="%s"' % a, 'data-tour="%s"' % b)
        page = page.replace('value="%s"' % a, 'value="%s"' % b)
    return page


def remap_links(page, spec):
    lang = spec["lang"]
    seen = collections.Counter()

    def one(m):
        whole, href = m.group(0), m.group(1)
        if (href.startswith("#") or href.startswith("http") or href.startswith("mailto")
                or href.startswith("tel:") or href.startswith("sms:")):
            return whole
        if href == "/":
            return whole.replace('href="/"', 'href="/%s/"' % lang)
        if href in KEEP_HREF:
            return whole
        grp = URL2GROUP.get(href) or URL2GROUP.get("/" + href.lstrip("/"))
        if grp and lang in grp:
            return whole.replace('href="%s"' % href, 'href="%s"' % grp[lang])
        seen[href] += 1
        return m.group(2)  # Link entfernen, Text behalten

    page = re.sub(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>',
                  lambda m: one(m), page, flags=re.S)
    return page, dict(seen)


def _xsell_cards(body):
    """Karten als (href, vollstaendiger HTML-Block). Der Block endet am </a>, das
    die Karte oeffnet - nicht am ersten </a> im Inneren: die Karten enthalten
    eigene Verweise, und ein zu frue geschnittenes Ende laesst ein </div> offen."""
    cards = []
    for m in re.finditer(r'<a class="xsell-card" href="([^"]+)">', body):
        start = m.start()
        depth = 0
        pos = m.end()
        while True:
            nxt = re.search(r'<a\b|</a>', body[pos:])
            if not nxt:
                pos = len(body)
                break
            pos += nxt.start()
            if nxt.group(0) == "</a>":
                if depth == 0:
                    pos += 4
                    break
                depth -= 1
                pos += 4
            else:
                depth += 1
                pos += 2
        cards.append((m.group(1), body[start:pos]))
    return cards



def _grid_span(page, inner_start):
    """Ende des <div class="xsell-grid">-Blocks: die passende schliessende </div>,
    ueber div-Tiefe gezaehlt und erst ab dem Inhalt nach dem oeffnenden Tag. Sonst
    zaehlt das oeffnende Tag selbst als Tiefe 1 und die naechste schliessende Klammer
    gilt als Grid-Ende - dann verschwindet das </div> der umgebenden Karte."""
    depth = 0
    for m in re.finditer(r"<div\b[^>]*>|</div>", page[inner_start:]):
        if m.group(0).startswith("</"):
            if depth == 0:
                return inner_start + m.start(), inner_start + m.end()
            depth -= 1
        else:
            depth += 1
    return None, None


def _filter_grid(page, keep):
    out = []
    pos = 0
    while True:
        m = re.search(r'<div class="xsell-grid">', page[pos:])
        if not m:
            out.append(page[pos:])
            break
        start = pos + m.start()
        open_end = pos + m.end()
        close_start, close_end = _grid_span(page, open_end)
        if close_start is None:
            out.append(page[pos:])
            break
        out.append(page[pos:open_end])
        inner = page[open_end:close_start]
        cards = _xsell_cards(inner)
        kept = [c for c in cards if keep(c[0])]
        if cards:
            out.append("\n" + "\n".join(c[1] for c in kept) + "\n")
        else:
            out.append(inner)
        out.append(page[close_start:close_end])
        pos = close_end
    return "".join(out)

def filter_xsell(page, spec):
    lang = spec["lang"]
    return _filter_grid(page, lambda href: href.startswith("/%s/" % lang))


def translate_datamaps(main, spec):
    """Die Kartenpunkte stehen als JSON im Attribut data-map: Namen und Hinweise
    uebersetzen, sonst zeigt die Karte deutsche Ortsbezeichnungen."""
    def one(m):
        raw = html.unescape(m.group(1))
        try:
            data = json.loads(raw)
        except ValueError:
            return m.group(0)
        for stop in data.get("stops", []):
            for k in ("name", "note"):
                v = stop.get(k)
                if isinstance(v, str) and v in spec["text"]:
                    stop[k] = spec["text"][v]
                elif isinstance(v, str) and v not in spec["text"] and re.search(r"[a-zäöüß]{3}", v):
                    print("  Karte: nicht uebersetzt:", v)
        return 'data-map="%s"' % html.escape(json.dumps(data, ensure_ascii=False), quote=True)
    return re.sub(r'data-map="([^"]*)"', one, main)


def prefilter_xsell(main, lang):
    return _filter_grid(main, lambda href: bool((URL2GROUP.get(href) or {}).get(lang)))


def rel(url):
    return url.replace("https://pyramidenreisen.eu", "") or "/"


def hreflang_block(spec, grp):
    members = {k: ("https://pyramidenreisen.eu" + rel(v)) for k, v in (grp or {}).items()}
    members[spec["lang"]] = spec["url"]
    members.setdefault("de", spec["de_url"])
    lines = []
    for l in LANG_ORDER:
        if l in members:
            lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (l, members[l]))
    lines.append('<link rel="alternate" hreflang="x-default" href="%s">' % spec["de_url"])
    return "\n".join(lines) + "\n"


def langbar(spec, de_html):
    """Leiste der deutschen Seite uebernehmen: Eintrag der Zielsprache zeigt auf
    die neue Seite, die anderen behalten ihren Verweis (echte Fassung oder Hub)."""
    nav = re.search(r'<nav class="tr-langbar"[^>]*><div class="tr-langbar-in">(.*?)</div></nav>',
                    de_html, re.S)
    je_sprache = {}
    for m in re.finditer(r'<a href="([^"]+)" hreflang="([a-z-]+)"[^>]*>([A-Z]+)</a>', nav.group(1)):
        href, code, label = m.group(1), m.group(2), m.group(3)
        if code == spec["lang"]:
            je_sprache[code] = ('<a href="%s" hreflang="%s" lang="%s" aria-current="true">%s</a>'
                                % (rel(spec["url"]), code, code, label))
        elif code not in je_sprache or je_sprache[code] == '':
            # je Sprache genau ein Eintrag: eine Doppelung in der deutschen
            # Leiste (Hub oder Planungsseite plus echter Seitenverweis) wird
            # hier nicht mitkopiert.
            je_sprache[code] = '<a href="%s" hreflang="%s" lang="%s">%s</a>' % (href, code, code, label)
    out = [je_sprache[l] for l in LANG_ORDER if l in je_sprache]
    out += [v for k, v in je_sprache.items() if k not in LANG_ORDER]
    return '<div class="tr-langbar-in">' + "".join(out) + "</div>"


def _collect_strings(obj, out):
    if isinstance(obj, str):
        out.add(obj)
    elif isinstance(obj, list):
        for x in obj:
            _collect_strings(x, out)
    elif isinstance(obj, dict):
        for x in obj.values():
            _collect_strings(x, out)


def _tr_value(v, spec, missing):
    if isinstance(v, str):
        if v in spec["text"]:
            return spec["text"][v]
        if v.startswith("https://pyramidenreisen.eu/"):
            path = "/" + v.split("pyramidenreisen.eu/", 1)[1]
            grp = URL2GROUP.get(path)
            if grp and spec["lang"] in grp:
                return "https://pyramidenreisen.eu" + grp[spec["lang"]]
            return v
        if len(v) > 12 and re.search(r"[a-zäöüß]{3}", v) and not v.startswith("http"):
            missing.append(v)
        return v
    if isinstance(v, list):
        return [_tr_value(x, spec, missing) for x in v]
    if isinstance(v, dict):
        return {k: _tr_value(x, spec, missing) for k, x in v.items()}
    return v


def _drop_unmapped_items(obj, spec):
    """ItemList-Eintraege ohne Fassung in der Zielsprache entfernen."""
    if isinstance(obj, dict):
        for k, v in list(obj.items()):
            if k == "itemListElement" and isinstance(v, list):
                keep = []
                for it in v:
                    url = it.get("url") if isinstance(it, dict) else None
                    if url is None and isinstance(it, dict) and isinstance(it.get("item"), str):
                        url = it["item"]
                    if url:
                        path = "/" + url.split("pyramidenreisen.eu/", 1)[-1]
                        grp = URL2GROUP.get(path)
                        if not (grp and spec["lang"] in grp):
                            continue
                    keep.append(it)
                obj[k] = keep
            else:
                _drop_unmapped_items(v, spec)
    elif isinstance(obj, list):
        for x in obj:
            _drop_unmapped_items(x, spec)
    return obj


def build_head(de_html, donor_html, spec):
    de_head = de_html[: de_html.find("<body")]
    don_head = donor_html[: donor_html.find("<body")]
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", don_head, flags=re.S)

    # Der Anbieter-Knoten kommt aus dem Baum, nicht aus diesem Skript: Name,
    # legalName und Adresse stehen auf der deutschen Seite und werden dort
    # gepflegt. Eine eigene Kopie waere eine Zeitbombe, die still veraltet.
    anbieter_de = None
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', de_head, re.S):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        knoten = d.get("@graph", []) if isinstance(d, dict) else []
        # Aeltere deutsche Seiten fuehren den Anbieter als eigenen Block, nicht im
        # Graphen. Beides ist derselbe Knoten, also beides akzeptieren.
        if isinstance(d, dict) and d.get("@type") == "Organization":
            anbieter_de = d
            break
        for k in knoten:
            if isinstance(k, dict) and k.get("@type") == "Organization":
                anbieter_de = k
                break
        if anbieter_de:
            break
    if not anbieter_de or not anbieter_de.get("name"):
        raise SystemExit("Organization-Knoten fehlt im deutschen Kopf: %s" % spec["de"])

    def sub1(pat, repl, s, what):
        new, n = re.subn(pat, repl, s, count=1, flags=re.S)
        if n == 0:
            raise SystemExit("Kopf: nicht gefunden - %s" % what)
        return new

    head = re.sub(r'<html lang="[a-z-]+">', '<html lang="%s">' % spec["lang"], head, count=1)
    head = sub1(r"<title>.*?</title>", "<title>%s</title>" % spec["title"], head, "title")
    head = sub1(r'<meta name="description" content="[^"]*">',
                '<meta name="description" content="%s">' % spec["desc"], head, "description")
    head = sub1(r'(?:<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*)+',
                hreflang_block(spec, spec["group"]), head, "hreflang")
    head = sub1(r'<link rel="canonical" href="[^"]*">',
                '<link rel="canonical" href="%s">' % spec["url"], head, "canonical")
    def ensure(pat, tag, anchor):
        """Pflichtangabe ersetzen; fehlt sie im Spenderkopf, an der Ankerstelle einsetzen."""
        nonlocal head
        if re.search(pat, head):
            head = re.sub(pat, tag, head, count=1)
        elif anchor in head:
            head = head.replace(anchor, tag + "\n" + anchor, 1)
        else:
            head = head.replace("</head>", tag + "\n</head>", 1)

    ensure(r'<link rel="preload" as="image" href="[^"]*"[^>]*>',
           '<link rel="preload" as="image" href="%s" fetchpriority="high">' % spec["img"],
           '<meta property="og:title"')
    ensure(r'<meta property="og:title" content="[^"]*">',
           '<meta property="og:title" content="%s">' % spec["title"], '<meta property="og:type"')
    ensure(r'<meta property="og:description" content="[^"]*">',
           '<meta property="og:description" content="%s">' % spec["desc"], '<meta property="og:type"')
    ensure(r'<meta property="og:image" content="[^"]*">',
           '<meta property="og:image" content="%s">' % spec["img"], '<meta property="og:image:alt"')
    ensure(r'<meta property="og:image:alt" content="[^"]*">',
           '<meta property="og:image:alt" content="%s">' % spec["og_alt"], '<meta property="og:site_name"')
    ensure(r'<meta property="og:url" content="[^"]*">',
           '<meta property="og:url" content="%s">' % spec["url"], '<meta property="og:site_name"')
    ensure(r'<meta property="og:locale" content="[^"]*">',
           '<meta property="og:locale" content="%s">' % LOCALE[spec["lang"]], '<meta property="og:site_name"')
    ensure(r'<meta name="twitter:title" content="[^"]*">',
           '<meta name="twitter:title" content="%s">' % spec["title"], '<meta name="twitter:card"')
    ensure(r'<meta name="twitter:description" content="[^"]*">',
           '<meta name="twitter:description" content="%s">' % spec["desc"], '<meta name="twitter:card"')
    ensure(r'<meta name="twitter:image" content="[^"]*">',
           '<meta name="twitter:image" content="%s">' % spec["img"], '<meta name="twitter:card"')
    for prop in ("width", "height", "type"):
        m = re.search(r'<meta property="og:image:%s" content="([^"]*)">' % prop, de_head)
        if m:
            if re.search(r'<meta property="og:image:%s" content="[^"]*">' % prop, head):
                head = re.sub(r'<meta property="og:image:%s" content="[^"]*">' % prop,
                              m.group(0), head, count=1)
            else:
                head = head.replace('<meta property="og:image:alt"',
                                    m.group(0) + '\n<meta property="og:image:alt"', 1)

    # strukturierte Daten: aus der deutschen Seite uebersetzen und umhaengen
    blocks = []
    missing = []
    for b in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', de_head, re.S):
        try:
            data = json.loads(b.group(1))
        except ValueError:
            continue
        if isinstance(data, dict) and data.get("@type") == "TouristTrip":
            continue  # wird unten neu gebaut
        # Auch ein TouristTrip, der in einem @graph steckt, faellt raus: der deutsche
        # Knoten traegt deutsche Angebotstexte und die deutsche Adresse. Meiner steht
        # weiter unten in der Zielsprache.
        if isinstance(data, dict) and isinstance(data.get("@graph"), list):
            data["@graph"] = [k for k in data["@graph"]
                              if not (isinstance(k, dict) and k.get("@type") in ("TouristTrip", "BreadcrumbList"))]
            if not data["@graph"]:
                continue
        # BreadcrumbList aus der Vorlage faellt raus, meine kommt weiter unten.
        if isinstance(data, dict) and data.get("@type") == "BreadcrumbList":
            continue
        # WebSite: die Sprache der Vorlage ist immer deutsch, hier gilt die Zielsprache.
        if isinstance(data, dict) and data.get("@type") == "WebSite":
            data["inLanguage"] = spec["lang"]
        data = _drop_unmapped_items(data, spec)
        data = _tr_value(data, spec, missing)
        if isinstance(data, dict) and data.get("@type") == "ItemList" and not data.get("itemListElement"):
            continue
        blocks.append('<script type="application/ld+json">%s</script>'
                      % json.dumps(data, ensure_ascii=False))
    crumb = {"@context": "https://schema.org", "@graph": [{"@type": "BreadcrumbList",
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                 for i, (n, u) in enumerate(spec["crumbs"])]}]}
    # Preis: der Wert steht in der Spec, der Sollwert auf der deutschen Seite. Weichen
    # beide ab, bricht der Lauf ab, statt still einen alten Preis auszuliefern.
    preis_de = None
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', de_head, re.S):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("@type") == "TouristTrip":
            preis_de = (d.get("offers") or {}).get("price")
    if preis_de and str(preis_de) != str(spec["price"]):
        raise SystemExit("Preis in der Spec (%s) weicht vom deutschen Blatt ab (%s): %s"
                         % (spec["price"], preis_de, spec["de"]))
    trip = {"@context": "https://schema.org", "@type": "TouristTrip", "name": spec["trip_name"],
            "description": spec["trip_desc"], "url": spec["url"], "inLanguage": spec["lang"],
            "touristType": spec["trip_type"],
            # Verweis, keine zweite Definition: der Organization-Knoten steht schon im
            # Graphen der Vorlage. main traegt hier "provider" als Referenz.
            "provider": {"@id": "https://pyramidenreisen.eu/#organization"},
            "image": spec["img"]}
    if spec["price"]:
        trip["offers"] = {"@type": "Offer", "price": spec["price"], "priceCurrency": "EUR",
                          "availability": "https://schema.org/InStock", "url": spec["url"],
                          "priceValidUntil": "2027-12-31"}
    out = ['<script type="application/ld+json">%s</script>' % json.dumps(crumb, ensure_ascii=False)]
    out += blocks
    out.append('<script type="application/ld+json">%s</script>' % json.dumps(trip, ensure_ascii=False))
    head = head.replace("</head>", "\n".join(out) + "\n</head>", 1)
    head = head.replace("+201026134719", "+" + WA_DEFAULT)
    de_strings = set()
    for b in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', de_head, re.S):
        try:
            _collect_strings(json.loads(b.group(1)), de_strings)
        except ValueError:
            pass
    for k, t in split_main(re.search(r"<main[^>]*>(.*)</main>", de_html, re.S).group(1)):
        if k == "text":
            de_strings.add(t.strip())
    # Jede Zeichenkette im JSON-LD, die deutsch ist, ist ein Fehler - unabhaengig
    # von der Laenge. Kurze Funde wie "Rueckfahrt zum Hotel" sind vorher durch die
    # 40-Zeichen-Schwelle geschluepft und standen dann in 54 fremdsprachigen Seiten.
    leftovers = []
    for blk in out:
        try:
            data = json.loads(re.sub(r'^<script[^>]*>|</script>$', '', blk))
        except ValueError:
            continue
        vals = set()
        _collect_strings(data, vals)
        for v in vals:
            if v.startswith("http") or ".html" in v:
                continue
            if DEUTSCH.search(v):
                leftovers.append(v)
    if leftovers:
        uniq = []
        for m in leftovers:
            if m not in uniq:
                uniq.append(m)
        raise SystemExit("DEUTSCHE SAETZE IM JSON-LD (%d):\n  " % len(uniq) + "\n  ".join(uniq))
    # Der WebSite-Knoten kommt aus der Huelle und traegt dort die Sprache der Vorlage.
    # Auf dieser Seite gilt die Zielsprache.
    head = re.sub(r'("@type": "WebSite"[^{]*?"inLanguage": ")[a-z-]+(")',
                  lambda m: m.group(1) + spec["lang"] + m.group(2), head)
    return head


def translate_body_jsonld(main, spec):
    """Die deutsche Seite fuehrt einen Teil ihrer strukturierten Daten im Rumpf
    (TouristTrip, FAQPage). Der Kopf bekommt seinen eigenen TouristTrip, der
    deutsche faellt raus; alle anderen Bloecke werden uebersetzt, damit keine
    deutschen Saetze in der fremdsprachigen Seite stehen."""
    missing = []

    def uebersetze(obj):
        """Wie _tr_value, aber Schluessel mit @ sind Schema-Bezeichner, kein Text."""
        if isinstance(obj, dict):
            return {k: (v if k.startswith("@") else uebersetze(v)) for k, v in obj.items()}
        if isinstance(obj, list):
            return [uebersetze(x) for x in obj]
        if isinstance(obj, str):
            if obj in spec["text"]:
                return spec["text"][obj]
            if len(obj) > 12 and re.search(r"[a-zäöüß]{3}", obj) and not obj.startswith("http"):
                missing.append(obj)
            return obj
        return obj

    def one(m):
        try:
            data = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if isinstance(data, dict) and data.get("@type") in ("TouristTrip", "BreadcrumbList"):
            return ""
        # BreadcrumbList auch dann fallen lassen, wenn sie in einem @graph steckt:
        # die sichtbare Spur und ihr Datensatz entstehen oben neu, in der Zielsprache.
        if isinstance(data, dict) and isinstance(data.get("@graph"), list) and all(
                isinstance(k, dict) and k.get("@type") in ("BreadcrumbList",) for k in data["@graph"]):
            return ""
        data = uebersetze(data)
        return '<script type="application/ld+json">%s</script>' % json.dumps(data, ensure_ascii=False)

    main = re.sub(r'<script type="application/ld\+json">(.*?)</script>', one, main, flags=re.S)
    if missing:
        uniq = []
        for m in missing:
            if m not in uniq:
                uniq.append(m)
        raise SystemExit("FEHLENDE UEBERSETZUNGEN IM JSON-LD (%d):\n  " % len(uniq)
                         + "\n  ".join(uniq[:60]))
    return main


def fix_crumb_css(head):
    """Breadcrumb-Formatierung gehoert in brand.css. Sobald brand.css sie enthaelt,
    fliegt der Block aus der Spenderseite raus. Solange sie dort fehlt, bleibt der
    Block stehen, aber die alte Trenner-Regel (li+li::before) wird auf die neue Form
    umgestellt: der Trenner haengt am vorigen Glied, damit keine Zeile damit beginnt."""
    brand = open(os.path.join(ROOT, "brand.css"), encoding="utf-8").read()
    if re.search(r"\.breadcrumbs ol\{|breadcrumbs li:not\(:last-child\)::after", brand):
        return re.sub(r"\.breadcrumbs?[^{]*\{[^}]*\}\s*", "", head), "brand.css"
    return re.sub(r'\.breadcrumbs li\+li::before\{content:"[^"]*";margin-right:6px;color:([^}]*)\}',
                  lambda m: '.breadcrumbs li:not(:last-child)::after{content:"\\00a0\\203A";color:%s}'
                  % m.group(1), head), "inline"


def crumb_nav(spec):
    """Sichtbare Breadcrumb, gleiche Namen und Reihenfolge wie die BreadcrumbList
    im strukturierten Datum (Google verlangt beides deckungsgleich)."""
    items = spec["crumbs"]
    parts = []
    for i, (name, url) in enumerate(items):
        name = html.escape(name, quote=False)
        if i == len(items) - 1:
            parts.append('<li aria-current="page">%s</li>' % name)
        else:
            parts.append('<li><a href="%s">%s</a></li>'
                         % (url.replace("https://pyramidenreisen.eu", ""), name))
    return ('<nav class="breadcrumbs" aria-label="%s"><ol>%s</ol></nav>'
            % (CRUMB_LABEL.get(spec["lang"], "Breadcrumb"), "".join(parts)))


WA_LABEL = {"nl": "WhatsApp-contact", "pl": "Kontakt WhatsApp", "hu": "WhatsApp kapcsolat"}


def fix_whatsapp(page, de_html, spec):
    """Regel des Site-Agenten: hat die Seite eine Buchungsleiste (.tr-bar), sitzt
    der WhatsApp-Knopf in der Leiste (44 px, kein schwebender). Hat sie keine,
    schwebt er vor <main> (58 px am Handy, 62 am Desktop). Der schwebende Knopf
    wird aus der deutschen Seite uebernommen, damit Aussehen und SVG nicht
    auseinanderlaufen; nur Nummer und aria-label sind je Sprache eigen."""
    has_bar = re.search(r'<div[^>]*class="[^"]*\btr-bar\b[^"]*"', page) is not None
    floating = re.search(r'<a\s+href="[^"]*"\s+class="whatsapp-button".*?</a>', page, re.S)
    if has_bar:
        if floating:
            page = page.replace(floating.group(0), "", 1)
        return page
    if floating:
        return page
    de_btn = re.search(r'<a\s+href="[^"]*"\s+class="whatsapp-button".*?</a>', de_html, re.S)
    if not de_btn:
        return page
    btn = de_btn.group(0)
    btn = re.sub(r'href="[^"]*"',
                 'href="https://wa.me/%s?text=%s"' % (WA_DEFAULT, quote(spec["wa_text"], safe="")),
                 btn, count=1)
    btn = re.sub(r'aria-label="[^"]*"',
                 'aria-label="%s"' % WA_LABEL.get(spec["lang"], "WhatsApp"), btn, count=1)
    return page.replace("<body>", "<body>\n" + btn, 1)


def baum_werte(de_html, spec):
    """Angaben, die auch im Baum stehen, kommen aus dem Baum und nicht aus der Spec.
    Preis und Jahr aus dem Offer-Knoten der deutschen Seite, Bild aus og:image.
    Fehlt eine davon, bricht der Lauf ab: eine erfundene Kopie waere schlimmer."""
    head = de_html[: de_html.find("<body")]
    werte = {}
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', head, re.S):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        knoten = []
        if isinstance(d, dict):
            knoten = d.get("@graph") or [d]
        for k in knoten:
            if isinstance(k, dict) and k.get("@type") == "TouristTrip":
                off = k.get("offers") or {}
                if isinstance(off, list):
                    off = off[0] if off else {}
                if off.get("price") and "preis" not in werte:
                    werte["preis"] = str(off["price"])
                if off.get("priceValidUntil") and "jahr" not in werte:
                    werte["jahr"] = str(off["priceValidUntil"])[:4]
    # Rueckfall: nicht jede deutsche Seite fuehrt ein Angebot im strukturierten Datum.
    # Dann gilt die Preisleiste, die auf der Seite selbst steht.
    if "preis" not in werte:
        m = re.search(r'<span class="tr-bar-p">([^<]*)</span>', head) or \
            re.search(r'<span class="tr-bar-p">([^<]*)</span>', de_html)
        if not m:
            # Die Mobil-Leiste traegt seit dem 30.12. keinen Preis mehr; das
            # Buchungsformular fuehrt ihn in data-preis. Gleiche Quelle, anderer Ort.
            m = re.search(r'data-preis="(\d+(?:[.,]\d+)?)"', de_html)
        if m:
            z = re.search(r'\d+(?:[.,]\d+)?', m.group(1))
            if z:
                werte["preis"] = z.group(0)
    if "jahr" not in werte:
        j = re.search(r'\b(20\d\d)\b', de_html)
        if j:
            werte["jahr"] = j.group(1)
    # Dauer, wie sie im deutschen Titel steht ("8 Stunden"). Nur wo die Spec sie
    # im Titel braucht; fehlt sie im Titel, gilt der erste Stunden-Wert der Seite.
    t = re.search(r'<title>([^<]*)</title>', head)
    d = re.search(r'(\d+(?:[.,]\d+)?)\s*Stunden?', t.group(1) if t else "")
    if not d:
        d = re.search(r'(\d+(?:[.,]\d+)?)\s*Std\b', de_html)
    if d:
        werte["dauer"] = d.group(1)
    m = re.search(r'<meta property="og:image" content="([^"]*)"', head)
    if m:
        werte["bild"] = m.group(1)
    if "preis" not in werte and spec.get("kein_preis"):
        # Seite ohne festen Preis ("Preis auf Anfrage"): die deutsche Quelle hat
        # weder Offer-Knoten noch data-preis. Dann gibt es auch kein Angebot.
        werte["preis"] = ""
    for pflicht in ("preis", "bild"):
        if pflicht not in werte:
            raise SystemExit("%s fehlt im Baum: %s" % (pflicht, spec["de"]))
    return werte


def fuellen(text, werte, feld, spec):
    """Setzt die Platzhalter ein und bricht ab, wenn einer stehen bleibt."""
    for k, v in werte.items():
        text = text.replace("{%s}" % k, v)
    if re.search(r"\{[a-z]+\}", text):
        raise SystemExit("Platzhalter nicht gefuellt in %s (%s): %r" % (feld, spec["de"], text))
    return text


def build(spec):
    if spec.get("common"):
        base = json.load(open(os.path.join(ROOT, spec["common"]), encoding="utf-8"))
        base.update(spec["text"])
        spec["text"] = base
    de_html = read(spec["de"])
    donor_html = read(spec["donor"])
    # Preis, Jahr und Bild stehen auch im Baum. Sie kommen von dort, die Spec liefert
    # nur die uebersetzte Formulierung mit Platzhaltern ({preis}, {jahr}, {bild}).
    werte = baum_werte(de_html, spec)
    for feld in ("title", "desc", "trip_name", "trip_desc", "trip_type", "og_alt", "bar_p"):
        if feld in spec and isinstance(spec[feld], str):
            spec[feld] = fuellen(spec[feld], werte, feld, spec)
    spec["img"] = werte["bild"]
    spec["price"] = werte["preis"]
    main = re.search(r"<main[^>]*>(.*)</main>", de_html, re.S).group(1)
    # Die deutsche Seite bringt inzwischen selbst eine Breadcrumb mit. Die wird hier
    # verworfen: die sichtbare Spur entsteht unten aus spec["crumbs"], damit sie
    # dieselben Namen traegt wie die BreadcrumbList im strukturierten Datum.
    main = re.sub(r'<nav class="breadcrumbs?"[^>]*>.*?</nav>\s*', "", main, flags=re.S)
    main = prefilter_xsell(main, spec["lang"])
    # Der Datumshinweis (tt.mm.jjjj) widerspricht dem nativen Datumsfeld: das Feld
    # zeigt das Format des Browsers, der Hinweis eine feste Schreibweise. Wer mit
    # deutschem Browser die niederlaendische Seite liest, sieht zwei Formate
    # uebereinander. Der Hinweis faellt deshalb raus, das Feld zeigt sein Format selbst.
    main = re.sub(r'<span class="date-hint">[^<]*</span>', "", main)
    main = translate_body_jsonld(main, spec)
    main = translate_main(main, spec)
    main, unlinked = remap_links(main, spec)
    for a, b in spec.get("raw", {}).items():
        if a not in main:
            raise SystemExit("raw-Ersetzung greift nicht: %r" % a[:60])
        main = main.replace(a, b)
    main = main.replace("wa.me/" + WA.get(spec["lang"], "x"), "wa.me/" + WA_DEFAULT)
    main = re.sub(r'(href=")https://wa\.me/\d+\?text=[^"]*(")',
                  lambda m: m.group(1) + "https://wa.me/" + WA_DEFAULT + "?text="
                  + quote(spec["wa_text"], safe="") + m.group(2), main)
    main = main.replace("wa.me/201026134719", "wa.me/" + WA_DEFAULT)
    main = main.replace("tel:+201026134719", "tel:+" + WA_DEFAULT)
    main = translate_datamaps(main, spec)
    main_tag = re.search(r"<main[^>]*>", de_html).group(0)
    body = main_tag + crumb_nav(spec) + main + "</main>"
    body = filter_xsell(body, spec)

    suffix = donor_html[donor_html.find("</main>") + len("</main>"):]
    bar_p = '<span class="tr-bar-p">%s</span>' % spec["bar_p"]
    bar_s = '<span class="tr-bar-s">%s</span>' % spec["bar_s"]
    suffix = re.sub(r'<span class="tr-bar-p">.*?</span>', bar_p, suffix, count=1, flags=re.S)
    suffix = re.sub(r'<span class="tr-bar-s">.*?</span>', bar_s, suffix, count=1, flags=re.S)
    suffix = re.sub(r'(<a href="https://wa\.me/)\d+(\?text=)[^"]*(")',
                    lambda m: m.group(1) + WA_DEFAULT + m.group(2)
                    + quote(spec["wa_text"], safe="")
                    + m.group(3), suffix, count=1)
    suffix = suffix.replace("wa.me/201026134719", "wa.me/" + WA_DEFAULT)

    head = build_head(de_html, donor_html, spec)
    head, crumb_css = fix_crumb_css(head)
    # Cache-Parameter nie aus der Spenderseite: die deutsche Seite gehoert main,
    # mein Generator schreibt sie nie. Damit steht immer der Wert aus main drin.
    for asset in ("brand.css", "consent.js", "buchung.js"):
        want = re.search(re.escape(asset) + r'\?v=([^"&]*)', de_html)
        if want and re.search(re.escape(asset) + r'\?v=', head):
            head = re.sub(re.escape(asset) + r'\?v=[^"&]*',
                          asset + "?v=" + want.group(1), head)
    # Der Spender kann ein <body> mit Attributen haben ("<body class=...>"): dann
    # liefert find("<body>") -1 und der Schnitt beginnt mitten im <!DOCTYPE html>,
    # was als "TYPE html>" auf der Seite steht. Deshalb ueber das Tag-Ende schneiden.
    m_body = re.search(r"<body[^>]*>", donor_html)
    if not m_body:
        raise SystemExit("Spender hat kein <body>: %s" % spec["donor"])
    page = head + m_body.group(0) + donor_html[m_body.end(): donor_html.find("<main")]
    page = re.sub(r'<nav class="tr-langbar"[^>]*>.*?</nav>',
                  lambda m: '<nav class="tr-langbar" aria-label="%s">%s</nav>'
                  % (spec.get("langbar_label", "Language"), langbar(spec, de_html)),
                  page, count=1, flags=re.S)
    page = page + body + suffix
    page = fix_whatsapp(page, de_html, spec)
    return page, unlinked


def checks(page, spec, donor_html=""):
    problems = []
    for asset in ("brand.css?v=", "buchung.js?v="):
        want = re.search(re.escape(asset) + r'([^"&]*)', donor_html or "")
        have = re.search(re.escape(asset) + r'([^"&]*)', page)
        if want and have and want.group(1) != have.group(1):
            problems.append("Cache-Parameter %s%s statt %s" % (asset, have.group(1), want.group(1)))
    lang = spec["lang"]
    if '<html lang="%s">' % lang not in page:
        problems.append("html lang falsch")
    if '<link rel="canonical" href="%s">' % spec["url"] not in page:
        problems.append("canonical fehlt")
    if 'hreflang="%s"' % lang not in page:
        problems.append("hreflang eigene Sprache fehlt")
    if 'hreflang="x-default"' not in page:
        problems.append("x-default fehlt")
    nums = set(re.findall(r"wa\.me/(\d+)", page))
    if nums != {WA_DEFAULT}:
        problems.append("WhatsApp-Nummern: %s" % nums)
    if not spec.get("kein_preis"):
        if 'data-preis="%s"' % spec["price"] not in page:
            problems.append("data-preis fehlt")
        if 'class="tr-bar-p"' in page and spec["bar_p"].replace("&", "&amp;") not in page and spec["bar_p"] not in page:
            problems.append("Preis in der Leiste fehlt")
    body = re.search(r"<main[^>]*>(.*)</main>", page, re.S).group(1)
    text = re.sub(r"<(script|style)\b.*?</\1>", "", body, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    left = [w for w in DE_WORDS if re.search(w, text)]
    if left:
        problems.append("deutsche Reste: %s" % left)
    for href in re.findall(r'href="(/[^"]*)"', body):
        if href.startswith(("/%s/" % lang, "/images", "/icons", "/assets")) or href in KEEP_HREF:
            continue
        problems.append("fremder interner Link: %s" % href)
    for b in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        block = b.group(1)
        de = [w for w in DE_WORDS if re.search(w, block)]
        if de:
            problems.append("deutscher Satz im JSON-LD: %s" % de)
    if "+49 " in page or "Hotelname" in page:
        problems.append("deutscher Platzhalter im Formular")
    vis = re.search(r'<nav class="breadcrumbs"[^>]*>(.*?)</nav>', page, re.S)
    if not vis:
        problems.append("sichtbare Breadcrumb fehlt")
    else:
        names = [html.unescape(re.sub(r"<[^>]+>", "", li)).strip()
                 for li in re.findall(r"<li[^>]*>(.*?)</li>", vis.group(1), re.S)]
        want = [n for n, _ in spec["crumbs"]]
        if names != want:
            problems.append("Breadcrumb weicht von BreadcrumbList ab: %s != %s" % (names, want))
    if re.search(r'<meta property="og:image:alt" content=""', page):
        problems.append("og:image:alt leer")
    return problems


def main():
    path = sys.argv[1]
    spec = json.load(open(path, encoding="utf-8"))
    de_key = spec["de"] if spec["de"].startswith("/") else "/" + spec["de"]
    grp = dict(SP.get(de_key, {}))
    # hreflang der deutschen Seite ergaenzt die Gruppe (dort stehen alle Fassungen)
    de_head = read(spec["de"])[: read(spec["de"]).find("<body")]
    for l, u in re.findall(r'<link rel="alternate" hreflang="([a-z-]+)" href="([^"]+)">', de_head):
        if l == "x-default":
            continue
        grp.setdefault(l, u.replace("https://pyramidenreisen.eu", ""))
    extra = (URL2GROUP.get(de_key) or {})
    grp.update({k: v for k, v in extra.items() if k not in grp or k == "de"})
    spec["group"] = grp
    page, unlinked = build(spec)
    problems = checks(page, spec, read(spec["donor"]))
    write(spec["out"], page)
    print("geschrieben: %s (%d Zeichen)" % (spec["out"], len(page)))
    if unlinked:
        print("entlinkt:", json.dumps(unlinked, ensure_ascii=False))
    if problems:
        print("PROBLEME:")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print("Pruefungen: in Ordnung")


if __name__ == "__main__":
    main()
