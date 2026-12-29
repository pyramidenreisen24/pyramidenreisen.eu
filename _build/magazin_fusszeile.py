#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
"Magazin" in die Fusszeile aller Seiten aufnehmen.

Die Fusszeile jeder Sprachversion bekommt genau einen zusaetzlichen Link auf
die Artikeluebersicht dieser Sprache - vor den Rechtslinks, ohne Zusatztext,
ohne neue Zeile (gemessen: die Hoehe der Fusszeile aendert sich nicht).

Die Navigation bleibt unangetastet: mit elf Punkten bricht sie unterhalb von
etwa 1150 px in eine zweite Zeile um (gemessen 50 -> 86 px), die Fusszeile
nicht.

Aufruf im Repo-Wurzelverzeichnis:
    python3 _build/magazin_fusszeile.py            # schreiben
    python3 _build/magazin_fusszeile.py --check    # nur zaehlen
"""
import glob
import os
import re
import sys

ZIEL = {
    'de': ('/ratgeber/', 'Magazin'),
    'en': ('/en/guides/', 'Magazine'),
    'fr': ('/fr/guides/', 'Magazine'),
    'hu': ('/hu/utmutatok/', 'Magazin'),
    'nl': ('/nl/gidsen/', 'Magazine'),
    'pl': ('/pl/poradniki/', 'Magazyn'),
    'ro': ('/ro/ghiduri/', 'Magazin'),
    'sv': ('/sv/guider/', 'Magasin'),
}
SKIP_DIRS = ('ar/', '_build/', '.git/')


def lang_of(html):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', html)
    return m.group(1).lower()[:2] if m else None


def insert_link(html, href, label):
    """Fuegt den Link in die tr-flinks-Zeile ein. Gibt (neu, status) zurueck."""
    m = re.search(r'<p class="tr-flinks">(.*?)</p>', html, re.S)
    if not m:
        # Seiten mit alter Fusszeile: vor die Social-Icons
        sm = re.search(r'<span class="tr-footer-social">', html)
        if not sm:
            return html, 'keine-fusszeile'
        if 'href="%s"' % href in html[sm.start() - 400:sm.start()]:
            return html, 'schon-da'
        new = html[:sm.start()] + '<a href="%s">%s</a> ' % (href, label) + html[sm.start():]
        return new, 'eingefuegt-alt'

    block = m.group(1)
    if 'href="%s"' % href in block:
        # Etikett vereinheitlichen: manche Seiten tragen den Link schon,
        # aber als "Ratgeber" statt "Magazin".
        pat = r'<a href="%s">[^<]*</a>' % re.escape(href)
        mm = re.search(pat, block)
        if mm and mm.group(0) != '<a href="%s">%s</a>' % (href, label):
            new_block = re.sub(pat, '<a href="%s">%s</a>' % (href, label), block, count=1)
            return html[:m.start(1)] + new_block + html[m.end(1):], 'etikett'
        return html, 'schon-da'

    inner_start = m.start(1)
    br = block.rfind('<br>')
    if br >= 0:
        pos = inner_start + br + len('<br>')
    else:
        pos = inner_start
    new = html[:pos] + '<a href="%s">%s</a> ' % (href, label) + html[pos:]
    return new, 'eingefuegt'


def strip_copyright(html):
    """Die Copyright-Zeile, die der Inhaber am 27.12. entfernt haben wollte."""
    alt = '<p>© 2026 Pyramiden Reisen EU&nbsp;· Sheraton Street, Hurghada&nbsp;· Tourismuslizenz Nr.&nbsp;2466</p>'
    neu = '<p>Sheraton Street, Hurghada&nbsp;· Tourismuslizenz Nr.&nbsp;2466</p>'
    if alt in html:
        return html.replace(alt, neu, 1), True
    return html, False


def main():
    check = '--check' in sys.argv
    stats = {}
    changed = []
    for path in glob.glob('**/*.html', recursive=True):
        p = path.replace(os.sep, '/')
        if p.startswith(SKIP_DIRS):
            continue
        html = open(path, encoding='utf-8').read()
        if 'class="tr-footer"' not in html:
            continue
        lang = lang_of(html)
        if lang not in ZIEL:
            stats['sprache-uebersprungen:%s' % lang] = stats.get('sprache-uebersprungen:%s' % lang, 0) + 1
            continue
        href, label = ZIEL[lang]
        html, copyright_weg = strip_copyright(html)
        if copyright_weg:
            stats['copyright-entfernt'] = stats.get('copyright-entfernt', 0) + 1
        new, status = insert_link(html, href, label)
        stats[lang + ':' + status] = stats.get(lang + ':' + status, 0) + 1
        if new != html:
            changed.append(path)
            if not check:
                open(path, 'w', encoding='utf-8').write(new)
    for k in sorted(stats):
        print('%-28s %d' % (k, stats[k]))
    print('%s: %d Seiten' % ('WUERDE-AENDERN' if check else 'GEAENDERT', len(changed)))
    if check:
        for p in changed[:5]:
            print('   ', p)


if __name__ == '__main__':
    main()
