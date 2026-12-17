import re, os, subprocess, json, sys

ROOT = '/tmp/pyr'
os.chdir(ROOT)

def git_show(path):
    try:
        return subprocess.run(['git', 'show', 'HEAD:' + path], capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        return None

changed = subprocess.run(['git', 'diff', '--name-only'], capture_output=True, text=True).stdout.split()
print('changed files:', len(changed))

def head_block(t):
    a = t.find('<head>')
    b = t.find('</head>')
    return t[a:b + 7]

def header_block(t):
    i = t.find('<body')
    j = t.find('</nav>')
    return t[i:j + 6]

problems = []
strip_pages = 0
card_total = 0
for p in changed:
    new = open(p, encoding='utf-8').read()
    old = git_show(p)
    if old is None:
        continue
    if head_block(new) != head_block(old):
        problems.append('HEAD CHANGED ' + p)
    if header_block(new) != header_block(old):
        problems.append('HEADER BLOCK CHANGED ' + p)
    # strips
    for m in re.finditer(r'<div class="xsell">(.*?)\n</div>\n</div>', new, re.S):
        strip_pages += 1
        block = m.group(1)
        cards = re.findall(r'<a class="xsell-card" href="([^"]+)">(.*?)</div></a>', block, re.S)
        if len(cards) != 6:
            problems.append('CARDS=%d in %s' % (len(cards), p))
        for href, body in cards:
            card_total += 1
            target = href + ('index.html' if href.endswith('/') else '')
            tp = target.lstrip('/')
            if not os.path.exists(tp):
                problems.append('DEAD LINK %s -> %s' % (p, href))
            if href.lstrip('/').rstrip('/') == p.replace('/index.html', '').rstrip('/'):
                problems.append('SELF LINK %s' % p)
            img = re.search(r'<img[^>]*src="([^"]+)"', body)
            if not img:
                problems.append('NO IMG %s -> %s' % (p, href))
            else:
                ip = img.group(1).lstrip('/')
                if not os.path.exists(ip):
                    problems.append('MISSING IMAGE %s -> %s' % (p, img.group(1)))
                if '/images/brand/' in img.group(1):
                    problems.append('BRAND LOGO AS CARD IMAGE %s -> %s' % (p, href))
            price = re.search(r'<p class="xsell-price">([^<]+)</p>', body)
            if not price:
                problems.append('NO PRICE %s -> %s' % (p, href))
            else:
                ptxt = price.group(1)
                num = re.search(r'([\d.]+)\s*\u20ac', ptxt).group(1)
                page = open(tp, encoding='utf-8').read()
                flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', page))
                if num not in flat.replace(' ', '') and num not in flat:
                    problems.append('PRICE NOT ON TARGET PAGE %s -> %s (%s)' % (p, href, ptxt))
                if ptxt not in flat:
                    problems.append('PRICE PHRASE NOT VERBATIM %s -> %s (%s)' % (p, href, ptxt))

print('strip pages:', strip_pages, 'cards:', card_total)
print('problems:', len(problems))
for x in problems[:40]:
    print('  ', x)
