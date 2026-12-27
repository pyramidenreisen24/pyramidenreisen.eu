#!/usr/bin/env python3
"""Block "So läuft der Tag ab" mit den freigegebenen Zeiten."""
import re

SEITEN = {
 'de': 'luxor-ausflug-tal-der-koenige-karnak.html', 'en': 'en/luxor-day-trip-hurghada.html',
 'fr': 'fr/excursion-louxor-hurghada.html', 'nl': 'nl/luxor-excursie-hurghada.html',
 'sv': 'sv/luxor-utflykt-hurghada.html', 'pl': 'pl/wycieczka-do-luksoru-hurghada.html',
 'ro': 'ro/excursie-luxor-valea-regilor-karnak.html', 'hu': 'hu/luxor-kirandulas-hurgada.html'}
QUAD = {
 'de': 'quad-ausflug-makadi-bay-vormittag-wueste.html', 'en': 'en/quad-makadi-bay-morning.html',
 'fr': 'fr/quad-makadi-bay-matin.html', 'nl': 'nl/quad-makadi-bay-ochtend.html',
 'sv': 'sv/quad-makadi-bay-morgon.html', 'pl': 'pl/quad-makadi-bay-przed-poludniem.html',
 'ro': 'ro/tur-atv-makadi-bay-dimineata.html', 'hu': 'hu/quad-makadi-bay-delelott.html'}
FUENF = {
 'de': 'quad-ausflug.html', 'en': 'en/quad-bike-tours-hurghada.html', 'fr': 'fr/quad-safari-hurghada.html',
 'nl': 'nl/quad-safari-hurghada.html', 'sv': 'sv/quad-safari-hurghada.html', 'pl': 'pl/safari-quad-hurghada.html',
 'ro': 'ro/safari-atv-hurghada.html', 'hu': 'hu/quad-szafari-hurgada.html'}

KOPF = {'de': 'So läuft der Tag ab', 'en': 'How the day runs', 'fr': 'Le déroulement de la journée',
        'nl': 'Zo verloopt de dag', 'sv': 'Så går dagen', 'pl': 'Jak wygląda dzień',
        'ro': 'Cum decurge ziua', 'hu': 'Így telik a nap'}

