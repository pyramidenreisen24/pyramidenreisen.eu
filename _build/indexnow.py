#!/usr/bin/env python3
"""Meldet geaenderte Seiten an IndexNow (Bing, Yandex, Seznam und andere).

Aufruf aus dem Repo-Wurzelverzeichnis:
    python3 _build/indexnow.py --since HEAD~1          # alle Seiten, die der letzte Commit geaendert hat
    python3 _build/indexnow.py --urls /a.html /b.html  # einzelne Pfade
    python3 _build/indexnow.py --since HEAD~1 --dry-run

Der Schluessel liegt als Datei <key>.txt im Wurzelverzeichnis; IndexNow prueft ihn
ueber keyLocation. Ohne diese Datei im Netz wird nichts angenommen.
"""
import argparse, glob, json, os, re, subprocess, sys, urllib.request

HOST = 'pyramidenreisen.eu'
BASE = 'https://' + HOST + '/'
ENDPOINT = 'https://api.indexnow.org/indexnow'


def schluessel():
    """Schluessel aus _build/indexnow.key; ohne diese Datei der einzige <key>.txt im Wurzelverzeichnis."""
    if os.path.exists('_build/indexnow.key'):
        k = open('_build/indexnow.key').read().strip()
        if not re.fullmatch(r'[0-9a-f]{8,128}', k):
            sys.exit('_build/indexnow.key enthaelt keinen gueltigen Schluessel.')
        if not os.path.exists(k + '.txt'):
            sys.exit('Zur Schluesseldatei %s.txt im Wurzelverzeichnis fehlt die Datei.' % k)
        return k
    treffer = [os.path.basename(p)[:-4] for p in glob.glob('*.txt')
               if re.fullmatch(r'[0-9a-f]{8,128}', os.path.basename(p)[:-4])]
    if len(treffer) != 1:
        sys.exit('Bitte _build/indexnow.key anlegen; gefunden: %s' % (', '.join(treffer) or 'nichts'))
    return treffer[0]


def geaenderte_seiten(ref):
    r = subprocess.run(['git', 'diff', '--name-only', '--diff-filter=AM', ref, '--', '*.html'],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit('git diff fehlgeschlagen: ' + r.stderr.strip())
    return [p for p in r.stdout.split() if p.endswith('.html')]


def url(pfad):
    pfad = pfad.lstrip('./')
    if pfad in ('index.html',):
        return BASE
    if pfad.endswith('/index.html'):
        return BASE + pfad[:-len('index.html')]
    return BASE + pfad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--since', help='Git-Ref, gegen die die geaenderten HTML-Dateien ermittelt werden')
    ap.add_argument('--urls', nargs='*', default=[], help='einzelne Pfade, relativ zum Repo')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    pfade = list(a.urls)
    if a.since:
        pfade += geaenderte_seiten(a.since)
    pfade = sorted(set(p for p in pfade if p.endswith('.html') or p == ''))
    if not pfade:
        print('Nichts zu melden.')
        return 0
    key = schluessel()
    urls = [url(p) for p in pfade]
    print('%d Seiten, Schluessel %s' % (len(urls), key))
    for u in urls:
        print('  ', u)
    koerper = {'host': HOST, 'key': key, 'keyLocation': BASE + key + '.txt', 'urlList': urls}
    if a.dry_run:
        print('Dry-Run: nichts gesendet.')
        return 0
    daten = json.dumps(koerper).encode()
    req = urllib.request.Request(ENDPOINT, data=daten,
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as antwort:
            print('IndexNow: HTTP %d' % antwort.status)
    except urllib.error.HTTPError as e:
        print('IndexNow: HTTP %d %s' % (e.code, e.read().decode('utf-8', 'replace')[:300]))
        return 1
    except Exception as e:
        print('IndexNow nicht erreichbar: %s' % e)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
