import re
src=open('giftun-speedboot.html',encoding='utf-8').read()
M={
"Hurghada · Marsa Alam · Touren":"Hurghada · Marsa Alam · Excursii",
"Menü":"Meniu","Bootstouren &amp; Inseln":"Excursii cu barca și insule","Bootstouren & Inseln":"Excursii cu barca și insule",
"Wüstensafaris":"Safari în deșert","Kultur &amp; Geschichte":"Cultură și istorie","Kultur & Geschichte":"Cultură și istorie",
"Tauchen &amp; PADI":"Scufundări și PADI","Tauchen & PADI":"Scufundări și PADI","Nilkreuzfahrten":"Croaziere pe Nil","Alle Touren":"Toate excursiile","Startseite":"Acasă",
"Giftun Speedboot Tour Hurghada 2027":"Excursie cu barca rapidă la Giftun 2027",
"ist eine der schnellsten und exklusivsten Möglichkeiten, die traumhafte Giftun Insel im Roten Meer zu erreichen.":"este una dintre cele mai rapide și mai exclusive căi de a ajunge pe insula Giftun din Marea Roșie.",
"Giftun Speedboot Tour Hurghada":"excursie cu barca rapidă la Giftun Hurghada",
"Viele Gäste kombinieren diese Tour mit einer":"Mulți oaspeți combină această excursie cu o",
"Orange Bay Speedboot Tour":"excursie cu barca rapidă la Orange Bay",
"oder einer kompletten":"sau cu o",
"Inseln Tour Hurghada":"excursie completă printre insule",
"Wo liegt die Giftun Insel?":"Unde se află insula Giftun?",
"Die Giftun Insel liegt direkt vor der Küste von Hurghada im Roten Meer und gehört zu den schönsten Naturschutzgebieten in Ägypten.":
 "Insula Giftun se află chiar în largul coastei Hurghadei, în Marea Roșie, și este una dintre cele mai frumoase rezervații naturale din Egipt.",
"Sie ist bekannt für ihr klares Wasser, weiße Sandstrände und beeindruckende Korallenriffe.":
 "Este cunoscută pentru apa limpede, plajele cu nisip alb și recifele de corali impresionante.",
"Warum Speedboot zur Giftun Insel?":"De ce cu barca rapidă la Giftun?",
"Schnelle Anfahrt ohne Wartezeiten":"ajungere rapidă, fără timpi de așteptare",
"Mehr Zeit auf der Insel":"mai mult timp pe insulă",
"Kristallklares Wasser":"apă limpede ca cristalul",
"Perfekt zum":"perfectă pentru",
"Schnorcheln im Roten Meer":"snorkeling în Marea Roșie",
"Was erwartet Sie auf Giftun?":"Ce găsiți pe Giftun?",
"Die Insel bietet ruhige Natur, feinen Sandstrand und perfekte Bedingungen zum Schwimmen und Entspannen.":
 "Insula oferă natură liniștită, nisip fin și condiții perfecte pentru înot și relaxare.",
"Alternativ können Sie auch die exklusive":"Ca alternativă puteți alege și exclusiva",
"Mahmya Insel":"insulă Mahmya",
"Giftun vs Orange Bay vs Mahmya":"Giftun, Orange Bay sau Mahmya",
"Während":"Dacă",
"für ihre entspannte Atmosphäre bekannt ist, bietet die":"este cunoscută pentru atmosfera relaxată, insula",
"ein luxuriöseres Erlebnis.":"oferă o experiență mai luxoasă.",
"Giftun ist die perfekte Mischung aus Natur, Schnorcheln und ruhigen Stränden – ideal für alle, die Ruhe ohne Massentourismus suchen.":
 "Giftun este combinația perfectă între natură, snorkeling și plaje liniștite – ideală pentru cine caută liniște, fără turism de masă.",
"Speedboot vs normale Bootstour":"Barcă rapidă sau excursie cu barca obișnuită",
"Im Vergleich zu großen Booten ist das Speedboot deutlich schneller und bietet ein privateres Erlebnis.":
 "Față de bărcile mari, barca rapidă este mult mai rapidă și oferă o experiență mai privată.",
"Für maximale Privatsphäre empfehlen wir eine":"Pentru intimitate maximă recomandăm o",
"private Speedboot Tour":"excursie privată cu barca rapidă",
"VIP Speedboot Tour":"excursie VIP cu barca rapidă",
"Jetzt Giftun Speedboot anfragen":"Întreabă acum despre Giftun",
"Weitere Speedboot Touren in Hurghada":"Alte excursii cu barca rapidă din Hurghada",
"Speedboot Hurghada Übersicht":"prezentare generală bărci rapide",
"Orange Bay Tour":"excursie Orange Bay",
"Delfin Tour Hurghada":"excursia cu delfini",
"Inseln Tour":"excursie printre insule",
"Häufige Fragen":"Întrebări frecvente",
"Ist die Tour privat oder mit anderen Gästen?":"Excursia este privată sau cu alți oaspeți?",
"Die Tour ist privat buchbar, dann gehört das Boot nur dir und deiner Gruppe. Schreib uns, was du möchtest.":
 "Excursia poate fi rezervată privat, iar atunci barca este doar a dumneavoastră și a grupului. Scrieți-ne ce doriți.",
"Wann und wie bezahle ich?":"Când și cum plătesc?",
"Du bezahlst erst vor Ort nach dem Ausflug. Eine Vorauszahlung ist nicht nötig.":"Plătiți la fața locului, după excursie. Nu este nevoie de avans.",
"Wie erreiche ich euch?":"Cum vă contactez?",
"Per WhatsApp, täglich von 6:00 bis 22:00 Uhr. Termin, Personenzahl und Hotel genügen für die Anfrage.":
 "Pe WhatsApp, zilnic între 6:00 și 22:00. Data, numărul de persoane și hotelul sunt suficiente pentru cerere.",
"Hallo Pyramiden Reisen, ich interessiere mich für Giftun Speedboot Tour Hurghada 2027.":"Bună, mă interesează excursia cu barca rapidă la Giftun 2027.",
"Das passt auch dazu":"Se potrivește și cu",
"Delfin Speedboot Hurghada – Natur Erlebnis 2027":"excursie cu barca rapidă la delfini",
"Mahmya Insel Hurghada – Private Speedboot Tour":"insula Mahmya – excursie privată cu barca rapidă",
"Ultimativer Mahmya Insel Guide (Hurghada)":"ghidul insulei Mahmya",
"Mahmya Insel mit privatem Speedboot":"insula Mahmya cu barca rapidă privată",
}
s=src
s=s.replace('<html lang="de">','<html lang="ro">',1)
title="Insula Giftun Hurghada: excursie cu barca rapidă și snorkeling"
desc="Mai repede la insula Giftun decât cu barca de excursie: barcă rapidă cu oprire la snorkeling pe recif, privat sau în grup mic. Data la alegere."
s=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',s,1,flags=re.S)
s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',s,1)
s=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{desc}">',s,1)
s=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{title}">',s,1)
s=re.sub(r'<meta property="og:locale" content="[^"]*">','<meta property="og:locale" content="ro_RO">',s,1)
ro='https://pyramidenreisen.eu/ro/excursie-giftun-cu-barca-rapida.html'
s=re.sub(r'<meta property="og:url" content="[^"]*">',f'<meta property="og:url" content="{ro}">',s,1)
s=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{ro}">',s,1)
if 'hreflang="ro"' not in s:
    m=re.search(r'(<link rel="alternate" hreflang="(?:en|de)"[^>]*>)',s)
    s=s[:m.end()]+f'\n<link rel="alternate" hreflang="ro" href="{ro}">'+s[m.end():]
