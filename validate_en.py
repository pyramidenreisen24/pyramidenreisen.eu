import re, os, subprocess, html

ROOT = '/tmp/pyr'
os.chdir(ROOT)
changed = subprocess.run(['git', 'diff', '--name-only', '--', 'en'], capture_output=True, text=True).stdout.split()
print('EN files changed:', len(changed))

def git_show(path):
    return subprocess.run(['git', 'show', 'HEAD:' + path], capture_output=True, text=True).stdout

def head_block(t):
    a = t.find('<head>'); b = t.find('</head>')
    return t[a:b + 7]

def header_block(t):
    i = t.find('<body'); j = t.find('</nav>')
    return t[i:j + 6]

problems = []
strips = cards = 0
for p in changed:
    new = open(p, encoding='utf-8').read()
    old = git_show(p)
    if head_block(new) != head_block(old):
        problems.append('HEAD CHANGED ' + p)
    if header_block(new) != header_block(old):
        problems.append('HEADER CHANGED ' + p)
    o = len(re.findall(r'<div\b', new)); c = len(re.findall(r'</div>', new))
    if o != c:
        problems.append('DIV IMBALANCE %s %d/%d' % (p, o, c))
    for m in re.finditer(r'<div class="xsell">(.*?)\n</div>\n</div>', new, re.S):
        strips += 1
        cs = re.findall(r'<a class="xsell-card" href="([^"]+)">(.*?)</div></a>', m.group(1), re.S)
        if len(cs) != 6:
            problems.append('CARDS=%d %s' % (len(cs), p))
        for href, body in cs:
            cards += 1
            tgt = href.lstrip('/')
            if not os.path.exists(tgt):
                problems.append('DEAD %s -> %s' % (p, href))
            img = re.search(r'<img[^>]*src="([^"]+)"', body)
            if not img:
                problems.append('NOIMG %s -> %s' % (p, href))
            else:
                if not os.path.exists(img.group(1).lstrip('/')):
                    problems.append('MISSING IMG %s -> %s' % (p, img.group(1)))
                if 'tuennes-reisen' in img.group(1):
                    problems.append('LOGO %s -> %s' % (p, href))
            pr = re.search(r'<p class="xsell-price">([^<]+)</p>', body)
            if pr:
                tpage = open(tgt, encoding='utf-8').read()
                flat = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', tpage)))
                if pr.group(1) not in flat:
                    problems.append('PRICE NOT ON PAGE %s -> %s (%s)' % (p, href, pr.group(1)))
            else:
                problems.append('NOPRICE %s -> %s' % (p, href))
print('strips:', strips, 'cards:', cards, 'problems:', len(problems))
for x in problems[:25]:
    print('  ', x)
