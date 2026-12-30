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
      dec: ',',
      colon: ': ',
      perUnit: { boot: 'pro Boot', fahrzeug: 'pro Fahrzeug', gruppe: 'pro Gruppe' },
      adultPart: function (n, price) { return n + ' × ' + price + ' €'; },
      kidPart: function (n, price) { return n + (n > 1 ? ' Kinder' : ' Kind') + ' 6–11 × ' + price + ' €'; },
      kidFree: function (n) { return n + (n > 1 ? ' Kinder' : ' Kind') + ' 0–5 Jahre frei'; },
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
      months: ['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'],
      sunsetNote: function (month, ss) { return 'Sonnenuntergang im ' + month + ' gegen ' + ss + ' Uhr, Start zwei Stunden davor. So beschreibt es die Tour-Seite. Die Abholzeit hängt von der Route ab, die genaue Zeit steht in der Bestätigung.'; },
      baseOther: function (src, base, area) { return 'Auf der Seite steht: „' + src + '“ Das gilt für ' + base + '. Von ' + area + ' aus kommt die Fahrzeit dazu. Die genaue Abholzeit bestätigen wir mit der Buchung.'; },
      choose: 'Bitte Hotel oder Ort wählen.'
    },
    en: {
      h: 'Price and pickup time for your hotel',
      lead: 'Choose your hotel, then you see the price for your group and how pickup works. No request needed.',
      place: 'Your hotel or resort area',
      placePh: 'Enter the hotel name, e.g. Sunrise Royal Makadi',
      tour: 'Tour',
      adults: 'Adults',
      kid05: 'Children 0–5 (free)',
      kid611: 'Children 6–11 (half price)',
      total: 'Price',
      dec: '.',
      colon: ': ',
      perUnit: { boot: 'per boat', fahrzeug: 'per vehicle', gruppe: 'per group' },
      adultPart: function (n, price) { return n + ' × €' + price; },
      kidPart: function (n, price) { return n + (n > 1 ? ' children' : ' child') + ' 6–11 × €' + price; },
      kidFree: function (n) { return n + (n > 1 ? ' children' : ' child') + ' 0–5 free'; },
      kidAsk: 'Children price on request',
      pickup: 'Pickup',
      pickupTime: 'Pickup time',
      prevday: '(the evening before)',
      pickupIncluded: 'at the hotel gate, included in the price',
      drive: 'Drive to the boat',
      driveMin: function (m) { return 'about ' + m + ' minutes'; },
      driveKm: function (k) { return 'about ' + k + ' km'; },
      window: function (a, b) { return a + ' to ' + b; },
      srcNote: 'This is what the page says: ',
      exactNote: 'We confirm the exact pickup time with your booking.',
      confirm: 'You get the pickup time confirmed by WhatsApp the day before.',
      confirmShort: 'with the confirmation',
      wish: 'at your convenience',
      wishNote: 'We agree the pickup time with your booking, morning or afternoon as it suits you.',
      wishNoteLong: 'We agree the pickup time with your booking.',
      notServed: function (p) { return 'We do not pick up for this tour from ' + p + '.'; },
      notServedHelp: 'Write to us anyway: we will check whether it works.',
      cta: 'Open the form with these details',
      ctaTour: 'To the tour with these details',
      pay: 'Payment on site, no prepayment.',
      note: 'Prices as on the page, confirmed with the booking. The pickup time depends on the route.',
      months: ['January','February','March','April','May','June','July','August','September','October','November','December'],
      sunsetNote: function (month, ss) { return 'Sunset in ' + month + ' at about ' + ss + ', start two hours before. That is how the tour page describes it. The pickup time depends on the route, the exact time is in the confirmation.'; },
      baseOther: function (src, base, area) { return 'The page says: "' + src + '" That applies to ' + base + '. From ' + area + ' the drive time comes on top. We confirm the exact pickup time with your booking.'; },
      choose: 'Please choose a hotel or area.'
    },
    fr: {
      h: "Prix et heure de prise en charge pour votre hôtel",
      lead: "Choisissez votre hôtel : vous voyez le prix pour votre groupe et comment se passe la prise en charge. Sans demande préalable.",
      place: "Votre hôtel ou votre station",
      placePh: "Saisissez le nom de l'hôtel, par ex. Sunrise Royal Makadi",
      tour: 'Excursion',
      adults: 'Adultes',
      kid05: 'Enfants 0–5 ans (gratuit)',
      kid611: 'Enfants 6–11 ans (demi-tarif)',
      total: 'Prix',
      dec: ',',
      colon: ' : ',
      perUnit: { boot: 'par bateau', fahrzeug: 'par véhicule', gruppe: 'par groupe' },
      adultPart: function (n, price) { return n + ' × ' + price + ' €'; },
      kidPart: function (n, price) { return n + ' enfant' + (n > 1 ? 's' : '') + ' 6–11 × ' + price + ' €'; },
      kidFree: function (n) { return n + ' enfant' + (n > 1 ? 's' : '') + ' 0–5 gratuit'; },
      kidAsk: 'Tarif enfants sur demande',
      pickup: 'Prise en charge',
      pickupTime: 'Heure de prise en charge',
      prevday: '(la veille au soir)',
      pickupIncluded: "à l'hôtel, comprise dans le prix",
      drive: 'Trajet jusqu\'au bateau',
      driveMin: function (m) { return 'environ ' + m + ' minutes'; },
      driveKm: function (k) { return 'environ ' + k + ' km'; },
      window: function (a, b) { return 'de ' + a + ' à ' + b; },
      srcNote: 'La page indique : ',
      exactNote: "Nous confirmons l'heure exacte avec la réservation.",
      confirm: "Vous recevez l'heure de prise en charge par WhatsApp la veille.",
      confirmShort: 'avec la confirmation',
      wish: 'à votre convenance',
      wishNote: "Nous convenons de l'heure de prise en charge lors de la réservation, le matin ou l'après-midi selon ce qui vous convient.",
      wishNoteLong: "Nous convenons de l'heure de prise en charge lors de la réservation.",
      notServed: function (p) { return "Depuis " + p + ", nous ne prenons pas en charge cette excursion."; },
      notServedHelp: "Écrivez-nous quand même : nous vérifions si c'est possible.",
      cta: 'Ouvrir le formulaire avec ces informations',
      ctaTour: "Vers l'excursion avec ces informations",
      pay: 'Paiement sur place, aucun acompte.',
      note: "Prix comme sur la page, confirmés avec la réservation. L'heure de prise en charge dépend de la route.",
      months: ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],
      sunsetNote: function (month, ss) { return "Coucher du soleil en " + month + " vers " + ss + ", départ deux heures avant. C'est ce que décrit la page de l'excursion. L'heure de prise en charge dépend de la route, l'heure exacte figure dans la confirmation."; },
      baseOther: function (src, base, area) { return "La page indique : « " + src + " » Cela vaut pour " + base + ". Depuis " + area + ", le temps de trajet s'ajoute. Nous confirmons l'heure exacte avec la réservation."; },
      choose: 'Choisissez un hôtel ou une station.'
    },
    hu: {
      h: 'Ár és felvételi idő a szállodádhoz',
      lead: 'Válaszd ki a szállodát, és megkapod a csoportod árát, valamint azt, hogyan zajlik a felvétel. Kérés nélkül.',
      place: 'A szállodád vagy az üdülőhely',
      placePh: 'Írd be a szálloda nevét, pl. Sunrise Royal Makadi',
      tour: 'Túra',
      adults: 'Felnőttek',
      kid05: 'Gyerekek 0–5 év (ingyenes)',
      kid611: 'Gyerekek 6–11 év (fél ár)',
      total: 'Ár',
      dec: ',',
      colon: ': ',
      perUnit: { boot: 'hajónként', fahrzeug: 'járművenként', gruppe: 'csoportonként' },
      adultPart: function (n, price) { return n + ' × ' + price + ' €'; },
      kidPart: function (n, price) { return n + ' gyerek 6–11 × ' + price + ' €'; },
      kidFree: function (n) { return n + ' gyerek 0–5 ingyenes'; },
      kidAsk: 'Gyerekár kérésre',
      pickup: 'Felvétel',
      pickupTime: 'Felvétel ideje',
      prevday: '(az előző este)',
      pickupIncluded: 'a szállodánál, benne van az árban',
      drive: 'Út a hajóhoz',
      driveMin: function (m) { return 'körülbelül ' + m + ' perc'; },
      driveKm: function (k) { return 'körülbelül ' + k + ' km'; },
      window: function (a, b) { return a + ' és ' + b + ' között'; },
      srcNote: 'Az oldalon ez áll: ',
      exactNote: 'A pontos felvételi időt a foglalással együtt visszaigazoljuk.',
      confirm: 'A felvételi időt egy nappal korábban WhatsAppon kapod meg.',
      confirmShort: 'a visszaigazolással',
      wish: 'egyeztetés szerint',
      wishNote: 'A felvétel időpontját a foglalásnál egyeztetjük, reggel vagy délután, ahogy neked megfelel.',
      wishNoteLong: 'A felvétel időpontját a foglalásnál egyeztetjük.',
      notServed: function (p) { return p + ' helyről ezt a túrát nem vesszük fel.'; },
      notServedHelp: 'Írj nekünk így is: megnézzük, megoldható-e.',
      cta: 'Űrlap megnyitása ezekkel az adatokkal',
      ctaTour: 'A túrához ezekkel az adatokkal',
      pay: 'Fizetés a helyszínen, előleg nélkül.',
      note: 'Árak az oldalon látható módon, a foglalással visszaigazolva. A felvétel ideje az útvonaltól függ.',
      months: ['januárban','februárban','márciusban','áprilisban','májusban','júniusban','júliusban','augusztusban','szeptemberben','októberben','novemberben','decemberben'],
      sunsetNote: function (month, ss) { return month + ' a naplemente ' + ss + ' körül van, a start két órával előtte. Így írja le a túra oldala. A felvétel ideje az útvonaltól függ, a pontos idő a visszaigazolásban van.'; },
      baseOther: function (src, base, area) { return 'Az oldalon ez áll: „' + src + '” Ez a következőre vonatkozik: ' + base + '. Innen indulva: ' + area + ', ehhez jön a menetidő. A pontos felvételi időt a foglalással együtt visszaigazoljuk.'; },
      choose: 'Válassz szállodát vagy helyet.'
    },
    sv: {
      h: 'Pris och upphämtningstid för ditt hotell',
      lead: 'Välj hotell, sedan ser du priset för ditt sällskap och hur upphämtningen går till. Utan förfrågan.',
      place: 'Ditt hotell eller område',
      placePh: 'Skriv hotellets namn, t.ex. Sunrise Royal Makadi',
      tour: 'Utflykt',
      adults: 'Vuxna',
      kid05: 'Barn 0–5 år (gratis)',
      kid611: 'Barn 6–11 år (halva priset)',
      total: 'Pris',
      dec: ',',
      colon: ': ',
      perUnit: { boot: 'per båt', fahrzeug: 'per fordon', gruppe: 'per grupp' },
      adultPart: function (n, price) { return n + ' × ' + price + ' €'; },
      kidPart: function (n, price) { return n + ' barn 6–11 × ' + price + ' €'; },
      kidFree: function (n) { return n + ' barn 0–5 gratis'; },
      kidAsk: 'Barnpris på förfrågan',
      pickup: 'Upphämtning',
      pickupTime: 'Upphämtningstid',
      prevday: '(kvällen innan)',
      pickupIncluded: 'vid hotellet, ingår i priset',
      drive: 'Resa till båten',
      driveMin: function (m) { return 'cirka ' + m + ' minuter'; },
      driveKm: function (k) { return 'cirka ' + k + ' km'; },
      window: function (a, b) { return a + ' till ' + b; },
      srcNote: 'Sidan säger: ',
      exactNote: 'Den exakta upphämtningstiden bekräftar vi med bokningen.',
      confirm: 'Du får upphämtningstiden bekräftad via WhatsApp dagen innan.',
      confirmShort: 'med bekräftelsen',
      wish: 'enligt överenskommelse',
      wishNote: 'Vi kommer överens om upphämtningstiden vid bokningen, morgon eller eftermiddag som passar dig.',
      wishNoteLong: 'Vi kommer överens om upphämtningstiden vid bokningen.',
      notServed: function (p) { return 'Från ' + p + ' hämtar vi inte upp till den här utflykten.'; },
      notServedHelp: 'Skriv till oss ändå: vi kollar om det går.',
      cta: 'Öppna formuläret med dessa uppgifter',
      ctaTour: 'Till utflykten med dessa uppgifter',
      pay: 'Betalning på plats, ingen förskottsbetalning.',
      note: 'Priser som på sidan, bekräftas med bokningen. Upphämtningstiden beror på rutten.',
      months: ['januari','februari','mars','april','maj','juni','juli','augusti','september','oktober','november','december'],
      sunsetNote: function (month, ss) { return 'Solnedgång i ' + month + ' omkring ' + ss + ', start två timmar före. Så beskriver utflyktssidan det. Upphämtningstiden beror på rutten, den exakta tiden står i bekräftelsen.'; },
      baseOther: function (src, base, area) { return 'Sidan säger: "' + src + '" Det gäller ' + base + '. Från ' + area + ' tillkommer restiden. Den exakta upphämtningstiden bekräftar vi med bokningen.'; },
      choose: 'Välj hotell eller område.'
    },
    nl: {
      h: 'Prijs en ophaaltijd voor jouw hotel',
      lead: 'Kies je hotel, dan zie je de prijs voor je gezelschap en hoe het ophalen gaat. Zonder aanvraag.',
      place: 'Je hotel of vakantieplaats',
      placePh: 'Typ de hotelnaam, bijv. Sunrise Royal Makadi',
      tour: 'Excursie',
      adults: 'Volwassenen',
      kid05: 'Kinderen 0–5 jaar (gratis)',
      kid611: 'Kinderen 6–11 jaar (halve prijs)',
      total: 'Prijs',
      dec: ',',
      colon: ': ',
      perUnit: { boot: 'per boot', fahrzeug: 'per voertuig', gruppe: 'per groep' },
      adultPart: function (n, price) { return n + ' × ' + price + ' €'; },
      kidPart: function (n, price) { return n + (n > 1 ? ' kinderen' : ' kind') + ' 6–11 × ' + price + ' €'; },
      kidFree: function (n) { return n + (n > 1 ? ' kinderen' : ' kind') + ' 0–5 gratis'; },
      kidAsk: 'Kinderprijs op aanvraag',
      pickup: 'Ophalen',
      pickupTime: 'Ophaaltijd',
      prevday: '(de avond ervoor)',
      pickupIncluded: 'bij het hotel, inbegrepen in de prijs',
      drive: 'Rit naar de boot',
      driveMin: function (m) { return 'ongeveer ' + m + ' minuten'; },
      driveKm: function (k) { return 'ongeveer ' + k + ' km'; },
      window: function (a, b) { return a + ' tot ' + b; },
      srcNote: 'Op de pagina staat: ',
      exactNote: 'De exacte ophaaltijd bevestigen we met de boeking.',
      confirm: 'Je krijgt de ophaaltijd een dag van tevoren via WhatsApp bevestigd.',
      confirmShort: 'met de bevestiging',
      wish: 'naar wens',
      wishNote: "We stemmen de ophaaltijd af bij de boeking, 's ochtends of 's middags zoals het jou past.",
      wishNoteLong: 'We stemmen de ophaaltijd af bij de boeking.',
      notServed: function (p) { return 'Vanuit ' + p + ' halen we niet op voor deze excursie.'; },
      notServedHelp: 'Schrijf ons toch: we kijken of het kan.',
      cta: 'Formulier openen met deze gegevens',
      ctaTour: 'Naar de excursie met deze gegevens',
      pay: 'Betalen ter plaatse, geen vooruitbetaling.',
      note: 'Prijzen zoals op de pagina, bevestigd met de boeking. De ophaaltijd hangt van de route af.',
      months: ['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december'],
      sunsetNote: function (month, ss) { return 'Zonsondergang in ' + month + ' rond ' + ss + ', start twee uur daarvoor. Zo beschrijft de excursiepagina het. De ophaaltijd hangt van de route af, de exacte tijd staat in de bevestiging.'; },
      baseOther: function (src, base, area) { return 'Op de pagina staat: "' + src + '" Dat geldt voor ' + base + '. Vanaf ' + area + ' komt de reistijd erbij. De exacte ophaaltijd bevestigen we met de boeking.'; },
      choose: 'Kies een hotel of plaats.'
    },
    pl: {
      h: 'Cena i godzina odbioru dla Twojego hotelu',
      lead: 'Wybierz hotel, a zobaczysz cenę dla swojej grupy i jak wygląda odbiór. Bez wysyłania zapytania.',
      place: 'Twój hotel lub miejscowość',
      placePh: 'Wpisz nazwę hotelu, np. Sunrise Royal Makadi',
      tour: 'Wycieczka',
      adults: 'Dorośli',
      kid05: 'Dzieci 0–5 lat (bezpłatnie)',
      kid611: 'Dzieci 6–11 lat (pół ceny)',
      total: 'Cena',
      dec: ',',
      colon: ': ',
      perUnit: { boot: 'za łódź', fahrzeug: 'za pojazd', gruppe: 'za grupę' },
      adultPart: function (n, price) { return n + ' × ' + price + ' €'; },
      kidPart: function (n, price) { return n + (n === 1 ? ' dziecko' : ' dzieci') + ' 6–11 × ' + price + ' €'; },
      kidFree: function (n) { return n + (n === 1 ? ' dziecko' : ' dzieci') + ' 0–5 lat bezpłatnie'; },
      kidAsk: 'Cena dla dzieci na zapytanie',
      pickup: 'Odbiór',
      pickupTime: 'Godzina odbioru',
      prevday: '(wieczorem dzień wcześniej)',
      pickupIncluded: 'przy hotelu, w cenie',
      drive: 'Dojazd do łodzi',
      driveMin: function (m) { return 'około ' + m + ' minut'; },
      driveKm: function (k) { return 'około ' + k + ' km'; },
      window: function (a, b) { return 'od ' + a + ' do ' + b; },
      srcNote: 'Strona podaje: ',
      exactNote: 'Dokładną godzinę odbioru potwierdzamy przy rezerwacji.',
      confirm: 'Godzinę odbioru potwierdzamy na WhatsApp dzień wcześniej.',
      confirmShort: 'z potwierdzeniem',
      wish: 'na życzenie',
      wishNote: 'Godzinę odbioru ustalamy przy rezerwacji, rano lub po południu, jak Ci pasuje.',
      wishNoteLong: 'Godzinę odbioru ustalamy przy rezerwacji.',
      notServed: function (p) { return 'Z ' + p + ' nie odbieramy na tę wycieczkę.'; },
      notServedHelp: 'Napisz do nas mimo to: sprawdzimy, czy da się to zrobić.',
      cta: 'Otwórz formularz z tymi danymi',
      ctaTour: 'Do wycieczki z tymi danymi',
      pay: 'Płatność na miejscu, bez zaliczki.',
      note: 'Ceny jak na stronie, potwierdzane przy rezerwacji. Godzina odbioru zależy od trasy.',
      months: ['styczniu','lutym','marcu','kwietniu','maju','czerwcu','lipcu','sierpniu','wrześniu','październiku','listopadzie','grudniu'],
      sunsetNote: function (month, ss) { return 'Zachód słońca w ' + month + ' około ' + ss + ', start dwie godziny wcześniej. Tak opisuje to strona wycieczki. Godzina odbioru zależy od trasy, dokładna godzina jest w potwierdzeniu.'; },
      baseOther: function (src, base, area) { return 'Strona podaje: „' + src + '” Dotyczy to ' + base + '. Z ' + area + ' dochodzi czas dojazdu. Dokładną godzinę odbioru potwierdzamy przy rezerwacji.'; },
      choose: 'Wybierz hotel lub miejscowość.'
    },
    ro: {
      h: 'Preț și ora de preluare pentru hotelul dumneavoastră',
      lead: 'Alegeți hotelul, apoi vedeți prețul pentru grupul dumneavoastră și cum se face preluarea. Fără cerere prealabilă.',
      place: 'Hotelul sau stațiunea dumneavoastră',
      placePh: 'Scrieți numele hotelului, de ex. Sunrise Royal Makadi',
      tour: 'Excursie',
      adults: 'Adulți',
      kid05: 'Copii 0–5 ani (gratuit)',
      kid611: 'Copii 6–11 ani (jumătate de preț)',
      total: 'Preț',
      dec: ',',
      colon: ': ',
      perUnit: { boot: 'pe barcă', fahrzeug: 'pe vehicul', gruppe: 'pe grup' },
      adultPart: function (n, price) { return n + ' × ' + price + ' €'; },
      kidPart: function (n, price) { return (n === 1 ? '1 copil' : n + ' copii') + ' 6–11 × ' + price + ' €'; },
      kidFree: function (n) { return (n === 1 ? '1 copil' : n + ' copii') + ' 0–5 gratuit'; },
      kidAsk: 'Preț pentru copii la cerere',
      pickup: 'Preluare',
      pickupTime: 'Ora de preluare',
      prevday: '(cu o seară înainte)',
      pickupIncluded: 'la hotel, inclusă în preț',
      drive: 'Drumul până la barcă',
      driveMin: function (m) { return 'aproximativ ' + m + ' minute'; },
      driveKm: function (k) { return 'aproximativ ' + k + ' km'; },
      window: function (a, b) { return 'între ' + a + ' și ' + b; },
      srcNote: 'Pagina spune: ',
      exactNote: 'Ora exactă de preluare o confirmăm la rezervare.',
      confirm: 'Ora de preluare o primiți pe WhatsApp cu o zi înainte.',
      confirmShort: 'cu confirmarea',
      wish: 'la cerere',
      wishNote: 'Stabilim ora de preluare la rezervare, dimineața sau după-amiaza, cum vă convine.',
      wishNoteLong: 'Stabilim ora de preluare la rezervare.',
      notServed: function (p) { return 'Din ' + p + ' nu facem preluare pentru această excursie.'; },
      notServedHelp: 'Scrieți-ne totuși: verificăm dacă se poate.',
      cta: 'Deschide formularul cu aceste date',
      ctaTour: 'Spre excursie cu aceste date',
      pay: 'Plata la fața locului, fără avans.',
      note: 'Prețuri ca pe pagină, confirmate la rezervare. Ora de preluare depinde de traseu.',
      months: ['ianuarie','februarie','martie','aprilie','mai','iunie','iulie','august','septembrie','octombrie','noiembrie','decembrie'],
      sunsetNote: function (month, ss) { return 'Apusul în ' + month + ' în jurul orei ' + ss + ', start cu două ore înainte. Așa descrie pagina excursiei. Ora de preluare depinde de traseu, ora exactă este în confirmare.'; },
      baseOther: function (src, base, area) { return 'Pagina spune: „' + src + '” Acest lucru este valabil pentru ' + base + '. De la ' + area + ' se adaugă timpul de drum. Ora exactă de preluare o confirmăm la rezervare.'; },
      choose: 'Alegeți un hotel sau o stațiune.'
    }
  };

  var LANGS = ['de', 'en', 'fr', 'hu', 'sv', 'nl', 'pl', 'ro'];
  function detectLang() {
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase().slice(0, 2);
    if (L[l]) return l;
    var seg = location.pathname.split('/')[1];
    if (L[seg]) return seg;
    return 'de';
  }
  var lang = detectLang();
  var T = L[lang] || L.de;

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
    var s = (Math.round(v * 100) / 100).toFixed(2);
    if (T.dec === '.') { return s.replace(/\.00$/, ''); }
    return s.replace('.', ',').replace(/,00$/, '');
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
  function deKey(path) {
    if (!DATA || !DATA.alt) return null;
    if (DATA.tours[path]) return path;
    var map = DATA.alt[lang];
    if (map && map[path]) return map[path];
    return null;
  }
  function currentTour() {
    if (!DATA) return null;
    var k = deKey(state.tourKey);
    if (k && DATA.tours[k]) return DATA.tours[k];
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
      parts.push(T.adultPart(state.adults, euro(p)));
      if (state.k611 > 0 && tour.kid) {
        var half = tour.kid.halfPrice != null ? tour.kid.halfPrice : p / 2;
        sum += state.k611 * half;
        parts.push(T.kidPart(state.k611, euro(half)));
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
          note: T.sunsetNote(T.months[mth - 1], ss),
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
      if (drive) pickupLine.drive = T.drive + T.colon + drive;
      if (w && w.area && w.area !== place.area && DATA.areas[w.area]) {
        pickupLine.note = T.baseOther(w.src, DATA.areas[w.area], areaName);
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
