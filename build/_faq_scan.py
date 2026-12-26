import glob
import re

def faq_stats(f):
    s = open(f, encoding='utf-8', errors='replace').read()
    b = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', s, flags=re.S)
    items = re.findall(r'<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>', b, re.S)
    woerter = [len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', a)).split()) for q, a in items]
    return len(items), sum(woerter)

def de_partner(f):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'hreflang="de" href="https://pyramidenreisen\.eu/([^"]+)"', s)
    return m.group(1) if m else None

zeilen = []
for lang in ['pl', 'hu', 'sv']:
    for f in sorted(glob.glob(lang + '/*.html')):
        n, w = faq_stats(f)
        de = de_partner(f)
        dn, dw = faq_stats(de) if de and de.endswith('.html') else (0, 0)
        if dn == 0 and n == 0:
            continue
        if dn == 0:
            continue
        quote = w / dw if dw else 0
        if quote < 0.75 or n < dn:
            zeilen.append((quote, f, n, w, de, dn, dw))

zeilen.sort()
print('Seiten mit kuerzeren FAQ als die deutsche Fassung:', len(zeilen))
for quote, f, n, w, de, dn, dw in zeilen[:40]:
    print('  %-42s %2d Fragen / %3d Woerter  |  DE %-38s %2d / %3d  (%.0f%%)' % (f, n, w, de, dn, dw, quote * 100))
