/* Merkliste / trip planner for the Luxor attraction pages of Pyramiden Reisen EU.
   Everything stays in the browser: the selection is stored in localStorage
   and only leaves the device when the visitor sends the WhatsApp or e-mail
   request themselves. No prices are calculated or promised here. */
(function () {
  'use strict';

  var KEY = 'tr_sights_v1';
  var PHONE = '201026134719';
  var MAIL = 'pyramidenreisende@gmail.com';

  function read() {
    try {
      var raw = window.localStorage.getItem(KEY);
      var arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr : [];
    } catch (e) { return []; }
  }

  function write(arr) {
    try { window.localStorage.setItem(KEY, JSON.stringify(arr)); } catch (e) {}
  }

  function has(key) { return read().indexOf(key) !== -1; }

  function toggle(key) {
    var arr = read();
    var i = arr.indexOf(key);
    if (i === -1) { arr.push(key); } else { arr.splice(i, 1); }
    write(arr);
    return i === -1;
  }

  /* ---- single sight page: the "add to my list" button ---- */
  function initButtons() {
    var btns = document.querySelectorAll('.merken[data-sight]');
    for (var i = 0; i < btns.length; i++) {
      (function (btn) {
        var key = btn.getAttribute('data-sight');
        var on = btn.getAttribute('data-on') || 'On my list';
        var off = btn.getAttribute('data-off') || 'Add to my list';
        function paint() {
          var active = has(key);
          btn.textContent = active ? on : off;
          btn.className = 'merken' + (active ? ' on' : '');
          btn.setAttribute('aria-pressed', active ? 'true' : 'false');
        }
        btn.addEventListener('click', function () { toggle(key); paint(); });
        paint();
      })(btns[i]);
    }
  }

  /* ---- planner page ---- */
  function initPlanner() {
    var form = document.getElementById('sp-form');
    if (!form) { return; }

    var boxes = form.querySelectorAll('input[type=checkbox][data-sight]');
    var counter = document.getElementById('sp-count');
    var preview = document.getElementById('sp-preview');
    var waBtn = document.getElementById('sp-wa');
    var mailBtn = document.getElementById('sp-mail');
    var strings = {};
    var node = document.getElementById('sp-strings');
    if (node) { try { strings = JSON.parse(node.textContent); } catch (e) {} }

    function label(box) {
      return box.getAttribute('data-title') || box.value;
    }

    function picked() {
      var out = [];
      for (var i = 0; i < boxes.length; i++) {
        if (boxes[i].checked) { out.push(boxes[i]); }
      }
      return out;
    }

    function field(id) {
      var el = document.getElementById(id);
      return el ? el.value.replace(/\s+/g, ' ').trim() : '';
    }

    function buildMessage() {
      var sel = picked();
      var lines = [];
      var intro = strings.intro || 'Hallo, ich interessiere mich für diese Sehenswürdigkeiten in Luxor:';
      lines.push(intro);
      for (var i = 0; i < sel.length; i++) {
        lines.push('- ' + label(sel[i]));
      }
      var date = field('sp-date');
      var people = field('sp-people');
      var hotel = field('sp-hotel');
      var note = field('sp-note');
      if (date) { lines.push(''); lines.push((strings.date || 'Datum') + ': ' + date); }
      if (people) { lines.push((strings.people || 'Personen') + ': ' + people); }
      if (hotel) { lines.push((strings.hotel || 'Hotel') + ': ' + hotel); }
      if (note) { lines.push((strings.note || 'Notiz') + ': ' + note); }
      lines.push('');
      lines.push(strings.ask || 'Bitte sagt mir, welche Tour dazu passt und was sie kostet.');
      return lines.join('\n');
    }

    function refresh() {
      var sel = picked();
      if (counter) { counter.textContent = String(sel.length); }
      var msg = buildMessage();
      if (preview) { preview.textContent = msg; }
      if (waBtn) {
        waBtn.href = 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(msg);
      }
      if (mailBtn) {
        mailBtn.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(strings.subject || 'Anfrage Sehenswürdigkeiten Luxor') + '&body=' + encodeURIComponent(msg);
      }
    }

    /* restore the stored selection */
    var stored = read();
    for (var i = 0; i < boxes.length; i++) {
      if (stored.indexOf(boxes[i].value) !== -1) { boxes[i].checked = true; }
    }

    form.addEventListener('change', function (ev) {
      var t = ev.target;
      if (t && t.type === 'checkbox' && t.getAttribute('data-sight') !== null) {
        toggle(t.value);
      }
      refresh();
    });
    form.addEventListener('input', function (ev) {
      if (ev.target && ev.target.type !== 'checkbox') { refresh(); }
    });

    refresh();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { initButtons(); initPlanner(); });
  } else {
    initButtons(); initPlanner();
  }
})();
