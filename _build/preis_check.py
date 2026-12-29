#!/usr/bin/env python3
"""Prueft alle Preise im Repo gegen _build/preise.json.

Eine Quelle: _build/preise.json (deutscher Preis je Tour).
Regeln: jede Sprachfassung traegt den deutschen Preis; Rumaenisch den deutschen
Preis minus 5 Prozent, kaufmaennisch gerundet, ausser ro_regel = "gleich".
Ausgabe: jede Abweichung mit Datei und Art der Preisstelle. Exit 1 bei Funden,
wenn --strict gesetzt ist.
"""
import json, os, re, sys, glob
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_build", "preise.json")
LANGS = ("de", "en", "nl", "fr", "hu", "sv", "pl", "ro")


def lang_of(path):
    seg = path.split("/")[0]
    return seg if "/" in path and seg in LANGS else "de"


def price_spots(html):
    """Alle Preisstellen einer Seite: (art, wert).

    Bewusst eng gefasst, damit Kinderpreise, Paket-Einzelpreise und
    Kurslisten nicht als Fehler erscheinen:
    - Preisfeld data-preis: der Wert, mit dem die Seite bucht.
    - Preisblock: nur die erste Zelle (Erwachsener), nicht die zweite.
    - JSON-LD: nur das Hauptangebot (TouristTrip/Product/Service), keine
      weiteren Offers im selben Graphen.
    - fact-Kacheln und Tabellenzellen: nur die erste Preisangabe der Seite.
    """
    out = []
    for m in re.finditer(r'data-preis="([0-9]+(?:[.,][0-9]+)?)"', html):
        out.append(("preisfeld", num(m.group(1))))
    hero = re.search(r'class="price-hero-amount"[^>]*>\s*[^0-9]{0,14}([0-9][0-9.,]*)', html)
    if hero:
        out.append(("preisblock", num(hero.group(1))))
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            data = json.loads(block)
        except Exception:
            continue
        main_nodes = [n for n in _walk(data) if isinstance(n, dict)
                      and n.get("@type") in ("TouristTrip", "Product", "Service", "Trip")]
        # Seiten mit mehreren Angeboten (Kategorieseiten) haben keinen einzelnen
        # Tourpreis im JSON-LD; dort wird nichts verglichen.
        if len(main_nodes) != 1:
            continue
        for node in main_nodes:
                off = node.get("offers")
                if isinstance(off, dict) and off.get("price") is not None:
                    out.append(("json-ld", num(str(off["price"]))))
    fact = re.search(r'<div class="fact"><b>[^0-9]{0,12}([0-9][0-9.,]*)\s*(?:&euro;|€)', html)
    if fact:
        out.append(("fact", num(fact.group(1))))
    cell = re.search(r'<td[^>]*data-label="Preis"[^>]*>\s*([0-9][0-9.,]*)', html)
    if cell:
        out.append(("tabelle", num(cell.group(1))))
    return out


CARD_START = re.compile(r'<a class="(xsell-card|tour-card)" href="([^"]+)">')
CARD_PRICE = re.compile(r'<(b|p)(?=[ >])([^>]*)>(.*?)</\1>', re.S)


def card_spots(html):
    """Preise in Tour- und Querkacheln: (art, ziel, wert, text).

    Jede Kachel endet an der naechsten Kachel. Wichtig: die Kacheln enthalten
    <picture> und teils verschachtelte Links; ein Muster mit .*? ueber die
    ganze Seite greift sonst in die naechste Kachel (Fehlalarm am 29.12.2026).
    """
    starts = [m for m in CARD_START.finditer(html)]
    out = []
    for i, m in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else min(len(html), m.end() + 4000)
        seg = html[m.end():end]
        price = None
        for tag, attrs, inner in CARD_PRICE.findall(seg):
            text = re.sub(r"<[^>]+>", "", inner)
            text = re.sub(r"\s+", " ", text).strip()
            if "\u20ac" in text and re.search(r"\d", text):
                price = text
                break
        if price is None:
            continue
        num_m = re.search(r"\d[\d.,]*", price)
        out.append((m.group(1), m.group(2), num(num_m.group(0)) if num_m else None, price))
    return out


def books_price(html):
    """Bucht die Seite einen einzelnen Preis? Sonst ist sie eine Listenseite.

    Listenseiten (Kategorie-Hubs, "8 Touren ab 25 EUR") nennen in ihrer Kachel
    den guenstigsten Eintrag; ein Vergleich mit einer einzelnen Tour waere dort
    falsch. Erkennbar sind sie daran, dass sie keinen Preisblock und kein
    Preisfeld haben.
    """
    return "price-hero-amount" in html or "data-preis=" in html


