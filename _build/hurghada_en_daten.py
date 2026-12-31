# -*- coding: utf-8 -*-
"""Englische Fassung der Hurghada-Reihe: /en/hurghada-from-<stadt>.html plus Hub.

Fakten und Quellen sind die der deutschen Seiten (_build/staedte/*.json): Flugtage,
Flugzeit, Airlines und Quellenzeile werden uebersetzt, die Ferientermine uebernommen.
Was eine Quelle nicht nennt, sagt die englische Seite genauso wenig.
"""
import json, os, re, glob

ROOT = '/workspace/repo/pyramidenreisen.eu-2c35b4f2f8'
DE = os.path.join(ROOT, '_build/staedte')
ZIEL = os.path.join(ROOT, '_build/hurghada_en')
os.makedirs(ZIEL, exist_ok=True)

MON = {'Januar': 'January', 'Februar': 'February', 'März': 'March', 'April': 'April', 'Mai': 'May',
       'Juni': 'June', 'Juli': 'July', 'August': 'August', 'September': 'September',
       'Oktober': 'October', 'November': 'November', 'Dezember': 'December'}
TAGE = [('Montag', 'Monday'), ('Dienstag', 'Tuesday'), ('Mittwoch', 'Wednesday'), ('Donnerstag', 'Thursday'),
        ('Freitag', 'Friday'), ('Samstag', 'Saturday'), ('Sonntag', 'Sunday'),
        ('Mo', 'Mon'), ('Di', 'Tue'), ('Mi', 'Wed'), ('Do', 'Thu'), ('Fr', 'Fri'), ('Sa', 'Sat'), ('So', 'Sun')]
LABEL = {
    'Weihnachtsferien 2026/27': 'Christmas 2026/27', 'Weihnachtsferien 2027/28': 'Christmas 2027/28',
    'Osterferien 2027': 'Easter 2027', 'Pfingstferien 2027': 'Whitsun 2027', 'Sommerferien 2027': 'Summer 2027',
    'Herbstferien 2027': 'Autumn 2027', 'Herbstferien 2026': 'Autumn 2026', 'Winterferien 2027': 'Winter 2027',
    'Frühjahrsferien 2027': 'Spring 2027', 'Frühlingsferien 2027': 'Spring 2027',
    'Semesterferien 2027': 'Semester break 2027', 'Ostern 2027': 'Easter 2027',
    'Himmelfahrt 2027': 'Ascension 2027', 'Februarferien 2027': 'February 2027',
    'Auffahrt 2027': 'Ascension 2027', 'Fasnachtsferien 2027': 'Carnival 2027',
}


def tage(s):
    for de, en in TAGE:
        s = re.sub(r'\b%s\b' % de, en, s)
    return (s.replace('täglich', 'daily').replace('einzelne Termine auch', 'some')
             .replace('einzelne Tage je Airline, nicht jede Woche', 'individual days per airline, not every week')
             .replace('und', 'and').replace('im Winter', 'in winter').replace('montags', 'Mondays')
             .replace('dienstags', 'Tuesdays').replace('mittwochs', 'Wednesdays').replace('donnerstags', 'Thursdays')
             .replace('freitags', 'Fridays').replace('samstags', 'Saturdays').replace('sonntags', 'Sundays'))


def datum(s):
    def eine(d, mo, y):
        return '%d %s %s' % (int(d), MON[[v for k, v in [('01', 'Januar'), ('02', 'Februar'), ('03', 'März'), ('04', 'April'), ('05', 'Mai'), ('06', 'Juni'), ('07', 'Juli'), ('08', 'August'), ('09', 'September'), ('10', 'Oktober'), ('11', 'November'), ('12', 'Dezember')] if k == mo][0]], y)
    def zwei(m):
        d1, m1, d2, m2, y2 = m.groups()
        return '%s to %s' % (eine(d1, m1, y2), eine(d2, m2, y2))
    s = re.sub(r'(\d{2})\.(\d{2})\.\s*(?:bis|to)\s*(\d{2})\.(\d{2})\.(\d{4})', zwei, s)
    s = re.sub(r'(\d{1,2})\.(\d{2})\.(\d{4})', lambda m: eine(m.group(1), m.group(2), m.group(3)), s)
    s = s.replace(' bis ', ' to ').replace('dazu der ', 'plus ').replace('(verbindlich)', '(binding)')
    return s.replace(' und ', ' and ')


