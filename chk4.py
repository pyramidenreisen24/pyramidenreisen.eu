import re
t = open('/tmp/pyr/en/desert-safaris-hurghada.html', encoding='utf-8').read()
for m in re.finditer(r'<a class="(tcard[^"]*)" href="([^"]+)">((?:(?!</a>).)*?)</a>', t, re.S):
    print('===', m.group(2), m.group(1))
    print(m.group(3)[:500])
    print()
