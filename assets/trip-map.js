/* Routenkarten auf den Tourseiten (Pyramiden Reisen EU).
   Die Karte wird erst nach einem Klick geladen: vorher geht kein Request an
   einen Kartenserver. Erst dann werden Leaflet (lokal) und die Kacheln von
   OpenStreetMap geholt. Ohne JavaScript bleibt die Stopp-Liste im HTML lesbar. */
(function () {
  'use strict';

  var CSS = '/assets/leaflet/leaflet.css';
  var JS = '/assets/leaflet/leaflet.js';
  var TILES = 'https://tile.openstreetmap.org/{z}/{x}/{y}.png';
  var ATTR = '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>-Mitwirkende';
  var state = { loaded: false, queue: [] };

  function loadLeaflet(done) {
    if (state.loaded) { done(); return; }
    state.queue.push(done);
    if (state.loading) { return; }
    state.loading = true;
    if (!document.querySelector('link[data-tr-leaflet]')) {
      var l = document.createElement('link');
      l.rel = 'stylesheet'; l.href = CSS; l.setAttribute('data-tr-leaflet', '');
      document.head.appendChild(l);
    }
    var s = document.createElement('script');
    s.src = JS; s.async = true;
    s.onload = function () {
      state.loaded = true;
      var q = state.queue; state.queue = [];
      for (var i = 0; i < q.length; i++) { try { q[i](); } catch (e) {} }
    };
    s.onerror = function () {
      var q = state.queue; state.queue = [];
      for (var i = 0; i < q.length; i++) {
        var el = q[i].el;
        if (el) { el.innerHTML = '<p class="tr-map-note" style="padding:16px">Die Karte konnte nicht geladen werden. Die Stationen stehen als Liste unter der Karte.</p>'; }
      }
    };
    document.head.appendChild(s);
  }

  function esc(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function build(box) {
    var raw = box.getAttribute('data-map');
    var data;
    try { data = JSON.parse(raw); } catch (e) { return; }
    if (!data || !data.stops || !data.stops.length) { return; }
    box.innerHTML = '';
    var canvas = document.createElement('div');
    canvas.className = 'tr-map-canvas';
    box.appendChild(canvas);

    var map = window.L.map(canvas, { scrollWheelZoom: false, zoomControl: true });
    window.L.tileLayer(TILES, { maxZoom: 18, attribution: box.getAttribute('data-attr') || ATTR }).addTo(map);

    var src = (data.line && data.line.length ? data.line : data.stops);
    var line = [];
    for (var li = 0; li < src.length; li++) {
      var q = src[li];
      var lat = Array.isArray(q) ? q[0] : q.lat;
      var lon = Array.isArray(q) ? q[1] : q.lon;
      if (typeof lat === 'number' && typeof lon === 'number') { line.push([lat, lon]); }
    }
    if (!line.length) { return; }
    window.L.polyline(line, {
      color: '#0077b6', weight: 4, opacity: 0.9, dashArray: '9 8', lineJoin: 'round'
    }).addTo(map);

    var markers = [];
    data.stops.forEach(function (s, i) {
      var last = i === data.stops.length - 1 && data.stops.length > 2;
      var icon = window.L.divIcon({
        className: '', html: '<span class="tr-pin' + (last ? ' tr-pin-end' : '') + '">' + (i + 1) + '</span>',
        iconSize: [28, 28], iconAnchor: [14, 14]
      });
      var m = window.L.marker([s.lat, s.lon], { icon: icon, title: s.name }).addTo(map);
      m.bindPopup('<b>' + (i + 1) + '. ' + esc(s.name) + '</b>' + (s.note ? '<br>' + esc(s.note) : ''));
      markers.push(m);
    });

    /* Liegen die Ziele dicht beieinander und die Abholung weit weg (Kairo, Luxor,
       Alexandria), dann auf die Ziele zoomen - sonst fallen die Nadeln zusammen. */
    function km(a, b) {
      var R = 6371, dLat = (b[0] - a[0]) * Math.PI / 180, dLon = (b[1] - a[1]) * Math.PI / 180;
      var la1 = a[0] * Math.PI / 180, la2 = b[0] * Math.PI / 180;
      var h = Math.sin(dLat / 2) * Math.sin(dLat / 2) + Math.cos(la1) * Math.cos(la2) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
      return 2 * R * Math.asin(Math.sqrt(h));
    }
    var pts = data.stops.map(function (s) { return [s.lat, s.lon]; });
    var fit = pts;
    if (pts.length > 2) {
      var dest = pts.slice(1), spread = 0, far = 0, i, j;
      for (i = 0; i < dest.length; i++) {
        for (j = i + 1; j < dest.length; j++) { spread = Math.max(spread, km(dest[i], dest[j])); }
        far = Math.max(far, km(pts[0], dest[i]));
      }
      if (spread > 0 && spread < 30 && far > 80) { fit = dest; }
    }
    try {
      map.fitBounds(window.L.latLngBounds(fit), { padding: [34, 34], maxZoom: 13 });
    } catch (e) { map.setView(line[0], 10); }

    var items = box.parentNode.querySelectorAll('.tr-map-stops li');
    for (var i = 0; i < items.length && i < markers.length; i++) {
      (function (item, marker) {
        item.classList.add('is-link');
        item.setAttribute('tabindex', '0');
        function go() {
          map.setView(marker.getLatLng(), Math.max(map.getZoom(), 11), { animate: true });
          marker.openPopup();
          box.scrollIntoView({ block: 'center', behavior: 'smooth' });
        }
        item.addEventListener('click', go);
        item.addEventListener('keydown', function (ev) {
          if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); go(); }
        });
      })(items[i], markers[i]);
    }
  }

  function init() {
    var boxes = document.querySelectorAll('.tr-map[data-map]');
    for (var i = 0; i < boxes.length; i++) {
      (function (box) {
        var btn = box.querySelector('.tr-map-load');
        if (!btn) { return; }
        btn.addEventListener('click', function () {
          btn.disabled = true;
          btn.textContent = 'Karte wird geladen …';
          var f = function () { build(box); };
          f.el = box;
          loadLeaflet(f);
        });
      })(boxes[i]);
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else { init(); }
})();
