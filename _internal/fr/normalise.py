#!/usr/bin/env python3
"""Keep French pages honest about their own images.

Two rules, checked or applied to every French page:
  1. Image paths in the hero <picture> are absolute (/images/...), never relative,
     because a relative path on /fr/<page>.html resolves to /fr/images/... and 404s.
  2. The share image (og:image, twitter:image) is the page's own hero, and its alt
     text (og:image:alt, twitter:image:alt) is the page's own French description.

Usage:
  python3 _internal/fr/normalise.py --check fr/*.html     # report only
  python3 _internal/fr/normalise.py fr/*.html             # fix in place
"""
import re
import sys

GERMAN = ['und', 'mit', 'der', 'die', 'das', 'im', 'am', 'tuerkis', 'türkis', 'türkisfarben',
          'Strand', 'Boot', 'Insel', 'Wasser', 'Hintergrund', 'Schaukel', 'Strohdächer', 'Boote',
          'Ufer', 'Blick']


def hero_block(s):
    return re.search(r'(<div class="card hero">\s*<picture>.*?</picture>)', s, re.S)


def problems(path, s):
    out = []
    m = hero_block(s)
    if not m:
        return out
    block = m.group(1)
    if re.search(r'(srcset|src)="(?!https?://|/)', block):
        out.append('relative image path in the hero')
    jpg = re.search(r'<img src="([^"]+\.jpe?g)"', block)
    alt_m = re.search(r'alt="([^"]*)"', block)
    alt = alt_m.group(1) if alt_m else ''
    if any(re.search(r'\b' + re.escape(w) + r'\b', alt) for w in GERMAN):
        out.append('hero alt looks German: %r' % alt[:60])
    if jpg:
        want = 'https://pyramidenreisen.eu' + jpg.group(1)
        og = re.search(r'<meta property="og:image" content="([^"]*)"', s)
        if og and og.group(1) != want:
            out.append('og:image is %s, hero is %s' % (og.group(1), want))
        oga = re.search(r'<meta property="og:image:alt" content="([^"]*)"', s)
        if oga and alt and oga.group(1) != alt:
            out.append('og:image:alt does not match the hero alt')
    return out


def normalise(s):
    m = hero_block(s)
    if not m:
        return s
    block = m.group(1)
    fixed = re.sub(r'(srcset|src)="(?!https?://|/)([^"]+)"', r'\1="/\2"', block)
    if fixed != block:
        s = s.replace(block, fixed)
        block = fixed
    jpg = re.search(r'<img src="([^"]+\.jpe?g)"', block)
    alt_m = re.search(r'alt="([^"]*)"', block)
    alt = alt_m.group(1) if alt_m else ''
    if jpg:
        url = 'https://pyramidenreisen.eu' + jpg.group(1)
        s = re.sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="%s">' % url, s)
        s = re.sub(r'<meta name="twitter:image" content="[^"]*">', '<meta name="twitter:image" content="%s">' % url, s)
        s = re.sub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="%s">' % alt, s)
        s = re.sub(r'<meta name="twitter:image:alt" content="[^"]*">', '<meta name="twitter:image:alt" content="%s">' % alt, s)
        w = re.search(r'width="(\d+)"', block)
        h = re.search(r'height="(\d+)"', block)
        if w and h:
            s = re.sub(r'<meta property="og:image:width" content="[^"]*">', '<meta property="og:image:width" content="%s">' % w.group(1), s)
            s = re.sub(r'<meta property="og:image:height" content="[^"]*">', '<meta property="og:image:height" content="%s">' % h.group(1), s)
    return s


def main(argv):
    check_only = '--check' in argv
    paths = [a for a in argv if a != '--check']
    bad = 0
    for p in paths:
        s = open(p, encoding='utf-8').read()
        if check_only:
            probs = problems(p, s)
            if probs:
                bad += 1
                print('FAIL', p)
                for x in probs:
                    print('   ', x)
        else:
            before = s
            s = normalise(s)
            if s != before:
                open(p, 'w', encoding='utf-8').write(s)
                print('fixed', p)
    if check_only:
        print('%d page(s) with problems' % bad)
        return 1 if bad else 0
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
