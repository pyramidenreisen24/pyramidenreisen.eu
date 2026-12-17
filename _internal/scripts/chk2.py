import re
files = ['touren-hurghada.html', 'bootstouren-inseln-hurghada.html', 'en/tours-hurghada.html',
         'en/boat-trips-hurghada.html', 'en/desert-safaris-hurghada.html']
for f in files:
    t = open('/tmp/pyr/' + f, encoding='utf-8').read()
    print(f, 'rule copies:', t.count('.tcard-plain .tcard-b{display:flex'),
          'plain cards:', len(re.findall(r'class="tcard tcard-plain"', t)),
          'xsell-count left:', t.count('xsell-count'))
