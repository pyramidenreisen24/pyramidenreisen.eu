# Sprachfassungen der Tourseiten: wie sie gebaut werden

Jede Seite enthaelt nur eine Sprache. Kein Verweis auf eine deutsche Seite, kein
Hinweis auf fehlende Uebersetzungen. Inhalte kommen aus der deutschen Seite,
Zahlen, Preise, Dauer und Inklusivleistungen ebenfalls.

## Dateien

- `_build/sprach_seiten.py` - baut eine Seite. Aufruf:
  `python3 _build/sprach_seiten.py _build/sprach/<name>.json`
- `_build/sprach_gruppe.py` - traegt die neue Seite in hreflang und Sprachleiste
  aller vorhandenen Fassungen ein (beide Richtungen). Aufruf mit derselben Datei.
- `_build/sprach_sitemap.py` - Eintrag in `sitemap-<lang>.xml`.
- `_build/sprach/<lang>-<tour>.json` - Spezifikation je Seite: Quelle, Spender,
  Titel, Beschreibung, Bild, Preis, Breadcrumb, Leistentexte, WhatsApp-Text und
  die Uebersetzungstabelle.
- `_build/<lang>-common.json` - gemeinsamer Uebersetzungsspeicher (deutsch ->
  Zielsprache). Was dort steht, muss in der Seitendatei nicht wiederholt werden.
- `_build/sprach-links.json` - Gruppen, die in `sprachgruppen.json` fehlen, zum
  Beispiel der Boots-Hub in nl/pl/hu.

## Aufbau einer Seite

Kopf, Navigation, Fuss und die feste Leiste kommen aus einer bestehenden Seite
derselben Sprache (Spender). Der Inhalt kommt aus der deutschen Seite: jeder
Textknoten wird ueber die Tabelle ersetzt, fehlt ein Eintrag, bricht der Lauf ab
und nennt den Knoten. Damit kann keine Uebersetzung verrutschen.

Der Kopf wird nachgezogen: Titel, Beschreibung, canonical, hreflang (aus der
deutschen Seite plus neue Fassung, x-default auf Deutsch), og- und twitter-Angaben,
Bildmasse aus der deutschen Seite. Die strukturierten Daten werden aus der
deutschen Seite uebersetzt und umgehaengt; ItemList-Eintraege ohne Fassung in der
Zielsprache fallen weg. Die Sprachleiste ist die der deutschen Seite, nur der
Eintrag der Zielsprache zeigt auf die neue Seite - die anderen behalten ihre
echte Fassung oder ihren Hub.

Interne Verweise werden ueber `sprachgruppen.json` auf die Zielsprache
umgehaengt. Gibt es keine Fassung, bleibt der Text stehen und der Verweis
entfaellt. Ausnahmen: `/impressum.html` bleibt (Rechtstext), `/` wird zur
Sprachstartseite.

Die Kartenpunkte stehen als JSON im Attribut `data-map`; Namen und Hinweise
werden mit uebersetzt, sonst zeigt die Karte deutsche Ortsbezeichnungen.

WhatsApp: `201281758065` in allen Sprachen ausser Deutsch (dort
`201026134719`) - im Formular, in der Leiste und in den vorbefuellten Texten.
Der vorbefuellte Text ist in der Sprache der Seite.

## Pruefungen im Generator

`html lang`, canonical, hreflang eigene Sprache und x-default, nur die richtige
WhatsApp-Nummer, `data-preis`, Preis in der Leiste, keine deutschen Reste im
Text, keine internen Verweise ausserhalb der Zielsprache, `og:image:alt` gesetzt.

## Auslieferung

Kein Push aus der Sandbox. Pro Paket ein Bundle und ein Patch:
`git bundle create <datei> <basis>..HEAD` und `git format-patch -1 HEAD`.
Der Patch wird in einer Arbeitskopie der Basis mit `git am` geprueft, danach
muss der Baum identisch sein. Probedateien und Screenshots gehoeren nicht in den
Commit.

## Stand 29.12.2026, Paket 1: Utopia Island in nl, pl, hu

Gebaut: `nl/utopia-eiland-hurghada.html`, `pl/wyspa-utopia-hurghada.html`,
`hu/utopia-sziget-hurgada.html`. Gruppe: de, en, fr, ro plus die drei neuen.
Uebersetzungsspeicher: `nl-common.json` neu angelegt, `pl-common.json` und
`hu-common.json` ergaenzt.

## Offene Punkte

- Die deutsche Seite sagt an einer Stelle, Utopia Island liege noerdlich von
  Hurghada, an einer anderen bei Soma Bay im Sueden. Die Uebersetzungen geben
  beides woertlich wieder; die deutsche Fassung muss entschieden werden.
- In `pl-common.json` steht fuer "Unverbindlich anfragen" die Schreibweise
  "Zapytaj bez zobowiązan" (ohne ń). Kommt auf allen polnischen Seiten vor.
- Der Fuss verweist in allen Sprachfassungen auf `/warum-pyramiden-reisen-eu.html`
  (deutsch). Betrifft alle Seiten, nicht nur die neuen.
- Der Boots-Hub fehlte in `sprachgruppen.json` fuer nl/pl/hu; ersatzweise in
  `_build/sprach-links.json` eingetragen. Besser dort korrigieren.

## Preise: der Generator nimmt immer den deutschen Preis

`sprach_seiten.py` setzt den Preis aus der deutschen Seite (Offer-Knoten, Rueckfall
Preisleiste) und bricht ab, wenn die Spec etwas anderes angibt. Fuer Rumaenisch gilt
aber 5 % weniger. Deshalb: Seite bauen, danach den Preis nachziehen - `data-preis`,
`"price"` im TouristTrip, Preisleiste, Titel und Beschreibung. Die Uebersetzungen
muessen den rumaenischen Preis von Anfang an nennen. Beispiel: Bianca Island 75 €
deutsch, 71 € rumaenisch (Dez 29).
