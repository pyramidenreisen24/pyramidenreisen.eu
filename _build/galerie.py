#!/usr/bin/env python3
"""Bildergalerie auf den Tourseiten, die noch keine hat.

Es werden nur Bilder verwendet, die auf der Seite schon stehen (Hero und
Textbilder). Keine neuen Fotos, keine fremden Quellen. Ausgeschlossen sind
Logo, Fusszeile, Symbole und die Querverweiskacheln anderer Touren
(xsell-Bloecke), damit keine fremde Tour in der Galerie landet.

Aufruf aus dem Repo-Wurzelverzeichnis:
    python3 _build/galerie.py            # Trockenlauf
    python3 _build/galerie.py --apply
"""
import os
import re
import sys
import glob
import html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
APPLY = '--apply' in sys.argv

MARK_AN = '<!-- galerie:v1 -->'
MARK_AUS = '<!-- /galerie -->'

KOPF = {
    'de': 'Bilder von dieser Tour', 'en': 'Pictures of this tour', 'ro': 'Imagini din această excursie',
    'fr': 'Photos de cette excursion', 'nl': 'Foto’s van deze excursie', 'pl': 'Zdjęcia z tej wycieczki',
    'sv': 'Bilder från den här utflykten', 'hu': 'Képek erről a túráról',
}


def lang_von(s):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', s)
    return m.group(1).lower()[:2] if m else 'de'


def bilder(s):
    """Bildquellen und Alt-Texte, ohne Kopf, Fuss, xsell und Symbole."""
    t = re.sub(r'<!-- xsell:start -->.*?<!-- xsell:end -->', ' ', s, flags=re.S)
    t = re.sub(r'<header.*?</header>', ' ', t, flags=re.S)
    t = re.sub(r'<footer.*?</footer>', ' ', t, flags=re.S)
    t = re.sub(r'<div class="tr-brandbar".*?</div>', ' ', t, flags=re.S)
    out, seen = [], set()
    for m in re.finditer(r'<img\b[^>]*>', t):
        tag = m.group(0)
        src = re.search(r'\bsrc="([^"]+)"', tag)
        alt = re.search(r'\balt="([^"]*)"', tag)
        if not src:
            continue
        u = src.group(1)
        if not u.startswith('/images/') or 'logo' in u.lower() or 'favicon' in u.lower():
            continue
        if u in seen:
            continue
        seen.add(u)
        a = H.unescape(alt.group(1)).strip() if alt else ''
        out.append((u, a))
    return out


def block(bau, lang):
    teile = [MARK_AN, '<div class="card">', '<h2>%s</h2>' % KOPF.get(lang, KOPF['de']), '<div class="gallery">']
    for u, a in bau:
        teile.append('<figure><img src="%s" alt="%s" loading="lazy" decoding="async" width="480" height="360">'
                     '<figcaption>%s</figcaption></figure>' % (u, a or 'Foto dieser Tour', a or ''))
    teile += ['</div>', '</div>', MARK_AUS]
    return '\n'.join(teile)


def main():
    gesetzt = 0
    wenig = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('hotels/') or f.startswith('en/hotels/'):
            continue
        s = open(f, encoding='utf-8', errors='replace').read()
        if 'buchung.js' not in s or MARK_AN in s:
            continue
        if re.search(r'<div class="gallery">', s) or 'class="gallery"' in s:
            continue
        bau = [b for b in bilder(s) if b[0]]
        # nur Bilder mit brauchbarem Alt-Text, mindestens drei Stueck
        bau = [b for b in bau if len(b[1]) >= 12][:6]
        if len(bau) < 3:
            wenig += 1
            continue
        neu = s
        # Galerie vor die FAQ-Karte, sonst vor die letzte Karte
        ziel = None
        for muster in ('<div class="card faq', '<h2>Häufige Fragen', '<h2>Häufig gestellte Fragen'):
            i = neu.find(muster)
            if i > 0:
                ziel = neu.rfind('<div', 0, i) if muster.startswith('<h2') else i
                break
        if ziel is None:
            i = neu.rfind('<div class="card')
            ziel = i if i > 0 else None
        if ziel is None:
            continue
        neu = neu[:ziel] + block(bau, lang_von(neu)) + '\n' + neu[ziel:]
        if neu != s:
            gesetzt += 1
            if APPLY:
                open(f, 'w', encoding='utf-8').write(neu)
    print(('GESCHRIEBEN' if APPLY else 'TROCKENLAUF'), '| Galerie neu:', gesetzt,
          '| Seiten mit weniger als drei Bildern (uebersprungen):', wenig)


if __name__ == '__main__':
    main()