REGION = {
    'duesseldorf': 'North Rhine-Westphalia', 'koeln-bonn': 'North Rhine-Westphalia',
    'paderborn': 'North Rhine-Westphalia', 'muenster-osnabrueck': 'North Rhine-Westphalia and Lower Saxony',
    'frankfurt': 'Hesse', 'muenchen': 'Bavaria', 'nuernberg': 'Bavaria', 'stuttgart': 'Baden-Württemberg',
    'berlin': 'Berlin', 'dresden': 'Saxony', 'erfurt': 'Thuringia', 'hamburg': 'Hamburg',
    'leipzig-halle': 'Saxony-Anhalt', 'hannover': 'Lower Saxony', 'wien': 'Austria', 'graz': 'Styria',
    'linz': 'Upper Austria', 'salzburg': 'Salzburg', 'zuerich': 'the canton of Zurich',
    'basel': 'the canton of Basel-Stadt', 'genf': 'the canton of Geneva',
}

KMSP = {'duesseldorf': 'DUS', 'muenchen': 'MUC', 'stuttgart': 'STR', 'zuerich': 'ZRH', 'berlin': 'BER',
        'frankfurt': 'FRA', 'koeln-bonn': 'CGN', 'leipzig-halle': 'LEJ', 'nuernberg': 'NUE', 'hamburg': 'HAM',
        'dresden': 'DRS', 'erfurt': 'ERF', 'muenster-osnabrueck': 'FMO', 'paderborn': 'PAD',
        'hannover': 'HAJ', 'graz': 'GRZ', 'linz': 'LNZ', 'salzburg': 'SZG', 'wien': 'VIE',
        'basel': 'BSL', 'genf': 'GVA'}

ENNAME = {'duesseldorf': 'Düsseldorf', 'muenchen': 'Munich', 'stuttgart': 'Stuttgart', 'zuerich': 'Zurich',
          'berlin': 'Berlin', 'frankfurt': 'Frankfurt', 'koeln-bonn': 'Cologne/Bonn',
          'leipzig-halle': 'Leipzig/Halle', 'nuernberg': 'Nuremberg', 'hamburg': 'Hamburg',
          'dresden': 'Dresden', 'erfurt': 'Erfurt', 'muenster-osnabrueck': 'Münster/Osnabrück',
          'paderborn': 'Paderborn', 'hannover': 'Hanover', 'graz': 'Graz', 'linz': 'Linz',
          'salzburg': 'Salzburg', 'wien': 'Vienna', 'basel': 'Basel/Mulhouse', 'genf': 'Geneva'}

LAND = {'duesseldorf': 'Germany', 'muenchen': 'Germany', 'stuttgart': 'Germany', 'berlin': 'Germany',
        'frankfurt': 'Germany', 'koeln-bonn': 'Germany', 'leipzig-halle': 'Germany', 'nuernberg': 'Germany',
        'hamburg': 'Germany', 'dresden': 'Germany', 'erfurt': 'Germany', 'muenster-osnabrueck': 'Germany',
        'paderborn': 'Germany', 'hannover': 'Germany', 'graz': 'Austria', 'linz': 'Austria',
        'salzburg': 'Austria', 'wien': 'Austria', 'zuerich': 'Switzerland', 'basel': 'Switzerland',
        'genf': 'Switzerland'}

