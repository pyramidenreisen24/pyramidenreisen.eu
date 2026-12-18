#!/usr/bin/env python3
"""Bildabgleich fuer pyramidenreisen.eu.

Aufruf im Repo-Wurzelverzeichnis:  python3 _internal/foto-abgleich.py [SCHWELLE]

Sucht Dateien aus dem Abschnitt OFFEN des Registers, die Ausschnitte, Zuschnitte oder
Kopien einer bereits belegten Datei sind. Vergleicht Graustufenbilder mit gleicher Breite
beziehungsweise gleicher Hoehe und schiebt sie uebereinander; ausgegeben wird die beste
Korrelation auf dem ueberlappenden Bereich.

Vorgehen: Treffer ab etwa 0,98 sind in der Regel dasselbe Foto. Zwischen 0,90 und 0,98
am Kontaktabzug nachsehen, darunter ist es meist nur dasselbe Motiv. Jeden Treffer vor
dem Eintragen ins Register mit eigenen Augen pruefen.
"""
import os, re, sys
import numpy as np
from PIL import Image

REG = '_internal/bildquellen-zuordnung.md'
SCHWELLE = float(sys.argv[1]) if len(sys.argv) > 1 else 0.90


def register():
    reg = open(REG, encoding='utf-8').read()
    sec_of = {}
    for sec in re.split(r'^## ', reg, flags=re.M):
        head = sec.split('\n', 1)[0].strip()
        if not head:
            continue
        for f in set(re.findall(r'(images/[^\s|]+\.(?:jpg|webp|png|jpeg))', sec)):
            sec_of.setdefault(f, head)
    proven = {f for f, h in sec_of.items() if not h.startswith('OFFEN')}
    offen = {f for f, h in sec_of.items() if h.startswith('OFFEN')}
    return proven, offen, sec_of


def load(path, target=110):
    im = Image.open(path).convert('L')
    w, h = im.size
    s = target / max(w, h)
    im = im.resize((max(6, int(round(w * s))), max(6, int(round(h * s)))), Image.LANCZOS)
    return np.asarray(im, dtype=np.float32)


def ncc(a, b):
    a = a - a.mean()
    b = b - b.mean()
    if a.std() < 1e-6 or b.std() < 1e-6:
        return -1.0
    return float((a * b).mean() / (a.std() * b.std()))


def resample(a, w=None, h=None):
    im = Image.fromarray(a)
    if w is not None:
        im = im.resize((w, max(6, int(round(a.shape[0] * w / a.shape[1])))), Image.LANCZOS)
    else:
        im = im.resize((max(6, int(round(a.shape[1] * h / a.shape[0]))), h), Image.LANCZOS)
    return np.asarray(im, dtype=np.float32)


def best_overlap(A, B):
    best = -1.0
    for x, y in ((A, B), (B, A)):
        w = min(x.shape[1], y.shape[1])
        X = resample(x, w=w) if x.shape[1] != w else x
        Y = resample(y, w=w) if y.shape[1] != w else y
        tall, short = (X, Y) if X.shape[0] >= Y.shape[0] else (Y, X)
        H = short.shape[0]
        if tall.shape[0] >= H:
            step = max(1, (tall.shape[0] - H) // 25)
            for off in range(0, tall.shape[0] - H + 1, step):
                best = max(best, ncc(tall[off:off + H, :], short))
        h = min(X.shape[0], Y.shape[0])
        X2 = resample(x, h=h) if x.shape[0] != h else x
        Y2 = resample(y, h=h) if y.shape[0] != h else y
        wide, narrow = (X2, Y2) if X2.shape[1] >= Y2.shape[1] else (Y2, X2)
        W = narrow.shape[1]
        step = max(1, (wide.shape[1] - W) // 25)
        for off in range(0, wide.shape[1] - W + 1, step):
            best = max(best, ncc(wide[:, off:off + W], narrow))
    return best


def main():
    proven, offen, sec_of = register()
    cache = {}

    def get(p):
        if p not in cache:
            cache[p] = load(p)
        return cache[p]

    out = []
    for f in sorted(offen):
        if not os.path.exists(f):
            continue
        A = get(f)
        cands = [g for g in proven if g != f and os.path.dirname(g) == os.path.dirname(f) and os.path.exists(g)]
        fa = np.asarray(Image.fromarray(A).resize((20, 20), Image.LANCZOS))
        for g in proven:
            if g == f or g in cands or not os.path.exists(g):
                continue
            B = np.asarray(Image.fromarray(get(g)).resize((20, 20), Image.LANCZOS))
            if ncc(fa, B) >= 0.80:
                cands.append(g)
        best = (None, -1.0)
        for g in cands:
            v = best_overlap(A, get(g))
            if v > best[1]:
                best = (g, v)
        if best[1] >= SCHWELLE:
            out.append((best[1], f, best[0], sec_of.get(best[0], '?')))

    out.sort(reverse=True)
    print('OFFEN-Dateien geprueft:', len(offen), ' Treffer ab', SCHWELLE, ':', len(out))
    for v, f, g, h in out:
        print('%.3f  %s  <-  %s  [%s]' % (v, f, g, h[:30]))


if __name__ == '__main__':
    main()
