#!/usr/bin/env python3
"""Fail loudly if a sitemap is not a complete, parseable XML document.

Google reports "couldn't fetch" for a sitemap that does not parse, and a file
that ends mid-tag still returns 200 with the full length, so nothing else
notices. Run this after every write to sitemap.xml and before every push:

    python3 .github/scripts/check_sitemap.py [path-or-url]

The argument may be a local file or an https URL. Both shapes are supported:

  * a flat <urlset> of <url> entries, and
  * a <sitemapindex> of <sitemap> entries, in which case every child sitemap is
    resolved (from disk when the child lives on this site and the file exists,
    over the network otherwise) and the checks run over the union of their URLs.

Exit code 0 means: the document parses, ends with a complete closing tag, every
child sitemap resolves and parses, the union holds at least one <url>, no
<loc> is missing, and no <loc> appears twice. Anything else exits 1 with a
message that names the problem.
"""
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET

NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
SITE = "https://pyramidenreisen.eu/"


def fail(msg):
    print("SITEMAP CHECK FAILED: " + msg, file=sys.stderr)
    sys.exit(1)


def read(location):
    """Return the raw bytes of a local path or an https URL."""
    if location.startswith(("http://", "https://")):
        try:
            with urllib.request.urlopen(location, timeout=30) as r:
                return r.read()
        except Exception as e:
            fail("cannot fetch %s (%s)" % (location, e))
    try:
        return open(location, "rb").read()
    except OSError as e:
        fail("cannot read %s (%s)" % (location, e))


def parse(raw, where):
    text = raw.decode("utf-8", "replace").rstrip()
    if not (text.endswith("</urlset>") or text.endswith("</sitemapindex>")):
        fail("%s does not end with a complete closing tag. It ends with %r."
             % (where, text[-40:]))
    try:
        return ET.fromstring(raw)
    except ET.ParseError as e:
        fail("%s is not valid XML: %s" % (where, e))


def find(root, tag):
    return root.findall(NS + tag) or root.findall(tag)


def child_location(loc, parent):
    """Resolve a child sitemap reference to something readable."""
    if loc.startswith(("http://", "https://")):
        # prefer the local file when the child is on our own site
        if loc.startswith(SITE):
            rel = loc[len(SITE):]
            base = os.path.dirname(parent) if not parent.startswith("http") else ""
            local = os.path.join(base, rel) if base else rel
            if os.path.exists(local):
                return local
        return loc
    base = os.path.dirname(parent) if not parent.startswith("http") else ""
    return os.path.join(base, loc) if base else loc


def collect_urls(location, depth=0, seen_files=None):
    """Return the list of <loc> URLs for a sitemap file, following an index."""
    if seen_files is None:
        seen_files = set()
    if depth > 3:
        fail("sitemap index nesting deeper than 3 levels at %s" % location)
    if location in seen_files:
        fail("sitemap index refers to %s twice" % location)
    seen_files.add(location)

    raw = read(location)
    root = parse(raw, location)
    tag = root.tag.replace(NS, "")

    if tag == "sitemapindex":
        children = find(root, "sitemap")
        if not children:
            fail("%s is a <sitemapindex> with no <sitemap> entries" % location)
        urls = []
        for s in children:
            loc = s.find(NS + "loc")
            if loc is None:
                loc = s.find("loc")
            if loc is None or not (loc.text or "").strip():
                fail("a <sitemap> entry in %s has no <loc>" % location)
            child = loc.text.strip()
            urls.extend(collect_urls(child_location(child, location), depth + 1, seen_files))
        return urls

    if tag != "urlset":
        fail("%s has an unexpected root element <%s>" % (location, tag))

    urls = []
    for u in find(root, "url"):
        loc = u.find(NS + "loc")
        if loc is None:
            loc = u.find("loc")
        if loc is None or not (loc.text or "").strip():
            fail("a <url> entry in %s has no <loc>" % location)
        urls.append(loc.text.strip())
    return urls


def main():
    location = sys.argv[1] if len(sys.argv) > 1 else "sitemap.xml"
    urls = collect_urls(location)

    if not urls:
        fail("%s holds no <url> entries" % location)

    seen, dupes = set(), []
    for loc in urls:
        if loc in seen and loc not in dupes:
            dupes.append(loc)
        seen.add(loc)
    if dupes:
        fail("%d duplicate <loc> entries, first: %s" % (len(dupes), dupes[0]))

    bad = [l for l in urls if not l.startswith(SITE)]
    if bad:
        fail("%d <loc> entries are not on %s, first: %s" % (len(bad), SITE, bad[0]))

    print("sitemap OK: %d urls from %s, no duplicates, all on %s" % (len(urls), location, SITE))


if __name__ == "__main__":
    main()