ACCESS = {
 'duesseldorf': 'The S11 runs from Düsseldorf main station straight into the airport; you get off in the basement of the terminal. From the city centre the U80 and U81 trams stop at Terminal C.',
 'frankfurt': 'S-Bahn lines S8 and S9 run from Frankfurt main station to the airport regional station every ten minutes; the ride takes about twelve minutes. The station is in the basement of Terminal 1.',
 'muenchen': 'S-Bahn lines S1 and S8 run from Munich main station to the airport alternately, together about every ten minutes; the ride takes around forty minutes.',
 'stuttgart': 'S-Bahn lines S2 and S3 run from Stuttgart main station to the airport every 15 minutes; the ride takes 25 to 30 minutes and the station is inside the terminal.',
 'berlin': 'The Airport Express runs from Berlin main station to the airport in about 23 minutes, from Südkreuz in 14; it runs daily from 4 a.m. to 1 a.m. every 15 minutes.',
 'koeln-bonn': 'The airport has its own ICE station next to both terminals, and S-Bahn trains, regional trains and buses run around the clock from Cologne, Bonn and the region.',
 'leipzig-halle': 'S-Bahn lines S5 and S5X run to the airport; from Leipzig main station it takes twelve minutes, from Halle ten.',
 'nuernberg': 'U-Bahn line U2 connects Nuremberg main station with the airport in twelve minutes; the stop is at the terminal forecourt.',
 'hamburg': 'S-Bahn line S1 runs from Hamburg main station to the airport every 10 minutes; the ride takes 25 minutes and the stop is at Terminals 1 and 2.',
 'dresden': 'S-Bahn line S2 runs to the airport every half hour; Dresden main station is 21 minutes away, Dresden-Neustadt 14. The station is below the terminal.',
 'erfurt': 'Tram line 4 runs from Erfurt main station and the city centre to the airport in about 20 minutes; the stop is in front of the terminal.',
 'muenster-osnabrueck': 'From Münster main station the express bus S50 and line R51 run to the airport, both timed to connect with the trains.',
 'paderborn': 'From Paderborn main station express bus S60 takes about 20 minutes to the terminal; line SK5 also connects the airport with the town.',
 'hannover': 'S-Bahn line S5 runs from Hanover main station to Hanover Airport station in about 18 minutes; the station is directly under Terminal C.',
 'graz': 'The Flughafen Graz/Feldkirchen station is about 300 metres from the terminal, a few minutes on foot, with trains towards Graz main station.',
 'linz': 'Bus line 601 of the Upper Austrian transport network runs from Linz main station to the airport without changing; the ride takes 22 minutes.',
 'salzburg': 'Trolleybus line 2 runs from the main station to the airport at short intervals every day; the ride takes 23 minutes and the stop is in front of the terminal.',
 'wien': 'S-Bahn line S7 runs from Wien Mitte to the airport in 25 minutes every 30 minutes; from the main station the Railjet takes 15 minutes.',
 'zuerich': 'Trains run from Zurich main station to the airport every ten minutes; the ride takes fifteen minutes and the station is under the airport building.',
 'basel': 'Bus line 50 runs from Basel SBB to the Swiss side of the terminal every 7 to 10 minutes from 4:30 a.m. to midnight; the ride takes about 20 minutes.',
 'genf': 'The Genève-Aéroport station is directly under the terminal; all trains stop at Genève-Cornavin main station, seven minutes away.',
}

