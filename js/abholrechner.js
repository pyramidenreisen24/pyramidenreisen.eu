/* Abhol- und Preisrechner. Statisch, ohne Rahmenwerk.
   Daten: /data/abholrechner.json (aus den Seiten des Projekts gebaut).
   Zeiten und Preise werden nie erfunden: was auf den Seiten steht, wird gezeigt,
   was nicht dort steht, wird als "mit der Bestaetigung" ausgewiesen. */
(function () {
  'use strict';

  var L = {
    de: {
      h: 'Preis und Abholzeit für Ihr Hotel',
      lead: 'Hotel auswählen, dann sehen Sie den Preis für Ihre Gruppe und wie die Abholung läuft. Ohne Anfrage.',
      place: 'Ihr Hotel oder Urlaubsort',
      placePh: 'Hotelname eingeben, z. B. Sunrise Royal Makadi',
      tour: 'Tour',
      adults: 'Erwachsene',
      kid05: 'Kinder 0–5 Jahre (frei)',
      kid611: 'Kinder 6–11 Jahre (halber Preis)',
      total: 'Preis',
      perPerson: 'pro Person',
      perUnit: { boot: 'pro Boot', fahrzeug: 'pro Fahrzeug', gruppe: 'pro Gruppe' },
      adultsLine: function (n, p, sum) { return n + ' × ' + p + ' € = ' + sum + ' €'; },
      kidLine: function (n, p, sum) { return n + ' Kind' + (n > 1 ? 'er' : '') + ' 6–11 × ' + p + ' € = ' + sum + ' €'; },
      kidFree: function (n) { return n + ' Kind' + (n > 1 ? 'er' : '') + ' 0–5 Jahre frei'; },
      kidAsk: 'Kinderpreis auf Anfrage',
      pickup: 'Abholung',
      pickupTime: 'Abholzeit',
      prevday: '(am Vorabend)',
      pickupIncluded: 'am Hoteltor, im Preis enthalten',
      drive: 'Fahrt zum Boot',
      driveMin: function (m) { return 'etwa ' + m + ' Minuten'; },
      driveKm: function (k) { return 'rund ' + k + ' km'; },
      window: function (a, b) { return a + ' bis ' + b + ' Uhr'; },
      srcNote: 'So steht es auf der Seite: ',
      exactNote: 'Die genaue Abholzeit bestätigen wir mit der Buchung.',
      confirm: 'Die Abholzeit bekommen Sie am Vortag per WhatsApp bestätigt.',
      confirmShort: 'mit der Bestätigung',
      wish: 'nach Wunsch',
      wishNote: 'Die Abholung stimmen wir mit der Buchung ab, morgens oder nachmittags wie es Ihnen passt.',
      wishNoteLong: 'Die Abholung stimmen wir mit der Buchung ab.',
      notServed: function (p) { return 'Von ' + p + ' holen wir diese Tour nicht ab.'; },
      notServedHelp: 'Schreiben Sie uns trotzdem: wir prüfen, ob es geht.',
      cta: 'Formular mit diesen Angaben öffnen',
      ctaTour: 'Zur Tour mit diesen Angaben',
      pay: 'Zahlung erst vor Ort, keine Anzahlung.',
      note: 'Preise wie auf der Seite, bestätigt mit der Buchung. Die Abholzeit hängt von der Route ab.',
      wa: 'Per WhatsApp fragen',
      months: ['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'],
      choose: 'Bitte Hotel oder Ort wählen.',
      err: ''
    }
  };

  var lang = 'de';
  var T = L[lang];
  var DATA = null;
  var state = { tourKey: null, place: null, adults: 2, k05: 0, k611: 0, dedicated: false };

  /* ---------- kleine Helfer ---------- */
  function el(tag, cls, txt) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (txt != null) n.textContent = txt;
    return n;
  }
  function euro(v) {
    if (v == null || isNaN(v)) return '';
    var s = (Math.round(v * 100) / 100).toFixed(2).replace('.', ',');
    return s.replace(/,00$/, '');
  }
  function toMin(hhmm) { var p = hhmm.split(':'); return parseInt(p[0], 10) * 60 + parseInt(p[1], 10); }
  function toHM(m) { m = ((m % 1440) + 1440) % 1440; var h = Math.floor(m / 60), mi = m % 60; return (h < 10 ? '0' : '') + h + ':' + (mi < 10 ? '0' : '') + mi; }
  function round5(m, dir) { var q = m / 5; return (dir === 'down' ? Math.floor(q) : Math.ceil(q)) * 5; }
  function norm(s) { return (s || '').toLowerCase().replace(/ä/g, 'a').replace(/ö/g, 'o').replace(/ü/g, 'u').replace(/ß/g, 'ss').replace(/[^a-z0-9]+/g, ' ').trim(); }

  /* ---------- Daten ---------- */
  function tourKeyFromPath() {
    var p = location.pathname.replace(/^\/+/, '');
    if (!p || p === 'index.html') p = 'index.html';
    return p;
  }
  function currentTour() {
    if (!DATA) return null;
    if (state.tourKey && DATA.tours[state.tourKey]) return DATA.tours[state.tourKey];
    return null;
  }
  function placeById(id) {
    if (!DATA) return null;
    var parts = id.split(':');
    if (parts[0] === 'a') {
      var nm = DATA.areas[parts[1]];
      return nm ? { type: 'area', id: id, area: parts[1], name: nm, min: null, km: null } : null;
    }
    var h = DATA.hotels[parseInt(parts[1], 10)];
    return h ? { type: 'hotel', id: id, area: h.a, name: h.n, min: h.m, km: h.km, url: h.u } : null;
  }
  function placeLabel(p) {
    if (!p) return '';
    return p.type === 'hotel' ? p.name + ' (' + DATA.areas[p.area] + ')' : p.name;
  }

  /* ---------- Ergebnis ---------- */
  function compute() {
    var tour = currentTour(), place = state.place;
    var r = { lines: [], warn: null, cta: null };
    if (!tour) return r;
    if (!place) { r.hint = T.choose; return r; }

    var served = tour.a && tour.a[place.area];
    if (!served) {
      r.warn = T.notServed(DATA.areas[place.area]) + ' ' + T.notServedHelp;
      return r;
    }

    /* Preis */
    var p = tour.p;
    var parts = [], sum = 0;
    if (tour.u === 'person') {
      sum = state.adults * p;
      parts.push(state.adults + ' × ' + euro(p) + ' €');
      if (state.k611 > 0 && tour.kid) {
        var half = tour.kid.halfPrice != null ? tour.kid.halfPrice : p / 2;
        sum += state.k611 * half;
        parts.push(state.k611 + ' Kind' + (state.k611 > 1 ? 'er' : '') + ' 6–11 × ' + euro(half) + ' €');
      } else if (state.k611 > 0) {
        parts.push(T.kidAsk);
      }
      if (state.k05 > 0) parts.push(T.kidFree(state.k05));
      r.lines.push({ k: T.total, v: euro(sum) + ' €', sub: parts.join(' + ') });
    } else {
      r.lines.push({ k: T.total, v: euro(p) + ' €', sub: T.perUnit[tour.u] || '' });
    }

    /* Abholung */
    var w = tour.w;
    var areaName = DATA.areas[place.area];
    var pickupLine = null;
    if (w && w.kind === 'sunset') {
      var mth = new Date().getMonth() + 1;
      var ss = DATA.sunset[String(mth)];
      if (ss) {
        var b = toMin(ss) - 120;
        pickupLine = {
          v: T.window(toHM(round5(b - 15, 'down')), toHM(round5(b + 15, 'up'))),
          note: 'Sonnenuntergang im ' + T.months[mth - 1] + ' gegen ' + ss + ' Uhr, Start zwei Stunden davor. So beschreibt es die Tour-Seite. Die Abholzeit hängt von der Route ab, die genaue Zeit steht in der Bestätigung.',
          exact: null
        };
      }
    } else if (w && w.area === place.area) {
      if (w.kind === 'band') pickupLine = { v: T.window(w.from, w.to), note: T.srcNote + '„' + w.src + '“' };
      else if (w.kind === 'pickup') {
        var base = toMin(w.at), pm = w.pm || 15;
        pickupLine = { v: T.window(toHM(base - pm), toHM(base + pm)) + (w.prevday ? ' ' + T.prevday : ''), note: T.srcNote + '„' + w.src + '“' };
      }
      if (pickupLine) pickupLine.exact = T.exactNote;
    }
    if (!pickupLine) {
      var drive = place.type === 'hotel' && place.min ? T.driveMin(place.min)
                : (served.m != null ? T.driveMin(served.m) : (served.km != null ? T.driveKm(served.km) : null));
      var wish = tour.pk === 'wunsch';
      pickupLine = { v: wish ? T.wish : T.confirmShort, note: wish ? (tour.long ? T.wishNoteLong : T.wishNote) : T.confirm };
      if (drive) pickupLine.drive = T.drive + ': ' + drive;
      if (w && w.area && w.area !== place.area && DATA.areas[w.area]) {
        pickupLine.note = 'Auf der Seite steht: „' + w.src + '“ Das gilt für ' + DATA.areas[w.area] + '. Von ' + areaName + ' aus kommt die Fahrzeit dazu. Die genaue Abholzeit bestätigen wir mit der Buchung.';
      }
    }
    r.pickup = pickupLine;
    r.cta = true;
    return r;
  }

  /* ---------- Formular vorfuellen ---------- */
  function fillForm(tour, place) {
    var form = document.querySelector('form.tr-form');
    if (!form) return false;
    var areaName = DATA.areas[place.area];
    if (form.abholort) {
      var opt = Array.prototype.slice.call(form.abholort.options).filter(function (o) { return o.value === areaName; })[0];
      if (opt) { form.abholort.value = areaName; fire(form.abholort); }
    }
    if (form.hotel && place.type === 'hotel') { form.hotel.value = place.name; fire(form.hotel); }
    if (form.erwachsene) { form.erwachsene.value = state.adults; fire(form.erwachsene); }
    if (form.kinder) { form.kinder.value = state.k05 + state.k611; fire(form.kinder); }
    return true;
  }
  function fire(n) {
    try { n.dispatchEvent(new Event('input', { bubbles: true })); n.dispatchEvent(new Event('change', { bubbles: true })); } catch (e) {}
  }
  function tourUrlWithParams(tourKey) {
    var q = [];
    if (state.place) {
      q.push('abholort=' + encodeURIComponent(DATA.areas[state.place.area]));
      if (state.place.type === 'hotel') q.push('hotel=' + encodeURIComponent(state.place.name));
    }
    q.push('erw=' + state.adults, 'k05=' + state.k05, 'k611=' + state.k611);
    return '/' + tourKey + '?' + q.join('&') + '#buchung';
  }

  /* ---------- Aufbau ---------- */
  function buildCombobox(onPick) {
    var wrap = el('div', 'abr-combo');
    var input = el('input', 'abr-input');
    input.type = 'text';
    input.autocomplete = 'off';
    input.setAttribute('role', 'combobox');
    input.setAttribute('aria-expanded', 'false');
    input.setAttribute('aria-autocomplete', 'list');
    input.id = 'abr-place-' + Math.random().toString(36).slice(2, 7);
    input.placeholder = T.placePh;
    var list = el('ul', 'abr-list');
    list.setAttribute('role', 'listbox');
    list.hidden = true;
    var items = [], active = -1;

    var hotels = (DATA.hotels || []).map(function (h, i) { return { id: 'h:' + i, name: h.n, area: h.a }; });
    var areas = Object.keys(DATA.areas).map(function (k) { return { id: 'a:' + k, name: DATA.areas[k], area: k }; });

    function candidates(q) {
      var nq = norm(q);
      var pool = hotels.concat(areas);
      if (!nq) return pool.slice(0, 8);
      var starts = [], has = [];
      pool.forEach(function (c) {
        var n = norm(c.name);
        if (n.indexOf(nq) === 0) starts.push(c);
        else if (n.indexOf(nq) > -1) has.push(c);
      });
      return starts.concat(has).slice(0, 8);
    }
    function render(q) {
      items = candidates(q);
      active = -1;
      list.innerHTML = '';
      if (!items.length) { list.hidden = true; input.setAttribute('aria-expanded', 'false'); return; }
      items.forEach(function (c, i) {
        var li = el('li', 'abr-item');
        li.setAttribute('role', 'option');
        li.id = input.id + '-' + i;
        var b = el('b', null, c.name);
        li.appendChild(b);
        if (c.id.charAt(0) === 'h') li.appendChild(el('span', 'abr-item-sub', DATA.areas[c.area] || ''));
        else li.appendChild(el('span', 'abr-item-sub', 'Urlaubsort'));
        li.addEventListener('mousedown', function (ev) { ev.preventDefault(); pick(c); });
        list.appendChild(li);
      });
      list.hidden = false;
      input.setAttribute('aria-expanded', 'true');
    }
    function pick(c) {
      state.place = placeById(c.id);
      input.value = placeLabel(state.place);
      list.hidden = true;
      input.setAttribute('aria-expanded', 'false');
      onPick();
    }
    input.addEventListener('input', function () { state.place = null; render(input.value); onPick(); });
    input.addEventListener('focus', function () { render(input.value); });
    input.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowDown' || ev.key === 'ArrowUp') {
        ev.preventDefault();
        if (list.hidden) { render(input.value); return; }
        active = ev.key === 'ArrowDown' ? Math.min(active + 1, items.length - 1) : Math.max(active - 1, 0);
        Array.prototype.forEach.call(list.children, function (li, i) {
          li.className = 'abr-item' + (i === active ? ' is-active' : '');
          if (i === active) input.setAttribute('aria-activedescendant', li.id);
        });
      } else if (ev.key === 'Enter') {
        if (!list.hidden && active > -1 && items[active]) { ev.preventDefault(); pick(items[active]); }
      } else if (ev.key === 'Escape') { list.hidden = true; input.setAttribute('aria-expanded', 'false'); }
    });
    input.addEventListener('blur', function () { setTimeout(function () { list.hidden = true; input.setAttribute('aria-expanded', 'false'); }, 120); });
    wrap.appendChild(input);
    wrap.appendChild(list);
    wrap.input = input;
    return wrap;
  }

  function build(root, dedicated) {
    root.innerHTML = '';
    var box = el('div', 'abr-box');
    box.appendChild(el('h3', 'abr-h', T.h));
    box.appendChild(el('p', 'abr-lead', T.lead));

    var tourSel = null;
    if (dedicated) {
      var tw = el('div', 'abr-field');
      var tl = el('label', 'abr-lbl', T.tour);
      tourSel = el('select', 'abr-select');
      var first = ['white-island-hurghada.html', 'quad-ausflug-makadi-bay-vormittag-wueste.html',
                   'quad-makadi-sonnenuntergang.html', 'quad-makadi-nachmittag.html',
                   'pferde-reiten-hurghada.html', 'luxor-ausflug-tal-der-koenige-karnak.html'];
      var g1 = el('optgroup'); g1.label = 'Häufig gefragt';
      var g2 = el('optgroup'); g2.label = 'Alle Touren';
      first.forEach(function (k) {
        if (!DATA.tours[k]) return;
        var o = el('option', null, DATA.tours[k].s || DATA.tours[k].t);
        o.value = k; g1.appendChild(o);
      });
      Object.keys(DATA.tours).filter(function (k) { return first.indexOf(k) === -1; })
        .sort(function (a, b) { return (DATA.tours[a].s || DATA.tours[a].t).localeCompare(DATA.tours[b].s || DATA.tours[b].t, 'de'); })
        .forEach(function (k) {
          var o = el('option', null, DATA.tours[k].s || DATA.tours[k].t);
          o.value = k; g2.appendChild(o);
        });
      tourSel.appendChild(g1); tourSel.appendChild(g2);
      tl.setAttribute('for', 'abr-tour');
      tourSel.id = 'abr-tour';
      tw.appendChild(tl); tw.appendChild(tourSel);
      box.appendChild(tw);
      tourSel.addEventListener('change', function () { state.tourKey = tourSel.value; draw(); });
    }

    var fw = el('div', 'abr-field');
    var fl = el('label', 'abr-lbl', T.place);
    var combo = buildCombobox(draw);
    fl.setAttribute('for', combo.input.id);
    fw.appendChild(fl); fw.appendChild(combo);
    box.appendChild(fw);

    var pers = el('div', 'abr-pers');
    pers.appendChild(numField(T.adults, 'adults', 2, 20, function (v) { state.adults = v; }));
    pers.appendChild(numField(T.kid05, 'k05', 0, 10, function (v) { state.k05 = v; }));
    pers.appendChild(numField(T.kid611, 'k611', 0, 10, function (v) { state.k611 = v; }));
    box.appendChild(pers);

    var out = el('div', 'abr-out');
    out.setAttribute('aria-live', 'polite');
    box.appendChild(out);

    var cta = el('a', 'abr-cta');
    cta.href = '#';
    box.appendChild(cta);
    box.appendChild(el('p', 'abr-note', T.note));
    root.appendChild(box);

    function numField(label, key, min, max, cb) {
      var f = el('label', 'abr-num');
      f.appendChild(el('span', null, label));
      var inp = el('input');
      inp.type = 'number'; inp.min = String(min); inp.max = String(max); inp.value = String(state[key]);
      inp.inputMode = 'numeric';
      inp.addEventListener('input', function () {
        var v = parseInt(inp.value, 10); if (isNaN(v)) v = min; v = Math.max(min, Math.min(max, v)); cb(v); draw();
      });
      f.appendChild(inp);
      return f;
    }

    function draw() {
      var tour = currentTour();
      var r = compute();
      out.innerHTML = '';
      var persWrap = pers;
      if (tour && tour.u !== 'person') persWrap.style.display = 'none'; else persWrap.style.display = '';
      if (r.hint) { out.appendChild(el('p', 'abr-hint', r.hint)); }
      if (r.warn) { out.appendChild(el('p', 'abr-warn', r.warn)); }
      (r.lines || []).forEach(function (ln) {
        var row = el('div', 'abr-row' + (ln.k === T.total ? ' is-total' : ''));
        if (ln.k) row.appendChild(el('span', 'abr-k', ln.k));
        row.appendChild(el('span', 'abr-v', ln.v));
        if (ln.sub) row.appendChild(el('span', 'abr-sub', ln.sub));
        out.appendChild(row);
      });
      if (r.pickup) {
        var p = el('div', 'abr-pick');
        p.appendChild(el('p', 'abr-pick-h', T.pickup + ' ' + T.pickupIncluded));
        if (r.pickup.drive) p.appendChild(el('p', 'abr-fact', r.pickup.drive));
        var pl = el('p', 'abr-fact');
        pl.appendChild(el('b', null, T.pickupTime + ': '));
        pl.appendChild(document.createTextNode(r.pickup.v));
        p.appendChild(pl);
        if (r.pickup.note) p.appendChild(el('p', 'abr-src', r.pickup.note));
        if (r.pickup.exact) p.appendChild(el('p', 'abr-sub', r.pickup.exact));
        out.appendChild(p);
        out.appendChild(el('p', 'abr-pay', T.pay));
      }
      if (r.cta && tour) {
        cta.style.display = '';
        cta.textContent = dedicated ? T.ctaTour : T.cta;
        cta.href = dedicated ? tourUrlWithParams(state.tourKey) : '#buchung';
        cta.onclick = function (ev) {
          if (dedicated) return true;
          ev.preventDefault();
          if (state.place) fillForm(tour, state.place);
          var target = document.getElementById('buchung') || document.querySelector('form.tr-form');
          if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
          return false;
        };
      } else {
        cta.style.display = 'none';
      }
    }
    draw();
    return { redraw: draw };
  }

  function injectStyles() {
    if (document.getElementById('abr-style')) return;
    var css = ''
      + '.abr-root,.abr-box{box-sizing:border-box}'
      + '.abr-box{max-width:760px;background:#fff;border:1px solid #cfe0ee;border-radius:14px;padding:16px;margin:0 0 16px}'
      + '.abr-box .abr-h{margin:0 0 4px;font-size:1.05rem;line-height:1.3;color:#0b3a5a}'
      + '.abr-box .abr-lead{margin:0 0 12px;font-size:14px;line-height:1.5;color:#33566f}'
      + '.abr-box .abr-field{margin:0 0 12px}'
      + '.abr-box .abr-lbl{display:block;font-size:13px;color:#33566f;margin:0 0 4px}'
      + '.abr-box .abr-input,.abr-box .abr-select{display:block;width:100%;box-sizing:border-box;padding:12px;border:1px solid #cddced;border-radius:10px;font:inherit;font-size:16px;background:#fff;color:#12324f}'
      + '.abr-box .abr-combo{position:relative}'
      + '.abr-box .abr-list{position:absolute;z-index:30;left:0;right:0;top:calc(100% + 4px);margin:0;padding:4px;list-style:none;background:#fff;border:1px solid #cddced;border-radius:10px;box-shadow:0 8px 24px rgba(11,58,90,.14);max-height:280px;overflow:auto}'
      + '.abr-box .abr-item{padding:10px;border-radius:8px;font-size:15px;line-height:1.3;cursor:pointer;display:flex;justify-content:space-between;gap:8px;align-items:baseline;margin:0}'
      + '.abr-box .abr-item b{font-weight:600;color:#12324f}'
      + '.abr-box .abr-item-sub{font-size:12.5px;color:#5a7288;white-space:nowrap}'
      + '.abr-box .abr-item.is-active,.abr-box .abr-item:hover{background:#eaf4fb}'
      + '.abr-box .abr-pers{display:block;margin:0 0 12px}'
      + '.abr-box .abr-num{display:flex;flex-direction:row;align-items:center;justify-content:space-between;gap:10px;font-size:14px;color:#33566f;border:1px solid #e2edf4;border-radius:10px;padding:8px 10px;background:#f7fbfe;margin:0 0 6px}'
      + '.abr-box .abr-num span{flex:1 1 auto;line-height:1.35}'
      + '.abr-box .abr-num input{flex:0 0 auto;width:70px;box-sizing:border-box;padding:8px;border:1px solid #cddced;border-radius:8px;font:inherit;font-size:16px;text-align:center;background:#fff;margin:0}'
      + '.abr-box .abr-out{display:block;margin:4px 0 12px}'
      + '.abr-box .abr-row,.abr-box .abr-pick{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:10px 12px;border-radius:10px;background:#f2f8fc;border:1px solid #e2edf4;margin:0 0 8px}'
      + '.abr-box .abr-row.is-total{background:#eef7f1;border-color:#cfe6d8}'
      + '.abr-box .abr-k{font-size:13px;color:#5a7288;grid-column:1;grid-row:1}'
      + '.abr-box .abr-v{font-size:17px;font-weight:700;color:#0b3a5a;grid-column:2;grid-row:1;text-align:right;white-space:nowrap}'
      + '.abr-box .abr-sub{font-size:12.5px;color:#5a7288;grid-column:1/-1;line-height:1.45}'
      + '.abr-box .abr-src{font-size:12px;color:#6b8598;grid-column:1/-1;line-height:1.45;font-style:italic}'
      + '.abr-box .abr-pick{display:block}'
      + '.abr-box .abr-pick-h{margin:0 0 4px;font-size:14px;font-weight:700;color:#0b3a5a;line-height:1.35}'
      + '.abr-box .abr-fact{margin:0 0 2px;font-size:13.5px;color:#33566f;line-height:1.45}'
      + '.abr-box .abr-fact b{color:#0b3a5a}'
      + '.abr-box .abr-pay{margin:0;font-size:12.5px;color:#5a7288}'
      + '.abr-box .abr-cta{display:block;text-align:center;margin:4px 0 10px;padding:14px 18px;border-radius:11px;background:#0f7a3d;color:#fff;font-weight:700;font-size:16px;text-decoration:none;line-height:1.25}'
      + '.abr-box .abr-cta:hover{background:#1ebe5a}'
      + '.abr-box .abr-hint{margin:0;font-size:14px;color:#5a7288}'
      + '.abr-box .abr-warn{margin:0 0 8px;padding:10px 12px;border-radius:10px;background:#fdf1f3;border:1px solid #f3ccd4;color:#8c2338;font-size:14px;line-height:1.45}'
      + '.abr-box .abr-note{margin:0;font-size:12px;line-height:1.45;color:#6b8598}';
    var st = el('style');
    st.id = 'abr-style';
    st.textContent = css;
    document.head.appendChild(st);
  }

  function readParams() {
    try {
      var q = new URLSearchParams(location.search);
      if (q.get('erw')) state.adults = Math.max(1, Math.min(20, parseInt(q.get('erw'), 10) || 2));
      if (q.get('k05')) state.k05 = Math.max(0, Math.min(10, parseInt(q.get('k05'), 10) || 0));
      if (q.get('k611')) state.k611 = Math.max(0, Math.min(10, parseInt(q.get('k611'), 10) || 0));
      var a = q.get('abholort'), h = q.get('hotel');
      if (h && DATA) {
        for (var i = 0; i < DATA.hotels.length; i++) {
          if (DATA.hotels[i].n.toLowerCase() === h.toLowerCase()) { state.place = placeById('h:' + i); break; }
        }
      }
      if (!state.place && a && DATA) {
        var ids = Object.keys(DATA.areas);
        for (var j = 0; j < ids.length; j++) {
          if (DATA.areas[ids[j]].toLowerCase() === a.toLowerCase()) { state.place = placeById('a:' + ids[j]); break; }
        }
      }
    } catch (e) {}
  }

  function start() {
    var root = document.querySelector('[data-abholrechner]');
    var dedicated = !!root;
    var form = document.querySelector('form.tr-form');
    if (!root) {
      if (!form) return;
      root = el('div', 'abr-root');
      var card = form.closest ? form.closest('.booking-request') : null;
      if (card) card.insertBefore(root, form);
      else form.parentNode.insertBefore(root, form);
    }
    injectStyles();
    fetch('/data/abholrechner.json?v=20261230a', { credentials: 'same-origin' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        if (!d) { root.remove(); return; }
        DATA = d;
        state.dedicated = dedicated;
        state.tourKey = dedicated ? ((DATA.tours['white-island-hurghada.html'] ? 'white-island-hurghada.html' : Object.keys(DATA.tours)[0])) : tourKeyFromPath();
        readParams();
        var api = build(root, dedicated);
        var sel = root.querySelector('.abr-select');
        if (sel) sel.value = state.tourKey;
        if (state.place) {
          var inp = root.querySelector('.abr-input');
          if (inp) inp.value = placeLabel(state.place);
          api.redraw();
        }
        if (!dedicated && state.place && form) fillForm(currentTour(), state.place);
      })
      .catch(function () { if (root && root.parentNode) root.remove(); });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
