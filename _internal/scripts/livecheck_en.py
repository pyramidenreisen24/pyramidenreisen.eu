import re, subprocess

pages = [l.strip() for l in open('/tmp/en_pages.txt') if l.strip()]
base = 'https://pyramidenreisen.eu/'
bad = []
links = set()
strips = badges = 0
for p in pages:
    url = base + p
    out = subprocess.run(['curl', '-sS', '-o', '/tmp/live_en.html', '-w', '%{http_code}', url + '?cb=' + str(abs(hash(p)) % 99999)],
                         capture_output=True, text=True)
    if out.stdout.strip() != '200':
        bad.append((p, out.stdout.strip()))
        continue
    html = open('/tmp/live_en.html', encoding='utf-8', errors='replace').read()
    if 'class="xsell"' in html:
        strips += 1
        for href in re.findall(r'<a class="xsell-card" href="([^"]+)"', html):
            links.add(href)
    if 'class="tcard-badge"' in html:
        badges += 1
print('EN pages 200:', len(pages) - len(bad), '/', len(pages), 'bad:', bad)
print('EN strips:', strips, 'EN pages with badges:', badges)
print('distinct EN strip targets:', len(links))
dead = []
for href in sorted(links):
    out = subprocess.run(['curl', '-sS', '-o', '/dev/null', '-w', '%{http_code}', base + href.lstrip('/') + '?cb=1'],
                         capture_output=True, text=True)
    if out.stdout.strip() != '200':
        dead.append((href, out.stdout.strip()))
print('dead EN strip links:', dead)
