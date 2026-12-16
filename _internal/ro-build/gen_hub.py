import re
src=open('bootstouren-inseln-hurghada.html',encoding='utf-8').read()
M={
"Hurghada · Marsa Alam · Touren":"Hurghada · Marsa Alam · Excursii",
"Marsa Alam &middot; Touren":"Marsa Alam &middot; Excursii",
"Menü":"Meniu",
"Bootstouren &amp; Inseln":"Excursii cu barca și insule",
"Wüstensafaris":"Safari în deșert",
"Kultur &amp; Geschichte":"Cultură și istorie",
"Tauchen &amp; PADI":"Scufundări și PADI",
"Nilkreuzfahrten":"Croaziere pe Nil",
"Alle Touren":"Toate excursiile",
"Bootstouren und Inseln in Hurghada":"Excursii cu barca și insule în Hurghada",
"Kann man heute zur Insel?":"Se poate merge astăzi pe insulă?",
"Wind, Böen, Wellenhöhe und Wassertemperatur für Hurghada, live beim Aufruf der Seite, mit einer Einschätzung, welche Tour heute geht.":
 "Vânt, rafale, înălțimea valurilor și temperatura apei pentru Hurghada, în timp real la deschiderea paginii, cu o evaluare a excursiilor care se pot face astăzi.",
"Bootswetter heute ansehen":"Vezi vremea pe mare astăzi",
"Amwaj Island Hurghada – Bootstour mit Schnorcheln und Mittagessen":"Insula Amwaj Hurghada – excursie cu barca, snorkeling și prânz",
"Waves Island Hurghada – Bootstour mit Schnorcheln und Buffet-Mittagessen":"Insula Waves Hurghada – excursie cu barca, snorkeling și bufet",
"Hula Hula Island Hurghada – Bootstour mit Schnorcheln und Strandzeit":"Insula Hula Hula Hurghada – excursie cu barca, snorkeling și timp pe plajă",
"Magawish Island Hurghada – Schnorchelausflug mit Buffet an Bord":"Insula Magawish Hurghada – excursie de snorkeling cu bufet la bord",
"Eden Island Hurghada – ruhiger Schnorchelausflug zur Giftun Insel":"Insula Eden Hurghada – excursie liniștită de snorkeling la insula Giftun",
"Ozirea Island Hurghada – Inseltag mit Pool und Schnorcheln":"Insula Ozirea Hurghada – o zi pe insulă, cu piscină și snorkeling",
"Paradise Island Hurghada – Sandbank, Riff und ein Tag auf dem Boot":"Insula Paradise Hurghada – banc de nisip, recif și o zi pe barcă",
"Utopia Island – zwei Riffe und ein Strandtag auf dem Boot":"Insula Utopia – două recife și o zi pe plajă, cu barca",
"Sharm El Naga – Schnorcheln am Hausriff, ohne Boot":"Sharm El Naga – snorkeling la reciful de lângă țărm, fără barcă",
"Abu Dabbab – Schildkröten, Dugong und eine Bucht voller Seegras":"Abu Dabbab – broaște țestoase, dugong și un golf plin de iarbă de mare",
"Glasbodenboot Hurghada – das Riff, ohne nass zu werden":"Barcă cu fund de sticlă Hurghada – reciful, fără să te uzi",
"Katamaran El Gouna – Segeln, schnorcheln, essen an Bord":"Catamaran El Gouna – navigare, snorkeling, masă la bord",
"Submarine Hurghada – U-Boot-Fahrt und Magawish Island":"Submarin Hurghada – plimbare cu submarinul și insula Magawish",
"Private Bootstour Hurghada – ein ganzer Tag auf dem eigenen Boot":"Excursie privată cu barca Hurghada – o zi întreagă pe barca ta",
"Parasailing Hurghada – mit dem Fallschirm über das Rote Meer":"Parasailing Hurghada – cu parașuta deasupra Mării Roșii",
"Angeln in Hurghada – privater Angelausflug auf dem Roten Meer":"Pescuit în Hurghada – excursie privată de pescuit pe Marea Roșie",
"White Island Hurghada – die weiße Sandbank im Roten Meer":"White Island Hurghada – bancul de nisip alb din Marea Roșie",
"Weitere Touren:":"Alte excursii:",
"Delfin Speedboot Hurghada – Natur Erlebnis 2027":"excursie cu barca rapidă la delfini",
"Delfin Tour Hurghada 2027":"excursia cu delfini 2027",
"Giftun Speedboot Tour Hurghada 2027":"excursie cu barca rapidă la Giftun",
"Mahmya Insel Hurghada – Private Speedboot Tour":"insula Mahmya – excursie privată cu barca rapidă",
"Ultimativer Mahmya Insel Guide (Hurghada)":"ghidul insulei Mahmya",
"Mahmya Insel mit privatem Speedboot":"insula Mahmya cu barca rapidă privată",
"Mahmya Speedboot Tour 2027":"excursie cu barca rapidă la Mahmya 2027",
"Malediven Sandbank Hurghada – White Island 2027":"banc de nisip în stil Maldive – White Island",
"Orange Bay Hurghada Ausflug 2027":"excursie Orange Bay Hurghada 2027",
"Speedboot &amp; Insel Ausflüge Hurghada":"excursii cu barca rapidă și insule",
"Speedboot Hurghada Tipps 2027":"sfaturi pentru bărci rapide",
"Speedboot Tour in Hurghada 2027":"excursie cu barca rapidă în Hurghada",
"Diese Kategorie als vollständige Liste:":"Toată categoria într-o singură listă:",
"Alle Touren ab Hurghada":"Toate excursiile din Hurghada",
"Häufige Fragen":"Întrebări frecvente",
"Welche Bootstour ist für Kinder geeignet?":"Care excursie cu barca este potrivită pentru copii?",
"Was kostet ein privates Speedboot in Hurghada?":"Cât costă o barcă rapidă privată în Hurghada?",
"Wie lange dauern die Bootstouren?":"Cât durează excursiile cu barca?",
"Für Gäste aus Österreich und der Schweiz":"Pentru oaspeții din Austria și Elveția",
"Aus Wien, Salzburg, Zürich und Basel gibt es Direktflüge nach Hurghada, du bist also ohne Umsteigen da:":
 "Din Viena, Salzburg, Zürich și Basel există zboruri directe spre Hurghada, deci ajungi fără escală:",
"Wien – Hurghada:":"Viena – Hurghada:",
"Salzburg – Hurghada:":"Salzburg – Hurghada:",
"Zürich – Hurghada:":"Zürich – Hurghada:",
"Basel – Hurghada:":"Basel – Hurghada:",
"direkt mit Air Cairo, etwa 4 Stunden 20.":"direct cu Air Cairo, aproximativ 4 ore și 20 de minute.",
"direkt mit Eurowings, etwa 4 Stunden 35.":"direct cu Eurowings, aproximativ 4 ore și 35 de minute.",
"direkt, unter anderem mit Edelweiss und SWISS, etwa 4 Stunden 40.":"direct, între altele cu Edelweiss și SWISS, aproximativ 4 ore și 40 de minute.",
"direkt mit mehreren Airlines, etwa 4 Stunden 35.":"direct cu mai multe companii aeriene, aproximativ 4 ore și 35 de minute.",
"Für Gäste aus Österreich und der Schweiz ändert sich am Ablauf nichts: gebucht wird per WhatsApp, die Abholung am Hotel ist im Preis, und die Rechnung bekommst du in Euro.":
 "Pentru oaspeții din Austria și Elveția nu se schimbă nimic în privința desfășurării: rezervarea se face pe WhatsApp, transferul de la hotel este inclus în preț, iar factura se emite în euro.",
}
EXTRA={'Bootstouren & Inseln': 'Excursii cu barca și insule', 'Die Küste vor Hurghada ist ein Archipel aus Sandbänken, Riffen und kleinen Inseln. Die meisten Touren fahren morgens hinaus, machen zwei Schnorchelstopps und legen für ein paar Stunden an einer Sandbank an.': 'Coasta din fața Hurghadei este un arhipelag de bancuri de nisip, recife și insule mici. Majoritatea excursiilor pleacă dimineața, fac două opriri la snorkeling și acostează câteva ore la un banc de nisip.', 'Hier findest du alle Bootstouren, die wir anbieten, mit Preis, Dauer und dem, was im Preis steckt. Wer ein ganzes Boot für sich will, nimmt die private Tagestour; wer nur zwei Stunden aufs Wasser möchte, das Glasbodenboot.': 'Aici găsiți toate excursiile cu barca pe care le oferim, cu preț, durată și ce este inclus. Cine vrea o barcă întreagă pentru el alege excursia privată de o zi; cine vrea doar două ore pe apă alege barca cu fund de sticlă.', 'Kurz und ohne Seekrankheit ist das Glasbodenboot mit zwei Stunden Fahrt. Für einen ganzen Tag am Strand sind Paradise Island, Waves Island und Magawish die ruhigsten Ziele, weil das Boot dort direkt am Sand anlegt. Zum Schnorcheln für Anfänger eignet sich Sharm El Naga, weil das Riff flach beginnt.': 'Scurtă și fără rău de mare este excursia cu barca cu fund de sticlă, de două ore. Pentru o zi întreagă pe plajă, Paradise Island, Waves Island și Magawish sunt cele mai liniștite destinații, pentru că barca acostează direct pe nisip. Pentru snorkeling la început, Sharm El Naga este potrivită, fiindcă reciful începe la mică adâncime.', 'Ein privates Speedboot für vier Stunden startet bei 180 Euro pro Boot, nicht pro Person. Ein ganzer Tag mit eigenem Boot liegt bei 340 Euro pro Boot. Darin sind Kapitän, Treibstoff und Hoteltransfer enthalten.': 'O barcă rapidă privată pentru patru ore pornește de la 180 de euro pe barcă, nu de persoană. O zi întreagă cu barcă proprie costă 340 de euro pe barcă. În preț sunt incluși căpitanul, combustibilul și transferul de la hotel.', 'Von zwei Stunden beim Glasbodenboot bis zu einem ganzen Tag mit acht Stunden bei Paradise Island, Utopia, Eden Island und Abu Dabbab. Die Inseltouren starten morgens zwischen acht und neun und sind am späten Nachmittag zurück.': 'De la două ore la barca cu fund de sticlă până la o zi întreagă, de opt ore, la Paradise Island, Utopia, Eden Island și Abu Dabbab. Excursiile pe insule pleacă dimineața între ora opt și nouă și se întorc spre sfârșitul după-amiezii.', 'Der Flughafen liegt am Rand von Hurghada, die Hotels der Stadt sind in wenigen Minuten erreichbar. Alle Preise auf dieser Seite sind in Euro, und bezahlt wird erst vor Ort in Euro, du brauchst also kein ägyptisches Pfund und keine Vorauszahlung.': 'Aeroportul se află la marginea Hurghadei, iar hotelurile din oraș se ating în câteva minute. Toate prețurile de pe această pagină sunt în euro, iar plata se face la fața locului, în euro; nu aveți nevoie de lire egiptene și nici de avans.'}
M.update(EXTRA)
s=src
s=s.replace('<html lang="de">','<html lang="ro">',1)
title="Excursii cu barca și insule în Hurghada 2027 | Prețuri și date"
desc="Excursii cu barca și insule în Hurghada: Amwaj, Waves, Hula Hula, Magawish, Eden, Ozirea, Paradise, Utopia, White Island, submarin și bărci rapide. Prețuri și durate."
s=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',s,1,flags=re.S)
s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',s,1)
s=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{desc}">',s,1)
s=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{title}">',s,1)
s=re.sub(r'<meta property="og:locale" content="[^"]*">','<meta property="og:locale" content="ro_RO">',s,1)
ro='https://pyramidenreisen.eu/ro/insule-si-excursii-cu-barca.html'
s=re.sub(r'<meta property="og:url" content="[^"]*">',f'<meta property="og:url" content="{ro}">',s,1)
s=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{ro}">',s,1)
if 'hreflang="ro"' not in s:
    m=re.search(r'(<link rel="alternate" hreflang="(?:en|de)"[^>]*>)',s)
    if m: s=s[:m.end()]+f'\n<link rel="alternate" hreflang="ro" href="{ro}">'+s[m.end():]