for k in sorted(M,key=len,reverse=True): s=s.replace(k,M[k])
s=s.replace('"inLanguage":"de"','"inLanguage":"ro"')
s=re.sub(r'"url":\s*"https://pyramidenreisen\.eu/giftun-speedboot\.html"',f'"url":"{ro}"',s)
s=re.sub(r'"name":"Giftun Speedboot Tour Hurghada 2027"','"name":"Excursie cu barca rapidă la Giftun 2027"',s)
foot=re.search(r'<footer class="tr-footer">.*?</footer>',s,re.S).group(0)
from pathlib import Path
social = (Path(__file__).resolve().parents[1] / 'footer-social.inc').read_text(encoding='utf-8').strip()
newfoot=f'''<footer class="tr-footer">
<p>© 2026 Tünnes Reisen · Sheraton Street, Hurghada</p>
<p><a href="/impressum.html">Date legale (Impressum)</a>\u00a0· <a href="/stornierung.html">Anulare</a>\u00a0· <a href="/datenschutz.html">Confidențialitate</a>\u00a0· <a href="/giftun-speedboot.html" hreflang="de" lang="de">Deutsch</a>\u00a0· <a href="/en/giftun-speedboat.html" hreflang="en" lang="en">English</a>\u00a0· {social}\u00a0· <a href="https://www.auswaertiges-amt.de" target="_blank" rel="noopener noreferrer">Ministerul de Externe</a>\u00a0· <a href="https://visa2egypt.gov.eg/eVisa/Home" target="_blank" rel="noopener noreferrer">Viză</a>\u00a0· <a href="/alle-seiten.html">Toate paginile</a></p>
</footer>'''
s=s.replace(foot,newfoot,1)
s=s.replace('href="/brand.css"','href="/brand.css?v=20261216-social"')
open('ro/excursie-giftun-cu-barca-rapida.html','w',encoding='utf-8').write(s)
b=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S); t=re.sub(r'<[^>]+>',' ',b)
print('written; verdaechtige Woerter:',[w for w in ['oder ','und ','Insel ','Preis','Ausflug','Bootstour','Ihnen','Sie '] if w in t])
