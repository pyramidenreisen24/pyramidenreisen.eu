#!/usr/bin/env python3
"""Erzeugt /tagesplaner.html aus build/reiseplaner-daten.json.

Der Planer ist statisch: die Touren stehen im HTML, gerechnet wird im Browser.
Er zeigt keine Preise (die stehen auf den Tour-Seiten und werden im Chat
bestätigt) und bucht nichts. Grundlage der Dauer ist dieselbe Datendatei, aus
der auch /reiseplaner.html gebaut wird.
"""
import json, os, re, html, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
HUBS = {'bootstouren-inseln-hurghada.html','touren-hurghada.html','quad-touren-hurghada.html',
        'schnorchelausfluege-hurghada.html','wuestensafaris-hurghada.html','kultur-geschichte-hurghada.html',
        'private-bootstouren-hurghada.html','delfin-aktivitaeten-hurghada.html','wassersport-hurghada.html',
        'seereisen-hurghada.html','tauchen-padi-hurghada.html','nilkreuzfahrten-hurghada.html','pakete.html'}
INTERESSEN = [('meer', 'Meer und Inseln'), ('wueste', 'Wüste'), ('kultur', 'Kultur'), ('tauchen', 'Tauchen')]


def minutes(d):
    d = (d or '').strip().lower()
    if not d:
        return 0
    if 'ganzer tag' in d or d.startswith('1 tag'):
        return 600
    m = re.findall(r'(\d{1,2})(?:[,.](\d))?', d)
    if not m:
        return 0
    vals = [int(a) + (int(b) / 10 if b else 0) for a, b in m]
    v = max(vals)
    return int(round(v * 60))


def load_trips():
    rows = json.load(open('build/reiseplaner-daten.json', encoding='utf-8'))
    trips = [r for r in rows
             if r['interessen'] and r['preis'] and not r['tage']
             and r['url'].lstrip('/') not in HUBS
             and not re.search(r'marsa-alam|safaga|el-quseir|soma-bay|port-ghalib', r['url'])]
    out = []
    for t in trips:
        mins = minutes(t['dauer'])
        if mins < 45:
            continue
        slug = t['url'].lstrip('/').replace('.html', '')
        out.append({'url': t['url'], 'name': html.unescape(t['name']), 'dauer': t['dauer'],
                    'min': mins, 'slug': slug, 'interessen': t['interessen']})
    out.sort(key=lambda x: (x['interessen'][0] if x['interessen'] else 'z', x['min']))
    return out


def shell():
    s = open('reiseplaner.html', encoding='utf-8').read()
    head_end = s.find('</head>')
    head = s[:head_end]
    top = s[head_end:s.find('<h1')]
    foot = s[s.find('<footer'):]
    if '<main' in top and '</main>' not in foot:
        foot = '</main>\n' + foot
    head = re.sub(r'(?is)<title>.*?</title>',
                  '<title>Tagesplaner Hurghada: einen Tag aus unseren Touren zusammenstellen</title>', head, count=1)
    desc = ('Tagesplaner für Hurghada: Startzeit und Touren wählen, die Seite stellt daraus einen Tagesablauf '
            'zusammen, mit Dauer und Reihenfolge. Keine Buchung, keine Zahlung, keine Verfügbarkeit.')
    head = re.sub(r'(?is)(<meta name="description" content=")[^"]*(")',
                  lambda m: m.group(1) + desc + m.group(2), head, count=1)
    head = re.sub(r'(?is)(<meta property="og:title" content=")[^"]*(")',
                  lambda m: m.group(1) + 'Tagesplaner Hurghada' + m.group(2), head, count=1)
    head = re.sub(r'(?is)(<meta property="og:description" content=")[^"]*(")',
                  lambda m: m.group(1) + desc + m.group(2), head, count=1)
    head = re.sub(r'(?is)(<meta property="og:url" content=")[^"]*(")',
                  lambda m: m.group(1) + 'https://pyramidenreisen.eu/tagesplaner.html' + m.group(2), head, count=1)
    head = re.sub(r'(?is)(<link rel="canonical" href=")[^"]*(")',
                  lambda m: m.group(1) + 'https://pyramidenreisen.eu/tagesplaner.html' + m.group(2), head, count=1)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', '', head)
    head = head.replace('<link rel="canonical"',
        '<link rel="alternate" hreflang="de" href="https://pyramidenreisen.eu/tagesplaner.html">\n'
        '<link rel="alternate" hreflang="x-default" href="https://pyramidenreisen.eu/tagesplaner.html">\n'
        '<link rel="canonical"', 1)
    return head, top, foot


