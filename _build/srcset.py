#!/usr/bin/env python3
"""Erzeugt 480er und 960er Varianten und traegt srcset/sizes in die img-Tags ein.

Kein Zuschnitt, keine Farbaenderung: nur verkleinern und neu kodieren.
Original bleibt liegen.
"""
import glob, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

IMG_RE = re.compile(r'<img\b[^>]*>')
SRC_RE = re.compile(r'\bsrc="(/images/[^"]+)"')


def variants_for(path):
    """Liefert (voll, [(-480.webp), (-960.webp), (voll.webp)]) Pfade."""
    base, ext = os.path.splitext(path)
    out = {}
    with Image.open(path) as im:
        w, h = im.size
        out['w'] = w
        for target in (480, 960):
            if w <= target:
                continue
            vp = '%s-%d.webp' % (base, target)
            if not os.path.exists(vp):
                nh = max(1, round(h * target / w))
                im2 = im.convert('RGB').resize((target, nh), Image.LANCZOS)
                im2.save(vp, 'WEBP', quality=82, method=5)
            out[target] = vp
        full_webp = base + '.webp'
        if ext.lower() in ('.jpg', '.jpeg', '.png'):
            if not os.path.exists(full_webp):
                im.convert('RGB').save(full_webp, 'WEBP', quality=82, method=5)
            out['full'] = full_webp
        else:
            out['full'] = path
    return out


def build_attr(src, info):
    """srcset und sizes fuer ein Bild."""
    def abs_(p):
        return p if p.startswith('/') else '/' + p
    parts = []
    for k, label in ((480, '480w'), (960, '960w')):
        if k in info:
            parts.append('%s %s' % (abs_(info[k]), label))
    parts.append('%s %dw' % (abs_(info['full']), info['w']))
    return ', '.join(parts)


def main():
    pages = [f for f in glob.glob('**/*.html', recursive=True) if not f.startswith(('node_modules', '.git'))]
    cache = {}
    changed_files = 0
    imgs_done = 0
    for f in pages:
        h = open(f, encoding='utf-8', errors='replace').read()
        if '<img' not in h:
            continue
        orig = h

        def repl(m):
            nonlocal imgs_done
            tag = m.group(0)
            sm = SRC_RE.search(tag)
            if not sm:
                return tag
            src = sm.group(1)
            disk = src.lstrip('/')
            if not os.path.exists(disk) or 'srcset=' in tag:
                return tag
            if disk not in cache:
                try:
                    cache[disk] = variants_for(disk)
                except Exception as e:
                    print('FEHLER', disk, e)
                    cache[disk] = None
            info = cache[disk]
            if not info or info['w'] < 481:
                return tag
            ss = build_attr(src, info)
            wide = 'width="%d"' % info['w'] if 'width=' not in tag else ''
            sizes = '100vw' if (info['w'] >= 1100 or 'class="hero' in tag or 'hero' in tag) else '(max-width: 900px) 100vw, 900px'
            new_src = info['full'] if info['full'].startswith('/') else '/' + info['full']
            tag2 = tag.replace('src="%s"' % src, 'src="%s"' % new_src, 1)
            tag2 = tag2.replace('<img', '<img srcset="%s" sizes="%s"' % (ss, sizes), 1)
            imgs_done += 1
            return tag2

        h = IMG_RE.sub(repl, h)
        if h != orig:
            open(f, 'w', encoding='utf-8').write(h)
            changed_files += 1
    print('Seiten geaendert:', changed_files, '| Bilder mit srcset:', imgs_done, '| Varianten im Cache:', len([c for c in cache.values() if c]))


if __name__ == '__main__':
    main()
