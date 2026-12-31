#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Artikel 2 (30.12.2026): Quad-Tour mit Kindern in Hurghada.

Baut aus ratgeber/wuestentour-hurghada-quad-buggy-jeep.html die neue Seite
ratgeber/quad-tour-mit-kindern-hurghada.html. Kopf, Navigation, Fusszeile,
Styles und Skripte kommen vom Spender; ersetzt werden Titel, Beschreibung,
Canonical, hreflang, Open Graph, JSON-LD, Breadcrumb und der Inhalt.

Alle Zahlen stammen aus den Tourseiten (quad-ausflug.html, quad-makadi-privat.html)
und werden hier nicht neu erfunden.

Idempotent. Aufruf im Repo-Wurzelverzeichnis:
    python3 _build/artikel_quad_mit_kindern.py [--check]
"""

import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "https://pyramidenreisen.eu"
DONOR = "ratgeber/wuestentour-hurghada-quad-buggy-jeep.html"
SLUG = "quad-tour-mit-kindern-hurghada"
TARGET = "ratgeber/%s.html" % SLUG
CANON = "%s/%s" % (BASE, TARGET)

TITLE = "Quad-Tour mit Kindern in Hurghada: ab welchem Alter, wer fährt, was es kostet"
DESC = ("Selbst fahren ab 16, jüngere Kinder als Beifahrer: was auf der Quad-Tour in Hurghada "
        "für Kinder gilt, was der Helm abdeckt und worauf Eltern vor der Buchung achten sollten.")
DATE = "2026-12-30"

HERO = ('<div class="card hero article-hero">'
        '<img srcset="/images/2-stunden-quadtour/quad-am-strand-hurghada-480.webp 480w, '
        '/images/2-stunden-quadtour/quad-am-strand-hurghada-720.webp 720w, '
        '/images/2-stunden-quadtour/quad-am-strand-hurghada-960.webp 960w" '
        'sizes="100vw" src="/images/2-stunden-quadtour/quad-am-strand-hurghada.webp" '
        'width="760" height="570" fetchpriority="high" decoding="async" '
        'alt="Quad am Strand bei Hurghada">'
        '</div>')

FAQ = [
    ("Ab welchem Alter dürfen Kinder mit auf die Quad-Tour?",
     "Mitfahren dürfen Kinder jeden Alters, aber nur als Beifahrer bei einem Erwachsenen. "
     "Selbst am Lenker sitzen darf man ab 16 Jahren."),
    ("Was kostet die Quad-Tour für Kinder?",
     "Von 0 bis 5 Jahren frei, von 6 bis 11 Jahren zum halben Preis, ab 12 Jahren zum vollen Preis. "
     "Nennen Sie bei der Anfrage das Alter der Kinder, dann steht der Preis in der Bestätigung."),
    ("Brauchen Kinder einen eigenen Helm?",
     "Helm und Sicherheitsausrüstung werden gestellt, für Kinder wie für Erwachsene. Sagen Sie "
     "Alter und Kopfgröße bei der Buchung, damit ein passender Helm bereitliegt."),
    ("Ist die Tour für kleine Kinder zu laut oder zu staubig?",
     "Staub und Sonne gehören dazu. Ein Tuch vor Mund und Nase und eine Sonnenbrille helfen. "
     "Wer das nicht möchte, nimmt den Buggy statt des Quads oder bleibt bei einer Bootstour."),
    ("Können Kinder während der Tour aussteigen?",
     "Ja, es gibt Pausen in der Wüste. Wie viele und wie lange, hängt von der Tour ab; sagen Sie "
     "bei der Buchung, wenn Sie mit kleinen Kindern unterwegs sind."),
    ("Was müssen Kinder anziehen?",
     "Geschlossene Schuhe, Sonnenbrille und ein Tuch gegen den Staub. Was Sie sonst mitnehmen, "
     "steht auf der Seite der jeweiligen Tour."),
]

BODY = """<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li><a href="/ratgeber/">Ratgeber</a></li>
<li aria-current="page">Quad-Tour mit Kindern</li>
</ol>
</nav>

<h1>Quad-Tour mit Kindern in Hurghada: ab welchem Alter, wer fährt, was es kostet</h1>

<p class="article-meta">Ratgeber &middot; Dezember 2026 &middot; Lesezeit etwa 5 Minuten</p>

""" + HERO + """

<div class="card">

<p>Die häufigste Frage vor der Buchung ist nicht der Preis, sondern das Alter: Darf mein Kind selbst fahren, darf es überhaupt mit, und was kostet es dann? Die Antworten sind kurz, und sie gelten auf allen unseren Quad-Touren gleich.</p>

<h2>Kurz gesagt</h2>
<ul class="clean">
<li>Selbst fahren ab 16 Jahren. Jüngere Gäste fahren als Beifahrer bei einem Erwachsenen mit.</li>
<li>Kinder von 0 bis 5 Jahren sind frei, von 6 bis 11 Jahren zahlen sie den halben Preis, ab 12 Jahren den vollen.</li>
<li>Helm und Sicherheitsausrüstung werden gestellt, auch für Kinder.</li>
<li>Ein eigenes Quad für ein Kind gibt es nicht. Wer selbst fahren will, muss 16 sein.</li>
</ul>