def href_to_rel(href, pages):
    """Ziel einer Kachel als Repo-Pfad, oder None."""
    p = href.split("#")[0].split("?")[0]
    p = re.sub(r"^https?://[^/]+/", "", p).lstrip("/")
    if not p:
        p = "index.html"
    for c in (p, p + ".html", p + "index.html", p.rstrip("/") + "/index.html"):
        if c in pages:
            return c
    return None


def _walk(node):
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from _walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from _walk(v)


def num(s):
    s = s.replace(".", "").replace(",", ".") if re.match(r"^\d{1,3}\.\d{3}$", s) else s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def group_pages():
    """Seiten ueber hreflang zu Touren buendeln."""
    pages = {}
    for p in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.startswith(("node_modules", "_")):
            continue
        try:
            t = open(p, encoding="utf-8").read()
        except UnicodeDecodeError:
            continue
        # Weiterleitungs-Stubs sind keine Inhaltsseiten: sie wuerden ueber ihren
        # canonical die Gruppe einer echten Seite uebernehmen.
        if 'http-equiv="refresh"' in t:
            continue
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', t)
        alts = re.findall(r'<link rel="alternate" hreflang="[^"]+" href="([^"]+)"', t)
        pages[rel] = {"html": t, "canon": canon.group(1) if canon else "", "alts": alts}
    return pages


def find(pages):
    par = {}

    def f(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for rel, d in pages.items():
        k = d["canon"] or rel
        f(k)
        for a in d["alts"]:
            ra, rb = f(k), f(a)
            if ra != rb:
                par[ra] = rb
    groups = defaultdict(list)
    for rel, d in pages.items():
        groups[f(d["canon"] or rel)].append(rel)
    return groups


def de_slug_of(rel, pages, groups):
    """Deutscher Slug einer Gruppe (oder None)."""
    key = None
    d = pages[rel]
    for k, members in groups.items():
        if rel in members:
            key = k
            break
    if key is None:
        return None
    de_members = [m for m in groups[key] if lang_of(m) == "de" and m.endswith(".html")]
    for m in de_members:
        canon = pages[m]["canon"]
        if canon.rstrip("/").endswith("/" + m):
            return m[:-5]
    return de_members[0][:-5] if de_members else None



def freitext_meldungen(pages, src, groups):
    """Dritte Klasse: Zahlen im Fliesstext. Kein Fehlschlag, eine Meldung.

    Der Pruefer liest data-preis, tour-card und xsell-card - also alle Stellen,
    die eine Maschine gesetzt hat. Zwei freie Saetze im Fliesstext liest er nicht;
    dort haben am 29.12. zwei rumaenische Seiten den deutschen Preis behalten,
    ohne dass irgendeine Pruefung angeschlagen hat.

    Gemeldet wird zweierlei:
    - der deutsche Preis einer Tour, der im Text einer fremdsprachigen Seite steht,
      obwohl dort der umgerechnete gilt (das ist der gefundene Fehler);
    - je Seite die Anzahl der Euro-Zahlen im Text, die zum Seitenpreis nicht passen
      (Preisspannen, Museumseintritte, Querverkaeufe - deshalb nur eine Zahl).
    """
    meldungen = []
    zaehler = []
    for rel, d in sorted(pages.items()):
        lang = lang_of(rel)
        slug = de_slug_of(rel, pages, groups)
        if not slug or slug not in src:
            continue
        base = float(src[slug]["preis"])
        ov = (src[slug].get("seiten") or {}).get(rel)
        erlaubt = {float(x) for x in ov} if ov else set()
        if lang == "ro" and src[slug].get("ro_regel") != "gleich":
            exp = float(int(base * 0.95 + 0.5))
        else:
            exp = base
        eigene = {float(x) for x in re.findall(r'data-preis="([\d.]+)"', d["html"])}
        text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ',
                re.sub(r'<(script|style)\b.*?</\1>', '', d["html"], flags=re.S)))
        zahlen = {float(x.replace(",", ".")) for x in re.findall(r'(\d+(?:[.,]\d+)?)\s*(?:€|EUR|euro)', text, re.I)}
        if lang != "de" and abs(base - exp) > 0.01 and base in zahlen:
            meldungen.append((rel, lang, base, exp))
        fremd = {z for z in zahlen if z not in eigene and z not in erlaubt
                 and abs(z - exp) > 0.01 and abs(z - base) > 0.01}
        if fremd:
            zaehler.append((rel, len(fremd)))
    return meldungen, zaehler


