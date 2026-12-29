#!/usr/bin/env python3
"""Englische Planungsseite /en/hurghada-excursions.html, gleiche Struktur wie die deutsche."""
import re, html

daten = __import__('json').load(open('_build/hurghada-touren.json', encoding='utf-8'))
donor = open('en/tours-hurghada.html', encoding='utf-8').read()
Z = {  # Gruppe -> (Titel, Text, Hub, Linktext)
 'inseln': ('Islands and boat trips',
   'Most trips head out to the islands and sandbanks off the coast. Most are group trips with lunch on board, some are private boats. If you only want half a day, take the glass-bottom boat or the two-hour run to the sandbank.',
   'en/boat-trips-hurghada.html', 'All boat trips and islands from Hurghada'),
 'kultur': ('Cairo, Luxor and culture',
   'Luxor is about four hours each way, the capital rather more. In return you get the great tomb and temple sites. There are day trips and versions with a flight; with two days you can combine both.',
   'en/culture-history-hurghada.html', 'All culture and history trips'),
 'wueste': ('Desert, quad and riding',
   'You head into the desert behind Hurghada by quad, buggy, jeep or on horseback. Two hours on a quad start at 25 € per person, longer safaris with a Bedouin village and dinner cost more. Children ride as passengers, free under four.',
   'en/desert-safaris-hurghada.html', 'All desert safaris from Hurghada'),
 'tauchen': ('Diving and snorkelling',
   'For divers there are try-dives and PADI courses, for snorkellers guided reef trips. If you would rather stay dry, you see the reef from the glass-bottom boat or the submarine.',
   'en/schnuppertauchen-hurghada.html', 'Diving and snorkelling from Hurghada'),
 'privat': ('Trips you can book privately',
   'Some trips are yours alone: the private speedboat, the private Mahmya trip, the quad tour in Makadi Bay and the El Gouna town tour. On these you pay per boat or per vehicle, not per person.',
   'en/tours-hurghada.html', 'All tours with price and duration'),
 'pakete': ('Packages combining several trips',
   'Five packages combine several experiences in one booking. They suit guests who want to see a lot in one week without booking every day separately.',
   'en/tours-hurghada.html', 'All tours with price and duration'),
}
out = []
out.append('<main class="container">')
out.append('<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/en/">Home</a> › <span>Excursions from Hurghada</span></nav>')
out.append('<h1>Which excursion from Hurghada suits me?</h1>')
out.append('<p style="font-size:1.05rem;margin:0 0 10px">Pickup in Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay and Safaga. This page helps you decide – the full list with prices and duration is on <a href="/en/tours-hurghada.html">all tours from Hurghada</a>.</p>')
out.append('''<div class="card">
<p>Hurghada is where we start: from here we head out to the islands in the Red Sea, into the desert behind the town, and on the long day trips to Cairo and Luxor. You are picked up at your hotel, and not only in Hurghada itself but also in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay and Safaga. You pay on site, after the trip.</p>
<p>This page helps you decide: which kind of trip suits you, what it costs, how long you are out and what to bring. The complete list of tours with price and duration is on its own page; the six groups here lead you there, and what a trip includes is on its own tour page.</p>
<p>Booking runs through WhatsApp: send us the date, the number of people and your hotel, and we confirm pickup time and price. We do not ask for a deposit.</p>
</div>''')
out.append('<nav class="card" aria-label="Topics"><h2>Topics on this page</h2><ul style="columns:2;margin:0;padding-left:18px;line-height:1.8">')
for key, (t, txt, hub, lt) in Z.items():
    n = len([d for d in daten if d.get('gruppe') == key])
    if n: out.append(f'<li><a href="#{key}">{t} ({n})</a></li>')
out.append('<li><a href="#pickup">Hotel pickup</a></li><li><a href="#planning">Planning help</a></li><li><a href="#tips">Tips</a></li><li><a href="#faq">Frequent questions</a></li></ul></nav>')
for key, (t, txt, hub, lt) in Z.items():
    ds = [d for d in daten if d.get('gruppe') == key]
    if not ds: continue
    out.append(f'<section class="card" id="{key}"><h2>{t}</h2><p>{txt}</p>')
    out.append(f'<p>{len(ds)} trips in this group. <a href="/{hub}">{lt}</a></p></section>')
