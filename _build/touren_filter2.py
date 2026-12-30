#!/usr/bin/env python3
"""Erweitert den vorhandenen Filter auf den beiden grossen Uebersichten
(touren-hurghada.html, en/tours-hurghada.html) um Suche und Kategorie.

Der Filter dort filtert schon nach Preis, Dauer, Gebiet und Abholort und blendet
leere Abschnitte aus. Hier kommen zwei Felder dazu, die dieselbe apply()-Logik
mitbenutzen. Wiederholbar: ein zweiter Lauf aendert nichts.

    python3 _build/touren_filter2.py [--apply]
"""
import re, sys

APPLY = '--apply' in sys.argv
SEITEN = {
    'touren-hurghada.html': {'suche': 'Tour suchen', 'art': 'Art', 'alle': 'Alle Arten'},
    'en/tours-hurghada.html': {'suche': 'Search tours', 'art': 'Type', 'all': 'All types'},
}
MARK = 'data-trfilter-q="1"'


def erweitere(t, lab):
    if MARK in t:
        return t, 'schon-da'
    # 1) Felder in die Filterbox
    anker = '<div class="trfilter" id="trfilter">'
    if anker not in t:
        return t, 'kein-filter'
    alle = lab.get('alle') or lab.get('all')
    felder = (anker +
              '<div><label for="f-q">%s</label><input id="f-q" type="search" placeholder="%s"></div>'
              '<div><label for="f-art">%s</label><select id="f-art"><option value="">%s</option></select></div>'
              % (lab['suche'], lab['suche'], lab['art'], alle))
    t = t.replace(anker, felder, 1)
    # 2) Eingabefeld gestalten
    t = t.replace('.trfilter select{', '.trfilter input{width:100%;padding:10px 12px;border:1px solid #cfe0ef;border-radius:10px;background:#fff;font-size:1rem;color:#0b3c5d;box-sizing:border-box}\n .trfilter select{', 1)
    # 3) Skript erweitern
    a = "  var count=document.getElementById('f-count'), empty=document.getElementById('f-empty');"
    if a not in t:
        return t, 'anker-count-fehlt'
    t = t.replace(a, a + """
  var fq=document.getElementById('f-q'), fart=document.getElementById('f-art');
  var gruppe={}, gesehen=[];
  (function(){
    var walker=document.createTreeWalker(document.body,NodeFilter.SHOW_ELEMENT,null), n, letzte='';
    while((n=walker.nextNode())){
      if(/^H2$/i.test(n.tagName)){ letzte=(n.textContent||'').replace(/\\s+/g,' ').trim(); }
      else if(n.classList&&n.classList.contains('tcard')){
        gruppe[n.getAttribute('href')]=letzte;
        if(letzte&&gesehen.indexOf(letzte)<0){ gesehen.push(letzte);
          var o=document.createElement('option'); o.value=letzte; o.textContent=letzte; fart.appendChild(o); }
      }
    }
  })();""", 1)
    b = "      var ok=okP&&okD&&okG&&okA;"
    if b not in t:
        return t, 'anker-ok-fehlt'
    t = t.replace(b, """      var q=(fq&&fq.value||'').toLowerCase().trim();
      var okQ=!q||((c.textContent||'').toLowerCase().indexOf(q)>=0);
      var okK=!fart.value||gruppe[c.getAttribute('href')]===fart.value;
      var ok=okP&&okD&&okG&&okA&&okQ&&okK;""", 1)
    # Abschnitte sauber schalten: nur die Ueberschrift und den Link direkt ueber dem Raster
    alt_raster = """    [].slice.call(document.querySelectorAll('.tgrid')).forEach(function(g){
      var vis=[].slice.call(g.querySelectorAll('.tcard')).some(function(c){return !c.hidden;});
      g.hidden=!vis;
      var pv=g.previousElementSibling;
      while(pv && (pv.tagName==='P' || pv.tagName==='H2')){
        pv.hidden=!vis; pv=pv.previousElementSibling;
      }
    });"""
    neu_raster = """    [].slice.call(document.querySelectorAll('.tgrid')).forEach(function(g){
      var vis=[].slice.call(g.querySelectorAll('.tcard')).some(function(c){return !c.hidden;});
      g.hidden=!vis;
      var pv=g.previousElementSibling;
      if(pv && pv.tagName==='P'){ pv.hidden=!vis; pv=pv.previousElementSibling; }
      if(pv && pv.tagName==='H2'){ pv.hidden=!vis; }
    });"""
    if alt_raster in t:
        t = t.replace(alt_raster, neu_raster, 1)
    else:
        print('  Rasterblock nicht gefunden (evtl. anders formatiert)')

    c = "  Object.keys(sel).forEach(function(k){ sel[k].addEventListener('change',apply); });"
    t = t.replace(c, c + """
  if(fq){ fq.addEventListener('input',apply); }
  if(fart){ fart.addEventListener('change',apply); }""", 1)
    d = "    Object.keys(sel).forEach(function(k){ sel[k].value=''; }); apply();"
    t = t.replace(d, "    Object.keys(sel).forEach(function(k){ sel[k].value=''; }); if(fq){fq.value='';} if(fart){fart.value='';} apply();", 1)
    e = "  var h=location.hash.replace('#','');"
    if e in t and "URLSearchParams(location.search)" not in t:
        t = t.replace(e, """  try{
    var ps=new URLSearchParams(location.search);
    if(ps.get('q')&&fq){ fq.value=ps.get('q'); }
    if(ps.get('art')&&fart){ fart.value=ps.get('art'); }
  }catch(e){}
""" + e, 1)
    t = t.replace(anker, '<div class="trfilter" id="trfilter" %s>' % MARK, 1)
    return t, 'erweitert'


def main():
    for p, lab in SEITEN.items():
        t = open(p, encoding='utf-8').read()
        neu, status = erweitere(t, lab)
        print('%-30s %s' % (p, status))
        if APPLY and status == 'erweitert':
            open(p, 'w', encoding='utf-8').write(neu)


if __name__ == '__main__':
    main()
