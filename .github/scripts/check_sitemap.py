#!/usr/bin/env python3
"""Fail loudly if sitemap.xml is not a complete, parseable XML document.

Google reports "couldn't fetch" for a sitemap that does not parse, and a file
that ends mid-tag still returns 200 with the full length, so nothing else
notices. Run this after every write to sitemap.xml and before every push:

    python3 _internal/qa/check_sitemap.py [path]

Exit code 0 means the file parses, ends with a complete </urlset>, holds at
least one <url>, and carries no duplicate <loc>. Anything else exits 1 with a
message that names the problem.
"""
import sys
import xml.etree.ElementTree as ET

NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def fail(msg):
    print("SITEMAP CHECK FAILED: " + msg, file=sys.stderr)
    sys.exit(1)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "sitemap.xml"
    try:
        raw = open(path, "rb").read()
    except OSError as e:
        fail("cannot read %s (%s)" % (path, e))

    text = raw.decode("utf-8", "replace").rstrip()
    if not text.endswith("</urlset>"):
        fail(
            "%s does not end with a complete </urlset>. It ends with %r. "
            "A truncated closing tag makes the whole sitemap unparseable and "
            "Google stops fetching it." % (path, text[-40:])
        )

    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        fail("%s is not valid XML: %s" % (path, e))

    urls = root.findall(NS + "url") or root.findall("url")
    if not urls:
        fail("%s contains no <url> entries" % path)

    locs = []
    for u in urls:
        loc = u.find(NS + "loc")
        if loc is None:
            loc = u.find("loc")
        if loc is None or not (loc.text or "").strip():
            fail("a <url> entry has no <loc>")
        locs.append(loc.text.strip())

    seen, dupes = set(), []
    for loc in locs:
        if loc in seen and loc not in dupes:
            dupes.append(loc)
        seen.add(loc)
    if dupes:
        fail("%d duplicate <loc> entries, first: %s" % (len(dupes), dupes[0]))

    bad = [l for l in locs if not l.startswith("https://pyramidenreisen.eu/")]
    if bad:
        fail("%d <loc> entries are not on https://pyramidenreisen.eu/, first: %s" % (len(bad), bad[0]))

    print("sitemap OK: %d urls, ends with </urlset>, no duplicates" % len(locs))


if __name__ == "__main__":
    main()
