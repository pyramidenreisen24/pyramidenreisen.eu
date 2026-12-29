#!/usr/bin/env python3
"""Stadtrundfahrt Hurghada: Eintrittszeile nach Helios-Struktur, in allen acht Sprachen.

Preis und Programm bleiben. Aufgenommen wird die Zeile "Eintrittskarten fuer alle
Stationen des Programms" plus die Klarstellung, dass Moschee und Kirche frei sind und
Museum und Aquarium nicht Teil des Programms.

Aufruf: python3 _build/stadtrundfahrt_eintritt.py [--apply]
"""
import json
import re
import sys

T = {
 'de': dict(
   li='Eintrittskarten für alle Stationen des Programms',
   p='Der Eintritt in die El Mina Moschee und die koptische Kirche ist frei. Museum und Aquarium sind nicht Teil des Programms und können auf Wunsch vor Ort dazugebucht werden.',
   kurz_alt='Eintritte sind nicht im Preis enthalten, sie stehen unten einzeln.',
   kurz_neu='Eintritte für alle Stationen des Programms sind im Preis enthalten; Moschee und Kirche sind frei.',
   intro_alt='Eintritte, zum Beispiel ins Hurghada-Museum oder ins Aquarium, sind nicht enthalten und werden vor Ort bezahlt; wir sagen vorher, was sie kosten.',
   intro_neu='Eintrittskarten für alle Stationen des Programms sind enthalten; Moschee und Kirche sind frei. Museum und Aquarium sind nicht Teil des Programms und werden vor Ort bezahlt, wenn Sie sie möchten; wir sagen vorher, was sie kosten.',
   out_alt='Eintritte ins Hurghada-Museum und ins Aquarium',
   out_neu='Museum und Aquarium, wenn Sie sie dazubuchen (nicht Teil des Programms)'),
 'en': dict(
   li='Entrance tickets for every stop in the programme',
   p='Entry to the El Mina Mosque and the Coptic church is free. The museum and the aquarium are not part of the programme; you can add them on site if you wish.',
   kurz_alt='Entrance fees are not included and are listed separately below.',
   kurz_neu='Entrance tickets for every stop in the programme are included; the mosque and the church are free.',
   intro_alt='Not included are entrance fees, for instance to the Hurghada Museum or the aquarium, plus drinks, tip and shopping.',
   intro_neu='Entrance tickets for every stop in the programme are included; the mosque and the church are free. The museum and the aquarium are not part of the programme and are paid on site if you want them; drinks, tip and shopping are not included.',
   out_alt='Entrance to the Hurghada Museum and to the aquarium',
   out_neu='Museum and aquarium if you add them (not part of the programme)'),
 'fr': dict(
   li="Billets d'entrée pour toutes les étapes du programme",
   p="L'entrée de la mosquée El Mina et de l'église copte est gratuite. Le musée et l'aquarium ne font pas partie du programme ; vous pouvez les ajouter sur place si vous le souhaitez.",
   kurz_alt='Les entrées ne sont pas comprises, elles sont indiquées séparément plus bas.',
   kurz_neu="Les billets d'entrée pour toutes les étapes du programme sont compris ; la mosquée et l'église sont gratuites.",
   intro_alt="Ne sont pas compris les entrées, par exemple au musée de Hurghada ou à l'aquarium, ni les boissons, le pourboire et les achats.",
   intro_neu="Les billets d'entrée pour toutes les étapes du programme sont compris ; la mosquée et l'église sont gratuites. Le musée et l'aquarium ne font pas partie du programme et se paient sur place si vous les voulez ; les boissons, le pourboire et les achats ne sont pas compris.",
   out_alt="Entrée du musée de Hurghada et de l'aquarium",
   out_neu='Musée et aquarium si vous les ajoutez (hors programme)'),
 'hu': dict(
   li='Belépőjegy a program minden állomására',
   p='Az El Mina mecset és a kopt templom belépése ingyenes. A múzeum és az akvárium nem része a programnak; a helyszínen kívánság szerint hozzáadhatók.',
   kurz_alt='A belépők nincsenek benne, ezeket lent külön felsoroljuk.',
   kurz_neu='A program minden állomására a belépő benne van; a mecset és a templom ingyenes.',
   intro_alt='Nincs benne a belépő, például a Hurghada Múzeumba vagy az akváriumba, sem az ital, a borravaló és a vásárlás.',
   intro_neu='A program minden állomására a belépő benne van; a mecset és a templom ingyenes. A múzeum és az akvárium nem része a programnak, a helyszínen fizetendő, ha kérik; az ital, a borravaló és a vásárlás nincs benne.',
   out_alt='Belépő a Hurghada Múzeumba és az akváriumba',
   out_neu='Múzeum és akvárium, ha hozzáadja (nem része a programnak)'),
 'nl': dict(
   li='Entreetickets voor alle stops van het programma',
   p='De entree voor de El Mina-moskee en de koptische kerk is gratis. Het museum en het aquarium horen niet bij het programma; je kunt ze ter plaatse bijboeken als je wilt.',
   kurz_alt='Entreetickets zijn niet inbegrepen, ze staan hieronder apart.',
   kurz_neu='Entreetickets voor alle stops van het programma zijn inbegrepen; de moskee en de kerk zijn gratis.',
   intro_alt='Niet inbegrepen zijn entreetickets, bijvoorbeeld voor het Hurghada Museum of het aquarium, en ook drank, fooi en aankopen.',
   intro_neu='Entreetickets voor alle stops van het programma zijn inbegrepen; de moskee en de kerk zijn gratis. Het museum en het aquarium horen niet bij het programma en betaal je ter plaatse als je ze wilt; drank, fooi en aankopen zijn niet inbegrepen.',
   out_alt='Entree voor het Hurghada Museum en het aquarium',
   out_neu='Museum en aquarium als je ze bijboekt (niet bij het programma)'),
 'pl': dict(
   li='Bilety wstępu do wszystkich punktów programu',
   p='Wstęp do meczetu El Mina i kościoła koptyjskiego jest bezpłatny. Muzeum i akwarium nie są częścią programu; na miejscu można je dodać.',
   kurz_alt='Bilety wstępu nie są wliczone, są wymienione osobno poniżej.',
   kurz_neu='Bilety wstępu do wszystkich punktów programu są wliczone; meczet i kościół są bezpłatne.',
   intro_alt='Nie są wliczone bilety wstępu, na przykład do Muzeum Hurghady czy do akwarium, ani napoje, napiwek i zakupy.',
   intro_neu='Bilety wstępu do wszystkich punktów programu są wliczone; meczet i kościół są bezpłatne. Muzeum i akwarium nie są częścią programu i płaci się je na miejscu, jeśli ich chcesz; napoje, napiwek i zakupy nie są wliczone.',
   out_alt='Bilet do Muzeum Hurghady i do akwarium',
   out_neu='Muzeum i akwarium, jeśli je dodasz (poza programem)'),
 'ro': dict(
   li='Bilete de intrare pentru toate opririle din program',
   p='Intrarea la moscheea El Mina și la biserica coptică este liberă. Muzeul și acvariul nu fac parte din program; le puteți adăuga la fața locului.',
   kurz_alt='Biletele de intrare nu sunt incluse, sunt trecute separat mai jos.',
   kurz_neu='Biletele de intrare pentru toate opririle din program sunt incluse; moscheea și biserica sunt gratuite.',
   intro_alt='Nu sunt incluse biletele de intrare, de exemplu la Muzeul Hurghada sau la acvariu, nici băuturile, bacșișul și cumpărăturile.',
   intro_neu='Biletele de intrare pentru toate opririle din program sunt incluse; moscheea și biserica sunt gratuite. Muzeul și acvariul nu fac parte din program și se plătesc la fața locului dacă le doriți; băuturile, bacșișul și cumpărăturile nu sunt incluse.',
   out_alt='Bilet la Muzeul Hurghada și la acvariu',
   out_neu='Muzeu și acvariu, dacă le adăugați (în afara programului)'),
 'sv': dict(
   li='Inträdesbiljetter till alla stopp i programmet',
   p='Inträdet till El Mina-moskén och den koptiska kyrkan är gratis. Museet och akvariet ingår inte i programmet; du kan lägga till dem på plats om du vill.',
   kurz_alt='Inträden ingår inte, de står separat nedan.',
   kurz_neu='Inträdesbiljetter till alla stopp i programmet ingår; moskén och kyrkan är gratis.',
   intro_alt='Inträden ingår inte, till exempel till Hurghada-museet eller akvariet, inte heller dryck, dricks och inköp.',
   intro_neu='Inträdesbiljetter till alla stopp i programmet ingår; moskén och kyrkan är gratis. Museet och akvariet ingår inte i programmet och betalas på plats om du vill; dryck, dricks och inköp ingår inte.',
   out_alt='Inträde till Hurghada-museet och akvariet',
   out_neu='Museum och akvarium om du lägger till dem (ingår inte i programmet)'),
}


