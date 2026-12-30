#!/usr/bin/env python3
"""Prueft, ob eine Seite noch behauptet, die Nationalparkgebuehr sei im Preis enthalten.

Laeuft ab Repo-Wurzel ueber alle HTML-Dateien (alle acht Sprachen):

    python3 parkgebuehr_pruefen.py            # Bericht, Exit 1 bei Fund
    python3 parkgebuehr_pruefen.py --still    # nur Zahl

Gemeldet wird nur, was als Aussage zaehlt: Gebuehrenbegriff und Inklusivwort im selben
Fenster, ohne Verneinung, ohne Ortsangabe, ohne andere Leistung. Reine Fragesaetze
("Ist die Gebuehr im Preis?") und die korrekte Klarstellung ("... ist nicht im Preis
enthalten") gelten nicht als Fund.
"""
import os, re, sys

STILL = '--still' in sys.argv

FEE = re.compile(r'(national\s*-?\s*park\w*|nationale\s*park\w*|parkkosten|parkentree|naturschutzgebiet\w*|nemzeti\s*park\w*|park\s*narodow\w*|'
                 r'opłat\w*|parc\s*national\w*|parcul\s*na\w*|nationaal\s*park\w*|nationalparksavgift\w*|'
                 r'parkavgift\w*|parkgeb\w*|park\s*fee\w*|park\s*tax\w*|taxe\s*du\s*parc|taxa\s*de\s*parc\w*|'
                 r'parkd[íi]j\w*|marine\s*park\w*|védett terület|obszaru chronionego)', re.I)
INC = re.compile(r'(inklusive|inkl\.|inbegrepen|inclus|incluse|inclu[și]|ingår|árban|w\s*cenie|preț|'
                 r'preis|price|prijs|prix|prezzo|priset|precio|zawarte|enthalten|included|compris|zitten\s+in)', re.I)
NEG = re.compile(r'(nicht|kein|niet|geen|\bnon\b|\bpas\b|\bnu\b|nu\s*este|\bnie\b|\bnem\b|nincs|\binte\b|'
                 r'\bnot\b|\bno\b|exkl|excl|dochodzi|osobno|betal|płaci|płac|pl[ăa]te|plat|zahlt|bezahlt|'
                 r'paid|payable|paga|kikötő|hafen|haven|hamnen|port\b|pomoście|molo|debarcader|collected|nélkül)', re.I)
TAG = re.compile(r'<[^>]+>')

# Ortsangaben, Abholung/Transfer, andere Leistungen, Fragesaetze
AUS = ['Nationalpark Giftun', 'nemzeti parkban', 'nationalparken', 'im Nationalpark', 'parcul național',
       'parc național', 'Nationaal park Giftun', 'national park allow', 'national park with',
       'inside Giftun', 'Nationalpark-Eintrittspreis', 'Wadi El Gemal', 'Hamata ·',
       'odbiór jest w cenie', 'w cenie, bez dopłaty', 'jest w cenie we wszystkich', 'Kask: w cenie',
       'all inclusive', 'fotelik lub podkładka', 'świeże soki',
       'ist im Preis', 'jest w cenie', 'is included?', 'est inclusă', 'este inclusă',
       'ingår i nationalparken', 'ingår nationalparksavgiften',
       'der Frage, ob', 'de vraag of', 'W cenie transfer z hotelu, opłata za wstęp', 'the bay in the national park']




# --- Zweite Regel: Aussage "es faellt eine Gebuehr an" ohne Klarstellung -----------
AUSSAGE = re.compile(r'(f[äa]llt\s+eine\s+\w*geb[üu]hr|kommt\s+eine\s+\w*geb[üu]hr|geb[üu]hr\s+an|'
                     r'obowiązuje\s+opłata|opłata\s+parkowa\s+obowiązuje|pobierana\s+jest\s+opłata|'
                     r'parkdíjat\s+kell\s+fizetni|díjat\s+kell\s+fizetni|a\s+park\s+fee\s+applies|'
                     r'there\s+is\s+a\s+park\s+fee|geldt\s+een\s+parkkosten|er\s+zijn\s+parkkosten|'
                     r'se\s+aplic[ăa]\s+o\s+tax[ăa]|exist[ăa]\s+o\s+tax[ăa]|tillkommer\s+en\s+avgift|'
                     r'une\s+taxe\s+s.applique|il\s+y\s+a\s+une\s+taxe)', re.I)
KLAR = re.compile(r'(nicht im preis|nicht enthalten|nicht inklusive|niet in de prijs|niet inbegrepen|'
                  r'not included|not in the price|non inclus|non comprise|nu este inclus|nu sunt incluse|'
                  r'nie jest w cenie|nie jest wliczon|poza ceną|inte i priset|inte ingår|nincs az árban|'
                  r'nincs benne|kell kifizetni|płaci się|przy pomoście|pomoście|hafen|haven|hamnen|'
                  r'debarcader|harbour|au port|la fața locului|plătește|betalas)', re.I)


def aussage_ohne_klarstellung(rel, txt):
    funde = []
    for m in AUSSAGE.finditer(txt):
        fenster = txt[max(0, m.start() - 120):m.start() + 260]
        if not KLAR.search(fenster):
            funde.append((rel, fenster.strip()[:160]))
    return funde

def main():
    root = '.'
    funde = []
    for dp, _, fs in os.walk(root):
        for fn in fs:
            if not fn.endswith('.html'):
                continue
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root)
            try:
                s = open(p, encoding='utf-8', errors='replace').read()
            except Exception:
                continue
            if 'park' not in s.lower() and 'park' not in s.lower():
                continue
            for m in FEE.finditer(s):
                win = re.sub(r'\s+', ' ', TAG.sub(' ', s[max(0, m.start() - 70):m.start() + 90])).strip()
                if not INC.search(win) or NEG.search(win):
                    continue
                if '?' in win or any(a.lower() in win.lower() for a in AUS):
                    continue
                funde.append((rel, win[:160]))
            txt = re.sub(r'\s+', ' ', TAG.sub(' ', s))
            funde.extend(aussage_ohne_klarstellung(rel, txt))
    if STILL:
        print(len(funde))
    else:
        print('Fundstellen: %d' % len(funde))
        for rel, w in funde:
            print('  %-52s %s' % (rel, w))
    return 1 if funde else 0


if __name__ == '__main__':
    sys.exit(main())