<h2>Wer fahren darf und wer mitfährt</h2>

<p>Am Lenker sitzt ab 16 Jahren. Das ist keine Regel, die wir großzügiger auslegen können, wenn ein Kind größer wirkt: Es geht um Kraft, Reaktion und darum, dass das Fahrzeug in der Wüste beherrschbar bleibt. Jüngere Kinder fahren deshalb als Beifahrer bei einem Erwachsenen mit, angeschnallt im gleichen Fahrzeug.</p>

<p>Für Familien heißt das in der Praxis: Ein Erwachsener fährt, ein Kind sitzt dahinter, und wenn mehrere Kinder mitkommen, braucht es entsprechend mehrere Fahrzeuge oder einen Buggy. Sagen Sie bei der Anfrage, wie viele Kinder mitkommen und wie alt sie sind, dann rechnen wir die Fahrzeuge passend.</p>

<h2>Was der Ausflug für Kinder bedeutet</h2>

<p>Die kurze Tour dauert rund zwei Stunden, die lange rund fünf. Für die meisten Kinder ist die kurze die bessere Wahl: Die Fahrt ist aufregend, aber nach zwei Stunden ist die Konzentration weg, und Hitze und Staub machen den Rest.</p>

<p>Vor der Abfahrt bekommen alle Helm und Sicherheitsausrüstung und eine Einweisung mit einer Probefahrt. Das ist der Moment, in dem man merkt, ob ein Kind sich wohlfühlt. Wenn nicht, ist es besser, an dieser Stelle abzubrechen, als später in der Wüste.</p>

<p>Was Kinder mitbringen sollten: geschlossene Schuhe, Sonnenbrille und ein Tuch vor Mund und Nase gegen den Staub. Turnschuhe reichen, offene Schuhe sind die falsche Wahl.</p>

<h2>Was es kostet</h2>

<p>Die zweistündige Quad-Tour beginnt bei 25 € pro Person, die lange Tour über fünf Stunden bei 30 € pro Person. Im Preis enthalten sind Hoteltransfer, Einweisung, Helm und Sicherheitsausrüstung sowie der Guide. Bezahlt wird erst vor Ort bei der Abholung.</p>

<p>Für Kinder gilt die Staffel: 0 bis 5 Jahre frei, 6 bis 11 Jahre halber Preis, ab 12 Jahren voller Preis. Bei der privaten Quad-Tour ab Makadi Bay beginnt der Preis bei 30 € pro Person, dort fahren Sie in Ihrer eigenen Gruppe. Was genau enthalten ist, steht jeweils auf der Seite der Tour.</p>

<h2>Was Sie bei der Buchung angeben sollten</h2>

<ul class="clean">
<li>Das Alter jedes Kindes. Danach richtet sich der Preis und die Frage, wer Beifahrer wird.</li>
<li>Wie viele Erwachsene mitfahren, weil jedes Fahrzeug einen Fahrer ab 16 braucht.</li>
<li>Ob Sie lieber die kurze oder die lange Tour wollen.</li>
<li>Ob Sie ein eigenes Fahrzeug für Ihre Gruppe möchten.</li>
</ul>

<h2>Wann eine Quad-Tour nichts für Ihr Kind ist</h2>

<p>Wer Angst vor lauten Motoren hat, wer bei Staub sofort hustet, oder wer bei Hitze schnell schlapp wird: Für diese Kinder ist eine Bootstour der bessere Tag. Das ist keine Absage an die Quad-Tour, sondern die ehrliche Einordnung. Fragen Sie im Zweifel vorher per WhatsApp, dann sagen wir Ihnen, was auf der Strecke los ist und wie voll die Tour an Ihrem Termin wird.</p>

<div class="cta-box" style="margin-top:18px">
<a class="cta-wa" href="https://wa.me/201026134719?text=Hallo%2C%20ich%20habe%20eine%20Frage%20zur%20Quad-Tour%20mit%20Kindern." target="_blank" rel="noopener noreferrer"><img decoding="async" loading="lazy" class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Unverbindlich anfragen</a>
</div>

</div>

<div class="card faq">

<h2 id="faq">Häufige Fragen</h2>
""" + "\n".join("<h3>%s</h3>\n<p>%s</p>" % (q, a) for q, a in FAQ) + """

</div>

