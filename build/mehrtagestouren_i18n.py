#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gemeinsame Sprachfassungs-Helfer: hreflang-Satz (inkl. x-default) und Sprachleiste.

Regel x-default: deutsche Fassung, wenn es sie gibt, sonst englisch, sonst die Seite selbst.
Sprachleiste: immer alle acht Sprachen, jede auf ihre echte Fassung; wo eine Fassung fehlt,
auf die Startseite dieser Sprache."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mehrtagestouren import SLUGS as DE_SLUGS
import mehrtagestouren_data_en as _EN
import mehrtagestouren_data_fr as _FR
import mehrtagestouren_data_sv as _SV
import mehrtagestouren_data_nl as _NL
import mehrtagestouren_data_pl as _PL
import mehrtagestouren_data_ro as _RO
import mehrtagestouren_data_hu as _HU

BASE = "https://pyramidenreisen.eu"
ORDER = ["de", "en", "fr", "hu", "nl", "pl", "ro", "sv"]
MODS = {"en": _EN.EN, "fr": _FR.FR, "sv": _SV.SV, "nl": _NL.NL,
        "pl": _PL.PL, "ro": _RO.RO, "hu": _HU.HU}
HUBS = {"de": "mehrtagestouren-hurghada", "en": _EN.HUB["slug"], "fr": _FR.HUB["slug"],
        "sv": _SV.HUB["slug"], "nl": _NL.HUB["slug"], "pl": _PL.HUB["slug"],
        "ro": _RO.HUB["slug"], "hu": _HU.HUB["slug"]}
CODE = {"de": "DE", "en": "EN", "fr": "FR", "hu": "HU", "nl": "NL", "pl": "PL", "ro": "RO", "sv": "SV"}


def route_slug(lang, rid):
    if lang == "de":
        return DE_SLUGS.get(rid)
    return (MODS[lang].get(rid) or {}).get("slug")


def route_path(lang, rid):
    sl = route_slug(lang, rid)
    if not sl:
        return None
    return ("" if lang == "de" else lang + "/") + sl + ".html"


def hub_path(lang):
    return ("" if lang == "de" else lang + "/") + HUBS[lang] + ".html"


def page_path(lang, rid=None):
    return hub_path(lang) if rid is None else route_path(lang, rid)


def alternates(cur, rid=None):
    """Acht hreflang-Zeilen plus x-default, in fester Reihenfolge."""
    out = []
    for l in ORDER:
        p = page_path(l, rid)
        if p:
            out.append(f'<link rel="alternate" hreflang="{l}" href="{BASE}/{p}">')
    xd = page_path("de", rid) or page_path("en", rid) or page_path(cur, rid)
    if xd:
        out.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/{xd}">')
    return "\n".join(out) + "\n"


def langbar(cur, rid=None, label=""):
    """Alle acht Sprachen; fehlende Fassung zeigt auf die Startseite der Sprache."""
    parts = []
    for l in ORDER:
        p = page_path(l, rid)
        href = "/" + p if p else "/" + ("" if l == "de" else l + "/")
        aria = ' aria-current="true"' if l == cur else ""
        parts.append(f'<a href="{href}" hreflang="{l}" lang="{l}"{aria}>{CODE[l]}</a>')
    return ('<nav class="tr-langbar" aria-label="' + label + '"><div class="tr-langbar-in">'
            + "".join(parts) + "</div></nav>")