QUELLE = {
 'duesseldorf': 'Source: Düsseldorf airport flight search as at 28 November 2026, every flight with its date (via direktab.de).',
 'muenchen': 'Source: Munich airport timetable as at 29 December 2026 (via direktab.de), every flight with time and validity.',
 'stuttgart': 'Source: Stuttgart airport online timetable as at 27 December 2026 (via direktab.de), 304 flight days up to 30 October 2027.',
 'frankfurt': 'Source: Frankfurt airport timetable as at 20 December 2026 (via direktab.de), 308 flight days up to 30 October 2027.',
 'berlin': 'Source: Berlin Brandenburg airport destination list "All direct destinations A–Z", checked 5 November 2026 (via direktab.de).',
 'koeln-bonn': 'Source: Cologne Bonn airport destination list, checked 15 November 2026 (via direktab.de).',
 'leipzig-halle': 'Source: Leipzig/Halle airport timetable (PDF as at 6 November 2026), checked 20 December 2026 (via direktab.de).',
 'nuernberg': 'Source: Nuremberg airport winter timetable overview (PDF as at 10 October 2026, checked 20 December 2026), 25 October 2026 to 28 March 2027.',
 'hamburg': 'Source: Hamburg Airport direct destinations list, checked 27 December 2026 (via direktab.de).',
 'dresden': 'Source: Dresden airport timetable (PDF as at 6 November 2026), checked 20 December 2026 (via direktab.de).',
 'erfurt': 'Source: Erfurt-Weimar airport, winter timetable 2026/27, read 30 December 2026 (flughafen-erfurt-weimar.de).',
 'muenster-osnabrueck': 'Source: Münster/Osnabrück airport flight search as at 19 November 2026, every flight with its date (via direktab.de).',
 'paderborn': 'Source: Paderborn/Lippstadt airport flight information, read 30 December 2026 (airport-pad.com).',
 'hannover': 'Source: flight data for Air Cairo SM2935 Hanover–Hurghada, valid to 9 January 2027 (flight.info, read 30 December 2026); Hurghada destination list for the airlines.',
 'graz': 'Source: Graz airport timetable with flight numbers and validity periods, read 30 December 2026 (graz-airport.at).',
 'linz': 'Source: Linz airport winter timetable 2026/27 (PDF, linz-airport.com), read 30 December 2026.',
 'salzburg': 'Source: Salzburg Airport winter timetable 2026/27 (PDF as at October 2026), read 30 December 2026.',
 'wien': 'Source: Hurghada destination list with references per route (Wikipedia, version 21 December 2026); flight time from the route pages.',
 'zuerich': 'Sources: flyedelweiss.com, Zurich–Hurghada timetable, December 2026 with 32 flights; chair.ch; Hurghada destination list.',
 'basel': 'Sources: Hurghada destination list (Wikipedia, 21 December 2026) for the airlines; flight time from the page for guests from Switzerland.',
 'genf': 'Sources: Hurghada destination list (Wikipedia, 21 December 2026) for easyJet seasonal; flight time from the page for guests from Switzerland.',
}

SEASONAL = ('Seasonal means: not all year. The flight is limited to certain months; outside them there is no direct '
            'flight from {city} to Hurghada.')

