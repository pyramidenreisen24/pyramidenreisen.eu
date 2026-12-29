#!/usr/bin/env python3
"""Prueft alle Sprachseiten aus _build/sprach/ auf Vollstaendigkeit.

Aufruf:  python3 _build/sprach_pruefen.py

Je Seite: existiert die Datei, steht sie in der Hub-Tabelle ihrer Sprache,
steht sie in der Sitemap ihrer Sprache, wie viele hreflang-Fassungen hat sie,
und laufen die Pruefungen des Generators durch.
Nach jedem Rebase laufen lassen: ein Rebase kann Hub-Zeilen und Sitemap-Eintraege
stillschweigend verlieren, wenn er die main-Fassung derselben Datei behaelt.
"""
import json, glob, re, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUB = {"nl": "nl/boottochten-hurghada.html",
       "pl": "pl/rejsy-lodzia-hurghada.html",
       "hu": "hu/hajos-turak-hurghada.html"}
MIN_HREFLANG = 5

# Deutsche Woerter, die in den strukturierten Daten einer Zielsprachenseite nichts
# zu suchen haben. Der Text dort ist unsichtbar, deshalb faellt er niemandem auf.
DE_WORTE = re.compile(r'\b(und|nicht|Sie|wir|ist|sind|der|die|das|dem|den|mit|für|auf|im|am|'
                      r'ein|eine|einen|beim|zum|zur|über|ohne|werden|wird|können|müssen|aber|'
                      r'auch|nur|noch|schon|sehr|hier|dort|Stunden|Std|Kinder|Preis|Boot|Insel|'
                      r'Abfahrt|Rückfahrt|inklusive|pro Person|pro Boot|Tour in)\b')


def main():
    problems = []
    specs = sorted(glob.glob(os.path.join(ROOT, "_build/sprach/*.json")))
    if not specs:
        print("FEHLER: keine Spezifikation unter _build/sprach/ gefunden. "
              "Eine Pruefung ohne gepruefte Datei ist ein Fehlschlag, kein Ergebnis.")
        return 2
    print("%-42s %-4s %-8s %-4s %s" % ("Seite", "Hub", "Sitemap", "hl", "Generator"))
    for path in specs:
        spec = json.load(open(path, encoding="utf-8"))
        out, lang = spec["out"], spec["lang"]
        full = os.path.join(ROOT, out)
        if not os.path.exists(full):
            problems.append("%s fehlt" % out)
            print("%-42s %-4s %-8s %-4s %s" % (out, "-", "-", "-", "FEHLT"))
            continue
        page = open(full, encoding="utf-8").read()
        hub_path = os.path.join(ROOT, HUB[lang])
        in_hub = ("/" + out) in open(hub_path, encoding="utf-8").read()
        sm_path = os.path.join(ROOT, "sitemap-%s.xml" % lang)
        in_sm = spec["url"] in open(sm_path, encoding="utf-8").read()
        hl = len(re.findall(r'<link rel="alternate" hreflang=', page))
        run = subprocess.run([sys.executable, os.path.join(ROOT, "_build/sprach_seiten.py"), path],
                             cwd=ROOT, capture_output=True, text=True)
        gen = "ok" if "Pruefungen: in Ordnung" in run.stdout else "FEHLER"
        css = (re.search(r'brand\.css\?v=([^"&]*)', page) or [None, "-"])[1]
        con = (re.search(r'consent\.js\?v=([^"&]*)', page) or [None, "-"])[1]
        wa = re.search(r'class="whatsapp-button', page) is not None
        # Strukturierte Daten: genau ein TouristTrip, und darin kein deutscher Satz.
        trips = 0
        crumbs = 0
        ld_deutsch = []
        for b in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
            roh = b.group(1)
            try:
                daten = json.loads(roh)
            except ValueError:
                problems.append("%s: JSON-LD nicht lesbar" % out)
                continue
            knoten = daten.get("@graph") if isinstance(daten, dict) and daten.get("@graph") else [daten]
            for k in knoten:
                if isinstance(k, dict) and k.get("@type") == "TouristTrip":
                    trips += 1
                if isinstance(k, dict) and k.get("@type") == "BreadcrumbList":
                    crumbs += 1
                if isinstance(k, dict) and k.get("@type") == "WebSite":
                    if k.get("inLanguage") != lang:
                        problems.append("%s: WebSite inLanguage = %r" % (out, k.get("inLanguage")))
            if len(DE_WORTE.findall(roh)) >= 2:
                ld_deutsch.append(roh[:60])
        if trips != 1:
            problems.append("%s: %d TouristTrip-Knoten statt einem" % (out, trips))
        if crumbs != 1:
            problems.append("%s: %d BreadcrumbList-Knoten statt einem" % (out, crumbs))
        if ld_deutsch:
            problems.append("%s: deutscher Text im JSON-LD (%s)" % (out, ld_deutsch[0]))
        print("%-40s hub=%-4s sm=%-4s hl=%-2d css=%-8s consent=%-11s wa=%-3s tt=%d %s"
              % (out, "ja" if in_hub else "NEIN", "ja" if in_sm else "NEIN", hl,
                 css, con, "ja" if wa else "NEIN", trips, gen))
        if not in_hub:
            problems.append("%s: keine Hub-Zeile in %s" % (out, HUB[lang]))
        if not in_sm:
            problems.append("%s: fehlt in sitemap-%s.xml" % (out, lang))
        if hl < MIN_HREFLANG:
            problems.append("%s: nur %d hreflang-Fassungen" % (out, hl))
        if not wa:
            problems.append("%s: kein WhatsApp-Knopf" % out)
        if gen != "ok":
            problems.append("%s: Generatorpruefung fehlgeschlagen" % out)
        # Zahl der #organization-Vorkommen gegen die deutsche Zwillingsseite.
        # Nicht "mindestens eins": eine fehlende Referenz faellt niemandem auf, bis
        # jemand sie zaehlt.
        try:
            seite = open(out, encoding="utf-8").read().count("#organization")
            zwilling = open(spec["de"], encoding="utf-8").read().count("#organization")
        except OSError as e:
            problems.append("%s: Zwillingsseite nicht lesbar (%s)" % (out, e))
        else:
            if seite < zwilling:
                problems.append("%s: %d #organization, Zwilling %s hat %d"
                                % (out, seite, spec["de"], zwilling))
    print()
    if problems:
        print("PROBLEME (%d):" % len(problems))
        for p in problems:
            print("  -", p)
        return 1
    print("geprueft: %d Seiten, davon in Ordnung: %d" % (len(specs), len(specs)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
