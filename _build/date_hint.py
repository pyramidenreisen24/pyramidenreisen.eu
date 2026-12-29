#!/usr/bin/env python3
"""Einheitliche Datumsmaske unter dem Datumsfeld im Buchungsformular.

Setzt direkt hinter <input type="date" name="datum" required> einen Hinweis
<span class="date-hint">…</span> in der Reihenfolge, die der Browser im Land
der Seite anzeigt, und entfernt die alte Regel, die diesen Hinweis im
Buchungsformular ausgeblendet hat.

Aufruf:
  python3 _build/date_hint.py            # nur zaehlen (dry run)
  python3 _build/date_hint.py --apply    # schreiben
  python3 _build/date_hint.py --root /tmp/probe --apply   # auf einer Kopie
"""
import glob
import os
import re
import sys

MASKE = {
    'de': 'tt.mm.jjjj',
    'en': 'dd/mm/yyyy',
    'fr': 'jj/mm/aaaa',
    'hu': 'éééé. hh. nn.',
    'nl': 'dd-mm-jjjj',
    'pl': 'dd.mm.rrrr',
    'ro': 'zz.ll.aaaa',
    'sv': 'åååå-mm-dd',
}

# Buchungsformular: Feld bekommt den Hinweis direkt dahinter.
FELD = re.compile(r'(<input type="date" name="datum"[^>]*>)(\s*<span class="date-hint">[^<]*</span>)?')
# Eigene Datumsfelder ausserhalb des Formulars (Tagesplaner, Reiseplaner):
# vorhandenen Hinweis nur auf die Maske der Seite ziehen.
PLANER = re.compile(r'(<input type="date"[^>]*name="date"[^>]*>\s*<span class="date-hint">)[^<]*(</span>)')
# Alte Regel, die Hinweise im Buchungsformular ausblendet (auch die Tippfehler-Variante).
HIDE = re.compile(r'^[ \t]*\.booking-request ?\.date-hint\{display:none\}[ \t]*\n', re.M)
SKIP_DIRS = ('_internal', 'node_modules', '.git')


def sprache(pfad):
    kopf = os.path.basename(pfad)
    for p in ('en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv'):
        if kopf == p or pfad.replace('\\', '/').split('/')[0] == p:
            return p
    return 'de'


def seiten(root):
    for pfad in glob.glob(os.path.join(root, '**', '*.html'), recursive=True):
        rel = os.path.relpath(pfad, root).replace('\\', '/')
        if any(t in rel.split('/') for t in SKIP_DIRS):
            continue
        yield pfad, rel


def main():
    apply = '--apply' in sys.argv
    root = '.'
    if '--root' in sys.argv:
        root = sys.argv[sys.argv.index('--root') + 1]

    geaendert = 0
    felder = 0
    neue_maske = 0
    alte_maske = 0
    hide_weg = 0
    pro_sprache = {}

    for pfad, rel in seiten(root):
        lang = sprache(rel)
        maske = MASKE[lang]
        with open(pfad, encoding='utf-8') as fh:
            s = fh.read()
        if ('name="datum"' not in s and 'name="date"' not in s
                and HIDE.search(s) is None):
            continue
        neu = s
        n_feld = 0

        def setze(m):
            nonlocal n_feld
            n_feld += 1
            return m.group(1) + '<span class="date-hint">' + maske + '</span>'

        neu = FELD.sub(setze, neu)

        def planer(m):
            nonlocal n_feld
            n_feld += 1
            return m.group(1) + maske + m.group(2)

        neu = PLANER.sub(planer, neu)
        neu, n_hide = HIDE.subn('', neu)

        if n_feld or n_hide:
            felder += n_feld
            hide_weg += n_hide
            pro_sprache[lang] = pro_sprache.get(lang, 0) + n_feld
            if neu != s:
                geaendert += 1
                if apply:
                    with open(pfad, 'w', encoding='utf-8') as fh:
                        fh.write(neu)

    print(('GESCHRIEBEN' if apply else 'DRY RUN') + ' in ' + root)
    print('  Seiten geaendert:      ', geaendert)
    print('  Datumsfelder mit Maske:', felder)
    print('  alte Hide-Regeln weg:  ', hide_weg)
    for k in sorted(pro_sprache):
        print('    %-3s %4d Felder  %s' % (k, pro_sprache[k], MASKE[k]))


if __name__ == '__main__':
    main()