LUXOR_TEXT = {
 'de': ('Abholung am Hotel gegen 05:30 Uhr, zurück gegen 20:00 Uhr. Der Tag dauert rund 14 bis 15 Stunden, die Tour findet täglich statt. Die genaue Abholzeit bestätigen wir bei der Buchung.',
        ['Abholung am Hotel – gegen 05:30 Uhr.', 'Fahrt nach Luxor – durch die Wüste, mit einer Pause unterwegs.',
         'Karnak und Tal der Könige – die Stationen des Tages.', 'Rückfahrt – Ankunft am Hotel gegen 20:00 Uhr.']),
 'en': ('Pickup at your hotel around 05:30, back around 20:00. The day lasts about 14 to 15 hours and runs daily. We confirm the exact pickup time when you book.',
        ['Pickup at the hotel – around 05:30.', 'Drive to Luxor – through the desert, with a break on the way.',
         'Karnak and the Valley of the Kings – the stops of the day.', 'Drive back – at your hotel around 20:00.']),
 'fr': ("Prise en charge à l’hôtel vers 05:30, retour vers 20:00. La journée dure environ 14 à 15 heures et a lieu tous les jours. Nous confirmons l’heure exacte de prise en charge à la réservation.",
        ['Prise en charge à l’hôtel – vers 05:30.', 'Route vers Louxor – à travers le désert, avec une pause en chemin.',
         'Karnak et la Vallée des Rois – les étapes de la journée.', 'Retour – à l’hôtel vers 20:00.']),
 'nl': ('Ophalen bij het hotel rond 05:30, terug rond 20:00. De dag duurt ongeveer 14 tot 15 uur en gaat dagelijks door. De precieze ophaaltijd bevestigen we bij de boeking.',
        ['Ophalen bij het hotel – rond 05:30.', 'Rit naar Luxor – door de woestijn, met een pauze onderweg.',
         'Karnak en het Dal der Koningen – de stops van de dag.', 'Terugreis – rond 20:00 bij het hotel.']),
 'sv': ('Upphämtning på hotellet omkring 05:30, tillbaka omkring 20:00. Dagen varar ungefär 14 till 15 timmar och turen går varje dag. Exakt upphämtningstid bekräftar vi vid bokningen.',
        ['Upphämtning på hotellet – omkring 05:30.', 'Färd till Luxor – genom öknen, med en paus på vägen.',
         'Karnak och Konungarnas dal – dagens stopp.', 'Återfärd – på hotellet omkring 20:00.']),
 'pl': ('Odbiór z hotelu około 05:30, powrót około 20:00. Dzień trwa około 14 do 15 godzin, wycieczka odbywa się codziennie. Dokładną godzinę odbioru potwierdzamy przy rezerwacji.',
        ['Odbiór z hotelu – około 05:30.', 'Przejazd do Luksoru – przez pustynię, z postojem po drodze.',
         'Karnak i Dolina Królów – punkty dnia.', 'Powrót – w hotelu około 20:00.']),
 'ro': ('Preluare de la hotel în jurul orei 05:30, întoarcere în jurul orei 20:00. Ziua durează aproximativ 14 până la 15 ore, excursia are loc zilnic. Ora exactă de preluare o confirmăm la rezervare.',
        ['Preluare de la hotel – în jurul orei 05:30.', 'Drum spre Luxor – prin deșert, cu o pauză pe drum.',
         'Karnak și Valea Regilor – obiectivele zilei.', 'Întoarcere – la hotel în jurul orei 20:00.']),
 'hu': ('Elvitel a szállodától 05:30 körül, visszaérkezés 20:00 körül. A nap körülbelül 14–15 óra, a túra naponta indul. A pontos elviteli időt a foglalásnál igazoljuk vissza.',
        ['Elvitel a szállodától – 05:30 körül.', 'Utazás Luxorba – a sivatagon át, útközben egy pihenővel.',
         'Karnak és a Királyok völgye – a nap állomásai.', 'Visszautazás – 20:00 körül a szállodában.']),
}
QUAD_TEXT = {
 'de': ('Abholung am Hotel, die Uhrzeit nach Ihrem Wunsch: vormittags, nachmittags oder zum Sonnenuntergang. Die Tour findet täglich statt. Die genaue Abholzeit bestätigen wir bei der Buchung – vormittags zum Beispiel gegen 08:00 Uhr, zurück gegen Mittag, mit Transfer rund vier Stunden.',
        ['Abholung am Hotel – Uhrzeit nach Absprache.', 'Fahrt in die Wüste – rund zwei Stunden Quad.',
         'Fotostopps – unterwegs.', 'Rückfahrt zum Hotel – gegen Mittag bei der Vormittagstour.']),
 'en': ('Pickup at your hotel, at the time you prefer: morning, afternoon or sunset. The tour runs daily. We confirm the exact pickup time when you book – in the morning, for example, around 08:00, back around midday, about four hours including the transfer.',
        ['Pickup at the hotel – time by arrangement.', 'Into the desert – about two hours on the quad.',
         'Photo stops – along the way.', 'Back to the hotel – around midday on the morning tour.']),
 'fr': ("Prise en charge à l’hôtel, à l’heure que vous souhaitez : le matin, l’après-midi ou au coucher du soleil. La sortie a lieu tous les jours. Nous confirmons l’heure exacte à la réservation – le matin, par exemple vers 08:00, retour vers midi, environ quatre heures avec le transfert.",
        ['Prise en charge à l’hôtel – heure à convenir.', 'Départ dans le désert – environ deux heures de quad.',
         'Arrêts photo – en chemin.', 'Retour à l’hôtel – vers midi pour la sortie du matin.']),
 'nl': ('Ophalen bij het hotel, op het tijdstip dat u wilt: ’s ochtends, ’s middags of bij zonsondergang. De tocht gaat dagelijks door. De precieze ophaaltijd bevestigen we bij de boeking – ’s ochtends bijvoorbeeld rond 08:00, terug rond het middaguur, met transfer ongeveer vier uur.',
        ['Ophalen bij het hotel – tijd in overleg.', 'De woestijn in – ongeveer twee uur op de quad.',
         'Fotostops – onderweg.', 'Terug naar het hotel – rond het middaguur bij de ochtendtocht.']),
 'sv': ('Upphämtning på hotellet, vid den tid du vill: på morgonen, på eftermiddagen eller vid solnedgången. Turen går varje dag. Exakt upphämtningstid bekräftar vi vid bokningen – på morgonen till exempel omkring 08:00, tillbaka vid middagstid, med transfer ungefär fyra timmar.',
        ['Upphämtning på hotellet – tid enligt överenskommelse.', 'Ut i öknen – ungefär två timmar på quad.',
         'Fotostopp – under vägen.', 'Tillbaka till hotellet – vid middagstid på morgonturen.']),
 'pl': ('Odbiór z hotelu, o godzinie, którą wybierzesz: rano, po południu lub o zachodzie słońca. Wycieczka odbywa się codziennie. Dokładną godzinę odbioru potwierdzamy przy rezerwacji – rano na przykład około 08:00, powrót około południa, z transferem około czterech godzin.',
        ['Odbiór z hotelu – godzina do ustalenia.', 'Wyjazd na pustynię – około dwóch godzin na quadzie.',
         'Postoje na zdjęcia – po drodze.', 'Powrót do hotelu – około południa przy wycieczce porannej.']),
 'ro': ('Preluare de la hotel, la ora pe care o doriți: dimineața, după-amiaza sau la apus. Excursia are loc zilnic. Ora exactă de preluare o confirmăm la rezervare – dimineața, de exemplu în jurul orei 08:00, întoarcere în jurul amiezii, cu transfer aproximativ patru ore.',
        ['Preluare de la hotel – ora conform înțelegerii.', 'Plecare în deșert – aproximativ două ore cu quadul.',
         'Opriri pentru fotografii – pe drum.', 'Întoarcere la hotel – în jurul amiezii la excursia de dimineață.']),
 'hu': ('Elvitel a szállodától, az Ön által választott időben: délelőtt, délután vagy naplementekor. A túra naponta indul. A pontos elviteli időt a foglalásnál igazoljuk vissza – délelőtt például 08:00 körül, visszaérkezés dél körül, transzferrel együtt körülbelül négy óra.',
        ['Elvitel a szállodától – időpont egyeztetés szerint.', 'Indulás a sivatagba – körülbelül két óra quad.',
         'Fotómegállók – útközben.', 'Vissza a szállodába – dél körül a délelőtti túránál.']),
}
FUENF_TEXT = {
 'de': 'Abholung am Hotel zwischen 13:00 und 13:30 Uhr, zurück gegen 19:00 Uhr. Die Tour dauert rund fünf Stunden, die genaue Abholzeit bestätigen wir bei der Buchung.',
 'en': 'Pickup at your hotel between 13:00 and 13:30, back around 19:00. The tour lasts about five hours; we confirm the exact pickup time when you book.',
 'fr': "Prise en charge à l’hôtel entre 13:00 et 13:30, retour vers 19:00. La sortie dure environ cinq heures ; nous confirmons l’heure exacte à la réservation.",
 'nl': 'Ophalen bij het hotel tussen 13:00 en 13:30, terug rond 19:00. De tocht duurt ongeveer vijf uur; de precieze ophaaltijd bevestigen we bij de boeking.',
 'sv': 'Upphämtning på hotellet mellan 13:00 och 13:30, tillbaka omkring 19:00. Turen varar ungefär fem timmar; exakt upphämtningstid bekräftar vi vid bokningen.',
 'pl': 'Odbiór z hotelu między 13:00 a 13:30, powrót około 19:00. Wycieczka trwa około pięciu godzin; dokładną godzinę odbioru potwierdzamy przy rezerwacji.',
 'ro': 'Preluare de la hotel între 13:00 și 13:30, întoarcere în jurul orei 19:00. Excursia durează aproximativ cinci ore; ora exactă de preluare o confirmăm la rezervare.',
 'hu': 'Elvitel a szállodától 13:00 és 13:30 között, visszaérkezés 19:00 körül. A túra körülbelül öt óra; a pontos elviteli időt a foglalásnál igazoljuk vissza.',
}