# Je Flughafen: Flugtage (englisch), Flugzeit, Entfernung, Airlines, zwei Saetze zur Lage
E = {
 'duesseldorf': ('daily, 120 flight days between 28 November 2026 and 27 March 2027', 'about 4 hrs 50', '3,710 km',
                 ['Air Cairo', 'Condor', 'Corendon Airlines', 'Eurowings', 'Flyplus', 'LEAV Aviation', 'Nesma Airlines', 'SkyUp Europe'],
                 'Düsseldorf has the densest Hurghada programme in Germany: daily in winter, with eight airlines.',
                 'Because several airlines fly the route, there is a flight on almost every day of the winter.'),
 'muenchen': ('Monday, Tuesday, Thursday, Friday, Saturday, Sunday; some Wednesdays', 'about 4 hrs 20', '3,220 km',
              ['Air Cairo', 'AlMasria Universal Airlines', 'Condor', 'Corendon Airlines', 'Discover Airlines', 'Eurowings', 'Nesma Airlines', 'TUIfly'],
              'Munich has six flights a week in winter, with eight airlines, and the shortest flight of the German airports.',
              'Wednesday is the day without a scheduled flight, apart from single dates.'),
 'stuttgart': ('daily', 'about 4 hrs 25', '3,380 km',
               ['Air Cairo', 'AlMasria Universal Airlines', 'Condor', 'Corendon Airlines', 'Eurowings', 'Nesma Airlines', 'TUIfly', 'Flyplus', 'SkyUp Europe'],
               'Stuttgart flies daily in winter with nine airlines, and the published plan runs to 30 October 2027.',
               'That makes Stuttgart one of the few German airports where the summer of 2027 is already in the timetable.'),
 'zuerich': ('not published by the airport as a list', 'about 4 hrs 25', '',
             ['Edelweiss Air, all year, several times a week in winter', 'Chair Airlines', 'Air Cairo'],
             'Zurich is served all year: Edelweiss flies several times a week in winter, Chair Airlines and Air Cairo are also on the route.',
             'Because the airport publishes no list of flight days, check your date with the airline.'),
 'berlin': ('not published by the airport for the season', 'about 4 hrs 40', '',
            ['Air Cairo', 'Condor', 'easyJet', 'Eurowings', 'Nile Air'],
            'Berlin has five airlines on the route, and the airport does not publish the flight days for the season.',
            'Ask the airline for the day, or look at the departure board for your week.'),
 'frankfurt': ('daily', 'about 4 hrs 35', '3,520 km',
               ['Air Cairo', 'Condor', 'Discover Airlines', 'flyplus Airlines', 'Nesma Airlines', 'TUIfly'],
               'Frankfurt flies daily in winter with eight airlines; the published plan runs to 30 October 2027.',
               'With that many airlines there is a choice of departure times on most days.'),
 'koeln-bonn': ('not published by the airport for the season', 'about 4 hrs 45', '',
                ['Air Cairo', 'Corendon Airlines', 'Eurowings', 'LEAV Aviation', 'Nesma Airlines'],
                'Cologne/Bonn has seven airlines on the route; the airport does not publish the flight days for the season.',
                'Ask the airline for the day before you book the hotel.'),
 'leipzig-halle': ('daily in winter', 'not published by the airport', '',
                   ['Air Cairo', 'Corendon Airlines', 'FlyPlus', 'Marabu', 'SkyUp Europe'],
                   'Leipzig/Halle flies daily in winter with five airlines, over 89 flight days.',
                   'The airport does not publish a flight time for the route.'),
 'nuernberg': ('individual days per airline, not every week', 'about 4 hrs', '3,150 km',
               ['Air Cairo, daily, not every week', 'Corendon Airlines, Monday, Saturday, Sunday', 'Marabu, daily, not every week'],
               'Nuremberg has three airlines, but not every day of the week is served every week.',
               'Check the exact date with the airline; the pattern changes between weeks.'),
 'hamburg': ('not published by the airport', 'not published by the airport', '',
             ['Air Cairo', 'Condor', 'Corendon Airlines', 'Eurowings'],
             'Hamburg has four airlines on the route. The airport publishes neither flight days nor a flight time.',
             'That is thin information, and this page does not fill the gap with a guess.'),
 'dresden': ('Mondays and Fridays', 'not published by the airport', '',
             ['Corendon Airlines, Mondays and Fridays'],
             'Dresden has one airline on the route, flying on Mondays and Fridays.',
             'The airport does not publish a flight time.'),
 'erfurt': ('Monday, Wednesday, Saturday', 'not published by the airport', '',
            ['Air Cairo, Mondays, Wednesdays and Saturdays'],
            'Erfurt-Weimar is served by Air Cairo on three days a week, and the winter plan runs only into January.',
            'Outside that window there is no direct flight from Erfurt.'),
 'muenster-osnabrueck': ('Wednesday and Saturday, some Sundays', 'not published by the airport', '',
                          ['Condor', 'LEAV Aviation'],
                          'Münster/Osnabrück has two airlines, flying regularly on Wednesday and Saturday, with single dates on Sundays.',
                          'The airport does not publish a flight time for the route.'),
 'paderborn': ('Tuesday, Friday, Sunday', 'not published by the airport', '',
               ['Air Cairo, Tuesdays, Fridays and Sundays'],
               'Paderborn/Lippstadt is served by Air Cairo three days a week, with a gap in the middle of winter.',
               'The published plan covers 25 October to 13 November 2026 and then December to January.'),
 'hannover': ('Saturday and Tuesday', 'about 4 hrs 40', '3,467 km',
              ['Air Cairo, flight SM2935, Saturdays from 02:10 arriving 07:50'],
              'Hanover is served by Air Cairo on Saturdays and Tuesdays, and the flight data run to 9 January 2027.',
              'Outside that window the sources show no direct flight from Hanover; guests then fly via Frankfurt or Munich.'),
 'graz': ('Corendon on Wednesdays, Nile Air on Fridays in March', 'not published by the airport', '',
          ['Corendon Airlines, flight XR2377, Wednesdays 14:00', 'Nile Air, flight NP7504, Fridays 07:45, 19 to 26 March 2027', 'Eurowings, all year according to the airport'],
          'Graz has a narrow programme: Corendon from 4 November to 6 January and from 10 February to 24 March, Nile Air in the week of 19 to 26 March.',
          'Between those windows there is no Wednesday flight.'),
 'linz': ('Corendon on Thursdays, three windows', 'not published by the airport', '',
          ['Corendon Airlines, flight XR 2303/2304, Thursdays'],
          'Linz has one weekly flight, on Thursdays with Corendon, in three windows: 5 to 19 November, 24 December to 7 January and 18 to 25 March.',
          'The airport does not publish a flight time for the route.'),
 'salzburg': ('Thursday, Saturday, Sunday', 'not published by the airport', '',
              ['Eurowings, Thursdays, Saturdays and Sundays, all year'],
              'Salzburg is served by Eurowings on three days a week, all year according to the winter timetable.',
              'The airport publishes no flight time for the route.'),
 'wien': ('not published by the airport as a list', 'about 4 hrs', '',
          ['Austrian Airlines, scheduled service', 'Air Cairo', 'Corendon Airlines', 'Nile Air, seasonal'],
          'Vienna has four airlines on the route, including Austrian Airlines as a scheduled service.',
          'The airport publishes no list of flight days, so check your date with the airline.'),
 'basel': ('not published by the airport as a list', 'about 4 hrs 30', '',
           ['Air Cairo', 'easyJet, seasonal', 'Nesma Airlines'],
           'The EuroAirport lies on French ground and serves Basel, Mulhouse and southern Baden; Air Cairo and Nesma fly Hurghada, easyJet in season.',
           'The airport publishes no list of flight days for the route.'),
 'genf': ('not published by the airport as a list', 'about 4 hrs 25', '',
          ['easyJet, seasonal'],
          'Geneva has one airline on the route, easyJet, and only in season.',
          'A single seasonal service means: not all year, and not on every day.'),
}


