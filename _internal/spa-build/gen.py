# -*- coding: utf-8 -*-
# Baut die Spa-Sektion: Kategorieseite /hammam-massage-und-spa/ + vier Produktseiten.
# Kopf, CSS, Navigation, Footer und WhatsApp-Button werden aus der bestehenden
# Kategorieseite uebernommen, damit alles wie der Rest der Seite aussieht.
import re, os, json, urllib.parse

BASE = '/downloads/site-rollout'
SRC = os.path.join(BASE, 'hammam-massage-und-spa/index.html')
src = open(SRC, encoding='utf-8').read()

styles = re.findall(r'<style>.*?</style>', src, re.S)
assert len(styles) >= 2, 'CSS-Bloecke nicht gefunden'
CSS = '\n'.join(styles[:2])

brandbar = re.search(r'<div class="tr-brandbar">.*?</div>\n', src, re.S).group(0)
nav = re.search(r'<nav class="tr-nav">.*?</nav>\n', src, re.S).group(0)
footer = re.search(r'<footer class="tr-footer">.*?</footer>\n', src, re.S).group(0)
wa = re.search(r'<a\n href="https://wa\.me/201026134719\?text=[^"]*"\n class="whatsapp-button".*?</a>\n', src, re.S).group(0)
WA_SVG = re.search(r'<svg viewBox="0 0 32 32".*?</svg>', wa, re.S).group(0)

ORG = {
    "@type": "Organization",
    "@id": "https://pyramidenreisen.eu/#organization",
    "telephone": "+201026134719",
    "sameAs": [
        "https://www.youtube.com/@Hurghada.Marsa.Alam.Touren",
        "https://www.facebook.com/Hurghada.Marsa.Alam.Touren",
        "https://www.instagram.com/hurghada_marsa_alam_touren",
    ],
    "name": "Pyramiden Reisen24",
    "alternateName": "Tünnes Reisen",
    "url": "https://pyramidenreisen.eu/",
    "logo": {
        "@type": "ImageObject",
        "url": "https://pyramidenreisen.eu/images/brand/tuennes-reisen.png",
    },
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Sheraton Street",
        "addressLocality": "Hurghada",
        "addressRegion": "Red Sea Governorate",
        "postalCode": "84511",
        "addressCountry": "EG",
    },
}

IMG = '/images/hammam-massage-und-spa/'


def pic(name, alt, w, h, style='', lazy=True, cap=None):
    lazyattr = ' loading="lazy"' if lazy else ''
    sty = f' style="{style}"' if style else ''
    return (f'<picture><source srcset="{IMG}{name}.webp" type="image/webp">'
            f'<img src="{IMG}{name}.jpg" width="{w}" height="{h}"{sty}{lazyattr} decoding="async" alt="{alt}"></picture>')


def figure(name, alt, w, h, cap, style=''):
    return f'<figure>\n{pic(name, alt, w, h, style)}\n<figcaption>{cap}</figcaption>\n</figure>'


def wa_link(label):
    txt = urllib.parse.quote(f'Hallo Pyramiden Reisen, ich interessiere mich für die Tour "{label}".')
    return f'https://wa.me/201026134719?text={txt}'


def whatsapp_button(label):
    return wa.replace(re.search(r'https://wa\.me/201026134719\?text=[^"]*', wa).group(0), wa_link(label))


