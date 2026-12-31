/* Cookie-Einwilligung: Banner, echte Einstellungen, Steuerung von Google Analytics.
   Speichert die Wahl unter tr_consent_v2 (Kategorien) und tr_consent_v1 (ja/nein, fuer das
   Inline-Snippet im <head> aller Seiten). Ohne Zustimmung wird gtag.js nicht geladen. */
(function () {
  "use strict";
  var KEY = "tr_consent_v2", OLD = "tr_consent_v1", D = document;

  var T = {
    de: {title:"Cookie-Einstellungen",intro:"Sie entscheiden, welche Cookies diese Website verwenden darf. Ihre Auswahl gilt für alle Seiten dieser Website und lässt sich jederzeit ändern.",necessary:"Notwendig",necessaryDesc:"Für den Betrieb der Website erforderlich, zum Beispiel das Speichern Ihrer Cookie-Auswahl. Diese Kategorie ist immer aktiv.",stats:"Statistik",statsDesc:"Google Analytics 4: anonyme Reichweitenmessung, welche Seiten aufgerufen werden. Dabei werden Daten an Google übertragen. Ohne Ihre Zustimmung wird Google Analytics nicht geladen.",save:"Auswahl speichern",onlyNecessary:"Nur notwendige",close:"Schließen",link:"Cookie-Einstellungen",settings:"Einstellungen",alwaysOn:"Immer aktiv",bannerText:"Wir nutzen Google Analytics, um zu verstehen, wie unsere Seiten genutzt werden. Dabei werden Daten an Google übertragen.",bannerLink:"/datenschutz.html",bannerLinkText:"Datenschutzerklärung",ok:"Akzeptieren",no:"Ablehnen"},
    en: {title:"Cookie settings",intro:"You decide which cookies this website may use. Your choice applies to every page of this website and can be changed at any time.",necessary:"Necessary",necessaryDesc:"Required to run the website, for example to store your cookie choice. This category is always active.",stats:"Statistics",statsDesc:"Google Analytics 4: anonymous measurement of which pages are visited. Data is transferred to Google. Without your consent Google Analytics is not loaded.",save:"Save choice",onlyNecessary:"Necessary only",close:"Close",link:"Cookie settings",settings:"Settings",alwaysOn:"Always active",bannerText:"We use Google Analytics to understand how our pages are used. Data is transferred to Google.",bannerLink:"/en/privacy.html",bannerLinkText:"Privacy policy",ok:"Accept",no:"Decline"},
    ro: {title:"Setări cookie",intro:"Dumneavoastră decideți ce cookie-uri poate folosi acest site. Alegerea se aplică tuturor paginilor site-ului și poate fi modificată oricând.",necessary:"Necesare",necessaryDesc:"Necesare pentru funcționarea site-ului, de exemplu pentru salvarea alegerii dumneavoastră. Această categorie este întotdeauna activă.",stats:"Statistici",statsDesc:"Google Analytics 4: măsurarea anonimă a traficului, ce pagini sunt vizitate. Datele sunt transmise către Google. Fără consimțământul dumneavoastră, Google Analytics nu este încărcat.",save:"Salvează alegerea",onlyNecessary:"Doar necesare",close:"Închide",link:"Setări cookie",settings:"Setări",alwaysOn:"Întotdeauna activ",bannerText:"Folosim Google Analytics pentru a înțelege cum sunt utilizate paginile noastre. Datele sunt transmise către Google.",bannerLink:"/ro/confidentialitate.html",bannerLinkText:"Politica de confidențialitate",ok:"Acceptă",no:"Refuz"},
    fr: {title:"Paramètres des cookies",intro:"Vous décidez quels cookies ce site peut utiliser. Votre choix s'applique à toutes les pages du site et peut être modifié à tout moment.",necessary:"Nécessaires",necessaryDesc:"Indispensables au fonctionnement du site, par exemple pour enregistrer votre choix. Cette catégorie est toujours active.",stats:"Statistiques",statsDesc:"Google Analytics 4 : mesure anonyme de la fréquentation, quelles pages sont consultées. Des données sont transmises à Google. Sans votre accord, Google Analytics n'est pas chargé.",save:"Enregistrer le choix",onlyNecessary:"Nécessaires uniquement",close:"Fermer",link:"Paramètres des cookies",settings:"Paramètres",alwaysOn:"Toujours actif",bannerText:"Nous utilisons Google Analytics pour comprendre comment nos pages sont utilisées. Des données sont transmises à Google.",bannerLink:"/fr/confidentialite.html",bannerLinkText:"Politique de confidentialité",ok:"Accepter",no:"Refuser"},
    nl: {title:"Cookie-instellingen",intro:"U bepaalt welke cookies deze website mag gebruiken. Uw keuze geldt voor alle pagina's van de website en is altijd te wijzigen.",necessary:"Noodzakelijk",necessaryDesc:"Nodig om de website te laten werken, bijvoorbeeld om uw keuze te bewaren. Deze categorie staat altijd aan.",stats:"Statistieken",statsDesc:"Google Analytics 4: anonieme meting van het aantal bezoeken en welke pagina's worden bekeken. Daarbij worden gegevens naar Google verzonden. Zonder uw toestemming wordt Google Analytics niet geladen.",save:"Keuze opslaan",onlyNecessary:"Alleen noodzakelijke",close:"Sluiten",link:"Cookie-instellingen",settings:"Instellingen",alwaysOn:"Altijd actief",bannerText:"Wij gebruiken Google Analytics om te begrijpen hoe onze pagina's worden gebruikt. Daarbij worden gegevens naar Google verzonden.",bannerLink:"/nl/privacy.html",bannerLinkText:"Privacybeleid",ok:"Accepteren",no:"Weigeren"},
    pl: {title:"Ustawienia plików cookie",intro:"Decydujesz, których plików cookie może używać ta strona. Wybór dotyczy wszystkich stron serwisu i można go zmienić w każdej chwili.",necessary:"Niezbędne",necessaryDesc:"Wymagane do działania strony, na przykład do zapisania Twojego wyboru. Ta kategoria jest zawsze aktywna.",stats:"Statystyka",statsDesc:"Google Analytics 4: anonimowy pomiar ruchu, które strony są odwiedzane. Dane są przekazywane do Google. Bez Twojej zgody Google Analytics nie jest ładowany.",save:"Zapisz wybór",onlyNecessary:"Tylko niezbędne",close:"Zamknij",link:"Ustawienia plików cookie",settings:"Ustawienia",alwaysOn:"Zawsze aktywne",bannerText:"Używamy Google Analytics, aby zrozumieć, jak wykorzystywane są nasze strony. Przy tym dane są przekazywane do Google.",bannerLink:"/pl/prywatnosc.html",bannerLinkText:"Polityka prywatności",ok:"Akceptuję",no:"Odrzucam"},
    hu: {title:"Cookie-beállítások",intro:"Ön dönti el, milyen cookie-kat használhat ez a weboldal. A választás a weboldal minden oldalára érvényes, és bármikor módosítható.",necessary:"Szükséges",necessaryDesc:"Az oldal működéséhez szükséges, például a választás tárolásához. Ez a kategória mindig aktív.",stats:"Statisztika",statsDesc:"Google Analytics 4: névtelen forgalommérés, mely oldalakat látogatják. Eközben adatok kerülnek a Google-höz. Hozzájárulása nélkül a Google Analytics nem töltődik be.",save:"Választás mentése",onlyNecessary:"Csak a szükségesek",close:"Bezárás",link:"Cookie-beállítások",settings:"Beállítások",alwaysOn:"Mindig aktív",bannerText:"Google Analyticset használunk, hogy megértsük, hogyan használják az oldalainkat. Eközben adatok kerülnek a Google-höz.",bannerLink:"/hu/adatvedelem.html",bannerLinkText:"Adatvédelmi tájékoztató",ok:"Elfogadom",no:"Elutasítom"},
    sv: {title:"Cookie-inställningar",intro:"Du bestämmer vilka cookies den här webbplatsen får använda. Ditt val gäller alla sidor på webbplatsen och kan ändras när som helst.",necessary:"Nödvändiga",necessaryDesc:"Krävs för att webbplatsen ska fungera, till exempel för att spara ditt val. Den här kategorin är alltid aktiv.",stats:"Statistik",statsDesc:"Google Analytics 4: anonym mätning av trafiken, vilka sidor som besöks. Då överförs data till Google. Utan ditt samtycke laddas inte Google Analytics.",save:"Spara valet",onlyNecessary:"Endast nödvändiga",close:"Stäng",link:"Cookie-inställningar",settings:"Inställningar",alwaysOn:"Alltid aktiv",bannerText:"Vi använder Google Analytics för att förstå hur våra sidor används. Då överförs data till Google.",bannerLink:"/sv/dataskydd.html",bannerLinkText:"Integritetspolicy",ok:"Acceptera",no:"Avböj"},
    ar: {title:"إعدادات الكوكيز",intro:"أنت تقرر أي ملفات تعريف ارتباط يمكن لهذا الموقع استخدامها. ينطبق اختيارك على جميع صفحات الموقع ويمكن تغييره في أي وقت.",necessary:"ضروري",necessaryDesc:"مطلوب لتشغيل الموقع، مثل حفظ اختيارك. هذه الفئة مفعّلة دائمًا.",stats:"الإحصاءات",statsDesc:"Google Analytics 4: قياس مجهول للزيارات وأي الصفحات تُزار. تُرسل البيانات إلى Google. بدون موافقتك لا يتم تحميل Google Analytics.",save:"حفظ الاختيار",onlyNecessary:"الضروري فقط",close:"إغلاق",link:"إعدادات الكوكيز",settings:"الإعدادات",alwaysOn:"مفعّل دائمًا",bannerText:"نستخدم Google Analytics لفهم كيفية استخدام صفحاتنا، وتُرسل البيانات إلى Google.",bannerLink:"/en/privacy.html",bannerLinkText:"سياسة الخصوصية",ok:"موافق",no:"رفض"}
  };
  var lang = (D.documentElement.getAttribute("lang") || "de").toLowerCase().slice(0, 2);
  var t = T[lang] || T.de;

  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function state() {
    var raw = get(KEY);
    if (raw) { try { var o = JSON.parse(raw); return { decided: true, stats: !!o.statistics }; } catch (e) {} }
    var old = get(OLD);
    if (old) return { decided: true, stats: old === "granted" };
    return { decided: false, stats: false };
  }
  function saveState(stats) {
    set(KEY, JSON.stringify({ necessary: true, statistics: !!stats, ts: new Date().toISOString() }));
    set(OLD, stats ? "granted" : "denied");
  }
  function clearGaCookies() {
    var hosts = [location.hostname, "." + location.hostname, "pyramidenreisen.eu", ".pyramidenreisen.eu"], parts = D.cookie ? D.cookie.split(";") : [], i, n, k;
    for (i = 0; i < parts.length; i++) {
      n = parts[i].split("=")[0].replace(/^\s+/, "");
      if (!/^(_ga|_gid|_gat)/.test(n)) continue;
      for (k = 0; k < hosts.length; k++) D.cookie = n + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/; domain=" + hosts[k];
      D.cookie = n + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
    }
  }
  function applyConsent(stats) {
    if (typeof window.gtag === "function") window.gtag("consent", "update", { analytics_storage: stats ? "granted" : "denied" });
    if (stats) { try { window.dispatchEvent(new Event("tr-consent-granted")); } catch (e) {} }
    else clearGaCookies();
  }
  function commit(stats, done) {
    var before = state().stats;
    saveState(stats);
    var bar = D.getElementById("tr-consent"); if (bar) remove(bar);   /* Banner verschwindet, sobald eine Wahl gespeichert ist */
    if (stats === before) { applyConsent(stats); done(); return; }
    if (!stats) { applyConsent(false); location.reload(); return; }   /* aus: Seite neu laden, damit gtag.js sicher nicht laeuft */
    applyConsent(true); done();                                       /* an: Analytics jetzt laden */
  }

  /* ---------- Stil ---------- */
  function style() {
    if (D.getElementById("tr-cs-style")) return;
    var s = D.createElement("style"); s.id = "tr-cs-style";
    s.textContent =
      ".tr-consent-open{background:none;border:0;padding:0;margin:0;font:inherit;color:inherit;text-decoration:none;cursor:pointer;white-space:nowrap}" +
      ".tr-consent-open:hover{text-decoration:underline}" +
      ".tr-consent-open:focus-visible{outline:2px solid currentColor;outline-offset:2px}" +
      "#tr-cs-overlay{position:fixed;inset:0;top:0;right:0;bottom:0;left:0;background:rgba(4,20,34,.62);z-index:2147483600;display:flex;align-items:center;justify-content:center;padding:16px}" +
      "#tr-cs-dialog{background:#fff;color:#12324f;max-width:560px;width:100%;max-height:88vh;overflow:auto;border-radius:12px;padding:22px 22px 18px;box-shadow:0 12px 44px rgba(0,0,0,.4);font:15px/1.55 Arial,Helvetica,sans-serif;text-align:left}" +
      "#tr-cs-dialog:focus{outline:3px solid #ffb703;outline-offset:2px}" +
      "#tr-cs-dialog h2{margin:0 0 8px;padding-right:40px;font-size:1.22rem;color:#0b3a5a}" +
      "#tr-cs-dialog p{margin:0 0 12px;font-size:.95rem}" +
      ".tr-cs-cat{border:1px solid #dbe6ef;border-radius:10px;padding:12px 14px;margin:0 0 10px;background:#fbfdff}" +
      ".tr-cs-row{display:flex;align-items:flex-start;gap:10px}" +
      ".tr-cs-row input{width:20px;height:20px;margin:2px 0 0;flex:0 0 auto;accent-color:#0b3a5a}" +
      ".tr-cs-name{font-weight:700;font-size:.98rem;display:block}" +
      ".tr-cs-desc{display:block;font-size:.88rem;color:#3f586d;margin-top:3px}" +
      ".tr-cs-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}" +
      "#tr-cs-dialog button{border-radius:8px;padding:10px 14px;font-size:.95rem;cursor:pointer;border:1px solid #0b3a5a;background:#0b3a5a;color:#fff;font-weight:700}" +
      "#tr-cs-dialog button.tr-cs-second{background:#fff;color:#0b3a5a}" +
      "#tr-cs-dialog button:focus-visible{outline:3px solid #ffb703;outline-offset:2px}" +
      "#tr-cs-dialog .tr-cs-close{position:absolute;top:10px;right:12px;background:#fff;border:0;color:#0b3a5a;font-size:24px;line-height:1;padding:6px 10px;cursor:pointer}" +
      "@media(max-width:480px){#tr-cs-dialog{padding:18px 16px}#tr-cs-dialog h2{font-size:1.1rem}#tr-cs-dialog .tr-cs-actions button{width:100%}#tr-cs-dialog .tr-cs-close{width:auto}}";
    D.head.appendChild(s);
  }

  /* ---------- Dialog ---------- */
  var openDialog = null, lastFocus = null;

  function buildDialog() {
    style();
    var overlay = D.createElement("div"); overlay.id = "tr-cs-overlay";
    var dlg = D.createElement("div"); dlg.id = "tr-cs-dialog"; dlg.setAttribute("role", "dialog");
    dlg.setAttribute("aria-modal", "true"); dlg.setAttribute("aria-labelledby", "tr-cs-title");
    dlg.setAttribute("aria-describedby", "tr-cs-intro"); dlg.setAttribute("tabindex", "-1");
    dlg.style.position = "relative";

    var h = D.createElement("h2"); h.id = "tr-cs-title"; h.textContent = t.title;
    var intro = D.createElement("p"); intro.id = "tr-cs-intro"; intro.textContent = t.intro;

    var cat1 = D.createElement("div"); cat1.className = "tr-cs-cat";
    var row1 = D.createElement("div"); row1.className = "tr-cs-row";
    var cb1 = D.createElement("input"); cb1.type = "checkbox"; cb1.checked = true; cb1.disabled = true; cb1.id = "tr-cs-necessary";
    cb1.setAttribute("aria-describedby", "tr-cs-necessary-desc");
    var lab1 = D.createElement("label"); lab1.setAttribute("for", "tr-cs-necessary");
    var n1 = D.createElement("span"); n1.className = "tr-cs-name"; n1.textContent = t.necessary + " (" + t.alwaysOn + ")";
    var d1 = D.createElement("span"); d1.className = "tr-cs-desc"; d1.id = "tr-cs-necessary-desc"; d1.textContent = t.necessaryDesc;
    lab1.appendChild(n1); lab1.appendChild(d1); row1.appendChild(cb1); row1.appendChild(lab1); cat1.appendChild(row1);

    var cat2 = D.createElement("div"); cat2.className = "tr-cs-cat";
    var row2 = D.createElement("div"); row2.className = "tr-cs-row";
    var cb2 = D.createElement("input"); cb2.type = "checkbox"; cb2.id = "tr-cs-stats";
    cb2.setAttribute("aria-describedby", "tr-cs-stats-desc");
    var lab2 = D.createElement("label"); lab2.setAttribute("for", "tr-cs-stats");
    var n2 = D.createElement("span"); n2.className = "tr-cs-name"; n2.textContent = t.stats;
    var d2 = D.createElement("span"); d2.className = "tr-cs-desc"; d2.id = "tr-cs-stats-desc"; d2.textContent = t.statsDesc;
    lab2.appendChild(n2); lab2.appendChild(d2); row2.appendChild(cb2); row2.appendChild(lab2); cat2.appendChild(row2);

    var actions = D.createElement("div"); actions.className = "tr-cs-actions";
    var bSave = D.createElement("button"); bSave.type = "button"; bSave.textContent = t.save;
    var bOnly = D.createElement("button"); bOnly.type = "button"; bOnly.className = "tr-cs-second"; bOnly.textContent = t.onlyNecessary;
    actions.appendChild(bSave); actions.appendChild(bOnly);

    var bClose = D.createElement("button"); bClose.type = "button"; bClose.className = "tr-cs-close";
    bClose.setAttribute("aria-label", t.close); bClose.textContent = "\u00d7";

    dlg.appendChild(bClose); dlg.appendChild(h); dlg.appendChild(intro); dlg.appendChild(cat1); dlg.appendChild(cat2); dlg.appendChild(actions);
    overlay.appendChild(dlg);
    overlay.addEventListener("mousedown", function (e) { if (e.target === overlay) closeDialog(); });
    bClose.addEventListener("click", function () { closeDialog(); });
    bOnly.addEventListener("click", function () { commit(false, closeDialog); });
    bSave.addEventListener("click", function () { commit(!!cb2.checked, closeDialog); });
    return { overlay: overlay, dlg: dlg, stats: cb2 };
  }

  function focusables(root) {
    var sel = 'a[href],button:not([disabled]),input:not([disabled]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])';
    return Array.prototype.filter.call(root.querySelectorAll(sel), function (e) { return e.offsetWidth > 0 || e.offsetHeight > 0 || e === D.activeElement; });
  }
  function onKey(e) {
    if (!openDialog) return;
    if (e.key === "Escape" || e.keyCode === 27) { e.preventDefault(); closeDialog(); return; }
    if (e.key !== "Tab" && e.keyCode !== 9) return;
    var f = focusables(openDialog.dlg); if (!f.length) return;
    var first = f[0], last = f[f.length - 1];
    if (e.shiftKey && (D.activeElement === first || D.activeElement === openDialog.dlg)) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && D.activeElement === last) { e.preventDefault(); first.focus(); }
  }
  function closeDialog() {
    if (!openDialog) return;
    D.removeEventListener("keydown", onKey, true);
    openDialog.overlay.parentNode && openDialog.overlay.parentNode.removeChild(openDialog.overlay);
    openDialog = null;
    D.documentElement.style.overflow = "";
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  function openSettings(trigger) {
    if (openDialog) { openDialog.dlg.focus(); return; }
    lastFocus = trigger || D.activeElement;
    var d = buildDialog();
    openDialog = d;
    d.stats.checked = state().stats;
    D.body.appendChild(d.overlay);
    D.documentElement.style.overflow = "hidden";
    D.addEventListener("keydown", onKey, true);
    d.dlg.focus();
  }

  /* ---------- Banner ---------- */
  function reflow(on, el) {
    var o = on && el && el.offsetHeight || 0;
    var bars = D.querySelectorAll(".tr-bar");
    var bh = bars.length ? bars[0].offsetHeight : 0, b;
    for (b = 0; b < bars.length; b++) {
      if (!bars[b].dataset.trBaseBottom) bars[b].dataset.trBaseBottom = bars[b].style.bottom || "";
      if (on) { bars[b].style.zIndex = "2147483000"; bars[b].style.bottom = (o + 16) + "px"; }
      else { bars[b].style.zIndex = ""; bars[b].style.bottom = bars[b].dataset.trBaseBottom; }
    }
    var ft = D.querySelector(".tr-footer");
    if (ft) {
      if (!ft.dataset.trPad) ft.dataset.trPad = ft.style.paddingBottom || "";
      ft.style.paddingBottom = on ? (o + (D.documentElement.clientWidth <= 640 ? 84 : 24)) + "px" : ft.dataset.trPad;
    }
    var n = D.querySelectorAll(".whatsapp-button"), k, r;
    for (k = 0; k < n.length; k++) {
      r = n[k];
      if (!r.dataset.trBaseBottom) r.dataset.trBaseBottom = r.style.bottom || "";
      if (on) { r.style.zIndex = "2147483000"; r.style.bottom = (o + 16) + "px"; }
      else { if (!r.dataset.trAus) r.style.removeProperty("display"); r.style.zIndex = ""; r.style.bottom = bh ? (bh + 16) + "px" : r.dataset.trBaseBottom; }
    }
  }
  function showBanner() {
    style();
    var box = D.createElement("div");
    box.id = "tr-consent"; box.setAttribute("role", "region"); box.setAttribute("aria-label", t.title);
    box.style.cssText = "position:fixed;left:0;right:0;bottom:0;z-index:2147483000;background:#0b3d5c;color:#fff;font:13px/1.35 Arial,sans-serif;padding:10px 12px;box-shadow:0 -2px 12px rgba(0,0,0,.25);max-width:100vw;box-sizing:border-box;overflow-wrap:anywhere";
    var inner = D.createElement("div");
    inner.style.cssText = "max-width:900px;margin:0 auto;display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between";
    var p = D.createElement("p"); p.id = "tr-consent-text";
    p.style.cssText = "margin:0;flex:1 1 320px;font-size:13px";
    p.appendChild(D.createTextNode(t.bannerText + " "));
    var a = D.createElement("a"); a.href = t.bannerLink; a.textContent = t.bannerLinkText;
    a.style.cssText = "color:#ffd166;text-decoration:underline";
    p.appendChild(a);
    var btns = D.createElement("div"); btns.style.cssText = "display:flex;gap:8px;flex:0 0 auto;flex-wrap:wrap";
    var bOk = D.createElement("button"); bOk.type = "button"; bOk.textContent = t.ok;
    bOk.style.cssText = "background:#ffb703;color:#0b3d5c;border:0;border-radius:6px;padding:8px 12px;font-size:13px;font-weight:bold;cursor:pointer";
    var bNo = D.createElement("button"); bNo.type = "button"; bNo.textContent = t.no;
    bNo.style.cssText = "background:transparent;color:#fff;border:1px solid rgba(255,255,255,.6);border-radius:6px;padding:8px 12px;font-size:13px;cursor:pointer";
    var bSet = D.createElement("button"); bSet.type = "button"; bSet.textContent = t.settings;
    bSet.style.cssText = "background:transparent;color:#fff;border:1px solid rgba(255,255,255,.6);border-radius:6px;padding:8px 12px;font-size:13px;cursor:pointer;text-decoration:underline";
    bOk.addEventListener("click", function () { commit(true, function () { remove(box); }); });
    bNo.addEventListener("click", function () { commit(false, function () { remove(box); }); });
    bSet.addEventListener("click", function () { openSettings(bSet); });
    btns.appendChild(bOk); btns.appendChild(bNo); btns.appendChild(bSet);
    inner.appendChild(p); inner.appendChild(btns); box.appendChild(inner);
    D.body.appendChild(box);
    reflow(true, box); setTimeout(function () { reflow(true, box); }, 450);
    /* Waechst das Banner spaeter (Zeilenumbruch, groessere Schrift, Geraeteleiste), ruecken die
       schwebenden Knoepfe nach. Ohne das blieb der WhatsApp-Knopf unter dem Banner haengen. */
    var keepAbove = function () { if (!box.parentNode) return; reflow(true, box); };
    try {
      if (window.ResizeObserver) { new ResizeObserver(keepAbove).observe(box); }
      window.addEventListener("resize", keepAbove);
      window.addEventListener("orientationchange", keepAbove);
    } catch (e) {}
  }
  function remove(el) { reflow(false); el && el.parentNode && el.parentNode.removeChild(el); }

  /* ---------- Footer-Link ---------- */
  function footerButton() {
    if (D.getElementById("tr-consent-open")) return;
    var host = D.querySelector(".tr-footer .tr-flinks") || D.querySelector(".tr-flinks") || D.querySelector(".tr-footer");
    if (!host) return;
    var b = D.createElement("button");
    b.type = "button"; b.id = "tr-consent-open"; b.className = "tr-consent-open";
    b.setAttribute("aria-haspopup", "dialog"); b.textContent = t.link;
    b.addEventListener("click", function () { openSettings(b); });
    host.appendChild(D.createTextNode(" "));
    host.appendChild(b);
  }

  window.trConsentReset = function () { try { localStorage.removeItem(KEY); localStorage.removeItem(OLD); } catch (e) {} clearGaCookies(); location.reload(); };
  window.trConsentOpen = function () { openSettings(null); };

  function init() { footerButton(); if (!state().decided) showBanner(); }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", init); else init();
})();
