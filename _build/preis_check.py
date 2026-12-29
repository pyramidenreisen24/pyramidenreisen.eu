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
    print(f"Geprueft: {checked} Seiten mit Preisangaben, {len(src)} Touren in der Quelle.")
    if not findings:
        print("Keine Abweichung.")
        return 0
    print(f"Abweichungen: {len(findings)}")
    for rel, kind, val, exp, base, lang, note in findings:
        print(f"  {rel:58s} {kind:10s} {val:>7.0f}  erwartet {exp:>7.0f}  (DE {base:.0f}, {lang}) {note}")
    return 1 if strict else 0


if __name__ == "__main__":
    sys.exit(main())
