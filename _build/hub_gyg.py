# Haengt die sieben neuen GYG-Seiten in die beiden Boots-Hubs:
# Vergleichstabelle (nur die vier Bootsprodukte), Tourkarten (alle sieben)
# und ItemList im JSON-LD. Idempotent: was schon verlinkt ist, bleibt unberuehrt.
import re, os, html
from urllib.parse import quote

HUB = {'de': 'bootstouren-inseln-hurghada.html', 'en': 'en/boat-trips-hurghada.html'}
WA = {'de': '201026134719', 'en': '201281758065'}

# slug_de, slug_en, Bild (Ordner, Basis), Badge de/en, Preis de/en, Dauer de/en,
# Titel de/en, zwei Highlights de/en
SEITEN = [
 ('6-inseln-schnellboot-hurghada', 'en/6-islands-speedboat-hurghada',
  ('white-island-hurghada', 'white-island-sandbank-spit-1600'),
  ('Hoteltransfer', 'Hotel transfer'), ('ab 40 \u20ac pro Person', 'from 40 \u20ac per person'),
  ('8 Std', 'approx. 8 hrs'), ('6 Inseln Hurghada mit dem Schnellboot', 'Six islands in Hurghada by speedboat'),
  (['Drei Schnorchelstopps am Riff', 'Sechs Inseln an einem Tag'], ['Three snorkelling stops at the reef', 'Six islands in one day'])),
 ('sonnenuntergang-yachtfahrt-hurghada', 'en/sunset-yacht-cruise-hurghada',
  ('katamaran-el-gouna', 'hero'),
  ('Hoteltransfer', 'Hotel transfer'), ('ab 24 \u20ac pro Person', 'from 24 \u20ac per person'),
  ('3 Std', 'approx. 3 hrs'), ('Sonnenuntergangs-Yachtfahrt Hurghada', 'Sunset yacht cruise Hurghada'),
  (['Schnorchelstopp am Riff', 'Fish and Chips an Bord'], ['Snorkelling stop at the reef', 'Fish and chips on board'])),
 ('nefertari-bootsfahrt-hurghada', 'en/nefertari-boat-trip-hurghada',
  ('glasbodenboot-hurghada', 'glasbodenboot-hurghada-fenster-gaeste-hero'),
  ('Hoteltransfer', 'Hotel transfer'), ('ab 75 \u20ac pro Person', 'from 75 \u20ac per person'),
  ('4 bis 5 Std', 'approx. 4 to 5 hrs'), ('Nefertari Bootsfahrt Hurghada', 'Nefertari boat trip Hurghada'),
  (['Unterwasserdeck am Riff', '3-G\u00e4nge-Men\u00fc an Bord'], ['Underwater deck at the reef', 'Three-course menu on board'])),
 ('quad-el-gouna', 'en/quad-el-gouna',
  ('quad-safari-hurghada', 'quad-gaeste-wueste-weitshot'),
  ('Hoteltransfer', 'Hotel transfer'), ('ab 120 \u20ac pro Person', 'from 120 \u20ac per person'),
  ('1 bis 2 Std', 'approx. 1 to 2 hrs'), ('Quad und MX Bike El Gouna', 'Quad and MX bike El Gouna'),
  (['Eigene Offroad-Strecke', 'Strecken f\u00fcr Anf\u00e4nger und Profis'], ['Dedicated off-road track', 'Tracks for beginners and experienced riders'])),
 ('kamelritt-hurghada', 'en/camel-ride-hurghada',
  ('kamelritt-marsa-alam', 'kamel-tour-hurghada-kamelreiter-strand-hero'),
  ('Hoteltransfer', 'Hotel transfer'), ('ab 24 \u20ac pro Person', 'from 24 \u20ac per person'),
  ('ca. 2 Std', 'approx. 2 hrs'), ('Kamelritt Hurghada', 'Camel ride Hurghada'),
  (['Eine Stunde durch W\u00fcste und Strand', 'Auch f\u00fcr Kinder geeignet'], ['An hour through desert and beach', 'Suitable for children too'])),
 ('beduine-fuer-einen-tag-hurghada', 'en/bedouin-for-a-day-hurghada',
  ('wuestensafaris-hurghada', 'gaeste-beduinentuch-wueste'),
  ('Hoteltransfer', 'Hotel transfer'), ('ab 30 \u20ac pro Person', 'from 30 \u20ac per person'),
  ('5,5 Std', 'approx. 5.5 hrs'), ('Beduine f\u00fcr einen Tag', 'Bedouin for a day'),
  (['Handwerk, Henna und Brotbacken', 'Sternbeobachtung mit Teleskopen'], ['Crafts, henna and bread baking', 'Stargazing through telescopes'])),
 ('wassersport-twister-hurghada', 'en/water-sports-twister-hurghada',
  ('speedboot-tour-hurghada', 'speedboot-hurghada-yacht-tuerkises-wasser'),
  ('Treffpunkt Strand', 'Beach meeting point'), ('Preis auf Anfrage', 'Price on request'),
  ('30 Min bis 3,5 Std', '30 min to 3.5 hrs'), ('Wassersport Hurghada: Banane, Tubing, Twister', 'Water sports Hurghada: banana boat, tubing, twister'),
  (['Bananenboot, Tubing und Twister', 'Kombination mit Schnellboot m\u00f6glich'], ['Banana boat, tubing and twister', 'Combination with speedboat possible'])),
]