out.append('''<section class="card" id="pickup"><h2>Pickup at your hotel</h2>
<p>We collect you from your hotel and bring you back. Pickup is included in the price, with no transfer surcharge – also outside Hurghada.</p>
<ul>
<li><strong>Hurghada:</strong> pickup at the hotel, included in the price.</li>
<li><strong>El Gouna:</strong> about 25 km north of Hurghada, roughly 35 minutes to the boat harbour, pickup included.</li>
<li><strong>Sahl Hasheesh:</strong> about 30 km south of Hurghada, roughly 40 minutes to the boat harbour, pickup included.</li>
<li><strong>Soma Bay:</strong> about 20 km south of Hurghada, roughly 30 minutes to the boat harbour, pickup included.</li>
<li><strong>Safaga:</strong> about 45 km south of Hurghada, roughly 50 minutes to the boat harbour, pickup included.</li>
<li><strong>El Quseir and Port Ghalib:</strong> a good hour from Hurghada. On some trips pickup there is included, on others a transfer surcharge applies – the tour page says which.</li>
</ul>
<p>The exact pickup time depends on your hotel and the order of pickups. You receive it by WhatsApp the day before.</p></section>''')
out.append('''<section class="card" id="planning"><h2>Planning help</h2>
<h3>What does an excursion from Hurghada cost?</h3>
<p>The cheapest trips start at 18 € per person, for example the El Gouna town tour. Boat trips to the islands are mostly between 25 € and 45 € per person, Abu Dabbab with turtles and dugong is 85 €. Cairo and Luxor start at 80 € to 95 € per person, and multi-day trips and Nile cruises cost more. The price of each trip is on its page and again in the request box.</p>
<h3>Private or in a group?</h3>
<p>Group trips are cheaper because the cost is shared. Private options include the private speedboat, the private Mahmya trip, the quad tour in Makadi Bay and the El Gouna town tour. On private trips you pay per boat or per vehicle, not per person.</p>
<h3>Luxor or Cairo – which is worth more?</h3>
<p>Luxor is closer: about four hours each way, with the Valley of the Kings and Karnak on the programme. Cairo is further, with the pyramids of Giza and the Grand Egyptian Museum. With one day and a first visit to Egypt, most guests take Cairo; those who have been before often take Luxor.</p>
<h3>What fits into a week's holiday?</h3>
<p>Two or three trips a week is realistic if you want beach days in between. A mix works well: one boat trip to an island, one day in the desert and one culture day. Two long day trips back to back are tiring because they start early.</p>
<h3>Trips with children</h3>
<p>Short boat trips with beach time work best with small children, as does the glass-bottom boat where nobody gets wet. On quad tours children ride as passengers; free under four, half price from five. On the long drives to Cairo and Luxor children spend many hours in the vehicle.</p>
<h3>English-speaking support</h3>
<p>We are a team based in Hurghada and we answer in English. For the guide on site: the language is confirmed at booking, so you know beforehand where you stand.</p>
<h3>Book ahead or on site?</h3>
<p>We do not ask for a deposit, so you can also book at short notice. For popular slots – sunset, weekends, holidays – it is still worth asking a day or two ahead. You can cancel free of charge up to 48 hours before pickup.</p></section>''')
out.append('''<section class="card" id="tips"><h2>Tips for your trips</h2>
<ol>
<li>Book the boat trip early in your holiday: if the weather turns, there is still time for another date.</li>
<li>Take more water than you think. There are drinks on board, but not always in the desert.</li>
<li>For the temples in Luxor and Cairo: sturdy shoes, no swimwear. The ground is hot and uneven.</li>
<li>Use reef-safe sunscreen, or better still none right before snorkelling – wear a lycra shirt instead.</li>
<li>Bring cash for extras: photos, drinks on the island, tips. You pay on site.</li>
<li>Ask about the pickup time again the day before if you have changed your phone.</li>
<li>If you are sensitive to motion, take something for travel sickness before the morning boat trip.</li>
</ol>
<h3>Packing list</h3>
<ul><li>Towel and swimwear</li><li>High-factor sunscreen and a hat</li><li>Water bottle</li><li>Cash in euro or Egyptian pounds</li><li>Camera or phone, better in a waterproof case on boats</li><li>A light jacket for the evening drive back</li><li>For culture trips: long trousers, sturdy shoes</li></ul></section>''')
ZIT = [('&bdquo;We had a really lovely dolphin and snorkelling trip! They listened to what we wanted, everyone was very kind and the food was plentiful and good. We would book again any time.&ldquo;','Tini','Dolphin and snorkelling trip from Hurghada','/en/dolphin-tour-hurghada.html'),
 ('&bdquo;A wonderful trip to El Gouna. The guide was always friendly, attentive and helpful. In English. We felt very well looked after. If you want a great trip, choose this one.&ldquo;','Sabine','El Gouna town tour','/en/el-gouna-city-tour.html'),
 ('&bdquo;Private day trips to Cairo and Luxor plus a boat trip with snorkelling to Orange Bay. Our drivers were punctual, very kind and made the driving time pleasant with interesting conversation.&ldquo;','Anja','Private trips','/en/tours-hurghada.html'),
 ('&bdquo;The guide is the loveliest person on earth and fulfils your every wish. The prices are the lowest anywhere, and I have been to Egypt many times. The service is still excellent.&ldquo;','Petra','Tours from Hurghada','/en/tours-hurghada.html')]
