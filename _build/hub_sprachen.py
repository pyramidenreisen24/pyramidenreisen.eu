# Gemeinsamer Kopf fuer die drei Hub-Generatoren (nl, pl, hu).
# Die Seiten entstehen aus dem deutschen Hub bootstouren-inseln-hurghada.html.
# Alles, was alle drei gleich brauchen, steht hier an einer Stelle: die Adressen
# der Sprachfassungen, der hreflang-Block, die BreadcrumbList und der DE-Knopf
# in der Sprachleiste.
import re

BASIS = 'https://pyramidenreisen.eu'

# Reihenfolge wie im hreflang-Block der lebenden Seiten.
SPRACHEN = ['de', 'en', 'fr', 'hu', 'nl', 'pl', 'ro', 'sv']

HUB = {
    'de': '/bootstouren-inseln-hurghada.html',
    'en': '/en/boat-trips-hurghada.html',
    'fr': '/fr/iles-et-bateaux-hurghada.html',
    'hu': '/hu/hajos-turak-hurghada.html',
    'nl': '/nl/boottochten-hurghada.html',
    'pl': '/pl/rejsy-lodzia-hurghada.html',
    'ro': '/ro/insule-si-excursii-cu-barca.html',
    'sv': '/sv/batutflykter-hurghada.html',
}

# Brotkrumen: Startseiten-Name und Name der Hub-Seite in der Zielsprache.
KRUME = {
    'nl': ('Home', 'Boottochten Hurghada'),
    'pl': ('Strona główna', 'Rejsy łodzią Hurghada'),
    'hu': ('Kezdőlap', 'Hajós túrák Hurghada'),
}


def hreflang_block():
    zeilen = ['<link rel="alternate" hreflang="%s" href="%s%s">' % (s, BASIS, HUB[s]) for s in SPRACHEN]
    zeilen.append('<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASIS, HUB['de']))
    return '\n'.join(zeilen) + '\n'


def breadcrumb_block(sprache):
    start, seite = KRUME[sprache]
    return ('<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": '
            '"BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "%s", '
            '"item": "%s/%s/"}, {"@type": "ListItem", "position": 2, "name": "%s", "item": "%s%s"}]}]}'
            '</script>\n' % (start, BASIS, sprache, seite, BASIS, HUB[sprache]))


def kopf_fertig(kopf, sprache):
    """Kopf der Zielsprache: hreflang vollstaendig, DE-Knopf auf den Hub, Brotkrumen als JSON-LD."""
    kopf = re.sub(r'<link rel="alternate" hreflang="[a-z-]+" href="[^"]*">\n?', '', kopf)
    kopf = kopf.replace('<link rel="canonical"', hreflang_block() + '<link rel="canonical"', 1)
    kopf = kopf.replace('<a href="/" hreflang="de"', '<a href="%s" hreflang="de"' % HUB['de'], 1)
    kopf = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', kopf, flags=re.S)
    kopf = kopf.replace('</head>', breadcrumb_block(sprache) + '</head>', 1)
    return kopf

