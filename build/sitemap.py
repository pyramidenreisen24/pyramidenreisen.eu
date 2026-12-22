#!/usr/bin/env python3
"""Erzeugt sitemap.xml aus den Seiten selbst.

Aufnahme: kein noindex, kein Meta-Refresh, Canonical zeigt auf die Seite
selbst. Sprachen wahlweise begrenzen:
  python3 build/sitemap.py            # alle Sprachen
  python3 build/sitemap.py de en      # nur Deutsch und Englisch
  python3 build/sitemap.py de         # nur Deutsch
"""
import re, os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu/'

def lang_of(f):
    m = re.match(r'([a-z]{2}(?:-[a-z]{2})?)/', f)
    return m.group(1) if m else 'de'

def url_of(f):
    return BASE + (f[:-10] if f.endswith('index.html') else f)

def main():
    only = set(sys.argv[1:])
    urls = []
    for f in glob.glob('**/*.html', recursive=True):
        if f.startswith(('node_modules', '.git')):
            continue
        if only and lang_of(f) not in only:
            continue
        h = open(f, encoding='utf-8', errors='replace').read()
        if 'noindex' in h or 'http-equiv="refresh"' in h:
            continue
        m = re.search(r'<link rel="canonical" href="([^"]+)"', h)
        if not m or m.group(1) != url_of(f):
            continue
        urls.append(url_of(f))
    urls = sorted(set(urls))
    body = ''.join('<url><loc>%s</loc></url>\n' % u for u in urls)
    with open('sitemap.xml', 'w', encoding='utf-8') as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                 + body + '</urlset>\n')
    print('sitemap.xml:', len(urls), 'URLs', ('(nur %s)' % ','.join(sorted(only)) if only else '(alle Sprachen)'))

if __name__ == '__main__':
    main()
