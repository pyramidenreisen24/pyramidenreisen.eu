/* Buchungsanfrage: rechnet den Endpreis aus den Preisen der Seite und
   schickt die Anfrage per WhatsApp. Es wird nichts berechnet und nichts
   gebucht: die Anfrage ist eine Anfrage, die Bestaetigung kommt von uns.
   Sprache kommt aus <html lang>, WhatsApp-Nummer je Sprachgruppe. */
(function () {
  'use strict';
  var T = {
    de: { wa: '201026134719', dec: ',',
      ask: 'Preis auf Anfrage.', group: 'Gruppe ab 6 Personen: Preis auf Anfrage, wir nennen ihn mit der Bestätigung.',
      boat: function (p) { return 'Preis: ab ' + p + ' pro Boot, unabhängig von der Personenzahl.'; },
      est: function (sum, e, k, kt) { return 'Voraussichtlicher Preis: ' + sum + ' für ' + e + (e === 1 ? ' Erwachsenen' : ' Erwachsene') + (k > 0 ? ' und ' + k + (k === 1 ? ' Kind' : ' Kinder') : '') + kt + '. Gezahlt wird vor Ort, jetzt wird nichts berechnet.'; },
      kid: function (p) { return ', Kinder ' + p + ' pro Kind'; }, kidAsk: ', Kinder auf Anfrage',
      hello: 'Hallo Pyramiden Reisen, ich interessiere mich für: ', date: 'Datum', adults: 'Erwachsene', children: 'Kinder', hotel: 'Hotel',
      groupYes: 'Gruppe ab 6 Personen: ja', confirm: 'Bitte bestätigen Sie mir Abholzeit, Preis und eventuelle Rabatte für mein Datum.',
      chat: 'Preis und eventuelle Rabatte für dein Datum bestätigen wir im Chat – je nach Tag und Verfügbarkeit.' },
    en: { wa: '201281758065', dec: '.',
      ask: 'Price on request.', group: 'Group of 6 or more: price on request, we will quote it with the confirmation.',
      boat: function (p) { return 'Price: from ' + p + ' per boat, whatever the number of guests.'; },
      est: function (sum, e, k, kt) { return 'Estimated price: ' + sum + ' for ' + e + (e === 1 ? ' adult' : ' adults') + (k > 0 ? ' and ' + k + (k === 1 ? ' child' : ' children') : '') + kt + '. You pay on site after the trip, nothing is charged now.'; },
      kid: function (p) { return ', children ' + p + ' each'; }, kidAsk: ', children on request',
      hello: 'Hello Pyramiden Reisen, I am interested in: ', date: 'Date', adults: 'Adults', children: 'Children', hotel: 'Hotel',
      groupYes: 'Group of 6 or more: yes', confirm: 'Please confirm the pickup time, the price and any discount for my date.',
      chat: 'We confirm the price and any discount for your date in the chat – it depends on the day and on availability.' },
    ro: { wa: '201281758065', dec: ',',
      ask: 'Preț la cerere.', group: 'Grup de la 6 persoane: preț la cerere, îl comunicăm odată cu confirmarea.',
      boat: function (p) { return 'Preț: de la ' + p + ' pe barcă, indiferent de numărul de persoane.'; },
      est: function (sum, e, k, kt) { return 'Preț estimativ: ' + sum + ' pentru ' + e + (e === 1 ? ' adult' : ' adulți') + (k > 0 ? ' și ' + k + (k === 1 ? ' copil' : ' copii') : '') + kt + '. Plata se face la fața locului, acum nu se percepe nimic.'; },
      kid: function (p) { return ', copii ' + p + ' de copil'; }, kidAsk: ', copii la cerere',
      hello: 'Bună ziua Pyramiden Reisen, mă interesează: ', date: 'Data', adults: 'Adulți', children: 'Copii', hotel: 'Hotel',
      groupYes: 'Grup de la 6 persoane: da', confirm: 'Vă rog să-mi confirmați ora de preluare, prețul și eventualele reduceri pentru data mea.',
      chat: 'Prețul și eventualele reduceri pentru data ta le confirmăm în chat – în funcție de zi și de disponibilitate.' },
    fr: { wa: '201281758065', dec: ',',
      ask: 'Prix sur demande.', group: 'Groupe de 6 personnes ou plus : prix sur demande, nous le communiquons avec la confirmation.',
      boat: function (p) { return 'Prix : à partir de ' + p + ' par bateau, quel que soit le nombre de personnes.'; },
      est: function (sum, e, k, kt) { return 'Prix estimé : ' + sum + ' pour ' + e + (e === 1 ? ' adulte' : ' adultes') + (k > 0 ? ' et ' + k + (k === 1 ? ' enfant' : ' enfants') : '') + kt + '. Le paiement se fait sur place, rien n\u2019est débité maintenant.'; },
      kid: function (p) { return ', enfants ' + p + ' par enfant'; }, kidAsk: ', enfants sur demande',
      hello: 'Bonjour Pyramiden Reisen, je suis intéressé par : ', date: 'Date', adults: 'Adultes', children: 'Enfants', hotel: 'Hôtel',
      groupYes: 'Groupe de 6 personnes ou plus : oui', confirm: 'Merci de me confirmer l\u2019heure de prise en charge, le prix et les réductions éventuelles pour ma date.',
      chat: 'Nous confirmons le prix et les réductions éventuelles pour votre date dans la conversation – selon le jour et les disponibilités.' },
    hu: { wa: '201281758065', dec: ',',
      ask: 'Ár kérésre.', group: '6 fős vagy nagyobb csoport: ár kérésre, a visszaigazolással együtt küldjük.',
      boat: function (p) { return 'Ár: ' + p + '-tól hajónként, a létszámtól függetlenül.'; },
      est: function (sum, e, k, kt) { return 'Becsült ár: ' + sum + ' összesen ' + e + ' felnőtt' + (k > 0 ? ' és ' + k + ' gyerek' : '') + kt + '. Fizetés a helyszínen, most nem terhelünk semmit.'; },
      kid: function (p) { return ', gyerek ' + p + ' gyerekenként'; }, kidAsk: ', gyerekek kérésre',
      hello: 'Jó napot Pyramiden Reisen, érdeklődöm a következő iránt: ', date: 'Dátum', adults: 'Felnőttek', children: 'Gyerekek', hotel: 'Szálloda',
      groupYes: '6 fős vagy nagyobb csoport: igen', confirm: 'Kérem, erősítse meg a felvétel idejét, az árat és az esetleges kedvezményt a dátumomra.',
      chat: 'Az árat és az esetleges kedvezményt a dátumodra a chatben erősítjük meg – a nap és a szabad helyek függvényében.' },
    sv: { wa: '201281758065', dec: ',',
      ask: 'Pris på förfrågan.', group: 'Grupp från 6 personer: pris på förfrågan, vi anger det med bekräftelsen.',
      boat: function (p) { return 'Pris: från ' + p + ' per båt, oavsett antal personer.'; },
      est: function (sum, e, k, kt) { return 'Beräknat pris: ' + sum + ' för ' + e + ' vuxna' + (k > 0 ? ' och ' + k + ' barn' : '') + kt + '. Betalning på plats, inget debiteras nu.'; },
      kid: function (p) { return ', barn ' + p + ' per barn'; }, kidAsk: ', barn på förfrågan',
      hello: 'Hej Pyramiden Reisen, jag är intresserad av: ', date: 'Datum', adults: 'Vuxna', children: 'Barn', hotel: 'Hotell',
      groupYes: 'Grupp från 6 personer: ja', confirm: 'Bekräfta gärna upphämtningstid, pris och eventuell rabatt för mitt datum.',
      chat: 'Priset och eventuell rabatt för ditt datum bekräftar vi i chatten – beroende på dag och tillgänglighet.' },
    nl: { wa: '201281758065', dec: ',',
      ask: 'Prijs op aanvraag.', group: 'Groep vanaf 6 personen: prijs op aanvraag, we noemen die bij de bevestiging.',
      boat: function (p) { return 'Prijs: vanaf ' + p + ' per boot, ongeacht het aantal personen.'; },
      est: function (sum, e, k, kt) { return 'Verwachte prijs: ' + sum + ' voor ' + e + ' volwassenen' + (k > 0 ? ' en ' + k + ' kinderen' : '') + kt + '. Betalen ter plaatse, nu wordt niets afgeschreven.'; },
      kid: function (p) { return ', kinderen ' + p + ' per kind'; }, kidAsk: ', kinderen op aanvraag',
      hello: 'Hallo Pyramiden Reisen, ik ben geïnteresseerd in: ', date: 'Datum', adults: 'Volwassenen', children: 'Kinderen', hotel: 'Hotel',
      groupYes: 'Groep vanaf 6 personen: ja', confirm: 'Bevestig graag de ophaaltijd, de prijs en eventuele korting voor mijn datum.',
      chat: 'De prijs en eventuele korting voor jouw datum bevestigen we in de chat – afhankelijk van de dag en de beschikbaarheid.' },
    pl: { wa: '201281758065', dec: ',',
      ask: 'Cena na zapytanie.', group: 'Grupa od 6 osób: cena na zapytanie, podamy ją przy potwierdzeniu.',
      boat: function (p) { return 'Cena: od ' + p + ' za łódź, niezależnie od liczby osób.'; },
      est: function (sum, e, k, kt) { return 'Szacowana cena: ' + sum + ' za ' + e + ' dorosłych' + (k > 0 ? ' i ' + k + ' dzieci' : '') + kt + '. Płatność na miejscu, teraz nic nie pobieramy.'; },
      kid: function (p) { return ', dzieci ' + p + ' za dziecko'; }, kidAsk: ', dzieci na zapytanie',
      hello: 'Dzień dobry Pyramiden Reisen, interesuje mnie: ', date: 'Data', adults: 'Dorośli', children: 'Dzieci', hotel: 'Hotel',
      groupYes: 'Grupa od 6 osób: tak', confirm: 'Proszę o potwierdzenie godziny odbioru, ceny i ewentualnych rabatów na moją datę.',
      chat: 'Cenę i ewentualne rabaty dla Twojej daty potwierdzamy na czacie – w zależności od dnia i dostępności.' }
  };
  var lang = (document.documentElement.lang || 'de').slice(0, 2).toLowerCase();
  var L = T[lang] || T.en;
  function euro(n) {
    var s = (Math.round(n * 100) / 100).toFixed(n % 1 ? 2 : 0);
    if (L.dec === ',') { s = s.replace('.', ','); }
    return s + ' €';
  }
  function init(form) {
    var preis = parseFloat(form.getAttribute('data-preis') || '');
    var bootSel = form.querySelector('[name="boot"]');
    function bootWahl() {
      if (!bootSel) return null;
      var o = bootSel.options[bootSel.selectedIndex];
      var v = o ? parseFloat(o.getAttribute('data-preis') || '') : NaN;
      return { preis: v, text: o ? o.textContent.trim() : '' };
    }
    var einheit = form.getAttribute('data-einheit') || 'person';
    var kindPreis = parseFloat(form.getAttribute('data-kind') || '');
    var out = form.querySelector('.preis-live');
    var gruppe = form.querySelector('[name="gruppe"]');
    function kalk() {
      if (!out) return;
      var e = parseInt(form.erwachsene.value || '0', 10) || 0;
      var k = parseInt(form.kinder.value || '0', 10) || 0;
      var g = (gruppe && gruppe.checked) || (e + k) >= 6;
      if (!isFinite(preis)) { out.textContent = L.ask; return; }
      if (g && einheit !== 'boot') { out.textContent = L.group; return; }
      if (einheit === 'boot') { var bw = bootWahl(); out.textContent = L.boat(euro(bw && isFinite(bw.preis) ? bw.preis : preis)); return; }
      var summe = e * preis, kinderText = '';
      if (k > 0) {
        if (isFinite(kindPreis)) { summe += k * kindPreis; kinderText = L.kid(euro(kindPreis)); }
        else { kinderText = L.kidAsk; }
      }
      out.textContent = L.est(euro(summe), e, k, kinderText);
    }
    if (out && out.parentNode && L.chat) {
      var chatEl = document.createElement('p');
      chatEl.className = 'preis-chat';
      chatEl.style.cssText = 'font-size:13px;line-height:1.5;color:#33566f;margin:6px 0 0';
      chatEl.textContent = L.chat;
      out.parentNode.insertBefore(chatEl, out.nextSibling);
    }
    ['erwachsene', 'kinder'].forEach(function (n) { if (form[n]) form[n].addEventListener('input', kalk); });
    if (gruppe) gruppe.addEventListener('change', kalk);
    if (bootSel) bootSel.addEventListener('change', kalk);
    kalk();
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var t = (form.getAttribute('data-tour') || document.title.split('|')[0]).trim();
      var d = form.datum.value, e = form.erwachsene.value, k = form.kinder.value, ho = form.hotel.value;
      var p = d.split('-');
      var df = p.length === 3 ? p[2] + '.' + p[1] + '.' + p[0] : d;
      var m = L.hello + t + '\n' + L.date + ': ' + df + '\n' + L.adults + ': ' + e + '\n' + L.children + ': ' + k + '\n' + L.hotel + ': ' + ho;
      if (bootSel && bootWahl().text) m += '\nBoot: ' + bootWahl().text;
      if (gruppe && gruppe.checked) m += '\n' + L.groupYes;
      if (out && out.textContent) m += '\n' + out.textContent.replace(/\. /g, '.\n');
      if (L.chat) m += '\n' + L.chat;
      m += '\n' + L.confirm;
      window.open('https://wa.me/' + L.wa + '?text=' + encodeURIComponent(m), '_blank');
      return false;
    });
  }
  document.querySelectorAll('form.tr-form[data-preis]').forEach(init);
})();
