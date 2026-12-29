#!/usr/bin/env python3
"""Traegt eine neue Sprachfassung in die hreflang-Gruppe und in die Sprachleiste
der vorhandenen Fassungen ein (beide Richtungen).

Aufruf: python3 _build/sprach_gruppe.py _build/sprach/<name>.json
"""
import re, json, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANG_ORDER = ["de", "en", "fr", "hu", "nl", "pl", "ro", "sv"]


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def write(p, t):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8") as f:
        f.write(t)


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    lang, url = spec["lang"], spec["url"].replace("https://pyramidenreisen.eu", "")
    de = spec["de"] if spec["de"].startswith("/") else "/" + spec["de"]
    de_html = read(de.lstrip("/"))
    members = {}
    for l, u in re.findall(r'<link rel="alternate" hreflang="([a-z-]+)" href="([^"]+)">', de_html):
        if l == "x-default":
            continue
        members[l] = u.replace("https://pyramidenreisen.eu", "")
    members.setdefault("de", de)
    members[lang] = url
    order = [l for l in LANG_ORDER if l in members]
    link = '<link rel="alternate" hreflang="%s" href="%s">' % (
        lang, "https://pyramidenreisen.eu" + url)

    for l, page in members.items():
        if l == lang:
            continue
        path = page.lstrip("/")
        if path.endswith("/"):
            path += "index.html"
        if not os.path.exists(os.path.join(ROOT, path)):
            print("  fehlt, uebersprungen:", path)
            continue
        s = read(path)
        changed = []
        if link not in s:
            # nach dem letzten vorhandenen alternate-Link einsetzen
            last = None
            for m in re.finditer(r'<link rel="alternate" hreflang="[a-z-]+" href="[^"]+">', s):
                last = m
            if last is None:
                print("  keine hreflang-Zeile:", path)
            else:
                s = s[: last.end()] + "\n" + link + s[last.end():]
                changed.append("hreflang")
        nav = re.search(r'(<nav class="tr-langbar"[^>]*><div class="tr-langbar-in">)(.*?)(</div></nav>)', s, re.S)
        if nav and ('href="%s"' % url) in nav.group(2):
            nav = None
        if nav and re.search(r'hreflang="%s" lang="%s"' % (lang, lang), nav.group(2)):
            # Eintrag zeigt bisher auf einen Hub: auf die neue Seite umhaengen
            body = re.sub(r'<a href="[^"]+" hreflang="%s" lang="%s"[^>]*>([A-Z]+)</a>' % (lang, lang),
                          '<a href="%s" hreflang="%s" lang="%s">\\1</a>' % (url, lang, lang),
                          nav.group(2))
            s = s[: nav.start(2)] + body + s[nav.end(2):]
            changed.append("Sprachleiste")
            nav = None
        if nav:
            entries = re.findall(r'<a href="[^"]+" hreflang="([a-z-]+)"[^>]*>[A-Z]+</a>', nav.group(2))
            new_a = '<a href="%s" hreflang="%s" lang="%s">%s</a>' % (url, lang, lang, lang.upper())
            pos = len(entries)
            for i, code in enumerate(entries):
                if code in LANG_ORDER and LANG_ORDER.index(code) > LANG_ORDER.index(lang):
                    pos = i
                    break
            parts = re.findall(r'<a href="[^"]+" hreflang="[a-z-]+"[^>]*>[A-Z]+</a>', nav.group(2))
            s = s[: nav.start(2)] + "".join(parts[:pos] + [new_a] + parts[pos:]) + s[nav.end(2):]
            changed.append("Sprachleiste")
        if changed:
            write(path, s)
            print("  %-58s %s" % (path, ", ".join(changed)))
        else:
            print("  %-58s unveraendert" % path)


if __name__ == "__main__":
    main()
