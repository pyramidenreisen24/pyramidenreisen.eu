#!/usr/bin/env python3
"""Preis in der Anfrage-Leiste = Preis im Formular.

Die Leiste hatte den ersten "ab X €"-Text der Seite uebernommen, und das war
oft ein Querverweis auf eine andere Tour. Jetzt gilt der Wert aus dem
Formular (data-preis), formatiert und benannt mit der Schreibweise, die auf
derselben Seite schon steht. Nichts wird erfunden.
"""
import os
import re
import sys

EINHEIT = {
    'de': {'person': 'pro Person', 'boot': 'pro Boot', 'gruppe': 'pro Gruppe'},
    'en': {'person': 'per person', 'boot': 'per boat', 'gruppe': 'per group'},
    'fr': {'person': 'par personne', 'boot': 'par bateau', 'gruppe': 'par groupe'},
    'nl': {'person': 'per persoon', 'boot': 'per boot', 'gruppe': 'per groep'},
    'pl': {'person': 'za osobę', 'boot': 'za łódź', 'gruppe': 'za grupę'},
    'ro': {'person': 'de persoană', 'boot': 'pe barcă', 'gruppe': 'pe grup'},
    'sv': {'person': 'per person', 'boot': 'per båt', 'gruppe': 'per grupp'},
    'hu': {'person': 'személyenként', 'boot': 'hajónként', 'gruppe': 'csoportonként'},
}
PRAEFIX = {'de': 'ab', 'en': 'from', 'fr': 'à partir de', 'nl': 'vanaf',
           'pl': 'od', 'ro': 'de la', 'sv': 'från', 'hu': ''}


def zahl(wert):
    return float(wert.replace('.', '').replace(',', '.').replace('\u00a0', ''))


def main():
    apply = '--apply' in sys.argv
    n = 0
    beispiele = []
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('_build', '_internal', '.git', 'node_modules')]
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f).lstrip('./')
            sp = p.split('/')[0] if '/' in p else 'de'
            if sp not in EINHEIT:
                sp = 'de'
            s = open(p, encoding='utf-8').read()
            if 'class="tr-bar"' not in s:
                continue
            fm = re.search(r'data-preis="([0-9.,]+)"', s)
            em = re.search(r'data-einheit="([a-zäöü]+)"', s)
            lm = re.search(r'(<span class="tr-bar-p">)([^<]*)(</span>)', s)
            if not (fm and lm):
                continue
            soll = zahl(fm.group(1))
            einheit = em.group(1) if em else 'person'
            # Schreibweise der Seite uebernehmen, wenn sie denselben Wert nennt
            text = None
            for m in re.finditer(r'(\d[\d.,\u00a0]*)\s*€\s*([^<,.;]{0,28})', s):
                try:
                    if abs(zahl(m.group(1)) - soll) > 0.01:
                        continue
                except ValueError:
                    continue
                einheit_text = re.sub(r'\s+', ' ', m.group(2)).strip()
                einheit_text = ' '.join(einheit_text.split()[:2])
                if not einheit_text or not re.match(r'(pro|per|par|p\.\s*P\.|za|pe|je|de la|vanaf)\s', einheit_text, re.I):
                    continue
                text = '%s %s € %s' % (PRAEFIX[sp], m.group(1), einheit_text) if PRAEFIX[sp] else '%s € %s' % (m.group(1), einheit_text)
                break
            if not text:
                text = '%s %s € %s' % (PRAEFIX[sp], fm.group(1), EINHEIT[sp].get(einheit, EINHEIT[sp]['person']))
            text = re.sub(r'\s+', ' ', text).strip()
            text = text[:1].upper() + text[1:]
            if text == lm.group(2):
                continue
            neu = s[:lm.start(2)] + text + s[lm.end(2):]
            if len(beispiele) < 8:
                beispiele.append((p, lm.group(2), text))
            n += 1
            if apply:
                open(p, 'w', encoding='utf-8').write(neu)
    for b in beispiele:
        print('  %-46s %-26s -> %s' % (b[0][:46], b[1][:26], b[2][:34]))
    print('Seiten:', n, '|', 'GESCHRIEBEN' if apply else 'TROCKENLAUF')


if __name__ == '__main__':
    main()
