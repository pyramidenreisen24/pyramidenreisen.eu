#!/usr/bin/env python3
"""Standard-Faktenzeile auf Tour-Seiten: Dauer, Abholung, Art, Sprache, Inklusive.
Alle Werte kommen aus dem Text der jeweiligen Seite. Fehlt ein Wert, faellt die
Zeile weg und die Seite wird als unvollstaendig gemeldet."""
import re, os, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def txt(html):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', html, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)

def dauer(h):
    t = txt(h)
    m = re.search(r'(\d+)\s*(?:–|-|bis)\s*(\d+)\s*(?:Std|Stunden)', t)
    if m: return '%s–%s Stunden' % (m.group(1), m.group(2))
    m = re.search(r'(\d+)\s*(?:Std|Stunden)\b', t)
    if m: return '%s Stunden' % m.group(1)
    if re.search(r'\bGanzer Tag\b', t): return 'Ganzer Tag'
    if re.search(r'\bHalber Tag\b', t): return 'Halber Tag'
    m = re.search(r'(\d+)\s*Nächte\b', t)
    if m: return '%s Nächte' % m.group(1)
    m = re.search(r'(\d+)\s*Tage\b', t)
    if m: return '%s Tage' % m.group(1)
    return None

def abholung(h):
    t = txt(h)
    if not re.search(r'Abholung|Hoteltransfer|holen Sie', t): return None
    m = re.search(r'Abholung[^.]{0,60}?(\d{1,2}[:.]\d{2})\s*Uhr', t)
    if m: return 'Hotel, ca. %s Uhr' % m.group(1).replace('.', ':')
    return 'Hotel, Uhrzeit bei Bestätigung'

def art(h):
    t = txt(h)
    head = ' '.join(re.findall(r'<title>(.*?)</title>|<h1[^>]*>(.*?)</h1>', h, re.S) and [x for tup in re.findall(r'<title>(.*?)</title>|<h1[^>]*>(.*?)</h1>', h, re.S) for x in tup if x] or [])
    if re.search(r'\bPrivat', head) or re.search(r'nur für Ihre Gruppe|privater (Fahrer|Reiseleiter|Guide)', t): return 'Privat'
    if re.search(r'Gruppentour|Gruppen-Tour|gemeinsam mit anderen|geteilte', t): return 'Gruppe'
    return None

def sprache(h):
    t = txt(h)
    if re.search(r'deutschsprachig|auf Deutsch|deutscher Reiseleiter', t): return 'Deutsch'
    return None

def inklusive(h):
    m = re.search(r'<h2[^>]*>[^<]*(?:Im Preis|Inklusive|Enthalten|Was drin)[^<]*</h2>(.*?)(?=<h2|</main>)', h, re.S)
    if not m: return None
    items = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<li>(.*?)</li>', m.group(1), re.S)]
    items = [i for i in items if i and len(i) < 70]
    if not items: return None
    return ', '.join(items[:3])

def strip_for(page):
    h = open(os.path.join(ROOT, page), encoding='utf-8').read()
    vals = [('Dauer', dauer(h)), ('Abholung', abholung(h)), ('Art', art(h)), ('Sprache', sprache(h)), ('Inklusive', inklusive(h))]
    have = [(k, v) for k, v in vals if v]
    return h, vals, have

def main():
    only_de = '--all' not in sys.argv
    pages = [p for p in (os.path.relpath(x, ROOT).replace(os.sep, '/') for x in glob.glob(ROOT + '/**/*.html', recursive=True))
             if '/_build/' not in p and '/_internal/' not in p]
    done, skipped = [], []
    for p in pages:
        h = open(os.path.join(ROOT, p), encoding='utf-8').read()
        if 'class="tr-form"' not in h: continue
        if only_de and '/' in p: continue
        h2, vals, have = strip_for(p)
        missing = [k for k, v in vals if not v]
        if missing:
            skipped.append((p, missing)); continue
        html = '<div class="facts">' + ''.join('<div class="fact"><b>%s</b>%s</div>' % (k, v) for k, v in have) + '</div>'
        if re.search(r'<div class="facts">.*?</div>\s*(?=<)', h2, re.S):
            h2 = re.sub(r'<div class="facts">.*?</div>\s*(?=<)', html + '\n', h2, count=1, flags=re.S)
        else:
            i = h2.find('</h1>') + 5
            h2 = h2[:i] + '\n' + html + '\n' + h2[i:]
        open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(h2)
        done.append(p)
    print('Seiten mit vollstaendiger Zeile: %d' % len(done))
    print('Seiten ohne vollstaendige Zeile: %d' % len(skipped))
    for p, m in skipped:
        print('  %-52s fehlt: %s' % (p, ','.join(m)))

if __name__ == '__main__':
    main()
