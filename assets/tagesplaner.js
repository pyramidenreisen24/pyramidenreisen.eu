/* Tagesplaner (Pyramiden Reisen EU): der Gast waehlt Startzeit und Touren,
   die Seite stellt daraus einen Tagesablauf zusammen. Alles bleibt im Browser:
   gerechnet wird mit der Dauer von den Tour-Seiten, gesendet wird erst, wenn
   der Gast auf WhatsApp oder E-Mail klickt. Keine Preise, keine Buchung. */
(function () {
  'use strict';

  var PHONE = '201026134719';
  var MAIL = 'pyramidenreisende@gmail.com';
  var GAP = 45; /* Minuten Pause und Transfer zwischen zwei Touren */

  function $(id) { return document.getElementById(id); }

  function toMin(hhmm) {
    var p = (hhmm || '08:00').split(':');
    return (parseInt(p[0], 10) || 0) * 60 + (parseInt(p[1], 10) || 0);
  }

  function fmt(min) {
    var next = min >= 1440;
    min = ((min % 1440) + 1440) % 1440;
    var h = Math.floor(min / 60), m = min % 60;
    return (next ? 'nächster Tag ' : '') + (h < 10 ? '0' : '') + h + ':' + (m < 10 ? '0' : '') + m;
  }

  function dur(min) {
    var h = Math.floor(min / 60), m = min % 60;
    if (h && m) { return h + ' Std ' + m + ' Min'; }
    if (h) { return h + ' Std'; }
    return m + ' Min';
  }

  function init() {
    var form = $('tp-form');
    if (!form) { return; }
    var boxes = form.querySelectorAll('input[type=checkbox][data-tour]');
    var plan = $('tp-plan'), preview = $('tp-preview'), counter = $('tp-count');
    var wa = $('tp-wa'), mail = $('tp-mail'), start = $('tp-start');
    var strings = {};
    var node = $('tp-strings');
    if (node) { try { strings = JSON.parse(node.textContent); } catch (e) {} }

    function field(id) {
      var el = $(id);
      return el ? String(el.value || '').replace(/\s+/g, ' ').trim() : '';
    }

    function picked() {
      var out = [];
      for (var i = 0; i < boxes.length; i++) {
        if (boxes[i].checked) {
          out.push({
            name: boxes[i].getAttribute('data-title') || boxes[i].value,
            min: parseInt(boxes[i].getAttribute('data-min'), 10) || 0,
            url: boxes[i].getAttribute('data-url') || ''
          });
        }
      }
      return out;
    }

    function build() {
      var sel = picked();
      var t0 = toMin(start ? start.value : '08:00');
      var cursor = t0, rows = [], whole = 0, total = 0;

      for (var i = 0; i < sel.length; i++) {
        var s = sel[i];
        if (s.min >= 600) { whole++; }
        rows.push({ type: 'tour', from: cursor, to: cursor + s.min, name: s.name, min: s.min });
        cursor += s.min;
        total += s.min;
        if (i < sel.length - 1) {
          rows.push({ type: 'gap', from: cursor, to: cursor + GAP });
          cursor += GAP;
        }
      }

      /* Anzeige */
      if (plan) {
        if (!sel.length) {
          plan.innerHTML = '<p class="tp-empty">' + (strings.none || 'Noch keine Tour gewählt.') + '</p>';
        } else {
          var h = ['<ol>'];
          for (var r = 0; r < rows.length; r++) {
            var x = rows[r];
            if (x.type === 'gap') {
              h.push('<li class="tp-gap"><span class="tp-time">' + fmt(x.from) + '–' + fmt(x.to) + '</span><span>' +
                (strings.pause || 'Pause und Transfer') + '</span></li>');
            } else {
              h.push('<li><span class="tp-time">' + fmt(x.from) + '–' + fmt(x.to) + '</span><span><b>' + esc(x.name) +
                '</b><br><span style="font-size:13.5px;color:#4D6875">' + dur(x.min) + '</span></span></li>');
            }
          }
          h.push('</ol>');
          h.push('<p class="tp-sum">' + (strings.start || 'Start') + ' ' + fmt(t0) + ' · ' + (strings.end || 'Ende') +
            ' gegen ' + fmt(cursor) + ' · ' + (strings.total || 'Gesamt') + ' ' + dur(total) + ' reine Tourzeit</p>');
          if (whole > 1) { h.push('<p class="tp-warn">' + (strings.whole || '') + '</p>'); }
          if (cursor > 22 * 60) { h.push('<p class="tp-warn">' + (strings.over || '') + '</p>'); }
          plan.innerHTML = h.join('');
        }
      }
      if (counter) { counter.textContent = String(sel.length); }

      /* Nachricht */
      var lines = [strings.intro || 'Hallo, ich möchte diesen Tag so planen:'];
      for (var j = 0; j < rows.length; j++) {
        var y = rows[j];
        if (y.type === 'tour') { lines.push('- ' + fmt(y.from) + ' ' + y.name + ' (' + dur(y.min) + ')'); }
      }
      if (sel.length) {
        lines.push('');
        lines.push((strings.start || 'Start') + ': ' + fmt(t0) + ', ' + (strings.end || 'Ende') + ' gegen ' + fmt(cursor));
      }
      var date = field('tp-date'), people = field('tp-people'), hotel = field('tp-hotel'), note = field('tp-note');
      if (date) { lines.push((strings.date || 'Datum') + ': ' + date); }
      if (people) { lines.push((strings.people || 'Personen') + ': ' + people); }
      if (hotel) { lines.push((strings.hotel || 'Hotel') + ': ' + hotel); }
      if (note) { lines.push((strings.note || 'Notiz') + ': ' + note); }
      lines.push('');
      lines.push(strings.ask || 'Bitte sagt mir, ob die Zeiten so passen und was der Tag kostet.');
      var msg = lines.join('\n');
      if (preview) { preview.textContent = msg; }
      if (wa) { wa.href = 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(msg); }
      if (mail) {
        mail.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(strings.subject || 'Tagesplan Hurghada') +
          '&body=' + encodeURIComponent(msg);
      }
    }

    function esc(s) {
      return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    form.addEventListener('change', build);
    form.addEventListener('input', build);
    build();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else { init(); }
})();
