# -*- coding: utf-8 -*-
"""Content for the English market pages (UK and Ireland).

Deepening only: the market pages and the product pages exist. The five core
products, the day flow, eight questions and the cross-links are added here.
British spelling throughout: organise, centre, programme, travelling, licence.

Facts come from the pages themselves and their named sources (Jet2, easyJet,
GOV.UK, Irish Department of Education Circular 0018/2026, Egyptian e-Visa portal).
"""

BASE = 'https://pyramidenreisen.eu/'

PRODUKTE = [
    {
        'h3': 'White Island',
        'text': ('A speedboat takes you out to the sandbank in the Abu Mingar area, with a snorkel '
                 'stop at the reef. From 25 € per person, hotel pickup and snorkelling gear '
                 'included. The sandbank sits in the tides: at high water it shrinks or disappears '
                 'altogether.'),
        'href': '/en/white-island-hurghada.html',
    },
    {
        'h3': 'Quad safari, Hurghada',
        'text': ('The long desert run takes about five hours, from 30 € per person, with hotel '
                 'pickup and the return transfer in the price. A two-hour version exists for '
                 'anyone who wants the desert without a full day.'),
        'href': '/en/quad-safari-hurghada.html',
    },
    {
        'h3': 'Quad tour, Makadi Bay',
        'text': ('Two hours through the desert from Makadi Bay, from 25 € per person, deliberately '
                 'without the Bedouin village. Pickup also from Hurghada, Sahl Hasheesh and Soma '
                 'Bay.'),
        'href': '/en/quad-makadi-bay-morning.html',
    },
    {
        'h3': 'Horse riding',
        'text': ('Two hours of riding on the beach or in the desert, from 25 € per person, with '
                 'instructor, horse, equipment and hotel transfer. Suitable for beginners and '
                 'children; there is no minimum age and no weight limit, and a helmet is provided.'),
        'href': '/en/pferde-reiten-hurghada.html',
    },
    {
        'h3': 'Hammam, massage and spa',
        'text': ('Four programmes from 25 €, each about two hours: full-body massage with sauna and '
                 'steam, the Cleopatra PLUS programme, the VIP package, and a massage for children '
                 'up to twelve. Hotel pickup and the return transfer are included.'),
        'href': '/en/spa-and-massage-hurghada/',
    },
]

TAGESABLAUF = [
    ('p', 'Every trip runs the same way; only the pickup time differs.'),
    ('ol', [
        'You ask by WhatsApp or through the form on the tour page, giving your hotel, your dates '
        'and the number of people.',
        'You get the pickup time and the price in writing, usually within two hours. The office is '
        'staffed daily from 6 a.m. to 10 p.m. Egypt time.',
        'We collect you from the hotel. You pay at the pickup, in cash, in euro.',
        'After the trip the same transfer takes you back to the hotel.',
    ]),
    ('p', 'Boat days start early in the morning. Quad trips run in the morning or the afternoon, '
          'the ride in the morning or at sunset. For hammam and massage we agree the time with you.'),
    ('p', 'Do not book anything for the day you land. If you arrive on a night flight, put the '
          'first trip on day two.'),
]

A_PICKUP = ('Yes. Hotel pickup and the return transfer are included in all five trips, also in '
            'Makadi Bay, Sahl Hasheesh, Soma Bay and El Gouna. Give us your hotel, dates and the '
            'number of people and you get the pickup time in writing.')
A_PAY = ('On the day of the trip, in cash, in euro. There is no deposit. Cancellation is free more '
         'than 48 hours before the pickup, 50 per cent between 48 and 24 hours, and the full price '
         'under 24 hours.')
A_PRICES = ('White Island from 25 € per person, the quad safari from 30 €, the Makadi Bay quad '
            'from 25 €, horse riding from 25 €, a spa programme from 25 €. All prices in euro per '
            'person.')
A_LANGUAGE = ('Support during the trip is confirmed at booking. Tell us in your request which '
              'language you need and we will confirm it before you book.')

MARKETS = [
    ('/en/hurghada-from-england.html', 'Hurghada from England', 'Flights, visa, arrival'),
    ('/en/hurghada-from-ireland.html', 'Hurghada from Ireland', 'No direct flight, school holidays'),
    ('/en/hurghada-from-new-zealand.html', 'Hurghada from New Zealand', 'Visa, the long connection'),
]

