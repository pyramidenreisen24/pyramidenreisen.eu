# Hotelseiten: wie sie gebaut werden

Jede Hotelseite zeigt nur die Abholung: Name, Gebiet, Fahrzeit zum Bootsanleger,
welche Touren dort abholen, Ablauf der Abholung, Weg zur Anfrage. Kein Stern,
keine Bewertung, keine Zimmerzahl, keine Aussage zur Qualitaet, keine Partnerschaft.

## Dateien

- `_build/hotels_abholung.py` - baut je Hotel eine deutsche und eine englische Seite.
  Aufruf: `python3 _build/hotels_abholung.py --data /tmp/hotels-batchN.json`
- `_build/hotels_hub.py` - traegt die gebauten Seiten in den Hotel-Hub
  (`hotels/index.html`, `en/hotels/index.html`, Block zwischen den Markern
  HOTEL-ABHOLUNG:START/END) und in `sitemap-de.xml` / `sitemap-en.xml` ein.
  Erwartet `/tmp/hotels-registry.json` mit `[{name, area, slug, lang:['de','en']}]`.
- `_build/hotels-offen.json` - die noch nicht gebauten Hotels aus OpenStreetMap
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

`_build/hotels-offen.json` ist nach Namen abgeglichen, nicht nach Lage. Ein paar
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

## Abgleich vor jeder Charge (Stand 29.12.2026)

`_build/hotels-offen.json` ist jetzt nach dem Abgleich mit `hotels/*.html` aufgeteilt:
`offen`, `gebaut` (Seite existiert, bei anderem Namen mit `seite`), `pruefen` (mit
`grund`), `ausgeschlossen` (mit `grund`). Nur `offen` bauen.

Bekannte Doppelungen: "The Three Corners Rihanna Resort" = `three-corners-rihana-resort-el-gouna`,
"Jungle Aqua Park Resort" = `pickalbatros-jungle-aqua-park-neverland-hurghada`,
"JAZ Elite Asteria" = `jaz-asteria-sahl-hasheesh`, "Iberotel Casa Del Mar" = `jaz-casa-del-mar-resort`,
"Sentido Mamlouk Palace" = `sunrise-mamlouk-palace-resort`, "Hawaii Le Jardin" = `sunrise-azalea-aqua-park-resort`,
"Steigenberger Makadi Golf" = `steigenberger-makadi`, "Seagull Beach Club" = `seagull-beach-resort-hurghada`,
"Arabia Azur" = `arabella-azur-resort` (Schreibfehler in OpenStreetMap, 210 m Abstand).

## Regeln, die dazugekommen sind

- Namen: gegen die offizielle Hotelseite pruefen. Kein Beleg, keine Seite: `pruefen` mit Grund.
- Touren: nur was in diesem Gebiet abholt. Gebietsfremde Titel (z.B. "Pferde reiten Hurghada"
  auf einer Safaga-Seite) werden entfernt, solange mindestens vier eigene Touren bleiben;
  sonst bleibt die Gebietsliste stehen, weil diese Touren laut ihrer eigenen Seite dort abholen.
- Hub-H1 ohne Zahl ("die Haeuser, die wir geprueft haben"), Hub-Datum auf den Tag des Laufs.
- Unter den Fakten steht der Hinweis, dass Fahrzeit und Strecke die berechnete Route
  von der New Marina Hurghada sind.

## Charge 7b: sechs Stadthotels (29.12.2026)

Sechs Haeuser, die auf main (293de8cd) noch keine Seite hatten: Lamera Hotel, Hun Summer
Resort, Dexon Roma Hotel & Aqua Park, El Tabia Hotel, Hurghada Dreams, New Ramoza Hotel.
Betreiberdomain bei Lamera (lamerahotel.com) und Dexon Roma (dexonhotels.com), sonst zwei
unabhaengige Listungen: Hun Summer (redseahub, hotels1000, yandex maps), El Tabia
(HostelsClub, a-1hotels), Hurghada Dreams (Expedia, Kayak, Karta), New Ramoza (Trip.com,
ZenHotels, admiral.travel, Roomundo).

Offizielle Schreibweise statt OpenStreetMap: Hun summer -> Hun Summer Resort, Tabia Hotel ->
El Tabia Hotel, Roma Hotel managed by DEXON Hotel -> Dexon Roma Hotel & Aqua Park,
Hurghada Dreams Hotel -> Hurghada Dreams.

`_build/hotels-offen.json` auf dieser Basis nachgezogen: 42 Eintraege auf gebaut (die sechs,
die 14 der Charge 7 des Vorgaengers und 22 Schreibvarianten, die schon eine Seite hatten),
18 auf pruefen mit Grund. Offen bleiben 39.

Vor jeder Charge `git fetch origin` und die Kandidaten gegen `hotels/*.html` auf dem
aktuellen main abgleichen, nicht gegen den Stand vom Beginn des Laufs. Zwei Laeufe parallel
haben sonst dieselben Haeuser doppelt gebaut.

## Charge 8: elf Stadthotels in Hurghada, vier in Safaga (29.12.2026)

Hurghada: Golf Hotel, Cindrella Hotel, Elaria Hotel, La Perla Hotel, Al Mashrabiya Beach
Resort, Desert Inn Hotel, Les Rois Hotel, Hurghada Porto View, La Boutique Residence, Rewaya
Majestic Resort, Golden 5 Topaz Suites Hotel. Safaga: Ali Baba Hotel, Toubia Hotel, El Jawhara
Inn, Dolphin Hotel Safaga.

