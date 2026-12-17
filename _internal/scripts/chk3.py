import re
t = open('/tmp/pyr/en/desert-safaris-hurghada.html', encoding='utf-8').read()
for m in re.finditer(r'<a class="(tcard[^"]*)" href="([^"]+)">((?:(?!</a>).)*?)</a>', t, re.S):
    print(m.group(2), '| class:', m.group(1), '| picture:', '<picture' in m.group(3), '| len', len(m.group(3)))
