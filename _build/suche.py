#!/usr/bin/env python3
"""Clientseitige Suche: Index aus Titel und Kurzbeschreibung, Suchseite /suche.html.

Kein Google-Programm, kein externer Dienst. Der Index wird beim Lauf erzeugt
und liegt als /suche-index.json neben den Seiten. Die Suche im Browser liest
diesen Index und filtert lokal.

Aufruf aus dem Repo-Wurzelverzeichnis:
    python3 _build/suche.py            # schreibt Index und Seite
    python3 _build/suche.py --dry-run

Idempotent: schreibt nur, wenn sich etwas geaendert hat.
"""
import os
import re
import sys
import glob
import json
import html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DRY = '--dry-run' in sys.argv

AUS = {'404.html', 'suche.html', 'google-site-verification.html'}

SEITE = '''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Suche | Tünnes Reisen by Pyramiden Reisen EU</title>
<meta name="description" content="Alle Seiten dieser Website durchsuchen: Touren, Hotels, Ratgeber und Ziele in Hurghada, Makadi Bay und Marsa Alam.">
<link rel="canonical" href="https://pyramidenreisen.eu/suche.html">
<link rel="stylesheet" href="/brand.css?v=20261230-css15">
<link rel="icon" href="/favicon.ico" sizes="any">
<meta name="robots" content="noindex,follow">
<style>
.skip-link{position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden}
.skip-link:focus{position:static;width:auto;height:auto;left:0;padding:10px 16px;background:#0b3a5a;color:#fff;font-weight:700;border-radius:0 0 8px 0}
.suchfeld{display:flex;gap:8px;margin:18px 0 6px;flex-wrap:wrap}
.suchfeld input{flex:1 1 260px;min-height:48px;padding:12px 14px;font-size:16px;border:1px solid #cfe0ee;border-radius:10px;font-family:inherit}
.suchfeld button{min-height:48px;padding:12px 20px;border:0;border-radius:10px;background:#0b3a5a;color:#fff;font-size:16px;font-weight:700;cursor:pointer}
.suchhinweis{font-size:14px;color:#4a6b80;margin:0 0 18px}
.suchtreffer{list-style:none;padding:0;margin:0;display:grid;gap:14px}
.suchtreffer li{background:#fff;border:1px solid #e3ecf5;border-radius:12px;padding:14px 16px}
.suchtreffer a{font-size:17px;font-weight:700;color:#0b3a5a;text-decoration:none}
.suchtreffer a:hover{text-decoration:underline}
.suchtreffer p{margin:6px 0 0;font-size:15px;line-height:1.6;color:#24384a}
.suchsprache{font-size:12px;font-weight:700;color:#4a6b80;border:1px solid #dbe8f3;border-radius:999px;padding:1px 8px;margin-left:8px;vertical-align:middle}
.suchleer{font-size:15px;color:#24384a}
</style>
</head>
<body>
<a class="skip-link" href="#main">Zum Inhalt springen</a>
<div class="tr-brandbar"><a class="tr-brandbar-in" href="/"><img class="tr-brandbar-logo" src="/images/brand/tuennes-reisen-lockup-1332.webp" alt="Tünnes Reisen by Pyramiden Reisen EU" width="414" height="120" loading="eager"></a></div>
<main id="main" style="max-width:900px;margin:0 auto;padding:20px">
<h1 style="text-align:left">Suche</h1>
<form class="suchfeld" role="search" onsubmit="return false">
<label for="q" class="suchhinweis" style="flex:1 1 100%;margin:0">Wonach suchen Sie? Zum Beispiel White Island, Quad Makadi, Luxor, Hotel.</label>
<input id="q" type="search" autocomplete="off" placeholder="Suchbegriff eingeben" aria-describedby="trefferzahl">
<button type="submit" id="los">Suchen</button>
</form>
<p class="suchhinweis" id="trefferzahl" aria-live="polite"></p>
<ul class="suchtreffer" id="treffer"></ul>
<p class="suchleer" id="leer" hidden>Dazu haben wir keine Seite gefunden. Schreiben Sie uns per WhatsApp, wir helfen direkt weiter.</p>
</main>
<footer class="tr-footer"><p><a href="/">Startseite</a> <a href="/alle-seiten.html">Alle Seiten</a> <a href="/touren-hurghada.html">Alle Touren</a> <a href="/impressum.html">Impressum</a> <a href="/datenschutz.html">Datenschutz</a></p></footer>
<script>
(function(){
  var idx=null, feld=document.getElementById('q'), liste=document.getElementById('treffer'),
      zahl=document.getElementById('trefferzahl'), leer=document.getElementById('leer');
  function laden(){
    if(idx) return Promise.resolve(idx);
    return fetch('/suche-index.json').then(function(r){return r.json()}).then(function(d){idx=d;return d});
  }
  function klein(s){return (s||'').toLowerCase()}
  function suchen(q){
    var w=klein(q).split(/\\s+/).filter(function(x){return x.length>1});
    if(!w.length){liste.innerHTML='';zahl.textContent='';leer.hidden=true;return}
    laden().then(function(d){
      var treffer=[];
      for(var i=0;i<d.length;i++){
        var t=klein(d[i].t), b=klein(d[i].d), punkte=0, alle=true;
        for(var j=0;j<w.length;j++){
          var imTitel=t.indexOf(w[j])>-1, imText=b.indexOf(w[j])>-1;
          if(!imTitel&&!imText){alle=false;break}
          punkte += imTitel?3:1;
        }
        if(!alle) continue;
        if(t.indexOf(klein(q))>-1) punkte+=5;
        if(t.indexOf(klein(q))===0) punkte+=6;
        if(d[i].l==='de') punkte+=2;
        if(d[i].u.split('/').length===2) punkte+=1;
        treffer.push([punkte,d[i]]);
      }
      treffer.sort(function(a,b){return b[0]-a[0]||a[1].t.length-b[1].t.length});
      var top=treffer.slice(0,20);
      liste.innerHTML='';
      for(var k=0;k<top.length;k++){
        var e=top[k][1], li=document.createElement('li'), a=document.createElement('a');
        a.href=e.u; a.textContent=e.t;
        if(e.l&&e.l!=='de'){var sp=document.createElement('span');sp.className='suchsprache';sp.textContent=e.l.toUpperCase();a.appendChild(sp)}
        var p=document.createElement('p'); p.textContent=e.d||'';
        li.appendChild(a); if(e.d) li.appendChild(p); liste.appendChild(li);
      }
      zahl.textContent = top.length ? (treffer.length + (treffer.length===1?' Seite':' Seiten') + ' gefunden') : '';
      leer.hidden = top.length>0;
    });
  }
  feld.addEventListener('input', function(){ if(feld.value.trim().length>2) suchen(feld.value) });
  document.getElementById('los').addEventListener('click', function(){ suchen(feld.value) });
  document.querySelector('form').addEventListener('submit', function(e){e.preventDefault(); suchen(feld.value)});
  if(location.hash==='#q'||location.search.indexOf('q=')>-1){
    var m=location.search.match(/[?&]q=([^&]*)/); if(m){feld.value=decodeURIComponent(m[1]);suchen(feld.value)}
  }
})();
</script>
</body>
</html>
'''


