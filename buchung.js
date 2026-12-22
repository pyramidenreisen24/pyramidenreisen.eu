/* Buchungsanfrage: rechnet den Endpreis aus den Preisen der Seite und
   schickt die Anfrage per WhatsApp. Es wird nichts berechnet und nichts
   gebucht: die Anfrage ist eine Anfrage, die Bestaetigung kommt von uns. */
(function () {
  'use strict';
  function euro(n) {
    return n.toLocaleString('de-DE', { minimumFractionDigits: (n % 1 ? 2 : 0), maximumFractionDigits: 2 }) + ' €';
  }
  function init(form) {
    var preis = parseFloat(form.getAttribute('data-preis') || '');
    var einheit = form.getAttribute('data-einheit') || 'person';
    var kindPreis = parseFloat(form.getAttribute('data-kind') || '');
    var out = form.querySelector('.preis-live');
    var gruppe = form.querySelector('[name="gruppe"]');
    function kalk() {
      if (!out) return;
      var e = parseInt(form.erwachsene.value || '0', 10) || 0;
      var k = parseInt(form.kinder.value || '0', 10) || 0;
      var g = (gruppe && gruppe.checked) || (e + k) >= 6;
      if (!isFinite(preis)) { out.textContent = 'Preis auf Anfrage.'; return; }
      if (g) { out.textContent = 'Gruppe ab 6 Personen: Preis auf Anfrage, wir nennen ihn mit der Bestätigung.'; return; }
      if (einheit === 'boot') {
        out.textContent = 'Preis: ab ' + euro(preis) + ' pro Boot, unabhängig von der Personenzahl.';
        return;
      }
      var summe = e * preis;
      var kinderText = '';
      if (k > 0) {
        if (isFinite(kindPreis)) { summe += k * kindPreis; kinderText = ', Kinder ' + euro(kindPreis) + ' pro Kind'; }
        else { kinderText = ', Kinder auf Anfrage'; }
      }
      out.textContent = 'Voraussichtlicher Preis: ' + euro(summe) + ' für ' + e + (e === 1 ? ' Erwachsenen' : ' Erwachsene')
        + (k > 0 ? ' und ' + k + (k === 1 ? ' Kind' : ' Kinder') : '') + kinderText
        + '. Gezahlt wird vor Ort, jetzt wird nichts berechnet.';
    }
    ['erwachsene', 'kinder'].forEach(function (n) { if (form[n]) form[n].addEventListener('input', kalk); });
    if (gruppe) gruppe.addEventListener('change', kalk);
    kalk();
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var t = (form.getAttribute('data-tour') || document.title.split('|')[0]).trim();
      var d = form.datum.value, e = form.erwachsene.value, k = form.kinder.value, ho = form.hotel.value;
      var p = d.split('-');
      var df = p.length === 3 ? p[2] + '.' + p[1] + '.' + p[0] : d;
      var m = 'Hallo Pyramiden Reisen, ich interessiere mich für: ' + t + '\nDatum: ' + df +
        '\nErwachsene: ' + e + '\nKinder: ' + k + '\nHotel: ' + ho;
      if (gruppe && gruppe.checked) m += '\nGruppe ab 6 Personen: ja';
      if (out && out.textContent) m += '\n' + out.textContent.replace(/\. /g, '.\n');
      m += '\nBitte bestätigen Sie mir Abholzeit und Preis.';
      window.open('https://wa.me/201026134719?text=' + encodeURIComponent(m), '_blank');
      return false;
    });
  }
  document.querySelectorAll('form.tr-form[data-preis]').forEach(init);
})();
