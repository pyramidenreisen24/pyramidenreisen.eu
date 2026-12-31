#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Magazin-Frontend fuer /ratgeber/ und die sieben Sprachversionen.

Baut aus den vorhandenen Artikeldateien (JSON-LD: headline, description,
datePublished, image) eine datierte, kategorisierte Uebersicht: neueste zuerst,
Themen-Chips, Monatsgruppen, Themenindex, Redaktionskasten.

Aufruf im Repo-Wurzelverzeichnis:  python3 _build/magazin.py [--check]

Der Generator ist wiederholbar: er liest die bestehende Indexseite, behaelt
Kopf, Navigation, Footer und Sprachleiste unveraendert und ersetzt nur
<title>, Description, Open-Graph-Titel, das JSON-LD und den <main>-Inhalt.
Alle internen Links, die die alte Uebersicht ausserhalb des Artikelordners
setzte, bleiben als "Weitere Seiten" erhalten.
"""
import json
import os
import re
import subprocess
import sys
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
BASE = 'https://pyramidenreisen.eu'
ORG_NAME = 'Tünnes Reisen by Pyramiden Reisen EU'
ORG_LEGAL = 'Pyramiden Reisen EU'

CATS = ['inseln', 'wueste', 'reiten', 'spa', 'kultur', 'planung']

# Zuordnung ueber den deutschen Slug (die Sprachfassungen werden ueber ihr
# hreflang="de" auf denselben Slug zurueckgefuehrt).
CAT_MAP = {
    # Bootstouren & Inseln
    'hurghada-inseln-vergleich-2027': 'inseln',
    'orange-bay-oder-mahmya-2027': 'inseln',
    'privates-speedboot-oder-gruppenboot-2027': 'inseln',
    'riff-ohne-nass-zu-werden-2027': 'inseln',
    'delfine-in-hurghada-2027': 'inseln',
    'schnorcheln-in-hurghada-2027': 'inseln',
    'was-kostet-inseltour-hurghada-2027': 'inseln',
    'inseltour-mit-kindern-hurghada-2027': 'inseln',
    'white-island-hurghada-sandbank': 'inseln',
    'white-island-abu-mingar-gezeiten': 'inseln',
    'white-island-packliste-sandbank': 'inseln',
    'schnorchelstopps-inseltour-2027': 'inseln',
    'makadi-bay-riff-schnorcheln': 'inseln',
    'abu-dabbab-schildkroeten-dugong': 'inseln',
    # Wueste & Safari
    'wuestentour-hurghada-quad-buggy-jeep': 'wueste',
    'quad-tour-hurghada-kleidung': 'wueste',
    'buggy-oder-quad-hurghada': 'wueste',
    # Reiten
    'reiten-hurghada-strand-oder-wueste': 'reiten',
    'reiten-fuer-anfaenger-hurghada': 'reiten',
    'reiten-kleidung-hurghada': 'reiten',
    # Hammam, Massage & Wellness
    'hammam-hurghada-ablauf': 'spa',
    'hammam-massage-mit-kindern-hurghada': 'spa',
    # Kultur & Ausfluege
    'kairo-ab-hurghada-flug-oder-bus': 'kultur',
    'sonnenfinsternis-2027-luxor-tagesablauf': 'kultur',
    'sonnenfinsternis-2027-luxor-beste-plaetze': 'kultur',
    'nilkreuzfahrt-oder-landreise': 'kultur',
    'sehenswuerdigkeiten-marsa-alam': 'kultur',
    'was-kostet-was-marsa-alam': 'kultur',
    # Reiseplanung & Preise
    'beste-reisezeit-hurghada-2027': 'planung',
    'ist-hurghada-sicher': 'planung',
    'hurghada-anreise-visum-2027': 'planung',
    'steckdosen-aegypten-adapter': 'planung',
    'ausfluege-hurghada-preise-2027': 'planung',
    'hotel-reiseleitung-oder-online-buchen': 'planung',
    'ramadan-in-aegypten-2027': 'planung',
}

# Rueckfall fuer neue Artikel ohne Eintrag in CAT_MAP: Stichwort im deutschen Slug.
CAT_KEYWORDS = [
    ('spa', ['hammam', 'massage', 'spa', 'wellness']),
    ('wueste', ['quad', 'buggy', 'wueste', 'safari', 'jeep', 'kamel']),
    ('reiten', ['reiten', 'pferd', 'ritt']),
    ('inseln', ['insel', 'boot', 'schnorchel', 'tauch', 'riff', 'delfin',
                'white-island', 'strand', 'speedboot', 'mahmya', 'orange-bay']),
    ('kultur', ['kairo', 'luxor', 'nil', 'tempel', 'museum', 'sonnenfinsternis',
                'pyramide', 'kultur', 'geschichte']),
]


def guess_cat(slug):
    for cat, words in CAT_KEYWORDS:
        for w in words:
            if w in slug:
                return cat
    return None


MONTHS = {
    'de': ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli',
           'August', 'September', 'Oktober', 'November', 'Dezember'],
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July',
           'August', 'September', 'October', 'November', 'December'],
    'fr': ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet',
           'août', 'septembre', 'octobre', 'novembre', 'décembre'],
    'hu': ['január', 'február', 'március', 'április', 'május', 'június',
           'július', 'augusztus', 'szeptember', 'október', 'november', 'december'],
    'nl': ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli',
           'augustus', 'september', 'oktober', 'november', 'december'],
    'pl': ['styczeń', 'luty', 'marzec', 'kwiecień', 'maj', 'czerwiec', 'lipiec',
           'sierpień', 'wrzesień', 'październik', 'listopad', 'grudzień'],
    'ro': ['ianuarie', 'februarie', 'martie', 'aprilie', 'mai', 'iunie',
           'iulie', 'august', 'septembrie', 'octombrie', 'noiembrie', 'decembrie'],
    'sv': ['januari', 'februari', 'mars', 'april', 'maj', 'juni', 'juli',
           'augusti', 'september', 'oktober', 'november', 'december'],
}
MONTHS_GENITIVE_PL = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja',
                      'czerwca', 'lipca', 'sierpnia', 'września', 'października',
                      'listopada', 'grudnia']

CAT_LABELS = {
    'de': {'inseln': 'Bootstouren & Inseln', 'wueste': 'Wüste & Safari',
           'reiten': 'Reiten', 'spa': 'Hammam, Massage & Wellness',
           'kultur': 'Kultur & Ausflüge', 'planung': 'Reiseplanung & Preise'},
    'en': {'inseln': 'Boat trips & islands', 'wueste': 'Desert & safari',
           'reiten': 'Horse riding', 'spa': 'Hammam, massage & spa',
           'kultur': 'Culture & day trips', 'planung': 'Planning & prices'},
    'fr': {'inseln': 'Bateau et îles', 'wueste': 'Désert et safari',
           'reiten': 'Équitation', 'spa': 'Hammam, massage et spa',
           'kultur': 'Culture et excursions', 'planung': 'Préparer et prix'},
    'hu': {'inseln': 'Hajó és szigetek', 'wueste': 'Sivatag és szafari',
           'reiten': 'Lovaglás', 'spa': 'Hammam, masszázs és wellness',
           'kultur': 'Kultúra és kirándulások', 'planung': 'Tervezés és árak'},
    'nl': {'inseln': 'Boot en eilanden', 'wueste': 'Woestijn en safari',
           'reiten': 'Paardrijden', 'spa': 'Hammam, massage en wellness',
           'kultur': 'Cultuur en excursies', 'planung': 'Planning en prijzen'},
    'pl': {'inseln': 'Łódź i wyspy', 'wueste': 'Pustynia i safari',
           'reiten': 'Jazda konna', 'spa': 'Hammam, masaż i spa',
           'kultur': 'Kultura i wycieczki', 'planung': 'Planowanie i ceny'},
    'ro': {'inseln': 'Barcă și insule', 'wueste': 'Deșert și safari',
           'reiten': 'Călărie', 'spa': 'Hammam, masaj și spa',
           'kultur': 'Cultură și excursii', 'planung': 'Planificare și prețuri'},
    'sv': {'inseln': 'Båt och öar', 'wueste': 'Öken och safari',
           'reiten': 'Ridning', 'spa': 'Hammam, massage och spa',
           'kultur': 'Kultur och utflykter', 'planung': 'Planering och priser'},
}

STRINGS = {
    'de': dict(
        title='Magazin &amp; Ratgeber Hurghada 2027: jeden Tag ein neuer Artikel',
        desc='Das Magazin zu Hurghada und Marsa Alam: neue Artikel zu Inseln, Wüste, '
             'Reiten, Hammam und Preisen, jeder mit dem Preis und dem Ablauf der Tour.',
        h1='Ratgeber &amp; Magazin: Hurghada Ausflüge 2027',
        lead='Hier stehen die längeren Antworten. Jeder Artikel nimmt sich eine Frage '
             'vor, die vor der Buchung bleibt: welche Insel, welcher Wüstentag, wie der '
             'Tag abläuft und was im Preis steckt. Jeden Tag kommt ein neuer Artikel '
             'dazu, in allen Sprachen der Seite.',
        updated='Stand', articles='Artikel', latest='Neueste Artikel', topics='Themen',
        all='Alle Artikel', by_topic='Nach Thema', read='Lesezeit', unit='Min.',
        author_h='Wer schreibt das Magazin',
        author_p='Die Artikel schreibt die Redaktion von Pyramiden Reisen EU in '
                 'Hurghada. Jeder Text beantwortet eine Frage, die vor der Buchung '
                 'bleibt, und nennt den Preis und den Ablauf der Tour, um die es geht.',
        more='Weitere Seiten', more_p='Ratgeber und Übersichten, die nicht im '
             'Artikelarchiv liegen.', latest_kicker='Neu'),
    'en': dict(
        title='Magazine &amp; guides Hurghada 2027: a new article every day',
        desc='The magazine for Hurghada and Marsa Alam: new articles on islands, desert, '
             'horse riding, hammam and prices, each with the price and the day of the trip.',
        h1='Guides &amp; magazine: Hurghada trips 2027',
        lead='The longer answers live here. Each article takes one question that stays '
             'open before you book: which island, which desert day, how the day runs and '
             'what the price covers. A new article is added every day, in every language '
             'of the site.',
        updated='Updated', articles='articles', latest='Latest articles', topics='Topics',
        all='All articles', by_topic='By topic', read='Reading time', unit='min',
        author_h='Who writes this magazine',
        author_p='The articles are written by the editorial team of Pyramiden Reisen EU '
                 'in Hurghada. Each one answers a question that stays open before you '
                 'book, and names the price and the day of the trip it is about.',
        more='More pages', more_p='Guides and overviews that sit outside the article archive.',
        latest_kicker='New'),
    'fr': dict(
        title='Magazine et guides Hurghada 2027 : un nouvel article chaque jour',
        desc="Le magazine de Hurghada et Marsa Alam : de nouveaux articles sur les îles, "
             "le désert, l'équitation, le hammam et les prix, avec le prix et le déroulé "
             "de l'excursion.",
        h1='Guides et magazine : excursions à Hurghada 2027',
        lead="Les réponses longues sont ici. Chaque article traite une question qui reste "
             "ouverte avant la réservation : quelle île, quelle journée dans le désert, "
             "comment se déroule la journée et ce que le prix comprend. Un nouvel article "
             "paraît chaque jour, dans toutes les langues du site.",
        updated='Mis à jour', articles='articles', latest='Derniers articles', topics='Thèmes',
        all='Tous les articles', by_topic='Par thème', read='Temps de lecture', unit='min',
        author_h='Qui écrit ce magazine',
        author_p="Les articles sont écrits par la rédaction de Pyramiden Reisen EU à "
                 "Hurghada. Chaque texte répond à une question qui reste ouverte avant la "
                 "réservation et indique le prix et le déroulé de l'excursion concernée.",
        more='Autres pages', more_p="Guides et pages d'ensemble hors des archives.",
        latest_kicker='Nouveau'),
    'hu': dict(
        title='Magazin és útmutatók Hurghada 2027: minden nap új cikk',
        desc='A Hurghada és Marsa Alam magazinja: új cikkek a szigetekről, a sivatagról, '
             'a lovaglásról, a hammamról és az árakról, mindig az út árával és menetével.',
        h1='Útmutatók és magazin: hurghadai kirándulások 2027',
        lead='Itt vannak a hosszabb válaszok. Minden cikk egy kérdést jár körül, ami a '
             'foglalás előtt nyitva marad: melyik sziget, melyik sivatagi nap, hogyan '
             'telik a nap, és mi van az árban. Naponta jelenik meg új cikk, a webhely '
             'minden nyelvén.',
        updated='Frissítve', articles='cikk', latest='Legújabb cikkek', topics='Témák',
        all='Minden cikk', by_topic='Téma szerint', read='Olvasási idő', unit='perc',
        author_h='Ki írja a magazint',
        author_p='A cikkeket a hurghadai Pyramiden Reisen EU szerkesztősége írja. Minden '
                 'szöveg egy foglalás előtti kérdésre válaszol, és megadja az érintett út '
                 'árát és menetét.',
        more='További oldalak', more_p='Útmutatók és áttekintések a cikkarchívumon kívül.',
        latest_kicker='Új'),
    'nl': dict(
        title='Magazine en gidsen Hurghada 2027: elke dag een nieuw artikel',
        desc='Het magazine over Hurghada en Marsa Alam: nieuwe artikelen over eilanden, '
             'woestijn, paardrijden, hammam en prijzen, met de prijs en het verloop van '
             'de excursie.',
        h1='Gidsen en magazine: excursies in Hurghada 2027',
        lead='De langere antwoorden staan hier. Elk artikel pakt één vraag op die vóór het '
             'boeken openblijft: welk eiland, welke woestijndag, hoe de dag verloopt en wat '
             'de prijs bevat. Elke dag komt er een nieuw artikel bij, in alle talen van de site.',
        updated='Bijgewerkt', articles='artikelen', latest='Nieuwste artikelen', topics="Thema's",
        all='Alle artikelen', by_topic='Per thema', read='Leestijd', unit='min',
        author_h='Wie schrijft dit magazine',
        author_p='De artikelen worden geschreven door de redactie van Pyramiden Reisen EU '
                 'in Hurghada. Elk artikel beantwoordt een vraag die vóór het boeken '
                 'openblijft en noemt de prijs en het verloop van de excursie.',
        more="Meer pagina's", more_p='Gidsen en overzichten buiten het artikelarchief.',
        latest_kicker='Nieuw'),
    'pl': dict(
        title='Magazyn i poradniki Hurghada 2027: nowy artykuł każdego dnia',
        desc='Magazyn o Hurghadzie i Marsa Alam: nowe artykuły o wyspach, pustyni, jazdzie '
             'konnej, hammamie i cenach, zawsze z ceną i przebiegiem wycieczki.',
        h1='Poradniki i magazyn: wycieczki w Hurghadzie 2027',
        lead='Tutaj są dłuższe odpowiedzi. Każdy artykuł bierze jedno pytanie, które '
             'zostaje otwarte przed rezerwacją: która wyspa, który dzień na pustyni, jak '
             'wygląda dzień i co zawiera cena. Codziennie dochodzi nowy artykuł, we '
             'wszystkich językach strony.',
        updated='Aktualizacja', articles='artykułów', latest='Najnowsze artykuły',
        topics='Tematy', all='Wszystkie artykuły', by_topic='Według tematu',
        read='Czas czytania', unit='min',
        author_h='Kto pisze ten magazyn',
        author_p='Artykuły pisze redakcja Pyramiden Reisen EU w Hurghadzie. Każdy tekst '
                 'odpowiada na pytanie, które zostaje otwarte przed rezerwacją, i podaje '
                 'cenę oraz przebieg wycieczki.',
        more='Więcej stron', more_p='Poradniki i przeglądy poza archiwum artykułów.',
        latest_kicker='Nowe'),
    'ro': dict(
        title='Magazin și ghiduri Hurghada 2027: un articol nou în fiecare zi',
        desc='Magazinul pentru Hurghada și Marsa Alam: articole noi despre insule, deșert, '
             'călărie, hammam și prețuri, mereu cu prețul și desfășurarea excursiei.',
        h1='Ghiduri și magazin: excursii în Hurghada 2027',
        lead='Aici stau răspunsurile lungi. Fiecare articol ia o întrebare care rămâne '
             'deschisă înainte de rezervare: ce insulă, ce zi în deșert, cum se desfășoară '
             'ziua și ce include prețul. În fiecare zi apare un articol nou, în toate '
             'limbile site-ului.',
        updated='Actualizat', articles='articole', latest='Cele mai noi articole',
        topics='Teme', all='Toate articolele', by_topic='După temă', read='Timp de citire',
        unit='min',
        author_h='Cine scrie magazinul',
        author_p='Articolele sunt scrise de redacția Pyramiden Reisen EU din Hurghada. '
                 'Fiecare text răspunde la o întrebare care rămâne deschisă înainte de '
                 'rezervare și spune prețul și desfășurarea excursiei.',
        more='Alte pagini', more_p='Ghiduri și prezentări din afara arhivei de articole.',
        latest_kicker='Nou'),
    'sv': dict(
        title='Magasin och guider Hurghada 2027: en ny artikel varje dag',
        desc='Magasinet för Hurghada och Marsa Alam: nya artiklar om öar, öken, ridning, '
             'hammam och priser, alltid med priset och hur utflykten går till.',
        h1='Guider och magasin: utflykter i Hurghada 2027',
        lead='Här finns de längre svaren. Varje artikel tar en fråga som står öppen före '
             'bokningen: vilken ö, vilken dag i öknen, hur dagen går till och vad priset '
             'innehåller. Varje dag kommer en ny artikel, på alla sajtens språk.',
        updated='Uppdaterad', articles='artiklar', latest='Senaste artiklarna',
        topics='Ämnen', all='Alla artiklar', by_topic='Efter ämne', read='Lästid',
        unit='min',
        author_h='Vem skriver magasinet',
        author_p='Artiklarna skrivs av redaktionen på Pyramiden Reisen EU i Hurghada. '
                 'Varje text svarar på en fråga som står öppen före bokningen och anger '
                 'priset och hur utflykten går till.',
        more='Fler sidor', more_p='Guider och översikter utanför artikelarkivet.',
        latest_kicker='Ny'),
}

LANGS = [
    dict(code='de', dir='ratgeber', index='ratgeber/index.html', prefix='', locale='de-DE'),
    dict(code='en', dir='en/guides', index='en/guides/index.html', prefix='en', locale='en-GB'),
    dict(code='fr', dir='fr/guides', index='fr/guides/index.html', prefix='fr', locale='fr-FR'),
    dict(code='hu', dir='hu/utmutatok', index='hu/utmutatok/index.html', prefix='hu', locale='hu-HU'),
    dict(code='nl', dir='nl/gidsen', index='nl/gidsen/index.html', prefix='nl', locale='nl-NL'),
    dict(code='pl', dir='pl/poradniki', index='pl/poradniki/index.html', prefix='pl', locale='pl-PL'),
    dict(code='ro', dir='ro/ghiduri', index='ro/ghiduri/index.html', prefix='ro', locale='ro-RO'),
    dict(code='sv', dir='sv/guider', index='sv/guider/index.html', prefix='sv', locale='sv-SE'),
]

CSS = """
/* ---- Magazin-Frontend (erzeugt von _build/magazin.py) ---- */
.mag-lead{font-size:16.5px;line-height:1.62;color:#26404f;margin:0}
.mag-meta{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;color:#5a7a8c;margin:12px 0 0}
.mag-meta b{color:#023e8a}
h2.mag-h{font-size:21px;line-height:1.3;color:#023e8a;margin:0 0 10px}
.mag-sec{margin-top:26px}
.mag-feat{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}
.mag-card{display:flex;flex-direction:column;background:#fff;border:1px solid #dbe8f1;
 border-radius:12px;overflow:hidden;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.05)}
.mag-card:hover{border-color:#9ec9e2}
.mag-card img{width:100%;height:142px;object-fit:cover;display:block}
.mag-card-in{padding:12px 14px 14px;display:flex;flex-direction:column;gap:6px}
.mag-card b{color:#023e8a;font-size:15.5px;line-height:1.36}
.mag-card .mag-teaser{color:#4D6875;font-size:13px;line-height:1.5}
.mag-kick{display:inline-flex;flex-wrap:wrap;align-items:center;gap:4px 8px;font-size:12px;color:#5a7a8c}
.mag-small{font-size:12px;color:#5a7a8c;gap:4px 6px}
.mag-small time{white-space:nowrap}
.mag-small span::before{content:"·";margin-right:6px;color:#9fb6c2}
.mag-cat{display:inline-block;background:#e8f4fb;color:#023e8a;font-size:12px;font-weight:700;
 padding:3px 9px;border-radius:20px}
.mag-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0}
.mag-chip{display:inline-block;background:#fff;border:1px solid #dbe8f1;border-radius:20px;
 padding:7px 13px;font-size:13.5px;font-weight:600;color:#023e8a;text-decoration:none}
.mag-chip:hover{border-color:#9ec9e2}
.mag-chip em{font-style:normal;font-weight:600;color:#5a7a8c;margin-left:5px}
.mag-month{font-size:12.5px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;
 color:#5a7a8c;margin:20px 0 2px}
.mag-item{display:grid;grid-template-columns:112px 1fr;gap:16px;padding:13px 0;
 border-top:1px solid #e2edf4}
.mag-month + .mag-item{border-top:0}
.mag-when{font-size:12.5px;color:#5a7a8c;line-height:1.45}
.mag-when span{display:block}
.mag-body h3{margin:0 0 4px;font-size:16.5px;line-height:1.35}
.mag-body h3 a{color:#023e8a;text-decoration:none}
.mag-body h3 a:hover{text-decoration:underline}
.mag-body p{margin:0;color:#4D6875;font-size:13.5px;line-height:1.55}
.mag-body .mag-cat{margin-bottom:6px}
.mag-cols{column-count:2;column-gap:30px}
.mag-topic{break-inside:avoid;border-top:1px solid #e2edf4;padding:12px 0 6px}
.mag-topic:first-child{border-top:0;padding-top:0}
.mag-topic h3{margin:0 0 6px;font-size:16px;color:#023e8a}
.mag-topic ul{list-style:none;margin:0;padding:0}
.mag-topic li{display:flex;gap:9px;font-size:13.5px;line-height:1.45;padding:3px 0}
.mag-topic li a{color:#26404f;text-decoration:none}
.mag-topic li a:hover{text-decoration:underline;color:#023e8a}
.mag-topic li time{color:#8aa4b1;font-size:12px;white-space:nowrap;flex:0 0 auto}
.mag-author{border-left:5px solid #0077b6}
.mag-author p{margin:6px 0 0;font-size:14.5px;line-height:1.6;color:#26404f}
.mag-more{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mag-more a{display:block;background:#fff;border:1px solid #dbe8f1;border-radius:10px;
 padding:11px 13px;font-size:13.5px;color:#023e8a;text-decoration:none;line-height:1.4}
.mag-more a:hover{border-color:#9ec9e2}
@media(max-width:760px){
 .mag-feat{grid-template-columns:1fr}
 .mag-card img{height:170px}
 .mag-cols{column-count:1}
 .mag-more{grid-template-columns:1fr}
 .mag-item{grid-template-columns:1fr;gap:4px}
 .mag-when{display:flex;gap:10px}
 .mag-when span{display:inline}
}
"""


def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def attr(t):
    return esc(t).replace('"', '&quot;')


def fmt_date(lang, iso):
    y, m, d = [int(x) for x in iso.split('-')]
    name = MONTHS[lang][m - 1]
    if lang == 'de':
        return '%02d.%02d.%d' % (d, m, y)
    if lang == 'hu':
        return '%d. %s %d.' % (y, name, d)
    if lang == 'pl':
        return '%d %s %d' % (d, MONTHS_GENITIVE_PL[m - 1], y)
    return '%d %s %d' % (d, name, y)


def month_label(lang, iso):
    y, m = [int(x) for x in iso.split('-')[:2]]
    name = MONTHS[lang][m - 1]
    if lang == 'hu':
        return '%d. %s' % (y, name)
    return '%s %d' % (name, y)


def git_add_date(path):
    try:
        out = subprocess.run(
            ['git', 'log', '--diff-filter=A', '--format=%ad', '--date=short', '--', path],
            cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.strip().splitlines()
        if out:
            return out[-1]
    except Exception:
        pass
    return None


def word_count(html):
    body = html
    m = re.search(r'<main[^>]*>(.*)</main>', html, re.S)
    if m:
        body = m.group(1)
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', body, flags=re.S)
    body = re.sub(r'<[^>]+>', ' ', body)
    body = re.sub(r'&[a-z]+;', ' ', body)
    return len(body.split())


def read_article(path):
    html = open(path, encoding='utf-8').read()
    node = None
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            data = json.loads(m.group(1))
        except Exception:
            continue
        graph = data.get('@graph', [data]) if isinstance(data, dict) else data
        for g in graph:
            if isinstance(g, dict) and g.get('@type') in ('Article', 'BlogPosting', 'NewsArticle'):
                node = g
                break
        if node:
            break
    de = None
    mm = re.search(r'hreflang="de" href="([^"]+)"', html)
    if mm:
        de = mm.group(1).rstrip('/').rsplit('/', 1)[-1]
    words = word_count(html)
    return dict(html=html, node=node, de=de, words=words)


def collect(lang):
    d = os.path.join(ROOT, lang['dir'])
    out = []
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.html') or fn == 'index.html':
            continue
        path = os.path.join(d, fn)
        rel = os.path.join(lang['dir'], fn)
        art = read_article(path)
        node = art['node'] or {}
        iso = node.get('datePublished') or node.get('dateModified')
        if not iso:
            iso = git_add_date(rel)
            if not iso:
                iso = date.fromtimestamp(os.path.getmtime(path)).isoformat()
                print('  WARN kein Datum, nehme Dateizeit: %s' % rel)
            else:
                print('  HINWEIS Datum aus Git (kein datePublished): %s %s' % (rel, iso))
        iso = iso[:10]
        de_slug = (art['de'] or fn).replace('.html', '')
        cat = CAT_MAP.get(de_slug) or guess_cat(de_slug)
        if not cat:
            print('  WARN keine Kategorie fuer %s (de: %s) -> planung' % (rel, de_slug))
            cat = 'planung'
        headline = node.get('headline')
        if not headline:
            m = re.search(r'<h1[^>]*>(.*?)</h1>', art['html'], re.S)
            headline = re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else fn
        desc = node.get('description') or ''
        if not desc:
            md = re.search(r'<meta name="description" content="([^"]*)"', art['html'])
            if md:
                desc = md.group(1)
        img = node.get('image')
        if isinstance(img, dict):
            img = img.get('url')
        if isinstance(img, list):
            img = img[0] if img else None
            if isinstance(img, dict):
                img = img.get('url')
        img = prefer_webp(img)
        out.append(dict(
            file=rel, url='/%s' % rel.replace(os.sep, '/'), headline=headline,
            desc=desc, iso=iso, image=img, cat=cat,
            minutes=max(2, int(round(art['words'] / 200.0))),
        ))
    out.sort(key=lambda a: (a['iso'], a['headline']), reverse=True)
    return out


def prefer_webp(url):
    """Nimmt die .webp-Fassung, wenn sie neben der Datei liegt und kleiner ist.

    Der Artikel liefert im JSON-LD oft die .jpg-Fallback-Datei; fuer die Karte
    im Magazin ist die .webp-Fassung kleiner und wird von allen Browsern
    verstanden. Fehlt sie oder ist sie groesser, bleibt der Originalpfad.
    """
    if not url or not isinstance(url, str):
        return url
    m = re.match(r'https://pyramidenreisen\.eu(/images/[^?#]+\.(?:jpe?g|png))$', url)
    if not m:
        return url
    rel = m.group(1)
    src = os.path.join(ROOT, rel.lstrip('/'))
    webp = os.path.splitext(src)[0] + '.webp'
    if os.path.exists(src) and os.path.exists(webp) and os.path.getsize(webp) < os.path.getsize(src):
        return 'https://pyramidenreisen.eu' + os.path.splitext(rel)[0] + '.webp'
    return url


def first(pattern, text, flags=0):
    m = re.search(pattern, text, flags)
    return m


def extract_card(html, needle):
    """Gibt den <div class="card">-Block zurueck, der `needle` enthaelt."""
    idx = html.find(needle)
    if idx < 0:
        return None
    start = html.rfind('<div class="card"', 0, idx)
    if start < 0:
        return None
    depth = 0
    i = start
    for m in re.finditer(r'<div\b|</div>', html[start:]):
        if m.group(0) == '</div>':
            depth -= 1
            if depth == 0:
                return html[start:start + m.end()]
        else:
            depth += 1
    return None


def strip_tags(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'&amp;', '&', s)
    s = re.sub(r'&nbsp;', ' ', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()


def old_links(main_html, article_urls, skip, crumb_html=''):
    """Interne Links der alten Uebersicht, die nicht im Artikelarchiv liegen."""
    seen, out = set(), []
    for m in re.finditer(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', main_html, re.S):
        href, inner = m.group(1), m.group(2)
        if href.startswith('#') or href.startswith('http') or href in skip:
            continue
        if crumb_html and ('href="%s"' % href) in crumb_html:
            continue
        if href in article_urls or href in seen:
            continue
        if href.rstrip('/') + '/' in article_urls:
            continue
        label = ''
        b = re.search(r'<b>(.*?)</b>', inner, re.S)
        label = strip_tags(b.group(1) if b else inner)
        if not label:
            continue
        seen.add(href)
        out.append((href, label))
    return out


def build_main(lang, articles, old_main):
    s = STRINGS[lang['code']]
    cats = CAT_LABELS[lang['code']]
    by_cat = {c: [a for a in articles if a['cat'] == c] for c in CATS}
    latest = articles[:3]
    newest = articles[0]['iso'] if articles else date.today().isoformat()

    h = []
    h.append('<main id="main" class="container">')

    crumb = first(r'<nav class="breadcrumbs".*?</nav>', old_main, re.S)
    if crumb:
        h.append(crumb.group(0))

    h.append('<h1>%s</h1>' % s['h1'])

    h.append('<div class="card">')
    h.append('<p class="mag-lead">%s</p>' % esc(s['lead']))
    h.append('<p class="mag-meta"><span><b>%s</b> %s</span>'
             '<span><b>%d</b> %s</span></p>'
             % (esc(s['updated']), fmt_date(lang['code'], newest),
                len(articles), esc(s['articles'])))
    h.append('</div>')

    # Neueste Artikel
    h.append('<section class="mag-sec" id="neu"><h2 class="mag-h">%s</h2><div class="mag-feat">' % esc(s['latest']))
    for a in latest:
        h.append('<a class="mag-card" href="%s">' % attr(a['url']))
        if a['image']:
            h.append('<img src="%s" alt="%s" loading="lazy" width="640" height="360">'
                     % (attr(a['image']), attr(a['headline'])))
        h.append('<span class="mag-card-in">')
        h.append('<span class="mag-kick"><span class="mag-cat">%s</span></span>'
                 % esc(cats[a['cat']]))
        h.append('<b>%s</b>' % esc(a['headline']))
        if a['desc']:
            h.append('<span class="mag-teaser">%s</span>' % esc(a['desc']))
        h.append('<span class="mag-kick mag-small"><time datetime="%s">%s</time>'
                 '<span>%s %d %s</span></span>'
                 % (a['iso'], esc(fmt_date(lang['code'], a['iso'])),
                    esc(s['read']), a['minutes'], esc(s['unit'])))
        h.append('</span></a>')
    h.append('</div></section>')

    # Themen-Chips
    h.append('<section class="mag-sec" id="themen"><h2 class="mag-h">%s</h2><nav class="mag-chips" aria-label="%s">'
             % (esc(s['topics']), attr(s['topics'])))
    for c in CATS:
        if not by_cat[c]:
            continue
        h.append('<a class="mag-chip" href="#thema-%s">%s<em>%d</em></a>'
                 % (c, esc(cats[c]), len(by_cat[c])))
    h.append('</nav></section>')

    # Chronologisches Archiv, nach Monaten gruppiert
    h.append('<section class="mag-sec" id="archiv"><h2 class="mag-h">%s</h2>' % esc(s['all']))
    month = None
    for a in articles:
        mo = a['iso'][:7]
        if mo != month:
            month = mo
            h.append('<h3 class="mag-month">%s</h3>' % esc(month_label(lang['code'], a['iso'])))
        h.append('<article class="mag-item">')
        h.append('<div class="mag-when"><time datetime="%s">%s</time><span>%d %s</span></div>'
                 % (a['iso'], esc(fmt_date(lang['code'], a['iso'])), a['minutes'], esc(s['unit'])))
        h.append('<div class="mag-body"><span class="mag-cat">%s</span>' % esc(cats[a['cat']]))
        h.append('<h3><a href="%s">%s</a></h3>' % (attr(a['url']), esc(a['headline'])))
        if a['desc']:
            h.append('<p>%s</p>' % esc(a['desc']))
        h.append('</div></article>')
    h.append('</section>')

    # Themenindex
    h.append('<section class="mag-sec" id="themen-index"><h2 class="mag-h">%s</h2><div class="mag-cols">' % esc(s['by_topic']))
    for c in CATS:
        items = by_cat[c]
        if not items:
            continue
        h.append('<div class="mag-topic" id="thema-%s"><h3>%s</h3><ul>' % (c, esc(cats[c])))
        for a in items:
            h.append('<li><time datetime="%s">%s</time><a href="%s">%s</a></li>'
                     % (a['iso'], esc(fmt_date(lang['code'], a['iso'])), attr(a['url']),
                        esc(a['headline'])))
        h.append('</ul></div>')
    h.append('</div></section>')

    # Redaktion
    h.append('<section class="mag-sec card mag-author" id="redaktion"><h2 class="mag-h">%s</h2>'
             '<p>%s</p></section>' % (esc(s['author_h']), esc(s['author_p'])))

    # Bestehende CTA-Karte (Alle Touren) unveraendert uebernehmen
    cta = extract_card(old_main, 'class="button"')
    if cta:
        h.append(cta)

    # Uebrige interne Links der alten Uebersicht
    article_urls = {a['url'] for a in articles}
    skip = set()
    for m in re.finditer(r'<a class="button" href="([^"]+)"', old_main or ''):
        skip.add(m.group(1))
    crumb_html = first(r'<nav class="breadcrumbs".*?</nav>', old_main or '', re.S)
    links = old_links(old_main or '', article_urls, skip,
                      crumb_html.group(0) if crumb_html else '')
    if links:
        h.append('<section class="mag-sec card" id="weitere"><h2 class="mag-h">%s</h2>'
                 '<p class="mag-lead" style="font-size:14px">%s</p><div class="mag-more">'
                 % (esc(s['more']), esc(s['more_p'])))
        for href, label in links:
            h.append('<a href="%s">%s</a>' % (attr(href), esc(label)))
        h.append('</div></section>')

    h.append('</main>')
    return '\n'.join(h)


def build_jsonld(lang, articles, url, old_main=''):
    s = STRINGS[lang['code']]
    name = strip_tags(s['h1'])
    desc = strip_tags(s['desc'])
    org = {'@type': 'Organization', 'name': ORG_NAME, 'legalName': ORG_LEGAL,
           'url': BASE + '/'}
    posts = []
    for a in articles:
        p = {
            '@type': 'BlogPosting',
            '@id': BASE + a['url'] + '#article',
            'headline': a['headline'],
            'url': BASE + a['url'],
            'datePublished': a['iso'],
            'inLanguage': lang['locale'],
            'author': org,
            'publisher': org,
        }
        if a['desc']:
            p['description'] = a['desc']
        if a['image']:
            p['image'] = a['image']
        posts.append(p)
    blog = {
        '@type': 'Blog',
        '@id': url + '#blog',
        'name': name,
        'description': desc,
        'url': url,
        'inLanguage': lang['locale'],
        'author': org,
        'publisher': org,
        'blogPost': posts,
    }
    home = 'Home'
    mh = first(r'<nav class="breadcrumbs".*?</nav>', old_main or '', re.S)
    if mh:
        ml = first(r'<li><a[^>]*>(.*?)</a></li>', mh.group(0), re.S)
        if ml:
            home = strip_tags(ml.group(1))
    crumbs = {
        '@type': 'BreadcrumbList',
        '@id': url + '#breadcrumb',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': home, 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': strip_tags(s['h1']), 'item': url},
        ],
    }
    return json.dumps({'@context': 'https://schema.org', '@graph': [blog, crumbs]},
                      ensure_ascii=False, indent=1)


def process(lang, check=False):
    path = os.path.join(ROOT, lang['index'])
    html = open(path, encoding='utf-8').read()
    m = re.search(r'<main id="main"[^>]*>.*?</main>', html, re.S)
    if not m:
        print('FEHLER: kein <main> in %s' % lang['index'])
        return False
    old_main = m.group(0)
    articles = collect(lang)
    if not articles:
        print('FEHLER: keine Artikel in %s' % lang['dir'])
        return False

    s = STRINGS[lang['code']]
    url = BASE + '/' + lang['dir'] + '/'
    new_main = build_main(lang, articles, old_main)
    new_ld = '<script type="application/ld+json">%s</script>' % build_jsonld(lang, articles, url, old_main)

    out = html
    # <main> ersetzen
    out = out[:m.start()] + new_main + out[m.end():]
    # Titel, Description, OG-Titel, OG-Description
    out = re.sub(r'<title>.*?</title>', '<title>%s</title>' % s['title'], out, count=1, flags=re.S)
    out = re.sub(r'<meta name="description" content="[^"]*">',
                 '<meta name="description" content="%s">' % attr(strip_tags(s['desc'])),
                 out, count=1)
    out = re.sub(r'<meta property="og:title" content="[^"]*">',
                 '<meta property="og:title" content="%s">' % attr(strip_tags(s['title'])),
                 out, count=1)
    out = re.sub(r'<meta property="og:description" content="[^"]*">',
                 '<meta property="og:description" content="%s">' % attr(strip_tags(s['desc'])),
                 out, count=1)
    out = re.sub(r'<meta name="twitter:title" content="[^"]*">',
                 '<meta name="twitter:title" content="%s">' % attr(strip_tags(s['title'])),
                 out, count=1)
    out = re.sub(r'<meta name="twitter:description" content="[^"]*">',
                 '<meta name="twitter:description" content="%s">' % attr(strip_tags(s['desc'])),
                 out, count=1)
    # JSON-LD: ersten Block ersetzen
    out = re.sub(r'<script type="application/ld\+json">.*?</script>', new_ld, out, count=1, flags=re.S)
    # Magazin-CSS vor </head>
    out = re.sub(r'\s*<style id="mag-style">.*?</style>', '', out, flags=re.S)
    out = out.replace('</head>', '<style id="mag-style">%s</style></head>' % CSS, 1)

    if check:
        print('  CHECK %s: %d Artikel, %d Bytes' % (lang['index'], len(articles), len(out)))
        return True
    open(path, 'w', encoding='utf-8').write(out)
    print('  %s: %d Artikel, neueste %s' % (lang['index'], len(articles), articles[0]['iso']))
    return True


def main():
    check = '--check' in sys.argv
    print('Magazin: %d Sprachen' % len(LANGS))
    for lang in LANGS:
        process(lang, check=check)


if __name__ == '__main__':
    main()
