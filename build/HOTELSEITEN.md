# Hotelseiten: wie sie gebaut werden

Jede Hotelseite zeigt nur die Abholung: Name, Gebiet, Fahrzeit zum Bootsanleger,
welche Touren dort abholen, Ablauf der Abholung, Weg zur Anfrage. Kein Stern,
keine Bewertung, keine Zimmerzahl, keine Aussage zur Qualitaet, keine Partnerschaft.

## Dateien

- `build/hotels_abholung.py` - baut je Hotel eine deutsche und eine englische Seite.
  Aufruf: `python3 build/hotels_abholung.py --data /tmp/hotels-batchN.json`
- `build/hotels_hub.py` - traegt die gebauten Seiten in den Hotel-Hub
  (`hotels/index.html`, `en/hotels/index.html`, Block zwischen den Markern
  HOTEL-ABHOLUNG:START/END) und in `sitemap-de.xml` / `sitemap-en.xml` ein.
  Erwartet `/tmp/hotels-registry.json` mit `[{name, area, slug, lang:['de','en']}]`.
- `build/hotels-offen.json` - die noch nicht gebauten Hotels aus OpenStreetMap
  mit Gebiet, Koordinaten, Fahrzeit und Strecke.

## Datenherkunft

- Liste: OpenStreetMap ueber Overpass, `tourism=hotel|resort`, Gebiet Hurghada bis
  Safaga, Datenstand 28.12.2026. 417 Treffer, 320 mit Namen, nach Abgleich 267,
  nach Aussortieren von Apartments/Hostels/Marinas 243.
- Fahrzeit und Strecke: OSRM-Route (OpenStreetMap-Straßenetz) von der New Marina
  Hurghada zum Koordinatenpunkt. Auf der Seite steht sie als "etwa X Minuten",
  weil sie je nach Verkehr schwankt. Bezugspunkt ist der Bootsanleger, nicht der
  Flughafen; die Transfer-Seiten rechnen zum Flughafen und weichen deshalb ab.
- Namen: bei den Chargen 1 bis 4 gegen die offizielle Hotelseite geprueft.
  Ab Charge 5 gilt die Vorgabe, dass Existenz und Lage aus OpenStreetMap reichen;
  dann steht auf der Seite keine Aussage ueber das Haus, nur die Abholung.
- Fehlt zu einem Haus die Lage, entfallen "Fahrt zum Boot" und "Straßenroute";
  die Seite sagt dann nur, dass die Abholzeit per WhatsApp vor der Tour bestaetigt wird.

## Vor der naechsten Charge pruefen

`build/hotels-offen.json` ist nach Namen abgeglichen, nicht nach Lage. Ein paar
Schreibvarianten sind noch doppelt, zum Beispiel "The Three Corners Rihanna Resort"
(gebaut als three-corners-rihana-resort-el-gouna) und "Jungle Aqua Park Resort"
(gebaut als pickalbatros-jungle-aqua-park-neverland-hurghada). Vor dem Bauen gegen
`hotels/*.html` und `en/hotels/*.html` abgleichen, sonst entstehen zwei Seiten
fuer dasselbe Haus.

## Auslieferung

Kein Push aus der Sandbox. Pro Charge ein Bundle und ein Patch:
`git bundle create <datei> <basis>..HEAD` und `git format-patch -1 HEAD`.
Der Patch wird in einer Arbeitskopie der Basis mit `git am` geprueft, danach muss
der Baum identisch sein.
