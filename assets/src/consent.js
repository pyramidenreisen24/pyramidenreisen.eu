/* Cookie/consent banner for Google Analytics 4 (consent mode v2).
   Default state is denied (set inline in the page head). */
(function () {
  var KEY = 'tr_consent_v1';
  var lang = (document.documentElement.lang || 'de').slice(0, 2).toLowerCase();
  var T = {
    de: { text: 'Wir nutzen Google Analytics, um zu verstehen, wie unsere Seiten genutzt werden. Dabei werden Daten an Google übertragen.', link: '/datenschutz.html', linkText: 'Datenschutzerklärung', ok: 'Akzeptieren', no: 'Ablehnen' },
    en: { text: 'We use Google Analytics to understand how our pages are used. Data is transferred to Google.', link: '/en/privacy.html', linkText: 'Privacy policy', ok: 'Accept', no: 'Decline' },
    ro: { text: 'Folosim Google Analytics pentru a intelege cum sunt utilizate paginile noastre. Datele sunt transmise catre Google.', link: '/en/privacy.html', linkText: 'Politica de confidentialitate', ok: 'Accept', no: 'Refuz' },
    fr: { text: 'Nous utilisons Google Analytics pour comprendre comment nos pages sont utilisees. Des donnees sont transmises a Google.', link: '/en/privacy.html', linkText: 'Politique de confidentialite', ok: 'Accepter', no: 'Refuser' },
    ar: { text: 'نستخدم Google Analytics لفهم كيفية استخدام صفحاتنا، وتُرسل البيانات إلى Google.', link: '/en/privacy.html', linkText: 'سياسة الخصوصية', ok: 'موافق', no: 'رفض' }
  };
  var t = T[lang] || T.en;

  /* Withdrawal has to withdraw: deleting the stored choice alone leaves the
     GA cookies in the browser, so clear every _ga cookie this site may have set
     before the page reloads. */
  function clearGaCookies() {
    var hosts = [location.hostname, '.' + location.hostname, 'pyramidenreisen.eu', '.pyramidenreisen.eu'];
    var parts = document.cookie ? document.cookie.split(';') : [];
    for (var i = 0; i < parts.length; i++) {
      var name = parts[i].split('=')[0].replace(/^\s+/, '');
      if (!/^_ga/.test(name)) { continue; }
      for (var h = 0; h < hosts.length; h++) {
        document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/; domain=' + hosts[h];
      }
      document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/';
    }
  }

  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }

  function decide(value) {
    try { localStorage.setItem(KEY, value); } catch (e) {}
    if (window.gtag) {
      window.gtag('consent', 'update', { analytics_storage: value === 'granted' ? 'granted' : 'denied' });
    }
    if (value !== 'granted') { clearGaCookies(); }
    var el = document.getElementById('tr-consent');
    if (el && el.parentNode) { el.parentNode.removeChild(el); }
    liftBubble(false);
  }

  function build() {
    var bar = document.createElement('div');
    bar.id = 'tr-consent';
    bar.setAttribute('role', 'dialog');
    bar.setAttribute('aria-label', 'Cookie');
    bar.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:2147483000;background:#0b3d5c;color:#fff;font:15px/1.5 Arial,sans-serif;padding:14px 16px;box-shadow:0 -2px 12px rgba(0,0,0,.25)';
    var wrap = document.createElement('div');
    wrap.style.cssText = 'max-width:900px;margin:0 auto;display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between';
    var p = document.createElement('p');
    p.style.cssText = 'margin:0;flex:1 1 380px';
    p.appendChild(document.createTextNode(t.text + ' '));
    var a = document.createElement('a');
    a.href = t.link;
    a.textContent = t.linkText;
    a.style.cssText = 'color:#ffd166;text-decoration:underline';
    p.appendChild(a);
    var btns = document.createElement('div');
    btns.style.cssText = 'display:flex;gap:8px;flex:0 0 auto';
    var yes = document.createElement('button');
    yes.type = 'button';
    yes.textContent = t.ok;
    yes.style.cssText = 'background:#ffb703;color:#0b3d5c;border:0;border-radius:6px;padding:9px 16px;font-weight:bold;cursor:pointer';
    yes.onclick = function () { decide('granted'); };
    var no = document.createElement('button');
    no.type = 'button';
    no.textContent = t.no;
    no.style.cssText = 'background:transparent;color:#fff;border:1px solid rgba(255,255,255,.6);border-radius:6px;padding:9px 16px;cursor:pointer';
    no.onclick = function () { decide('denied'); };
    btns.appendChild(yes);
    btns.appendChild(no);
    wrap.appendChild(p);
    wrap.appendChild(btns);
    bar.appendChild(wrap);
    document.body.appendChild(bar);
    liftBubble(true, bar);
  }

  /* The bar sits at the bottom with a very high z-index and covers the
     floating WhatsApp bubble, which is the page's main contact route. Lift the
     bubble above the bar and clear of it while the bar is open. */
  function liftBubble(up, bar) {
    var bubbles = document.querySelectorAll('.whatsapp-button');
    if (!bubbles.length) { return; }
    var h = up && bar ? (bar.offsetHeight || 0) : 0;
    for (var i = 0; i < bubbles.length; i++) {
      var b = bubbles[i];
      if (!b.dataset.trBaseBottom) { b.dataset.trBaseBottom = b.style.bottom || ''; }
      if (up) {
        b.style.zIndex = '2147483001';
        b.style.bottom = (h + 26) + 'px';
      } else {
        b.style.zIndex = '';
        b.style.bottom = b.dataset.trBaseBottom;
      }
    }
  }

  window.trConsentReset = function () {
    try { localStorage.removeItem(KEY); } catch (e) {}
    clearGaCookies();
    location.reload();
  };

  function init() {
    if (stored()) { return; }
    build();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