def airlines_en(liste):
    """Airlines aus der deutschen Fassung uebersetzen - nicht neu tippen.

    Ersetzt wird nur an Wortgrenzen: 'Flug' darf nicht in 'Flughafen' greifen.
    """
    PHRASEN = [
        ('nach Angaben des Flughafens ganzjährig', 'all year according to the airport'),
        ('täglich, nicht jede Woche', 'daily, not every week'),
        ('im Winter mehrmals pro Woche', 'several times a week in winter'),
        ('einzelne Termine', 'some dates'),
        ('mit Ankunft', 'arriving'),
        ('Linienflug', 'scheduled service'),
    ]
    WOERTER = [
        ('dienstags', 'Tuesdays'), ('mittwochs', 'Wednesdays'), ('donnerstags', 'Thursdays'),
        ('freitags', 'Fridays'), ('samstags', 'Saturdays'), ('sonntags', 'Sundays'), ('montags', 'Mondays'),
        ('Montag', 'Monday'), ('Dienstag', 'Tuesday'), ('Mittwoch', 'Wednesday'), ('Donnerstag', 'Thursday'),
        ('Freitag', 'Friday'), ('Samstag', 'Saturday'), ('Sonntag', 'Sunday'),
        ('ganzjährig', 'all year'), ('saisonal', 'seasonal'), ('Flug', 'flight'),
        ('Januar', 'January'), ('Februar', 'February'), ('März', 'March'), ('April', 'April'),
        ('Mai', 'May'), ('Juni', 'June'), ('Juli', 'July'), ('August', 'August'),
        ('September', 'September'), ('Oktober', 'October'), ('November', 'November'), ('Dezember', 'December'),
        ('und', 'and'), ('Uhr', ''), ('ab', 'from'), ('bis', 'to'),
    ]
    out = []
    for a in liste:
        t = a
        for de, en in PHRASEN:
            t = t.replace(de, en)
        for de, en in WOERTER:
            t = re.sub(r'\b%s\b' % re.escape(de), en, t)
        out.append(datum(re.sub(r'\s+', ' ', t).replace(' ,', ',').strip()))
    return out


