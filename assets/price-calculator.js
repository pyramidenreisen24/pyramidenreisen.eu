/* Preisrechner / price calculator for Pyramiden Reisen EU tour pages.
   One script for every page and language. Per-page data lives in a
   <script type="application/json" class="pc-data"> inside .pc.
   Nothing is sent anywhere: the estimate is computed in the browser. */
(function () {
  'use strict';

  var PHONE = '201026134719';
  var MAIL = 'pyramidenreisende@gmail.com';

  var NAMES = {
    de: 'Deutsch', en: 'English', ro: 'Română', fr: 'Français',
    hu: 'Magyar', sv: 'Svenska', nl: 'Nederlands', pl: 'Polski'
  };
  var LOCALES = {
    de: 'de-DE', en: 'en-GB', ro: 'ro-RO', fr: 'fr-FR',
    hu: 'hu-HU', sv: 'sv-SE', nl: 'nl-NL', pl: 'pl-PL'
  };

  var S = {
    de: {
      title: 'Preis berechnen',
      sub: 'Sag uns kurz, wer mitkommt. Du siehst sofort eine Schätzung und schickst die Anfrage mit einem Klick per WhatsApp.',
      date: 'Datum', adults: 'Erwachsene', children: 'Kinder',
      childAge: 'Alter Kind {n}', years: 'Jahre', lang: 'Guide-Sprache',
      hotel: 'Hotel', hotelPh: 'Name deines Hotels',
      extras: 'Extras', onRequest: 'Preis auf Anfrage',
      adultLine: '{n} Erwachsene', adultLine1: '1 Erwachsener',
      childLine: '{n} Kinder', childLine1: '1 Kind', free: 'frei',
      famLine: 'Familienrabatt {p} %', boatLine: 'Privatboot (1 Boot)',
      boatPP: 'entspricht {x} pro Person',
      betterFamily: 'Familienrabatt statt Kinderpreis – günstiger für euch.',
      betterChild: 'Kinderpreis statt Familienrabatt – günstiger für euch.',
      estimateLabel: 'Voraussichtlicher Preis (Schätzung)',
      perPerson: 'pro Person', perBoat: 'pro Boot', totalUnit: 'gesamt',
      chatNote: 'Preis und eventuelle Rabatte für dein Datum bestätigen wir im Chat – je nach Tag und Verfügbarkeit.',
      notBooking: 'Das ist noch keine Buchung und keine Zahlung. Bezahlt wird erst vor Ort nach dem Ausflug.',
      boatNote: 'Privatpreis pro Boot, nicht pro Person. Die Bootsgröße richtet sich nach der Personenzahl, wir bestätigen den Preis schriftlich vor der Buchung.',
      wa: 'Per WhatsApp anfragen', mail: 'Kein WhatsApp? Per E-Mail anfragen',
      err: 'Bitte Datum und Hotel ausfüllen, dann geht die Anfrage raus.',
      mIntro: 'Hallo, ich möchte diese Tour anfragen:',
      mTour: 'Tour', mDate: 'Datum', mAdults: 'Erwachsene', mChildren: 'Kinder',
      mHotel: 'Hotel', mLang: 'Guide-Sprache', mExtras: 'Extras', mNone: 'keine',
      mTotal: 'Voraussichtlicher Preis laut Website', mEst: 'Schätzung',
      mConfirm: 'Bitte bestätigt mir Preis und eventuelle Rabatte für dieses Datum – je nach Tag und Verfügbarkeit.',
      mSubject: 'Anfrage: {tour}'
    },
    en: {
      title: 'Calculate your price',
      sub: 'Tell us who is coming. You see an estimate straight away and send the request to us on WhatsApp with one tap.',
      date: 'Date', adults: 'Adults', children: 'Children',
      childAge: 'Child {n} age', years: 'years', lang: 'Guide language',
      hotel: 'Hotel', hotelPh: 'Your hotel name',
      extras: 'Extras', onRequest: 'price on request',
      adultLine: '{n} adults', adultLine1: '1 adult',
      childLine: '{n} children', childLine1: '1 child', free: 'free',
      famLine: 'Family discount {p} %', boatLine: 'Private boat (1 boat)',
      boatPP: 'about {x} per person',
      betterFamily: 'Family discount instead of the child price – cheaper for you.',
      betterChild: 'Child price instead of the family discount – cheaper for you.',
      estimateLabel: 'Estimated price (estimate only)',
      perPerson: 'per person', perBoat: 'per boat', totalUnit: 'total',
      chatNote: 'We confirm the price and any discount for your date in the chat – it depends on the day and on availability.',
      notBooking: 'This is not a booking and no payment. You pay on site after the trip.',
      boatNote: 'Private price per boat, not per person. The boat size depends on how many of you there are, and we confirm the price in writing before you book.',
      wa: 'Send request via WhatsApp', mail: 'No WhatsApp? Send the request by email',
      err: 'Please add the date and your hotel, then the request can go out.',
      mIntro: 'Hello, I would like to ask about this tour:',
      mTour: 'Tour', mDate: 'Date', mAdults: 'Adults', mChildren: 'Children',
      mHotel: 'Hotel', mLang: 'Guide language', mExtras: 'Extras', mNone: 'none',
      mTotal: 'Estimated price from the website', mEst: 'estimate',
      mConfirm: 'Please confirm the price and any discount for this date – it depends on the day and on availability.',
      mSubject: 'Request: {tour}'
    },
    ro: {
      title: 'Calculează prețul',
      sub: 'Spune-ne câte persoane vin. Vezi imediat o estimare și trimiți cererea pe WhatsApp dintr-un clic.',
      date: 'Data', adults: 'Adulți', children: 'Copii',
      childAge: 'Vârsta copilului {n}', years: 'ani', lang: 'Limba ghidului',
      hotel: 'Hotel', hotelPh: 'Numele hotelului tău',
      extras: 'Extra', onRequest: 'preț la cerere',
      adultLine: '{n} adulți', adultLine1: '1 adult',
      childLine: '{n} copii', childLine1: '1 copil', free: 'gratuit',
      famLine: 'Reducere familie {p} %', boatLine: 'Barcă privată (1 barcă)',
      boatPP: 'aproximativ {x} de persoană',
      betterFamily: 'Reducere de familie în loc de prețul pentru copii – mai avantajos pentru voi.',
      betterChild: 'Prețul pentru copii în loc de reducerea de familie – mai avantajos pentru voi.',
      estimateLabel: 'Preț estimativ (estimare)',
      perPerson: 'de persoană', perBoat: 'pe barcă', totalUnit: 'total',
      chatNote: 'Prețul și eventualele reduceri pentru data ta le confirmăm în chat – în funcție de zi și de disponibilitate.',
      notBooking: 'Aceasta nu este o rezervare și nu este o plată. Plătești la fața locului, după excursie.',
      boatNote: 'Preț privat pe barcă, nu de persoană. Mărimea bărcii depinde de numărul de persoane, iar prețul îl confirmăm în scris înainte de rezervare.',
      wa: 'Trimite cererea pe WhatsApp', mail: 'Fără WhatsApp? Trimite cererea prin e-mail',
      err: 'Te rugăm să completezi data și hotelul, apoi cererea poate pleca.',
      mIntro: 'Bună, aș vrea să întreb despre acest tur:',
      mTour: 'Tur', mDate: 'Data', mAdults: 'Adulți', mChildren: 'Copii',
      mHotel: 'Hotel', mLang: 'Limba ghidului', mExtras: 'Extra', mNone: 'niciunul',
      mTotal: 'Preț estimativ de pe site', mEst: 'estimare',
      mConfirm: 'Vă rog să-mi confirmați prețul și eventualele reduceri pentru această dată – în funcție de zi și de disponibilitate.',
      mSubject: 'Cerere: {tour}'
    },
    fr: {
      title: 'Calculer le prix',
      sub: 'Dites-nous qui vient. Vous voyez tout de suite une estimation et vous envoyez la demande sur WhatsApp en un clic.',
      date: 'Date', adults: 'Adultes', children: 'Enfants',
      childAge: 'Âge de l’enfant {n}', years: 'ans', lang: 'Langue du guide',
      hotel: 'Hôtel', hotelPh: 'Nom de votre hôtel',
      extras: 'Options', onRequest: 'prix sur demande',
      adultLine: '{n} adultes', adultLine1: '1 adulte',
      childLine: '{n} enfants', childLine1: '1 enfant', free: 'gratuit',
      famLine: 'Réduction famille {p} %', boatLine: 'Bateau privé (1 bateau)',
      boatPP: 'environ {x} par personne',
      betterFamily: 'Réduction famille au lieu du tarif enfant – plus avantageux pour vous.',
      betterChild: 'Tarif enfant au lieu de la réduction famille – plus avantageux pour vous.',
      estimateLabel: 'Prix estimé (estimation)',
      perPerson: 'par personne', perBoat: 'par bateau', totalUnit: 'total',
      chatNote: 'Nous confirmons le prix et les réductions éventuelles pour votre date dans la conversation – selon le jour et les disponibilités.',
      notBooking: 'Ce n’est pas encore une réservation et il n’y a aucun paiement. Vous payez sur place après l’excursion.',
      boatNote: 'Prix privé par bateau, pas par personne. La taille du bateau dépend du nombre de personnes et nous confirmons le prix par écrit avant la réservation.',
      wa: 'Demander sur WhatsApp', mail: 'Pas de WhatsApp ? Envoyer par e-mail',
      err: 'Merci d’indiquer la date et votre hôtel, puis la demande peut partir.',
      mIntro: 'Bonjour, je voudrais me renseigner sur cette excursion :',
      mTour: 'Excursion', mDate: 'Date', mAdults: 'Adultes', mChildren: 'Enfants',
      mHotel: 'Hôtel', mLang: 'Langue du guide', mExtras: 'Options', mNone: 'aucune',
      mTotal: 'Prix estimé indiqué sur le site', mEst: 'estimation',
      mConfirm: 'Merci de me confirmer le prix et les réductions éventuelles pour cette date – selon le jour et les disponibilités.',
      mSubject: 'Demande : {tour}'
    },
    hu: {
      title: 'Ár kiszámítása',
      sub: 'Mondd el, kik jönnek. Azonnal látsz egy becslést, és egy kattintással elküldöd a kérést WhatsAppon.',
      date: 'Dátum', adults: 'Felnőttek', children: 'Gyerekek',
      childAge: '{n}. gyermek életkora', years: 'év', lang: 'Az idegenvezetés nyelve',
      hotel: 'Szálloda', hotelPh: 'A szállodád neve',
      extras: 'Extrák', onRequest: 'ár kérésre',
      adultLine: '{n} felnőtt', adultLine1: '1 felnőtt',
      childLine: '{n} gyerek', childLine1: '1 gyerek', free: 'ingyenes',
      famLine: 'Családi kedvezmény {p} %', boatLine: 'Privát hajó (1 hajó)',
      boatPP: 'körülbelül {x} főnként',
      betterFamily: 'Családi kedvezmény a gyerekár helyett – így kedvezőbb nektek.',
      betterChild: 'Gyerekár a családi kedvezmény helyett – így kedvezőbb nektek.',
      estimateLabel: 'Becsült ár (becslés)',
      perPerson: 'főnként', perBoat: 'hajónként', totalUnit: 'összesen',
      chatNote: 'Az árat és az esetleges kedvezményt a dátumodra a chatben erősítjük meg – a nap és a szabad helyek függvényében.',
      notBooking: 'Ez még nem foglalás, és most nem kell fizetni. Fizetés a helyszínen, a túra után.',
      boatNote: 'Privát ár hajónként, nem főnként. A hajó mérete a létszámtól függ, az árat pedig írásban erősítjük meg a foglalás előtt.',
      wa: 'Kérés küldése WhatsAppon', mail: 'Nincs WhatsApp? Kérés e-mailben',
      err: 'Kérjük, add meg a dátumot és a szállodát, utána mehet a kérés.',
      mIntro: 'Szia, érdeklődnék erről a túráról:',
      mTour: 'Túra', mDate: 'Dátum', mAdults: 'Felnőttek', mChildren: 'Gyerekek',
      mHotel: 'Szálloda', mLang: 'Az idegenvezetés nyelve', mExtras: 'Extrák', mNone: 'nincs',
      mTotal: 'Becsült ár a weboldal szerint', mEst: 'becslés',
      mConfirm: 'Kérlek, erősítsd meg az árat és az esetleges kedvezményt erre a dátumra – a nap és a szabad helyek függvényében.',
      mSubject: 'Kérés: {tour}'
    },
    sv: {
      title: 'Räkna ut priset',
      sub: 'Berätta vilka som följer med. Du ser en uppskattning direkt och skickar förfrågan på WhatsApp med ett klick.',
      date: 'Datum', adults: 'Vuxna', children: 'Barn',
      childAge: 'Barn {n} ålder', years: 'år', lang: 'Guide-språk',
      hotel: 'Hotell', hotelPh: 'Ditt hotells namn',
      extras: 'Tillval', onRequest: 'pris på förfrågan',
      adultLine: '{n} vuxna', adultLine1: '1 vuxen',
      childLine: '{n} barn', childLine1: '1 barn', free: 'gratis',
      famLine: 'Familjerabatt {p} %', boatLine: 'Privat båt (1 båt)',
      boatPP: 'cirka {x} per person',
      betterFamily: 'Familjerabatt i stället för barnpris – billigare för er.',
      betterChild: 'Barnpris i stället för familjerabatt – billigare för er.',
      estimateLabel: 'Beräknat pris (uppskattning)',
      perPerson: 'per person', perBoat: 'per båt', totalUnit: 'totalt',
      chatNote: 'Priset och eventuell rabatt för ditt datum bekräftar vi i chatten – beroende på dag och tillgänglighet.',
      notBooking: 'Det här är ingen bokning och ingen betalning. Du betalar på plats efter utflykten.',
      boatNote: 'Privat pris per båt, inte per person. Båtens storlek beror på hur många ni är, och vi bekräftar priset skriftligt innan bokning.',
      wa: 'Skicka förfrågan via WhatsApp', mail: 'Ingen WhatsApp? Skicka förfrågan via e-post',
      err: 'Fyll i datum och hotell, sedan kan förfrågan gå iväg.',
      mIntro: 'Hej, jag vill fråga om den här utflykten:',
      mTour: 'Utflykt', mDate: 'Datum', mAdults: 'Vuxna', mChildren: 'Barn',
      mHotel: 'Hotell', mLang: 'Guide-språk', mExtras: 'Tillval', mNone: 'inga',
      mTotal: 'Beräknat pris enligt webbplatsen', mEst: 'uppskattning',
      mConfirm: 'Bekräfta gärna priset och eventuell rabatt för det här datumet – beroende på dag och tillgänglighet.',
      mSubject: 'Förfrågan: {tour}'
    },
    nl: {
      title: 'Prijs berekenen',
      sub: 'Vertel wie er meegaat. Je ziet meteen een schatting en stuurt de aanvraag met één klik via WhatsApp.',
      date: 'Datum', adults: 'Volwassenen', children: 'Kinderen',
      childAge: 'Leeftijd kind {n}', years: 'jaar', lang: 'Taal van de gids',
      hotel: 'Hotel', hotelPh: 'Naam van je hotel',
      extras: 'Extra’s', onRequest: 'prijs op aanvraag',
      adultLine: '{n} volwassenen', adultLine1: '1 volwassene',
      childLine: '{n} kinderen', childLine1: '1 kind', free: 'gratis',
      famLine: 'Gezinskorting {p} %', boatLine: 'Privéboot (1 boot)',
      boatPP: 'ongeveer {x} per persoon',
      betterFamily: 'Gezinskorting in plaats van de kinderprijs – voordeliger voor jullie.',
      betterChild: 'Kinderprijs in plaats van de gezinskorting – voordeliger voor jullie.',
      estimateLabel: 'Verwachte prijs (schatting)',
      perPerson: 'per persoon', perBoat: 'per boot', totalUnit: 'totaal',
      chatNote: 'De prijs en eventuele korting voor jouw datum bevestigen we in de chat – afhankelijk van de dag en de beschikbaarheid.',
      notBooking: 'Dit is nog geen boeking en geen betaling. Je betaalt ter plaatse na de excursie.',
      boatNote: 'Privéprijs per boot, niet per persoon. De grootte van de boot hangt af van het aantal personen en we bevestigen de prijs schriftelijk vóór de boeking.',
      wa: 'Aanvragen via WhatsApp', mail: 'Geen WhatsApp? Aanvragen per e-mail',
      err: 'Vul de datum en je hotel in, dan kan de aanvraag weg.',
      mIntro: 'Hallo, ik wil graag informeren naar deze excursie:',
      mTour: 'Excursie', mDate: 'Datum', mAdults: 'Volwassenen', mChildren: 'Kinderen',
      mHotel: 'Hotel', mLang: 'Taal van de gids', mExtras: 'Extra’s', mNone: 'geen',
      mTotal: 'Verwachte prijs volgens de website', mEst: 'schatting',
      mConfirm: 'Willen jullie de prijs en eventuele korting voor deze datum bevestigen – afhankelijk van de dag en de beschikbaarheid?',
      mSubject: 'Aanvraag: {tour}'
    },
    pl: {
      title: 'Oblicz cenę',
      sub: 'Powiedz, kto jedzie. Od razu widzisz szacunkową cenę, a zapytanie wysyłasz na WhatsApp jednym kliknięciem.',
      date: 'Data', adults: 'Dorośli', children: 'Dzieci',
      childAge: 'Wiek dziecka {n}', years: 'lat', lang: 'Język przewodnika',
      hotel: 'Hotel', hotelPh: 'Nazwa Twojego hotelu',
      extras: 'Dodatki', onRequest: 'cena na zapytanie',
      adultLine: '{n} dorosłych', adultLine1: '1 dorosły',
      childLine: '{n} dzieci', childLine1: '1 dziecko', free: 'bezpłatnie',
      famLine: 'Rabat rodzinny {p} %', boatLine: 'Prywatna łódź (1 łódź)',
      boatPP: 'około {x} na osobę',
      betterFamily: 'Rabat rodzinny zamiast ceny dla dzieci – taniej dla Was.',
      betterChild: 'Cena dla dzieci zamiast rabatu rodzinnego – taniej dla Was.',
      estimateLabel: 'Cena orientacyjna (szacunek)',
      perPerson: 'na osobę', perBoat: 'za łódź', totalUnit: 'razem',
      chatNote: 'Cenę i ewentualne rabaty dla Twojej daty potwierdzamy na czacie – w zależności od dnia i dostępności.',
      notBooking: 'To nie jest jeszcze rezerwacja ani płatność. Płacisz na miejscu po wycieczce.',
      boatNote: 'Cena prywatna za łódź, nie za osobę. Wielkość łodzi zależy od liczby osób, a cenę potwierdzamy na piśmie przed rezerwacją.',
      wa: 'Wyślij zapytanie przez WhatsApp', mail: 'Bez WhatsApp? Wyślij zapytanie e-mailem',
      err: 'Podaj datę i hotel, wtedy zapytanie może zostać wysłane.',
      mIntro: 'Dzień dobry, chciałbym/chciałabym zapytać o tę wycieczkę:',
      mTour: 'Wycieczka', mDate: 'Data', mAdults: 'Dorośli', mChildren: 'Dzieci',
      mHotel: 'Hotel', mLang: 'Język przewodnika', mExtras: 'Dodatki', mNone: 'brak',
      mTotal: 'Cena orientacyjna według strony', mEst: 'szacunek',
      mConfirm: 'Proszę o potwierdzenie ceny i ewentualnych rabatów na tę datę – w zależności od dnia i dostępności.',
      mSubject: 'Zapytanie: {tour}'
    }
  };

  function money(n, lang) {
    var v = Math.round(n * 100) / 100;
    var s = (Math.abs(v - Math.round(v)) < 0.005) ? String(Math.round(v)) : v.toFixed(2);
    if (lang !== 'en') { s = s.replace('.', ','); }
    return s + ' €';
  }

  function isoToday() {
    var d = new Date(), m = d.getMonth() + 1, day = d.getDate();
    return d.getFullYear() + '-' + (m < 10 ? '0' + m : m) + '-' + (day < 10 ? '0' + day : day);
  }

  function prettyDate(iso, lang) {
    if (!iso) { return ''; }
    var parts = iso.split('-'), d = new Date(+parts[0], +parts[1] - 1, +parts[2]);
    if (isNaN(d.getTime())) { return iso; }
    try {
      if (lang === 'en') {
        return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
      }
      return d.toLocaleDateString(LOCALES[lang] || 'de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' });
    } catch (e) { return iso; }
  }

  function familyPct(n, ladder) {
    if (!ladder || !n) { return 0; }
    var pct = 0;
    for (var i = 0; i < ladder.length; i++) {
      if (n >= ladder[i][0]) { pct = ladder[i][1]; }
    }
    return pct;
  }

  function childCost(age, cfg) {
    var c = cfg.child;
    if (!c) { return cfg.price; }
    if (age < c.freeUnder) { return 0; }
    if (c.halfFrom != null && age >= c.halfFrom && (c.fullFrom == null || age < c.fullFrom)) {
      return (c.halfPrice != null ? c.halfPrice : cfg.price / 2);
    }
    return cfg.price;
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text != null) { e.textContent = text; }
    return e;
  }

  function field(labelText, input, wide) {
    var wrap = el('div', 'pc-field' + (wide ? ' pc-wide' : ''));
    var id = 'pc-' + Math.random().toString(36).slice(2, 8);
    var lab = el('label', null, labelText);
    lab.setAttribute('for', id);
    input.id = id;
    wrap.appendChild(lab);
    wrap.appendChild(input);
    return wrap;
  }

  function init(root) {
    var data = root.querySelector('script.pc-data');
    if (!data) { return; }
    var cfg;
    try { cfg = JSON.parse(data.textContent); } catch (e) { return; }
    if (!cfg || !cfg.price || !cfg.tour) { return; }

    var lang = (document.documentElement.lang || 'de').slice(0, 2).toLowerCase();
    var L = S[lang] || S.en;

    function t(key, vars) {
      var s = L[key] != null ? L[key] : S.en[key];
      if (vars) {
        Object.keys(vars).forEach(function (k) { s = s.replace('{' + k + '}', vars[k]); });
      }
      return s;
    }

    var state = { adults: 2, ages: [], lang: (cfg.languages && cfg.languages.indexOf(lang) >= 0) ? lang : (cfg.languages ? cfg.languages[0] : lang), hotel: '', extras: {} };

    root.innerHTML = '';
    root.appendChild(el('h2', null, t('title')));
    root.appendChild(el('p', 'pc-sub', t('sub')));

    var grid = el('div', 'pc-grid');

    var dateIn = el('input');
    dateIn.type = 'date';
    dateIn.min = isoToday();
    grid.appendChild(field(t('date'), dateIn));

    var adultsIn = el('input');
    adultsIn.type = 'number';
    adultsIn.min = '1';
    adultsIn.max = '20';
    adultsIn.step = '1';
    adultsIn.value = '2';
    adultsIn.inputMode = 'numeric';
    grid.appendChild(field(t('adults'), adultsIn));

    var kidsIn = el('select');
    for (var k = 0; k <= 8; k++) {
      var opt = el('option', null, String(k));
      opt.value = String(k);
      kidsIn.appendChild(opt);
    }
    grid.appendChild(field(t('children'), kidsIn));

    var langIn = el('select');
    (cfg.languages && cfg.languages.length ? cfg.languages : [lang]).forEach(function (code) {
      var o = el('option', null, NAMES[code] || code.toUpperCase());
      o.value = code;
      if (code === state.lang) { o.selected = true; }
      langIn.appendChild(o);
    });
    grid.appendChild(field(t('lang'), langIn));

    var hotelIn = el('input');
    hotelIn.type = 'text';
    hotelIn.placeholder = t('hotelPh');
    hotelIn.autocomplete = 'off';
    hotelIn.maxLength = 80;
    grid.appendChild(field(t('hotel'), hotelIn, true));

    var kidsWrap = el('div', 'pc-kids');
    kidsWrap.style.display = 'none';
    grid.appendChild(kidsWrap);

    var extrasWrap = el('div', 'pc-extras');
    if (cfg.extras && cfg.extras.length) {
      var eh = el('div', 'pc-field pc-wide');
      eh.appendChild(el('label', null, t('extras')));
      grid.appendChild(eh);
      cfg.extras.forEach(function (x) {
        var lab = el('label', 'pc-extra');
        var cb = el('input');
        cb.type = 'checkbox';
        cb.value = x.id;
        lab.appendChild(cb);
        lab.appendChild(el('span', null, x.label));
        lab.appendChild(el('span', 'pc-extra-price', x.price != null ? money(x.price, lang) : t('onRequest')));
        cb.addEventListener('change', function () {
          state.extras[x.id] = cb.checked;
          render();
        });
        extrasWrap.appendChild(lab);
      });
      grid.appendChild(extrasWrap);
    }

    root.appendChild(grid);

    var sum = el('div', 'pc-sum');
    var lines = el('ul', 'pc-lines');
    sum.appendChild(lines);
    var total = el('div', 'pc-total');
    var totalLabel = el('span', 'pc-total-label', t('estimateLabel'));
    var totalValue = el('span', 'pc-total-value', '');
    var totalUnit = el('span', 'pc-total-unit', cfg.per === 'boat' ? t('perBoat') : t('totalUnit'));
    total.appendChild(totalLabel);
    total.appendChild(totalValue);
    total.appendChild(totalUnit);
    sum.appendChild(total);

    var chatNote = el('p', 'pc-note pc-chat', t('chatNote'));
    sum.appendChild(chatNote);
    sum.appendChild(el('p', 'pc-note', t('notBooking')));
    if (cfg.per === 'boat') { sum.appendChild(el('p', 'pc-note', t('boatNote'))); }

    var err = el('p', 'pc-error', t('err'));
    sum.appendChild(err);

    var actions = el('div', 'pc-actions');
    var wa = el('a', 'pc-btn', t('wa'));
    wa.href = 'https://wa.me/' + PHONE;
    wa.target = '_blank';
    wa.rel = 'noopener noreferrer';
    var mail = el('a', 'pc-mail', t('mail'));
    mail.href = 'mailto:' + MAIL;
    actions.appendChild(wa);
    actions.appendChild(mail);
    sum.appendChild(actions);
    root.appendChild(sum);

    function rebuildKids() {
      var n = parseInt(kidsIn.value, 10) || 0;
      while (state.ages.length > n) { state.ages.pop(); }
      while (state.ages.length < n) { state.ages.push(6); }
      kidsWrap.innerHTML = '';
      kidsWrap.style.display = n ? 'grid' : 'none';
      state.ages.forEach(function (age, i) {
        var inp = el('input');
        inp.type = 'number';
        inp.min = '0';
        inp.max = '17';
        inp.step = '1';
        inp.inputMode = 'numeric';
        inp.value = String(age);
        inp.addEventListener('input', function () {
          var v = parseInt(inp.value, 10);
          state.ages[i] = isNaN(v) ? 0 : Math.min(17, Math.max(0, v));
          render();
        });
        kidsWrap.appendChild(field(t('childAge', { n: i + 1 }), inp));
      });
    }

    function compute() {
      var n = state.ages.length;
      var pct = familyPct(n, cfg.family);
      var out = { lines: [], total: 0, rule: 'none', pct: pct, n: n, people: state.adults + n };
      if (cfg.per === 'boat') {
        out.lines.push([t('boatLine'), money(cfg.price, lang)]);
        var boat = cfg.price;
        if (pct) {
          var disc = boat * pct / 100;
          out.lines.push([t('famLine', { p: pct }), '−' + money(disc, lang), true]);
          boat = boat - disc;
        }
        out.total = boat;
        out.rule = pct ? 'family' : 'none';
      } else {
        var p = cfg.price;
        var kidsSum = state.ages.reduce(function (a, age) { return a + childCost(age, cfg); }, 0);
        var childRuleTotal = state.adults * p + kidsSum;
        var gross = (state.adults + n) * p;
        var famTotal = gross * (1 - pct / 100);
        if (n > 0 && pct > 0 && famTotal < childRuleTotal - 0.005) {
          out.lines.push([t(state.adults === 1 ? 'adultLine1' : 'adultLine', { n: state.adults }), money(state.adults * p, lang)]);
          out.lines.push([t(n === 1 ? 'childLine1' : 'childLine', { n: n }), money(n * p, lang)]);
          out.lines.push([t('famLine', { p: pct }), '−' + money(gross - famTotal, lang), true]);
          out.total = famTotal;
          out.rule = 'family';
        } else {
          out.lines.push([t(state.adults === 1 ? 'adultLine1' : 'adultLine', { n: state.adults }), money(state.adults * p, lang)]);
          if (n) {
            out.lines.push([t(n === 1 ? 'childLine1' : 'childLine', { n: n }), kidsSum === 0 ? t('free') : money(kidsSum, lang)]);
          }
          out.total = childRuleTotal;
          out.rule = (n && pct && childRuleTotal < famTotal - 0.005) ? 'child' : 'none';
        }
      }
      (cfg.extras || []).forEach(function (x) {
        if (!state.extras[x.id]) { return; }
        out.lines.push([x.label, x.price != null ? money(x.price * (x.per === 'person' ? out.people : 1), lang) : t('onRequest')]);
        if (x.price != null) { out.total += x.price * (x.per === 'person' ? out.people : 1); }
      });
      return out;
    }

    function buildMessage(res) {
      var dateTxt = prettyDate(dateIn.value, lang);
      var lines = [t('mIntro'), ''];
      lines.push(t('mTour') + ': ' + cfg.tour);
      lines.push(t('mDate') + ': ' + (dateTxt || '–'));
      lines.push(t('mAdults') + ': ' + state.adults);
      lines.push(t('mChildren') + ': ' + (state.ages.length ? state.ages.length + ' (' + state.ages.join(', ') + ' ' + t('years') + ')' : t('mNone')));
      lines.push(t('mHotel') + ': ' + (state.hotel || '–'));
      lines.push(t('mLang') + ': ' + (NAMES[state.lang] || state.lang));
      var picked = (cfg.extras || []).filter(function (x) { return state.extras[x.id]; }).map(function (x) { return x.label; });
      if (picked.length) { lines.push(t('mExtras') + ': ' + picked.join(', ')); }
      lines.push('');
      lines.push(t('mTotal') + ': ' + money(res.total, lang) + ' (' + t('mEst') + ')');
      lines.push('');
      lines.push(t('mConfirm'));
      return lines.join('\n');
    }

    function render() {
      state.adults = Math.min(20, Math.max(1, parseInt(adultsIn.value, 10) || 1));
      state.lang = langIn.value;
      state.hotel = hotelIn.value.trim();
      var res = compute();
      lines.innerHTML = '';
      res.lines.forEach(function (row) {
        var li = el('li', row[2] ? 'pc-neg' : null);
        li.appendChild(el('span', null, row[0]));
        li.appendChild(el('b', null, row[1]));
        lines.appendChild(li);
      });
      totalValue.textContent = money(res.total, lang);
      totalUnit.textContent = cfg.per === 'boat' ? t('perBoat') : t('totalUnit');
      var msg = buildMessage(res);
      wa.href = 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(msg);
      mail.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(t('mSubject', { tour: cfg.tour })) + '&body=' + encodeURIComponent(msg);
      var hint = root.querySelector('.pc-rule');
      if (!hint) { hint = el('p', 'pc-note pc-rule'); sum.insertBefore(hint, chatNote); }
      hint.textContent = '';
      hint.style.display = 'none';
      if (cfg.per !== 'boat' && res.rule === 'family' && res.n) { hint.textContent = t('betterFamily'); hint.style.display = 'block'; }
      if (cfg.per !== 'boat' && res.rule === 'child' && res.n) { hint.textContent = t('betterChild'); hint.style.display = 'block'; }
      if (cfg.per === 'boat') {
        var pp = res.total / Math.max(1, res.people);
        hint.textContent = t('boatPP', { x: money(pp, lang) });
        hint.style.display = 'block';
      }
    }

    kidsIn.addEventListener('change', function () { rebuildKids(); render(); });
    adultsIn.addEventListener('input', render);
    langIn.addEventListener('change', render);
    hotelIn.addEventListener('input', render);
    dateIn.addEventListener('input', render);
    wa.addEventListener('click', function (ev) {
      if (!dateIn.value || !state.hotel) {
        ev.preventDefault();
        err.classList.add('pc-show');
        (dateIn.value ? hotelIn : dateIn).focus();
      }
    });

    rebuildKids();
    render();
  }

  function boot() {
    var roots = document.querySelectorAll('.pc');
    for (var i = 0; i < roots.length; i++) { init(roots[i]); }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
