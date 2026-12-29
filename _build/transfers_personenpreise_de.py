#!/usr/bin/env python3
"""Deutsche Stellen, die den Flughafentransfer noch "ab 15 EUR pro Person"
nannten. Sie nennen jetzt den Fahrzeugpreis der jeweiligen Strecke und
verlinken die Streckenseite statt der Hurghada-Seite.
Aufruf: python3 _build/transfers_personenpreise_de.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
EDITS = [
 ('el-gouna-ausfluege.html',
  '<p>Flughafentransfer: <a href="/transfer-hurghada.html">Transfer Hurghada Flughafen</a> ab 15 € pro Person.</p>',
  '<p>Flughafentransfer: <a href="/transfer-el-gouna.html">Transfer Hurghada Flughafen &ndash; El Gouna</a> ab 18 € pro Fahrzeug (PKW bis 3 Personen), 25 € im Van bis 8 Personen.</p>'),
 ('makadi-bay-ausfluege.html',
  '<p>Wenn Sie nur den Flughafentransfer brauchen: <a href="/transfer-hurghada.html">Transfer Hurghada Flughafen – Makadi Bay</a> ab 15 € pro Person.</p>',
  '<p>Wenn Sie nur den Flughafentransfer brauchen: <a href="/transfer-makadi-bay.html">Transfer Hurghada Flughafen – Makadi Bay</a> ab 21 € pro Fahrzeug (PKW bis 3 Personen), 30 € im Van bis 8 Personen.</p>'),
 ('sahl-hasheesh-ausfluege.html',
  '<p>Flughafentransfer: <a href="/transfer-hurghada.html">Transfer Hurghada Flughafen – Sahl Hasheesh</a> ab 15 € pro Person.</p>',
  '<p>Flughafentransfer: <a href="/transfer-sahl-hasheesh.html">Transfer Hurghada Flughafen – Sahl Hasheesh</a> ab 15 € pro Fahrzeug (PKW bis 3 Personen), 23 € im Van bis 8 Personen.</p>'),
 ('safaga-ausfluege.html',
  'und Flughafentransfer. Ab 15 € pro Person.',
  'und Flughafentransfer ab 22 € pro Fahrzeug.'),
 ('safaga-ausfluege.html',
  'Reiten am Strand und Flughafentransfer ab 15 € pro Person. Bezahlt wird erst vor Ort.',
  'Reiten am Strand und Flughafentransfer ab 22 € pro Fahrzeug. Bezahlt wird erst vor Ort.'),
 ('safaga-ausfluege.html',
  'Flughafentransfer ab 15 € pro Person. Bezahlt wird erst vor Ort.',
  'Flughafentransfer ab 22 € pro Fahrzeug (PKW bis 3 Personen), 30 € im Van bis 8 Personen. Bezahlt wird erst vor Ort.'),
 ('safaga-ausfluege.html',
  '<p>Beim Reiten ist der Transfer vom Hotel in Safaga im Preis enthalten. Der private Flughafentransfer kostet ab 15 € pro Person.</p>',
  '<p>Beim Reiten ist der Transfer vom Hotel in Safaga im Preis enthalten. Der private <a href="/transfer-safaga.html">Flughafentransfer</a> kostet ab 22 € pro Fahrzeug (PKW bis 3 Personen), 30 € im Van bis 8 Personen.</p>'),
 ('ratgeber/was-kostet-was-marsa-alam.html',
  'Wer nur den Flughafentransfer braucht: ab Hurghada zum Hotel ab 15 € pro Person.',
  'Wer nur den <a href="/flughafentransfer.html">Flughafentransfer</a> braucht: ab Hurghada zum Hotel ab 15 € pro Fahrzeug, nicht pro Person.'),
]
for f, alt, neu in EDITS:
    s = open(f, encoding='utf-8').read()
    if neu in s:
        print('schon erledigt', f); continue
    if s.count(alt) < 1:
        print('NICHT GEFUNDEN', f, alt[:50]); continue
    open(f, 'w', encoding='utf-8').write(s.replace(alt, neu, 1))
    print('geaendert', f)
