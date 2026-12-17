import re, json

d = json.load(open('/tmp/tourpages.json'))

def hero_end(t):
    i = t.find('<div class="card hero')
    if i < 0:
        return None
    depth = 0
    for m in re.finditer(r'<div\b|</div>', t[i:]):
        if m.group(0) == '</div>':
            depth -= 1
            if depth == 0:
                return i + m.end()
        else:
            depth += 1
    return None

for u, v in sorted(d.items()):
    t = open(v['file'], encoding='utf-8').read()
    h1 = t.find('</h1>')
    e = hero_end(t)
    start = e if e else h1
    h2 = t.find('<h2', start)
    gap = t[start:h2]
    print('### %-52s herogap=%5d h2gap=%5d' % (u, (e - h1) if e else -1, len(gap)))
    print('    GAP: ' + repr(gap[:300]))
