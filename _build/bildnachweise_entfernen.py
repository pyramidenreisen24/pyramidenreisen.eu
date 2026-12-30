#!/usr/bin/env python3
"""Remove only the identified guest-photo source labels from generated pages.

Run from the repository root after the page generators. Default is a dry run.
"""
import glob
import html
import re
import sys

APPLY = "--apply" in sys.argv
TARGETS = [
    "2-stunden-quadtour.html", "bootstouren-inseln-hurghada.html", "delfin-tour.html",
    "el-gouna-ausfluege.html", "jeep-safari-hurghada.html", "kamelritt-hurghada.html",
    "kamelritt-marsa-alam.html", "luxor-ausflug-tal-der-koenige-karnak.html",
    "mahmya-insel-hurghada.html", "makadi-bay-ausfluege.html", "orange-bay-hurghada-ablauf.html",
    "orange-bay-hurghada.html", "paket-familie.html", "private-bootstouren-hurghada.html",
    "private-speedboot-inselhopping-hurghada.html", "quad-ausflug-hurghada24.html",
    "quad-ausflug.html", "quad-buggy-makadi-bay.html", "quad-touren-hurghada.html",
    "schnorchelausfluege-hurghada.html", "speedboot-tour-hurghada.html", "wuestensafaris-hurghada.html",
    "en/camel-ride-hurghada.html", "en/desert-safaris-hurghada.html", "en/jeep-safaris-hurghada.html",
    "en/orange-bay-hurghada.html", "en/private-speedboat-island-hopping-hurghada.html",
    "en/quad-bike-tours-hurghada.html", "en/quad-safari-hurghada-2027.html",
    "en/speedboat-tour-hurghada.html", "en/two-hour-quad-tour-hurghada.html",
    "nl/dolfijntocht-hurghada.html", "nl/speedboot-tour-hurghada.html", "nl/woestijnsafari-hurghada.html",
    "ro/calarie-pe-camila-marsa-alam.html", "ro/pachet-familie.html", "sv/delfintur-hurghada.html",
    "pferde-reiten-hurghada.html", "pl/jazda-konna-hurghada.html",
]
NOTE = re.compile(
    r"^\s*(?:Gästefotos\s+von\s+unseren\s+Touren|"
    r"Guest\s+photos?\s+from\s+our\s+tours|"
    r"Gastenfoto['’]s\s+van\s+onze\s+tochten|"
    r"Fotografii\s+de\s+la\s+oaspeții\s+excursiilor\s+noastre|"
    r"Gästfoton\s+från\s+våra\s+turer)\.?\s*$",
    re.IGNORECASE,
)
CAPTION_PREFIX = re.compile(r"^\s*(?:Gastfoto|Zdjęcie\s+gościa)\s*:\s*", re.IGNORECASE)
P = re.compile(r"(<p\b[^>]*>)(.*?)(</p\s*>)", re.IGNORECASE | re.DOTALL)
FIGCAPTION = re.compile(r"(<figcaption\b[^>]*>)(.*?)(</figcaption\s*>)", re.IGNORECASE | re.DOTALL)
FEE = re.compile(r'<span\b[^>]*class="[^"]*\bnaturschutz-fee\b[^"]*"[^>]*>.*?</span\s*>', re.IGNORECASE | re.DOTALL)


def visible_text(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", markup)).split())


def clean(page):
    counts = {"notes": 0, "mixed_source_sentences": 0, "caption_prefixes": 0}

    def clean_paragraph(match):
        opening, body, closing = match.groups()
        if NOTE.fullmatch(visible_text(body)):
            counts["notes"] += 1
            return ""
        fee = FEE.search(body)
        if fee and NOTE.fullmatch(visible_text(body[:fee.start()])):
            counts["mixed_source_sentences"] += 1
            return opening + body[fee.start():].lstrip() + closing
        return match.group(0)

    page = P.sub(clean_paragraph, page)

    def clean_caption(match):
        opening, body, closing = match.groups()
        remaining = CAPTION_PREFIX.sub("", body, count=1)
        if remaining != body:
            counts["caption_prefixes"] += 1
            return opening + remaining.lstrip() + closing
        return match.group(0)

    return FIGCAPTION.sub(clean_caption, page), counts


def main():
    totals = {"notes": 0, "mixed_source_sentences": 0, "caption_prefixes": 0}
    changed = []
    for path in TARGETS:
        try:
            with open(path, encoding="utf-8", errors="replace") as source:
                original = source.read()
        except FileNotFoundError:
            print("MISSING TARGET", path)
            continue
        updated, counts = clean(original)
        if updated == original:
            continue
        changed.append(path)
        for key, value in counts.items():
            totals[key] += value
        if APPLY:
            with open(path, "w", encoding="utf-8") as destination:
                destination.write(updated)
    print(("APPLIED" if APPLY else "DRY RUN"), totals, "html_files", len(changed))
    for path in changed:
        print(path)


if __name__ == "__main__":
    main()
