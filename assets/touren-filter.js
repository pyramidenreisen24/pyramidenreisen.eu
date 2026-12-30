/* Filter und Suche fuer die Tourenuebersicht (Pyramiden Reisen EU).
   Baut die Leiste aus dem, was auf der Seite schon steht: Karten (.tcard),
   ihre Abschnittsueberschriften und ihre data-Attribute (data-dauer).
   Ohne JavaScript bleibt die Liste unveraendert lesbar.
   Vorbelegung ueber die Adresse: ?q=text&art=<gruppe>&dauer=halbtag|ganztag|mehrtag */
(function () {
  'use strict';
  var D = document;
  var T = {
    de: {suchen: 'Tour suchen', alle: 'Alle', art: 'Art', dauer: 'Dauer', halbtag: 'Halbtag', ganztag: 'Ganztag', mehrtag: 'Mehrere Tage', nichts: 'Zu dieser Auswahl passt keine Tour. Suchbegriff kuerzen oder Filter zuruecksetzen.', reset: 'Zuruecksetzen', treffer: 'Touren' },
    en: {suchen: 'Search tours', alle: 'All', art: 'Type', dauer: 'Duration', halbtag: 'Half day', ganztag: 'Full day', mehrtag: 'Multi-day', nichts: 'No tour matches this selection. Shorten the search or reset the filters.', reset: 'Reset', treffer: 'tours' },
    ro: {suchen: 'Caută excursii', alle: 'Toate', art: 'Tip', dauer: 'Durată', halbtag: 'Jumătate de zi', ganztag: 'Zi întreagă', mehrtag: 'Mai multe zile', nichts: 'Nicio excursie nu corespunde. Scurtează căutarea sau resetează filtrele.', reset: 'Resetează', treffer: 'excursii' },
    fr: {suchen: 'Rechercher une excursion', alle: 'Toutes', art: 'Type', dauer: 'Durée', halbtag: 'Demi-journée', ganztag: 'Journée entière', mehrtag: 'Plusieurs jours', nichts: 'Aucune excursion ne correspond. Raccourcissez la recherche ou réinitialisez les filtres.', reset: 'Réinitialiser', treffer: 'excursions' },
    nl: {suchen: 'Zoek excursie', alle: 'Alle', art: 'Soort', dauer: 'Duur', halbtag: 'Halve dag', ganztag: 'Hele dag', mehrtag: 'Meerdaags', nichts: 'Geen excursie gevonden. Kort de zoekopdracht in of wis de filters.', reset: 'Wissen', treffer: 'excursies' },
    pl: {suchen: 'Szukaj wycieczki', alle: 'Wszystkie', art: 'Rodzaj', dauer: 'Czas', halbtag: 'Pół dnia', ganztag: 'Cały dzień', mehrtag: 'Kilka dni', nichts: 'Brak wycieczki dla tego wyboru. Skróć wyszukiwanie lub wyczyść filtry.', reset: 'Wyczyść', treffer: 'wycieczek' },
    sv: {suchen: 'Sök utflykt', alle: 'Alla', art: 'Typ', dauer: 'Längd', halbtag: 'Halvdag', ganztag: 'Heldag', mehrtag: 'Flera dagar', nichts: 'Ingen utflykt matchar. Förkorta sökningen eller återställ filtren.', reset: 'Återställ', treffer: 'utflykter' },
    hu: {suchen: 'Túra keresése', alle: 'Összes', art: 'Típus', dauer: 'Időtartam', halbtag: 'Fél nap', ganztag: 'Egész nap', mehrtag: 'Több nap', nichts: 'Nincs a szűrésnek megfelelő túra. Rövidítse a keresést vagy törölje a szűrőket.', reset: 'Törlés', treffer: 'túra' },
    ar: {suchen: 'ابحث عن رحلة', alle: 'الكل', art: 'النوع', dauer: 'المدة', halbtag: 'نصف يوم', ganztag: 'يوم كامل', mehrtag: 'عدة أيام', nichts: 'لا توجد رحلة مطابقة. اختصر البحث أو أعد ضبط المرشحات.', reset: 'إعادة ضبط', treffer: 'رحلات' }
  };
  var lang = (D.documentElement.getAttribute('lang') || 'de').slice(0, 2).toLowerCase();
  var t = T[lang] || T.en;

  function start() {
    var cards = [].slice.call(D.querySelectorAll('.tcard'));
    if (cards.length < 6) { return; }
    var grid = cards[0].closest('.tgrid') || cards[0].parentNode;
    if (!grid || !grid.parentNode) { return; }

    // Gruppe je Karte: die letzte Ueberschrift davor
    var gruppe = new Map(), letzte = '', gruppen = [];
    var walker = D.createTreeWalker(D.body, NodeFilter.SHOW_ELEMENT, null);
    var n;
    while ((n = walker.nextNode())) {
      if (/^H2$/i.test(n.tagName)) {
        letzte = (n.textContent || '').replace(/\s+/g, ' ').trim();
      } else if (n.classList && n.classList.contains('tcard')) {
        gruppe.set(n, letzte);
        if (letzte && gruppen.indexOf(letzte) < 0) { gruppen.push(letzte); }
      }
    }

    var box = D.createElement('div');
    box.className = 'tfilter';
    box.setAttribute('role', 'search');

    var lab = D.createElement('label');
    lab.className = 'tfilter-q';
    var span = D.createElement('span');
    span.className = 'sr-only';
    span.textContent = t.suchen;
    var inp = D.createElement('input');
    inp.type = 'search';
    inp.placeholder = t.suchen;
    inp.setAttribute('aria-label', t.suchen);
    lab.appendChild(span); lab.appendChild(inp);

    // Ueberschriften merken, hinter denen es Karten gibt (vor dem ersten Filtern)
    var kopfH2 = [];
    var h2vor = D.querySelectorAll('h2');
    for (var hi = 0; hi < h2vor.length; hi++) {
      var e2 = h2vor[hi].nextElementSibling, hatKarte = false;
      while (e2 && e2.tagName !== 'H2') {
        if (e2.classList && e2.classList.contains('tcard')) { hatKarte = true; break; }
        if (e2.querySelector && e2.querySelector('.tcard')) { hatKarte = true; break; }
        e2 = e2.nextElementSibling;
      }
      if (hatKarte) { kopfH2.push(h2vor[hi]); }
    }

    var zustand = { q: '', art: '', dauer: '' };
    var chips = [];

    var zeile1 = D.createElement('div');
    zeile1.className = 'tfilter-row';
    zeile1.appendChild(chip(t.alle, 'art', ''));
    gruppen.forEach(function (g) { zeile1.appendChild(chip(g, 'art', g)); });

    var zeile2 = D.createElement('div');
    zeile2.className = 'tfilter-row';
    zeile2.appendChild(chip(t.alle, 'dauer', ''));
    zeile2.appendChild(chip(t.halbtag, 'dauer', 'halbtag'));
    zeile2.appendChild(chip(t.ganztag, 'dauer', 'ganztag'));
    zeile2.appendChild(chip(t.mehrtag, 'dauer', 'mehrtag'));

    var leer = D.createElement('p');
    leer.className = 'tfilter-leer';
    leer.hidden = true;
    leer.textContent = t.nichts;

    function chip(text, feld, wert) {
      var b = D.createElement('button');
      b.type = 'button';
      b.className = 'tfilter-chip';
      b.textContent = text;
      b.setAttribute('data-feld', feld);
      b.setAttribute('data-wert', wert);
      b.setAttribute('aria-pressed', wert === '' ? 'true' : 'false');
      b.addEventListener('click', function () {
        zustand[feld] = wert;
        chips.forEach(function (c) {
          if (c.getAttribute('data-feld') === feld) {
            c.setAttribute('aria-pressed', c === b ? 'true' : 'false');
          }
        });
        anwenden();
      });
      chips.push(b);
      return b;
    }

    function dauerKlasse(karte) {
      var d = parseFloat(karte.getAttribute('data-dauer') || '');
      if (isNaN(d)) { return ''; }
      if (d <= 7) { return 'halbtag'; }
      if (d <= 24) { return 'ganztag'; }
      return 'mehrtag';
    }

    function anwenden() {
      var q = zustand.q.toLowerCase().trim();
      var sichtbar = 0;
      cards.forEach(function (k) {
        var text = (k.textContent || '').toLowerCase();
        var ok = (!q || text.indexOf(q) >= 0) &&
                 (!zustand.art || gruppe.get(k) === zustand.art) &&
                 (!zustand.dauer || dauerKlasse(k) === zustand.dauer);
        k.hidden = !ok;
        if (ok) { sichtbar++; }
      });
      // leere Abschnitte ausblenden: erst die Raster, dann jede Ueberschrift,
      // die bis zur naechsten Ueberschrift keine sichtbare Karte mehr hat
      var raster = D.querySelectorAll('.tgrid');
      for (var i = 0; i < raster.length; i++) {
        var g = raster[i];
        var offen = [].slice.call(g.querySelectorAll('.tcard')).some(function (c) { return !c.hidden; });
        g.hidden = !offen;
      }
      for (var j = 0; j < kopfH2.length; j++) {
        var h = kopfH2[j], el = h.nextElementSibling, hat = false;
        while (el && el.tagName !== 'H2') {
          if (el.classList && el.classList.contains('tcard') && !el.hidden) { hat = true; break; }
          if (el.querySelector && el.querySelector('.tcard:not([hidden])')) { hat = true; break; }
          el = el.nextElementSibling;
        }
        if (el && el.tagName === 'H2' || !el) { h.hidden = !hat; }
        if (hat === false && el && el.tagName === 'H2') {
          // den Link direkt unter der Ueberschrift mitnehmen
          var nx = h.nextElementSibling;
          if (nx && nx.tagName === 'P') { nx.hidden = true; }
        }
      }
      leer.hidden = sichtbar > 0;
      // Vorbelegung in die Adresse schreiben, damit man sie teilen kann
      try {
        var p = new URLSearchParams();
        if (zustand.q) { p.set('q', zustand.q); }
        if (zustand.art) { p.set('art', zustand.art); }
        if (zustand.dauer) { p.set('dauer', zustand.dauer); }
        var neu = location.pathname + (p.toString() ? '?' + p.toString() : '');
        history.replaceState(null, '', neu);
      } catch (e) {}
    }

    inp.addEventListener('input', function () { zustand.q = inp.value; anwenden(); });

    box.appendChild(lab);
    box.appendChild(zeile1);
    box.appendChild(zeile2);
    box.appendChild(leer);
    grid.parentNode.insertBefore(box, grid);

    // Vorbelegung aus der Adresse
    try {
      var ps = new URLSearchParams(location.search);
      if (ps.get('q')) { inp.value = ps.get('q'); zustand.q = ps.get('q'); }
      if (ps.get('art')) { zustand.art = ps.get('art'); }
      if (ps.get('dauer')) { zustand.dauer = ps.get('dauer'); }
      chips.forEach(function (c) {
        var f = c.getAttribute('data-feld'), w = c.getAttribute('data-wert');
        if (zustand[f] === w) { c.setAttribute('aria-pressed', 'true'); }
        else if (c.getAttribute('aria-pressed') === 'true' && zustand[f] !== w) { c.setAttribute('aria-pressed', 'false'); }
      });
    } catch (e) {}

    if (zustand.q || zustand.art || zustand.dauer) { anwenden(); }
  }

  if (D.readyState === 'loading') { D.addEventListener('DOMContentLoaded', start); }
  else { start(); }
})();
