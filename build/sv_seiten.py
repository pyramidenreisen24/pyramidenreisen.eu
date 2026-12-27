#!/usr/bin/env python3
"""Schwedische Seite: Flüge nach Hurghada und Marsa Alam."""
import re

donor = open('sv/valja-utflykt-hurghada.html', encoding='utf-8').read()
URL = 'https://pyramidenreisen.eu/sv/flyg-till-egypten.html'

out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Brödsmulor"><a href="/sv/">Hem</a> › <span>Flyg till Egypten</span></nav>')
out.append('<h1>Flyg till Hurghada och Marsa Alam</h1>')
out.append('''<div class="card">
<p>Planerar du semestern vid Röda havet och saknar flyget? Välj avgångs- och ankomstflygplats i sökningen hos Skyscanner. Vi anger medvetet inga priser på den här sidan: flygpriser ändras varje timme och varje siffra här skulle vara fel i morgon.</p>
<p><a class="cta-wa" style="background:#0077b6" href="https://www.skyscanner.se/" target="_blank" rel="noopener noreferrer">Sök flyg hos Skyscanner ↗</a></p>
<p style="font-size:.92rem;color:#4a627b">Sökningen öppnas hos skyscanner.se i en ny flik. Det är en extern sida som vi inte driver: priser, tillgänglighet och bokning ligger hos Skyscanner och flygbolagen. Vi får inga priser och inga bokningsuppgifter därifrån.</p>
</div>''')
out.append('''<div class="card">
<h2>Linjeflyg eller charterflyg: skillnaden</h2>
<p>Båda finns i samma sökning. Skillnaden avgör hur flexibel du är om planerna ändras.</p>
<h3>Linjeflyg</h3>
<ul><li>Flygbolaget flyger enligt fast tidtabell, hela året, oavsett hur fullt planet är.</li>
<li>Avtalet är med flygbolaget. Ombokning och avbokning följer villkoren i din biljett.</li>
<li>Från många flygplatser med mellanlandning, till exempel via Kairo, Istanbul eller München.</li></ul>
<h3>Charterflyg</h3>
<ul><li>En researrangör chartrar hela planet för sitt program. Därför flyger det oftast bara under säsongen och ofta direkt.</li>
<li>Platserna säljs mest i paket med hotell, ibland också som enbart flyg.</li>
<li>Datumen är fasta, men priset är ofta lägre. Ställs flyget in ordnar arrangören en ersättningsförbindelse.</li></ul>
<p>Om det finns en direktförbindelse till Hurghada från din flygplats beror på flygplatsen och säsongen. Till Marsa Alam finns det sammanlagt betydligt färre förbindelser än till Hurghada. Sökningen visar båda, även förbindelser med mellanlandning.</p>
</div>''')
out.append('''<div class="card">
<h2>Ankomst: visum, transfer, första dagen</h2>
<ul>
<li>Pass: giltigt vid inresan i minst sex månader till.</li>
<li>Visum: 30 USD vid inresan på flygplatsen eller i förväg som e-visum via visa2egypt.gov.eg. Detaljer och aktuella avgifter finns på den officiella sidan.</li>
<li>Transfer: från flygplatsen i Hurghada till hotellet tar det ungefär 20 till 45 minuter beroende på läget. När du bokar en utflykt hos oss hämtar vi dig på hotellet; flygplatstransfern ordnar du via ditt hotell eller din researrangör.</li>
</ul>
</div>''')
out.append('''<div class="card">
<h2>Vem bokar flyget</h2>
<p>Vi är en researrangör i Hurghada och ordnar utflykter, båtturer och dagar vid havet. Vi säljer inga flygbiljetter och utfärdar inga fakturor för flyg.</p>
<p>Bokningen gör du direkt hos Skyscanner, hos flygbolaget eller hos en resebyrå. Avtalet om flyget gäller mellan dig och leverantören, inte med oss.</p>
<p>Vill du ha personlig rådgivning: vår partner HG-Reisen i Wertingen säljer enskilda flyg, paketresor, hotell och kryssningar. Telefon 08272 993846, e-post hg-reisen@gmx.de.</p>
</div>''')
out.append('''<div class="card">
<h2>Vanliga frågor</h2>
<details><summary>Varför står inga priser på sidan?</summary><p>Därför att flygpriser ändras hela tiden. En siffra här skulle snabbt vara inaktuell och leda dig fel. Aktuellt pris visar sökningen hos Skyscanner.</p></details>
<details><summary>Bokar ni flygen åt mig?</summary><p>Nej. Vi bokar inga flyg och säljer inga biljetter. Vid frågor om flygbokning hjälper Skyscanner eller vår partner HG-Reisen.</p></details>
<details><summary>Kan jag boka flyg och utflykter tillsammans?</summary><p>Utflykterna bokar du hos oss, flyget separat. Skriv dina resedatum till oss, så lägger vi utflykterna så att de passar din ankomst och avresa.</p></details>
<details><summary>När bör jag boka flyget?</summary><p>För högsäsongen, alltså jul, påsk och sommarlovet, är det värt att titta tidigt. Någon garanti för att priset stiger eller sjunker senare finns inte.</p></details>
</div>''')
out.append('''<div class="card"><h2>Frågor om din vistelse?</h2>
<p>Skriv till oss på WhatsApp. Vi svarar på svenska och berättar vilka utflykter som passar dina flygtider.</p>
<p>WhatsApp: +20 128 175 8065<br>Dygnet runt (egyptisk tid).</p></div>''')
out.append('<div class="card"><h2>Passar också</h2><ul class="clean">'
           '<li><a href="/sv/alla-utflykter.html">Alla utflykter från Hurghada och Marsa Alam</a></li>'
           '<li><a href="/sv/valja-utflykt-hurghada.html">Vilken utflykt passar mig?</a></li>'
           '<li><a href="/sv/hotell/index.html">Hotellen vid Röda havet</a></li></ul></div>')