# Nur diese vier sind Bootstouren und gehoeren in die Vergleichstabelle.
# Spalten: Tour | Dauer | Gruppe oder privat | Preis | Mittagessen | Abholung
TABELLE = {
 'de': [
  ('6-inseln-schnellboot-hurghada', '6 Inseln Schnellboot', '8 Std', '\u2014', 'ab 40 \u20ac p. P.', '\u2014', 'Hotel'),
  ('sonnenuntergang-yachtfahrt-hurghada', 'Sonnenuntergangs-Yachtfahrt', '3 Std', '\u2014', 'ab 24 \u20ac p. P.', 'an Bord', 'Hotel'),
  ('nefertari-bootsfahrt-hurghada', 'Nefertari Bootsfahrt', '4\u20135 Std', '\u2014', '75 \u20ac p. P.', 'an Bord', 'Hotel'),
  ('wassersport-twister-hurghada', 'Wassersport Twister', '30 Min\u20133,5 Std', '\u2014', 'auf Anfrage', '\u2014', '\u2014'),
 ],
 'en': [
  ('en/6-islands-speedboat-hurghada', '6 islands speedboat', '8 hrs', '\u2014', 'from 40 \u20ac per person', '\u2014', 'Hotel'),
  ('en/sunset-yacht-cruise-hurghada', 'Sunset yacht cruise', '3 hrs', '\u2014', 'from 24 \u20ac per person', 'on board', 'Hotel'),
  ('en/nefertari-boat-trip-hurghada', 'Nefertari boat trip', '4\u20135 hrs', '\u2014', '75 \u20ac per person', 'on board', 'Hotel'),
  ('en/water-sports-twister-hurghada', 'Water sports twister', '30 min\u20133.5 hrs', '\u2014', 'on request', '\u2014', '\u2014'),
 ],
}
SPALTEN = {'de': ['Tour', 'Dauer', 'Gruppe oder privat', 'Preis', 'Mittagessen', 'Abholung'],
           'en': ['Trip', 'Duration', 'Group or private', 'Price', 'Lunch', 'Pick-up']}


def masse(pfad):
    try:
        from PIL import Image
        with Image.open(pfad) as im:
            return im.size
    except Exception:
        return (1200, 480)


def srcset(basis):
    b = '/images/%s/%s' % basis
    da = [w for w in (480, 720, 960) if os.path.exists(('%s-%d.webp' % (b, w)).lstrip('/'))]
    return b, ', '.join(['%s-%d.webp %dw' % (b, w, w) for w in da] + ['%s.webp 1200w' % b])


def karte_de(s):
    slug_de, slug_en, bild, badge, preis, dauer, titel, hl = s
    badge, preis, dauer, titel = badge[0], preis[0], dauer[0], titel[0]
    hl = hl[0]
    b, ss = srcset(bild)
    w, h = masse(('%s.webp' % b).lstrip('/'))
    return ('<div class="tcard-wrap"><a class="tcard" href="/%s.html">\n'
            '<picture><source srcset="%s" type="image/webp" sizes="(max-width: 700px) 340px, 480px">'
            '<img srcset="%s" sizes="(max-width: 700px) 340px, 480px" src="%s.webp" alt="%s" loading="lazy" width="%d" height="%d" decoding="async"></picture>\n'
            '<div class="tcard-b"><span class="tcard-badge">%s</span><h3>%s</h3><p>%s \u00b7 %s</p>'
            '<ul class="tcard-hl"><li>%s</li><li>%s</li></ul></div>\n</a>'
            '<a class="tcard-wa" href="https://wa.me/%s?text=%s" target="_blank" rel="nofollow noopener">'
            '<img decoding="async" loading="lazy" class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Unverbindlich anfragen</a></div>\n'
            ) % (slug_de, ss, ss, b, titel, w, h, badge, titel, preis, dauer, hl[0], hl[1],
                 WA['de'], 'Hallo%20T%C3%BCnnes%20Reisen%2C%20ich%20interessiere%20mich%20f%C3%BCr%3A%20' + quote(titel))


