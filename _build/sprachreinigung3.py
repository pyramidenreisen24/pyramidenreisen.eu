#!/usr/bin/env python3
"""Restliche deutsche Alt-Texte und aria-Labels auf nicht-deutschen Seiten."""
import re, glob

def lang(s):
    m = re.search(r'<html[^>]*lang="([a-zA-Z-]+)"', s)
    return m.group(1).lower()[:2] if m else '?'

T = {
 'pl': {
  'Hula Hula Island Hurghada – Bootstour mit Schnorcheln und Strandzeit': 'Hula Hula Island Hurghada – rejs z snorkelingiem i czasem na plaży',
  'Amwaj Island Hurghada – Bootstour mit Schnorcheln und Mittagessen': 'Amwaj Island Hurghada – rejs z snorkelingiem i obiadem',
  'Orange Bay Hurghada Ausflug 2027': 'Orange Bay Hurghada – wycieczka 2027',
  'Glasbodenboot Hurghada – das Riff, ohne nass zu werden': 'Łódź z przeszklonym dnem w Hurghadzie – rafa bez moczenia się',
  'Jeep-Safari nach Om Dalfa – Wüste, Kamele und Abendessen': 'Safari jeepem do Om Dalfa – pustynia, wielbłądy i kolacja',
  'Wüste bei Hurghada mit Geröll und Bergen': 'Pustynia pod Hurghadą – kamienie i góry',
  'Berge und Geröll in der Wüste bei Hurghada': 'Góry i kamienie na pustyni pod Hurghadą',
  'Wüste bei Hurghada mit Bergen und Geröll': 'Pustynia pod Hurghadą z górami i kamieniami',
  'Luftaufnahme der Bucht von Abu Dabbab mit Liegen und Booten': 'Zdjęcie z powietrza zatoki Abu Dabbab z leżakami i łodziami',
  'Eingangshalle mit bemalter Kuppel, einem Wandbild einer geflügelten ägyptischen Göttin vor Pyramiden und Sphinx und Regalen mit Pflegeprodukten links und rechts': 'Hol wejściowy z malowaną kopułą, malowidłem skrzydlatej egipskiej bogini na tle piramid i sfinksa oraz regałami z kosmetykami po obu stronach',
  'Glastür mit dem Schild Sultan Vip und der Aufschrift A Turkish Bath': 'Szklane drzwi z tablicą Sultan Vip i napisem A Turkish Bath',
  'Hammam mit rundem Marmortisch in der Mitte, Blütenkranz und einer Kuppel mit Himmelsmotiv': 'Hammam z okrągłym marmurowym stołem pośrodku, wieńcem kwiatów i kopułą z motywem nieba',
  'Massageraum mit zwei Liegen, gefalteten Handtüchern und einem Wandbild mit stilisierten Figuren': 'Sala masażu z dwoma łóżkami, złożonymi ręcznikami i malowidłem ze stylizowanymi postaciami',
  'Spa-Suite mit Whirlpool, zwei Massageliegen und einem Wandbild mit aufgeschichteten Steinen': 'Apartament spa z jacuzzi, dwoma łóżkami do masażu i malowidłem z ułożonymi kamieniami',
  'Hammam mit Marmorbänken an den Wänden, einem runden Tisch mit Handtüchern und einer farbig beleuchteten Kuppel': 'Hammam z marmurowymi ławami przy ścianach, okrągłym stołem z ręcznikami i kolorowo oświetloną kopułą',
  'Massageraum mit zwei Liegen, rosa Handtüchern und einem Wandbild mit Orchideen und Steinen': 'Sala masażu z dwoma łóżkami, różowymi ręcznikami i malowidłem z orchideami i kamieniami',
  'Whirlpool und Massageliege in der Spa-Suite, daneben ein Regal mit Pflegeprodukten': 'Jacuzzi i łóżko do masażu w apartamencie spa, obok regał z kosmetykami',
  'Zwei Reiter mit ihren Pferden am Strand': 'Dwoje jeźdźców z końmi na plaży',
  'Geröllfeld und Felswände im Wadi bei Umm al-Dalfa': 'Kamieniste pole i skalne ściany w wadi przy Umm al-Dalfa',
  'Lagune von El Gouna mit Steg und Uferpromenade': 'Laguna El Gouna z pomostem i promenadą',
  'Bucht mit Sandstrand und Booten bei Hurghada': 'Zatoka z piaszczystą plażą i łodziami pod Hurghadą',
  'Quad-Gruppe in der Wüste bei Makadi Bay am Nachmittag': 'Grupa na quadach na pustyni przy Makadi Bay po południu',
  'Kreuzfahrtschiff auf dem Nil zwischen Luxor und Assuan': 'Statek wycieczkowy na Nilu między Luksorem i Asuanem',
  'Oberdeck des Submarine-Boots mit Pool und Sitzplätzen': 'Górny pokład statku Submarine z basenem i miejscami do siedzenia',
  'Innenraum des Bootes mit Tischen für das Buffet': 'Wnętrze statku ze stołami do bufetu',
  'Strand der Amwaj Island mit Sonnenschirmen, Liegen und flachem türkisfarbenem Wasser': 'Plaża Amwaj Island z parasolami, leżakami i płytką turkusową wodą',
  'Schilfsonnenschirme mit Liegen und Auflagen am Strand der Amwaj Island': 'Trzcinowe parasole z leżakami i materacami na plaży Amwaj Island',
 },
 'sv': {
  'Orange Bay Hurghada Ausflug 2027': 'Orange Bay Hurghada – utflykt 2027',
  'Strand der Amwaj Island mit Sonnenschirmen, Liegen und flachem türkisfarbenem Wasser': 'Stranden på Amwaj Island med parasoller, solstolar och grunt turkost vatten',
  'Schilfsonnenschirme mit Liegen und Auflagen am Strand der Amwaj Island': 'Vassparasoller med solstolar och dynor på stranden av Amwaj Island',
  'Zwei Kinder mit ihren Fängen an Bord des Angelboots': 'Två barn med sin fångst ombord på fiskebåten',
  'Große Fische und Korallen im Becken des Aquariums': 'Stora fiskar och koraller i akvariets bassäng',
  'Zwei Kinder im Tunnel des Aquariums mit Blick auf Rochen': 'Två barn i akvariets tunnel med utsikt mot rockor',
  'Haie und bunte Korallen im großen Aquariumbecken': 'Hajar och färgglada koraller i akvariets stora bassäng',
 },
 'hu': {
  'Orange Bay Hurghada Ausflug 2027': 'Orange Bay Hurghada – kirándulás 2027',
  'Jeep-Safari nach Om Dalfa – Wüste, Kamele und Abendessen': 'Jeep-szafari Om Dalfába – sivatag, tevék és vacsora',
  'Buggytour Makadi Bay – Wüste und Rotes Meer': 'Buggy-túra Makadi Bay – sivatag és Vörös-tenger',
 },
 'nl': {'Orange Bay Hurghada Ausflug 2027': 'Orange Bay Hurghada – excursie 2027'},
 'en': {'Abu Dabbab ab Marsa Alam anfragen': 'Enquire about Abu Dabbab from Marsa Alam',
        'Abu Dabbab from Marsa Alam anfragen': 'Enquire about Abu Dabbab from Marsa Alam',
        '>Startseite<': '>Home<'},
 'ro': {'Abu Dabbab ab Marsa Alam anfragen': 'Solicită Abu Dabbab din Marsa Alam',
        'Abu Dabbab din Marsa Alam anfragen': 'Solicită Abu Dabbab din Marsa Alam',
        'Cairo ab Marsa Alam anfragen': 'Solicită Cairo din Marsa Alam',
        'Luxor ab Marsa Alam anfragen': 'Solicită Luxor din Marsa Alam',
        'Privates Speedboot anfragen': 'Solicită barca rapidă privată'},
}
n = 0
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith('egypt-2027/ar'): continue
    s = open(f, encoding='utf-8').read()
    L = lang(s)
    if L not in T: continue
    vorher = s
    for a, b in T[L].items():
        s = s.replace(a, b)
    if s != vorher:
        open(f, 'w', encoding='utf-8').write(s); n += 1
print("Seiten geändert:", n)
