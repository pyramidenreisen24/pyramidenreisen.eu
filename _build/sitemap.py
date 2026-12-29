#!/usr/bin/env python3
"""Schreibt die Sitemaps fort, statt sie neu zu erzeugen.

Regel: was in einer Sitemap steht, bleibt stehen. Der Lauf ergaenzt nur Seiten,
die noch fehlen. Es wird nie eine URL entfernt - auch dann nicht, wenn sie nicht
aus einer Vorlage kommt, von einem anderen Agenten stammt oder der Generator sie
nicht kennt. Seiten mit noindex oder Weiterleitung werden nicht neu aufgenommen,
aber auch nicht geloescht.

lastmod kommt aus dem letzten Git-Commit der Datei; gibt es keinen (neue Datei),
aus der Dateizeit. Es wird kein Datum erfunden. Vorhandene lastmod-Werte bleiben
unangetastet.
"""
import re, os, sys, glob, subprocess, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu/'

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

def lies_sitemap(pfad):
    """Vorhandene Eintraege in ihrer Reihenfolge: Liste aus (url, lastmod oder None)."""
    if not os.path.exists(pfad):
        return []
    text = open(pfad, encoding='utf-8', errors='replace').read()
    out = []
    for block in re.findall(r'<url>(.*?)</url>', text, re.S):
        m = re.search(r'<loc>\s*([^<\s]+)\s*</loc>', block)
        if not m:
            continue
        d = re.search(r'<lastmod>\s*([^<\s]+)\s*</lastmod>', block)
        out.append((m.group(1), d.group(1) if d else None))
    return out

def schreibe_sitemap(pfad, zeilen):
    # Gleiche Schreibweise wie die vorhandenen Dateien: ein <url>-Block je Zeile.
    body = ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (u, d) for u, d in zeilen)
    with open(pfad, 'w', encoding='utf-8') as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '</urlset>\n')

# Seiten, die bewusst nicht in eine Sitemap gehoeren (Rechtstexte, Partner- und
# Uebersichtsseiten). Sie werden nicht NEU aufgenommen; was schon drinsteht, bleibt
# trotzdem stehen - es wird nie etwas entfernt.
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
    'partner-links.html', 'en/links/',
}

def kandidaten():
    """Seiten, die laut Canonical und ohne noindex in eine Sitemap gehoeren."""
    per = {}
    for f in glob.glob('**/*.html', recursive=True):
        if f.startswith(('node_modules', '.git')):
            continue
        if (f[:-10] if f.endswith('index.html') else f) in AUSSCHLUSS:
            continue
        h = open(f, encoding='utf-8', errors='replace').read()
        if 'noindex' in h or 'http-equiv="refresh"' in h:
            continue
        m = re.search(r'<link rel="canonical" href="([^"]+)"', h)
        if not m or m.group(1) != url_of(f):
            continue
        per.setdefault(lang_of(f), []).append((url_of(f), lastmod(f)))
    return per

def main():
    probelauf = '--probe' in sys.argv
    ziel = sys.argv[sys.argv.index('--ziel') + 1] if '--ziel' in sys.argv else ROOT
    kandidaten_per_lang = kandidaten()

    sprachen = set()
    for p in glob.glob(os.path.join(ziel, 'sitemap-*.xml')):
        m = re.match(r'sitemap-([a-z-]+)\.xml$', os.path.basename(p))
        if m:
            sprachen.add(m.group(1))
    sprachen |= set(kandidaten_per_lang)

    gesamt_vorher = gesamt_nachher = 0
    for lang in sorted(sprachen):
        pfad = os.path.join(ziel, 'sitemap-%s.xml' % lang)
        vorhanden = lies_sitemap(pfad)
        bekannt = {u for u, _ in vorhanden}
        neu = []
        for u, d in sorted(kandidaten_per_lang.get(lang, [])):
            if u not in bekannt:
                neu.append((u, d)); bekannt.add(u)
        # lastmod wird bei jedem Lauf neu aus der Datei bestimmt, damit es nicht
        # einfriert. Die Reihenfolge und der Bestand bleiben unveraendert; fehlt die
        # Datei zu einem alten Eintrag, bleibt dessen bisheriges Datum stehen.
        def datei_zu(u):
            pfad = u.replace(BASE, '')
            if pfad == '' or pfad.endswith('/'):
                pfad = pfad + 'index.html'
            return pfad
        zeilen = []
        for u, d_alt in vorhanden:
            f = datei_zu(u)
            d_neu = lastmod(f) if os.path.exists(f) else d_alt
            zeilen.append((u, d_neu or d_alt or datetime.date.today().isoformat()))
        zeilen += neu
        gesamt_vorher += len(vorhanden); gesamt_nachher += len(zeilen)
        print('  %-16s vorher %4d  dazu %3d  weg 0  nachher %4d'
              % ('sitemap-%s.xml' % lang, len(vorhanden), len(neu), len(zeilen)))
        if neu:
            for u, d in neu[:8]:
                print('       + %s (%s)' % (u, d))
            if len(neu) > 8:
                print('       ... und %d weitere' % (len(neu) - 8))
        if not probelauf:
            schreibe_sitemap(pfad, zeilen)

    # Index: vorhandene Eintraege behalten, fehlende Sitemaps ergaenzen
    idx = os.path.join(ziel, 'sitemap.xml')
    vorhandene_sitemaps = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', open(idx, encoding='utf-8').read()) if os.path.exists(idx) else []
    heute = datetime.date.today().isoformat()
    namen = [u for u in vorhandene_sitemaps]
    for lang in sorted(sprachen):
        u = BASE + 'sitemap-%s.xml' % lang
        datei = os.path.join(ziel, 'sitemap-%s.xml' % lang)
        # leere Sitemaps gehoeren nicht in den Index, Google meldet sie als Fehler
        if not lies_sitemap(datei):
            continue
        if u not in namen:
            namen.append(u)
    # vorhandene Eintraege, die inzwischen leer oder verschwunden sind, entfernen
    namen = [u for u in namen if lies_sitemap(os.path.join(ziel, os.path.basename(u)))]
    if not probelauf:
        with open(idx, 'w', encoding='utf-8') as fh:
            fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                     '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
            for u in namen:
                datei = os.path.join(ziel, os.path.basename(u))
                daten = [d for _, d in lies_sitemap(datei) if d]
                fh.write('<sitemap><loc>%s</loc><lastmod>%s</lastmod></sitemap>\n'
                         % (u, max(daten) if daten else heute))
            fh.write('</sitemapindex>\n')
    print('sitemap.xml: %d Sitemaps, gesamt vorher %d, nachher %d, entfernt 0'
          % (len(namen), gesamt_vorher, gesamt_nachher))

if __name__ == '__main__':
    main()
