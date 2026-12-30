#!/usr/bin/env python3
"""Echter Gaestestimmen-Block auf den Tourseiten.

Grundsatz: kein Zitat wird erfunden und keines uebersetzt. Das Skript sammelt
die Zitate, die im Baum schon als echte Rueckmeldung stehen
(gaestestimmen.html, die Seiten mit review-card und der Gaesteblock auf der
Quad-Makadi-Seite), ordnet sie ueber ihren Wortlaut einer Tour zu und setzt sie
nur auf Seiten, deren Tour das Zitat auch beschreibt. Fuer eine Tour ohne
passendes Zitat bleibt der Block weg.

Aufruf aus dem Repo-Wurzelverzeichnis:
    python3 _build/gaestestimmen.py            # Trockenlauf mit Plan
    python3 _build/gaestestimmen.py --apply

Idempotent: Seiten mit vorhandenem Stimmenblock werden nicht angefasst.
"""
import os
import re
import sys
import glob
import html
import difflib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
APPLY = '--apply' in sys.argv

MARK_AN = '<!-- gaestestimmen:v1 -->'
MARK_AUS = '<!-- /gaestestimmen -->'

KOPF = {
    'de': ('Kundenstimmen zu dieser Tour', 'Echte Rückmeldungen von Gästen, die diese Tour mit uns gemacht haben.'),
    'en': ('Guest reviews of this tour', 'Real feedback from guests who took this tour with us.'),
    'ro': ('Recenzii ale oaspeților despre această excursie', 'Păreri reale de la oaspeții care au făcut această excursie cu noi.'),
    'fr': ('Avis de nos hôtes sur cette excursion', 'Retours réels de clients qui ont fait cette excursion avec nous.'),
    'nl': ('Gastenbeoordelingen over deze excursie', 'Echte reacties van gasten die deze excursie met ons maakten.'),
    'pl': ('Opinie gości o tej wycieczce', 'Prawdziwe opinie gości, którzy byli na tej wycieczce z nami.'),
    'sv': ('Gästomdömen om den här utflykten', 'Riktiga omdömen från gäster som gjort utflykten med oss.'),
    'hu': ('Vendégvélemények erről a túráról', 'Valódi visszajelzések vendégektől, akik velünk járták ezt a túrát.'),
}

# Tour-Schluessel -> Worte, die im Seitennamen (Slug) vorkommen
SLUG = {
    'luxor': ('luxor', 'luksor', 'louxor'),
    'orange-bay': ('orange-bay', 'orangebay', 'orange-bayre'),
    'kairo': ('kairo', 'cairo', 'caire', 'kair', 'pyramidenausflug'),
    'delfin': ('delfin', 'dolphin', 'dauphin', 'dolfijn', 'delfines', 'delfinok'),
    'el-gouna': ('el-gouna', 'elgouna'),
    'sharm-el-naga': ('sharm-el-naga', 'sharmelnaga'),
    'quad-makadi': ('quad-makadi', 'makadi-quad', 'atv-makadi', 'quad-makadi-bay', 'quad-safari-makadi',
                    'quad-ausflug-makadi', 'quad-ab-makadi'),
}

# Tour-Schluessel -> Worte, die im Zitat vorkommen muessen
IM_TEXT = {
    'luxor': ('luxor', 'louxor', 'luksor', 'luxorban', 'luksorban'),
    'orange-bay': ('orange bay', 'orange-bay', 'orange bayre', 'orange bayt'),
    'kairo': ('kairo', 'cairo', 'caïro', 'kairó', 'kairze', 'cair'),
    'delfin': ('delphin', 'dolphin', 'dauphin', 'dolfijn', 'delfin', 'delfines', 'delfinok', 'delfine'),
    'el-gouna': ('el gouna', 'elgouna', 'el gounába', 'el gouna-i'),
    'sharm-el-naga': ('sharm el naga', 'sharm-el-naga', 'sharm el naga-i'),
    'quad-makadi': ('quad', 'quads', 'atv', 'buggy'),
}

# Seiten, die trotz Schluesselwort keine Tour dieser Art sind
AUS = {
    'luxor-ausfluege-hurghada', 'mehrtagestouren-hurghada', 'sonnenfinsternis-2027-luxor',
    'sonnenfinsternis-2027-luxor-reiseablauf', 'nilkreuzfahrten-hurghada', 'wuestensafaris-hurghada',
    'makadi-bay', 'makadi-bay-ausfluege', 'cleopatra-luxury-resort-makadi-bay-ausfluege',
    'transfer-makadi-bay', 'quad-touren-hurghada', 'luxor-2-tage',
}