TOUR_ZIEL = {
    '/orange-bay-hurghada.html': '/en/orange-bay-hurghada.html',
    '/white-island-hurghada.html': '/en/white-island-hurghada.html',
    '/2-stunden-quadtour.html': '/en/two-hour-quad-tour-hurghada.html',
    '/luxor-ausflug-tal-der-koenige-karnak.html': '/en/luxor-day-trip-hurghada.html',
    '/pyramidenausflug.html': '/en/pyramid-excursions.html',
}
TOUR_TEXT = {
    'Orange Bay': ('Orange Bay', 'Island day from €25 per person'),
    'White Island': ('White Island', 'Sandbank in shallow water, from €25'),
    'Quad, zwei Stunden': ('Quad, two hours', 'Short enough for the afternoon'),
    'Luxor': ('Luxor', 'A full day, about four hours each way'),
    'Kairo und die Pyramiden': ('Cairo and the pyramids', 'A full day, an early start'),
}


def touren_en(liste):
    """Dieselben vier Touren wie auf der deutschen Seite, mit denselben Preisen."""
    out = []
    for pfad, titel, text in liste:
        ziel = TOUR_ZIEL.get(pfad)
        if not ziel:
            continue
        t, b = TOUR_TEXT.get(titel, (titel, text))
        out.append([ziel, t, b])
    return out


def kurz_text(tage_en, n):
    """Kurzzeile fuer den Hub: Zahl der Airlines und die Flugtage, ohne Wiederholung."""
    air = '%d airline%s' % (n, '' if n == 1 else 's')
    if tage_en.startswith('not published'):
        return '%s, flight days not published' % air
    if tage_en.startswith('individual days'):
        return '%s, days vary by week' % air
    kurz = tage_en.split(';')[0].split(',')[0].strip()
    kurz = kurz.replace(' in winter', '').replace('all year according to the winter timetable', 'all year')
    return '%s \u00b7 %s' % (air, kurz.lower() if kurz.lower() in ('daily', 'daily in winter') else kurz)


def ferien(de):
    return [[LABEL.get(a, a), datum(b)] for a, b in de['reisezeit']['ferien']]


