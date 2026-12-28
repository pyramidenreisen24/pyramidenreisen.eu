#!/usr/bin/env python3
"""Stadtrundfahrt Hurghada, Runde 2: die zweite Stelle je Sprache.

Jede Seite nennt die Eintritte an zwei Stellen (FAQ-Antwort und Absatz
"Was heißt hier privat?"). Runde 1 hat je Sprache nur eine davon erwischt,
die andere widersprach danach der neuen Zeile. Diese Runde zieht beide
Stellen auf denselben Stand.
"""
import json
import sys

# je Sprache: (alt, neu) - alt ist die noch stehengebliebene alte Fassung
PAARE = {
 'de': [('Nicht enthalten sind Eintritte, etwa ins Hurghada-Museum oder ins Aquarium, dazu Getränke, Trinkgeld und Einkäufe.',
         'Eintrittskarten für alle Stationen des Programms sind enthalten; Moschee und Kirche sind frei. Nicht enthalten sind Museum und Aquarium, dazu Getränke, Trinkgeld und Einkäufe.')],
 'en': [('Entrance fees, for example to the Hurghada Museum or the aquarium, are not included and are paid on site; we tell you beforehand what they cost.',
         'Entrance tickets for every stop in the programme are included; the mosque and the church are free. The museum and the aquarium are not part of the programme and are paid on site if you want them; we tell you beforehand what they cost.')],
 'fr': [('Les entrées, par exemple au musée de Hurghada ou à l\u0027aquarium, ne sont pas comprises et se paient sur place ; nous vous disons à l\u0027avance combien elles coûtent.',
         'Les billets d\u0027entrée pour toutes les étapes du programme sont compris ; la mosquée et l\u0027église sont gratuites. Le musée et l\u0027aquarium ne font pas partie du programme et se paient sur place si vous les voulez ; nous vous disons à l\u0027avance combien ils coûtent.'),
        ('Ne sont pas compris les entrées, par exemple au musée de Hurghada ou à l\u0027aquarium, ni les boissons, le pourboire et les achats.',
         'Les billets d\u0027entrée pour toutes les étapes du programme sont compris ; la mosquée et l\u0027église sont gratuites. Le musée et l\u0027aquarium ne font pas partie du programme et se paient sur place si vous les voulez ; les boissons, le pourboire et les achats ne sont pas compris.')],
 'hu': [('A belépők, például a Hurghada Múzeumba vagy az akváriumba, nincsenek benne, és a helyszínen fizetendők; előre megmondjuk, mennyibe kerülnek.',
         'A program minden állomására a belépő benne van; a mecset és a templom ingyenes. A múzeum és az akvárium nem része a programnak, a helyszínen fizetendő, ha kérik; előre megmondjuk, mennyibe kerül.')],
 'nl': [('Entreetickets, bijvoorbeeld voor het Hurghada Museum of het aquarium, zijn niet inbegrepen en worden ter plaatse betaald; we zeggen vooraf wat ze kosten.',
         'Entreetickets voor alle stops van het programma zijn inbegrepen; de moskee en de kerk zijn gratis. Het museum en het aquarium horen niet bij het programma en betaal je ter plaatse als je ze wilt; we zeggen vooraf wat ze kosten.')],
 'pl': [('Bilety wstępu, na przykład do Muzeum Hurghady czy do akwarium, nie są wliczone i płaci się je na miejscu; mówimy wcześniej, ile kosztują.',
         'Bilety wstępu do wszystkich punktów programu są wliczone; meczet i kościół są bezpłatne. Muzeum i akwarium nie są częścią programu i płaci się je na miejscu, jeśli ich chcesz; mówimy wcześniej, ile kosztują.')],
 'ro': [('Biletele de intrare, de exemplu la Muzeul Hurghada sau la acvariu, nu sunt incluse și se plătesc la fața locului; vă spunem dinainte cât costă.',
         'Biletele de intrare pentru toate opririle din program sunt incluse; moscheea și biserica sunt gratuite. Muzeul și acvariul nu fac parte din program și se plătesc la fața locului dacă le doriți; vă spunem dinainte cât costă.')],
 'sv': [('Inträden, till exempel till Hurghada-museet eller akvariet, ingår inte och betalas på plats; vi säger i förväg vad de kostar.',
         'Inträdesbiljetter till alla stopp i programmet ingår; moskén och kyrkan är gratis. Museet och akvariet ingår inte i programmet och betalas på plats om du vill; vi säger i förväg vad de kostar.')],
}


def ersetze(text, alt, neu):
    for a, n in ((alt, neu), (alt.replace("'", '&#x27;'), neu.replace("'", '&#x27;'))):
        if a in text:
            return text.replace(a, n), True
    return text, False


def main():
    apply = '--apply' in sys.argv
    g = json.load(open('/tmp/hreflang_ist.json'))['gruppen']['stadtrundfahrt-hurghada-privat.html']
    fehler = []
    for sp, pfad in sorted(g.items()):
        s = open(pfad, encoding='utf-8').read()
        for alt, neu in PAARE[sp]:
            s, ok = ersetze(s, alt, neu)
            if not ok:
                fehler.append((pfad, alt[:40]))
        if apply:
            open(pfad, 'w', encoding='utf-8').write(s)
    print(('GESCHRIEBEN' if apply else 'TROCKENLAUF'), '| Sprachen:', len(g))
    for p, a in fehler:
        print('   nicht gefunden:', p, '|', a)
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