def main():
    strict = "--strict" in sys.argv
    src = json.load(open(SRC, encoding="utf-8"))["touren"]
    pages = group_pages()
    groups = find(pages)
    findings = []
    checked = 0
    for rel, d in sorted(pages.items()):
        spots = price_spots(d["html"])
        if not spots:
            continue
        slug = de_slug_of(rel, pages, groups)
        if not slug or slug not in src:
            continue
        base = float(src[slug]["preis"])
        # Ein Produkt kann zwei Preise haben (z.B. privates Speedboot: vier Stunden
        # 180 pro Boot, Ganztag 340 pro Boot). Fuer solche Seiten stehen die
        # zulaessigen Einstiegspreise in der Quelle unter "seiten".
        ov = (src[slug].get("seiten") or {}).get(rel)
        erlaubt = [float(x) for x in ov] if ov else None
        lang = lang_of(rel)
        if lang == "ro" and src[slug].get("ro_regel") != "gleich":
            exp = float(int(base * 0.95 + 0.5))
        else:
            exp = base
        checked += 1
        # Kategorieseiten listen mehrere Touren. Ihre Kachel "ab X EUR" nennt den
        # guenstigsten Eintrag der Liste, nicht den Preis einer einzelnen Tour;
        # verglichen wird dort nur das Preisfeld, das die Seite selbst bucht.
        # Tourseiten haben einen Preisblock; Kategorieseiten nicht. Bei ihnen
        # nennt die Kachel "ab X EUR" den guenstigsten Eintrag der Liste.
        is_category = "price-hero-amount" not in d["html"]
        # Je Art der Preisstelle zaehlt der kleinste Wert: das ist der "ab"-Preis,
        # den die Seite verspricht. Seiten mit mehreren Angeboten (Kurslisten,
        # mehrere Kreuzfahrten) melden so keinen Fehler, solange ihr Einstiegspreis
        # stimmt. Zusaetzlich wird jede Stelle gemeldet, die unter dem Quellpreis
        # liegt, weil ein zu billiger Preis die gefaehrliche Richtung ist.
        per_kind = defaultdict(list)
        for kind, val in spots:
            if val is None:
                continue
            if is_category and kind in ("fact", "tabelle"):
                continue
            per_kind[kind].append(val)
        for kind, vals in per_kind.items():
            if kind == "tabelle":
                # Preistabellen listen oft mehrere Produkte (z.B. Kursstufen).
                # Dort zaehlt nur die gefaehrliche Richtung: billiger als die Quelle.
                for v in vals:
                    if v < exp - 0.01:
                        findings.append((rel, kind, v, exp, base, lang, "unter Quellpreis"))
                continue
            low = min(vals)
            if erlaubt and any(abs(low - e) <= 0.01 for e in erlaubt):
                grenze = min(erlaubt)
                for v in vals:
                    if v < grenze - 0.01:
                        findings.append((rel, kind, v, grenze, base, lang, "unter Quellpreis"))
                continue
            if abs(low - exp) > 0.01:
                findings.append((rel, kind, low, exp, base, lang, "Einstiegspreis"))
            for v in vals:
                if v < exp - 0.01 and abs(v - low) > 0.01:
                    findings.append((rel, kind, v, exp, base, lang, "unter Quellpreis"))
    # ---- Kachelpreise: Tour- und Querkacheln gegen die Quelle
    cards_checked = 0
    cards_skipped = 0
    for rel, d in sorted(pages.items()):
        for kind, href, val, text in card_spots(d["html"]):
            if val is None:
                continue
            target = href_to_rel(href, pages)
            if not target:
                continue
            slug = de_slug_of(target, pages, groups)
            if not slug or slug not in src:
                cards_skipped += 1
                continue
            # Listenseiten ohne eigene Preisangabe (Kategorie-Hubs): ihre Kachel
            # nennt den guenstigsten Eintrag der Liste, nicht einen Tourpreis.
            if not books_price(pages[target]["html"]):
                cards_skipped += 1
                continue
            base = float(src[slug]["preis"])
            # Listenseiten, die im hreflang-Bund einer Tour haengen, aber mehrere
            # Touren zeigen (z.B. die englische Quad-Uebersicht): dort nennt die
            # Kachel den guenstigsten Eintrag, nicht den Preis einer Tour.
            if target in (src[slug].get("kachel_ziele") or []):
                cards_skipped += 1
                continue
            lang = lang_of(target)
            if lang == "ro" and src[slug].get("ro_regel") != "gleich":
                exp = float(int(base * 0.95 + 0.5))
            else:
                exp = base
            ov = (src[slug].get("seiten") or {}).get(target)
            if ov and any(abs(val - float(x)) <= 0.01 for x in ov):
                cards_checked += 1
                continue
            cards_checked += 1
            if abs(val - exp) > 0.01:
                findings.append((rel, "kachel:" + kind, val, exp, base, lang_of(rel), "Ziel " + target))

    checked += cards_checked
    findings.extend(pruefe_preisliste_json(ROOT))
    print(f"Geprueft: {checked} Preisstellen ({checked - cards_checked} auf Seiten, "
          f"{cards_checked} in Kacheln), {len(src)} Touren in der Quelle. "
          f"Kacheln ohne Quellpreis uebersprungen: {cards_skipped}.")
    if checked == 0:
        print("FEHLER: null Preisstellen gefunden. Ein Prueflauf ohne Dateien ist kein Ergebnis.")
        return 2
    meldungen, zaehler = freitext_meldungen(pages, src, groups)
    if meldungen:
        print("MELDUNGEN: deutscher Preis im Fliesstext einer fremdsprachigen Seite "
              "(kein Fehlschlag, bitte ansehen):")
        for rel, lang, base, exp in meldungen:
            print(f"  {rel:58s} deutsch {base:>6.0f}  erwartet {exp:>6.0f}  ({lang})")
    if zaehler:
        print(f"Zahlen im Fliesstext, die zum Seitenpreis nicht passen: "
              f"{sum(n for _, n in zaehler)} auf {len(zaehler)} Seiten "
              f"(Preisspannen, Eintritte, Querverkaeufe - nur ein Hinweis).")
    if not findings:
        print("Keine Abweichung.")
        return 0
    print(f"Abweichungen: {len(findings)}")
    for rel, kind, val, exp, base, lang, note in findings:
        print(f"  {rel:58s} {kind:10s} {val:>7.0f}  erwartet {exp:>7.0f}  (DE {base:.0f}, {lang}) {note}")
    return 1 if strict else 0