def karte_en(s):
    slug_de, slug_en, bild, badge, preis, dauer, titel, hl = s
    badge, preis, dauer, titel = badge[1], preis[1], dauer[1], titel[1]
    hl = hl[1]
    b, ss = srcset(bild)
    w, h = masse(('%s.webp' % b).lstrip('/'))
    return ('<a class="tcard" href="/%s.html"><picture><source srcset="%s" type="image/webp" sizes="(max-width: 700px) 340px, 480px">'
            '<img srcset="%s" sizes="(max-width: 700px) 340px, 480px" src="%s.webp" alt="%s" loading="lazy" width="%d" height="%d" decoding="async"></picture>'
            '<div class="tcard-b"><span class="tcard-badge">%s</span><h3>%s</h3><p>%s \u00b7 %s</p>'
            '<ul class="tcard-hl"><li>%s</li><li>%s</li></ul></div></a>\n'
            ) % (slug_en, ss, ss, b, titel, w, h, badge, titel, preis, dauer, hl[0], hl[1])


def tabelle(lang):
    aus = []
    for slug, name, dauer, gruppe, preis, mittag, abhol in TABELLE[lang]:
        sp = SPALTEN[lang]
        aus.append('<tr><td data-label="%s"><a href="/%s.html">%s</a></td><td data-label="%s">%s</td>'
                   '<td data-label="%s">%s</td><td data-label="%s">%s</td><td data-label="%s">%s</td>'
                   '<td data-label="%s">%s</td></tr>'
                   % (sp[0], slug, name, sp[1], dauer, sp[2], gruppe, sp[3], preis, sp[4], mittag, sp[5], abhol))
    return '\n'.join(aus) + '\n'


def itemlist(s, lang, anzahl_neu):
    """numberOfItems hochzaehlen und die neuen Seiten als ListItem anhaengen."""
    m = re.search(r'"numberOfItems": (\d+)', s)
    if not m:
        return s
    alt = int(m.group(1))
    s = s.replace('"numberOfItems": %d' % alt, '"numberOfItems": %d' % (alt + anzahl_neu), 1)
    pos = alt
    neu = []
    for x in SEITEN:
        pos += 1
        slug = x[0] if lang == 'de' else x[1]
        titel = x[6] if lang == 'de' else x[7]
        neu.append('{"@type": "ListItem", "position": %d, "name": %s, "url": "https://pyramidenreisen.eu/%s.html"}'
                   % (pos, __import__('json').dumps(titel, ensure_ascii=False), slug))
    # hinter dem letzten ListItem des ItemList einfuegen
    i = s.find('"itemListElement": [')
    j = s.find(']', i)
    return s[:j] + ', ' + ', '.join(neu) + s[j:]


def haupt():
    for lang, datei in HUB.items():
        s = open(datei, encoding='utf-8').read()
        offen = [x for x in SEITEN if ('/%s.html' % (x[0] if lang == 'de' else x[1])) not in s]
        if not offen:
            print(datei, 'unveraendert')
            continue
        # 1. Tabellenzeilen
        zeilen = tabelle(lang)
        s = s.replace('</tbody>', zeilen + '</tbody>', 1)
        # 2. Karten
        if lang == 'de':
            i = s.rfind('<div class="tcard-wrap">')
            ende = s.find('</div>', s.find('class="tcard-wa"', i)) + len('</div>')
            block = ''.join(karte_de(x) for x in SEITEN)
            s = s[:ende] + '\n' + block + s[ende:]
        else:
            i = s.rfind('<a class="tcard" href=')
            # Ende des letzten Kartenblocks: das schliessende </a> nach dem tcard-b
            j = s.find('</div></a>', i)
            ende = j + len('</div></a>')
            block = ''.join(karte_en(x) for x in SEITEN)
            s = s[:ende] + '\n' + block + s[ende:]
        # 3. ItemList
        s = itemlist(s, lang, len(SEITEN))
        open(datei, 'w', encoding='utf-8').write(s)
        print(datei, 'ergaenzt:', len(offen), 'Seiten')


if __name__ == '__main__':
    haupt()