def fmt_dauer(m):
    if m >= 600:
        return 'ganzer Tag'
    h, mm = divmod(m, 60)
    if h and mm:
        return '%d,5 Std' % h if mm == 30 else '%d Std %d Min' % (h, mm)
    if h:
        return '%d Std' % h
    return '%d Min' % mm


def main():
    trips = load_trips()
    head, top, foot = shell()
    groups = []
    for key, label in INTERESSEN:
        items = [t for t in trips if key in t['interessen']]
        if items:
            groups.append((label, items))
    known = {t['slug'] for t in trips}
    rest = [t for t in trips if not any(k in t['interessen'] for k, _ in INTERESSEN)]
    if rest:
        groups.append(('Weitere Touren', rest))

    li = []
    for label, items in groups:
        li.append('<li class="tp-group">%s</li>' % html.escape(label))
        for t in items:
            li.append(
                '<li><input type="checkbox" id="tp-%s" value="%s" data-tour="%s" data-url="%s" data-title="%s" data-min="%d">'
                '<label for="tp-%s">%s<span class="sl-sub">%s</span></label></li>'
                % (t['slug'], t['slug'], t['slug'], t['url'], html.escape(t['name'], quote=True), t['min'],
                   t['slug'], html.escape(t['name']), html.escape(t['dauer'])))

    strings = json.dumps({
        'intro': 'Hallo, ich möchte diesen Tag so planen:',
        'start': 'Start', 'pause': 'Pause und Transfer (angenommen 45 Min)',
        'date': 'Datum', 'people': 'Personen', 'hotel': 'Hotel', 'note': 'Notiz',
        'ask': 'Bitte sagt mir, ob die Zeiten so passen und was der Tag kostet.',
        'subject': 'Tagesplan Hurghada',
        'end': 'voraussichtliches Ende', 'total': 'Gesamt',
        'over': 'Der Tag wird länger als 22 Uhr. Wir schlagen Ihnen dann eine Aufteilung auf zwei Tage vor.',
        'whole': 'Zwei Touren mit ganzem Tag passen nicht in einen Tag. Wir schlagen Ihnen eine Aufteilung vor.',
        'none': 'Noch keine Tour gewählt.'
    }, ensure_ascii=False)

    body = f'''<h1>Tagesplaner: ein Tag in Hurghada</h1>

<div class="card">
<p>Sie wissen, wie viele Tage Sie haben, aber nicht, was an einen Tag passt? Wählen Sie hier eine Startzeit und die Touren,
die Sie interessieren. Die Seite stellt daraus einen Tagesablauf zusammen: in welcher Reihenfolge es sinnvoll ist, wie lange
jede Tour dauert und wann der Tag voraussichtlich endet.</p>
<p>Die Dauer stammt von den Tour-Seiten. Die Abholzeit bestätigen wir mit der Buchung, weil sie von Ihrem Hotel abhängt.
Preise stehen hier nicht: sie stehen auf jeder Tour-Seite und wir bestätigen sie im Chat. Es wird nichts gebucht und nichts
berechnet.</p>
<p style="margin:12px 0 0"><a class="btn" href="#tp-form" style="display:inline-block;background:#0077b6;color:#fff;padding:12px 20px;border-radius:8px;font-weight:700;text-decoration:none">Zum Planer</a></p>
</div>

<form class="card" id="tp-form" style="scroll-margin-top:80px" action="#" method="get" onsubmit="return false">
<script type="application/json" id="tp-strings">{strings}</script>
<h2 style="margin-top:0">1. Startzeit und Gruppe</h2>
<div class="planner-fields">
<div><label for="tp-start">Start am Morgen</label>
<select id="tp-start">
<option value="07:00">07:00</option><option value="08:00" selected>08:00</option>
<option value="09:00">09:00</option><option value="10:00">10:00</option>
<option value="11:00">11:00</option><option value="12:00">12:00</option>
<option value="14:00">14:00</option>
</select><span class="date-hint">Abholung am Hotel</span></div>
<div><label for="tp-date">Datum</label><input type="date" id="tp-date" name="date"><span class="date-hint">TT.MM.JJJJ</span></div>
<div><label for="tp-people">Personen</label><input type="number" id="tp-people" name="people" min="1" max="40" placeholder="2"></div>
<div><label for="tp-hotel">Hotel</label><input type="text" id="tp-hotel" name="hotel" placeholder="Name Ihres Hotels"></div>
</div>

<h2 style="margin-top:28px">2. Was möchten Sie an diesem Tag machen?</h2>
<ul class="sightlist">
{chr(10).join(li)}
</ul>
<p class="planner-count"><span id="tp-count">0</span> ausgewählt</p>

<h2 style="margin-top:28px">3. Ihr Tagesablauf</h2>
<div class="tp-plan" id="tp-plan" aria-live="polite"></div>
<div class="planner-msg" id="tp-preview"></div>
<div class="planner-bar">
<a class="cta-wa" id="tp-wa" href="https://wa.me/201026134719" target="_blank" rel="noopener noreferrer">Per WhatsApp schicken</a>
<a class="cta-mail" id="tp-mail" href="mailto:pyramidenreisende@gmail.com">Kein WhatsApp? Per E-Mail</a>
</div>
<p class="smallnote">Das ist keine Buchung und keine Zahlung. Die Auswahl bleibt in Ihrem Browser. Was Sie hier sehen, ist ein Vorschlag;
wir bestätigen Zeiten, Reihenfolge und Preis, bevor etwas fest ist.</p>
</form>

<div class="card">
<h2>Wie es weitergeht</h2>
<p>Wir antworten rund um die Uhr; das Büro ist täglich von 6 bis 22 Uhr besetzt. Meist kommt innerhalb einer Stunde eine
Nachricht zurück: ob die Zeiten so passen, wo wir Sie abholen und was der Tag kostet. Bezahlt wird erst vor Ort nach dem Ausflug,
ohne Anzahlung.</p>
<p><a href="/reiseplaner.html">Reiseplaner: die ganze Woche aus unseren Touren</a></p>
<p><a href="/touren-hurghada.html">Alle Touren in Hurghada im Überblick</a></p>
</div>

<div class="card faq">
<h2>Häufige Fragen</h2>
<details><summary>Warum stehen hier keine Preise?</summary><p>Weil der Preis von der Personenzahl, vom Boot und vom Tag abhängt. Auf jeder Tour-Seite steht der Preis, den wir aufrufen; im Chat bestätigen wir ihn für Ihren Tag.</p></details>
<details><summary>Passen zwei Touren in einen Tag?</summary><p>Oft ja, wenn eine davon kurz ist: Quad am Vormittag und eine Bootstour am Nachmittag zum Beispiel. Der Planer zeigt Ihnen, ob es zeitlich aufgeht.</p></details>
<details><summary>Warum steht die Abholzeit nicht fest?</summary><p>Weil sie vom Hotel abhängt. Wir holen Sie direkt am Hotel ab und nennen die genaue Uhrzeit mit der Bestätigung.</p></details>
<details><summary>Wird hier etwas gebucht oder gespeichert?</summary><p>Nein. Der Planer rechnet nur im Browser. Erst wenn Sie auf WhatsApp oder E-Mail klicken, geht Ihr Plan an uns.</p></details>
</div>

<style>
.tp-plan{{margin:0 0 18px}}
.tp-plan .tp-empty{{color:#4D6875;font-size:15px;margin:0}}
.tp-plan ol{{list-style:none;margin:0;padding:0}}
.tp-plan li{{display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-top:1px solid #e6eef5;font-size:15px;line-height:1.5}}
.tp-plan li:first-child{{border-top:0}}
.tp-plan li b{{color:#0b3a5a}}
.tp-plan .tp-time{{flex:0 0 104px;font-variant-numeric:tabular-nums;font-weight:700;color:#0077b6;white-space:nowrap}}
.tp-plan li.tp-gap{{color:#4D6875;font-size:13.5px}}
.tp-plan li.tp-gap .tp-time{{color:#4D6875;font-weight:400}}
.tp-plan .tp-sum{{margin:12px 0 0;padding:12px 14px;background:#eef5fb;border:1px solid #dbe8f3;border-radius:10px;font-size:15px;font-weight:700;color:#0b3a5a}}
.tp-plan .tp-warn{{margin:10px 0 0;padding:12px 14px;background:#fff4e0;border:1px solid #ffd699;border-radius:10px;font-size:14px;color:#7a4a00}}
.sightlist .tp-group{{list-style:none;margin:16px 0 6px -18px;font-weight:700;color:#0b3a5a;font-size:15px}}
.sightlist li{{margin-bottom:4px}}
@media(max-width:640px){{.tp-plan .tp-time{{flex-basis:96px;font-size:14px}}}}
.sightlist{{list-style:none;padding:0;margin:0}}
.sightlist li{{display:flex;align-items:flex-start;gap:10px;padding:10px 0;border-bottom:1px solid #e6eef5}}
.sightlist li:last-child{{border-bottom:0}}
.sightlist input{{margin-top:5px;width:20px;height:20px;flex:0 0 auto}}
.sightlist label{{flex:1 1 auto;line-height:1.45}}
.sightlist .sl-sub{{display:block;font-size:13px;color:#5a7a8c}}
.planner-fields{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px}}
.planner-fields label{{font-size:14px;color:#33566f;display:block;margin-bottom:4px}}
.planner-fields input,.planner-fields select{{width:100%;box-sizing:border-box;padding:10px;border:1px solid #c9dceb;border-radius:8px;font-size:15px;font-family:inherit}}
.planner-count{{font-weight:bold;color:#023e8a;margin:16px 0 0}}
.planner-msg{{margin-top:16px;padding:14px;background:#f4f8fc;border:1px dashed #b9d8ec;border-radius:10px;white-space:pre-wrap;font-size:14px;color:#12324f}}
.planner-bar{{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:center;margin-top:14px}}
.cta-wa{{display:inline-block;background:#0E7A3F;color:#fff;font-weight:bold;padding:15px 26px;border-radius:10px;font-size:17px;text-decoration:none}}
.cta-mail{{display:inline-block;margin-top:10px;color:#0077b6;font-size:15px}}
.smallnote{{font-size:12.5px;color:#4D6875;margin-top:12px}}
@media(max-width:640px){{.planner-fields{{grid-template-columns:1fr}}}}
</style>
'''

    page = head + '</head>\n' + top + '<main class="container">\n' + body + '</main>\n' + foot
    if 'tagesplaner.js' not in page:
        page = page.replace('</body>', '<script src="/assets/tagesplaner.js?v=20261227a" defer></script>\n</body>', 1)
    open('tagesplaner.html', 'w', encoding='utf-8').write(page)
    print('tagesplaner.html geschrieben,', len(trips), 'Tagestouren')


if __name__ == '__main__':
    main()
