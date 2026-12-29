#!/usr/bin/env python3
"""Setzt die Routenkarten-Karte in die Tourseiten ein.

Quelle: _build/karten-daten.json. Die Karte selbst rendert assets/trip-map.js
erst nach einem Klick; im HTML steht die Stopp-Liste, die auch ohne
JavaScript lesbar bleibt. Das Skript ist wiederholbar: ein vorhandener Block
zwischen den Markern wird ersetzt, nicht verdoppelt.
"""
import json, os, re, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = '20261227a'
START = '<!-- tr-map:start -->'
END = '<!-- tr-map:end -->'
CSS_TAG = '<link rel="stylesheet" href="/assets/trip-map.css?v=%s">' % V
JS_TAG = '<script src="/assets/trip-map.js?v=%s" defer></script>' % V
HEADINGS = ('So läuft Ihr Tag ab', 'So läuft der Tag ab', 'Ablauf der Tour', 'So läuft es ab')


def load():
    with open(os.path.join(ROOT, '_build', 'karten-daten.json'), encoding='utf-8') as f:
        return json.load(f)


def find_block_end(t, start):
    """Index direkt nach dem schliessenden Tag des Blocks, der bei start beginnt."""
    m = re.match(r'<(div|section)\b', t[start:])
    if not m:
        return -1
    tag = m.group(1)
    open_re = re.compile(r'<%s\b' % tag, re.I)
    close_re = re.compile(r'</%s>' % tag, re.I)
    depth = 0
    i = start
    while i < len(t):
        o = open_re.search(t, i)
        c = close_re.search(t, i)
        if not c:
            return -1
        if o and o.start() < c.start():
            depth += 1
            i = o.end()
        else:
            depth -= 1
            i = c.end()
            if depth == 0:
                return i
    return -1


def insertion_point(t):
    # 1) hinter den Ablauf-Abschnitt
    for h in HEADINGS:
        m = re.search(r'<h2[^>]*>\s*%s\s*</h2>' % re.escape(h), t)
        if not m:
            continue
        starts = [p for p in (t.rfind('<div class="card"', 0, m.start()),
                              t.rfind('<section', 0, m.start())) if p != -1]
        if not starts:
            continue
        end = find_block_end(t, max(starts))
        if end > 0:
            return end
    # 2) vor den FAQ-Block
    for pat in ('<div class="card faq"', '<section class="faq"', '<div class="faq"'):
        p = t.find(pat)
        if p != -1:
            return p
    # 3) vor das Ende von main
    p = t.find('</main>')
    return p if p != -1 else t.find('</body>')


def block(slug, cfg, places):
    stops = []
    for s in cfg['stops']:
        p = places[s['p']]
        d = {'name': s['name'], 'lat': round(p['lat'], 5), 'lon': round(p['lon'], 5)}
        if s.get('note'):
            d['note'] = s['note']
        stops.append(d)
    line = []
    for key in cfg.get('line') or [s['p'] for s in cfg['stops']]:
        p = places[key]
        line.append([round(p['lat'], 5), round(p['lon'], 5)])
    payload = json.dumps({'stops': stops, 'line': line}, ensure_ascii=False, separators=(',', ':'))
    lead = cfg['lead']
    if line and line[0] == line[-1] and 'zurück' not in lead.lower():
        lead = lead.rstrip() + ' Die Linie führt am Ende zum Ausgangspunkt zurück.'
    li = []
    for i, s in enumerate(stops, 1):
        note = ' <span>%s</span>' % html.escape(s['note']) if s.get('note') else ''
        li.append('<li><b>%s</b>%s</li>' % (html.escape(s['name']), note))
    return '\n'.join([
        START,
        '<div class="card tripmap" id="route">',
        '<h2>%s</h2>' % html.escape(cfg['h2']),
        '<p>%s</p>' % html.escape(lead),
        '<div class="tr-map" role="region" aria-label="Karte der Route" data-map="%s">' % html.escape(payload, quote=True),
        '<div class="tr-map-fallback">',
        '<p>Die Karte lädt erst auf Klick, weil sie Kartenkacheln von OpenStreetMap abruft. '
        'Bis dahin, und ohne JavaScript, stehen alle Stationen als Liste unter der Karte.</p>',
        '<button type="button" class="tr-map-load">Karte laden</button>',
        '</div>',
        '</div>',
        '<ol class="tr-map-stops">',
        '\n'.join(li),
        '</ol>',
        '<p class="tr-map-note">Schematische Route, keine exakte Boots- oder Fahrstrecke. '
        'Kartendaten: &copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>-Mitwirkende.</p>',
        '</div>',
        END,
        ''])


def main():
    data = load()
    places = data['places']
    changed = 0
    for slug, cfg in data['pages'].items():
        path = os.path.join(ROOT, slug)
        if not os.path.exists(path):
            print('FEHLT:', slug)
            continue
        t = open(path, encoding='utf-8').read()
        new_block = block(slug, cfg, places)
        if START in t:
            t = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: new_block.rstrip('\n'), t, flags=re.S)
        else:
            pos = insertion_point(t)
            if pos == -1:
                print('KEIN PLATZ:', slug)
                continue
            t = t[:pos] + '\n' + new_block + t[pos:]
        if 'trip-map.css' not in t:
            t = t.replace('</head>', CSS_TAG + '\n</head>', 1)
        if 'trip-map.js' not in t:
            t = t.replace('</body>', JS_TAG + '\n</body>', 1)
        open(path, 'w', encoding='utf-8').write(t)
        changed += 1
        print('ok:', slug)
    print('Seiten aktualisiert:', changed)


if __name__ == '__main__':
    main()