out.append('</main>')

title = 'Flyg till Hurghada och Marsa Alam: sök och boka'
desc = 'Hur du hittar flyg till Hurghada eller Marsa Alam, skillnaden mellan linje- och charterflyg, visum och transfer vid ankomst.'
pre = donor[:donor.find('<main')]; suf = donor[donor.find('</main>') + len('</main>'):]
def s1(p, r, t): return re.sub(p, r, t, count=1, flags=re.S)
pre = s1(r'<title>.*?</title>', f'<title>{title}</title>', pre)
pre = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
pre = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', pre)
pre = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', pre)
pre = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
pre = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', pre)
open('sv/flyg-till-egypten.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print("SV-Flugseite geschrieben")

# --- Marsa Alam
URL2 = 'https://pyramidenreisen.eu/sv/marsa-alam-utflykter.html'
out = ['<main class="container">']
out.append('<nav class="breadcrumb" aria-label="Brödsmulor"><a href="/sv/">Hem</a> › <span>Utflykter från Marsa Alam</span></nav>')
out.append('<h1>Utflykter från Marsa Alam</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Marsa Alam ligger söder om Hurghada. En del turer utgår direkt härifrån, andra kräver vägen upp till Hurghada. '
           'Vill du välja bland alla turer, se <a href="/sv/alla-utflykter.html">alla utflykter</a>.</p>')
out.append('''<div class="card">
<h2>Vad som går från Marsa Alam</h2>
<p>Abu Dabbab, den grunda viken med sjögräsängarna, ligger söder om Marsa Alam. Härifrån är resan betydligt kortare än från Hurghada, och priset lägre. Skriv vilket hotell du bor på, så säger vi priset innan bokning.</p>
<p>Utflykterna från Marsa Alam startar på plats, inte med transfer från Hurghada. Vid bokning säger vi vilka hotell vi hämtar på och vilken tid. Det som utgår från Hurghada står på turernas egna sidor. Bor du i Marsa Alam, skriv till oss ändå: vi säger vad som går härifrån och vad som inte gör det.</p>
</div>''')
out.append('''<div class="card">
<h2>Restider: hur länge transfern tar</h2>
<p>Marsa Alam är en lång kuststräcka, och restiden beror på var hotellet ligger. För turerna härifrån betyder det:</p>
<ul>
<li>Abu Dabbab ligger söder om Marsa Alam, resan är betydligt kortare än från Hurghada, där den tar fyra timmar per väg.</li>
<li>Till Hamata och Sataya-revet är det från Marsa Alam ungefär 111 kilometer, drygt en timme. Från Port Ghalib ungefär 173 kilometer, från El Quseir ungefär 245.</li>
<li>Till Luxor, Edfu och Assuan går resan inåt landet. Kulturturerna börjar därför tidigt och är tillbaka på kvällen.</li>
</ul>
<p>Skriv i förfrågan vilket hotell du bor på, så anger vi upphämtningstiden för just den sträckan.</p>
</div>''')
out.append('''<div class="card">
<h2>Turer härifrån</h2>
<ul class="clean">
<li><a href="/sv/kairo-fran-marsa-alam.html">Kairo från Marsa Alam – en dag med flyg</a></li>
<li><a href="/sv/hotell/index.html">Hotellen vid Röda havet, även i Marsa Alam</a></li>
</ul>
<p>Fler turer från Marsa Alam ordnar vi på förfrågan. Skriv vilket hotell du bor på och vilka datum det gäller, så säger vi vad som går och vad det kostar.</p>
</div>''')
out.append('''<div class="card"><h2>Frågor?</h2>
<p>Skriv till oss på WhatsApp. Vi svarar på svenska.</p>
<p>WhatsApp: +20 128 175 8065<br>Dygnet runt (egyptisk tid).</p></div>''')
out.append('</main>')
title2 = 'Utflykter från Marsa Alam: vad som går härifrån'
desc2 = 'Vilka utflykter som utgår från Marsa Alam, hur lång transfern är och hur du bokar. Hotellen i området och Kairo med flyg.'
pre2 = donor[:donor.find('<main')]; suf2 = donor[donor.find('</main>') + len('</main>'):]
pre2 = s1(r'<title>.*?</title>', f'<title>{title2}</title>', pre2)
pre2 = s1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc2}">', pre2)
pre2 = s1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL2}">', pre2)
pre2 = s1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title2}">', pre2)
pre2 = s1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc2}">', pre2)
pre2 = s1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL2}">', pre2)
open('sv/marsa-alam-utflykter.html', 'w', encoding='utf-8').write(pre2 + '\n'.join(out) + suf2)
print("SV-Marsa-Alam-Seite geschrieben")
