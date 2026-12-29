#!/usr/bin/env python3
"""css9: Basis-Layout aus den Seiten in brand.css ziehen.

Nimmt die 37 Regeln, die auf ~1987 Seiten wortgleich im ersten style-Block stehen,
entfernt sie aus den Seiten und legt sie in brand.css ab. ul.clean bleibt in den
Seiten (Entscheidung: die Regel soll nicht neu auf 123 Seiten greifen).
"""
import re, glob, sys, os

NICHT_MIT = {'ul.clean'}          # bleibt in den Seiten
BRAND = 'brand.css'

def norm(s): return re.sub(r'\s+', ' ', s).strip()

def parse(css):
    """Liste von Regeln mit Quellbereich: (media_kette, selektor, decls, start, end)."""
    out = []
    def walk(block, media, base):
        i = 0; n = len(block); buf = ''
        while i < n:
            c = block[i]
            if c == '{':
                sel = norm(buf)
                j = i + 1; t = 1
                while j < n and t:
                    if block[j] == '{': t += 1
                    elif block[j] == '}': t -= 1
                    j += 1
                inner = block[i+1:j-1]
                if sel.startswith('@media') or sel.startswith('@supports'):
                    walk(inner, (media + ' ' + sel).strip(), base + i + 1)
                else:
                    out.append((media, sel, norm(inner), base + i - len(buf), base + j))
                i = j; buf = ''
            elif c == '}':
                i += 1; buf = ''
            else:
                buf += c; i += 1
    css2 = re.sub(r'/\*.*?\*/', lambda m: ' ' * len(m.group(0)), css, flags=re.S)
    walk(css2, '', 0)
    return out

def basis_regeln():
    """Die gemeinsamen Regeln aus einer Referenzseite holen."""
    import collections
    cnt = collections.Counter(); per = {}
    dateien = [f for f in glob.glob('**/*.html', recursive=True)
               if not f.startswith(('_build/', 'images/'))]
    for f in dateien:
        s = open(f, encoding='utf-8').read()
        d = {}
        for m in re.finditer(r'<style[^>]*>(.*?)</style>', s, re.S):
            for med, sel, dec, a, b in parse(m.group(1)):
                d[(med, sel, dec)] = (med, sel, dec)
        for k in d: cnt[k] += 1
        per[f] = d
    kern = [k for k, c in cnt.items() if c >= 1500 and k[1] not in NICHT_MIT]
    return kern, per, dateien

def main():
    kern, per, dateien = basis_regeln()
    print('gemeinsame Regeln (ohne ul.clean):', len(kern))
    schluessel = set(kern)
    text = []
    for med, sel, dec in sorted(kern, key=lambda k: (k[0], k[1])):
        stueck = '%s { %s }' % (sel, dec)
        if med: stueck = '%s { %s }' % (med, stueck)
        text.append(stueck)
    block = '\n'.join(text) + '\n'
    print('Blockgroesse:', len(block), 'Bytes')

    geaendert = 0; entfernt = 0
    for f in dateien:
        s = open(f, encoding='utf-8').read(); orig = s
        def style(m):
            nonlocal entfernt
            css = m.group(1)
            regeln = parse(css)
            weg = [(a, b) for med, sel, dec, a, b in regeln if (med, sel, dec) in schluessel]
            if not weg: return m.group(0)
            teile = []
            letzt = 0
            for a, b in sorted(weg):
                teile.append(css[letzt:a]); letzt = b
            teile.append(css[letzt:])
            neu = ''.join(teile)
            neu = re.sub(r'@media[^{]*\{\s*\}', '', neu)
            neu = re.sub(r'\n{3,}', '\n\n', neu)
            entfernt += len(weg)
            return '<style>' + neu + '</style>'
        s = re.sub(r'<style[^>]*>(.*?)</style>', style, s, flags=re.S)
        if s != orig:
            open(f, 'w', encoding='utf-8').write(s); geaendert += 1
    print('Seiten geaendert:', geaendert, '| Regeln entfernt:', entfernt)

    b = open(BRAND, encoding='utf-8').read()
    if '/* css9: Basis-Layout */' not in b:
        open(BRAND, 'w', encoding='utf-8').write('/* css9: Basis-Layout */\n' + block + b)
        print('brand.css: Basis-Layout vorangestellt')

if __name__ == '__main__':
    main()
