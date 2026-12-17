import json, os, re

ROOT = '/tmp/pyr'
pages = os.popen('cd %s && git diff --name-only' % ROOT).read().split()
for p in pages:
    path = os.path.join(ROOT, p)
    t = open(path, encoding='utf-8').read()
    i = t.find('<style>\n.xsell')
    if i < 0:
        continue
    print('### ' + p)
    print('   BEFORE: ' + repr(t[max(0, i - 160):i]))
    j = t.find('</div>\n', t.find('</div>\n', i) + 1)
    end = t.find('\n\n', t.find('class="xsell-grid"', i))
    print('   TAIL  : ' + repr(t[t.find('</div>', t.find('xsell-grid', i)):][:260]))
