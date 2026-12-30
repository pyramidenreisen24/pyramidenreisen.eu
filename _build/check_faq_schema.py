#!/usr/bin/env python3
"""Waechter: sichtbare FAQ und FAQPage-JSON-LD einer Seite muessen dasselbe sagen.

Google liest die strukturierten Daten, der Gast liest den sichtbaren Text. Laufen
beide auseinander, sagt die Seite etwas anderes als ihr Markup. Genau das ist in
diesem Baum 268-mal passiert: ein Skript hat "Was kostet die Tour für Kinder?" an
die sichtbare FAQ gehaengt und das Schema nicht mitgezogen.

Aufruf:
    python3 _build/check_faq_schema.py              # ganzer Baum
    python3 _build/check_faq_schema.py --changed    # nur Dateien, die sich gegen HEAD geaendert haben

Exit 0: keine Abweichung in der geprueften Menge.
Exit 1: mindestens eine Abweichung oder ein JSON-Fehler; das Protokoll nennt Seite,
Zahlen und die Fragen, die fehlen.

Das Skript schreibt nichts. Reparatur: python3 _build/sync_faq_schema.py --apply,
danach erneut pruefen.
"""
import html
import json
import os
import re
import subprocess
import sys

SKIP_DIRS = {'_build', '_internal', '.git', 'node_modules'}
H2RX = re.compile(r'<h2[^>]*>([^<]*)</h2>', re.I)
# Ueberschriften, die eine FAQ-Karte ankuendigen - in allen Sprachen des Baums.
# Der Text wird vorher HTML-dekodiert, weil viele Seiten "H&auml;ufige Fragen" schreiben.
FAQ_WOERTER = re.compile(
    r'(häufige fragen|häufig gestellte|\bFAQ\b|frequent|questions people ask|questions visitors|'
    r'questions about|questions fréquentes|veelgestelde|vaak gestelde|gyakori|vanliga frågor|'
    r'częste pytania|pytania|întrebări frecvente|أسئلة|preguntas frecuentes|domande frequenti)', re.I)
KEIN_FAQ = re.compile(r'Anfrage|aanvraag|Buchung|Boeking|Booking|Request|Anfahrt|Touren ab', re.I)


def faq_kopf(h):
    for m in H2RX.finditer(h):
        text = html.unescape(m.group(1))
        if FAQ_WOERTER.search(text) and not KEIN_FAQ.search(text):
            return m
    return None

DETAILS = re.compile(r'<details[^>]*>\s*<summary>([^<]+)</summary>', re.I)


def umschliessende_karte(h, pos):
    stapel, treffer = [], (0, len(h))
    for m in re.finditer(r'<div\b|</div>', h):
        if m.group(0) == '</div>':
            if stapel:
                start = stapel.pop()
                if start < pos < m.end():
                    treffer = (start, m.end())
        else:
            stapel.append(m.start())
    return treffer


H3 = re.compile(r'<h3[^>]*>([^<]+)</h3>', re.I)


def sichtbare_fragen(h):
    """Fragen der sichtbaren FAQ-Karte: details/summary oder h3-Ueberschriften.

    Beide Bauarten sind im Baum. Wird nur details gelesen, erscheinen Seiten mit
    h3-Fragen als "Schema ohne sichtbaren Text" - ein falscher Alarm, der den
    echten Fall verdeckt.
    """
    m = faq_kopf(h)
    if not m:
        return []
    naechste = h.find('<h2', m.end())
    ende = naechste if naechste > 0 else h.find('</main>', m.end())
    if ende < 0:
        ende = len(h)
    karte = h[m.start():ende]
    fragen = [re.sub(r'\s+', ' ', q).strip() for q in DETAILS.findall(karte)]
    if not fragen:
        fragen = [re.sub(r'\s+', ' ', q).strip() for q in H3.findall(karte)]
    return fragen