def head(title, desc, url, ld):
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<link rel="alternate" hreflang="de" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pyramiden Reisen24">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="de_DE">
{CSS}
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<link rel="stylesheet" href="/brand.css?v=20261216-social">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16.png">
<link rel="icon" type="image/png" sizes="48x48" href="/icons/favicon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/icons/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icons/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#023e8a">
</head>
<body>
{brandbar}
{nav}
'''


def breadcrumb(items):
    lis = ''.join(
        f'<li><a href="{href}">{label}</a></li>' if href else f'<li aria-current="page">{label}</li>'
        for label, href in items)
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'


def facts(items):
    cells = ''.join(f'<div class="fact"><b>{b}</b>{s}</div>' for b, s in items)
    style = ' style="grid-template-columns:repeat(auto-fit,minmax(120px,1fr))"' if len(items) > 4 else ''
    return f'<div class="facts"{style}>{cells}</div>'


def faq_block(qas, heading='Häufige Fragen'):
    out = [f'<div class="card faq">\n<h2>{heading}</h2>']
    for q, a in qas:
        out.append(f'<h3>{q}</h3>\n<p>{a}</p>')
    out.append('</div>')
    return '\n'.join(out)


def faq_ld(qas):
    return {
        "@type": "FAQPage",
        "@id": "#faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', a)}}
            for q, a in qas
        ],
    }


def breadcrumb_ld(items, url):
    return {
        "@type": "BreadcrumbList",
        "@id": url + '#breadcrumb',
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": re.sub(r'<[^>]+>', '', label),
             "item": ('https://pyramidenreisen.eu' + href) if href else url}
            for i, (label, href) in enumerate(items)
        ],
    }


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items):
    return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def dur_note(p):
    if not p.get('duration_note'):
        return ''
    return f'<p class="small" style="text-align:center;margin-top:10px">{p["duration_note"]}</p>'


def notes_section(p):
    if not p.get('notes'):
        return ''
    return ('<section>\n<h2 class="section-title">Gut zu wissen</h2>\n<div class="card">\n'
            + ul(p['notes']) + '\n</div>\n</section>\n')


def write(path, html):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(html)
    print('written', path, len(html), 'bytes')


SITE = 'https://pyramidenreisen.eu'
CAT_URL = SITE + '/hammam-massage-und-spa/'
CAT_LABEL = 'Hammam, Massage &amp; Spa'

TRANSFER_LINE = ("Die Fahrzeit zum Termin hängt von deinem Hotel ab, die genaue Abholzeit bekommst du bei der Buchung.")

PAYMENT = ('Bezahlt wird erst vor Ort nach der Anwendung, eine Vorauszahlung ist nicht nötig. '
           'Frag den Termin per WhatsApp an, täglich von 6:00 bis 22:00 Uhr.')

# ---------------------------------------------------------------- Produkte
PRODUCTS = [
    dict(
        slug='ganzkoerpermassage-sauna-dampfbad',
        name='Ganzkörpermassage, Sauna und Dampfbad',
        title='Ganzkörpermassage, Sauna und Dampfbad Hurghada ab 25 €',
        desc='Ganzkörpermassage mit Sauna und Dampfbad in Hurghada: 25 € für Erwachsene, 20 € für Kinder, zwei Stunden mit etwa einer Stunde Massage, mit Hotelabholung und Zahlung vor Ort.',
        facts=[('25 €', 'Erwachsene'), ('20 €', 'Kind'), ('2 Std.', 'Dauer'),
               ('Wellness', 'Tourtyp'), ('Hurghada', 'Standort')],
        hero=('massageraum-zwei-liegen',
              'Massageraum mit zwei Liegen, gefalteten Handtüchern und einem Wandbild mit stilisierten Figuren', 1200, 900),
        gallery=[figure('massageraum-orchideen', 'Massageraum mit zwei Liegen, rosa Handtüchern und einem Wandbild mit Orchideen und Steinen', 800, 600, 'Massageraum'),
                 figure('hammam-baenke-kuppel', 'Hammam mit Marmorbänken an den Wänden, einem runden Tisch mit Handtüchern und einer farbig beleuchteten Kuppel', 800, 600, 'Sauna- und Dampfbadbereich')],
        overview=('Zwei Stunden Wellness in Hurghada: eine Ganzkörpermassage, dazu Sauna und Dampfbad. '
                  'Die Anlage ist mit ägyptischen Wandbildern eingerichtet, die Abholung vom Hotel und der Rücktransfer sind inklusive, '
                  'und bezahlt wird erst vor Ort.'),
        highlights=['Ganzkörpermassage', 'Sauna und Dampfbad', 'Rund zwei Stunden Zeit für dich',
                    '25 € für Erwachsene, 20 € für Kinder', 'Hotelabholung und Rücktransfer inklusive',
                    'Alle Anwendungen von deutschsprachigen Experten'],
        steps=['Abholung vom Hotel.',
               'In der Anlage: Ganzkörpermassage, Sauna und Dampfbad, zusammen zwei Stunden.',
               'Rücktransfer zum Hotel.'],
        included=['Ganzkörpermassage', 'Sauna und Dampfbad', 'Hotelabholung und Rücktransfer', 'Deutschsprachiger Service'],
        excluded=['Zusätzliche Anwendungen, die du nicht gebucht hast', 'Trinkgeld (freiwillig)'],
        faqs=[('Was kostet die Ganzkörpermassage mit Sauna und Dampfbad?',
               '25 € für Erwachsene und 20 € für Kinder. Bezahlt wird erst vor Ort, eine Vorauszahlung ist nicht nötig.'),
              ('Wie lange dauert der Termin?', 'Zwei Stunden. Davon ist etwa eine Stunde Massage, die andere Stunde gehört Sauna, Dampfbad und dem Rest des Programms.'),
              ('Werde ich vom Hotel abgeholt?',
               'Ja, die Abholung vom Hotel und der Rücktransfer sind inklusive. Sag uns bei der Anfrage Hotel und Zimmernummer.'),
              ('Wann und wie bezahle ich?', 'Du bezahlst erst vor Ort. Eine Vorauszahlung ist nicht nötig.'),
              ('Wie erreiche ich euch?',
               'Per WhatsApp, täglich von 6:00 bis 22:00 Uhr. Termin, Personenzahl und Hotel genügen für die Anfrage.')],
        duration_note='Zwei Stunden: etwa eine Stunde Massage und etwa eine Stunde für Sauna, Dampfbad und den Rest des Programms.',
        price_ld=25,
        price_line='25 € Erwachsene, 20 € Kind, 2 Std.',
    ),
    dict(
        slug='cleopatra-plus-massage',
        name='Cleopatra PLUS Programm und Ganzkörpermassage',
        title='Cleopatra PLUS Programm und Massage Hurghada ab 40 €',
        desc='Cleopatra PLUS Programm mit Ganzkörpermassage in Hurghada: Hamam, Sauna, Dampfbad, Whirlpool und Ganzkörpermassage, 40 € für Erwachsene, 20 € für Kinder, zwei Stunden mit etwa einer Stunde Massage, mit Hotelabholung und Zahlung vor Ort.',
        facts=[('40 €', 'Erwachsene'), ('20 €', 'Kind'), ('2 Std.', 'Dauer'),
               ('Wellness', 'Tourtyp'), ('Hurghada', 'Standort')],
        hero=('hammam-marmortisch',
              'Hammam mit rundem Marmortisch in der Mitte, Blütenkranz und einer Kuppel mit Himmelsmotiv', 800, 1012),
        gallery=[figure('spa-suite-whirlpool', 'Spa-Suite mit Whirlpool, zwei Massageliegen und einem Wandbild mit aufgeschichteten Steinen', 800, 600, 'Whirlpool'),
                 figure('massageraum-orchideen', 'Massageraum mit zwei Liegen, rosa Handtüchern und einem Wandbild mit Orchideen und Steinen', 800, 600, 'Massageraum')],
        overview=('Das Cleopatra PLUS Programm ist ein Wellness-Tag mit Hamam, Sauna, Dampfbad, Whirlpool und '
                  'einer Ganzkörpermassage am Ende. Die Abholung vom Hotel und der Rücktransfer sind inklusive, '
                  'bezahlt wird erst vor Ort.'),
        highlights=['Flexibler Abholservice vom Hotel',
                    'Einweisung ins Programm bei der Ankunft',
                    'Sauna',
                    'Dampfbad',
                    'Whirlpool (Jacuzzi)',
                    'Luxuriöses türkisches Hamam',
                    'Peeling mit Schaum- und Seifenmassage',
                    'Ganzkörperpeeling mit Kokosnuss und Gesichtsmaske',
                    'Erholsame Pause vor der Massage',
                    'Ganzkörpermassage'],
        steps=['Abholung am Hotel.',
               'Ankunft im Spa: Armband als Zugang zu allen Bereichen, Einweisung ins Programm.',
               'Handtücher und Schlüssel für die private Umkleidekabine.',
               'Sauna.',
               'Dampfbad.',
               'Kurze Pause im Whirlpool (Jacuzzi).',
               'Türkisches Hamam: Ganzkörperpeeling mit Kokosnuss oder Schokolade, danach Schaum- und Seifenmassage, danach Gesichtsmaske.',
               'Erholsame Pause.',
               'Ganzkörpermassage.',
               'Rücktransfer zum Hotel.'],
        included=['Transport mit klimatisiertem Fahrzeug',
                  'Sauna',
                  'Whirlpool (Jacuzzi)',
                  'Dampfbad',
                  'Ganzkörpermassage'],
        excluded=['Trinkgeld',
                  'Persönliche Ausgaben',
                  'Alles, was nicht in der Beschreibung genannt ist'],
        notes=['Badesachen und Handtücher mitbringen.',
               'Geld für persönliche Ausgaben einplanen.',
               'Schmuck und Wertsachen im Safe im Hotel lassen.'],
        faqs=[('Was kostet das Cleopatra PLUS Programm mit Massage?',
               '40 € für Erwachsene und 20 € für Kinder. Bezahlt wird erst vor Ort, eine Vorauszahlung ist nicht nötig.'),
              ('Wie lange dauert der Termin?', 'Zwei Stunden. Davon ist etwa eine Stunde Massage, die andere Stunde gehört Hamam, Sauna, Dampfbad, Jacuzzi und dem Rest des Programms.'),
              ('Was ist im Cleopatra PLUS Programm enthalten?',
               'Sauna, Dampfbad, Whirlpool, türkisches Hamam mit Ganzkörperpeeling und Schaum- und Seifenmassage, '
               'Gesichtsmaske, eine Pause und am Ende die Ganzkörpermassage.'),
              ('Werde ich vom Hotel abgeholt?',
               'Ja, die Abholung vom Hotel und der Rücktransfer sind inklusive. Sag uns bei der Anfrage Hotel und Zimmernummer.'),
              ('Was soll ich mitbringen?',
               'Badesachen und Handtücher. Schmuck und Wertsachen lässt du besser im Safe im Hotel.'),
              ('Wann und wie bezahle ich?', 'Du bezahlst erst vor Ort. Eine Vorauszahlung ist nicht nötig.'),
              ('Wie erreiche ich euch?',
               'Per WhatsApp, täglich von 6:00 bis 22:00 Uhr. Termin, Personenzahl und Hotel genügen für die Anfrage.')],
        duration_note='Zwei Stunden: etwa eine Stunde Massage und etwa eine Stunde für Hamam, Sauna, Dampfbad, Jacuzzi und den Rest des Programms.',
        price_ld=40,
        price_line='40 € Erwachsene, 20 € Kind, 2 Std.',
    ),
    dict(
        slug='vip-komplettpaket-wellness-spa',
        name='VIP-Komplettpaket Wellness und Spa',
        title='VIP-Komplettpaket Wellness und Spa Hurghada ab 60 €',
        desc='Privates VIP-Komplettpaket Wellness und Spa in Hurghada: private Sauna, türkisches Bad mit Peeling, Jacuzzi und Ganzkörpermassage, 60 € für Erwachsene, 30 € für Kinder, zwei Stunden mit etwa einer Stunde Massage.',
        facts=[('60 €', 'Erwachsene'), ('30 €', 'Kind'), ('2 Std.', 'Dauer'),
               ('Privat', 'Tourtyp'), ('Hurghada', 'Standort')],
        hero=('spa-suite-whirlpool',
              'Spa-Suite mit Whirlpool, zwei Massageliegen und einem Wandbild mit aufgeschichteten Steinen', 800, 600),
        gallery=[figure('spa-suite-liege', 'Whirlpool und Massageliege in der Spa-Suite, daneben ein Regal mit Pflegeprodukten', 800, 600, 'Privater Whirlpool'),
                 figure('hammam-baenke-kuppel', 'Hammam mit Marmorbänken an den Wänden, einem runden Tisch mit Handtüchern und einer farbig beleuchteten Kuppel', 800, 600, 'Privates türkisches Bad'),
                 figure('tuer-sultan-vip', 'Glastür mit dem Schild Sultan Vip und der Aufschrift A Turkish Bath', 800, 1068, 'Zugang zum türkischen Bad')],
        overview=('Das VIP-Komplettpaket ist die private Variante: Sauna, türkisches Bad, Jacuzzi und Ganzkörpermassage '
                  'im eigenen Raum, dazu Obst, Saft, Wasser und Kekse. Rund zwei Stunden, mit Hotelabholung und '
                  'Rücktransfer, bezahlt wird erst vor Ort.'),
        highlights=['Private Sauna', 'Privates türkisches Bad mit Kokos- oder Schoko-Peeling',
                    'Schaum- und Seifenmassage', 'Gesichtsmaske', 'Privater Jacuzzi',
                    'Ganzkörpermassage im privaten Raum', 'Obst, Saft, Wasser und Kekse',
                    '60 € für Erwachsene, 30 € für Kinder'],
        steps=['Abholung vom Hotel.',
               'Private Sauna.',
               'Privates türkisches Bad mit Kokos- oder Schoko-Peeling und Schaum- und Seifenmassage.',
               'Gesichtsmaske.',
               'Privater Jacuzzi.',
               'Ganzkörpermassage im privaten Raum.',
               'Obst, Saft, Wasser und Kekse.',
               'Rücktransfer zum Hotel.'],
        included=['Private Sauna', 'Privates türkisches Bad mit Kokos- oder Schoko-Peeling',
                  'Schaum- und Seifenmassage', 'Gesichtsmaske', 'Privater Jacuzzi',
                  'Ganzkörpermassage im privaten Raum', 'Obst, Saft, Wasser und Kekse',
                  'Hotelabholung und Rücktransfer', 'Deutschsprachiger Service'],
        excluded=['Zusätzliche Anwendungen, die du nicht gebucht hast', 'Trinkgeld (freiwillig)'],
        faqs=[('Was kostet das VIP-Komplettpaket?',
               '60 € für Erwachsene und 30 € für Kinder. Bezahlt wird erst vor Ort, eine Vorauszahlung ist nicht nötig.'),
              ('Wie lange dauert das Paket?', 'Zwei Stunden. Davon ist etwa eine Stunde Massage, die andere Stunde gehört Sauna, Hamam, Jacuzzi und dem Rest des Programms.'),
              ('Ist das Paket privat?',
               'Ja. Sauna, türkisches Bad, Jacuzzi und Massage finden im privaten Raum statt.'),
              ('Werde ich vom Hotel abgeholt?',
               'Ja, die Abholung vom Hotel und der Rücktransfer sind inklusive. Sag uns bei der Anfrage Hotel und Zimmernummer.'),
              ('Wann und wie bezahle ich?', 'Du bezahlst erst vor Ort. Eine Vorauszahlung ist nicht nötig.'),
              ('Wie erreiche ich euch?',
               'Per WhatsApp, täglich von 6:00 bis 22:00 Uhr. Termin, Personenzahl und Hotel genügen für die Anfrage.')],
        duration_note='Zwei Stunden: etwa eine Stunde Massage und etwa eine Stunde für Sauna, Hamam, Jacuzzi und den Rest des Programms.',
        price_ld=60,
        price_line='60 € Erwachsene, 30 € Kind, 2 Std.',
    ),
    dict(
        slug='kindermassage',
        name='Massage für Kinder bis 12 Jahre',
        title='Massage für Kinder in Hurghada: 25 €, 45 Minuten',
        desc='Massage für Kinder bis 12 Jahre in Hurghada: rund 45 Minuten Massage, Hin- und Rücktransfer vom Hotel inklusive, Handtücher gestellt, 25 € pro Kind. Bezahlt wird erst vor Ort.',
        facts=[('25 €', 'pro Kind'), ('ca. 1 Std.', 'Dauer'), ('Massage', 'Tourtyp'),
               ('Hurghada', 'Standort'), ('Hotel', 'Abholung inklusive')],
        hero=('massageraum-orchideen',
              'Massageraum mit zwei Liegen, rosa Handtüchern und einem Wandbild mit Orchideen und Steinen', 800, 600),
        gallery=[figure('massageraum-zwei-liegen', 'Massageraum mit zwei Liegen, gefalteten Handtüchern und einem Wandbild mit stilisierten Figuren', 1200, 900, 'Massageraum')],
        overview=('Eine Massage für Kinder bis 12 Jahre, die auf Kinder abgestimmt ist: rund 45 Minuten Massage, '
                  'mit Ankunft und Transfer etwa eine Stunde. Abholung und Rückfahrt zum Hotel sind inklusive, '
                  'Handtücher bekommt das Kind vor Ort, bezahlt wird erst dort.'),
        highlights=['Hin- und Rücktransfer vom Hotel',
                    'Garderobe oder Schließfach für die persönlichen Sachen',
                    'Einweisung ins Programm bei der Ankunft',
                    'Vollständige Massage für das Kind, rund 45 Minuten',
                    'Handtücher werden gestellt',
                    '25 € pro Kind'],
        steps=['Abholung am Hotel.',
               'Ankunft im Spa: Einweisung und ein Schließfach für die persönlichen Sachen.',
               'Massage für das Kind, rund 45 Minuten.',
               'Rücktransfer zum Hotel.'],
        included=['Hin- und Rücktransfer vom Hotel', 'Handtücher', 'Vollständige Massage für das Kind'],
        excluded=['Trinkgeld', 'Persönliche Ausgaben'],
        notes=['Geld für persönliche Ausgaben einplanen.',
               'Schmuck und Wertsachen im Safe im Hotel lassen.'],
        faqs=[('Was kostet die Massage für Kinder?', '25 € pro Kind. Bezahlt wird erst vor Ort.'),
              ('Bis zu welchem Alter?', 'Die Massage ist für Kinder bis 12 Jahre.'),
              ('Wie lange dauert die Massage?',
               'Die Massage dauert rund 45 Minuten, mit Ankunft und Transfer ist es etwa eine Stunde.'),
              ('Ist der Transfer inklusive?',
               'Ja, Hin- und Rücktransfer vom Hotel sind inklusive. Sag uns bei der Anfrage Hotel und Zimmernummer.'),
              ('Wann und wie bezahle ich?', 'Du bezahlst erst vor Ort. Eine Vorauszahlung ist nicht nötig.'),
              ('Wie erreiche ich euch?',
               'Per WhatsApp, täglich von 6:00 bis 22:00 Uhr. Termin, Personenzahl und Hotel genügen für die Anfrage.')],
        price_ld=25,
        price_line='25 € pro Kind, ca. 1 Std.',
    ),
]

# ------------------------------------------------------- Produktseiten
for p in PRODUCTS:
    url = f'{CAT_URL}{p["slug"]}/'
    crumbs = [('Startseite', '/'), (CAT_LABEL, '/hammam-massage-und-spa/'), (p['name'], None)]
    others = [q for q in PRODUCTS if q['slug'] != p['slug']]
    related = ''.join(
        f'<li><a href="/hammam-massage-und-spa/{q["slug"]}/">{q["name"]}</a> – {q["price_line"]}</li>'
        for q in others)
    ld = {"@context": "https://schema.org", "@graph": [
        ORG,
        breadcrumb_ld(crumbs, url),
        {"@type": "Service", "@id": url + '#service', "name": p['name'], "url": url,
         "description": p['desc'], "provider": {"@id": "https://pyramidenreisen.eu/#organization"},
         "areaServed": {"@type": "City", "name": "Hurghada"},
         "offers": {"@type": "Offer", "price": p['price_ld'], "priceCurrency": "EUR"}},
        dict(faq_ld(p['faqs']), **{"@id": url + '#faq'}),
    ]}
    hero_alt, hero_name, hw, hh = p['hero'][1], p['hero'][0], p['hero'][2], p['hero'][3]
    html = head(p['title'], p['desc'], url, ld)
    html += f'''<div class="container">
{breadcrumb(crumbs)}
<h1>{p['name']}</h1>
<p>Deutschsprachiger Service – Hotelabholung – Keine Vorauszahlung</p>
<picture><source srcset="{IMG}{hero_name}.webp" type="image/webp"><img src="{IMG}{hero_name}.jpg" width="{hw}" height="{hh}" style="max-width:760px;width:100%;height:auto;display:block;margin:14px auto 0;border-radius:12px" decoding="async" alt="{hero_alt}"></picture>
{facts(p['facts'])}
{dur_note(p)}
<div class="cta-box"><a class="cta-wa" href="{wa_link(p['name'])}" target="_blank" rel="noopener noreferrer">Jetzt per WhatsApp anfragen</a></div>
<p class="small" style="text-align:center;margin-top:10px">{TRANSFER_LINE}</p>
</div>