# Mehrtaegige Reisen, Pakete und verwandte Touren: dort beschreibt ein Zitat
# ueber einen Tagesausflug die Tour nicht. Bleiben ohne Block.
AUS_PAT = re.compile(
    r'((\d+|zwei|drei|vier|f\w+nf|sechs|sieben|acht|neun|zehn|tva|tre|fyra|fem|sex|sju|atta|nio|tio'
    r'|doua|trei|patru|cinci|sapte|opt|deux|trois|quatre|cinq|dwa|trzy|cztery|piec|ket|harom|negy|ot)'
    r'-?(tage|dagar|days|dni|dana|nocy|naechte|nuits|natten|notti|dage))'
    r'|nilkreuz|nilkryss|nil-cruise|nil-cruises|croisiere|crucero|rejs|nilreise|nile-cruise'
    r'|paket|pachet|paquet|pakket|ballon|balon|balloon|sonnenfinsternis|eclipse|katamaran|catamaran'
    r'|privat-boot|private-boot|privatboot|privates-boot|speedboot-4|privat-hajo|prywatna-lodz'
    r'|transfer|flughafen|flygplats|repuloteri|airport|visa', re.I)


def div_ende(s, start):
    """Index direkt hinter dem </div>, das das <div ...> an start schliesst."""
    i, tiefe = start, 0
    muster = re.compile(r'<div\b|</div>')
    while True:
        m = muster.search(s, i)
        if not m:
            return None
        if m.group(0) == '</div>':
            tiefe -= 1
            if tiefe == 0:
                return m.end()
        else:
            tiefe += 1
        i = m.end()


def lang_von(s):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', s)
    return m.group(1).lower()[:2] if m else 'de'