Belege: Betreiberdomain bei Elaria (elaria-hotel.com), La Perla (laperlahotel-eg.com),
Hurghada Porto View (hurghadaportoview.com), Rewaya (rewaya-resorts.com), Ali Baba
(hotel-alibaba.com), El Jawhara Inn (booking + hotels1000 + Google hotels); sonst zwei
unabhaengige Listungen (Booking, Expedia, Kayak, Hotels.com, Tripadvisor, ZenHotels,
Hotelplanner, Trivago, Destinia, freedom-divers).

Offizielle Schreibweise statt OpenStreetMap: Hotel Cindrella -> Cindrella Hotel, Elaria ->
Elaria Hotel, La Perla -> La Perla Hotel, Al Mashrabiya -> Al Mashrabiya Beach Resort,
Desert Inn -> Desert Inn Hotel, Les Rois -> Les Rois Hotel, Hurghada porto view -> Hurghada
Porto View, La Boutique -> La Boutique Residence, Toppaz Golden 5 Hotel -> Golden 5 Topaz
Suites Hotel, Ali Baba (Safaga) -> Ali Baba Hotel, Dolphin Hotel -> Dolphin Hotel Safaga.

Ali Baba in Safaga ist nicht das Ali Baba Palace Resort in Hurghada, deshalb eigene Seite.

In `pruefen` mit Grund: Basma Hotel, Nile Hotel, Orca Village (2023 geschlossen), Sunrise
Romance Resort (evtl. KaiSol Romance), Palm Beach Piazza (Apartment), Lemon & Soul Makadi Bay
(nur Makadi Garden belegt), Summerland, Fun&Sun Family, Lavanda beach resort, Palma Resort,
Aqua Fun, Grand Solei Moon Valley, Neverland City, Gravity, El Goundol Hotel.

Safaga-Seiten zeigen nur die vier Safaga-Touren, die dort abholen. Offen bleiben neun.

## Charge 9: die letzten acht Haeuser (29.12.2026)

Panorama Bungalows Resort El Gouna, Snafer Hotel, Makadi Heights Hotel, Serenity Alma
Heights, Eagles Paradise Abu Soma Resort, El Manzil, Nemo Dive Club & Hotel, SRNTY Sahl
Hasheesh. Belege: Betreiberdomain bei Panorama (panorama-resorts.com), Serenity
(serenitygroupegypt.com), Eagles Paradise (paradiseabusoma.com), El Manzil
(elmanzil-safaga.com), Nemo (nemodive.com), SRNTY (srntyhotels.com), Makadi Heights
(makadiheights.com); Snafer Hotel ueber yellowpages.com.eg, opentravelguide und ostrovok.

Offizielle Schreibweise statt OpenStreetMap: Panorama -> Panorama Bungalows Resort El Gouna,
Eagle Paradise Abu Soma -> Eagles Paradise Abu Soma Resort, Nemo -> Nemo Dive Club & Hotel,
Srnty -> SRNTY Sahl Hasheesh.

Reemyvera Resort hatte schon eine Seite (reemyvera-resort-marina) und wurde nur als gebaut
markiert.

Damit ist `offen` leer: 90 Eintraege gebaut, 37 in `pruefen` mit Grund, 9 in
`ausgeschlossen` mit Grund.

## Hotelseiten als Buchungsseite (29.12.2026)

`_build/hotel_buchung.py` setzt je Hotelseite eine Karte "Touren ab {Hotel}: Preis, Dauer und
Anfrage": Tabelle mit Tour, Preis, Dauer und Anfrage-Link, darunter das Anfrageformular der
Tourseite mit einer Tour-Auswahl, in der jede Option ihren Preis und ihre Einheit traegt.

- Auswahl: nur Touren, deren Tourseite das Gebiet des Hotels im Block "Anfahrt je Abholgebiet"
  fuehrt, gefiltert nach Region (Hurghada mit El Gouna, Makadi, Sahl Hasheesh, Soma Bay; Safaga;
  Marsa Alam mit Port Ghalib und El Quseir), dann nach Gebiet im Titel, Reihenfolge der Tourenart
  und Transferzeit. Hoechstens sechs. Mehrtagestouren und Kreuzfahrten bleiben draussen.
- Preis und Dauer werden woertlich von der Tourseite uebernommen, nichts wird gerechnet und
  nichts je Hotel veraendert. Fehlt eine Dauer, steht "nach Absprache" oder "auf Anfrage".
- `buchung.js` setzt beim Wechsel der Tour Preis und Einheit aus der Option
  (`data-preis`, `data-einheit`); ohne diese Attribute bleibt alles wie vorher.
- Rueckweg: `--touren` setzt auf jeder beteiligten Tourseite die Karte "Hotels, die auf dieser
  Tour abholen" mit zehn Haeusern (die Buchungsseiten zuerst, dann nach Fahrzeit) und Links zu
  Hotel-Hub und Gebietsseite.
- Der alte, angehaengte Block "Touren mit Abholung in diesem Hotel" entfaellt, weil er auf
  jeder Seite dieselben sechs Touren und den falschen Gebiets-Hub zeigte.

Aufruf: `python3 _build/hotel_buchung.py <slug> ...` und `python3 _build/hotel_buchung.py --touren <slug> ...`

Erste zehn Haeuser nach Suchnachfrage in der Search Console (Hotelnamen als Suchanfragen,
letzte drei Monate): Three Corners Sea Beach (Marsa Alam), Amarina Abu Soma, Pickalbatros
Citadel, Baron Palace, Tropitel Sahl Hasheesh, Jaz Makadina, Steigenberger Ras Soma, Premier
Le Reve, Sultan Bey El Gouna, Moevenpick El Gouna.