<section>
<h2 class="section-title">Bilder: {p['name']}</h2>
<div class="card">
<div class="gallery">
{chr(10).join(p['gallery'])}
</div>
</div>
</section>

<section>
<h2 class="section-title">Überblick</h2>
<div class="card">
<p>{p['overview']}</p>
</div>
</section>

<section>
<h2 class="section-title">Highlights</h2>
<div class="card">
{ul(p['highlights'])}
</div>
</section>

<section>
<h2 class="section-title">Ablauf</h2>
<div class="card">
{ol(p['steps'])}
</div>
</section>

<section>
<h2 class="section-title">Im Preis inbegriffen</h2>
<div class="card">
{ul(p['included'])}
</div>
</section>

<section>
<h2 class="section-title">Nicht inbegriffen</h2>
<div class="card">
{ul(p['excluded'])}
</div>
</section>

{notes_section(p)}

<section>
<h2 class="section-title">Bezahlung</h2>
<div class="card">
<p>{PAYMENT}</p>
</div>
</section>

<section>
{faq_block(p['faqs'])}
</section>

<section>
<h2 class="section-title">Das passt auch dazu</h2>
<div class="card">
<p>Alle Programme findest du auf der Seite <a href="/hammam-massage-und-spa/">{CAT_LABEL}</a>.</p>
<ul>{related}</ul>
</div>
</section>

