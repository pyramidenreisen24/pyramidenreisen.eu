/* Bootswetter Hurghada / Hurghada boating weather.
   One file for both language versions: the page says which one it is via
   <html lang>. The four guideline numbers below are the only thing to change;
   both pages follow. They are a rule of thumb, not the operator's policy. */

(function () {
  "use strict";

  /* ---- guideline limits (change here) -------------------------------- */
  var LIMITS = {
    wind: 26,        /* km/h sustained wind: above this we expect many trips cancelled */
    gust: 38,        /* km/h gusts */
    wave: 0.9,       /* m significant wave height */
    calmWind: 19,    /* km/h: below all three, the sea is normally comfortable */
    calmGust: 28,
    calmWave: 0.6
  };
  /* -------------------------------------------------------------------- */

  var LAT = 27.2579, LON = 33.8116;

  var URL_WEATHER = "https://api.open-meteo.com/v1/forecast?latitude=" + LAT +
    "&longitude=" + LON +
    "&current=temperature_2m,apparent_temperature,wind_speed_10m,wind_gusts_10m,wind_direction_10m,weather_code" +
    "&hourly=wind_speed_10m,wind_gusts_10m,temperature_2m" +
    "&timezone=Africa%2FCairo&forecast_days=3";

  var URL_MARINE = "https://marine-api.open-meteo.com/v1/marine?latitude=" + LAT +
    "&longitude=" + LON +
    "&current=wave_height,wave_period,wave_direction,sea_surface_temperature" +
    "&hourly=wave_height,wave_period,sea_surface_temperature" +
    "&timezone=Africa%2FCairo&forecast_days=3";

  var LANG = /^en/i.test(document.documentElement.getAttribute("lang") || "") ? "en" : "de";

  var T = {
    de: {
      loc: "de-DE",
      dirs: ["Nord", "Nordost", "Ost", "Südost", "Süd", "Südwest", "West", "Nordwest"],
      stamp: function (d, t) { return "Stand: " + d + ", " + t + " Uhr"; },
      scopeFull: "Für heute, 8 bis 17 Uhr: ",
      scopeRest: "Für den Rest des Tages: ",
      scopeTomorrow: "Für morgen, 8 bis 17 Uhr: ",
      head: {
        go: { today: "Heute ist Bootswetter.", tomorrow: "Morgen ist Bootswetter." },
        maybe: { today: "Heute geht es, aber es wird ruppig.", tomorrow: "Morgen geht es, aber es wird ruppig." },
        no: { today: "Heute besser nicht mit dem Boot.", tomorrow: "Morgen besser nicht mit dem Boot." }
      },
      tail: {
        go: "Die See bleibt ruhig, die Boote fahren.",
        maybe: "Grenzfall: raus ja, aber mit erfahrenem Kapitän und kurzer Strecke.",
        no: "Damit rechnen wir mit Absagen am Morgen."
      },
      parts: function (w) {
        return "Wind bis " + w.wind + " km/h aus " + w.dir +
          ", Böen bis " + w.gust + " km/h" +
          ", Welle bis " + w.wave + " m.";
      },
      calm: function (a, b, w) {
        return "Am ruhigsten: " + a + " bis " + b + " Uhr, Wind bis " + w.wind + " km/h, Welle bis " + w.wave + " m.";
      },
      calmTomorrow: function (a, b, w) {
        return "Am ruhigsten morgen: " + a + " bis " + b + " Uhr, Wind bis " + w.wind + " km/h, Welle bis " + w.wave + " m.";
      },
      dirsLine: function (wd, wdd, sd) {
        return "Wind aus " + wd + " (" + wdd + "°), Wellen aus " + sd + ".";
      },
      sea: { calm: "ruhig", light: "leicht bewegt", mid: "mäßig bewegt", rough: "unruhig" },
      advice: {
        go: "Die See ist ruhig genug für die Inseln. Für die vier Gruppen heißt das:",
        maybe: "Es geht hinaus, aber nur mit einem erfahrenen Kapitän und einer kurzen Strecke. Für die vier Gruppen heißt das:",
        no: "Bei dieser See fahren viele Boote nicht. Deshalb heute an Land:"
      },
      tomorrow: {
        better: "Morgen sieht es ruhiger aus als heute.",
        same: "Morgen sieht es ähnlich aus wie heute.",
        worse: "Morgen sieht es rauer aus als heute."
      },
      badge: {
        island: { go: "Heute gut", maybe: "Nur kurze Strecke", no: "Fällt meist aus" },
        desert: { go: "Geht auch", maybe: "Geht auch", no: "Heute die Alternative" },
        culture: { go: "Geht immer", maybe: "Geht immer", no: "Geht immer" },
        dive: { go: "Heute gut", maybe: "Vom Strand besser", no: "Nur vom Strand" }
      },
      error: "Die Wetterdaten lassen sich gerade nicht laden. Schreib uns kurz per WhatsApp, wir sagen dir, ob morgen Boote fahren.",
      units: { wind: " km/h", wave: " m", temp: " °C", period: " s" }
    },
    en: {
      loc: "en-GB",
      dirs: ["north", "northeast", "east", "southeast", "south", "southwest", "west", "northwest"],
      stamp: function (d, t) { return "As of " + d + ", " + t; },
      scopeFull: "For today, 8am to 5pm: ",
      scopeRest: "For the rest of today: ",
      scopeTomorrow: "For tomorrow, 8am to 5pm: ",
      head: {
        go: { today: "Today is boating weather.", tomorrow: "Tomorrow is boating weather." },
        maybe: { today: "Today works, but it will be bumpy.", tomorrow: "Tomorrow works, but it will be bumpy." },
        no: { today: "Today is not a boat day.", tomorrow: "Tomorrow is not a boat day." }
      },
      tail: {
        go: "The sea stays calm, the boats go out.",
        maybe: "Borderline: out yes, but with an experienced skipper and a short crossing.",
        no: "We expect cancellations in the morning."
      },
      parts: function (w) {
        return "Wind up to " + w.wind + " km/h from " + w.dir +
          ", gusts up to " + w.gust + " km/h" +
          ", waves up to " + w.wave + " m.";
      },
      calm: function (a, b, w) {
        return "Calmest stretch: " + a + " to " + b + ", wind up to " + w.wind + " km/h, waves up to " + w.wave + " m.";
      },
      calmTomorrow: function (a, b, w) {
        return "Calmest stretch tomorrow: " + a + " to " + b + ", wind up to " + w.wind + " km/h, waves up to " + w.wave + " m.";
      },
      dirsLine: function (wd, wdd, sd) {
        return "Wind from the " + wd + " (" + wdd + "°), waves from the " + sd + ".";
      },
      sea: { calm: "calm", light: "slightly choppy", mid: "choppy", rough: "rough" },
      advice: {
        go: "The sea is calm enough for the islands. For the four groups that means:",
        maybe: "You can go out, but only with an experienced skipper and a short crossing. For the four groups that means:",
        no: "In this sea most boats stay in. So today is a day on land:"
      },
      tomorrow: {
        better: "Tomorrow looks calmer than today.",
        same: "Tomorrow looks much like today.",
        worse: "Tomorrow looks rougher than today."
      },
      badge: {
        island: { go: "Good today", maybe: "Short crossing only", no: "Usually cancelled" },
        desert: { go: "Works too", maybe: "Works too", no: "Today's alternative" },
        culture: { go: "Always works", maybe: "Always works", no: "Always works" },
        dive: { go: "Good today", maybe: "Better from the beach", no: "From the beach only" }
      },
      error: "The weather data will not load right now. Send us a short WhatsApp and we will tell you whether boats go out tomorrow.",
      units: { wind: " km/h", wave: " m", temp: " °C", period: " s" }
    }
  };

  var S = T[LANG];

  function $(id) { return document.getElementById(id); }
  function set(id, text) { var el = $(id); if (el) el.textContent = text; }

  function num(v) { return (typeof v === "number" && !isNaN(v)) ? v : null; }

  function nf(v, digits) {
    if (v === null || v === undefined || isNaN(v)) return "–";
    return v.toLocaleString(S.loc, { minimumFractionDigits: digits, maximumFractionDigits: digits });
  }

  function maxOf(arr) {
    var a = [], i;
    for (i = 0; i < arr.length; i++) { var v = num(arr[i]); if (v !== null) a.push(v); }
    if (!a.length) return null;
    return Math.max.apply(null, a);
  }

  function avgOf(arr) {
    var a = [], i;
    for (i = 0; i < arr.length; i++) { var v = num(arr[i]); if (v !== null) a.push(v); }
    if (!a.length) return null;
    var sum = 0;
    for (i = 0; i < a.length; i++) { sum += a[i]; }
    return sum / a.length;
  }

  function dirName(deg) {
    var d = num(deg);
    if (d === null) return "–";
    var idx = Math.round(((d % 360) / 45)) % 8;
    return S.dirs[idx];
  }

  function nextDay(iso) {
    var p = iso.split("-");
    var d = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2]));
    d.setUTCDate(d.getUTCDate() + 1);
    return d.toISOString().slice(0, 10);
  }

  function dateLabel(iso) {
    var p = iso.split("-");
    if (LANG === "en") {
      var m = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
      return (+p[2]) + " " + m[(+p[1]) - 1] + " " + p[0];
    }
    return p[2] + "." + p[1] + "." + p[0];
  }

  function hourLabel(h) {
    var hh = (h < 10 ? "0" : "") + h + ":00";
    return hh;
  }

  function buildRows(weather, marine) {
    var waveBy = {}, periodBy = {}, seaBy = {}, i, t;
    var mh = (marine && marine.hourly) || {};
    var mt = mh.time || [];
    for (i = 0; i < mt.length; i++) {
      t = mt[i];
      waveBy[t] = mh.wave_height ? mh.wave_height[i] : null;
      periodBy[t] = mh.wave_period ? mh.wave_period[i] : null;
      seaBy[t] = mh.sea_surface_temperature ? mh.sea_surface_temperature[i] : null;
    }
    var wh = weather.hourly, rows = [];
    for (i = 0; i < wh.time.length; i++) {
      t = wh.time[i];
      rows.push({
        date: t.slice(0, 10),
        hour: +t.slice(11, 13),
        wind: wh.wind_speed_10m[i],
        gust: wh.wind_gusts_10m[i],
        air: wh.temperature_2m[i],
        wave: waveBy[t],
        period: periodBy[t],
        sea: seaBy[t]
      });
    }
    return rows;
  }

  function windowStats(rows, date, from, to) {
    var sel = [], i;
    for (i = 0; i < rows.length; i++) {
      var r = rows[i];
      if (r.date === date && r.hour >= from && r.hour <= to) sel.push(r);
    }
    if (!sel.length) return null;
    function pick(key) { var a = []; for (var j = 0; j < sel.length; j++) a.push(sel[j][key]); return a; }
    return {
      wind: maxOf(pick("wind")),
      gust: maxOf(pick("gust")),
      wave: maxOf(pick("wave")),
      air: maxOf(pick("air")),
      sea: avgOf(pick("sea")),
      period: avgOf(pick("period"))
    };
  }

  function levelOf(v) {
    if (!v) return 1;
    var over = false, calm = true, k;
    if (num(v.wind) !== null && v.wind > LIMITS.wind) over = true;
    if (num(v.gust) !== null && v.gust > LIMITS.gust) over = true;
    if (num(v.wave) !== null && v.wave > LIMITS.wave) over = true;
    if (num(v.wind) !== null && v.wind > LIMITS.calmWind) calm = false;
    if (num(v.gust) !== null && v.gust > LIMITS.calmGust) calm = false;
    if (num(v.wave) !== null && v.wave > LIMITS.calmWave) calm = false;
    if (over) return 2;
    if (!calm) return 1;
    return 0;
  }

  var LEVEL_NAME = ["go", "maybe", "no"];

  function seaWord(wave) {
    var w = num(wave);
    if (w === null) return "–";
    if (w <= 0.3) return S.sea.calm;
    if (w <= 0.6) return S.sea.light;
    if (w <= 1.0) return S.sea.mid;
    return S.sea.rough;
  }

  function calmWindow(rows, date, minHour) {
    var best = null, h;
    for (h = 8; h <= 15; h++) {
      if (h < minHour) continue;
      var s = windowStats(rows, date, h, h + 2);
      if (!s) continue;
      var score = (num(s.wind) || 99) + ((num(s.gust) || 99) * 0.5) + ((num(s.wave) || 9) * 20);
      if (!best || score < best.score) best = { hour: h, score: score, stats: s };
    }
    return best;
  }

  function showError() {
    var box = $("w-verdict");
    if (box) box.setAttribute("data-state", "no");
    set("w-verdict-text", S.error);
    set("w-reason", "");
    var table = $("card-table");
    if (table) table.style.display = "none";
    var groups = $("card-groups");
    if (groups) groups.style.display = "none";
  }

  function render(weather, marine) {
    var cur = weather.current || {};
    var mcur = marine.current || {};
    var nowTime = cur.time || "";
    var today = nowTime.slice(0, 10);
    var nowHour = +nowTime.slice(11, 13);
    if (!today || !today.length) throw new Error("no time");

    var rows = buildRows(weather, marine);
    var tomorrow = nextDay(today);

    /* which day the verdict is about */
    var scopeDate, scopeFrom, scopeTo, scopeWord, scopeLabel;
    if (nowHour < 8) {
      scopeDate = today; scopeFrom = 8; scopeTo = 17; scopeWord = "today"; scopeLabel = S.scopeFull;
    } else if (nowHour < 17) {
      scopeDate = today; scopeFrom = nowHour; scopeTo = 17; scopeWord = "today"; scopeLabel = S.scopeRest;
    } else {
      scopeDate = tomorrow; scopeFrom = 8; scopeTo = 17; scopeWord = "tomorrow"; scopeLabel = S.scopeTomorrow;
    }

    var now = windowStats(rows, scopeDate, scopeFrom, scopeTo) || {};
    /* fold the current reading into today's picture so a gust right now counts */
    if (scopeWord === "today") {
      now.wind = Math.max(num(now.wind) || 0, num(cur.wind_speed_10m) || 0);
      now.gust = Math.max(num(now.gust) || 0, num(cur.wind_gusts_10m) || 0);
      now.wave = Math.max(num(now.wave) || 0, num(mcur.wave_height) || 0);
    }

    var tomorrowStats = windowStats(rows, tomorrow, 8, 17) || {};

    var lvl = levelOf(now);
    var key = LEVEL_NAME[lvl];

    /* stamp */
    set("w-stamp", S.stamp(dateLabel(today), nowTime.slice(11, 16)));

    /* verdict */
    var box = $("w-verdict");
    if (box) box.setAttribute("data-state", key);
    set("w-verdict-text", S.head[key][scopeWord]);
    set("w-reason", scopeLabel + S.parts({
      wind: nf(now.wind, 0),
      gust: nf(now.gust, 0),
      wave: nf(now.wave, 2),
      dir: dirName(cur.wind_direction_10m)
    }) + " " + S.tail[key]);

    /* tiles: current readings only */
    set("f-wind", nf(num(cur.wind_speed_10m), 0) + S.units.wind);
    set("f-gust", nf(num(cur.wind_gusts_10m), 0) + S.units.wind);
    set("f-wave", nf(num(mcur.wave_height), 2) + S.units.wave);
    set("f-sea", nf(num(mcur.sea_surface_temperature), 0) + S.units.temp);

    /* table */
    set("t-wind", nf(num(cur.wind_speed_10m), 0) + S.units.wind);
    set("t-gust", nf(num(cur.wind_gusts_10m), 0) + S.units.wind);
    set("t-wave", nf(num(mcur.wave_height), 2) + S.units.wave);
    set("t-period", nf(num(mcur.wave_period), 1) + S.units.period);
    set("t-sea", nf(num(mcur.sea_surface_temperature), 0) + S.units.temp);
    set("t-air", nf(num(cur.temperature_2m), 0) + S.units.temp);

    set("m-wind", nf(tomorrowStats.wind, 0) + S.units.wind);
    set("m-gust", nf(tomorrowStats.gust, 0) + S.units.wind);
    set("m-wave", nf(tomorrowStats.wave, 2) + S.units.wave);
    set("m-period", nf(tomorrowStats.period, 1) + S.units.period);
    set("m-sea", nf(tomorrowStats.sea, 0) + S.units.temp);
    set("m-air", nf(tomorrowStats.air, 0) + S.units.temp);

    set("w-dir", S.dirsLine(dirName(cur.wind_direction_10m), nf(num(cur.wind_direction_10m), 0), dirName(mcur.wave_direction)));
    set("w-seastate", seaWord(now.wave));

    /* calmest window */
    var win = calmWindow(rows, scopeDate, scopeWord === "today" ? Math.max(8, nowHour) : 8);
    var winEl = $("w-window");
    if (winEl) {
      if (win) {
        var txt = S.calm(hourLabel(win.hour), hourLabel(win.hour + 3),
          { wind: nf(win.stats.wind, 0), wave: nf(win.stats.wave, 2) });
        if (scopeWord === "tomorrow") txt = S.calmTomorrow(hourLabel(win.hour), hourLabel(win.hour + 3),
          { wind: nf(win.stats.wind, 0), wave: nf(win.stats.wave, 2) });
        winEl.textContent = txt;
      } else {
        winEl.textContent = "";
      }
    }

    /* groups */
    set("w-advice", S.advice[key]);

    var islandFit = lvl === 0 ? "yes" : (lvl === 1 ? "maybe" : "no");
    var diveFit = lvl === 0 ? "yes" : "maybe";

    applyGroup("g-island", islandFit, S.badge.island[key]);
    applyGroup("g-desert", "yes", S.badge.desert[key]);
    applyGroup("g-culture", "yes", S.badge.culture[key]);
    applyGroup("g-dive", diveFit, S.badge.dive[key]);

    /* tomorrow compared with today */
    var tomorrowLvl = levelOf(tomorrowStats);
    var tEl = $("w-tomorrow");
    if (tEl) {
      tEl.textContent = tomorrowLvl < lvl ? S.tomorrow.better : (tomorrowLvl > lvl ? S.tomorrow.worse : S.tomorrow.same);
    }
  }

  function applyGroup(id, fit, label) {
    var el = $(id);
    if (!el) return;
    el.setAttribute("data-fit", fit);
    var badge = el.querySelector("[data-badge]");
    if (badge) badge.textContent = label;
  }

  function getJSON(url) {
    return new Promise(function (resolve, reject) {
      var done = false;
      var timer = setTimeout(function () {
        if (!done) { done = true; reject(new Error("timeout")); }
      }, 9000);
      fetch(url, { cache: "no-store" })
        .then(function (r) {
          if (!r.ok) throw new Error("HTTP " + r.status);
          return r.json();
        })
        .then(function (json) {
          if (done) return;
          done = true; clearTimeout(timer); resolve(json);
        })
        .catch(function (err) {
          if (done) return;
          done = true; clearTimeout(timer); reject(err);
        });
    });
  }

  /* the FAQ quotes the same numbers, so it can never drift from LIMITS */
  function paintLimits() {
    set("lim-wind", nf(LIMITS.wind, 0));
    set("lim-gust", nf(LIMITS.gust, 0));
    set("lim-wave", nf(LIMITS.wave, 1));
  }

  function start() {
    paintLimits();
    Promise.all([getJSON(URL_WEATHER), getJSON(URL_MARINE)])
      .then(function (res) { render(res[0], res[1]); })
      .catch(function () {
        /* never show half a board: without both feeds there is no wave height */
        showError();
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
