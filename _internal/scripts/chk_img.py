import re
for p in ['/tmp/pyr/en/luxor-day-trip-hurghada.html', '/tmp/pyr/en/cairo-day-trip-hurghada.html']:
    t = open(p, encoding='utf-8').read()
    imgs = sorted(set(re.findall(r'/images/[a-zA-Z0-9/_.-]+\.(?:jpg|jpeg|png|webp)', t)))
    print(p, len(imgs), imgs[:6])