{whatsapp_button(p['name'])}
{footer}</body>
</html>
'''
    write(f'hammam-massage-und-spa/{p["slug"]}/index.html', html)

# ------------------------------------------------------- Kategorieseite
cat_crumbs = [('Startseite', '/'), ('Alle Touren', '/touren-hurghafen.html'), (CAT_LABEL, None)]
cat_crumbs[1] = ('Alle Touren', '/touren-hurghada.html')

cards = ''
for p in PRODUCTS:
    facts_line = p['price_line']
    cards += f'''<div class="card">
<h3><a href="/hammam-massage-und-spa/{p['slug']}/">{p['name']}</a></h3>
<p class="small">{facts_line}</p>
<p>{p['overview']}</p>
<p><a class="button" href="/hammam-massage-und-spa/{p['slug']}/">Zum Programm</a></p>
</div>
'''

cat_faqs = [
    ('Was kostet Hammam, Massage und Spa in Hurghada?',
     'Die Ganzkörpermassage mit Sauna und Dampfbad kostet 25 € für Erwachsene und 20 € für Kinder, '
     'das Cleopatra PLUS Programm 40 € und 20 €, das private VIP-Komplettpaket 60 € und 30 €, '
     'die Massage für Kinder bis 12 Jahre 25 €. Bezahlt wird erst vor Ort, eine Vorauszahlung ist nicht nötig.'),
    ('Werde ich vom Hotel abgeholt?',
     'Ja, die Abholung vom Hotel und der Rücktransfer sind inklusive. Sag uns bei der Anfrage Hotel und Zimmernummer.'),
    ('Wann und wie bezahle ich?', 'Du bezahlst erst vor Ort. Eine Vorauszahlung ist nicht nötig.'),
    ('Wie erreiche ich euch?',
     'Per WhatsApp, täglich von 6:00 bis 22:00 Uhr. Termin, Personenzahl und Hotel genügen für die Anfrage.'),
    ('Ist der Service deutschsprachig?',
     'Ja, alle Anwendungen werden von deutschsprachigen Experten durchgeführt.'),
    ('Kann ich nur die Massage buchen?',
     'Ja. Die Ganzkörpermassage mit Sauna und Dampfbad, das Cleopatra PLUS Programm, das VIP-Komplettpaket und die '
     'Kindermassage sind vier eigene Programme. Sag uns bei der Anfrage, welches du möchtest.'),
]

cat_ld = {"@context": "https://schema.org", "@graph": [
    ORG,
    {"@type": "WebSite", "@id": "https://pyramidenreisen.eu/#website",
     "url": "https://pyramidenreisen.eu/", "name": "Tünnes Reisen", "inLanguage": "de"},
    breadcrumb_ld(cat_crumbs, CAT_URL),
    {"@type": "Service", "@id": CAT_URL + '#service', "name": "Hammam, Massage & Spa in Hurghada",
     "url": CAT_URL,
     "description": 'Hammam, Massage und Spa in Hurghada: Ganzkörpermassage mit Sauna und Dampfbad, Cleopatra PLUS Programm, '
                    'privates VIP-Komplettpaket und Kindermassage, ab 25 €, mit Hotelabholung und Zahlung vor Ort.',
     "provider": {"@id": "https://pyramidenreisen.eu/#organization"},
     "areaServed": {"@type": "City", "name": "Hurghada"}},
    dict(faq_ld(cat_faqs), **{"@id": CAT_URL + '#faq'}),
]}

cat_title = 'Hammam, Massage & Spa Hurghada ab 25 €'
cat_desc = ('Hammam, Massage und Spa in Hurghada: vier Programme ab 25 €, mit Hotelabholung und Zahlung vor Ort. '
            'Ganzkörpermassage, Sauna, Dampfbad, Cleopatra PLUS Programm und ein privates VIP-Paket.')

cat = head(cat_title, cat_desc, CAT_URL, cat_ld)
cat += f'''<div class="container">
{breadcrumb(cat_crumbs)}
<h1>Hammam, Massage &amp; Spa in Hurghada</h1>
<p>Deutschsprachiger Service – Hotelabholung – Keine Vorauszahlung</p>
<picture><source srcset="{IMG}empfang-lounge-lampen.webp" type="image/webp"><img src="{IMG}empfang-lounge-lampen.jpg" width="1200" height="900" style="max-width:760px;width:100%;height:auto;display:block;margin:14px auto 0;border-radius:12px" decoding="async" alt="Empfangsbereich mit schwarzen Sofas, Wandnischen mit bunten Lampen und einer bemalten Wand"></picture>
{facts([('ab 25 €', 'pro Person'), ('4 Programme', 'zur Auswahl'), ('Hotel', 'Abholung inklusive'), ('0 €', 'Vorauszahlung')])}
<div class="cta-box"><a class="cta-wa" href="{wa_link('Hammam, Massage & Spa')}" target="_blank" rel="noopener noreferrer">Jetzt per WhatsApp anfragen</a></div>
<p class="small" style="text-align:center;margin-top:10px">{TRANSFER_LINE}</p>
</div>

