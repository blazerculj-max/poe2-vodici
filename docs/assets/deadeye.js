/* Kalkulator na strani deadeye.html. Isti model kot tools/la_math.py (funkcija calc). */
(function () {
  var box = document.querySelector("[data-dmg]");
  if (!box) return;
  var D = JSON.parse(box.dataset.dmg), form = box.querySelector("form");
  var NAMES = { la: 0, rods: 1, ice: 2, snipe: 3 };

  function model(i) {
    var phys = (i.pmin + i.pmax) / 2, light = (i.emin + i.emax) / 2 + i.flat, base = phys + light;
    var inc = 1 + i.inc / 100, ias = i.ias / 100, tail = i.gw ? 0.2 : 0, arrows = i.em ? 2 : 1;
    var aps = function (extra) { return i.aps * (1 + ias + extra + tail); };
    // povprečen hit: konverzija, base %, more elemental, more, gain as extra
    var hit = function (conv, pct, ele, more, gain) {
      return (phys * (1 - conv) + (phys * conv + light + gain * base) * ele) * pct / 100 * inc * more;
    };
    var la = hit(0.8, D.LA[i.lvl], 1.25, 1, 0.25 + 0.2);
    var rod = hit(1, D.ROD[i.lvl], 1.25 * 1.25, 1.3 * 1.2, 0.25);
    var shots = 8 / i.bursts;
    var rods = (9 * rod + shots * la) / (1 / (aps(0) * 1.2) / arrows + shots / aps(0.2));
    var ice = (phys * 0.2 + (phys * 0.8 + light * 0.5 + 0.55 * base) * 1.25) * D.ICE[i.lvl] / 100 * inc;
    var s = D.SNIPE[i.lvl], em = 1.25 * 1.25;
    var snipe = function (frozen) {
      return hit(0, s[0], em, 1.45, 0.3) + hit(frozen ? 1 : 0, frozen ? s[2] : s[1], em, 1.45 * 1.3, 0.3);
    };
    return { la: la * aps(0.2), rods: rods, ice: ice * aps(0.2) * 0.9, snipe: snipe(false) * aps(0) * 0.45,
             oneSnipe: snipe(false) / la, oneFrozen: snipe(true) / la };
  }

  function read() {
    var i = {};
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name) return;
      if (el.type === "checkbox") { i[el.name] = el.checked; return; }
      var v = parseFloat(String(el.value).replace(",", "."));
      var lo = parseFloat(el.min);
      i[el.name] = isNaN(v) ? (lo || 0) : Math.max(v, isNaN(lo) ? 0 : lo);
    });
    return i;
  }

  function fmt(x) { return (x < 10000 ? Math.round(x / 10) * 10 : Math.round(x / 100) * 100).toLocaleString("de-DE"); }
  function dec(x) { return x.toFixed(1).replace(".", ","); }
  function plural(n) { return n === 1 ? "burst" : n === 2 ? "bursta" : n < 5 ? "bursti" : "burstov"; }

  function update() {
    var i = read(), r = model(i), top = Math.max(r.la, r.rods, r.ice, r.snipe) || 1;
    Object.keys(NAMES).forEach(function (k) {
      var row = box.querySelector('[data-row="' + k + '"]');
      row.querySelector("i").style.width = (r[k] / top * 100).toFixed(1) + "%";
      row.querySelector(".db-v").innerHTML = "<b>" + fmt(r[k]) + '</b> <span class="dim">' + (r.la ? dec(r[k] / r.la) : "0") + "×</span>";
    });
    box.querySelector('[data-one="snipe"]').textContent = r.la ? Math.round(r.oneSnipe) : "0";
    box.querySelector('[data-one="frozen"]').textContent = r.la ? Math.round(r.oneFrozen) : "0";
    ["lvl", "bursts"].forEach(function (k) { box.querySelector('[data-out="' + k + '"]').textContent = i[k]; });
    box.querySelector("[data-dmg-sub]").textContent = "gem level " + i.lvl + ", " + i.bursts + " " + plural(i.bursts) + " na strel";
  }

  form.addEventListener("input", update);
  form.addEventListener("submit", function (e) { e.preventDefault(); });
  update();
  window.__dmg = model; // za preverjanje proti Python modelu
})();