for k in sorted(M,key=len,reverse=True): s=s.replace(k,M[k])
# Preise/Dauern: "ab 30 € pro Person · ca. 7 Std"
def price(m):
    return f"de la {m.group(1)} € {'de persoană' if 'Person' in m.group(2) else 'de barcă'} · cca. {m.group(3)} h"
s=re.sub(r'ab ([\d.,]+) € pro (Person|Boot) · ca\. ([\d.,]+) Std',price,s)
s=s.replace('ab 25 € pro Person · Nach Wunsch','de la 25 € de persoană · la cerere')
s=s.replace('"inLanguage":"de"','"inLanguage":"ro"')
foot=re.search(r'<footer class="tr-footer">.*?</footer>',s,re.S).group(0)
from pathlib import Path
social = (Path(__file__).resolve().parents[1] / 'footer-social.inc').read_text(encoding='utf-8').strip()
newfoot=f'''<footer class="tr-footer">
<p>© 2026 Tünnes Reisen · Sheraton Street, Hurghada</p>
<p><a href="/impressum.html">Date legale (Impressum)</a>\u00a0· <a href="/stornierung.html">Anulare</a>\u00a0· <a href="/datenschutz.html">Confidențialitate</a>\u00a0· <a href="/bootstouren-inseln-hurghada.html" hreflang="de" lang="de">Deutsch</a>\u00a0· <a href="/en/boat-trips-hurghada.html" hreflang="en" lang="en">English</a>\u00a0· {social}\u00a0· <a href="https://www.auswaertiges-amt.de" target="_blank" rel="noopener noreferrer">Ministerul de Externe</a>\u00a0· <a href="https://visa2egypt.gov.eg/eVisa/Home" target="_blank" rel="noopener noreferrer">Viză</a>\u00a0· <a href="/alle-seiten.html">Toate paginile</a></p>
</footer>'''
s=s.replace(foot,newfoot,1)
s=s.replace('href="/brand.css"','href="/brand.css?v=20261216-social"')
open('ro/insule-si-excursii-cu-barca.html','w',encoding='utf-8').write(s)
b=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S); t=re.sub(r'<[^>]+>',' ',b)
print('written; verdaechtig:',[w for w in [' oder ',' und ','Std','Preis','Ausflug','Insel ','pro Person','ca. '] if w in t])
