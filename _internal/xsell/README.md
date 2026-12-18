# xsell: the "Wählen Sie Ihr Erlebnis" strip and the hub card bullets

Two things live here, both generated from the two catalogue files next to this
script:

1. **The cross-sell strip** on every tour page: six alternative tours from the
   same catalogue, each with its own photo and its own price, linking to the
   real page. English pages use the English catalogue and English wording.
2. **The hub cards**: one badge and two highlight bullets on every card of the
   twelve tour hubs (six German, six English).

## Run it

From the repository root, no dependencies beyond the Python standard library:

```bash
python3 _internal/xsell/build.py --check    # what would change, writes nothing
python3 _internal/xsell/build.py            # rebuild both languages
python3 _internal/xsell/build.py de         # German only
python3 _internal/xsell/build.py --page orange-bay-hurghada.html
python3 _internal/xsell/build.py --hubs     # re-apply the hub badges and bullets
```

## The markers, and why they exist

Every strip sits between two comments:

```
<!-- xsell:start -->
...
<!-- xsell:end -->
```

A script that rewrites a page body should carry everything between those two
markers across unchanged, or simply delete the whole marked span: the next run
of `build.py` puts a fresh strip back in the right place, and nothing has to be
researched again. `build.py` itself replaces the marked span in place when it
finds one, so running it twice is safe.

## The catalogues

`cat_de.json` and `cat_en.json` hold one entry per tour:

| field | meaning |
|---|---|
| `href` | the page, absolute from the site root |
| `title` | the card heading, taken from that tour's own hub card or its `h1` |
| `price` | the price **as printed on that page** ("ab 25 € pro Person", "from 85 € per person") |
| `cat` | `boot`, `wueste`, `kultur`, `tauchen` or `nil` |
| `place` | used only to order the alternatives, same place first |
| `badge` | `Privat` / `Hoteltransfer` / `Mit Guide`, or `Private` / `Hotel transfer` / `With guide` |
| `hl` | the two card bullets, copied word for word from that page |
| `strip` | `false` for a tour with no price on its own page: it never becomes a card |

The rule the files obey: every price string and every bullet appears verbatim
on the page it points at. If a page changes its price, change the catalogue
entry too, or the card will quote a price the page no longer shows.

## Adding a tour

Add the entry, run `build.py --hubs` to put its badge and bullets on the hub
cards, then `build.py` to refresh every strip. New pages are picked up
automatically as long as they have the usual hero card and a catalogue entry.