VERTIEFUNG = {
'en/hurghada-from-england': {
    'produkte_titel': 'The five trips visitors from England book most',
    'produkte_intro': ('All five start in Hurghada, with hotel pickup and payment on the day of the '
                       'trip. Prices are in euro, and there is no deposit.'),
    'produkte_note': [
        ('p', 'With Jet2 flying year-round from February 2027 you are free to pick your weekdays. '
              'Put the boat day on day two, not on the day you land.'),
    ],
    'tagesablauf_titel': 'How a trip day runs, and the pickup',
    'tagesablauf_extra': [
        ('p', 'Egypt is two hours ahead of the UK while the UK is on GMT, and one hour ahead while '
              'the UK is on British Summer Time. That matters for two things: the office hours '
              '(6 a.m. to 10 p.m. Egypt time) and how early a boat day feels on your first '
              'morning.'),
    ],
    'faq_titel': 'Frequently asked questions from England',
    'weiter_titel': 'The other markets',
    'faq': [
        ('Do I need a visa as a British passport holder?',
         'Yes. Apply online as an e-visa before you travel, go through the Egyptian Consulate '
         'General in the UK, or buy one on arrival at approved airports, where kiosks before the '
         'immigration counters sell a physical visa for 30 US dollars, cash only, valid for up to '
         '30 days. Your passport needs at least six months of validity and one blank page.'),
        ('Which airlines fly direct from England to Hurghada?',
         'Jet2 starts year-round flights on 11 February 2027 from Birmingham, East Midlands, '
         'Glasgow, Leeds Bradford, London Stansted and Manchester. easyJet lists Hurghada among its '
         'new routes, first flight 27 October 2027, twice weekly on Tuesdays and Saturdays. Check '
         'your own airport and dates with the airline.'),
        ('What is the time difference between England and Hurghada?',
         'Two hours while the UK is on GMT, one hour while the UK is on British Summer Time. Egypt '
         'does not change its clocks.'),
        ('Which trip should I put on the day after arrival?',
         'A boat day, White Island or a similar trip, because it starts early and ends in the '
         'afternoon. Leave the day you land free.'),
        ('What do the trips cost?', A_PRICES),
        ('Is hotel pickup included?', A_PICKUP),
        ('When do I pay?', A_PAY),
        ('Is the trip in English?', A_LANGUAGE),
    ],
    'weiter_extra': [
        ('/en/hurghada-from-ireland.html', 'Hurghada from Ireland',
         'No direct flight, school holidays'),
        ('/en/hurghada-from-new-zealand.html', 'Hurghada from New Zealand',
         'Visa, the long connection'),
        ('/en/airport-transfer-hurghada.html', 'Airport transfer',
         'Fixed price per vehicle'),
    ],
},
'en/hurghada-from-ireland': {
    'produkte_titel': 'The five trips visitors from Ireland book most',
    'produkte_intro': ('All five start in Hurghada, with hotel pickup and payment on the day of the '
                       'trip. Prices are in euro, and there is no deposit.'),
    'produkte_note': [
        ('p', 'After a connection of seven hours or more, the first day belongs to the journey. Put '
              'the boat day on day two: a trip that starts at eight in the morning after a night of '
              'travelling is the one thing people regret.'),
    ],
    'tagesablauf_titel': 'How a trip day runs, and the pickup',
    'tagesablauf_extra': [
        ('p', 'Ireland is two hours behind Egypt in winter and one hour behind in summer. The '
              'office is staffed from 6 a.m. to 10 p.m. Egypt time, which covers an Irish morning.'),
    ],
    'faq_titel': 'Frequently asked questions from Ireland',
    'weiter_titel': 'The other markets',
    'faq': [
        ('Is there a direct flight from Ireland to Hurghada?',
         'No scheduled direct service appears in the sources we checked in December 2026: Google '
         'Flights shows no non-stop Dublin to Hurghada, Flight Connections states there are none, '
         'and the Cork and Shannon destination lists do not include Hurghada. Some package '
         'operators advertise direct flights; ask which airline and which flight number before you '
         'pay a deposit.'),
        ('What is the fastest connection from Dublin?',
         'Google Flights shows 7 hours 50 minutes for the fastest itinerary. Connections run '
         'through Istanbul with Turkish Airlines and Pegasus, through Zurich with SWISS, through '
         'Cairo with EgyptAir, and with Eurowings and Transavia.'),
        ('When are the Irish school holidays in 2027?',
         'The October mid-term runs 25 to 29 October 2027, Christmas closes on 22 December 2027 and '
         'reopens on 6 January 2028, the February mid-term for post-primary schools runs 21 to 25 '
         'February 2028, and Easter starts on 7 April 2028. Summer holidays are set by each school, '
         'not by the circular.'),
        ('Which weeks are best from Ireland?',
         'The October mid-term is the best window: the sea is still warm and the air is comfortable. '
         'Easter is second. Christmas and New Year is the busiest and most expensive. February '
         'mid-term is quieter, with cooler air and more wind. July and August are the hottest '
         'months.'),
        ('Do Irish passport holders need a visa?',
         'Yes. According to the Department of Foreign Affairs, tourist visas for ordinary Irish '
         'passports can be bought on arrival in Egypt. Your passport needs at least six months of '
         'validity, and passport cards cannot be used. Alternatively apply for an e-visa at least '
         'seven days before departure.'),
        ('What do the trips cost?', A_PRICES),
        ('Is hotel pickup included?', A_PICKUP),
        ('When do I pay?', A_PAY),
    ],
    'weiter_extra': [
        ('/en/hurghada-from-england.html', 'Hurghada from England', 'Flights, visa, arrival'),
        ('/en/hurghada-from-new-zealand.html', 'Hurghada from New Zealand',
         'Visa, the long connection'),
        ('/en/airport-transfer-hurghada.html', 'Airport transfer', 'Fixed price per vehicle'),
    ],
},
}

