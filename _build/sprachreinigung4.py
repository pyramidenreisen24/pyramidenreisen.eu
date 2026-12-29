#!/usr/bin/env python3
"""Deutsche Gästestimmen auf englischen und rumänischen Seiten übersetzen (Name bleibt)."""
import re, glob

PAARE = [
 ('en', '&bdquo;Wir haben den Orange-Bay-Ausflug mit privatem Transfer gebucht. Es war super, alles hat reibungslos geklappt. Egal was man für Fragen oder Wünsche hat, es wurde sich sofort darum gekümmert! Wer hier nicht bucht, ist selbst schuld!&ldquo;',
        '&bdquo;We booked the Orange Bay trip with a private transfer. It was great and everything went smoothly. Whatever questions or wishes you have, they sort it out straight away. If you don\'t book here, it\'s your own fault!&ldquo;'),
 ('en', '&bdquo;Wir waren mit unserem Reiseführer in Hurghada essen und haben uns danach das Nachtleben angeschaut. Zwei Tage später begleitete er uns zur Orange Bay. Er hat tolle, gepflegte Autos und war immer hilfsbereit. Ich kann allen nur unseren Reiseführer empfehlen, er ist ein super sympathischer und ehrlicher junger Mann. Bei ihm gibt es keine Kaffeetouren oder Massentourismus. Seine Preise sind spitzenmäßig. Er kümmert sich wirklich um alles! Kontaktiert ihn, bevor ihr fliegt, und lasst euch nicht auf die Reiseanbieter im Hotel ein!&ldquo;',
        '&bdquo;We went out to eat in Hurghada with our guide and then had a look at the nightlife. Two days later he took us to Orange Bay. He has great, well-kept cars and was always helpful. I can only recommend our guide: he is a really likeable and honest young man. With him there are no coffee-stop tours or mass tourism. His prices are excellent. He really takes care of everything! Contact him before you fly, and don\'t go with the holiday reps in the hotel!&ldquo;'),
 ('ro', '&bdquo;Wir hatten eine wirklich schöne Delphin- und Schnorcheltour! Es wurde auf unsere Wünsche eingegangen, alle waren sehr nett und auch das Essen war sehr umfangreich und lecker. Wir würden auf jeden Fall wieder buchen!&ldquo;',
        '&bdquo;Am avut o excursie cu delfini și snorkeling foarte frumoasă! S-a ținut cont de dorințele noastre, toți au fost foarte amabili, iar mâncarea a fost din belșug și gustoasă. Cu siguranță am să rezerv din nou!&ldquo;'),
 ('ro', '&bdquo;Wir haben den Orange-Bay-Ausflug mit privatem Transfer gebucht. Es war super, alles hat reibungslos geklappt. Egal was man für Fragen oder Wünsche hat, es wurde sich sofort darum gekümmert! Wer hier nicht bucht, ist selbst schuld!&ldquo;',
        '&bdquo;Am rezervat excursia Orange Bay cu transfer privat. A fost super, totul a mers fără probleme. Orice întrebare sau dorință ai avea, se rezolvă imediat! Cine nu rezervă aici e vina lui!&ldquo;'),
 ('ro', '&bdquo;Wir waren mit unserem Reiseführer in Hurghada essen und haben uns danach das Nachtleben angeschaut. Zwei Tage später begleitete er uns zur Orange Bay. Er hat tolle, gepflegte Autos und war immer hilfsbereit. Ich kann allen nur unseren Reiseführer empfehlen, er ist ein super sympathischer und ehrlicher junger Mann. Bei ihm gibt es keine Kaffeetouren oder Massentourismus. Seine Preise sind spitzenmäßig. Er kümmert sich wirklich um alles! Kontaktiert ihn, bevor ihr fliegt, und lasst euch nicht auf die Reiseanbieter im Hotel ein!&ldquo;',
        '&bdquo;Am ieșit la masă în Hurghada cu ghidul nostru și apoi am văzut viața de noapte. Două zile mai târziu ne-a însoțit la Orange Bay. Are mașini frumoase și îngrijite și a fost mereu de ajutor. Pot să vi-l recomand pe ghidul nostru: este un tânăr foarte simpatic și cinstit. La el nu există tururi cu opriri la cafenele sau turism de masă. Prețurile lui sunt excelente. Se ocupă într-adevăr de tot! Contactați-l înainte să zburați și nu vă lăsați pe mâna reprezentanților hotelului!&ldquo;'),
 ('sv', 'Luxor Ausflug – Tal der Könige &amp; Karnak Tempel', 'Luxorutflykt – Kungarnas dal &amp; Karnaktemplet'),
]
n = 0
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith('egypt-2027/ar'): continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else '?'
    vorher = s
    for sp, a, b in PAARE:
        if sp == L: s = s.replace(a, b)
    if s != vorher:
        open(f, 'w', encoding='utf-8').write(s); n += 1
print("Seiten mit übersetzten Stimmen:", n)

# Nachtrag: deutsche Abzeichen und Attribute auf rumänischen Seiten
NACHTRAG = [
 ('ro', 'Deutschsprachige Betreuung', 'Asistență în limba germană'),
 ('ro', 'data-off="Auf die Merkliste"', 'data-off="Adaugă la listă"'),
 ('ro', 'data-on="Auf die Merkliste"', 'data-on="Adaugă la listă"'),
 ('ro', 'Auf die Merkliste', 'Adaugă la listă'),
]
n2 = 0
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith('egypt-2027/ar'): continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    L = m.group(1).lower()[:2] if m else '?'
    vorher = s
    for sp, a, b in NACHTRAG:
        if sp == L: s = s.replace(a, b)
    if s != vorher:
        open(f, 'w', encoding='utf-8').write(s); n2 += 1
print("Nachtrag geändert:", n2)
