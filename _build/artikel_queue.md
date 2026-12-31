# Artikel-Warteschlange

Stand: 29.12.2026. Diese Datei liegt im Repo, damit sie einen Neustart ueberlebt.
Regel je Artikel: eine Sprache zuerst (deutsch), dann die sieben anderen Fassungen,
hreflang gegenseitig, Magazin mit `python3 _build/magazin.py` neu erzeugen.
Themen sind aus den Artikellisten der Wettbewerber abgeleitet (Memnon, Luxreisen,
Marsa Alam Tours) und in unserem eigenen Winkel geschrieben, nicht abgeschrieben.
Preisregel: keine Zahl ohne Beleg. Wenn sich kein Beleg findet, wird die Frage ohne
Zahl beantwortet. Eigene Preise nur, wie sie auf unseren Seiten stehen.

| # | Thema | Sprache | Status |
|---|-------|---------|--------|
| 1 | Nilkreuzfahrt mit Kindern: welche Schiffe, welche Naechte, was Kinder mitmachen | de | in Arbeit |
| 2 | Schnorcheln ohne Schwimmen koennen: was geht, was nicht | de | deutsch fertig 30.12., sieben Uebersetzungen offen |
| 3 | Was kostet ein Taxi in Hurghada (mit Quellen) | de | offen |
| 4 | Quad-Tour mit Kindern: ab welchem Alter, was die Veranstalter verlangen | de | deutsch fertig 30.12., sieben Uebersetzungen offen |
| 5 | Hurghada im August: Hitze, Wind und was trotzdem geht | de | offen |
| 6 | Impfungen und Gesundheit in Aegypten: was offizielle Stellen empfehlen | de | offen |
| 7 | Bargeld, Karten und Wechseln in Hurghada | de | offen |
| 8 | Sahl Hasheesh, Makadi Bay oder Hurghada-Stadt: wo wohnen | de | offen |
| 9 | Delphine sehen: Hausriff oder Bootstour | de | offen |
| 10 | Kamelritt in Hurghada: wohin er fuehrt und was er kostet | de | offen |
| 11 | Sonnenfinsternis 2027 in Luxor: Anreise und Uebernachtung | de | offen |
| 12 | Nilkreuzfahrt: welche Kabine und welches Deck | de | offen |
| 13 | Schnorchelausruestung: kaufen oder leihen | de | offen |
| 14 | Hurghada mit Kleinkind: welche Touren wirklich gehen | de | offen |
| 15 | Wuestentour im Sommer: geht das ueberhaupt | de | offen |
| 16 | Tauchen ab 50: was moeglich ist und was der Arzt sagt | de | offen |
| 17 | Vom Flughafen ins Hotel: Taxi, Bus oder gebucht | de | offen |
| 18 | All inclusive oder Halbpension in Hurghada | de | offen |
| 19 | Wind und Wellen am Roten Meer: wann Bootstouren ausfallen | de | offen |
| 20 | Trinkgeld in Aegypten: wie viel, wo und wann | de | offen |

## Erledigt
- Massage nach der Wuestentour (29.12.2026, acht Sprachen)
- Hammam mit Kindern (29.12.2026, acht Sprachen)
- Ramadan in Aegypten 2027 (Polnisch nachgezogen am 29.12.2026)

## Hinweise
- Artikel-Neuzugang erscheint im Magazin nur, wenn der Article-Knoten ein
  datePublished traegt; danach `python3 _build/magazin.py` laufen lassen.
- Fusszeile und Navigation nicht von Hand anfassen, dafuer gibt es
  `_build/magazin_fusszeile.py` und `_build/fusszeile_alt.py`.

## Recherche-Notizen zu Thema 1 (Nilkreuzfahrt mit Kindern)
- Angebot im Baum: 7, 8, 9 (ab Hurghada und ab Luxor), 10, 11, 12, 14 und 16 Tage;
  dazu nilkreuzfahrt-2-tage-mit-abu-simbel-marsa-alam.html.
- Beispielpreis: 8-tage-aegypten-kairo-nilkreuzfahrt.html nennt 1.431 € pro Person.
  Preise stehen auf den jeweiligen Seiten und gehoeren nicht in den Artikeltext.
- Kinder: Das Buchungsformular erfasst Kinder bis 10 mit Alter ("Alter der Kinder").
  Einen festen Kinderpreis oder eine Altersgrenze nennt die Seite NICHT. Der Artikel
  darf deshalb keine Kinderalters-Regel behaupten, sondern erklaert, dass der Preis
  je Kind nach Alter bei der Buchung genannt wird.
- Kabine: "Kabine mit Vollpension" steht auf der Seite; Kategorie und Schiffsname
  nennt der Veranstalter je Termin.
- Was im Preis enthalten ist, steht auf den Tourseiten (Abholung, keine Anzahlung,
  Zahlung vor Ort, deutschsprachige Betreuung) - im Artikel nur verweisen, nicht neu beziffern.
