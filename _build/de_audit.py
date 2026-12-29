#!/usr/bin/env python3
"""Sucht deutschen Text auf Seiten, die nicht deutsch sind."""
import re, glob, json, csv

DE_W = set("""und ist nicht wir ihre ihren keine für wird werden kann können müssen bitte
abholung abfahrt ankunft preis preise anfrage anfragen stornierung betreuung zahlung bezahlt
tagesausflug ausflug ausflüge kinder erwachsene dauer inklusive inkl zzgl uhr anzahlung
vorauszahlung fahrzeit hinweis wichtig kostenlos buchen gebucht unsere unser ihnen sich auch
oder aber sehr jetzt heute morgen gestern nacht tage tägig startseite rückfahrt rücktransfer
abholzeit treffpunkt eingang ausgang gebühren ermäßigung verfügbar ausgebucht bestätigung
bestätigt anmelden anmeldung teilnehmer personen gruppe privat führung reiseleiter ägypten
erhalten bekommen geschlossen geöffnet eintritt eintritte sehenswürdigkeiten besichtigung
mahlzeit getränke frühstück mittagessen abendessen transfer hotelzimmer abend vormittag
nachmittag stunden minuten entfernung kilometer öffnungszeiten erfahrung erlebnis hochzeit
jahrestag empfehlung bewertung gästestimmen über uns kontakt impressum datenschutz agb
widerruf versand zahlungslink anzahlungen vorauskasse barzahlung vorab überweisung
""".split())

NICHT_DE = {'nl': set("""van het een niet je wij bij voor wordt kunt ophalen prijs aanvraag excursie
betalen kinderen volwassenen uur ook maar zeer nu vandaag morgen gisteren nacht dagen startpagina
terug retour ophaaltijd verzamelpunt ingang uitgang kosten beschikbaar volgeboekt bevestiging
bevestigd aanmelden aanmelding deelnemers personen groep privé rondleiding gids reis Egypte
ontvangen krijgen gesloten geopend entree bezienswaardigheden bezoek maaltijd drankjes ontbijt
lunch diner transfer hotelkamer ochtend middag avond uren minuten afstand kilometer openingstijden
ervaring beleving aanbeveling beoordeling gasten over ons contact privacy algemene voorwaarden
""".split()),
 'en': set("""the and is not we your our for with from this that you can will be paid payment
pickup pick up departure arrival price prices request cancellation support children adults duration
included hours start page return meeting point entrance exit fees available sold out confirmation
confirm booking booked our team guide trip tours egypt receive get closed open entry sights visit
meal drinks breakfast lunch dinner transfer hotel room morning afternoon evening minutes distance
kilometres opening times experience recommendation reviews guests about us contact privacy terms
""".split()),
 'ro': set("""și nu este suntem dumneavoastră dvs pentru cu de la acest această puteți va fi plătit
plată plată preluare plecare sosire preț prețuri cerere anulare sprijin copii adulți durată inclus
ore pagina start întoarcere punct întâlnire intrare ieșire taxe disponibil epuizat confirmare
rezervare rezervat echipa ghid excursie excursii egipt primiți închis deschis obiective masă
băuturi mic dejun prânz cină transfer cameră hotel dimineață după-amiază seară minute distanță
kilometri program experiență recomandare recenzii oaspeți despre noi contact confidențialitate
""".split()),
}
DE_STRONG = re.compile(r"\b(und|ist|nicht|wir|ihre|ihren|keine|für|wird|werden|können|bitte|abholung|abfahrt|ankunft|preis|preise|anfrage|anfragen|stornierung|betreuung|zahlung|bezahlt|tagesausflug|ausflug|ausflüge|kinder|erwachsene|dauer|inklusive|zzgl|uhr|anzahlung|vorauszahlung|fahrzeit|hinweis|startseite|rückfahrt|abholzeit|treffpunkt|gästestimmen|über uns|impressum|datenschutz|reiseleiter|sehenswürdigkeiten|eintritte|frühstück|mittagessen|abendessen|vormittag|nachmittag|öffnungszeiten|ermäßigung|ausgebucht|bestätigung|gebühren|entfernung)\b", re.I)

def segmente(s):
    s = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', s, flags=re.S|re.I)
    out = []
    for m in re.finditer(r'>([^<>]+)<', s):
        t = m.group(1).strip()
        if t and not t.startswith('&') and len(t) > 2:
            out.append(('text', t))
    for attr in ('alt', 'placeholder', 'title', 'aria-label', 'value', 'content'):
        for m in re.finditer(attr + r'="([^"]{3,})"', s, re.I):
            out.append((attr, m.group(1)))
    return out

rows = []
for f in sorted(glob.glob('**/*.html', recursive=True)):
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    if not m:
        continue
    lang = m.group(1).lower()[:2]
    if lang == 'de':
        continue
    fremd = NICHT_DE.get(lang, set())
    for kind, t in segmente(s):
        low = t.lower()
        hits = set(w.lower() for w in DE_STRONG.findall(t))
        if not hits:
            continue
        # Wörter, die in der Zielsprache selbst vorkommen, abziehen
        echte = [h for h in hits if h not in fremd and h.replace('ü','u') not in fremd]
        if not echte:
            continue
        if kind == 'content' and 'description' not in low:
            continue
        rows.append({'datei': f, 'sprache': lang, 'art': kind, 'fund': ' '.join(sorted(echte)), 'text': re.sub(r'\s+', ' ', t)[:220]})

with open('/tmp/de_audit.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=['datei', 'sprache', 'art', 'fund', 'text'])
    w.writeheader(); w.writerows(rows)
from collections import Counter
print("Funde:", len(rows), "| Seiten:", len(set(r['datei'] for r in rows)))
print(Counter(r['sprache'] for r in rows))
print(Counter(r['datei'] for r in rows).most_common(15))