<section>
<h2 class="section-title">Details zum Erlebnis</h2>
<div class="card">
<p>Vier Programme in einer Anlage in Hurghada: eine Ganzkörpermassage mit Sauna und Dampfbad, das Cleopatra PLUS Programm, ein privates VIP-Komplettpaket und eine Massage für Kinder. Die Abholung vom Hotel und der Rücktransfer sind inklusive, bezahlt wird erst vor Ort.</p>
<div class="gallery">
{figure('eingang-kuppel-goettin', 'Eingangshalle mit bemalter Kuppel, einem Wandbild einer geflügelten ägyptischen Göttin vor Pyramiden und Sphinx und Regalen mit Pflegeprodukten links und rechts', 1200, 1600, 'Eingangshalle', 'aspect-ratio:auto;height:auto')}
{figure('tuer-sultan-vip', 'Glastür mit dem Schild Sultan Vip und der Aufschrift A Turkish Bath', 800, 1068, 'Zugang zum Hammam', 'aspect-ratio:auto;height:auto')}
</div>
</div>
</section>

<section>
<h2 class="section-title">Die vier Programme</h2>
{cards}
</section>

<section>
<h2 class="section-title">Bilder: Hammam &amp; Spa</h2>
<div class="card">
<div class="gallery">
{figure('hammam-marmortisch', 'Hammam mit rundem Marmortisch in der Mitte, Blütenkranz und einer Kuppel mit Himmelsmotiv', 800, 1012, 'Hammam')}
{figure('massageraum-zwei-liegen', 'Massageraum mit zwei Liegen, gefalteten Handtüchern und einem Wandbild mit stilisierten Figuren', 1200, 900, 'Massageraum')}
{figure('spa-suite-whirlpool', 'Spa-Suite mit Whirlpool, zwei Massageliegen und einem Wandbild mit aufgeschichteten Steinen', 800, 600, 'Spa-Suite mit Whirlpool')}
{figure('hammam-baenke-kuppel', 'Hammam mit Marmorbänken an den Wänden, einem runden Tisch mit Handtüchern und einer farbig beleuchteten Kuppel', 800, 600, 'Hammam mit Marmorbänken')}
{figure('massageraum-orchideen', 'Massageraum mit zwei Liegen, rosa Handtüchern und einem Wandbild mit Orchideen und Steinen', 800, 600, 'Massageraum')}
{figure('spa-suite-liege', 'Whirlpool und Massageliege in der Spa-Suite, daneben ein Regal mit Pflegeprodukten', 800, 600, 'Whirlpool und Massageliege')}
</div>
</div>
</section>

<section>
{faq_block(cat_faqs)}
</section>

<section>
<h2 class="section-title">Bezahlung</h2>
<div class="card">
<p>{PAYMENT}</p>
</div>
</section>

{whatsapp_button('Hammam, Massage & Spa')}
{footer}</body>
</html>
'''
write('hammam-massage-und-spa/index.html', cat)
