#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Artikel 1 (30.12.2026): Schnorcheln ohne schwimmen zu koennen.

Baut aus der bestehenden Ratgeberseite schnorcheln-in-hurghada-2027.html eine
neue Seite ratgeber/schnorcheln-ohne-schwimmen-koennen-hurghada.html.
Kopf, Navigation, Fusszeile, Styles und Skripte werden vom Spender uebernommen,
ersetzt werden nur Titel, Beschreibung, Canonical, hreflang, Open Graph,
JSON-LD, Breadcrumb und der Inhalt zwischen <main> und </main>.

Idempotent: existiert die Zieldatei schon mit dem Marker, passiert nichts.

Aufruf im Repo-Wurzelverzeichnis:
    python3 _build/artikel_schnorcheln_ohne_schwimmen.py [--check]
"""

import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "https://pyramidenreisen.eu"
DONOR = "ratgeber/schnorcheln-in-hurghada-2027.html"
SLUG = "schnorcheln-ohne-schwimmen-koennen-hurghada"
TARGET = "ratgeber/%s.html" % SLUG
CANON = "%s/%s" % (BASE, TARGET)

TITLE = "Schnorcheln ohne schwimmen zu können: was in Hurghada geht"
DESC = ("Auch ohne Schwimmkenntnisse lässt sich das Riff sehen: welche Touren passen, "
        "was an Bord hilft, was Sie beim Buchen sagen sollten und wann man besser im Boot bleibt.")
DATE = "2026-12-30"

HERO = ('<div class="card hero article-hero">'
        '<img srcset="/images/bootstouren-inseln-hurghada/ausflugsboot-riff-hurghada-480.webp 480w, '
        '/images/bootstouren-inseln-hurghada/ausflugsboot-riff-hurghada-720.webp 720w, '
        '/images/bootstouren-inseln-hurghada/ausflugsboot-riff-hurghada.webp 760w" '
        'sizes="100vw" src="/images/bootstouren-inseln-hurghada/ausflugsboot-riff-hurghada.webp" '
        'width="760" height="570" fetchpriority="high" decoding="async" '
        'alt="Ausflugsboot am Riff vor Hurghada">'
        '</div>')

FAQ = [
    ("Muss ich schwimmen können, um zu schnorcheln?",
     "Nein, wenn Sie dort ins Wasser gehen, wo der Grund nah ist oder das Boot direkt daneben liegt, "
     "und wenn Sie eine Schwimmweste tragen. Für das offene Meer braucht es mehr Sicherheit im Wasser."),
    ("Bekomme ich eine Schwimmweste?",
     "Ja, sagen Sie es bei der Buchung mit Ihrer Größe. Auf dem privaten Speedboot nach Mahmya sind die "
     "Westen ausdrücklich an Bord, bei den anderen Bootstouren gilt dasselbe."),
    ("Kann mein Kind mit, wenn es nicht schwimmt?",
     "Ja, mit Weste und an der Sandbank oder im flachen Wasser. Nennen Sie uns Alter und Gewicht des Kindes "
     "bei der Buchung, dann passt die Ausrüstung."),
    ("Was ist, wenn ich im Wasser Panik bekomme?",
     "Zurück zum Boot, kurz hinsetzen, Wasser lassen. Das Boot bleibt an der Stelle, Sie können jederzeit "
     "aussteigen. Niemand muss die volle Zeit im Wasser bleiben."),
    ("Kostet die Weste extra?",
     "Nein. Die Schnorchelausrüstung ist bei unseren Bootstouren im Preis enthalten, und eine Weste gehört "
     "zur Bootsausrüstung. Was jeweils inklusive ist, steht auf der Seite der Tour."),
    ("Kann ich stattdessen trocken bleiben und trotzdem etwas sehen?",
     "Ja. Auf dem Glasbodenboot sehen Sie das Riff durch den Boden, und an der White Island steht man "
     "ohne Schwimmen im knietiefen Wasser."),
]

BODY = """<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li><a href="/ratgeber/">Ratgeber</a></li>
<li aria-current="page">Schnorcheln ohne Schwimmen</li>
</ol>
</nav>

<h1>Schnorcheln ohne schwimmen zu können: was in Hurghada geht</h1>

<p class="article-meta">Ratgeber &middot; Dezember 2026 &middot; Lesezeit etwa 5 Minuten</p>

""" + HERO + """

<div class="card">

<p>&bdquo;Ich kann nicht schwimmen&ldquo; ist einer der häufigsten Gründe, aus dem Gäste eine Bootstour wieder streichen. Meistens ist das nicht nötig. Schnorcheln verlangt keine Schwimmtechnik, sondern eine Weste, ruhiges Wasser und eine Stelle, an der man gefahrlos ins Wasser kommt. Was davon in Hurghada geht und was nicht, steht hier.</p>