def lang_von(s):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', s)
    return m.group(1).lower()[:2] if m else 'de'


def index_bauen():
    daten = []
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('.git') or f in AUS:
            continue
        s = open(f, encoding='utf-8', errors='replace').read()
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', s, re.I):
            continue
        t = re.search(r'<title>(.*?)</title>', s, re.S)
        d = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', s)
        if not t:
            continue
        titel = H.unescape(re.sub(r'\s+', ' ', t.group(1))).strip()
        besch = H.unescape(re.sub(r'\s+', ' ', d.group(1))).strip() if d else ''
        if len(besch) > 180:
            besch = besch[:177].rsplit(' ', 1)[0] + '…'
        daten.append({'u': '/' + f, 't': titel[:120], 'd': besch, 'l': lang_von(s)})
    return daten


def schreiben(pfad, inhalt):
    alt = open(pfad, encoding='utf-8').read() if os.path.exists(pfad) else None
    if alt == inhalt:
        return False
    if not DRY:
        open(pfad, 'w', encoding='utf-8').write(inhalt)
    return True


def main():
    daten = index_bauen()
    js = json.dumps(daten, ensure_ascii=False, separators=(',', ':'))
    a = schreiben('suche-index.json', js)
    b = schreiben('suche.html', SEITE)
    print(('TROCKENLAUF' if DRY else 'GESCHRIEBEN'),
          '| Seiten im Index:', len(daten),
          '| Index neu:', a, '| Suchseite neu:', b,
          '| Indexgroesse: %.0f KB' % (len(js.encode('utf-8')) / 1024))


if __name__ == '__main__':
    main()