def texte(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\u201e', '').replace('\u201c', '').replace('\u00ab', '').replace('\u00bb', '').strip()


def pool_bauen():
    """Alle echten Zitate im Baum: Schluessel = Wortlaut ohne Anfuehrungszeichen."""
    pool = {}
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        s = open(f, encoding='utf-8', errors='replace').read()
        L = lang_von(s)
        # 1. review-card
        for m in re.finditer(r'<figure class="review-card[^"]*">\s*(?:<p class="review-stars">.*?</p>\s*)?<blockquote><p>(.*?)</p></blockquote>\s*<figcaption class="review-name">(.*?)</figcaption>', s, re.S):
            q = texte(m.group(1))
            n = texte(m.group(2))
            if len(q) < 40:
                continue
            pool.setdefault(q[:80], {'lang': {}, 'name': {}})
            pool[q[:80]]['lang'][L] = m.group(1).strip()
            pool[q[:80]]['name'][L] = n
        # 2. Gaesteblock (section class="gs")
        for m in re.finditer(r'<section class="gs">.*?<blockquote>(.*?)<cite>(.*?)</cite></blockquote>', s, re.S):
            q = texte(m.group(1))
            if len(q) < 40:
                continue
            key = q[:80]
            pool.setdefault(key, {'lang': {}, 'name': {}})
            pool[key]['lang'].setdefault(L, m.group(1).strip())
            pool[key]['name'].setdefault(L, texte(m.group(2)))
    return pool


def touren(zitat):
    t = zitat.lower()
    out = []
    for key, worte in IM_TEXT.items():
        if any(w in t for w in worte):
            out.append(key)
    return out


# Tour-Schluessel -> Muster im Slug, das eine andere Tour bezeichnet
VERBOTEN = {
    'el-gouna': re.compile(r'quad|buggy|katamaran|catamaran|speedboot|schnorchel'),
    'luxor': re.compile(r'ballon|balon'),
    'kairo': re.compile(r'(-flug|-flyg|-avion|avionul|mit-flug)'),
    'orange-bay': re.compile(r'quad|buggy'),
    'sharm-el-naga': re.compile(r'quad|buggy'),
    'quad-makadi': re.compile(r'buggy'),
}


def seiten_tour(slug):
    out = []
    for key, worte in SLUG.items():
        if any(w in slug for w in worte):
            out.append(key)
    return out


def block(bau, lang):
    kopf, intro = KOPF.get(lang, KOPF['de'])
    teile = [MARK_AN, '<div class="card reviews" id="kundenstimmen">', '<h2>%s</h2>' % kopf,
             '<p class="reviews-intro">%s</p>' % intro, '<div class="review-grid">']
    for z in bau:
        teile.append('<figure class="review-card">')
        teile.append('<blockquote><p>%s</p></blockquote>' % z['text'])
        teile.append('<figcaption class="review-name">%s</figcaption>' % z['name'])
        teile.append('</figure>')
    teile += ['</div>', '</div>', MARK_AUS]
    return '\n'.join(teile)


def main():
    pool = pool_bauen()
    # Zitate nach Tour und Sprache sortieren
    nach_tour = {}
    for key, d in pool.items():
        for t in touren(key):
            for L, txt in d['lang'].items():
                nach_tour.setdefault((t, L), []).append({'text': txt, 'name': d['name'].get(L, 'Gast')})
    # je Tour und Sprache hoechstens drei, laengste zuerst (aussagekraeftiger)
    for k in nach_tour:
        nach_tour[k].sort(key=lambda z: -len(z['text']))
        nach_tour[k] = nach_tour[k][:3]

    gesetzt = 0
    ohne = []
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('hotels/') or f.startswith('en/hotels/'):
            continue
        s = open(f, encoding='utf-8', errors='replace').read()
        orig = s
        if 'buchung.js' not in s:
            continue
        # eigener Block aus einem frueheren Lauf: rausnehmen und neu setzen
        if MARK_AN in s:
            s = re.sub(r'\s*' + re.escape(MARK_AN) + r'.*?' + re.escape(MARK_AUS) + r'\s*', '', s, flags=re.S)
        if 'review-card' in s or 'class="gs"' in s:
            continue
        slug = os.path.basename(f)[:-5]
        if slug in AUS or AUS_PAT.search(slug):
            continue
        keys = [k for k in seiten_tour(slug)
                if not (k in VERBOTEN and VERBOTEN[k].search(slug))]
        if not keys:
            continue
        L = lang_von(s)
        bau = []
        for k in keys:
            bau += nach_tour.get((k, L), [])
        if not bau:
            ohne.append((f, '/'.join(keys), L))
            continue
        # doppelte Zitate raus: gleicher Gast, gleicher Wortlaut oder fast gleicher
        # Wortlaut (in manchen Sprachen steht dasselbe Zitat unter zwei Namen)
        eindeutig, namen = [], set()
        for z in bau:
            n = z['name'].split('·')[0].strip().lower()
            if n in namen:
                continue
            if any(difflib.SequenceMatcher(None, z['text'][:160], y['text'][:160]).ratio() > 0.8
                   for y in eindeutig):
                continue
            namen.add(n)
            eindeutig.append(z)
        neu = s
        if 'reviews.css' not in neu:
            neu = re.sub(r'(<link rel="stylesheet" href="/brand\.css\?v=[^"]+">)',
                         r'\1\n<link rel="stylesheet" href="/reviews.css?v=20261230">', neu, count=1)
        b = '\n' + block(eindeutig[:2], L) + '\n'
        hero = neu.find('<div class="card hero')
        if hero > 0 and div_ende(neu, hero):
            e = div_ende(neu, hero)
            neu = neu[:e] + b + neu[e:]
        elif '<!-- buchung:v3 -->' in neu:
            neu = neu.replace('<!-- buchung:v3 -->', b + '<!-- buchung:v3 -->', 1)
        elif '<div class="card booking-request"' in neu:
            i = neu.find('<div class="card booking-request"')
            neu = neu[:i] + b + neu[i:]
        else:
            continue
        if neu != orig:
            gesetzt += 1
            print(('GESCHRIEBEN ' if APPLY else 'PLAN '), f, '->', '/'.join(keys), L,
                  '| Zitate:', len(eindeutig[:2]), [z['name'] for z in eindeutig[:2]])
            if APPLY:
                open(f, 'w', encoding='utf-8').write(neu)
    print('---')
    print('Seiten mit neuem Stimmenblock:', gesetzt)
    print('Seiten mit Tour-Bezug, aber ohne Zitat in dieser Sprache:', len(ohne))
    for f, k, L in ohne:
        print('   ohne Zitat:', f, k, L)


if __name__ == '__main__':
    main()
