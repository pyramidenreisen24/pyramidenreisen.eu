#!/usr/bin/env python3
"""Traegt eine neue Sprachfassung in die passende Sitemap ein.
Aufruf: python3 _build/sprach_sitemap.py _build/sprach/<name>.json [datum]"""
import re, json, sys, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = json.load(open(sys.argv[1], encoding="utf-8"))
date = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
sm = os.path.join(ROOT, "sitemap-%s.xml" % spec["lang"])
s = open(sm, encoding="utf-8").read()
if "<loc>%s</loc>" % spec["url"] in s:
    print("schon eingetragen:", spec["url"]); sys.exit(0)
entry = "<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (spec["url"], date)
s = s.replace("</urlset>", entry + "</urlset>")
open(sm, "w", encoding="utf-8").write(s)
print("eingetragen in", os.path.basename(sm), ":", spec["url"], date)
