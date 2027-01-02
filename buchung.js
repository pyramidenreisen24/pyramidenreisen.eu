/* Buchungsanfrage: rechnet den Endpreis aus den Preisen der Seite, nimmt die
   Anfrage auf und zeigt eine Bestaetigung mit Referenznummer. Es wird nichts
   gebucht und nichts online bezahlt: die Anfrage ist eine Anfrage, die
   Bestaetigung kommt von uns, gezahlt wird vor Ort.
   Zustellung: BOOKING_CONFIG.endpoint. Ist dort eine Adresse eingetragen, geht
   die Anfrage per POST als JSON dorthin. Ist das Feld leer, wird die Anfrage
   im Browser zusammengestellt und mit E-Mail (erster Weg) oder WhatsApp
   (zweiter Weg) abgeschickt. Es ist kein Schluessel und kein Konto noetig.
   Sprache kommt aus <html lang>, WhatsApp-Nummer je Sprachgruppe. */
(function () {
  'use strict';
  var BOOKING_CONFIG = {
    endpoint: 'https://script.google.com/macros/s/AKfycbworIeaiugfF7axkGXqtnCJt8tD2bezndL_O7jEF0eeDjfzy-5GKZROAL3zJjA2B8G7zw/exec',
    email: 'info@pyramidenreisen.eu',  /* erste Zustellung, wenn kein endpoint gesetzt ist */
    whatsapp: true                         /* WhatsApp als zweiter Weg anbieten */
  };
  window.BOOKING_CONFIG = BOOKING_CONFIG;

  var T = {
    de: { wa: '201026134719', dec: ',', priv: '/datenschutz.html',
      ask: 'Preis auf Anfrage.', group: 'Gruppe ab 6 Personen: Preis auf Anfrage, wir nennen ihn mit der Bestätigung.',
            fzg: 'Fahrzeuge',
      fzgEst: function (sum, n, calc) { return 'Endpreis: ' + (calc || sum) + '. Gezahlt wird vor Ort, jetzt wird nichts berechnet.'; },
      fzgFlat: function (p) { return 'Preis: ab ' + p + ' pro Fahrzeug, unabhängig von der Personenzahl.'; },
boat: function (p) { return 'Preis: ab ' + p + ' pro Boot, unabhängig von der Personenzahl.'; },
      grp: function (p) { return 'Preis: ab ' + p + ' pro Gruppe, unabhängig von der Personenzahl.'; },
      est: function (sum, e, k, kt, calc) { return 'Endpreis: ' + (calc || sum) + '. Gezahlt wird vor Ort, jetzt wird nichts berechnet.'; },
      kid: function (p) { return ', Kinder ' + p + ' pro Kind'; }, kidAsk: ', Kinder auf Anfrage',
      hello: 'Hallo, ich möchte diese Tour anfragen: ', date: 'Datum', adults: 'Erwachsene', children: 'Kinder', hotel: 'Hotel',
      abholort: 'Abholort', kinderalter: 'Alter der Kinder', nachricht: 'Nachricht',
      kidAlter: function (frei, halb, voll, p) { var t = []; if (frei) t.push(frei + (frei === 1 ? ' Kind' : ' Kinder') + ' 0–5 frei'); if (halb) t.push(halb + (halb === 1 ? ' Kind' : ' Kinder') + ' 6–11 zum halben Preis (' + p + ')'); if (voll) t.push(voll + (voll === 1 ? ' Kind' : ' Kinder') + ' ab 12 voll'); return ', ' + t.join(', '); },
            kidFehlt: ', Kinder noch nicht eingerechnet – bitte Alter angeben',
stufe: 'Kinder: 0–5 Jahre frei, 6–11 Jahre halber Preis, ab 12 Jahren voller Preis.',
      name: 'Name', phone: 'Telefon oder WhatsApp', mail: 'E-Mail', send: 'Anfrage senden', oder: 'oder',
      groupYes: 'Gruppe ab 6 Personen: ja', confirm: 'Bitte bestätigen Sie mir Abholzeit, Preis und eventuelle Rabatte für mein Datum.',
      chat: 'Preis und eventuelle Rabatte für Ihr Datum bestätigen wir im Chat – je nach Tag und Verfügbarkeit.',
      okTitleSent: 'Ihre Anfrage ist eingegangen', okSent: 'Ihre Anfrage ist bei uns eingegangen. Wir antworten per E-Mail oder WhatsApp.', zusage: 'Wir bestätigen per WhatsApp innerhalb von {h} Stunden, täglich von {v} bis {b} Uhr.', zusageNacht: 'Wir bestätigen per WhatsApp bis {n} Uhr morgens.', okNotSent: 'Die Anfrage wurde nicht automatisch gesendet. Bitte senden Sie sie mit einem der beiden Wege ab.',
      okTitle: 'Ihre Anfrage ist vorbereitet', ref: 'Ihre Anfragenummer',
      quelle: 'Quelle',
      okNote: 'Das ist eine Anfrage, keine Buchung. Wir bestätigen Ihnen Abholzeit und Preis.',
      okHelp: 'Bitte senden Sie die Anfrage mit einem der beiden Wege ab. Unsere Antwort kommt per E-Mail oder WhatsApp.',
      sendMail: 'Per E-Mail senden', sendWa: 'Per WhatsApp senden',
      pay: 'Zahlung vor Ort in bar, Euro oder Ägyptische Pfund. Keine Vorauszahlung.',
      privacy: 'Ihre Angaben verwenden wir nur für diese Anfrage.', privacyLink: 'Datenschutz',
      err: 'Das hat nicht geklappt. Bitte senden Sie die Anfrage per E-Mail oder WhatsApp.',
      dateOpen: 'noch offen – wird bei der Bestätigung abgestimmt', phoneBeispiel: 'Ihre Nummer mit Ländervorwahl', phoneNote: 'Bitte mit Ländervorwahl. Wir bestätigen per WhatsApp, keine Vorauszahlung.', phoneFehlt: 'Bitte geben Sie eine Telefonnummer mit Ländervorwahl an.', subject: 'Buchungsanfrage ' },
    en: { wa: '201281758065', dec: '.', priv: '/en/privacy.html',
      ask: 'Price on request.', group: 'Group of 6 or more: price on request, we will quote it with the confirmation.',
            fzg: 'Vehicles',
      fzgEst: function (sum, n, calc) { return 'Final price: ' + (calc || sum) + '. You pay on site after the trip, nothing is charged now.'; },
      fzgFlat: function (p) { return 'Price: from ' + p + ' per vehicle, whatever the number of guests.'; },
boat: function (p) { return 'Price: from ' + p + ' per boat, whatever the number of guests.'; },
      grp: function (p) { return 'Price: from ' + p + ' per group, whatever the number of guests.'; },
      est: function (sum, e, k, kt, calc) { return 'Final price: ' + (calc || sum) + '. You pay on site after the trip, nothing is charged now.'; },
            kidAlter: function (frei, halb, voll, p) { var t = []; if (frei) t.push(frei + (frei === 1 ? ' child' : ' children') + ' 0–5 free'); if (halb) t.push(halb + (halb === 1 ? ' child' : ' children') + ' 6–11 half price (' + p + ')'); if (voll) t.push(voll + (voll === 1 ? ' child' : ' children') + ' from 12 full'); return ', ' + t.join(', '); },
            kidFehlt: ', children not included yet – please give their ages',
stufe: 'Children: 0–5 free, 6–11 half price, from 12 full price.',
kid: function (p) { return ', children ' + p + ' each'; }, kidAsk: ', children on request',
      hello: 'Hello, I would like to request this tour: ', date: 'Date', adults: 'Adults', children: 'Children', abholort: 'Pickup', hotel: 'Hotel',
      name: 'Name', phone: 'Phone or WhatsApp', mail: 'Email', send: 'Send request', oder: 'or',
      groupYes: 'Group of 6 or more: yes', confirm: 'Please confirm the pickup time, the price and any discount for my date.',
      chat: 'We confirm the price and any discount for your date in the chat – it depends on the day and on availability.',
      okTitleSent: 'Your request has arrived', okSent: 'Your request has reached us. We reply by email or WhatsApp.', zusage: 'We confirm by WhatsApp within {h} hours, daily from {v} am to {b} pm.', zusageNacht: 'We confirm by WhatsApp by {n} am.', okNotSent: 'The request was not sent automatically. Please send it one of these two ways.',
      okTitle: 'Your request is ready', ref: 'Your request number',
      quelle: 'Source',
      okNote: 'This is a request, not a booking. We confirm the pickup time and the price.',
      okHelp: 'Please send the request one of these two ways. We reply by email or WhatsApp.',
      sendMail: 'Send by email', sendWa: 'Send by WhatsApp',
      pay: 'Payment on site in cash, euro or Egyptian pounds. No prepayment.',
      privacy: 'We use your details only for this request.', privacyLink: 'Privacy',
      err: 'That did not work. Please send the request by email or WhatsApp.',
      dateOpen: 'still open – agreed with the confirmation', phoneBeispiel: 'Your number with country code', phoneNote: 'Please include the country code. We confirm by WhatsApp, no prepayment.', phoneFehlt: 'Please enter a phone number with country code.', subject: 'Booking request ' },
    ro: { wa: '201281758065', dec: ',', priv: '/en/privacy.html',
      ask: 'Preț la cerere.', group: 'Grup de la 6 persoane: preț la cerere, îl comunicăm odată cu confirmarea.',
            fzg: 'Vehicule',
      fzgEst: function (sum, n, calc) { return 'Preț final: ' + (calc || sum) + '. Plata se face la fața locului, acum nu se percepe nimic.'; },
      fzgFlat: function (p) { return 'Preț: de la ' + p + ' pe vehicul, indiferent de numărul de persoane.'; },
boat: function (p) { return 'Preț: de la ' + p + ' pe barcă, indiferent de numărul de persoane.'; },
      grp: function (p) { return 'Preț: de la ' + p + ' pe grup, indiferent de numărul de persoane.'; },
      est: function (sum, e, k, kt, calc) { return 'Preț final: ' + (calc || sum) + '. Plata se face la fața locului, acum nu se percepe nimic.'; },
            kidAlter: function (frei, halb, voll, p) { var t = []; if (frei) t.push(frei + (frei === 1 ? ' copil' : ' copii') + ' 0–5 gratuit'); if (halb) t.push(halb + (halb === 1 ? ' copil' : ' copii') + ' 6–11 jumătate de preț (' + p + ')'); if (voll) t.push(voll + (voll === 1 ? ' copil' : ' copii') + ' de la 12 preț întreg'); return ', ' + t.join(', '); },
            kidFehlt: ', copiii nu sunt încă incluși – vă rugăm să indicați vârsta',
stufe: 'Copii: 0–5 ani gratuit, 6–11 ani jumătate de preț, de la 12 ani preț întreg.',
kid: function (p) { return ', copii ' + p + ' de copil'; }, kidAsk: ', copii la cerere',
      hello: 'Bună ziua, aș dori să solicit această excursie: ', date: 'Data', adults: 'Adulți', children: 'Copii', abholort: 'Loc de preluare', hotel: 'Hotel',
      name: 'Nume', phone: 'Telefon sau WhatsApp', mail: 'E-mail', send: 'Trimiteți cererea', oder: 'sau',
      groupYes: 'Grup de la 6 persoane: da', confirm: 'Vă rog să-mi confirmați ora de preluare, prețul și eventualele reduceri pentru data mea.',
      chat: 'Prețul și eventualele reduceri pentru data dumneavoastră le confirmăm în chat – în funcție de zi și de disponibilitate.',
      okTitleSent: 'Cererea dumneavoastră a ajuns', okSent: 'Cererea dumneavoastră a ajuns la noi. Vă răspundem prin e-mail sau WhatsApp.', zusage: 'Confirmăm pe WhatsApp în termen de {h} ore, zilnic între {v} și {b}.', zusageNacht: 'Confirmăm pe WhatsApp până la ora {n} dimineața.', okNotSent: 'Cererea nu a fost trimisă automat. Vă rugăm să o trimiteți pe una dintre cele două căi.',
      okTitle: 'Cererea dumneavoastră este pregătită', ref: 'Numărul cererii',
      quelle: 'Sursă',
      okNote: 'Este o cerere, nu o rezervare. Vă confirmăm ora de preluare și prețul.',
      okHelp: 'Vă rugăm să trimiteți cererea pe una dintre cele două căi. Răspunsul nostru vine prin e-mail sau WhatsApp.',
      sendMail: 'Trimiteți prin e-mail', sendWa: 'Trimiteți prin WhatsApp',
      pay: 'Plata la fața locului, în numerar, euro sau lire egiptene. Fără avans.',
      privacy: 'Folosim datele dumneavoastră doar pentru această cerere.', privacyLink: 'Confidențialitate',
      err: 'Nu a funcționat. Vă rugăm să trimiteți cererea prin e-mail sau WhatsApp.',
      dateOpen: 'încă nedecisă – se stabilește la confirmare', phoneBeispiel: 'Numărul dumneavoastră cu prefix', phoneNote: 'Vă rugăm cu prefix. Confirmăm prin WhatsApp, fără avans.', phoneFehlt: 'Vă rugăm să introduceți un număr cu prefix.', subject: 'Cerere de rezervare ' },
    fr: { wa: '201281758065', dec: ',', priv: '/en/privacy.html',
      ask: 'Prix sur demande.', group: 'Groupe de 6 personnes ou plus : prix sur demande, nous le communiquons avec la confirmation.',
            fzg: 'Véhicules',
      fzgEst: function (sum, n, calc) { return 'Prix estimé : ' + (calc || sum) + '. Le paiement se fait sur place, rien n’est débité maintenant.'; },
      fzgFlat: function (p) { return 'Prix : à partir de ' + p + ' par véhicule, quel que soit le nombre de personnes.'; },
boat: function (p) { return 'Prix : à partir de ' + p + ' par bateau, quel que soit le nombre de personnes.'; },
      grp: function (p) { return 'Prix : à partir de ' + p + ' par groupe, quel que soit le nombre de personnes.'; },
      est: function (sum, e, k, kt, calc) { return 'Prix estimé : ' + (calc || sum) + '. Le paiement se fait sur place, rien n\u2019est débité maintenant.'; },
            kidAlter: function (frei, halb, voll, p) { var t = []; if (frei) t.push(frei + (frei === 1 ? ' enfant' : ' enfants') + ' 0–5 gratuit'); if (halb) t.push(halb + (halb === 1 ? ' enfant' : ' enfants') + ' 6–11 demi-tarif (' + p + ')'); if (voll) t.push(voll + (voll === 1 ? ' enfant' : ' enfants') + ' à partir de 12 plein tarif'); return ', ' + t.join(', '); },
            kidFehlt: ', enfants pas encore inclus – merci d’indiquer leur âge',
stufe: 'Enfants : 0–5 ans gratuit, 6–11 ans demi-tarif, à partir de 12 ans plein tarif.',
kid: function (p) { return ', enfants ' + p + ' par enfant'; }, kidAsk: ', enfants sur demande',
      hello: 'Bonjour, je souhaite demander cette excursion : ', date: 'Date', adults: 'Adultes', children: 'Enfants', abholort: 'Prise en charge', hotel: 'Hôtel',
      name: 'Nom', phone: 'Téléphone ou WhatsApp', mail: 'E-mail', send: 'Envoyer la demande', oder: 'ou',
      groupYes: 'Groupe de 6 personnes ou plus : oui', confirm: 'Merci de me confirmer l\u2019heure de prise en charge, le prix et les réductions éventuelles pour ma date.',
      chat: 'Nous confirmons le prix et les réductions éventuelles pour votre date dans la conversation – selon le jour et les disponibilités.',
      okTitleSent: 'Votre demande est arrivée', okSent: 'Votre demande nous est parvenue. Nous répondons par e-mail ou WhatsApp.', zusage: 'Nous confirmons par WhatsApp dans les {h} heures, tous les jours de {v} h à {b} h.', zusageNacht: 'Nous confirmons par WhatsApp avant {n} h du matin.', okNotSent: 'La demande n\u2019a pas été envoyée automatiquement. Merci de l\u2019envoyer par l\u2019un de ces deux moyens.',
      okTitle: 'Votre demande est prête', ref: 'Votre numéro de demande',
      quelle: 'Source',
      okNote: 'Il s\u2019agit d\u2019une demande, pas d\u2019une réservation. Nous vous confirmons l\u2019heure de prise en charge et le prix.',
      okHelp: 'Merci d\u2019envoyer la demande par l\u2019un de ces deux moyens. Notre réponse arrive par e-mail ou WhatsApp.',
      sendMail: 'Envoyer par e-mail', sendWa: 'Envoyer par WhatsApp',
      pay: 'Paiement sur place en espèces, en euros ou en livres égyptiennes. Aucun acompte.',
      privacy: 'Nous utilisons vos données uniquement pour cette demande.', privacyLink: 'Confidentialité',
      err: 'Cela n\u2019a pas fonctionné. Merci d\u2019envoyer la demande par e-mail ou WhatsApp.',
      dateOpen: 'encore ouverte – fixée avec la confirmation', phoneBeispiel: 'Votre numéro avec indicatif', phoneNote: 'Merci d’indiquer l’indicatif. Nous confirmons par WhatsApp, aucun acompte.', phoneFehlt: 'Merci d’indiquer un numéro avec indicatif.', subject: 'Demande de réservation ' },
    hu: { wa: '201281758065', dec: ',', priv: '/en/privacy.html',
      ask: 'Ár kérésre.', group: '6 fős vagy nagyobb csoport: ár kérésre, a visszaigazolással együtt küldjük.',
            fzg: 'Járművek',
      fzgEst: function (sum, n, calc) { return 'Végleges ár: ' + (calc || sum) + '. Fizetés a helyszínen, most nem terhelünk semmit.'; },
      fzgFlat: function (p) { return 'Ár: ' + p + '-tól járművenként, a létszámtól függetlenül.'; },
boat: function (p) { return 'Ár: ' + p + '-tól hajónként, a létszámtól függetlenül.'; },
      grp: function (p) { return 'Ár: ' + p + '-tól csoportonként, a létszámtól függetlenül.'; },
      est: function (sum, e, k, kt, calc) { return 'Végleges ár: ' + (calc || sum) + '. Fizetés a helyszínen, most nem terhelünk semmit.'; },
            kidAlter: function (frei, halb, voll, p) { var t = []; if (frei) t.push(frei + ' gyerek 0–5 ingyenes'); if (halb) t.push(halb + ' gyerek 6–11 fél ár (' + p + ')'); if (voll) t.push(voll + ' gyerek 12 évtől teljes ár'); return ', ' + t.join(', '); },
            kidFehlt: ', a gyerekek még nincsenek beszámítva – kérjük, adja meg az életkorukat',
stufe: 'Gyerekek: 0–5 év ingyenes, 6–11 év fél ár, 12 évtől teljes ár.',
kid: function (p) { return ', gyerek ' + p + ' gyerekenként'; }, kidAsk: ', gyerekek kérésre',
      hello: 'Jó napot, szeretném megkérdezni ezt a túrát: ', date: 'Dátum', adults: 'Felnőttek', children: 'Gyerekek', abholort: 'Felvételi hely', hotel: 'Szálloda',
      name: 'Név', phone: 'Telefon vagy WhatsApp', mail: 'E-mail', send: 'Kérés elküldése', oder: 'vagy',
      groupYes: '6 fős vagy nagyobb csoport: igen', confirm: 'Kérem, erősítse meg a felvétel idejét, az árat és az esetleges kedvezményt a dátumomra.',
      chat: 'Az árat és az esetleges kedvezményt a dátumára a chatben erősítjük meg – a nap és a szabad helyek függvényében.',
      okTitleSent: 'Kérése megérkezett', okSent: 'Kérése megérkezett hozzánk. E-mailben vagy WhatsAppon válaszolunk.', zusage: 'WhatsAppon {h} órán belül visszaigazoljuk, naponta {v} és {b} óra között.', zusageNacht: 'WhatsAppon reggel {n} óráig visszaigazoljuk.', okNotSent: 'A kérés nem ment el automatikusan. Kérjük, küldje el a két mód valamelyikén.',
      okTitle: 'A kérése elkészült', ref: 'Kérésazonosítója',
      quelle: 'Forrás',
      okNote: 'Ez egy kérés, nem foglalás. A felvétel idejét és az árat visszaigazoljuk.',
      okHelp: 'Kérjük, küldje el a kérést a két mód valamelyikén. Válaszunk e-mailben vagy WhatsAppon érkezik.',
      sendMail: 'Küldés e-mailben', sendWa: 'Küldés WhatsAppon',
      pay: 'Fizetés a helyszínen készpénzben, euróban vagy egyiptomi fontban. Előleg nélkül.',
      privacy: 'Adatait csak erre a kérésre használjuk.', privacyLink: 'Adatvédelem',
      err: 'Nem sikerült. Kérjük, küldje el a kérést e-mailben vagy WhatsAppon.',
      dateOpen: 'még nincs – a visszaigazolással egyeztetjük', phoneBeispiel: 'Az Ön száma országhívószámmal', phoneNote: 'Kérjük országhívószámmal. WhatsAppon visszaigazoljuk, előleg nélkül.', phoneFehlt: 'Kérjük, adjon meg egy telefonszámot országhívószámmal.', subject: 'Foglalási kérés ' },
    sv: { wa: '201281758065', dec: ',', priv: '/en/privacy.html',
      ask: 'Pris på förfrågan.', group: 'Grupp från 6 personer: pris på förfrågan, vi anger det med bekräftelsen.',
            fzg: 'Fordon',
      fzgEst: function (sum, n, calc) { return 'Slutpris: ' + (calc || sum) + '. Du betalar på plats, inget debiteras nu.'; },
      fzgFlat: function (p) { return 'Pris: från ' + p + ' per fordon, oavsett antal personer.'; },
boat: function (p) { return 'Pris: från ' + p + ' per båt, oavsett antal personer.'; },
      grp: function (p) { return 'Pris: från ' + p + ' per grupp, oavsett antal personer.'; },
      est: function (sum, e, k, kt, calc) { return 'Slutpris: ' + (calc || sum) + '. Betalning på plats, inget debiteras nu.'; },
            kidAlter: function (frei, halb, voll, p) { var t = []; if (frei) t.push(frei + ' barn 0–5 gratis'); if (halb) t.push(halb + ' barn 6–11 halva priset (' + p + ')'); if (voll) t.push(voll + ' barn från 12 fullt pris'); return ', ' + t.join(', '); },
            kidFehlt: ', barnen är inte inräknade än – ange deras ålder',
stufe: 'Barn: 0–5 år gratis, 6–11 år halva priset, från 12 år fullt pris.',
kid: function (p) { return ', barn ' + p + ' per barn'; }, kidAsk: ', barn på förfrågan',
      hello: 'Hej, jag vill fråga om den här turen: ', date: 'Datum', adults: 'Vuxna', children: 'Barn', abholort: 'Upphämtning', hotel: 'Hotell',
      name: 'Namn', phone: 'Telefon eller WhatsApp', mail: 'E-post', send: 'Skicka förfrågan', oder: 'eller',
      groupYes: 'Grupp från 6 personer: ja', confirm: 'Bekräfta gärna upphämtningstid, pris och eventuell rabatt för mitt datum.',
      chat: 'Priset och eventuell rabatt för ert datum bekräftar vi i chatten – beroende på dag och tillgänglighet.',
      okTitleSent: 'Er förfrågan har kommit in', okSent: 'Er förfrågan har kommit in till oss. Vi svarar via e-post eller WhatsApp.', zusage: 'Vi bekräftar via WhatsApp inom {h} timmar, dagligen {v}–{b}.', zusageNacht: 'Vi bekräftar via WhatsApp före klockan {n} på morgonen.', okNotSent: 'Förfrågan skickades inte automatiskt. Skicka den på något av de två sätten.',
      okTitle: 'Er förfrågan är klar', ref: 'Ert förfråganummer',
      quelle: 'Källa',
      okNote: 'Det är en förfrågan, inte en bokning. Vi bekräftar upphämtningstid och pris.',
      okHelp: 'Skicka förfrågan på något av de två sätten. Vårt svar kommer via e-post eller WhatsApp.',
      sendMail: 'Skicka via e-post', sendWa: 'Skicka via WhatsApp',
      pay: 'Betalning på plats kontant, i euro eller egyptiska pund. Ingen förskottsbetalning.',
      privacy: 'Vi använder era uppgifter endast för denna förfrågan.', privacyLink: 'Dataskydd',
      err: 'Det gick inte. Skicka förfrågan via e-post eller WhatsApp.',
      dateOpen: 'inte klart – kommer överens i bekräftelsen', phoneBeispiel: 'Ditt nummer med landskod', phoneNote: 'Ange landskod. Vi bekräftar via WhatsApp, ingen förskottsbetalning.', phoneFehlt: 'Ange ett telefonnummer med landskod.', subject: 'Bokningsförfrågan ' },
    nl: { wa: '201281758065', dec: ',', priv: '/nl/privacy.html',
      ask: 'Prijs op aanvraag.', group: 'Groep vanaf 6 personen: prijs op aanvraag, we noemen die bij de bevestiging.',
            fzg: 'Voertuigen',
      fzgEst: function (sum, n, calc) { return 'Verwachte prijs: ' + (calc || sum) + '. U betaalt ter plaatse, er wordt nu niets afgeschreven.'; },
      fzgFlat: function (p) { return 'Prijs: vanaf ' + p + ' per voertuig, ongeacht het aantal personen.'; },
boat: function (p) { return 'Prijs: vanaf ' + p + ' per boot, ongeacht het aantal personen.'; },
      grp: function (p) { return 'Prijs: vanaf ' + p + ' per groep, ongeacht het aantal personen.'; },
      est: function (sum, e, k, kt, calc) { return 'Verwachte prijs: ' + (calc || sum) + '. Betalen ter plaatse, nu wordt niets afgeschreven.'; },
            kidAlter: function (frei, halb, voll, p) { var t = []; if (frei) t.push(frei + (frei === 1 ? ' kind' : ' kinderen') + ' 0–5 gratis'); if (halb) t.push(halb + (halb === 1 ? ' kind' : ' kinderen') + ' 6–11 halve prijs (' + p + ')'); if (voll) t.push(voll + (voll === 1 ? ' kind' : ' kinderen') + ' vanaf 12 volle prijs'); return ', ' + t.join(', '); },
            kidFehlt: ', kinderen nog niet meegerekend – geef hun leeftijd op',
stufe: 'Kinderen: 0–5 jaar gratis, 6–11 jaar halve prijs, vanaf 12 jaar volle prijs.',
kid: function (p) { return ', kinderen ' + p + ' per kind'; }, kidAsk: ', kinderen op aanvraag',
      hello: 'Hallo, ik wil deze tour aanvragen: ', date: 'Datum', adults: 'Volwassenen', children: 'Kinderen', abholort: 'Ophaalplaats', hotel: 'Hotel',
      name: 'Naam', phone: 'Telefoon of WhatsApp', mail: 'E-mail', send: 'Aanvraag versturen', oder: 'of',
      groupYes: 'Groep vanaf 6 personen: ja', confirm: 'Bevestig graag de ophaaltijd, de prijs en eventuele korting voor mijn datum.',
      chat: 'De prijs en eventuele korting voor uw datum bevestigen we in de chat – afhankelijk van de dag en de beschikbaarheid.',
      okTitleSent: 'Uw aanvraag is ontvangen', okSent: 'Uw aanvraag is bij ons ontvangen. We antwoorden per e-mail of WhatsApp.', zusage: 'Wij bevestigen via WhatsApp binnen {h} uur, dagelijks van {v} tot {b} uur.', zusageNacht: 'Wij bevestigen via WhatsApp voor {n} uur ’s ochtends.', okNotSent: 'De aanvraag is niet automatisch verstuurd. Verstuur hem via een van deze twee wegen.',
      okTitle: 'Uw aanvraag is klaar', ref: 'Uw aanvraagnummer',
      quelle: 'Bron',
      okNote: 'Dit is een aanvraag, geen boeking. We bevestigen de ophaaltijd en de prijs.',
      okHelp: 'Verstuur de aanvraag via een van deze twee wegen. Ons antwoord komt per e-mail of WhatsApp.',
      sendMail: 'Per e-mail versturen', sendWa: 'Per WhatsApp versturen',
      pay: 'Betaling ter plaatse contant, in euro of Egyptische pond. Geen vooruitbetaling.',
      privacy: 'We gebruiken uw gegevens alleen voor deze aanvraag.', privacyLink: 'Privacy',
      err: 'Dat lukte niet. Verstuur de aanvraag per e-mail of WhatsApp.',
      dateOpen: 'nog open – stemmen we af bij de bevestiging', phoneBeispiel: 'Uw nummer met landcode', phoneNote: 'Graag met landcode. We bevestigen via WhatsApp, geen vooruitbetaling.', phoneFehlt: 'Vul een telefoonnummer met landcode in.', subject: 'Boekingsaanvraag ' },
    pl: { wa: '201281758065', dec: ',', priv: '/en/privacy.html',
      ask: 'Cena na zapytanie.', group: 'Grupa od 6 osób: cena na zapytanie, podamy ją przy potwierdzeniu.',
            fzg: 'Pojazdy',
      fzgEst: function (sum, n, calc) { return 'Przewidywana cena: ' + (calc || sum) + '. Płatność na miejscu, teraz nic nie jest pobierane.'; },
      fzgFlat: function (p) { return 'Cena: od ' + p + ' za pojazd, niezależnie od liczby osób.'; },
boat: function (p) { return 'Cena: od ' + p + ' za łódź, niezależnie od liczby osób.'; },
      grp: function (p) { return 'Cena: od ' + p + ' za grupę, niezależnie od liczby osób.'; },
      est: function (sum, e, k, kt, calc) { return 'Cena końcowa: ' + (calc || sum) + '. Płatność na miejscu, teraz nic nie pobieramy.'; },
            kidAlter: function (frei, halb, voll, p) { var t = []; if (frei) t.push(frei + (frei === 1 ? ' dziecko' : ' dzieci') + ' 0–5 bezpłatnie'); if (halb) t.push(halb + (halb === 1 ? ' dziecko' : ' dzieci') + ' 6–11 pół ceny (' + p + ')'); if (voll) t.push(voll + (voll === 1 ? ' dziecko' : ' dzieci') + ' od 12 pełna cena'); return ', ' + t.join(', '); },
            kidFehlt: ', dzieci jeszcze nie wliczone – proszę podać wiek',
stufe: 'Dzieci: 0–5 lat bezpłatnie, 6–11 lat pół ceny, od 12 lat pełna cena.',
kid: function (p) { return ', dzieci ' + p + ' za dziecko'; }, kidAsk: ', dzieci na zapytanie',
      hello: 'Dzień dobry, chcę zapytać o tę wycieczkę: ', date: 'Data', adults: 'Dorośli', children: 'Dzieci', abholort: 'Miejsce odbioru', hotel: 'Hotel',
      name: 'Imię i nazwisko', phone: 'Telefon lub WhatsApp', mail: 'E-mail', send: 'Wyślij zapytanie', oder: 'lub',
      groupYes: 'Grupa od 6 osób: tak', confirm: 'Proszę o potwierdzenie godziny odbioru, ceny i ewentualnych rabatów na moją datę.',
      chat: 'Cenę i ewentualne rabaty dla Państwa daty potwierdzamy na czacie – w zależności od dnia i dostępności.',
      okTitleSent: 'Państwa zapytanie dotarło', okSent: 'Państwa zapytanie dotarło do nas. Odpowiadamy e-mailem lub przez WhatsApp.', zusage: 'Potwierdzamy na WhatsAppie w ciągu {h} godzin, codziennie od {v} do {b}.', zusageNacht: 'Potwierdzamy na WhatsAppie do godziny {n} rano.', okNotSent: 'Zapytanie nie zostało wysłane automatycznie. Prosimy wysłać je jedną z tych dwóch dróg.',
      okTitle: 'Państwa zapytanie jest gotowe', ref: 'Numer zapytania',
      quelle: 'Źródło',
      okNote: 'To zapytanie, nie rezerwacja. Potwierdzamy godzinę odbioru i cenę.',
      okHelp: 'Prosimy wysłać zapytanie jedną z tych dwóch dróg. Odpowiedź przychodzi e-mailem lub przez WhatsApp.',
      sendMail: 'Wyślij e-mailem', sendWa: 'Wyślij przez WhatsApp',
      pay: 'Płatność na miejscu gotówką, w euro lub funtach egipskich. Bez zaliczki.',
      privacy: 'Państwa dane wykorzystujemy tylko do tego zapytania.', privacyLink: 'Prywatność',
      err: 'Nie udało się. Prosimy wysłać zapytanie e-mailem lub przez WhatsApp.',
      dateOpen: 'jeszcze nieustalony – ustalimy przy potwierdzeniu', phoneBeispiel: 'Twój numer z numerem kierunkowym', phoneNote: 'Proszę podać numer kierunkowy. Potwierdzamy przez WhatsApp, bez zaliczki.', phoneFehlt: 'Proszę podać numer z numerem kierunkowym.', subject: 'Zapytanie o rezerwację ' }
  };

  // Vorschlaege fuer das Hotel-Feld: die Hotelseiten dieser Website.
  var TR_HOTELS = [
  "Al Mas Palace",
  "Al Mashrabiya Beach Resort",
  "Al Saraya Resort",
  "Aladdin Beach Resort",
  "Albatros Makadi Resort",
  "Aldiana Club Naga Bay",
  "Ali Baba Hotel",
  "Ali Baba Palace Resort",
  "Ali Pasha Hotel",
  "Amarina Abu Soma in Safaga",
  "Ambassador Club Hotel",
  "AMC Royal Hotel & Spa",
  "Amwaj Beach Club in Abu Soma",
  "Ananea Hurghada",
  "Arabella Azur Resort",
  "Arena Beach Resort & Spa",
  "Baron Palace in Sahl Hasheesh",
  "Beach Albatros Resort in Hurghada",
  "Bel Air Azur Resort",
  "Bella Rose Nefertiti Aqua Park Beach Resort",
  "Bellagio Beach Resort & Spa",
  "Biba Hotel",
  "Blend Club Aqua Resort",
  "Blue Beach Club",
  "Brayka Bay Resort in Marsa Alam",
  "Calimera Blend Paradise Resort",
  "Canary Hotel Hurghada",
  "Captain's Inn",
  "Casa Cook El Gouna",
  "Casa Mare Resort in Marsa Alam",
  "Caves Beach Resort",
  "Cecelia Resort",
  "Cindrella Hotel",
  "Cleopatra Luxury Resort in der Makadi Bay",
  "Club Paradisio El Gouna",
  "Continental Hotel Hurghada",
  "Cook's Club El Gouna",
  "Coral Beach Hotel",
  "DaVinci Beach",
  "Desert Inn Hotel",
  "Desert Rose Resort",
  "Dexon Roma Hotel & Aqua Park",
  "Diamond Resort",
  "Dolphin Hotel Safaga",
  "DoubleTree by Hilton Mangroovy El Gouna Resort",
  "Eagles Paradise Abu Soma Resort",
  "Eiffel Hotel",
  "El Arosa Boutique Hotel",
  "El Geisum Village",
  "El Jawhara Inn",
  "El Karma Aqua Beach Resort",
  "El Manzil",
  "El Tabia Hotel",
  "Elaria Hotel",
  "Elite Sea Sky Beach Resort",
  "Eliza Beach Resort",
  "Elysees Dream Beach Hotel",
  "Fanadir Bay Resort",
  "Fanadir Hotel",
  "Fiesta Beach Resort",
  "Florenza Khamsin Beach Resort",
  "Fort Arabesque Resort, Spa & Villas",
  "Friendship Village",
  "Giftun Azur Resort",
  "Golden 5 Topaz Suites Hotel",
  "Golden Beach Resort",
  "Golden Rose Hotel",
  "Golf Hotel",
  "Grand Blue Saint Maria Hotel & Aqua Park",
  "Grand Waterworld Makadi",
  "Gravity Hotel & Aquapark in Sahl Hasheesh",
  "Hawaii Paradise Aqua Park Resort",
  "Hilton Hurghada Plaza",
  "Hilton Hurghada Resort",
  "Hotel Luxor",
  "Hun Summer Resort",
  "Hurghada Dreams",
  "Hurghada Marriott Beach Resort",
  "Hurghada Porto View",
  "Iberotel Makadi Beach in der Makadi Bay",
  "Imperial Shams Abu Soma",
  "Jasmine Palace Resort & Spa",
  "Jasmine Village",
  "Jaz Aquaviva",
  "JAZ Asteria",
  "JAZ Casa Del Mar Resort",
  "JAZ Elite Casa Del Mar Beach",
  "JAZ Makadi Saraya Resort",
  "JAZ Makadi Star & Spa",
  "Jaz Makadina in der Makadi Bay",
  "JAZ Neo Saraya Palms",
  "JAZ Palmariva Beach",
  "Jaz Solaya in Marsa Alam",
  "JAZ Soma Beach in Soma Bay",
  "Juliana Golden Beach Resort",
  "KaiSol Romance Resort Sahl Hasheesh",
  "Kempinski Hotel Soma Bay",
  "King Tut Aqua Park Beach Resort",
  "La Boutique Residence",
  "La Maison Bleue",
  "La Perla Hotel",
  "La Rosa Waves Beach Aqua Park",
  "Labranda Royal Makadi",
  "Lamera Hotel",
  "Le Pacha Resort",
  "Lemon & Soul Makadi Garden",
  "Les Rois Hotel",
  "Little Mermaid Resort",
  "Lotus Bay Hotel",
  "Macadi Club Hotel",
  "Magic Beach Hotel",
  "Makadi Heights Hotel",
  "Makadi Palace in der Makadi Bay",
  "Malikia Resort Abu Dabbab in Marsa Alam",
  "Marlin Inn Azur Resort",
  "Menaville in Safaga",
  "Meraki Resort",
  "Mercure Hurghada",
  "MinaMark Beach Resort & SPA",
  "Mirage Bay Resort & Aqua Park",
  "Moon Beach Hotel",
  "Moreno Horizon Spa & Resort",
  "Mosaique Hotel",
  "Mövenpick Resort El Gouna",
  "Nemo Dive Club & Hotel",
  "New Eagles Aqua Park Resort",
  "New Ramoza Hotel",
  "Old Palace Resort in Sahl Hasheesh",
  "Old Vic Village Hotel",
  "Palm Beach Resort",
  "Palm Royale Resort in Soma Bay",
  "Panorama Bungalows Resort El Gouna",
  "Pickalbatros Alf Leila Wa Leila",
  "Pickalbatros Aqua Blu Resort",
  "Pickalbatros Aqua Park Resort",
  "Pickalbatros Aqua Vista Resort",
  "Pickalbatros Blu Spa Resort",
  "Pickalbatros Citadel Resort in Sahl Hasheesh",
  "Pickalbatros Dana Beach Resort in Hurghada",
  "Pickalbatros Jungle Aqua Park in Hurghada",
  "Pickalbatros Palace Resort",
  "Pickalbatros Villaggio Portofino in Marsa Alam",
  "Pickalbatros White Beach Resort in Hurghada",
  "Premier Le Reve in Sahl Hasheesh",
  "Prima Life Makadi Resort",
  "Pyramisa Beach Resort Sahl Hasheesh",
  "Reemyvera Resort & Marina",
  "Regina Resort",
  "Rewaya Inn Resort",
  "Rewaya Majestic Resort",
  "Rixos Premium Magawish Suites & Villas",
  "ROBINSON SOMA BAY",
  "Royal Beach Resort",
  "Royal City Hotel",
  "Royal Lagoons Aqua Park Resort & Spa",
  "Sand Beach Hotel",
  "Sea Garden Hotel",
  "Sea Horse Hotel",
  "Sea Star Beau Rivage Hotel",
  "Seagull Beach Resort",
  "Selena Bay Resort",
  "Sentido Caribbean World in Soma Bay",
  "Sentido Naga Bay",
  "Serenity Alma Heights",
  "Serenity Alpha Beach",
  "Serry Beach Resort",
  "Seven Seas Jolie Bay",
  "Shams Prestige Abu Soma",
  "Shams Safaga Resort",
  "Sharm El Naga Resort & Diving Center",
  "Sheraton Miramar in El Gouna",
  "Sheraton Soma Bay Resort",
  "Sindbad Club",
  "Siva Golden Bay Makadi",
  "Siva Grand Beach",
  "Snafer Hotel",
  "Sphinx Aqua Park Beach Resort",
  "SRNTY Sahl Hasheesh",
  "SRNTY Sea Reef in der Makadi Bay",
  "Steigenberger Aldau Beach Hotel in Hurghada",
  "Steigenberger Aqua Magic in Hurghada",
  "Steigenberger Coraya Beach in Marsa Alam",
  "Steigenberger Golf Resort El Gouna",
  "Steigenberger Makadi",
  "Steigenberger Resort Alaya in Marsa Alam",
  "Steigenberger Resort Ras Soma",
  "Stella Gardens Resort & Spa",
  "Sultan Bey in El Gouna",
  "Sun and Sea Hotel & Aqua Park",
  "Sunny Days El Palacio Resort & Spa",
  "Sunny Days Mirette Resort",
  "Sunny Days Palma de Mirette Resort",
  "SUNRISE Alma Bay Resort",
  "SUNRISE Alora Aqua Park Resort",
  "SUNRISE Aqua Joy Resort",
  "SUNRISE Azalea Aqua Park Resort",
  "Sunrise Crystal Bay Resort",
  "Sunrise Garden Beach Resort in Hurghada",
  "Sunrise Mamlouk Palace Resort",
  "Sunrise Royal Makadi Resort in der Makadi Bay",
  "SUNRISE Serano Aqua Park Resort",
  "SUNRISE Solara Aqua Park Resort",
  "Swiss Inn Resort Hurghada",
  "Swiss Wellness Dive Resort",
  "The Chedi El Gouna",
  "The Grand Makadi",
  "The Grand Marina",
  "The Grand Palace in Hurghada",
  "The Grand Resort in Hurghada",
  "The Makadi Spa Hotel",
  "The Oberoi Beach Resort Sahl Hasheesh",
  "The V Luxury Resort Sahl Hasheesh",
  "Three Corners Fayrouz Plaza in Marsa Alam",
  "Three Corners Ocean View",
  "Three Corners Rihana Resort",
  "Three Corners Sea Beach in Marsa Alam",
  "Three Corners Sunny Beach Resort",
  "Titanic Beach Spa & Aquapark",
  "Titanic Palace",
  "Titanic Royal in Hurghada",
  "Toubia Hotel",
  "Tropitel Sahl Hasheesh",
  "TUI BLUE Makadi Gardens",
  "TUI BLUE Samaya in Marsa Alam",
  "Turtle's Inn",
  "Turtles Beach Resort",
  "Villa Coconut",
  "Xanadu Makadi Bay",
  "Zahabia Resort"
];
  var lang = (document.documentElement.lang || 'de').slice(0, 2).toLowerCase();
  var L = T[lang] || T.en;
  /* Endpreis-Zeile und Detailblock: eigene Texte je Sprache */
  var EXTRA = {
    de: {sum: 'zusammen', noDate: 'Datum noch offen', head: 'Ihre Anfrage', a1: 'Erwachsener', aN: 'Erwachsene', date: 'de'},
    en: {sum: 'total', noDate: 'date still open', head: 'Your request', a1: 'adult', aN: 'adults', date: 'en'},
    ro: {sum: 'total', noDate: 'data încă deschisă', head: 'Cererea dumneavoastră', a1: 'adult', aN: 'adulți', date: 'de'},
    fr: {sum: 'total', noDate: 'date pas encore fixée', head: 'Votre demande', a1: 'adulte', aN: 'adultes', date: 'de'},
    hu: {sum: 'összesen', noDate: 'a dátum még nyitott', head: 'Az Ön kérése', a1: 'felnőtt', aN: 'felnőtt', date: 'de'},
    sv: {sum: 'totalt', noDate: 'datumet är fortfarande öppet', head: 'Din förfrågan', a1: 'vuxen', aN: 'vuxna', date: 'de'},
    nl: {sum: 'samen', noDate: 'datum nog open', head: 'Uw aanvraag', a1: 'volwassene', aN: 'volwassenen', date: 'de'},
    pl: {sum: 'razem', noDate: 'data jeszcze otwarta', head: 'Państwa zapytanie', a1: 'dorosły', aN: 'dorośli', date: 'de'}
  };
  var X = EXTRA[lang] || EXTRA.en;

  /* Texte und Muster fuer Schnellweg, FAQ-Block und Ereignisse */
  var FORM = {
    de: {telPh: 'Mit Vorwahl', quick: 'Schnell anfragen: Datum, Personen, Hotel, Telefon', send: 'Anfrage senden', faq: 'Häufige Fragen',
         pat: ['kost|preis|zahl|bezahl', 'abhol|hotel', 'storn|absag|kündig']},
    en: {telPh: 'With code', quick: 'Quick request: date, guests, hotel, phone', send: 'Send request', faq: 'Common questions',
         pat: ['cost|price|pay', 'pick.?up|hotel', 'cancel']},
    ro: {telPh: 'Cu prefix', quick: 'Cerere rapidă: data, persoane, hotel, telefon', send: 'Trimite cererea', faq: 'Întrebări frecvente',
         pat: ['cost|preț|pret|plat', 'preluare|hotel', 'anul']},
    fr: {telPh: 'Avec indicatif', quick: 'Demande rapide : date, personnes, hôtel, téléphone', send: 'Envoyer la demande', faq: 'Questions fréquentes',
         pat: ['coût|cout|prix|pay', 'prise en charge|hôtel|hotel', 'annul']},
    hu: {telPh: 'Körzetszámmal', quick: 'Gyors kérés: dátum, létszám, hotel, telefon', send: 'Kérés küldése', faq: 'Gyakori kérdések',
         pat: ['ár|fizet', 'átvétel|hotel', 'lemond']},
    sv: {telPh: 'Med riktnummer', quick: 'Snabb förfrågan: datum, antal personer, hotell, telefon', send: 'Skicka förfrågan', faq: 'Vanliga frågor',
         pat: ['pris|kost|betal', 'hämt|hotell', 'avbok']},
    nl: {telPh: 'Met kengetal', quick: 'Snel aanvragen: datum, personen, hotel, telefoon', send: 'Aanvraag versturen', faq: 'Veelgestelde vragen',
         pat: ['prijs|kost|betaal', 'ophal|hotel', 'annul']},
    pl: {telPh: 'Z numerem', quick: 'Szybkie zapytanie: data, osoby, hotel, telefon', send: 'Wyślij zapytanie', faq: 'Częste pytania',
         pat: ['cen|koszt|płat', 'odbiór|hotel', 'anul']}
  };
  var F = FORM[lang] || FORM.en;

  /* Ereignisse nur nach Zustimmung. Ohne gtag.js passiert nichts. */
  function trEvent(name, params) {
    try {
      var ok = false;
      try { ok = window.localStorage.getItem('tr_consent_v1') === 'granted'; } catch (e) {}
      if (!ok || !window.__trGaLoaded || typeof window.gtag !== 'function') { return; }
      window.gtag('event', name, params || {});
    } catch (e) {}
  }

  function euro(n) {
    var s = (Math.round(n * 100) / 100).toFixed(n % 1 ? 2 : 0);
    if (L.dec === ',') { s = s.replace('.', ','); }
    return s + ' €';
  }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  // Eine Stelle fuer die Betriebszusage. Aendert er die Frist, wird nur hier geaendert.
  var ZUSAGE = { stunden: 2, offen_von: 6, offen_bis: 22, nachts_bis: 8 };
  function zusageText(vorlage) {
    return String(vorlage || '')
      .replace(/\{h\}/g, ZUSAGE.stunden)
      .replace(/\{v\}/g, ZUSAGE.offen_von)
      .replace(/\{b\}/g, ZUSAGE.offen_bis)
      .replace(/\{n\}/g, ZUSAGE.nachts_bis);
  }

  function ref() {
    var d = new Date(), p = function (n) { return (n < 10 ? '0' : '') + n; };
    var ort = /marsa-alam|abu-dabbab|sataya|hamata|wadi-el-gemal|port-ghalib|el-quseir/.test(location.pathname) ? 'MSA' : 'HRG';
    var chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', s = '', buf = [];
    if (window.crypto && window.crypto.getRandomValues) { var a = new Uint32Array(4); window.crypto.getRandomValues(a); buf = [a[0], a[1], a[2], a[3]]; }
    else { for (var i = 0; i < 4; i++) buf.push(Math.floor(Math.random() * 4294967296)); }
    for (var j = 0; j < 2; j++) { s += chars.charAt(Math.floor((buf[j] / 4294967296) * chars.length)); }
    return ort + '-' + p(d.getMonth() + 1) + p(d.getDate()) + '-' + s;
  }

  // Buerzeiten sind aegyptische Zeit: taeglich 6 bis 22 Uhr.
  function offenJetzt() {
    try {
      var t = new Date().toLocaleString('en-GB', { timeZone: 'Africa/Cairo', hour12: false });
      var h = parseInt(t.slice(12, 14), 10);
      return h >= 6 && h < 22;
    } catch (e) { return true; }
  }


  // Hotel-Feld: Vorschlaege aus der eigenen Hotelliste, Freitext bleibt moeglich.
  function trHotelVorschlaege(form) {
    var inp = form.querySelector('[name="hotel"]');
    if (!inp || inp.tagName !== 'INPUT') return;
    if (!document.getElementById('tr-hotels')) {
      var dl = document.createElement('datalist');
      dl.id = 'tr-hotels';
      for (var i = 0; i < TR_HOTELS.length; i++) {
        var o = document.createElement('option');
        o.value = TR_HOTELS[i];
        dl.appendChild(o);
      }
      document.body.appendChild(dl);
    }
    inp.setAttribute('list', 'tr-hotels');
    inp.setAttribute('autocomplete', 'off');
  }


  // Telefon ist das wichtigste Feld: zuerst, Pflicht, Tastatur, kurze Pruefung.
  function trTelefonZuerst(form) {
    var tel = form.querySelector('[name="telefon"]');
    if (!tel) return;
    var telLab = (tel.closest && tel.closest('label')) || tel.parentNode;
    var nameEl = form.querySelector('[name="name"]');
    var nameLab = nameEl && nameEl.closest ? nameEl.closest('label') : null;
    if (telLab) { form.insertBefore(telLab, form.firstChild); }
    if (nameLab && nameLab !== telLab) { form.insertBefore(nameLab, telLab.nextSibling); }
    tel.setAttribute('type', 'tel');
    tel.setAttribute('inputmode', 'tel');
    tel.setAttribute('autocomplete', 'tel');
    tel.setAttribute('required', '');
    if (!tel.getAttribute('placeholder')) { tel.setAttribute('placeholder', L.phoneBeispiel); }
    if (!tel.getAttribute('pattern')) { tel.setAttribute('pattern', '[+0-9() ./-]{7,}'); }
    if (telLab && !telLab.querySelector('.telefon-hinweis')) {
      var h = el('span', 'telefon-hinweis', L.phoneNote);
      h.style.cssText = 'display:block;font-size:12px;line-height:1.45;color:#33566f;margin-top:2px;font-weight:400';
      telLab.appendChild(h);
    }
  }
  // Pflichtfelder: Telefon und Name.
  function trPflichtNurTelefon(form) {
    var felder = form.querySelectorAll('[required]');
    for (var i = 0; i < felder.length; i++) {
      var n = felder[i].name;
      if (n !== 'telefon' && n !== 'name') { felder[i].removeAttribute('required'); }
    }
    var nameFeld = form.querySelector('[name="name"]');
    if (nameFeld) { nameFeld.setAttribute('required', ''); }
  }

  function init(form) {
    var preis = parseFloat(form.getAttribute('data-preis') || '');
    var einheit = form.getAttribute('data-einheit') || 'person';
    var kindPreis = parseFloat(form.getAttribute('data-kind') || '');
    var bootSel = form.querySelector('[name="boot"]');
    var tourSel = form.querySelector('[name="tour"]');
    function syncTour() {
      if (!tourSel) return;
      var o = tourSel.options[tourSel.selectedIndex];
      if (!o) return;
      /* Hotelseite: jede Tour-Option traegt ihren eigenen Preis und ihre Einheit */
      var tp = o.getAttribute('data-preis');
      if (tp !== null) {
        if (tp === '') { form.removeAttribute('data-preis'); preis = NaN; }
        else { form.setAttribute('data-preis', tp); preis = parseFloat(tp); }
        var te = o.getAttribute('data-einheit');
        if (te) { form.setAttribute('data-einheit', te); einheit = te; }
        if (typeof kalk === 'function') kalk();
      }
      if (!bootSel) return;
      var list = [];
      try { list = JSON.parse(o.getAttribute('data-boot') || '[]'); } catch (e) { list = []; }
      if (!list.length) return;
      bootSel.innerHTML = '';
      for (var i = 0; i < list.length; i++) {
        var op = document.createElement('option');
        op.setAttribute('data-preis', list[i].preis);
        op.textContent = list[i].label;
        bootSel.appendChild(op);
      }
      form.setAttribute('data-preis', list[0].preis);
      preis = parseFloat(list[0].preis) || preis;
      if (typeof kalk === 'function') kalk();
    }
    var out = form.querySelector('.preis-live');
    var gruppe = form.querySelector('[name="gruppe"]');
    if (gruppe && gruppe.parentNode && gruppe.parentNode.className.indexOf('gruppe-zeile') > -1) { gruppe.parentNode.parentNode.removeChild(gruppe.parentNode); gruppe = null; }
    var btn = form.querySelector('button[type="submit"]');
    if (form.getAttribute('onsubmit')) { form.removeAttribute('onsubmit'); }
    trHotelVorschlaege(form);
    if (form.datum) { form.datum.removeAttribute('required'); }
    if (!out) {
      out = el('p', 'preis-live');
      out.setAttribute('aria-live', 'polite');
      form.insertBefore(out, btn);
    }
    var hatKinder = !!form.querySelector('[name="kinder"]');
    var alterFeld = form.querySelector('.kinderalter-feld');
    function zeigeAlter() {
      if (!alterFeld) return;
      var k = parseInt(form.kinder && form.kinder.value || '0', 10) || 0;
      if (k > 0) { alterFeld.removeAttribute('hidden'); }
      else { alterFeld.setAttribute('hidden', ''); if (form.kinderalter) { form.kinderalter.value = ''; } }
    }
    if (form.kinder) { form.kinder.addEventListener('input', zeigeAlter); form.kinder.addEventListener('change', zeigeAlter); }
    zeigeAlter();


  /* Altersangaben der Kinder: nimmt Trennzeichen (Komma, "und", Leerzeichen, /, +)
     und auch verkettete Ziffern ("810" -> [8, 10]) und gibt eine Liste zurueck.
     Ist die Eingabe mehrdeutig oder unplausibel, kommt null zurueck: dann wird
     kein Preis gerechnet, statt einen falschen zu nennen. */
  function altersListe(raw, k) {
    var s = String(raw == null ? '' : raw).trim();
    k = parseInt(k, 10) || 0;
    if (!s || k <= 0) { return null; }
    var teile = s.split(/[^0-9]+/).filter(function (x) { return x !== ''; });
    var zahlen = [], i, j;
    if (teile.length > 1) {
      if (teile.length !== k) { return null; }
      for (i = 0; i < teile.length; i++) {
        if (teile[i].length > 2) { return null; }
        zahlen.push(parseInt(teile[i], 10));
      }
    } else {
      var digits = teile[0] || '';
      if (!digits || digits.length > 2 * k) { return null; }
      var treffer = [];
      (function zerlege(pos, rest, acc) {
        if (rest === 0) { if (pos === digits.length) { treffer.push(acc.slice()); } return; }
        for (var len = 1; len <= 2; len++) {
          if (pos + len > digits.length) { break; }
          var stueck = digits.substr(pos, len);
          if (stueck.length > 1 && stueck.charAt(0) === '0') { continue; }
          var v = parseInt(stueck, 10);
          if (v > 17) { continue; }
          acc.push(v); zerlege(pos + len, rest - 1, acc); acc.pop();
        }
      })(0, k, []);
      if (treffer.length !== 1) { return null; }
      zahlen = treffer[0];
    }
    for (j = 0; j < zahlen.length; j++) {
      if (!(zahlen[j] >= 0 && zahlen[j] <= 17)) { return null; }
    }
    return zahlen;
  }

    function bootWahl() {
      if (!bootSel) return null;
      var o = bootSel.options[bootSel.selectedIndex];
      var v = o ? parseFloat(o.getAttribute('data-preis') || '') : NaN;
      return { preis: v, text: o ? o.textContent.trim() : '' };
    }
    var detEl = null;
    function details() {
      if (!detEl) {
        detEl = el('p', 'buchung-details');
        detEl.style.cssText = 'margin:10px 0 0;padding:10px 12px;border:1px solid #cfe6d8;border-radius:10px;background:#f4fbf7;font-size:13.5px;line-height:1.55;color:#0b3a5a';
        if (btn && btn.parentNode) { btn.parentNode.insertBefore(detEl, btn); } else { form.appendChild(detEl); }
      }
      var z = [], v;
      v = form.datum && form.datum.value ? form.datum.value : '';
      if (v && /^\d{4}-\d{2}-\d{2}$/.test(v)) { var t = v.split('-'); v = X.date === 'en' ? (t[2] + '/' + t[1] + '/' + t[0]) : (t[2] + '.' + t[1] + '.' + t[0]); }
      z.push(L.date + ': ' + (v || X.noDate));
      v = form.erwachsene && form.erwachsene.value ? form.erwachsene.value : '';
      if (v) { z.push(L.adults + ': ' + v); }
      v = form.kinder && form.kinder.value ? (parseInt(form.kinder.value, 10) || 0) : 0;
      if (v > 0) { z.push(L.children + ': ' + v + (form.kinderalter && form.kinderalter.value ? ' (' + form.kinderalter.value + ')' : '')); }
      v = form.abholort && form.abholort.value ? form.abholort.value : '';
      if (v) { z.push(L.abholort + ': ' + v); }
      v = form.hotel && form.hotel.value ? form.hotel.value.trim() : '';
      if (v) { z.push(L.hotel + ': ' + v); }
      detEl.textContent = X.head + ': ' + z.join(' \u00b7 ');
    }
    function kalk() {
      if (!out) return '';
      var e = parseInt(form.erwachsene && form.erwachsene.value || '0', 10) || 0;
      var k = parseInt(form.kinder && form.kinder.value || '0', 10) || 0;
      var g = (gruppe && gruppe.checked) || (e + k) >= 6;
      var txt;
      if (!isFinite(preis)) { txt = L.ask; }
      else if (g && einheit !== 'boot' && einheit !== 'gruppe') { txt = L.group; }
      else if (einheit === 'gruppe') { txt = L.grp(euro(preis)); }
      else if (einheit === 'boot') { var bw = bootWahl(); txt = L.boat(euro(bw && isFinite(bw.preis) ? bw.preis : preis)); }
      else if (einheit === 'fahrzeug') {
        var fz = form.fahrzeuge ? (parseInt(form.fahrzeuge.value, 10) || 0) : 0;
        txt = form.fahrzeuge ? L.fzgEst(euro(fz * preis), fz, fz + ' \u00d7 ' + euro(preis) + ' = ' + euro(fz * preis)) : L.fzgFlat(euro(preis));
      }
      else {
        var summe = e * preis, kinderText = '', kOhneAlter = false;
        if (k > 0) {
          var halb = isFinite(kindPreis) ? kindPreis : preis / 2;
          var alter = altersListe((form.kinderalter && form.kinderalter.value) || '', k);
          if (L.kidAlter && alter) {
            var frei = 0, halbZ = 0, voll = 0, ai, aj;
            for (ai = 0; ai < alter.length; ai++) {
              aj = alter[ai];
              if (aj <= 5) { frei++; } else if (aj <= 11) { halbZ++; } else { voll++; }
            }
            summe += halbZ * halb + voll * preis;
            kinderText = L.kidAlter(frei, halbZ, voll, euro(halb));
          } else { kinderText = L.kidFehlt || ''; kOhneAlter = true; }
        }
        var calc = e + ' ' + (e === 1 ? X.a1 : X.aN) + ' \u00d7 ' + euro(preis) + ' = ' + euro(e * preis) + kinderText
          + (k > 0 && !kOhneAlter ? ', ' + X.sum + ' ' + euro(summe) : '');
        txt = L.est(euro(summe), e, kOhneAlter ? 0 : k, kinderText, calc);
      }
      out.textContent = txt;
      details();
      return txt;
    }
    if (L.stufe && form.parentNode && !form.parentNode.querySelector('.br-stufe')) {
      var stufeEl = el('p', 'br-stufe', L.stufe);
      stufeEl.style.cssText = 'margin:6px 0 0;font-size:13px;line-height:1.5;color:#33566f';
      var kasten = form.parentNode.querySelector('.br-preis');
      if (kasten && kasten.parentNode) { kasten.parentNode.insertBefore(stufeEl, kasten.nextSibling); }
      else if (out && out.parentNode) { out.parentNode.insertBefore(stufeEl, out.nextSibling); }
    }
    var kindZeile = form.parentNode && form.parentNode.querySelector('.br-kind');
    if (kindZeile) { kindZeile.style.display = 'none'; }
    if (out && out.parentNode && L.chat && !form.querySelector('.preis-chat')) {
      var chatEl = el('p', 'preis-chat', L.chat);
      chatEl.style.cssText = 'font-size:13px;line-height:1.5;color:#33566f;margin:6px 0 0';
      out.parentNode.insertBefore(chatEl, out.nextSibling);
    }
    if (tourSel) { tourSel.addEventListener('change', syncTour); syncTour(); }
    ['erwachsene', 'kinder', 'fahrzeuge'].forEach(function (n) { if (form[n]) form[n].addEventListener('input', kalk); });
    ['datum', 'abholort', 'hotel', 'kinderalter'].forEach(function (n) { if (form[n]) { form[n].addEventListener('input', details); form[n].addEventListener('change', details); } });
    if (form.kinderalter) { form.kinderalter.addEventListener('input', kalk); }
    if (form.kinderalter) {
      form.kinderalter.addEventListener('blur', function () {
        var kk = parseInt(form.kinder && form.kinder.value || '0', 10) || 0;
        var liste = altersListe(form.kinderalter.value, kk);
        if (liste) { form.kinderalter.value = liste.join(', '); kalk(); }
      });
    }
    if (gruppe) gruppe.addEventListener('change', kalk);
    if (bootSel) bootSel.addEventListener('change', kalk);
    kalk();

    /* Felder ergaenzen: Name, Telefon, E-Mail – nichts weiteres. */
    function addField(name, type, label, ac) {
      if (form[name]) return;
      var lab = el('label', null, label);
      var inp = document.createElement('input');
      inp.type = type; inp.name = name; inp.required = (name === 'telefon' || name === 'name'); inp.autocomplete = ac;
      lab.appendChild(inp);
      form.insertBefore(lab, btn);
    }
    addField('name', 'text', L.name, 'name');
    addField('telefon', 'tel', L.phone, 'tel');
    addField('email', 'email', L.mail, 'email');
    trTelefonZuerst(form);
    trPflichtNurTelefon(form);
    if (btn) btn.textContent = L.sendMail;


    var refFix = '';
    function daten() {
      var d = form.datum ? form.datum.value : '';
      var p = d.split('-');
      return {
        ref: (refFix || (refFix = ref())),
        tour: (((document.querySelector('h1') ? document.querySelector('h1').textContent : '') || form.getAttribute('data-tour') || document.title).trim()
               + (tourSel && tourSel.options[tourSel.selectedIndex] ? ' – ' + tourSel.options[tourSel.selectedIndex].textContent.trim() : '')),
        datum: d,
        datum_anzeige: p.length === 3 ? p[2] + '.' + p[1] + '.' + p[0] : (d ? d : L.dateOpen),
        erwachsene: form.erwachsene ? form.erwachsene.value : '',
        kinder: hatKinder && form.kinder ? form.kinder.value : '0',
        fahrzeuge: form.fahrzeuge ? form.fahrzeuge.value : '',
        kinderalter: (function () {
          if (!form.kinderalter) { return ''; }
          var kk = parseInt(form.kinder && form.kinder.value || '0', 10) || 0;
          var liste = altersListe(form.kinderalter.value, kk);
          if (liste) { form.kinderalter.value = liste.join(', '); return liste.join(', '); }
          return form.kinderalter.value.trim();
        })(),
        abholort: form.abholort ? form.abholort.value : '',
        nachricht: form.nachricht ? form.nachricht.value.trim() : '',
        hotel: form.hotel ? form.hotel.value : '',
        name: form.name ? form.name.value.trim() : '',
        telefon: form.telefon ? form.telefon.value.trim() : '',
        email: form.email ? form.email.value.trim() : '',
        boot: bootWahl() ? bootWahl().text : '',
        preis: out ? out.textContent : '',
        einheit: einheit,
        sprache: lang,
        seite: location.href.split('#')[0],
        zahlung: 'vor Ort'
      };
    }
    function nachricht(d) {
      var z = [L.hello + d.tour, L.date + ': ' + d.datum_anzeige];
      if (d.name) z.push(L.name + ': ' + d.name);
      z.push(L.phone + ': ' + d.telefon);
      if (d.erwachsene) z.push(L.adults + ': ' + d.erwachsene);
      if (d.kinder && parseInt(d.kinder, 10) > 0) z.push(L.children + ': ' + d.kinder + (d.kinderalter ? ' (' + d.kinderalter + ')' : ''));
      if (d.fahrzeuge) z.push((L.fzg || 'Fahrzeuge') + ': ' + d.fahrzeuge);
      if (d.abholort) z.push((L.abholort || 'Abholort') + ': ' + d.abholort);
      if (d.hotel) z.push(L.hotel + ': ' + d.hotel);
      if (d.email) z.push(L.mail + ': ' + d.email);
      var m = z.join('\n');
      if (d.nachricht) m += '\n' + (L.nachricht || 'Nachricht') + ': ' + d.nachricht;
      if (d.boot) m += '\n' + 'Boot: ' + d.boot;
      if (parseInt(d.erwachsene, 10) + parseInt(d.kinder, 10) >= 6) m += '\n' + L.groupYes;
      if (d.preis) m += '\n' + d.preis;
      var qm = /[?&]utm_source=([^&]*)/.exec(location.search);
      if (qm) { var qv = qm[1]; try { qv = decodeURIComponent(qv); } catch (e) {}
        m += '\n' + (L.quelle || 'Quelle') + ': ' + qv; }
      m += '\n' + L.ref + ': ' + d.ref + '\n' + L.confirm;
      return m;
    }

    function zeigeBestaetigung(d, gesendet) {
      var box = el('div', 'anfrage-ok');
      box.setAttribute('role', 'status');
      box.style.cssText = 'border:1px solid #bfd8e8;background:#f4fbff;border-radius:10px;padding:16px 18px;margin:10px 0 0';
      box.appendChild(el('p', null, L.okTitle && gesendet === false ? L.okTitle : (gesendet ? L.okTitleSent : L.okTitle))).style.cssText = 'font-weight:700;margin:0 0 6px;font-size:17px';
      var zus = el('p', null, zusageText(offenJetzt() ? L.zusage : L.zusageNacht));
      zus.style.cssText = 'margin:0 0 10px;font-weight:600';
      box.appendChild(zus);
      var r = el('p', null, L.ref + ': ' + d.ref);
      r.style.cssText = 'margin:0 0 10px;font-size:17px';
      var strong = el('strong', null, d.ref);
      r.textContent = L.ref + ': ';
      r.appendChild(strong);
      box.appendChild(r);
      var ul = el('ul');
      ul.style.cssText = 'margin:0 0 10px;padding-left:18px;line-height:1.6';
      [d.tour, L.date + ': ' + d.datum_anzeige, d.name ? L.name + ': ' + d.name : '', d.telefon ? L.phone + ': ' + d.telefon : '', d.erwachsene ? L.adults + ': ' + d.erwachsene : '', (hatKinder && parseInt(d.kinder, 10) > 0) ? L.children + ': ' + d.kinder : '', d.hotel ? L.hotel + ': ' + d.hotel : '', d.abholort ? (L.abholort || 'Abholort') + ': ' + d.abholort : '', d.preis].forEach(function (x) {
        if (x) ul.appendChild(el('li', null, x));
      });
      box.appendChild(ul);
      box.appendChild(el('p', null, L.okNote)).style.cssText = 'margin:0 0 8px';
      box.appendChild(el('p', null, L.pay)).style.cssText = 'margin:0 0 12px';

      if (!gesendet) {
        var status = el('p', null, L.okNotSent);
        status.style.cssText = 'margin:0 0 12px;font-weight:600';
        box.appendChild(status);
      }
      var m = nachricht(d);
      if (gesendet) {
        var pv2 = el('p');
        pv2.style.cssText = 'margin:0;font-size:13px;line-height:1.5;color:#33566f';
        pv2.appendChild(document.createTextNode(L.privacy + ' '));
        var a2 = el('a', null, L.privacyLink);
        a2.href = L.priv;
        pv2.appendChild(a2);
        box.appendChild(pv2);
        form.style.display = 'none';
        box.style.marginBottom = '96px';
        form.parentNode.insertBefore(box, form.nextSibling);
        /* Die feste Leiste und der schwimmende WhatsApp-Knopf lagen ueber den
           Absende-Knoepfen der Bestaetigung. Auf der Bestaetigung sind sie aus. */
        var leiste = document.querySelector('.tr-bar');
        if (leiste) { leiste.style.display = 'none'; }
        var waKnoepfe = document.querySelectorAll('.whatsapp-button');
        for (var wk = 0; wk < waKnoepfe.length; wk++) { waKnoepfe[wk].dataset.trAus = '1'; waKnoepfe[wk].style.setProperty('display', 'none', 'important'); }
        if (box.scrollIntoView) box.scrollIntoView({ block: 'nearest' });
        return box;
      }
      var links = el('p');
      links.style.cssText = 'margin:0 0 8px;display:flex;flex-wrap:wrap;gap:8px';
      var mail = el('a', null, L.sendMail);
      mail.href = 'mailto:' + BOOKING_CONFIG.email + '?subject=' + encodeURIComponent(L.subject + d.ref + ' – ' + d.tour) + '&body=' + encodeURIComponent(m);
      mail.style.cssText = 'display:inline-block;background:#0077b6;color:#fff;padding:10px 16px;border-radius:8px;text-decoration:none;font-weight:600';
      links.appendChild(mail);
      if (BOOKING_CONFIG.whatsapp) {
        var wa = el('a', null, L.sendWa);
        wa.href = 'https://wa.me/' + L.wa + '?text=' + encodeURIComponent(m);
        wa.target = '_blank'; wa.rel = 'noopener';
        wa.style.cssText = 'display:inline-block;background:#25d366;color:#083b21;padding:10px 16px;border-radius:8px;text-decoration:none;font-weight:600';
        links.appendChild(wa);
      }
      box.appendChild(links);
      box.appendChild(el('p', null, L.okHelp)).style.cssText = 'margin:0 0 8px;font-size:14px;line-height:1.5';
      var pv = el('p');
      pv.style.cssText = 'margin:0;font-size:13px;line-height:1.5;color:#33566f';
      pv.appendChild(document.createTextNode(L.privacy + ' '));
      var a = el('a', null, L.privacyLink);
      a.href = L.priv;
      pv.appendChild(a);
      box.appendChild(pv);

      form.style.display = 'none';
      box.style.marginBottom = '96px';
      form.parentNode.insertBefore(box, form.nextSibling);
      /* Die feste Leiste und der schwimmende WhatsApp-Knopf lagen ueber den
         Absende-Knoepfen der Bestaetigung. Auf der Bestaetigung sind sie aus. */
      var leiste = document.querySelector('.tr-bar');
      if (leiste) { leiste.style.display = 'none'; }
      var waKnoepfe = document.querySelectorAll('.whatsapp-button');
      for (var wk = 0; wk < waKnoepfe.length; wk++) { waKnoepfe[wk].dataset.trAus = '1'; waKnoepfe[wk].style.setProperty('display', 'none', 'important'); }
      if (box.scrollIntoView) box.scrollIntoView({ block: 'nearest' });
      return box;
    }
    function zeigeFehler(txt) {
      var alt = form.querySelector('.anfrage-err');
      if (alt) { alt.parentNode.removeChild(alt); }
      var p = el('p', 'anfrage-err', txt || L.err);
      p.style.cssText = 'margin:8px 0 0;color:#a3231b';
      form.appendChild(p);
    }


    /* ---- Schnellweg oben: vier Felder, ein Knopf, gleicher Absender ---- */
    if (!form.querySelector('.schnellweg')) {
      var schnell = el('div', 'schnellweg');
      schnell.appendChild(el('p', 'schnell-titel', F.quick));
      var schnellGrid = el('div', 'schnell-grid');
      ['datum', 'erwachsene', 'hotel', 'telefon'].forEach(function (n) {
        var feld = form[n];
        if (!feld) { return; }
        if (n === 'telefon') { feld.setAttribute('placeholder', F.telPh); }
        var lab = feld.closest ? feld.closest('label') : null;
        if (lab && lab.parentNode) { schnellGrid.appendChild(lab); }
      });
      schnell.appendChild(schnellGrid);
      ['.datum-hinweis', '.telefon-hinweis'].forEach(function (sel) {
        var h = schnellGrid.querySelector(sel);
        if (!h) { return; }
        h.style.display = 'none';
        var notiz = el('p', 'schnell-notiz', String(h.textContent || '').trim());
        notiz.style.cssText = 'margin:6px 0 0;font-size:12.5px;line-height:1.45;color:#33566f';
        schnell.appendChild(notiz);
      });
      var schnellBtn = document.createElement('button');
      schnellBtn.type = 'button';
      schnellBtn.className = 'schnell-btn';
      schnellBtn.textContent = F.send;
      schnellBtn.addEventListener('click', function () {
        if (form.requestSubmit) { form.requestSubmit(btn || undefined); }
        else { form.dispatchEvent(new window.Event('submit', { cancelable: true })); }
      });
      schnell.appendChild(schnellBtn);
      form.insertBefore(schnell, form.firstChild);
      if (!document.getElementById('tr-schnell-css')) {
        var st = document.createElement('style');
        st.id = 'tr-schnell-css';
        st.textContent = '.schnellweg{margin:0 0 16px;padding:12px 12px 2px;border:1px solid #cfe6d8;border-radius:12px;background:#f4fbf7}' +
          '.schnellweg .schnell-titel{margin:0 0 8px;font-weight:700;font-size:14.5px;color:#0b3a5a}' +
          '.schnell-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}' +
          '.schnell-grid label{font-size:13.5px}' +
          '.schnell-btn{width:100%;margin:10px 0 10px;padding:12px 16px;border:0;border-radius:10px;background:#0b3a5a;color:#fff;font-weight:700;font-size:15px;cursor:pointer}' +
          '.form-faq{margin:14px 0 0;padding:10px 12px;border:1px solid #e3ecf5;border-radius:10px;background:#fbfdff}' +
          '.form-faq .form-faq-titel{margin:0 0 4px;font-weight:700;font-size:14px;color:#023e8a}' +
          '.form-faq details{border-top:1px solid #e9f1f8;padding:6px 0}' +
          '.form-faq summary{cursor:pointer;font-size:13.5px;font-weight:600;color:#0b3a5a}' +
          '.form-faq p,.form-faq ul{margin:6px 0 0;font-size:13px;line-height:1.5;color:#33566f}';
        document.head.appendChild(st);
      }
    }

    /* ---- Drei haeufige Fragen direkt ueber dem Absende-Knopf ---- */
    if (!form.querySelector('.form-faq')) {
      var faqQuelle = document.querySelector('.card.faq') || document.querySelector('.faq');
      var faqAlle = faqQuelle ? faqQuelle.querySelectorAll('details') : [];
      var faqWahl = [];
      for (var fi = 0; fi < F.pat.length; fi++) {
        var re = new RegExp(F.pat[fi], 'i');
        for (var fj = 0; fj < faqAlle.length; fj++) {
          if (faqWahl.indexOf(faqAlle[fj]) > -1) { continue; }
          var fs = faqAlle[fj].querySelector('summary');
          if (fs && re.test(fs.textContent || '')) { faqWahl.push(faqAlle[fj]); break; }
        }
      }
      if (faqWahl.length && btn && btn.parentNode) {
        var faqBox = el('div', 'form-faq');
        faqBox.appendChild(el('p', 'form-faq-titel', F.faq));
        faqWahl.forEach(function (src) {
          var det = document.createElement('details');
          var sm = document.createElement('summary');
          sm.textContent = src.querySelector('summary').textContent;
          det.appendChild(sm);
          var inhalt = src.querySelectorAll('p, ul');
          for (var ik = 0; ik < inhalt.length; ik++) { det.appendChild(inhalt[ik].cloneNode(true)); }
          faqBox.appendChild(det);
        });
        btn.parentNode.insertBefore(faqBox, btn);
      }
    }

    /* ---- Ereignis: erster Feldkontakt ---- */
    var formBegonnen = false;
    function formStart() {
      if (formBegonnen) { return; }
      formBegonnen = true;
      trEvent('formular_begonnen', { sprache: lang, tour: String(form.getAttribute('data-tour') || '').slice(0, 90), seite: window.location.pathname });
    }
    ['datum', 'erwachsene', 'kinder', 'kinderalter', 'abholort', 'hotel', 'name', 'telefon', 'email', 'nachricht', 'fahrzeuge'].forEach(function (n) {
      if (form[n]) { form[n].addEventListener('focus', formStart); form[n].addEventListener('input', formStart); }
    });

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ziffern = String((form.telefon && form.telefon.value) || '').replace(/\D/g, '');
      if (ziffern.length < 7) {
        zeigeFehler(L.phoneFehlt);
        if (form.telefon) { form.telefon.focus(); }
        return;
      }
      var d = daten();
      if (!BOOKING_CONFIG.endpoint) { zeigeBestaetigung(d); return; }
      if (btn) { btn.disabled = true; }
      var payload = {
        reference: d.ref, trip: d.tour, date: d.datum, adults: d.erwachsene, children: d.kinder, vehicles: d.fahrzeuge,
        children_ages: d.kinderalter, pickup: d.abholort, message: d.nachricht,
        hotel: d.hotel, name: d.name, phone: d.telefon, email: d.email, price: d.preis,
        page: d.seite, language: d.sprache
      };
      fetch(BOOKING_CONFIG.endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify(payload)
      }).then(function (r) {
        if (!r.ok) { throw new Error('HTTP ' + r.status); }
        return r.json().catch(function () { return {}; });
      }).then(function (res) {
        if (res && res.reference) { d.ref = String(res.reference); }
        trEvent('anfrage_gesendet', { sprache: lang, tour: String(form.getAttribute('data-tour') || '').slice(0, 90), seite: window.location.pathname, preis: String(preis), einheit: String(einheit || '') });
        zeigeBestaetigung(d, true);
      }).catch(function () {
        if (btn) { btn.disabled = false; }
        zeigeFehler();
        zeigeBestaetigung(d, false);
      });
    });
  }
  document.querySelectorAll('form.tr-form').forEach(init);
})();

/* Mobilmenue: Button-Semantik, aria-expanded und Tastaturbedienung.
   Das Markup bleibt unveraendert (Checkbox plus Label), die Zustaende werden hier gesetzt. */
(function () {
  var input = document.getElementById('tr-navtoggle');
  var label = document.querySelector('label.tr-navburger');
  if (!input || !label) { return; }
  var ziel = document.querySelector('.tr-nav-in');
  if (ziel && !ziel.id) { ziel.id = 'tr-nav-in'; }
  label.setAttribute('role', 'button');
  label.setAttribute('tabindex', '0');
  if (ziel) { label.setAttribute('aria-controls', ziel.id); }
  function sync() {
    label.setAttribute('aria-expanded', input.checked ? 'true' : 'false');
  }
  sync();
  input.addEventListener('change', sync);
  label.addEventListener('keydown', function (e) {
    if (e.key === ' ' || e.key === 'Enter' || e.keyCode === 32 || e.keyCode === 13) {
      e.preventDefault();
      input.checked = !input.checked;
      sync();
    }
  });
})();
