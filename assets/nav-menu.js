/* Mobilmenue: der Schalter ist ein Label fuer eine Checkbox. Ohne diese Datei
   laesst er sich nur mit Maus und Finger bedienen. Hier bekommt er die Rolle
   eines Knopfes, wird per Tabulator erreichbar und schaltet mit Leertaste und
   Eingabetaste. Das Markup bleibt unveraendert. */
(function () {
  'use strict';
  function init() {
    var input = document.getElementById('tr-navtoggle');
    var label = document.querySelector('label.tr-navburger');
    if (!input || !label) { return; }
    var ziel = document.querySelector('.tr-nav-in');
    if (ziel && !ziel.id) { ziel.id = 'tr-nav-in'; }
    label.setAttribute('role', 'button');
    label.setAttribute('tabindex', '0');
    if (ziel) { label.setAttribute('aria-controls', ziel.id); }
    function sync() { label.setAttribute('aria-expanded', input.checked ? 'true' : 'false'); }
    sync();
    input.addEventListener('change', sync);
    label.addEventListener('keydown', function (e) {
      if (e.key === ' ' || e.key === 'Spacebar' || e.key === 'Enter' || e.keyCode === 32 || e.keyCode === 13) {
        e.preventDefault();
        input.checked = !input.checked;
        sync();
      }
    });
  }
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