def baue(slug, de):
    stadt = ENNAME[slug]
    tage_en, zeit_en, km, _ignoriert, s1, s2 = E[slug]
    airlines = airlines_en(de['flug']['airlines'])
    zeilen = [['Airport', '%s (%s)' % (stadt, KMSP[slug])], ['Flight time', zeit_en],
              ['Flight days in winter', tage_en]]
    if km:
        zeilen.append(['Distance', 'about %s' % km])
    zeilen.append(['Airlines', '%d: %s' % (len(airlines), ', '.join(a.split(',')[0] for a in airlines))])
    return {
        'slug': 'hurghada-from-' + slug,
        'stadt': stadt,
        'land': LAND[slug],
        'iata': KMSP[slug],
        'title': 'Hurghada from %s: Flight, Transfer and Best Time 2027' % stadt,
        'description': ('Direct flights from %s to Hurghada: %s, flight time, driving times from Hurghada airport '
                        'and the school holidays in %s.' % (stadt, ', '.join(a.split(',')[0] for a in airlines), REGION[slug])),
        'h1': 'Hurghada from %s: Flight, Transfer and Best Time' % stadt,
        'meta_zeile': 'Airport page · Updated 31 December 2026 · About 4 minutes to read',
        'krumen': [['Hurghada from airports', '/en/hurghada-from-airports.html'], ['Hurghada from ' + stadt, None]],
        'kurz': kurz_text(tage_en, len(airlines)),
        'intro': [s1, 'This page gives the flight days, the flight time, how to reach the airport, the school '
                      'holidays in %s and the trips that suit a stay in Hurghada.' % REGION[slug]],
        'flug': {
            'titel': 'The flight from ' + stadt,
            'tabelle': zeilen,
            'airlines_zeile': 'The sources name these airlines for %s:' % stadt,
            'airlines': airlines,
            'absaetze': [s2, 'The figures come from the source below, with its date. Where a source names no flight '
                             'days or no flight time, this page says so instead of filling the gap.'],
            'quelle': QUELLE[slug],
        },
        'ankunft': {'titel': 'Arrival and the transfer',
                    'absaetze': ['Hurghada airport sits between the city and the resort strip to the south. The '
                                 'transfer is paid per vehicle, not per person, and the driver waits in the arrivals '
                                 'hall with a name sign.',
                                 'On our trips hotel pickup is included in the price. You book by WhatsApp or through '
                                 'the tour page, give your hotel and dates, get the pickup time, and pay on the day.']},
        'reisezeit': {
            'titel': 'Best months and school holidays in %s' % REGION[slug],
            'absaetze': ['October and April are the most comfortable months, Christmas is the busiest and most '
                         'expensive, and July and August are the hottest. The school holidays below decide which '
                         'weeks are even possible for a family.'],
            'ferien_zeile': 'School holidays in %s:' % REGION[slug],
            'ferien': ferien(de),
            'ferien_hinweis': "The dates apply to schools in %s. Other regions differ; your school's calendar is binding." % REGION[slug],
            'ferien_quelle': de['reisezeit']['ferien_quelle'].replace('Quelle:', 'Source:').replace('Quellen:', 'Sources:'),
        },
        'anreise': {'titel': 'Getting to the airport', 'absaetze': [ACCESS[slug]],
                    'quelle': de['anreise']['quelle'].replace('Quelle:', 'Source:').replace('Quellen:', 'Sources:')},
        'touren_titel': 'Trips that suit a stay in Hurghada',
        'touren_text': 'These four trips fit a week, and the first two are the ones most guests from %s book:' % stadt,
        'touren': touren_en(de['touren']),
        'faq': [
            ['Is there a direct flight from %s to Hurghada?' % stadt,
             'Yes.' if tage_en not in ('not published by the airport', 'not published by the airport as a list', 'not published by the airport for the season') else
             'The airlines fly the route, but the airport does not publish the flight days for the season.'],
            ['On which days does the flight go?', 'Winter 2026/27: %s.' % tage_en],
            ['How long is the flight from %s?' % stadt,
             '%s.' % zeit_en.capitalize() if zeit_en != 'not published by the airport' else 'The airport does not publish a flight time, so this page gives none.'],
            ['Is hotel pickup included?', 'Yes, on our trips pickup and return are in the price, and you pay on the day of the trip.'],
            ['Who arranges the transfer from Hurghada airport?', 'On our trips we do, and it is included. On a package holiday the tour operator usually arranges it; on a flight-only booking you book it separately.'],
        ],
        'weiter': [
            ['/en/hurghada-from-airports.html', 'Hurghada from airports', 'All airports and the driving times'],
            ['/en/airport-transfer-hurghada.html', 'Airport transfer', 'Eleven destinations, one price per vehicle'],
            ['/en/marsa-alam-from-airports.html', 'Marsa Alam from airports', 'The same overview for Marsa Alam'],
            ['/en/flights-egypt.html', 'Find flights', 'Choose a departure airport, prices at Skyscanner'],
        ],
        'quellen': [QUELLE[slug]],
    }


def main():
    n = 0
    for d in sorted(glob.glob(os.path.join(DE, '*.json'))):
        de = json.load(open(d, encoding='utf-8'))
        slug = os.path.basename(d)[:-5]
        if slug not in E:
            print('  ohne englische Fassung:', slug)
            continue
        s = baue(slug, de)
        json.dump(s, open(os.path.join(ZIEL, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        n += 1
    print('geschrieben:', n, 'Datendateien')


if __name__ == '__main__':
    main()
