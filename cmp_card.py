import re, subprocess
new = open('/tmp/pyr/en/tours-hurghada.html', encoding='utf-8').read()
old = subprocess.run(['git', '-C', '/tmp/pyr', 'show', 'HEAD~1:en/tours-hurghada.html'], capture_output=True, text=True).stdout
def card(t, href):
    i = t.find('href="%s"' % href)
    return t[i:i + 330]
for href in ['/en/dolphin-tour-hurghada.html', '/en/giftun-speedboat.html', '/en/quad-makadi-bay-afternoon-sunset.html']:
    print('=== OLD', href)
    print(card(old, href))
    print('--- NEW')
    print(card(new, href))
    print()