<div class="card"><h2>Touren zu diesem Artikel</h2><ul class="clean"><li><a href="/quad-ausflug.html">Quad-Ausflug Hurghada</a></li><li><a href="/quad-makadi-privat.html">Private Quad-Tour Makadi Bay</a></li><li><a href="/2-stunden-quadtour.html">Zweistündige Quad-Tour</a></li><li><a href="/wuestensafaris-hurghada.html">Wüstensafaris</a></li><li><a href="/ratgeber/wuestentour-hurghada-quad-buggy-jeep.html">Quad, Buggy oder Jeep: der Vergleich</a></li></ul></div>
</main>"""


def jsonld():
    graph = [
        {"@type": "Article",
         "@id": CANON + "#article",
         "headline": TITLE,
         "description": DESC,
         "inLanguage": "de",
         "datePublished": DATE,
         "dateModified": DATE,
         "author": {"@id": BASE + "/#organization", "@type": "Organization",
                    "name": "Tünnes Reisen by Pyramiden Reisen EU", "url": BASE + "/",
                    "legalName": "Pyramiden Reisen EU"},
         "publisher": {"@id": BASE + "/#organization"},
         "image": BASE + "/images/2-stunden-quadtour/quad-am-strand-hurghada.jpg",
         "mainEntityOfPage": {"@type": "WebPage", "@id": CANON},
         "url": CANON},
        {"@type": "FAQPage",
         "@id": CANON + "#faq",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList",
         "@id": CANON + "#breadcrumb",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Start", "item": BASE + "/"},
             {"@type": "ListItem", "position": 2, "name": "Ratgeber", "item": BASE + "/ratgeber/"},
             {"@type": "ListItem", "position": 3, "name": "Quad-Tour mit Kindern", "item": CANON}]},
    ]
    return '<script type="application/ld+json">' + json.dumps(
        {"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"


def build(html):
    html = re.sub(r"<title>.*?</title>", "<title>%s</title>" % TITLE, html, count=1, flags=re.S)
    html = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="%s">' % DESC, html, count=1)
    html = re.sub(r'<link rel="canonical" href="[^"]*">',
                  '<link rel="canonical" href="%s">' % CANON, html, count=1)
    html = re.sub(r'<meta property="og:title" content="[^"]*">',
                  '<meta property="og:title" content="%s">' % TITLE, html, count=1)
    html = re.sub(r'<meta property="og:description" content="[^"]*">',
                  '<meta property="og:description" content="%s">' % DESC, html, count=1)
    html = re.sub(r'<meta property="og:url" content="[^"]*">',
                  '<meta property="og:url" content="%s">' % CANON, html, count=1)
    html = re.sub(r'<meta name="twitter:title" content="[^"]*">',
                  '<meta name="twitter:title" content="%s">' % TITLE, html, count=1)
    html = re.sub(r'<meta name="twitter:description" content="[^"]*">',
                  '<meta name="twitter:description" content="%s">' % DESC, html, count=1)
    html = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', "", html)
    html = html.replace('<link rel="canonical" href="%s">' % CANON,
                        '<link rel="canonical" href="%s">\n'
                        '<link rel="alternate" hreflang="de" href="%s">\n'
                        '<link rel="alternate" hreflang="x-default" href="%s">' % (CANON, CANON, CANON),
                        1)
    html = re.sub(r'<nav class="tr-langbar".*?</nav>',
                  '<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">'
                  '<a href="/%s" hreflang="de" lang="de" aria-current="true">DE</a>'
                  '</div></nav>' % TARGET, html, count=1, flags=re.S)
    html = re.sub(r'<script type="application/ld\+json">.*?</script>', jsonld(), html, count=1, flags=re.S)
    html = re.sub(r'<main id="main" class="container">.*?</main>',
                  '<main id="main" class="container">\n\n' + BODY, html, count=1, flags=re.S)
    return html


def main():
    check = "--check" in sys.argv
    donor_path = os.path.join(ROOT, DONOR)
    target_path = os.path.join(ROOT, TARGET)
    if not os.path.exists(donor_path):
        print("Spenderseite fehlt: %s" % DONOR)
        return
    if os.path.exists(target_path):
        with open(target_path, encoding="utf-8") as fh:
            if "quad-tour-mit-kindern" in fh.read():
                print("Ziel existiert schon, nichts zu tun.")
                return
    with open(donor_path, encoding="utf-8") as fh:
        html = fh.read()
    out = build(html)
    words = len(re.sub("<[^>]+>", " ", BODY).split())
    print("%s: %s (%d Woerter im Inhalt, %d FAQ)" % ("PRUEFUNG" if check else "GESCHRIEBEN",
                                                     TARGET, words, len(FAQ)))
    if not check:
        with open(target_path, "w", encoding="utf-8") as fh:
            fh.write(out)
        q = os.path.join(ROOT, "_build", "artikel_queue.md")
        if os.path.exists(q):
            with open(q, encoding="utf-8") as fh:
                qt = fh.read()
            alt = "| 4 | Quad-Tour mit Kindern: ab welchem Alter, was die Veranstalter verlangen | de | offen |"
            neu = "| 4 | Quad-Tour mit Kindern: ab welchem Alter, was die Veranstalter verlangen | de | deutsch fertig 30.12., sieben Uebersetzungen offen |"
            if alt in qt:
                with open(q, "w", encoding="utf-8") as fh:
                    fh.write(qt.replace(alt, neu))
                print("Warteschlange: Thema 4 auf deutsch fertig gesetzt.")


if __name__ == "__main__":
    main()
