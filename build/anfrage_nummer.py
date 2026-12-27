#!/usr/bin/env python3
"""Buchungsblock: Anfragenummer, Bestaetigung auf der Seite, feste Bestaetigungszeit.
Ersetzt die Funktion trAnfrage in jeder Seite, die sie enthaelt. Sprache aus
<html lang>, WhatsApp-Nummer aus der bisherigen Funktion uebernommen."""
import glob, re, sys

S = {
 'de': dict(hallo='Hallo Pyramiden Reisen EU, ich interessiere mich für: ', datum='Datum: ', erw='Erwachsene: ',
            kind='Kinder: ', hotel='Hotel: ', nr='Anfragenummer: ',
            drin='Ihre Anfrage {nr} ist eingegangen. Wir bestätigen per WhatsApp innerhalb von 2 Stunden, täglich von 6 bis 22 Uhr.',
            drauss='Ihre Anfrage {nr} ist eingegangen. Wir bestätigen per WhatsApp bis 8 Uhr morgens.',
            klein='Das ist Ihre Anfragenummer, keine Buchungsbestätigung. Die Bestätigung kommt per WhatsApp.'),
 'en': dict(hallo='Hello Pyramiden Reisen EU, I am interested in: ', datum='Date: ', erw='Adults: ',
            kind='Children: ', hotel='Hotel: ', nr='Request number: ',
            drin='Your request {nr} has been received. We confirm by WhatsApp within 2 hours, daily from 6 am to 10 pm.',
            drauss='Your request {nr} has been received. We confirm by WhatsApp by 8 am.',
            klein='This is your request number, not a booking confirmation. The confirmation comes by WhatsApp.'),
 'fr': dict(hallo='Bonjour Pyramiden Reisen EU, je suis intéressé par : ', datum='Date : ', erw='Adultes : ',
            kind='Enfants : ', hotel='Hôtel : ', nr='Numéro de demande : ',
            drin='Votre demande {nr} a bien été reçue. Nous confirmons par WhatsApp dans les 2 heures, tous les jours de 6 h à 22 h.',
            drauss='Votre demande {nr} a bien été reçue. Nous confirmons par WhatsApp avant 8 h du matin.',
            klein='Ceci est votre numéro de demande, pas une confirmation de réservation. La confirmation arrive par WhatsApp.'),
 'ro': dict(hallo='Bună ziua Pyramiden Reisen EU, mă interesează: ', datum='Data: ', erw='Adulți: ',
            kind='Copii: ', hotel='Hotel: ', nr='Număr cerere: ',
            drin='Cererea dumneavoastră {nr} a fost primită. Confirmăm pe WhatsApp în termen de 2 ore, zilnic între 6 și 22.',
            drauss='Cererea dumneavoastră {nr} a fost primită. Confirmăm pe WhatsApp până la ora 8 dimineața.',
            klein='Acesta este numărul cererii, nu o confirmare de rezervare. Confirmarea vine pe WhatsApp.'),
 'hu': dict(hallo='Szia Pyramiden Reisen EU, érdekel: ', datum='Dátum: ', erw='Felnőttek: ',
            kind='Gyerekek: ', hotel='Hotel: ', nr='Kérésazonosító: ',
            drin='A(z) {nr} kérésedet megkaptuk. WhatsAppon 2 órán belül visszaigazoljuk, naponta 6 és 22 óra között.',
            drauss='A(z) {nr} kérésedet megkaptuk. WhatsAppon reggel 8 óráig visszaigazoljuk.',
            klein='Ez a kérésed azonosítója, nem foglalás-visszaigazolás. A visszaigazolás WhatsAppon jön.'),
 'nl': dict(hallo='Hallo Pyramiden Reisen EU, ik ben geïnteresseerd in: ', datum='Datum: ', erw='Volwassenen: ',
            kind='Kinderen: ', hotel='Hotel: ', nr='Aanvraagnummer: ',
            drin='Uw aanvraag {nr} is ontvangen. Wij bevestigen via WhatsApp binnen 2 uur, dagelijks van 6 tot 22 uur.',
            drauss='Uw aanvraag {nr} is ontvangen. Wij bevestigen via WhatsApp voor 8 uur \u2019s ochtends.',
            klein='Dit is uw aanvraagnummer, geen boekingsbevestiging. De bevestiging komt via WhatsApp.'),
 'sv': dict(hallo='Hej Pyramiden Reisen EU, jag är intresserad av: ', datum='Datum: ', erw='Vuxna: ',
            kind='Barn: ', hotel='Hotell: ', nr='Förfråganummer: ',
            drin='Din förfrågan {nr} har kommit in. Vi bekräftar via WhatsApp inom 2 timmar, dagligen 6–22.',
            drauss='Din förfrågan {nr} har kommit in. Vi bekräftar via WhatsApp före klockan 8 på morgonen.',
            klein='Det här är ditt förfråganummer, inte en bokningsbekräftelse. Bekräftelsen kommer via WhatsApp.'),
 'pl': dict(hallo='Dzień dobry Pyramiden Reisen EU, interesuje mnie: ', datum='Data: ', erw='Dorośli: ',
            kind='Dzieci: ', hotel='Hotel: ', nr='Numer zapytania: ',
            drin='Zapytanie {nr} zostało przyjęte. Potwierdzamy na WhatsAppie w ciągu 2 godzin, codziennie od 6 do 22.',
            drauss='Zapytanie {nr} zostało przyjęte. Potwierdzamy na WhatsAppie do godziny 8 rano.',
            klein='To numer zapytania, nie potwierdzenie rezerwacji. Potwierdzenie przychodzi na WhatsAppie.'),
}

