#!/usr/bin/env python3
"""Baut die Seite haeufige-fragen.html aus belegten Antworten.

Jede Antwort stammt aus einer Seite, die es auf der Site schon gibt:
stornierung.html, ausfluege-ohne-anzahlung.html, preise.html,
flughafentransfer.html, ausfluege-mit-deutschem-reiseleiter.html.
Nichts wird geschaetzt, keine Zahl erfunden.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://pyramidenreisen.eu'
VORLAGE = 'memnonkolosse.html'

GRUPPEN = [
    ('Buchen und bezahlen', [
        ('Muss ich im Voraus zahlen?',
         'Nein. Bei uns gibt es keine Anzahlung: Sie reservieren nichts im Voraus, überweisen nichts und hinterlegen keine Karte. Bezahlt wird vor Ort, nach der Tour.'),
        ('Wie bezahle ich?',
         'Vor Ort, nach der Tour, in Euro beim Fahrer oder Reiseleiter. Eine Anzahlung ist nicht nötig.'),
        ('Wie buche ich?',
         'Über den Anfrage-Knopf auf der Tour-Seite oder per WhatsApp. Sie nennen Termin, Personenzahl und Hotel; wir bestätigen mit der Abholzeit.'),
        ('Wie viele Touren gibt es ohne Anzahlung?',
         '82 unserer Touren sagen auf ihrer eigenen Seite ausdrücklich, dass keine Anzahlung fällig wird. Bei den übrigen 25 steht der Satz nicht auf der Seite; dort gilt, was auf der jeweiligen Seite steht, und wir schreiben es Ihnen auf Anfrage.'),
        ('Bekomme ich eine Bestätigung?',
         'Ja. Sie bekommen von uns eine Bestätigung mit der Abholzeit; erst damit ist Ihre Anfrage oder Stornierung bei uns angekommen.'),
    ]),
    ('Stornieren und umbuchen', [
        ('Bis wann kann ich kostenlos stornieren?',
         'Mehr als 48 Stunden vor der Abholung: kostenlos, ohne Angabe von Gründen. Die Frist zählt ab dem Zeitpunkt, an dem Ihre Nachricht bei uns eingeht.'),
        ('Was kostet eine späte Stornierung?',
         '48 bis 24 Stunden vorher: 50 Prozent des Tourpreises. Weniger als 24 Stunden vorher: 100 Prozent. Weil Sie nichts vorauszahlen, wird eine Gebühr nur berechnet, wenn Sie den Termin wirklich verfallen lassen.'),
        ('Wie storniere ich?',
         'Eine kurze Nachricht mit Name, Tour und Datum genügt, per WhatsApp oder per E-Mail. Sie bekommen eine Bestätigung.'),
        ('Kann ich auf einen anderen Tag umbuchen?',
         'Ja. Wenn die Tour nicht stattfinden kann oder etwas dazwischenkommt, buchen wir kostenlos um.'),
    ]),
    ('Abholung und Transfer', [
        ('Ist die Abholung im Hotel dabei?',
         'Ja, bei unseren Touren ist die Abholung am Hotel inklusive.'),
        ('Wann werde ich abgeholt?',
         'Die Abholzeit steht in der Bestätigung. Sie hängt vom Hotel und vom Ziel ab; bei weiter entfernten Abholorten fahren wir früher los.'),
        ('Was kostet der Flughafentransfer?',
         'Der Transfer ist ein Festpreis pro Fahrzeug und für eine Fahrt, nicht pro Person. Die elf Strecken ab Hurghada mit Preisen für PKW und Van stehen auf der Transfer-Übersicht.'),
        ('Was passiert, wenn ich am Abholpunkt nicht da bin?',
         'Wenn wir Sie innerhalb von 15 Minuten weder per Anruf noch per WhatsApp erreichen, gilt die Tour als nicht wahrgenommen und es werden 100 Prozent des Tourpreises fällig. Ein kurzer Anruf reicht meistens, um das zu vermeiden.'),
    ]),
    ('Sprache und Betreuung', [
        ('Sprechen die Reiseleiter Deutsch?',
         'Ja, bei unseren Touren ist die deutschsprachige Betreuung dabei.'),
        ('Gibt es Touren mit eigenem Reiseleiter?',
         'Ja. Welche Touren mit deutschsprachigem Reiseleiter fahren, steht auf der Seite Ausflüge mit deutschem Reiseleiter.'),
        ('In welchen Sprachen gibt es die Website?',
         'Deutsch, Englisch, Rumänisch, Französisch, Ungarisch, Schwedisch, Niederländisch und Polnisch. Die Sprache der Betreuung wird bei der Buchung bestätigt.'),
    ]),
    ('Preise', [
        ('Sind die Preise pro Person?',
         'Alle Preise sind pro Person, sofern bei der Tour nicht anders angegeben. Preise pro Boot und pro Gruppe sind in der Preistabelle in der Spalte Grundlage ausdrücklich gekennzeichnet.'),
        ('Warum kostet dieselbe Tour bei anderen weniger?',
         'Was eine Tour kostet und wie der Preis entsteht, steht im Ratgeber zu den Preisen 2027. Dort steht auch, wer beim Rep im Hotel verkauft und was der Unterschied zur Direktbuchung ist.'),
        ('Sind Eintritte dabei?',
         'Was im Preis steckt, steht auf jeder Tour-Seite unter den Leistungen. Eintritte, die nicht dabei sind, sind dort genannt.'),
        ('Zahle ich für Kinder weniger?',
         'Auf vielen Tour-Seiten steht ein eigener Kinderpreis. Wo keiner steht, nennen wir ihn bei der Anfrage.'),
    ]),
    ('Wetter und Absagen', [
        ('Was ist, wenn das Wetter nicht mitspielt?',
         'Wenn die Tour wegen Wind, Wellen, Regen oder einer Anweisung der Küstenwache nicht sicher stattfinden kann, entscheiden Sie: kostenlose Umbuchung auf einen anderen Tag oder vollständige Rückerstattung von allem, was Sie bereits gezahlt haben.'),
        ('Wann erfahre ich von einer Absage?',
         'So früh wie möglich, am Vorabend oder am Morgen, damit Sie Ihren Tag anders planen können.'),
        ('Sagt ihr auch selbst ab?',
         'Selten, aber es kommt vor: zu wenige Teilnehmer, ein technisches Problem am Boot oder ein Sicherheitsgrund. Dann haben Sie dieselbe Wahl: kostenlose Umbuchung oder vollständige Rückerstattung.'),
    ]),
]


def schale():
    h = open(VORLAGE, encoding='utf-8').read()
    kopf = h[:h.index('<body>')]
    nav = h[h.index('<div class="tr-brandbar">'):h.index('<main')]
    nav = re.sub(r'(?s)<nav class="tr-langbar".*?</nav>\s*', '', nav)
    # Menue-Reihenfolge verbindlich aus der Startseite, nicht aus einer Unterseite
    start = open('index.html', encoding='utf-8').read()
    nav = re.sub(r'(?s)<nav class="tr-nav">.*?</nav>', re.search(r'(?s)<nav class="tr-nav">.*?</nav>', start).group(0), nav, count=1)
    rest = h[h.index('</main>'):]
    rest = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', rest)
    return kopf, nav, rest


def kopf_anpassen(kopf, titel, desc, url):
    kopf = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, kopf, flags=re.S)
    kopf = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc, kopf)
    kopf = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, kopf)
    kopf = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, kopf)
    kopf = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % titel, kopf)
    kopf = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc, kopf)
    kopf = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % titel, kopf)
    kopf = re.sub(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % desc, kopf)
    kopf = re.sub(r'\s*<link rel="alternate" hreflang="(en|ro|fr|hu|sv|nl|pl)"[^>]*>', '', kopf)
    kopf = re.sub(r'<link rel="alternate" hreflang="de" href="[^"]*">', '<link rel="alternate" hreflang="de" href="%s">' % url, kopf)
    kopf = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', '<link rel="alternate" hreflang="x-default" href="%s">' % url, kopf)
    kopf = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\s*', '', kopf)
    return kopf


def lds(*objekte):
    return ''.join('<script type="application/ld+json">%s</script>\n'
                   % json.dumps(o, ensure_ascii=False) for o in objekte)


def baue():
    url = BASE + '/haeufige-fragen.html'
    titel = 'Häufige Fragen: Buchen, Bezahlen, Stornieren'
    desc = ('Die häufigsten Fragen zu unseren Touren: keine Anzahlung, Zahlung vor Ort, '
            'Stornofristen, Abholung, Sprache und Preise. Antworten mit Quelle.')
    kopf0, nav, rest = schale()
    kopf = kopf_anpassen(kopf0, titel, desc, url)

    gruppen = ''
    for name, fragen in GRUPPEN:
        eintraege = '\n'.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in fragen)
        gruppen += '<div class="card faq">\n<h2>%s</h2>\n%s\n</div>\n\n' % (name, eintraege)

    main = f'''<main class="container">

<nav class="breadcrumbs" aria-label="Breadcrumb">
<ol>
<li><a href="/">Startseite</a></li>
<li aria-current="page">Häufige Fragen</li>
</ol>
</nav>

<h1>Häufige Fragen</h1>

<div class="card hero">
<div class="facts">
<div class="fact"><b>82 von 107</b>Touren ohne Anzahlung</div>
<div class="fact"><b>48 Std</b>kostenlos stornieren</div>
<div class="fact"><b>Deutsch</b>Betreuung inklusive</div>
</div>

<div class="cta-box">
<a class="cta-wa" href="https://wa.me/201026134719?text=Hallo%2C%20ich%20habe%20eine%20Frage%20zu%20einer%20Tour." target="_blank" rel="noopener noreferrer"><img class="btn-wa-ico" src="/icons/whatsapp-btn.svg" alt="" width="18" height="18">Frage per WhatsApp</a>
<p class="smallnote">pyramidenreisende@gmail.com</p>
</div>

</div>

<section class="kurzantwort card">
<h2>Kurz gesagt</h2>
<p>Die Fragen, die am häufigsten kommen, stehen hier mit Antwort. Jede Antwort stammt aus einer Seite, die es auf dieser Website schon gibt; die Quelle steht am Ende der Seite.</p>
<p>Fragen zu einer bestimmten Tour, zu Eintritten oder zum Ablauf stehen auf der jeweiligen Tour-Seite, weil sie sich von Tour zu Tour unterscheiden.</p>
</section>

{gruppen}<div class="card">
<h2>Wo diese Antworten herkommen</h2>
<p>Die Antworten sind nicht neu geschrieben, sondern stehen so auf diesen Seiten:</p>
<p><a href="/stornierung.html">Stornierung und Rücktritt</a> · <a href="/ausfluege-ohne-anzahlung.html">Ausflüge ohne Anzahlung</a> · <a href="/preise.html">Preisliste</a> · <a href="/flughafentransfer.html">Flughafentransfer</a> · <a href="/ausfluege-mit-deutschem-reiseleiter.html">Ausflüge mit deutschem Reiseleiter</a></p>
<p>Wenn eine Frage hier fehlt, schreiben Sie uns über den Knopf oben. Wir antworten und nehmen die Frage in diese Seite auf.</p>
</div>

'''

    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Häufige Fragen", "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for _, fragen in GRUPPEN for q, a in fragen]}

    seite = kopf + '<body>\n' + nav + main + rest
    seite = seite.replace('</body>', lds(crumb, faq) + '</body>', 1)
    open('haeufige-fragen.html', 'w', encoding='utf-8').write(seite)
    return 'haeufige-fragen.html'


if __name__ == '__main__':
    print('geschrieben:', baue())
    print('Fragen:', sum(len(f) for _, f in GRUPPEN))