def karte(L, text, punkte):
    li = ''.join(f'<li>{p}</li>' for p in punkte)
    return (f'<div class="card">\n<h2>{KOPF[L]}</h2>\n<p>{text}</p>\n<ol>{li}</ol>\n</div>\n\n')

n = 0
for L, f in SEITEN.items():
    s = open(f, encoding='utf-8').read()
    if 'So läuft der Tag ab' in s or KOPF[L] in s and 'tr-ablauf' in s:
        print("  schon vorhanden:", f); continue
    anker = s.find('class="card booking-request"')
    if anker < 0:
        print("  kein Buchungsblock:", f); continue
    start = s.rfind('<div', 0, anker)
    s = s[:start] + karte(L, *LUXOR_TEXT[L]) + s[start:]
    open(f, 'w', encoding='utf-8').write(s); n += 1

for L, f in QUAD.items():
    s = open(f, encoding='utf-8').read()
    if KOPF[L] in s: print("  schon vorhanden:", f); continue
    anker = s.find('class="card booking-request"')
    if anker < 0: print("  kein Buchungsblock:", f); continue
    start = s.rfind('<div', 0, anker)
    s = s[:start] + karte(L, *QUAD_TEXT[L]) + s[start:]
    open(f, 'w', encoding='utf-8').write(s); n += 1

for L, f in FUENF.items():
    s = open(f, encoding='utf-8').read()
    h = s.find(f'<h2>{KOPF[L]}</h2>')
    if h < 0:
        print("  Kopf fehlt:", f); continue
    p1 = s.find('<p>', h); p2 = s.find('</p>', p1)
    if p1 < 0 or p2 < 0 or p1 - h > 200:
        print("  kein Absatz nach dem Kopf:", f); continue
    s = s[:p1] + f'<p>{FUENF_TEXT[L]}</p>' + s[p2 + 4:]
    open(f, 'w', encoding='utf-8').write(s); n += 1
print("Seiten geändert:", n)
