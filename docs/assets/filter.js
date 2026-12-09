/* PoE2 vodiči: filtri za sezname (buildi, unikati, gemi) in iskanje po patch notes */
(function () {
  "use strict";
  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }

  function initList() {
    var list = document.querySelector("[data-filter-list]");
    if (!list) return;
    var items = Array.prototype.slice.call(list.querySelectorAll("[data-f]"));
    var texts = items.map(function (el) { return norm(el.getAttribute("data-text")); });
    var search = document.querySelector("[data-search]");
    var count = document.querySelector("[data-count]");
    var groups = Array.prototype.slice.call(document.querySelectorAll("[data-chips]"));
    var selects = Array.prototype.slice.call(document.querySelectorAll("[data-select]"));
    var params = new URLSearchParams(location.search);

    groups.forEach(function (g) {
      var key = g.getAttribute("data-chips");
      var pre = (params.get(key) || "").split(",").filter(Boolean);
      g.querySelectorAll(".chip").forEach(function (b) {
        b.setAttribute("type", "button");
        b.setAttribute("aria-pressed", pre.indexOf(b.getAttribute("data-v")) >= 0 ? "true" : "false");
        b.addEventListener("click", function () {
          b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") === "true" ? "false" : "true");
          apply();
        });
      });
    });
    selects.forEach(function (s) {
      var key = s.getAttribute("data-select");
      if (params.get(key)) s.value = params.get(key);
      s.addEventListener("change", apply);
    });
    if (search) {
      if (params.get("q")) search.value = params.get("q");
      var t; search.addEventListener("input", function () { clearTimeout(t); t = setTimeout(apply, 90); });
    }

    function apply() {
      var q = norm(search ? search.value.trim() : "");
      var words = q ? q.split(/\s+/) : [];
      var active = groups.map(function (g) {
        var vals = Array.prototype.slice.call(g.querySelectorAll('.chip[aria-pressed="true"]')).map(function (b) { return b.getAttribute("data-v"); });
        return { key: g.getAttribute("data-chips"), vals: vals };
      }).filter(function (a) { return a.vals.length; });
      var sel = selects.map(function (s) { return { key: s.getAttribute("data-select"), val: s.value }; }).filter(function (a) { return a.val; });
      var shown = 0;
      items.forEach(function (el, i) {
        var ok = words.every(function (w) { return texts[i].indexOf(w) >= 0; });
        if (ok) ok = active.every(function (a) {
          var v = (el.getAttribute("data-" + a.key) || "").split(" ");
          return a.vals.some(function (x) { return v.indexOf(x) >= 0; });
        });
        if (ok) ok = sel.every(function (a) { return el.getAttribute("data-" + a.key) === a.val; });
        el.hidden = !ok;
        if (ok) shown++;
      });
      document.querySelectorAll("[data-group]").forEach(function (g) {
        g.hidden = !g.querySelector("[data-f]:not([hidden])");
      });
      if (count) count.textContent = shown + " / " + items.length;
    }
    apply();
  }

  function initPatch() {
    var root = document.querySelector("[data-patch]");
    if (!root) return;
    var input = document.querySelector("[data-patch-search]");
    var count = document.querySelector("[data-count]");
    var secs = Array.prototype.slice.call(root.querySelectorAll(".pn-sec"));
    var lis = Array.prototype.slice.call(root.querySelectorAll(".pb > ul > li"));
    var orig = lis.map(function (li) { return li.innerHTML; });
    var texts = lis.map(function (li) { return norm(li.textContent); });
    var exp = document.querySelector("[data-expand]");
    if (exp) exp.addEventListener("click", function () {
      var open = exp.getAttribute("data-open") !== "1";
      secs.forEach(function (s) { s.open = open; });
      exp.setAttribute("data-open", open ? "1" : "0");
      exp.textContent = open ? "Skrči vse" : "Razširi vse";
    });
    function esc(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
    function apply() {
      var q = norm(input.value.trim());
      var n = 0;
      lis.forEach(function (li, i) {
        var ok = !q || texts[i].indexOf(q) >= 0;
        li.hidden = !ok;
        li.innerHTML = orig[i];
        if (ok && q && q.length > 2) {
          var re = new RegExp("(" + esc(input.value.trim()) + ")", "gi");
          li.innerHTML = orig[i].replace(/>([^<]+)</g, function (m, t) { return ">" + t.replace(re, "<mark>$1</mark>") + "<"; });
        }
        if (ok) n++;
      });
      secs.forEach(function (s) {
        var any = s.querySelector(".pb > ul > li:not([hidden])");
        s.hidden = !any;
        s.querySelectorAll("h4").forEach(function (h) {
          var ul = h.nextElementSibling;
          h.hidden = !(ul && ul.querySelector(":scope > li:not([hidden])"));
        });
        if (q) s.open = !!any;
      });
      if (count) count.textContent = q ? n + " " + (n % 100 === 1 ? "zadetek" : n % 100 === 2 ? "zadetka" : (n % 100 === 3 || n % 100 === 4) ? "zadetki" : "zadetkov") : lis.length + " vrstic";
    }
    var t; input.addEventListener("input", function () { clearTimeout(t); t = setTimeout(apply, 120); });
    var p = new URLSearchParams(location.search).get("q");
    if (p) input.value = p;
    apply();
  }

  document.addEventListener("DOMContentLoaded", function () { initList(); initPatch(); });
})();

/* razvrščanje tabel: <table data-sortable> */
(function () {
  "use strict";
  function val(td) {
    var v = td.getAttribute("data-v");
    if (v == null) v = td.textContent.trim();
    var n = parseFloat(v.replace(",", "."));
    return isNaN(n) ? v.toLowerCase() : n;
  }
  document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll("table[data-sortable]").forEach(function (t) {
      var ths = t.querySelectorAll("thead th");
      ths.forEach(function (th, i) {
        th.setAttribute("tabindex", "0");
        function sort() {
          var cur = th.getAttribute("aria-sort");
          var numeric = typeof val(t.tBodies[0].rows[0].cells[i]) === "number";
          var asc = cur == null ? (!numeric || i === 0) : cur !== "ascending";
          ths.forEach(function (x) { x.removeAttribute("aria-sort"); });
          th.setAttribute("aria-sort", asc ? "ascending" : "descending");
          var rows = Array.prototype.slice.call(t.tBodies[0].rows);
          rows.sort(function (a, b) {
            var x = val(a.cells[i]), y = val(b.cells[i]);
            var r = x < y ? -1 : x > y ? 1 : 0;
            return asc ? r : -r;
          });
          rows.forEach(function (r) { t.tBodies[0].appendChild(r); });
        }
        th.addEventListener("click", sort);
        th.addEventListener("keydown", function (e) { if (e.key === "Enter") sort(); });
      });
    });
  });
})();
