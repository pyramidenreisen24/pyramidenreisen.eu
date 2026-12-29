#!/usr/bin/env python3
"""Rechtsseiten in jede Sprach-Sitemap, in der die Datei existiert.

Dazu die sechs Ausreisser der kurzen Stornozeile an die Mehrheitsform angleichen.
"""
import os
import re
import sys

RECHT = {
    'sitemap-de.xml': ['agb.html', 'datenschutz.html', 'stornierung.html'],
    'sitemap-en.xml': ['en/cancellation.html', 'en/privacy.html', 'en/terms.html'],
    'sitemap-fr.xml': ['fr/annulation.html', 'fr/conditions.html', 'fr/confidentialite.html'],
    'sitemap-hu.xml': ['hu/adatvedelem.html', 'hu/lemondas.html'],
    'sitemap-nl.xml': ['nl/annulering.html', 'nl/privacy.html'],
    'sitemap-pl.xml': ['pl/anulowanie-i-zwrot.html', 'pl/regulamin.html'],
    'sitemap-ro.xml': ['ro/anulare-si-rambursare.html', 'ro/confidentialitate.html', 'ro/termeni-si-conditii.html'],
    'sitemap-sv.xml': ['sv/avbokning.html', 'sv/villkor.html'],
}
AUSREISSER = [
    ('Kostenlose Stornierung mehr als 48 Stunden vor dem Ausflug.', 'Kostenlose Stornierung bis 48 Stunden vorher'),
    ('Free cancellation more than 48 hours before the trip.', 'Free cancellation up to 48 hours before'),
    ('Anulare gratuită cu mai mult de 48 de ore înainte de excursie.', 'Anulare gratuită până la 48 de ore înainte'),
    ("Annulation gratuite plus de 48 heures avant l'excursion.", 'Annulation gratuite jusqu\u2019à 48 heures avant'),
]
HEUTE = '2026-12-28'


def main():
    apply = '--apply' in sys.argv
    # 1 Sitemaps
    for sm, seiten in RECHT.items():
        s = open(sm, encoding='utf-8').read()
        vorhanden = set(re.findall(r'<loc>https://pyramidenreisen\.eu/([^<]+)</loc>', s))
        fehlend = [p for p in seiten if p not in vorhanden]
        for p in fehlend:
            eintrag = '<url><loc>https://pyramidenreisen.eu/%s</loc><lastmod>%s</lastmod></url>\n' % (p, HEUTE)
            # alphabetisch einfuegen
            stellen = [m.start() for m in re.finditer(r'<url><loc>https://pyramidenreisen\.eu/([^<]+)</loc>', s)]
            ziel = None
            for i in stellen:
                m = re.match(r'<url><loc>https://pyramidenreisen\.eu/([^<]+)</loc>', s[i:])
                if m and m.group(1) > p:
                    ziel = i
                    break
            if ziel is None:
                s = s.replace('</urlset>', eintrag + '</urlset>')
            else:
                s = s[:ziel] + eintrag + s[ziel:]
        print('%-18s ergaenzt: %s' % (sm, ', '.join(fehlend) or '—'))
        if apply:
            open(sm, 'w', encoding='utf-8').write(s)
    # 2 Ausreisser
    n = 0
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f).lstrip('./')
            sp = p.split('/')[0] if '/' in p else 'de'
            if sp not in ('de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv'):
                continue
            s = open(p, encoding='utf-8').read()
            neu = s
            for alt, ersatz in AUSREISSER:
                if alt in neu:
                    n += neu.count(alt)
                    neu = neu.replace(alt, ersatz)
            if neu != s and apply:
                open(p, 'w', encoding='utf-8').write(neu)
    print('Storno-Ausreisser angeglichen:', n)
    print('GESCHRIEBEN' if apply else 'TROCKENLAUF')


if __name__ == '__main__':
    main()
