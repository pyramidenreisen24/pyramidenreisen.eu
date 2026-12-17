# Build and check scripts (not served)

These were sitting in the site root, where GitHub Pages served each one as plain
text at 200. They are development scripts, nothing on the site loads them, and
they are kept here for the next batch.

They are not deleted because they still describe how the pages were built and
what was checked.

## Two things to know before re-running one

1. Every script here was written to be run **from the repository root**, and it
   reads and writes paths like `en/index.html` or `images/...`. Run them from the
   root with an explicit path, e.g. `python3 _internal/scripts/validate.py`, and
   check the paths at the top of the file first. Do not run them from inside
   `_internal/`.
2. Some of them edit live pages in place. Read the script before running it.

## What is what

Builders, they write whole pages:
`build.py`, `build_en.py`

Validators and checkers, they only read:
`validate.py`, `validate_en.py`, `verify_cat.py`, `verify_en.py`, `verify_fix.py`,
`final_check.py`, `en_check.py`, `chk2.py`, `chk3.py`, `chk4.py`, `chk_img.py`,
`livecheck.py`, `livecheck_en.py`

Inspection helpers, they print what is on a page:
`analyze.py`, `ctx.py`, `dump_facts.py`, `dump_inc.py`, `dump_li.py`, `en_dump.py`,
`en_map.py`, `en_prices.py`, `gap.py`, `gap_cards.py`, `find_anchor.py`,
`cmp_card.py`, `li_short.py`

One-off edit scripts, already applied:
`patch2.py`, `patch_cat.py`, `fix2.py`, `insert_quad.py`

Screenshots and text helpers:
`scan.mjs`, `shot.mjs`, `shot2.mjs` (headless Chrome captures),
`strip_css.txt` (notes on the inline CSS block)

## Catalogues

`_internal/data/cat_de.json` and `_internal/data/cat_en.json` are the tour
catalogues the builders read. Nothing on the site fetches them at runtime.

## Why this directory is safe

GitHub Pages runs Jekyll on this repository, and Jekyll ignores any directory
whose name starts with an underscore, so nothing under `_internal/` is served.
Verified live: `https://pyramidenreisen.eu/_internal/` returns 404.
