#!/usr/bin/env python3
"""Prueft alle Preise im Repo gegen build/preise.json.

Eine Quelle: build/preise.json (deutscher Preis je Tour).
Regeln: jede Sprachfassung traegt den deutschen Preis; Rumaenisch den deutschen
Preis minus 5 Prozent, kaufmaennisch gerundet, ausser ro_regel = "gleich".
Ausgabe: jede Abweichung mit Datei und Art der Preisstelle. Exit 1 bei Funden,
wenn --strict gesetzt ist.
"""
import json, os, re, sys, glob
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "preise.json")
LANGS = ("de", "en", "nl", "fr", "hu", "sv", "pl", "ro")


def lang_of(path):
    seg = path.split("/")[0]
    return seg if "/" in path and seg in LANGS else "de"


def price_spots(html):
    """Alle Preisstellen einer Seite: (art, wert)."""
    out = []
    for m in re.finditer(r'data-preis="([0-9]+(?:[.,][0-9]+)?)"', html):
        out.append(("preisfeld", num(m.group(1))))
    for m in re.finditer(r'class="price-hero-amount"[^>]*>\s*[^0-9]{0,14}([0-9][0-9.,]*)', html):
        out.append(("preisblock", num(m.group(1))))
    for m in re.finditer(r'"price":\s*"?([0-9]+(?:[.,][0-9]+)?)', html):
        out.append(("json-ld", num(m.group(1))))
    for m in re.finditer(r'<div class="fact"><b>[^0-9]{0,12}([0-9][0-9.,]*)\s*(?:&euro;|€)', html):
        out.append(("fact", num(m.group(1))))
    for m in re.finditer(r'<td[^>]*data-label="Preis"[^>]*>\s*([0-9][0-9.,]*)', html):
        out.append(("tabelle", num(m.group(1))))
    return out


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
    for m in groups[key]:
        if lang_of(m) == "de" and m.endswith(".html"):
            return m[:-5]
    return None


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
        lang = lang_of(rel)
        if lang == "ro" and src[slug].get("ro_regel") != "gleich":
            exp = float(int(base * 0.95 + 0.5))
        else:
            exp = base
        checked += 1
        for kind, val in spots:
            if val is None:
                continue
            if abs(val - exp) > 0.01:
                findings.append((rel, kind, val, exp, base, lang))
    print(f"Geprueft: {checked} Seiten mit Preisangaben, {len(src)} Touren in der Quelle.")
    if not findings:
        print("Keine Abweichung.")
        return 0
    print(f"Abweichungen: {len(findings)}")
    for rel, kind, val, exp, base, lang in findings:
        print(f"  {rel:60s} {kind:10s} {val:>7.0f}  erwartet {exp:>7.0f}  (DE {base:.0f}, {lang})")
    return 1 if strict else 0


if __name__ == "__main__":
    sys.exit(main())