out.append('<section class="card"><h2>What guests wrote</h2><div class="review-grid review-grid-2">')
for q, name, trip, link in ZIT:
    out.append(f'<figure class="review-card"><blockquote><p>{q}</p></blockquote><figcaption class="review-name">{name}</figcaption><p class="review-trip">Trip: <a href="{link}">{trip}</a></p></figure>')
out.append('</div></section>')
FAQ = [('How do I book an excursion from Hurghada?','Send us the date, the number of people and your hotel on WhatsApp. We reply with the pickup time and the price. No deposit, you pay on site after the trip.'),
 ('Will I be picked up at my hotel?','Yes. Hotel pickup is included in most trips, also in El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay and Safaga. Where a surcharge applies, the tour page says so.'),
 ('How do I pay?','In cash on site, in euro or Egyptian pounds. We do not ask for an advance payment.'),
 ('Can I cancel free of charge?','More than 48 hours before pickup, free of charge. After that the steps on the cancellation page apply.'),
 ('What happens in bad weather?','If a boat cannot go out because of wind or waves, we move the trip to another day. There is no cost to you.'),
 ('Which trip suits children?','Short boat trips with beach time, the glass-bottom boat and the quad tour as a passenger all work well. Children under four are usually free, from five they pay half.'),
 ('Do I need to be able to swim?','No. For snorkelling there are life jackets and the crew helps you in. On the glass-bottom boat and the submarine you do not enter the water at all.'),
 ('How long do the trips take?','The shortest are about two hours, the island boat trips six to eight hours, and Cairo and Luxor take a full day with an early start. The duration is on every tour page.'),
 ('Do the guides speak English?','We advise you in English. The language of the guide on site is confirmed at booking.'),
 ('Are there discounts for groups and families?','For groups of six or more we quote a group price. Tell us the number of people in your request and we will name the price.')]
out.append('<section class="card" id="faq"><h2>Frequent questions about excursions from Hurghada</h2>')
for q, a in FAQ:
    out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
out.append('</section></main>')

pre = donor[:donor.find('<main')]; suf = donor[donor.find('</main>') + len('</main>'):]
url = 'https://pyramidenreisen.eu/en/hurghada-excursions.html'
title = 'Which Hurghada excursion suits me? Decision guide 2027'
desc = 'Which excursion from Hurghada suits you? Pickup areas, cost, private or group, Luxor or Cairo, tips and frequent questions, plus the way to the right tour.'
def sub1(pat, rep, s):
    return re.sub(pat, rep, s, count=1, flags=re.S)
pre = sub1(r'<title>.*?</title>', f'<title>{title}</title>', pre)
pre = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', pre)
pre = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', pre)
pre = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', pre)
pre = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', pre)
pre = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', pre)
pre = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', pre)
pre = pre.replace('</head>', f'<link rel="alternate" hreflang="en" href="{url}">\n<link rel="alternate" hreflang="x-default" href="https://pyramidenreisen.eu/hurghada-ausfluege.html">\n</head>')
open('en/hurghada-excursions.html', 'w', encoding='utf-8').write(pre + '\n'.join(out) + suf)
print("EN geschrieben:", len(pre) + len('\n'.join(out)) + len(suf), "Bytes")
