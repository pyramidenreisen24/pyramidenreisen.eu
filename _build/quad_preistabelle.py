#!/usr/bin/env python3
"""Setzt dieselbe Preistabelle auf die acht Sprachfassungen der Quad-Tour
Makadi Bay am Vormittag.

Deutsch ist die Vorlage (sechs Zeilen). Rumaenisch rechnet 5 Prozent unter dem
deutschen Preis, auf ganze Euro gerundet: 25 -> 24. Die Zeile "Familie oder
Gruppe" nennt keinen Prozentsatz, sondern sagt, dass die Hoehe von der
Gruppengroesse abhaengt.
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
MARKER = '<!-- preistabelle:v2 -->'

TABELLEN = {
    'de': ('quad-ausflug-makadi-bay-vormittag-wueste.html', 'Was', 'Preis', [
        ('Erwachsener, pro Person', 'ab 25 €'),
        ('Kind 0-5 Jahre', 'frei'),
        ('Kind 6-11 Jahre', 'halber Preis'),
        ('Kind ab 12 Jahren', 'voller Preis'),
        ('Familie oder Gruppe', 'Sonderpreis auf Anfrage; die Höhe hängt von der Gruppengröße ab'),
        ('Eigenes Fahrzeug für die Gruppe', 'auf Anfrage, wir bestätigen es vor der Buchung'),
    ]),
    'en': ('en/quad-makadi-bay-morning.html', 'What', 'Price', [
        ('Adult, per person', 'from 25 €'),
        ('Child 0-5 years', 'free'),
        ('Child 6-11 years', 'half price'),
        ('Child 12 years and over', 'full price'),
        ('Family or group', 'special price on request; the amount depends on the group size'),
        ('A vehicle for your own group', 'on request, confirmed before you book'),
    ]),
    'fr': ('fr/quad-makadi-bay-matin.html', 'Quoi', 'Prix', [
        ('Adulte, par personne', 'à partir de 25 €'),
        ('Enfant 0-5 ans', 'gratuit'),
        ('Enfant 6-11 ans', 'demi-tarif'),
        ('Enfant à partir de 12 ans', 'plein tarif'),
        ('Famille ou groupe', 'prix spécial sur demande ; le montant dépend de la taille du groupe'),
        ('Véhicule privé pour le groupe', 'sur demande, confirmé avant la réservation'),
    ]),
    'hu': ('hu/quad-makadi-bay-delelott.html', 'Mi', 'Ár', [
        ('Felnőtt, személyenként', '25 €-tól'),
        ('Gyermek 0-5 éves korig', 'ingyenes'),
        ('Gyermek 6-11 éves korig', 'fél ár'),
        ('Gyermek 12 éves kortól', 'teljes ár'),
        ('Család vagy csoport', 'egyedi ár kérésre; az összeg a csoport létszámától függ'),
        ('Saját jármű a csoportnak', 'kérésre, a foglalás előtt visszaigazoljuk'),
    ]),
    'nl': ('nl/quad-makadi-bay-ochtend.html', 'Wat', 'Prijs', [
        ('Volwassene, per persoon', 'vanaf 25 €'),
        ('Kind 0-5 jaar', 'gratis'),
        ('Kind 6-11 jaar', 'halve prijs'),
        ('Kind vanaf 12 jaar', 'volle prijs'),
        ('Familie of groep', 'speciale prijs op aanvraag; de hoogte hangt af van de groepsgrootte'),
        ('Eigen voertuig voor de groep', 'op aanvraag, we bevestigen het voor de boeking'),
    ]),
    'pl': ('pl/quad-makadi-bay-przed-poludniem.html', 'Co', 'Cena', [
        ('Dorosły, za osobę', 'od 25 €'),
        ('Dziecko 0-5 lat', 'bezpłatnie'),
        ('Dziecko 6-11 lat', 'pół ceny'),
        ('Dziecko od 12 lat', 'pełna cena'),
        ('Rodzina lub grupa', 'cena indywidualna na zapytanie; wysokość zależy od liczebności grupy'),
        ('Własny pojazd dla grupy', 'na zapytanie, potwierdzamy przed rezerwacją'),
    ]),
    'ro': ('ro/tur-atv-makadi-bay-dimineata.html', 'Ce', 'Preț', [
        ('Adult, de persoană', 'de la 24 €'),
        ('Copil 0-5 ani', 'gratuit'),
        ('Copil 6-11 ani', 'jumătate de preț'),
        ('Copil de la 12 ani', 'preț întreg'),
        ('Familie sau grup', 'preț special la cerere; suma depinde de mărimea grupului'),
        ('Vehicul propriu pentru grup', 'la cerere, confirmăm înainte de rezervare'),
    ]),
    'sv': ('sv/quad-makadi-bay-morgon.html', 'Vad', 'Pris', [
        ('Vuxen, per person', 'från 25 €'),
        ('Barn 0-5 år', 'gratis'),
        ('Barn 6-11 år', 'halva priset'),
        ('Barn från 12 år', 'fullt pris'),
        ('Familj eller grupp', 'specialpris på förfrågan; beloppet beror på gruppens storlek'),
        ('Eget fordon för gruppen', 'på förfrågan, vi bekräftar före bokningen'),
    ]),
}


def tabelle(kopf_a, kopf_b, zeilen):
    out = [MARKER, '<table class="preis"><tr><th>%s</th><th>%s</th></tr>' % (kopf_a, kopf_b)]
    for a, b in zeilen:
        out.append('<tr><td>%s</td><td>%s</td></tr>' % (a, b))
    out.append('</table>')
    return '\n'.join(out)


def ersetze(lang):
    pfad, kopf_a, kopf_b, zeilen = TABELLEN[lang]
    h = io.open(pfad, encoding='utf-8').read()
    neu = tabelle(kopf_a, kopf_b, zeilen)
    if MARKER in h:
        h = re.sub(r'(?s)<!-- preistabelle:v2 -->\s*<table class="preis">.*?</table>', neu, h, count=1)
        status = 'aktualisiert'
    else:
        t = re.search(r'(?s)<table class="preis">.*?</table>', h)
        if t:
            h = h[:t.start()] + neu + h[t.end():]
            status = 'Tabelle ersetzt'
        else:
            u = None
            for m in re.finditer(r'(?s)<ul>(?:(?!</ul>).)*?</ul>', h):
                if '€' in m.group(0):
                    u = m
            if not u:
                return lang, 'KEIN PREISBLOCK'
            h = h[:u.start()] + neu + h[u.end():]
            status = 'Liste ersetzt'
    io.open(pfad, 'w', encoding='utf-8').write(h)
    return lang, status


if __name__ == '__main__':
    for lang in TABELLEN:
        print(*ersetze(lang))
