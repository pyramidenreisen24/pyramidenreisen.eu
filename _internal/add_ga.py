#!/usr/bin/env python3
"""Insert the GA4 (G-KTVJSBFE71) consent-mode snippet before </head> in every page
that does not already carry it. Idempotent: run it after any page build/regeneration.

Usage: python3 _internal/add_ga.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNIP = """<!-- Google Analytics 4 (G-KTVJSBFE71), consent mode v2: no analytics storage until the visitor accepts -->
<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500});
try{if(localStorage.getItem('tr_consent_v1')==='granted'){gtag('consent','update',{analytics_storage:'granted'});}}catch(e){}
gtag('js',new Date());gtag('config','G-KTVJSBFE71');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-KTVJSBFE71"></script>
<script src="/assets/consent.js" defer></script>
"""

changed = skipped = 0
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d != '.git']
    for fn in filenames:
        if not fn.endswith('.html'):
            continue
        p = os.path.join(dirpath, fn)
        s = open(p, encoding='utf-8').read()
        if 'G-KTVJSBFE71' in s:
            skipped += 1
            continue
        i = s.find('</head>')
        if i == -1:
            continue
        open(p, 'w', encoding='utf-8').write(s[:i] + SNIP + s[i:])
        changed += 1
print('pages tagged:', changed, 'already tagged:', skipped)