def js(lang, nummer):
    s = S.get(lang, S['de'])
    import json
    return ("<script>\n"
 "function trNummer(){var d=new Date(),p=function(n){return ('0'+n).slice(-2)};"
 "return 'HRG-'+p(d.getMonth()+1)+p(d.getDate())+'-'+Math.random().toString(16).slice(2,4).toUpperCase();}\n"
 "function trZeigen(nr){var S=%s;"
 "var alt=document.getElementById('tr-danke');if(alt)alt.parentNode.removeChild(alt);"
 "var h=new Date().toLocaleString('en-GB',{timeZone:'Africa/Cairo',hour12:false});"
 "var std=parseInt(h.slice(12,14),10);var offen=(std>=6&&std<22);"
 "var txt=(offen?S.drin:S.drauss).replace('{nr}',nr);"
 "var box=document.createElement('div');box.id='tr-danke';"
 "box.setAttribute('role','status');box.setAttribute('aria-live','polite');"
 "box.style.cssText='margin:14px 0 0;padding:12px 14px;border:1px solid #bfe3c8;background:#f2fbf5;border-radius:10px;color:#14532d';"
 "box.innerHTML='<p style=\"margin:0 0 6px;font-weight:700\">'+txt+'</p>'+"
 "'<p style=\"margin:0;font-size:.86em;color:#3f6b52\">'+S.klein+'</p>';"
 "var f=document.getElementById('buchung');(f?f.parentNode:document.body).appendChild(box);}\n"
 "function trAnfrage(f){\n"
 " var t=document.title.split('|')[0].trim();\n"
 " var d=f.datum.value, e=f.erwachsene.value, k=f.kinder.value, ho=f.hotel.value;\n"
 " var p=d.split('-'), df=p.length===3?p[2]+'.'+p[1]+'.'+p[0]:d;\n"
 " var S=%s;\n"
 " var nr=trNummer();\n"
 " var m=S.hallo+t+'\\n'+S.datum+df+'\\n'+S.erw+e+'\\n'+S.kind+k+'\\n'+S.hotel+ho+'\\n'+S.nr+nr;\n"
 " trZeigen(nr);\n"
 " window.open('https://wa.me/%s?text='+encodeURIComponent(m),'_blank');\n"
 " return false;\n"
 "}\n</script>") % (json.dumps(s, ensure_ascii=False), json.dumps(s, ensure_ascii=False), nummer)

n = 0
for f in glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/*/*.html') + glob.glob('*/*/*/*.html'):
    t = open(f, encoding='utf-8').read()
    m = re.search(r'<script>\s*\n?function trAnfrage\(f\)\{.*?\n?</script>', t, re.S)
    if not m:
        continue
    nummer = re.search(r'wa\.me/(\d+)', m.group(0))
    nummer = nummer.group(1) if nummer else '201026134719'
    lang = re.search(r'<html lang="([a-z]{2})"', t)
    lang = lang.group(1) if lang else 'de'
    neu = js(lang, nummer)
    t2 = t[:m.start()] + neu + t[m.end():]
    if t2 != t:
        open(f, 'w', encoding='utf-8').write(t2)
        n += 1
print("Seiten mit neuer Anfragefunktion:", n)