def pruefe_preisliste_json(root):
    """Sichtbare Zeilen, JSON-Knoten und die Abschnitte muessen dieselbe Zahl und dieselben Preise tragen."""
    import json as _j, re as _re, os as _os
    p = _os.path.join(root, "preise.html")
    if not _os.path.exists(p):
        return []
    h = open(p, encoding="utf-8").read()
    m = _re.search(r'<script type="application/ld\+json">(.*?)</script>', h, _re.S)
    if not m:
        return [("preise.html", "json:fehlt", 0, 0, 0, "de", "kein JSON-LD")]
    try:
        ld = _j.loads(m.group(1))
    except Exception:
        return [("preise.html", "json:ungueltig", 0, 0, 0, "de", "JSON-LD nicht parsebar")]
    out = []
    nodes = [g for g in ld.get("@graph", []) if g.get("@type") == "TouristTrip"]
    body = h[h.find("<table"):h.find("</table>")]
    rows, per, cur = [], {}, None
    for r in _re.findall(r'<tr[^>]*>.*?</tr>', body, _re.S):
        c = _re.search(r'<tr[^>]*class="([^"]*)"', r)
        if c and c.group(1) == "grp":
            cur = _re.sub(r'\s+', ' ', _re.sub(r'<[^>]+>', '', r)).strip(); per[cur] = 0; continue
        if "<td" in r and cur:
            rows.append(r); per[cur] = per.get(cur, 0) + 1
    if len(rows) != len(nodes):
        out.append(("preise.html", "json:zeilen", len(nodes), len(rows), 0, "de", "JSON-Knoten vs sichtbare Zeilen"))
    jp, tp = [], []
    for n in nodes:
        try:
            jp.append(float((n.get("offers") or {}).get("price")))
        except (TypeError, ValueError):
            jp.append(-1.0)
    for r in rows:
        c = _re.findall(r'<td[^>]*>(.*?)</td>', r, _re.S)
        v = -1.0
        if len(c) > 1:
            mm = _re.search(r'([\d.]+)', _re.sub(r'<[^>]+>', '', c[1]))
            if mm:
                v = float(mm.group(1).replace(".", ""))
        tp.append(v)
    if sorted(jp) != sorted(tp):
        out.append(("preise.html", "json:preise", len(nodes), len(rows), 0, "de", "Preise im JSON weichen von der Tabelle ab"))
    for l in [g for g in ld.get("@graph", []) if g.get("@type") == "ItemList"]:
        nm = _re.sub(r'\s+', ' ', l.get("name", "")).strip()
        elems = len(l.get("itemListElement") or [])
        rows_n = per.get(nm)
        if rows_n is None:
            out.append(("preise.html", "json:abschnitt", elems, 0, 0, "de", "Abschnitt ohne Tabellenzeilen: " + nm))
        elif not (l.get("numberOfItems") == elems == rows_n):
            out.append(("preise.html", "json:abschnitt", l.get("numberOfItems") or 0, rows_n, elems, "de", "numberOfItems/Eintraege/Zeilen: " + nm))
    return out


if __name__ == "__main__":
    sys.exit(main())