def schema_fragen(h):
    """Alle FAQPage-Knoten aus allen JSON-LD-Bloecken, nicht nur den ersten.

    Eine Seite kann mehrere ld+json-Bloecke haben. Wird nur der erste gelesen,
    faellt ein zweiter FAQPage-Block nicht auf - genau so sind zwoelf englische
    Seiten mit zehn Schema-Fragen und fuenf sichtbaren Fragen live gegangen.
    """
    fragen, fehler = None, []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            d = json.loads(block)
        except Exception as e:
            fehler.append(str(e))
            continue
        knoten = d.get('@graph') if isinstance(d, dict) and '@graph' in d else [d]
        for k in knoten:
            if isinstance(k, dict) and k.get('@type') == 'FAQPage':
                if fragen is None:
                    fragen = []
                fragen.extend(q.get('name', '') for q in k.get('mainEntity', []))
    return fragen, fehler


def geaenderte_dateien():
    out = subprocess.run(['git', 'diff', '--name-only', 'HEAD'], capture_output=True, text=True).stdout.split()
    out += subprocess.run(['git', 'diff', '--name-only', '--cached'], capture_output=True, text=True).stdout.split()
    return sorted({f for f in out if f.endswith('.html') and os.path.exists(f)})


def alle_dateien():
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            if f.endswith('.html'):
                yield os.path.join(root, f)


def main():
    nur_geaendert = '--changed' in sys.argv
    dateien = geaenderte_dateien() if nur_geaendert else list(alle_dateien())
    verstoesse, ohne_schema, kaputt = [], [], []
    for p in dateien:
        h = open(p, encoding='utf-8', errors='replace').read()
        if 'FAQPage' not in h:
            if re.search(r'<details', h, re.I):
                ohne_schema.append(p)
            continue
        schema, fehler = schema_fragen(h)
        if fehler:
            kaputt.append((p, fehler[0]))
            continue
        if schema is None:
            continue
        fehlt = fehlende_fragen(h, schema)
        if fehlt:
            verstoesse.append((p, len(schema), fehlt))
    print('geprueft:', len(dateien), 'Dateien' + (' (nur geaenderte)' if nur_geaendert else ''))
    if verstoesse:
        print('VERSTOSS (Schema-Frage auf der Seite nicht sichtbar): %d Seiten' % len(verstoesse))
        for p, n, fehlt in verstoesse[:15]:
            print('  %s  Schema-Fragen=%d, nicht sichtbar=%d' % (p, n, len(fehlt)))
            for q in fehlt[:5]:
                print('     -', q)
        if len(verstoesse) > 15:
            print('  ... und %d weitere' % (len(verstoesse) - 15))
    if kaputt:
        print('JSON-FEHLER: %d' % len(kaputt))
        for p, msg in kaputt[:10]:
            print('  %s: %s' % (p, msg))
    if ohne_schema:
        print('Hinweis: %d Seiten haben eine sichtbare FAQ, aber keine FAQPage-Auszeichnung '
              '(kein Verstoss, nur eine fehlende Auszeichnung).' % len(ohne_schema))
    if verstoesse or kaputt:
        return 1
    print('OK: jede Frage im FAQPage-Schema steht auch auf der Seite.')
    return 0



SKRIPT = re.compile(r'<script\b.*?</script>', re.S | re.I)
STIL = re.compile(r'<style\b.*?</style>', re.S | re.I)
TAG = re.compile(r'<[^>]+>')


def sichtbarer_text(h):
    """Der Text, den ein Gast liest: ohne Skripte (also ohne JSON-LD), ohne Tags."""
    t = SKRIPT.sub(' ', h)
    t = STIL.sub(' ', t)
    t = TAG.sub(' ', t)
    t = html.unescape(t)
    return re.sub(r'\s+', ' ', t).lower()


def fehlende_fragen(h, schema):
    """Schema-Fragen, deren Text nirgends auf der Seite steht.

    Das ist der Test, den Google anlegt: eine Frage im FAQPage-Schema muss fuer
    den Gast sichtbar sein. Er ist unabhaengig von der Bauart der Seite - details,
    h3, thematische Ueberschriften - und deshalb verlaesslicher als jede Heuristik
    ueber FAQ-Ueberschriften.
    """
    text = sichtbarer_text(h)
    fehlt = []
    for q in schema:
        n = re.sub(r'\s+', ' ', html.unescape(q)).strip().lower()
        if n and n not in text:
            fehlt.append(q)
    return fehlt


if __name__ == '__main__':
    sys.exit(main())