def ersetze(text, alt, neu):
    """Ersetzt alt durch neu, auch wenn Anfuehrungszeichen als Entity kodiert sind."""
    for a, n in ((alt, neu), (alt.replace("'", '&#x27;'), neu.replace("'", '&#x27;'))):
        if a in text:
            return text.replace(a, n), True
    return text, False


def main():
    apply = '--apply' in sys.argv
    g = json.load(open('/tmp/hreflang_ist.json'))['gruppen']['stadtrundfahrt-hurghada-privat.html']
    fehler, zeilen = [], 0
    for sp, pfad in sorted(g.items()):
        t = T[sp]
        s = open(pfad, encoding='utf-8').read()
        vorher = s
        # 1. neue Zeile in die erste Liste "enthalten"
        m = re.search(r'<ul class="clean">(.*?)</ul>', s, re.S)
        assert m, pfad
        liste = m.group(1)
        s = s[:m.start(1)] + liste + '<li>' + t['li'] + '</li>' + s[m.end(1):]
        # 2. Klarstellung direkt nach dieser Liste
        pos = s.find('<li>' + t['li'] + '</li></ul>')
        assert pos > 0, pfad
        pos += len('<li>' + t['li'] + '</li></ul>')
        s = s[:pos] + '\n<p>' + t['p'] + '</p>' + s[pos:]
        # 3. erste Zeile der Liste "nicht enthalten"
        s, ok = ersetze(s, t['out_alt'], t['out_neu'])
        if not ok:
            fehler.append((pfad, 'out_alt nicht gefunden'))
        # 4. Satz im Kurzkasten
        s, ok = ersetze(s, t['kurz_alt'], t['kurz_neu'])
        if not ok:
            fehler.append((pfad, 'kurz_alt nicht gefunden'))
        # 5. Satz im Fliesstext und in den strukturierten Daten
        s, ok = ersetze(s, t['intro_alt'], t['intro_neu'])
        if not ok:
            fehler.append((pfad, 'intro_alt nicht gefunden'))
        if s == vorher:
            fehler.append((pfad, 'keine Aenderung'))
        zeilen += 1
        if apply:
            open(pfad, 'w', encoding='utf-8').write(s)
    print(('GESCHRIEBEN' if apply else 'TROCKENLAUF'), '| Sprachen:', zeilen)
    if fehler:
        print('Probleme:')
        for p, w in fehler:
            print('   ', p, w)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
