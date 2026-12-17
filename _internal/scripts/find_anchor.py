import re, json

CAT = json.load(open('/tmp/cat.json')) if False else None
d = json.load(open('/tmp/tourpages.json'))

def hero_end(t):
    i = t.find('<div class="card hero"')
    if i < 0:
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
    e = hero_end(t)
    if e:
        print('### ' + u + '  hero_end=' + str(e))
        print('   BEFORE: ' + repr(t[e - 120:e]))
        print('   AFTER : ' + repr(t[e:e + 160]))
    else:
        h1 = t.find('</h1>')
        print('### ' + u + '  NO HERO  h1end=' + str(h1))
        print('   AFTER H1: ' + repr(t[h1:h1 + 400]))