<h2>Kurz gesagt</h2>
<ul class="clean">
<li>An der White Island steht man im knietiefen Wasser, das Riff erreichen Sie vom Boot aus.</li>
<li>Eine Schwimmweste trägt Sie; Schwimmkenntnisse braucht es dafür nicht.</li>
<li>Sagen Sie bei der Buchung, dass Sie nicht schwimmen, dann bekommen Sie eine ruhige Stelle und die passende Weste.</li>
<li>Für das offene Meer mit Strömung ist ein Schnorchelausflug nichts für unsichere Schwimmer, auch mit Weste nicht.</li>
</ul>

<h2>Schwimmen und Schnorcheln sind nicht dasselbe</h2>

<p>Beim Schwimmen halten Sie sich mit Armen und Beinen über Wasser und legen eine Strecke zurück. Beim Schnorcheln liegt man an der Oberfläche, das Gesicht im Wasser, und schaut nach unten. Wer eine Weste trägt, muss sich nicht über Wasser halten, das übernimmt die Weste. Wer nicht schwimmen kann, sollte trotzdem nur dort ins Wasser, wo der Grund nah ist oder das Boot direkt daneben liegt.</p>

<p>Der Unterschied entscheidet über die Tour. Eine Sandbank im flachen Wasser ist etwas anderes als ein Riff im offenen Meer, an dem man gegen eine Strömung zurückschwimmen muss. Deshalb passt nicht jede Tour zu jedem Gast, und wir sagen Ihnen vor der Buchung, wenn eine Tour für Sie nicht die richtige ist.</p>

<h2>Was an Bord den Unterschied macht</h2>

<ul class="clean">
<li><b>Die Weste.</b> Sie hält Sie oben, ohne dass Sie treten müssen. Nennen Sie bei der Buchung Größe und Gewicht, auch für Kinder.</li>
<li><b>Die Ausrüstung.</b> Maske, Schnorchel und Flossen gehören bei unseren Bootstouren dazu, Sie müssen nichts kaufen.</li>
<li><b>Das Boot.</b> Es bleibt an der Stelle liegen. Sie steigen am Heck ein, halten sich am Boot fest und steigen wieder aus, sobald Sie wollen.</li>
<li><b>Die Stelle.</b> Wir fahren Sie an eine ruhige Ecke des Riffs und nicht dorthin, wo der Wind die Wellen aufbaut.</li>
</ul>

<p>Was eine Weste nicht ersetzt, ist Erfahrung im Wasser. Wer noch nie mit dem Gesicht im Wasser war, sollte den ersten Versuch dort machen, wo er stehen kann, und nicht am tiefen Riff.</p>

<h2>Diese Touren passen für Nichtschwimmer</h2>

<p><b>White Island.</b> Die Sandbank liegt in sehr flachem, klarem Wasser. Auch Kinder und Nichtschwimmer können dort problemlos ins Wasser, das steht so auf der Tourseite. Der Schnorchelstopp am Riff findet vom Boot aus statt, die Ausrüstung ist dabei. Ab 25 € pro Person, Hotelabholung und Rücktransfer inklusive. Alles Weitere auf <a href="/white-island-hurghada.html">White Island Hurghada</a>.</p>

<p><b>Orange Bay.</b> Eine Bucht mit Strand und Liegen, kein offenes Wasser. Wer nicht schnorcheln will, bleibt am Strand oder im flachen Wasser, das Mittagessen ist an Bord. 25 € pro Person, Kinder von 6 bis 11 Jahren 12,50 €, von 0 bis 5 Jahren frei. Details auf <a href="/orange-bay-hurghada.html">Orange Bay</a>.</p>

<p><b>Mahmya mit dem privaten Speedboot.</b> Boot und Kapitän gehören an dem Tag nur Ihrer Gruppe, das Tempo bestimmen Sie. Schnorchelausrüstung und Schwimmwesten sind an Bord. Ab 250 € pro Boot. Auf der Seite <a href="/mahmya-insel-hurghada.html">Mahmya</a> steht, was im Preis enthalten ist und was der Inseleintritt kostet.</p>

<p><b>Glasbodenboot.</b> Für alle, die gar nicht ins Wasser wollen: das Riff liegt unter Ihnen, Sie bleiben trocken. Siehe <a href="/glasbodenboot-hurghada.html">Glasbodenboot Hurghada</a>.</p>

<h2>Was Sie bei der Buchung sagen sollten</h2>