RUECKLINK = ('Travelling from the UK or Ireland? The market pages cover flights, the visa, the '
             'school holidays and the arrival, each with its sources.')

VERTIEFUNG['en/hurghada-from-new-zealand'] = {
    'produkte_titel': 'The five trips that fit a two-week stay from New Zealand',
    'produkte_intro': ('All five start in Hurghada, with hotel pickup and payment on the day of the '
                       'trip. Prices are in euro, and there is no deposit.'),
    'produkte_note': [
        ('p', 'Coming from New Zealand you will not do all five in the first days. Plan the '
              'arrival, put a boat day on day two or three, and leave the long days for later in '
              'the stay.'),
    ],
    'tagesablauf_titel': 'How a trip day runs, and the pickup',
    'tagesablauf_extra': [
        ('p', 'Egypt is ten hours behind New Zealand while New Zealand is on NZST, and eleven hours '
              'behind while New Zealand is on NZDT, because Egypt does not change its clocks. The '
              'office is staffed from 6 a.m. to 10 p.m. Egypt time, which is the middle of the '
              'night at home: write first, and the answer will be there when you wake.'),
    ],
    'faq_titel': 'Frequently asked questions from New Zealand',
    'weiter_titel': 'The other markets',
    'faq': [
        ('Do I need a visa as a New Zealand passport holder?',
         'Yes, and New Zealand is on the list of nationalities that can use the Egyptian e-Visa. '
         'Apply through the official portal, visa2egypt.gov.eg, at least seven days before '
         'departure. The portal publishes 30 US dollars for a single-entry tourist visa and 65 US '
         'dollars for multiple entries. Your passport needs at least six months of validity left '
         'when you arrive.'),
        ('Is there a direct flight from New Zealand to Hurghada?',
         'No. The route is a connection through a hub; from Europe the usual ones into Hurghada are '
         'Istanbul, Frankfurt and Cairo.'),
        ('When should I put the first trip?',
         'On day two or three, not on the day you land. The journey has at least one change, so '
         'plan the first days as arrival days.'),
        ('What is the time difference between New Zealand and Hurghada?',
         'Ten hours while New Zealand is on NZST, eleven hours while New Zealand is on NZDT. Egypt '
         'does not change its clocks, so the gap moves with the New Zealand summer time.'),
        ('When is the best time to travel from New Zealand?',
         'New Zealand summer, December to February, is the busiest and most expensive window in '
         'Hurghada. Late September, October and April are quieter and still warm.'),
        ('What do the trips cost?', A_PRICES),
        ('Is hotel pickup included?', A_PICKUP),
        ('When do I pay?', A_PAY),
    ],
    'weiter_extra': [
        ('/en/hurghada-from-england.html', 'Hurghada from England', 'Flights, visa, arrival'),
        ('/en/hurghada-from-ireland.html', 'Hurghada from Ireland',
         'No direct flight, school holidays'),
        ('/en/airport-transfer-hurghada.html', 'Airport transfer', 'Fixed price per vehicle'),
    ],
}
