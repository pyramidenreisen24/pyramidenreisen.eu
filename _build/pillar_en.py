# Englische Fassung der Aegypten-Hub-Seite, gleicher Aufbau wie die deutsche,
# Shell (Kopf, Menue, Fusszeile) aus einer vorhandenen englischen Seite.
import re

schale = open('en/tours-hurghada.html', encoding='utf-8').read()
kopf = schale[:schale.find('<main class="container">')]
fuss = schale[schale.find('</main>') + len('</main>'):]

# --- Kopf anpassen ---
titel = 'Egypt excursions: Hurghada, Marsa Alam, Cairo, Luxor and Nile cruises'
beschr = ('Excursions in Egypt at a glance: Hurghada, Marsa Alam, El Gouna, Cairo, Luxor, Aswan and Nile cruises. '
          'Where each region starts, which trips are possible, and how to book.')
kopf = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titel, kopf, flags=re.S)
kopf = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="%s">' % beschr, kopf, count=1)
kopf = re.sub(r'<link rel="canonical" href="[^"]*">',
              '<link rel="canonical" href="https://pyramidenreisen.eu/en/egypt-excursions.html">', kopf, count=1)
kopf = re.sub(r'<meta property="og:url" content="[^"]*">',
              '<meta property="og:url" content="https://pyramidenreisen.eu/en/egypt-excursions.html">', kopf, count=1)
kopf = re.sub(r'<meta property="og:title" content="[^"]*">',
              '<meta property="og:title" content="%s">' % titel, kopf, count=1)
kopf = re.sub(r'<meta property="og:description" content="[^"]*">',
              '<meta property="og:description" content="%s">' % beschr, kopf, count=1)
kopf = re.sub(r'<meta name="twitter:title" content="[^"]*">',
              '<meta name="twitter:title" content="%s">' % titel, kopf, count=1)
kopf = re.sub(r'<meta name="twitter:description" content="[^"]*">',
              '<meta name="twitter:description" content="%s">' % beschr, kopf, count=1)
# hreflang: nur de und en
kopf = re.sub(r'<link rel="alternate" hreflang="[a-z-]+" href="[^"]*">\n?', '', kopf)
alt = ('<link rel="alternate" hreflang="de" href="https://pyramidenreisen.eu/aegypten-ausfluege.html">\n'
       '<link rel="alternate" hreflang="en" href="https://pyramidenreisen.eu/en/egypt-excursions.html">\n'
       '<link rel="alternate" hreflang="x-default" href="https://pyramidenreisen.eu/aegypten-ausfluege.html">\n')
kopf = kopf.replace('<link rel="canonical"', alt + '<link rel="canonical"', 1)
# JSON-LD der Vorlage entfernen (beschreibt die Tourenliste, nicht diese Seite)
kopf = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', kopf, flags=re.S)

main = '''<main class="container">
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/en/">Home</a></li><li aria-current="page">Egypt excursions</li></ol></nav>
<h1>Egypt excursions</h1>
<div style="text-align:center;margin:18px 0 6px"><a href="https://wa.me/201281758065?text=Hello%2C%20I%20am%20interested%20in%3A%20Egypt%20excursions" target="_blank" rel="noopener noreferrer" style="display:inline-block;background:#25D366;color:#fff;font-weight:bold;padding:14px 24px;border-radius:10px;font-size:17px;text-decoration:none">Ask on WhatsApp</a></div>
<p>This page brings together the regions where we run excursions. Each region has its own page with the full list, duration and price; here you can see what is possible where.</p>
<div class="grid">
<div class="card"><h2>Hurghada</h2><p>Islands, snorkelling, desert and culture from Hurghada, El Gouna, Makadi Bay, Sahl Hasheesh, Soma Bay and Safaga. Every trip starts with a pickup at your hotel.</p><p><a href="/en/tours-hurghada.html">Hurghada excursions</a></p></div>
<div class="card"><h2>Marsa Alam</h2><p>Abu Dabbab with the dugongs, Sataya, reef snorkelling and day trips from the hotels in the south.</p><p><a href="/en/marsa-alam-trips.html">Trips from Marsa Alam</a></p></div>
<div class="card"><h2>El Gouna</h2><p>The lagoon town north of Hurghada with its own harbour and its own beaches: the catamaran sailing trip and the beach days start here, everything else with a pickup at your hotel.</p><p><a href="/en/el-gouna-trips.html">Trips from El Gouna</a></p></div>
<div class="card"><h2>Cairo</h2><p><a href="/en/giza-pyramids.html">Giza with the Sphinx and the Grand Egyptian Museum</a>, one day or two, from Hurghada and from Marsa Alam.</p><p><a href="/en/cairo-trips-hurghada.html">Cairo trips from Hurghada</a></p></div>
<div class="card"><h2>Luxor</h2><p>Karnak, the Valley of the Kings and Hatshepsut, in one day or with a night in Luxor.</p><p><a href="/en/luxor-trips-hurghada.html">Luxor trips from Hurghada</a></p></div>
<div class="card"><h2>Aswan</h2><p>Philae, the High Dam and the Unfinished Obelisk, on their own or as part of a Nile cruise.</p><p><a href="/en/aswan-sights.html">Aswan</a></p></div>
<div class="card"><h2>Nile cruises</h2><p>Between Luxor and Aswan, several nights, with a guide.</p><p><a href="/en/nile-cruises-hurghada.html">Nile cruises</a></p></div>
</div>
<h2>Trips over several days</h2>
<ul class="clean">
<li><a href="/en/cairo-luxor-two-days-marsa-alam.html">Cairo and Luxor in two days from Marsa Alam</a></li>
<li><a href="/en/aswan-abu-simbel-two-days-private-marsa-alam.html">Aswan and Abu Simbel, two days</a></li>
<li><a href="/en/cairo-two-days-private.html">Cairo in two days</a></li>
<li><a href="/en/packages.html">Packages made of several trips</a></li>
</ul>
<h2>Private or in a group</h2>
<p>Some trips you do alone with your own group, others together with other guests. Which applies is stated on each trip page; the private options are collected on <a href="/en/private-tours-egypt.html">Private tours Egypt</a>.</p>
<h2>How to book</h2>
<p>Pick the trip, fill in the date, the number of people and your hotel in the form on the trip page, and send the request. You pay on site; we do not ask for a deposit. The exact pickup time comes with our confirmation.</p>
<p><a class="btn" href="/en/tours-hurghada.html" style="display:inline-block;background:#0077b6;color:#fff;padding:12px 20px;border-radius:8px;font-weight:700;text-decoration:none">All excursions from Hurghada</a></p>
</main>'''

open('en/egypt-excursions.html', 'w', encoding='utf-8').write(kopf + main + fuss)
print('en/egypt-excursions.html geschrieben')
