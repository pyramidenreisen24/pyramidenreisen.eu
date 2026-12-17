import re, subprocess, sys, json

pages = [l.strip() for l in open('/tmp/pages.txt') if l.strip()]
base = 'https://pyramidenreisen.eu/'
bad = []
links = set()
strip_pages = 0
badge_pages = 0
for p in pages:
    url = base + p
    out = subprocess.run(['curl', '-sS', '-o', '/tmp/live_one.html', '-w', '%{http_code}', url + '?cb=' + str(abs(hash(p)) % 99999)],
                         capture_output=True, text=True)
    code = out.stdout.strip()
    if code != '200':
        bad.append((p, code))
        continue
    html = open('/tmp/live_one.html', encoding='utf-8', errors='replace').read()
    if 'class="xsell"' in html:
        strip_pages += 1
        for href in re.findall(r'<a class="xsell-card" href="([^"]+)"', html):
            links.add(href)
    if 'class="tcard-badge"' in html:
        badge_pages += 1
print('pages 200:', len(pages) - len(bad), '/', len(pages), 'bad:', bad)
print('live pages with strip:', strip_pages, ' with badges:', badge_pages)
print('distinct strip link targets:', len(links))
dead = []
for href in sorted(links):
    url = base + href.lstrip('/')
    out = subprocess.run(['curl', '-sS', '-o', '/dev/null', '-w', '%{http_code}', url + '?cb=1'], capture_output=True, text=True)
    if out.stdout.strip() != '200':
        dead.append((href, out.stdout.strip()))
print('dead strip links:', dead)
