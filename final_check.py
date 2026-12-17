import re, subprocess

files = [l.strip() for l in open('/tmp/pages.txt') if l.strip()]
files += ['quad-ausflug-hurghada24.html']
en = [l.strip() for l in open('/tmp/en_pages.txt') if l.strip()]
allf = files + en
base = 'https://pyramidenreisen.eu/'
bad, strips, badge_pages, links = [], 0, 0, set()
for p in allf:
    out = subprocess.run(['curl', '-sS', '-o', '/tmp/lc.html', '-w', '%{http_code}', base + p + '?cb=2'],
                         capture_output=True, text=True)
    if out.stdout.strip() != '200':
        bad.append((p, out.stdout.strip()))
        continue
    h = open('/tmp/lc.html', encoding='utf-8', errors='replace').read()
    if 'class="xsell"' in h:
        strips += 1
        links.update(re.findall(r'<a class="xsell-card" href="([^"]+)"', h))
    if 'class="tcard-badge"' in h:
        badge_pages += 1
print('pages checked:', len(allf), 'non-200:', bad)
print('pages with the strip:', strips, '| hub pages with badges:', badge_pages)
print('distinct strip targets:', len(links))
dead = []
for href in sorted(links):
    out = subprocess.run(['curl', '-sS', '-o', '/dev/null', '-w', '%{http_code}', base + href.lstrip('/') + '?cb=3'],
                         capture_output=True, text=True)
    if out.stdout.strip() != '200':
        dead.append((href, out.stdout.strip()))
print('dead targets:', dead)
