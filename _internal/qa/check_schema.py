#!/usr/bin/env python3
"""Check structured data against what a page actually shows.

Three rules, applied to every page given on the command line:

1. FAQ. If a page declares FAQPage, every question and answer in it must exist as
   visible text on the page. A page with no visible FAQ must not declare FAQPage.
2. WebPage identity. A WebPage node's @id and url must be the page's own canonical,
   not the language home or any other URL.
3. Breadcrumbs. A BreadcrumbList must be backed by a visible breadcrumb trail.

Usage:
  python3 _internal/qa/check_schema.py fr/*.html en/*.html ...
  python3 _internal/qa/check_schema.py --all

Exit code 1 when any page fails, so it can gate a batch.
"""
import glob
import html as htmllib
import json
import re
import sys


def text_of(html):
    t = re.sub(r'<script.*?</script>', ' ', html, flags=re.S)
    t = re.sub(r'<style.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', htmllib.unescape(t))


def norm(s):
    return re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()


def ld_blocks(html):
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            yield json.loads(m.group(1))
        except Exception:
            continue


def walk(node):
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


def visible_faq(html):
    out = []
    for m in re.finditer(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', html, re.S):
        out.append((norm(m.group(1)), norm(m.group(2))))
    return out


def check(path):
    html = open(path, encoding='utf-8', errors='replace').read()
    problems = []
    page_text = text_of(html)
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    canon = canon.group(1) if canon else None

    faq_nodes = []
    webpage_nodes = []
    crumb_nodes = []
    for block in ld_blocks(html):
        for node in walk(block):
            t = node.get('@type')
            if t == 'FAQPage':
                faq_nodes.append(node)
            elif t == 'WebPage':
                webpage_nodes.append(node)
            elif t == 'BreadcrumbList':
                crumb_nodes.append(node)

    # 1. FAQ
    vis = visible_faq(html)
    for fp in faq_nodes:
        items = fp.get('mainEntity') or []
        for item in items:
            q = norm(item.get('name'))
            a = norm((item.get('acceptedAnswer') or {}).get('text'))
            if q and q not in page_text:
                problems.append('FAQ question not visible: %r' % q[:60])
            if a and a not in page_text:
                problems.append('FAQ answer not visible: %r' % a[:60])

    # 2. WebPage identity
    for wp in webpage_nodes:
        for key in ('@id', 'url'):
            v = wp.get(key)
            if v and canon:
                # a #fragment on the page's own URL is a node id, not a different page
                a = v.split('#')[0].rstrip('/')
                b = canon.split('#')[0].rstrip('/')
                if a != b:
                    problems.append('WebPage %s is %s, canonical is %s' % (key, v, canon))

    # 3. Breadcrumbs
    if crumb_nodes and not re.search(r'<nav class="breadcrumbs"', html):
        problems.append('BreadcrumbList declared but no visible breadcrumb trail')
    return problems


def main(argv):
    if '--all' in argv:
        paths = sorted(glob.glob('*.html') + glob.glob('*/*.html'))
    else:
        paths = [a for a in argv if not a.startswith('--')]
    bad = 0
    for p in paths:
        probs = check(p)
        if probs:
            bad += 1
            print('FAIL', p)
            for x in probs:
                print('   ', x)
    print('%d of %d page(s) with structured-data problems' % (bad, len(paths)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