<ul class="clean">
<li>Dass Sie nicht oder unsicher schwimmen, und ob jemand in der Gruppe Angst vor tiefem Wasser hat.</li>
<li>Größe und Gewicht aller Mitfahrer, die eine Weste brauchen, bei Kindern auch das Alter.</li>
<li>Ob Sie lieber an der Sandbank bleiben oder es am Riff versuchen wollen.</li>
<li>Ob Sie ein eigenes Boot wollen. Auf dem privaten Boot bestimmen Sie, wann es zurückgeht.</li>
</ul>

<p>Das kostet nichts und ändert nichts am Preis. Es entscheidet aber, an welche Stelle der Kapitän fährt.</p>

<h2>Mit Kindern an Bord</h2>

<p>Für Kinder ist die Sandbank meistens der bessere Einstieg als das Riff: flaches Wasser, kurze Wege, und man kann jederzeit zurück zum Handtuch. Nennen Sie Alter und Gewicht, damit die Weste passt. Wer mit einem Kind unterwegs ist, das noch nicht schwimmt, bleibt am besten in Reichweite und lässt das Kind nicht allein am Riff.</p>

<h2>Wann man besser im Boot bleibt</h2>

<p>Bei starkem Wind und Welle ist Schnorcheln für unsichere Schwimmer die falsche Idee, auch mit Weste. Wenn die Bedingungen am Tag nicht passen, ist die ehrliche Antwort: nicht ins Wasser. Fragen Sie im Zweifel am Vortag nach, wie der Wind stehen soll. Und wenn Sie den Termin verschieben wollen: Bei unseren Touren ist die Stornierung bis 48 Stunden vorher kostenlos, und bezahlt wird erst vor Ort bei der Abholung.</p>

<div class="cta-box" style="margin-top:18px">
<a class="cta-wa" href="https://wa.me/201026134719?text=Hallo%2C%20ich%20kann%20nicht%20schwimmen%20und%20habe%20eine%20Frage%20zu%20einer%20Bootstour." target="_blank" rel="noopener noreferrer"><img decoding="async" loading="lazy" class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Unverbindlich anfragen</a>
</div>

</div>

<div class="card faq">

<h2 id="faq">Häufige Fragen</h2>
""" + "\n".join("<h3>%s</h3>\n<p>%s</p>" % (q, a) for q, a in FAQ) + """

</div>

<div class="card"><h2>Touren zu diesem Artikel</h2><ul class="clean"><li><a href="/white-island-hurghada.html">White Island Hurghada</a></li><li><a href="/orange-bay-hurghada.html">Orange Bay</a></li><li><a href="/mahmya-insel-hurghada.html">Mahmya</a></li><li><a href="/glasbodenboot-hurghada.html">Glasbodenboot</a></li><li><a href="/ratgeber/schnorcheln-in-hurghada-2027.html">Schnorcheln in Hurghada: die drei Wege</a></li></ul></div>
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
         "image": BASE + "/images/bootstouren-inseln-hurghada/ausflugsboot-riff-hurghada.jpg",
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
             {"@type": "ListItem", "position": 3, "name": "Schnorcheln ohne Schwimmen", "item": CANON}]},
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
    # hreflang: nur Deutsch, bis die Uebersetzungen stehen
    html = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', "", html)
    html = html.replace('<link rel="canonical" href="%s">' % CANON,
                        '<link rel="canonical" href="%s">\n'
                        '<link rel="alternate" hreflang="de" href="%s">\n'
                        '<link rel="alternate" hreflang="x-default" href="%s">' % (CANON, CANON, CANON),
                        1)
    # Sprachleiste: nur DE
    html = re.sub(r'<nav class="tr-langbar".*?</nav>',
                  '<nav class="tr-langbar" aria-label="Sprache"><div class="tr-langbar-in">'
                  '<a href="/%s" hreflang="de" lang="de" aria-current="true">DE</a>'
                  '</div></nav>' % TARGET, html, count=1, flags=re.S)
    # JSON-LD
    html = re.sub(r'<script type="application/ld\+json">.*?</script>', jsonld(), html, count=1, flags=re.S)
    # Inhalt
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
            if "schnorcheln-ohne-schwimmen" in fh.read():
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
        # Warteschlange nachziehen
        q = os.path.join(ROOT, "_build", "artikel_queue.md")
        if os.path.exists(q):
            with open(q, encoding="utf-8") as fh:
                qt = fh.read()
            alt = "| 2 | Schnorcheln ohne Schwimmen koennen: was geht, was nicht | de | offen |"
            neu = "| 2 | Schnorcheln ohne Schwimmen koennen: was geht, was nicht | de | deutsch fertig 30.12., sieben Uebersetzungen offen |"
            if alt in qt:
                with open(q, "w", encoding="utf-8") as fh:
                    fh.write(qt.replace(alt, neu))
                print("Warteschlange: Thema 2 auf deutsch fertig gesetzt.")


if __name__ == "__main__":
    main()
