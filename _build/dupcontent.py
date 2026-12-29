#!/usr/bin/env python3
"""Findet Kartenblöcke auf derselben Seite, die dasselbe sagen.

Zwei Blöcke mit verschiedenen Überschriften können denselben Inhalt haben
(Beispiel: "Was das Museum ist" und "Kurz gesagt"). Dieses Skript vergleicht
je Seite alle Karten miteinander und meldet Paare mit hoher Wortüberschneidung.

Aufruf:  python3 _build/dupcontent.py [--threshold 0.30] [--paths ...]
"""
import argparse
import itertools
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARD = re.compile(
    r'<div class="card[^"]*">(.*?)</div>\s*(?=<div class="card|</main>|<footer)', re.S
)
H2 = re.compile(r"<h2[^>]*>(.*?)</h2>", re.S)
# Blöcke, die Fakten der Seite planmäßig wiederholen, bleiben außen vor.
SKIP = re.compile(
    r"frag|faq|frage|pytani|frågor|kérdés|vraag|intreb|întreb|question|pregunt|"
    r"\bpris|\bpreis|\bprice|\bcena|\bprix|\bár\b|\bpłatno|\bbuchung|\bbooking|"
    r"\bboka|\brezerwac|\bfoglal|\bbuchen|\breserv",
    re.I,
)


def cards(path):
    html = path.read_text(encoding="utf-8", errors="replace")
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.S)
    out = []
    for m in CARD.finditer(body):
        block = m.group(1)
        h = H2.search(block)
        if not h:
            continue
        text = re.sub(r"<[^>]+>", " ", block)
        tokens = set(re.findall(r"\w{4,}", text.lower()))
        if len(tokens) < 20:
            continue
        title = re.sub(r"<[^>]+>", "", h.group(1)).strip()
        if SKIP.search(title):
            continue
        out.append((title, tokens))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threshold", type=float, default=0.30)
    ap.add_argument("--paths", nargs="*")
    args = ap.parse_args()

    if args.paths:
        files = [(ROOT / p).resolve() for p in args.paths]
    else:
        files = sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts)

    hits = []
    for f in files:
        if not f.exists():
            continue
        try:
            cs = cards(f)
        except OSError:
            continue
        for (h1, t1), (h2, t2) in itertools.combinations(cs, 2):
            j = len(t1 & t2) / len(t1 | t2)
            if j >= args.threshold:
                hits.append((j, str(f.relative_to(ROOT)), h1, h2))

    hits.sort(reverse=True)
    for j, f, h1, h2 in hits:
        print(f"{j:.2f}  {f}  \"{h1}\" <> \"{h2}\"")
    print(f"\n{len(hits)} Paare über {args.threshold:.2f} in {len(files)} Seiten")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
