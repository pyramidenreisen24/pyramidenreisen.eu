import re, subprocess

files = [l.strip() for l in open('/tmp/pages.txt') if l.strip()] + ['quad-ausflug-hurghada24.html']
files += [l.strip() for l in open('/tmp/en_pages.txt') if l.strip()]
base = 'https://pyramidenreisen.eu/'
bad, leftover, strips, badge_pages, bare = [], [], 0, 0, []
for p in files:
    out = subprocess.run(['curl', '-sS', '-o', '/tmp/fc.html', '-w', '%{http_code}', base + p + '?cb=9'],
                         capture_output=True, text=True)
    if out.stdout.strip() != '200':
        bad.append((p, out.stdout.strip()))
        continue
    h = open('/tmp/fc.html', encoding='utf-8', errors='replace').read()
    if 'xsell-count' in h:
        leftover.append(p)
    if 'class="xsell"' in h:
        strips += 1
    if 'class="tcard-badge"' in h:
        badge_pages += 1
        for m in re.finditer(r'<a class="(tcard[^"]*)" href="([^"]+)">((?:(?!</a>).)*?)</a>', h, re.S):
            cls, href, body = m.group(1), m.group(2), m.group(3)
            if '<img' not in body and 'tcard-plain' not in cls:
                bare.append((p, href))
print('pages:', len(files), 'non-200:', bad)
print('strips:', strips, 'hub pages with badges:', badge_pages)
print('pages still showing the option count:', leftover)
print('cards with no photo and no plain styling:', bare)
