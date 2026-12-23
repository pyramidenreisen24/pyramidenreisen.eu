#!/usr/bin/env python3
"""Erzeugt einen Sitemap-Index plus eine Sitemap je Sprache, jeweils mit lastmod.

lastmod kommt aus dem letzten Git-Commit der Datei; gibt es keinen (neue Datei),
aus der Dateizeit. Es wird kein Datum erfunden.
"""
import re, os, sys, glob, subprocess, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu/'

AUSSCHLUSS = {
    'impressum.html', 'agb.html', 'datenschutz.html', 'stornierung.html',
    'links/', 'bildnachweis.html', 'en/privacy.html', 'en/cancellation.html',
    'alle-seiten.html', 'en/all-pages.html', 'fr/toutes-les-pages.html', 'hu/osszes-oldal.html',
    'nl/alle-paginas.html', 'pl/wszystkie-strony.html', 'ro/toate-paginile.html', 'sv/alla-sidor.html',
    'hg-reisen.html', 'hg-reisen-angebote.html', 'hg-reisen-kontakt.html', 'hg-reisen-kreuzfahrt.html',
    'hg-reisen-mehr.html', 'hg-reisen-unterkunft.html', 'hg-reisen-urlaubsreisen.html',
    'skr-reisen.html', 'tui-blue.html', 'tui-oesterreich.html', 'ab-in-den-urlaub.html',
    'nl/hg-reisen.html', 'nl/hg-reisen-aanbod.html', 'nl/hg-reisen-contact.html', 'nl/hg-reisen-cruise.html',
    'nl/hg-reisen-meer.html', 'nl/hg-reisen-vakanties.html', 'nl/hg-reisen-verblijf.html',
    'nl/skr-reisen.html', 'nl/tui-blue.html', 'nl/tui-oesterreich.html', 'nl/ab-in-den-urlaub.html',
    'daniel-richter.html', 'nl/daniel-richter.html', 'sc-mediahouse.html', 'nl/sc-mediahouse.html',
    'widerrufsbelehrung.html',
    'ar/kosoof-shamsi-2027-luxor.html',
}

def lang_of(f):
    m = re.match(r'([a-z]{2}(?:-[a-z]{2})?)/', f)
    return m.group(1) if m else 'de'

def url_of(f):
    return BASE + (f[:-10] if f.endswith('index.html') else f)

def lastmod(f):
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%cI', '--', f],
                             capture_output=True, text=True, timeout=20).stdout.strip()
        if out:
            return out[:10]
    except Exception:
        pass
    return datetime.date.fromtimestamp(os.path.getmtime(f)).isoformat()

def main():
    per = {}
    for f in glob.glob('**/*.html', recursive=True):
        if f.startswith(('node_modules', '.git')):
            continue
        rel = f[:-10] if f.endswith('index.html') else f
        if rel in AUSSCHLUSS:
            continue
        h = open(f, encoding='utf-8', errors='replace').read()
        if 'noindex' in h or 'http-equiv="refresh"' in h:
            continue
        m = re.search(r'<link rel="canonical" href="([^"]+)"', h)
        if not m or m.group(1) != url_of(f):
            continue
        per.setdefault(lang_of(f), []).append((url_of(f), lastmod(f)))

    total = 0
    for lang, rows in sorted(per.items()):
        if not rows:
            continue
        rows.sort()
        name = 'sitemap-%s.xml' % lang
        body = ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (u, d) for u, d in rows)
        with open(name, 'w', encoding='utf-8') as fh:
            fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '</urlset>\n')
        total += len(rows)
        print('  %-16s %4d URLs' % (name, len(rows)))

    today = datetime.date.today().isoformat()
    parts = ''.join('<sitemap><loc>%s%s</loc><lastmod>%s</lastmod></sitemap>\n' % (BASE, n, today)
                    for n in sorted('sitemap-%s.xml' % l for l in per))
    with open('sitemap.xml', 'w', encoding='utf-8') as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + parts + '</sitemapindex>\n')
    print('sitemap.xml: Index mit %d Sitemaps, %d URLs gesamt' % (len(per), total))

if __name__ == '__main__':
    main()
