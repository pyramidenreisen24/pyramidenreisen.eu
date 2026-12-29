#!/usr/bin/env python3
"""Erzeugt /reiseplaner.html aus _build/reiseplaner-daten.json.

Der Planer ist statisch: die Touren stehen als JSON in der Seite, die
Auswahl passiert im Browser. Es wird nichts gespeichert und nichts gebucht.
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

def main():
    rows = json.load(open('_build/reiseplaner-daten.json', encoding='utf-8'))
    # nur Tagestouren mit Interesse und Preis
    HUBS = {'bootstouren-inseln-hurghada.html','touren-hurghada.html','quad-touren-hurghada.html',
            'schnorchelausfluege-hurghada.html','wuestensafaris-hurghada.html','kultur-geschichte-hurghada.html',
            'private-bootstouren-hurghada.html','delfin-aktivitaeten-hurghada.html','wassersport-hurghada.html',
            'seereisen-hurghada.html','tauchen-padi-hurghada.html','nilkreuzfahrten-hurghada.html','pakete.html'}
    trips = [r for r in rows
             if r['interessen'] and r['preis'] and not r['tage']
             and r['url'].lstrip('/') not in HUBS
             and not re.search(r'marsa-alam|safaga|el-quseir|soma-bay|port-ghalib', r['url'])]
    for t in trips:
        t['preis'] = t['preis'].replace('.', '')
    shell = open('gaestestimmen.html', encoding='utf-8').read()
    head_end = shell.find('</head>')
    head = shell[:head_end]
    top = shell[head_end:shell.find('<h1')]
    foot = shell[shell.find('<footer'):]
    if '<main' in top and '</main>' not in foot:
        foot = '</main>\n' + foot
    head = re.sub(r'(?is)<title>.*?</title>',
                  '<title>Reiseplaner: Ihre Woche in Hurghada aus unseren Touren</title>', head, count=1)
    desc = ('Reiseplaner für Hurghada: Sie wählen Tage und Interessen, die Seite schlägt eine Woche aus unseren '
            'eigenen Touren vor, mit Dauer, Preis und Link. Keine Buchung, keine Verfügbarkeit.')
    head = re.sub(r'(?is)(<meta name="description" content=")[^"]*(")',
                  lambda m: m.group(1) + desc + m.group(2), head, count=1)
    head = re.sub(r'(?is)(<link rel="canonical" href=")[^"]*(")',
                  lambda m: m.group(1) + 'https://pyramidenreisen.eu/reiseplaner.html' + m.group(2), head, count=1)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', '', head)
    head = head.replace('<link rel="canonical"',
        '<link rel="alternate" hreflang="de" href="https://pyramidenreisen.eu/reiseplaner.html">\n'
        '<link rel="alternate" hreflang="x-default" href="https://pyramidenreisen.eu/reiseplaner.html">\n'
        '<link rel="canonical"', 1)
    body = '''<h1>Reiseplaner: Ihre Woche in Hurghada</h1>
<div class="card">
<p>Sie sagen uns, wie viele Tage Sie haben und was Sie interessiert. Die Seite schlägt daraus eine Woche zusammen,
ausschließlich aus Touren, die wir selbst anbieten, mit der Dauer und dem Preis, die auf der jeweiligen Tour-Seite stehen.
Das ist ein Vorschlag und keine Buchung: Es wird nichts reserviert, nichts berechnet und keine Verfügbarkeit geprüft.
Jede Tour führt zu ihrer eigenen Seite mit dem Anfrageformular.</p>
</div>
<div class="card">
<h2>Ihre Angaben</h2>
<form id="rp-form" class="rp-form">
<label>Tage<input type="number" id="rp-days" min="3" max="14" value="7"></label>
<fieldset><legend>Was interessiert Sie?</legend>
<label><input type="checkbox" value="meer" checked> Meer und Schnorcheln</label>
<label><input type="checkbox" value="kultur"> Kultur und Städte</label>
<label><input type="checkbox" value="wueste"> Wüste</label>
<label><input type="checkbox" value="tauchen"> Tauchen</label>
</fieldset>
<button type="button" id="rp-go">Vorschlag anzeigen</button>
</form>
</div>
<div class="card">
<h2>Ihr Vorschlag</h2>
<p id="rp-note" class="rp-note"></p>
<ol id="rp-plan" class="rp-plan"></ol>
<p style="margin-top:14px"><a id="rp-send" class="rp-send" href="#" rel="noopener">Diese Woche per WhatsApp anfragen</a></p>
<p class="rp-note" style="margin-top:8px">Der Knopf öffnet WhatsApp mit dem Plan als Text. Abgeschickt wird erst mit dem Senden dort, gebucht ist damit nichts.</p>
</div>
<script id="rp-data" type="application/json">__DATA__</script>
<script>
(function(){
  var trips = JSON.parse(document.getElementById('rp-data').textContent);
  var form = document.getElementById('rp-form');
  var out = document.getElementById('rp-plan');
  var note = document.getElementById('rp-note');
  function lang(d){ return /Tag|Tage/.test(d||'') ? 1 : 0; }
  function build(){
    var days = Math.max(3, Math.min(14, parseInt(document.getElementById('rp-days').value||'7',10)));
    var want = [].slice.call(form.querySelectorAll('fieldset input:checked')).map(function(i){return i.value;});
    if (!want.length) want = ['meer'];
    var pool = trips.filter(function(t){ return t.interessen.some(function(i){ return want.indexOf(i)>=0; }); });
    if (!pool.length) { out.innerHTML=''; note.textContent='Für diese Auswahl haben wir keine Tagestour.'; return; }
    // lange und kurze Tage abwechseln
    var longT = pool.filter(function(t){ return /Ganzer Tag|Std/.test(t.dauer) && !/^ca\\.? ?[1-4]/.test(t.dauer); });
    var shortT = pool.filter(function(t){ return longT.indexOf(t)<0; });
    var plan = [], li=0, si=0;
    for (var d=1; d<=days; d++){
      if (d===1){ plan.push({day:d, free:true, text:'Ankunft. Nichts buchen: Transfer, Visum, Zimmer.'}); continue; }
      var pick;
      if (d%2===0 && li<longT.length){ pick = longT[li++]; }
      else if (si<shortT.length){ pick = shortT[si++]; }
      else if (li<longT.length){ pick = longT[li++]; }
      else { plan.push({day:d, free:true, text:'Freier Tag. Wenn Sie möchten, suchen wir eine zweite Tour heraus.'}); continue; }
      plan.push({day:d, trip:pick});
    }
    out.innerHTML = plan.map(function(p){
      if (p.free) return '<li><b>Tag '+p.day+':</b> '+p.text+'</li>';
      var t=p.trip;
      return '<li><b>Tag '+p.day+':</b> <a href="'+t.url+'">'+t.name+'</a>'
        + (t.dauer? ' · '+t.dauer : '') + (t.preis? ' · ab '+t.preis+' € '+t.einheit : '') + '</li>';
    }).join('');
    var lines = plan.filter(function(p){return p.trip}).map(function(p){return 'Tag '+p.day+': '+p.trip.name.replace(/&amp;/g,'&');});
    var msg = 'Hallo, ich interessiere mich für diese Woche in Hurghada:\n' + lines.join('\n') + '\n\nMein Hotel: \nMein Zeitraum: ';
    document.getElementById('rp-send').href = 'https://wa.me/201026134719?text=' + encodeURIComponent(msg);
    note.textContent = 'Vorschlag aus '+trips.length+' Touren, die zu Ihrer Auswahl passen. '
      + 'Jede Tour steht einmal im Plan, lange und kurze Tage wechseln sich ab. Nichts davon ist gebucht.';
  }
  document.getElementById('rp-go').addEventListener('click', build);
  build();
})();
</script>
<style>
.rp-form{display:grid;gap:10px;max-width:420px}
.rp-form label{display:flex;gap:8px;align-items:center;font-size:15px;color:#33566f}
.rp-form input[type=number]{padding:8px 10px;border:1px solid #cddced;border-radius:8px;font:inherit;max-width:120px}
.rp-form fieldset{border:1px solid #cddced;border-radius:10px;padding:10px 12px;display:grid;gap:6px}
.rp-form legend{font-weight:600;color:#0b3a5a;padding:0 4px}
.rp-form button{padding:12px 18px;border:0;border-radius:10px;background:#25D366;color:#fff;font-weight:bold;font-size:16px;cursor:pointer;max-width:280px}
.rp-plan{padding-left:20px;display:grid;gap:8px}
.rp-plan a{color:#0077b6;font-weight:600;text-decoration:none}
.rp-note{color:#33566f;font-size:14px}
.rp-send{display:inline-block;padding:12px 18px;border-radius:10px;background:#25D366;color:#fff;font-weight:bold;text-decoration:none}
</style>
'''.replace('__DATA__', json.dumps(trips, ensure_ascii=False))
    page = head + top + body + foot
    page = page.replace('<li aria-current="page">Gästestimmen</li>', '<li aria-current="page">Reiseplaner</li>')
    open('reiseplaner.html', 'w', encoding='utf-8').write(page)
    print('reiseplaner.html geschrieben:', len(page), 'Bytes,', len(trips), 'Touren im Planer')

if __name__ == '__main__':
    main()
