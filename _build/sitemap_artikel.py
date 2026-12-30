#!/usr/bin/env python3
"""Haelt die Artikel-Seiten in den Sitemaps vollstaendig.

Aufruf aus dem Repo-Wurzelverzeichnis:
    python3 _build/sitemap_artikel.py --check     # zeigt Luecken, Exit 1 wenn welche da sind
    python3 _build/sitemap_artikel.py --fix       # traegt fehlende Artikel ein, entfernt nichts

Regeln: es wird nur ergaenzt, nie geloescht; jede Datei bleibt gueltiges XML;
Dubletten werden vorher geprueft und nicht erzeugt.
"""
import argparse, os, re, subprocess, sys

BASE = 'https://pyramidenreisen.eu/'
# Sprache -> Ordner mit den Uebersetzungen der Ratgeber-Artikel
DIRS = {
    'de': 'ratgeber',
    'en': 'en/guides',
    'ro': 'ro/ghiduri',
    'fr': 'fr/guides',
    'hu': 'hu/utmutatok',
    'sv': 'sv/guider',
    'nl': 'nl/gidsen',
    'pl': 'pl/poradniki',
}


ARTIKEL_MARKER = ('"@type": "Article"', '"@type":"Article"',
                  '"@type": "BlogPosting"', '"@type":"BlogPosting"')


def ist_artikel(pfad, url):
    """Erkennt Artikel an ihrem Article-Markup; Tourseiten tragen TouristTrip.
    Nicht gezaehlt werden Seiten mit noindex oder mit canonical auf eine andere Seite:
    die sollen bewusst nicht in die Sitemap."""
    try:
        with open(pfad, encoding='utf-8') as fh:
            kopf = fh.read(200000)
    except Exception:
        return False
    if 'noindex' in kopf:
        return False
    m = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', kopf)
    if m and m.group(1).rstrip('/') != url.rstrip('/'):
        return False
    return any(x in kopf for x in ARTIKEL_MARKER)


def artikel_urls(d):
    """Artikel-URLs einer Sprache: Index mit Schraegstrich, Artikel im Guide-Ordner,
    dazu lose Artikeldateien direkt in der Sprachwurzel (z.B. nl/ramadan-in-egypte-2027.html)."""
    if not os.path.isdir(d):
        return []
    out = []
    if os.path.exists(os.path.join(d, 'index.html')):
        out.append(BASE + d + '/')
    for f in sorted(os.listdir(d)):
        if f.endswith('.html') and f != 'index.html':
            out.append(BASE + d + '/' + f)
    # lose Artikel in der Sprachwurzel
    wurzel = '' if d == 'ratgeber' else d.split('/')[0]
    if os.path.isdir(wurzel or '.'):
        for f in sorted(os.listdir(wurzel or '.')):
            if not f.endswith('.html') or f == 'index.html':
                continue
            pfad = os.path.join(wurzel, f) if wurzel else f
            url = BASE + (f if not wurzel else wurzel + '/' + f)
            if url not in out and ist_artikel(pfad, url):
                out.append(url)
    return out


def letzte_aenderung(pfad):
    try:
        r = subprocess.run(['git', 'log', '-1', '--format=%ad', '--date=short', '--', pfad],
                           capture_output=True, text=True, timeout=20)
        d = r.stdout.strip()
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}', d):
            return d
    except Exception:
        pass
    return '2026-12-30'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fix', action='store_true', help='fehlende Artikel eintragen')
    ap.add_argument('--check', action='store_true', help='nur pruefen')
    a = ap.parse_args()
    if not (a.fix or a.check):
        ap.error('--check oder --fix angeben')

    luecken = 0
    for lang, d in DIRS.items():
        sm_path = 'sitemap-%s.xml' % lang
        if not os.path.exists(sm_path):
            print('%-3s KEINE SITEMAP %s' % (lang, sm_path))
            luecken += 1
            continue
        roh = open(sm_path, encoding='utf-8').read()
        vorhanden = set(re.findall(r'<loc>(.*?)</loc>', roh))
        vorher = len(vorhanden)
        fehlt = [u for u in artikel_urls(d) if u not in vorhanden]
        print('%-3s Artikel-URLs %3d | Sitemap %4d | fehlt %3d' % (lang, len(artikel_urls(d)), vorher, len(fehlt)))
        for u in fehlt:
            print('     fehlt:', u)
        if fehlt:
            luecken += len(fehlt)
            if a.fix:
                neu = []
                for u in fehlt:
                    rel = u[len(BASE):]
                    pfad = rel[:-1] + 'index.html' if rel.endswith('/') else rel
                    neu.append('<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, letzte_aenderung(pfad)))
                if '</urlset>' not in roh:
                    print('     FEHLER: </urlset> fehlt in', sm_path)
                    continue
                roh2 = roh.replace('</urlset>', '\n'.join(neu) + '\n</urlset>', 1)
                open(sm_path, 'w', encoding='utf-8').write(roh2)
                nachher = len(set(re.findall(r'<loc>(.*?)</loc>', roh2)))
                print('     eingetragen: %d | Sitemap vorher %d, nachher %d' % (len(neu), vorher, nachher))
    if a.check and luecken:
        print('\n%d fehlende Artikel-URLs.' % luecken)
        sys.exit(1)
    if a.check:
        print('\nAlle Artikel stehen in ihrer Sitemap.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
