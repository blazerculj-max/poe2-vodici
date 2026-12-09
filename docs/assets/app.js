/* PoE2 vodiči — tooltipi, odštevalnik, malenkosti */
(function () {
  "use strict";
  var base = document.documentElement.getAttribute("data-base") || "";
  var tips = null, loading = null;

  function loadTips() {
    if (tips) return Promise.resolve(tips);
    if (loading) return loading;
    loading = fetch(base + "assets/tips.json").then(function (r) { return r.json(); }).then(function (d) { tips = d; return d; })
      .catch(function () { tips = { g: {}, u: {} }; return tips; });
    return loading;
  }

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  var tip = document.createElement("div");
  tip.id = "tip";
  tip.setAttribute("role", "tooltip");
  document.addEventListener("DOMContentLoaded", function () { document.body.appendChild(tip); });

  function renderGem(name, g) {
    var col = { int: "var(--int)", str: "var(--str)", dex: "var(--dex)" }[g.c] || "#e9e2d4";
    var h = '<div class="th"><b style="color:' + col + '">' + esc(name) + "</b>";
    h += '<div class="sub">' + esc(g.k || "") + (g.tier ? " · tier " + g.tier : "") + "</div></div><div class='tb'>";
    if (g.t && g.t.length) h += '<div class="tags">' + esc(g.t.join(", ")) + "</div><hr>";
    if (g.r) h += '<div class="req">' + esc(g.r) + "</div>";
    if (g.d) h += "<div>" + esc(g.d) + "</div>";
    if (g.s && g.s.length) { h += "<hr>"; g.s.slice(0, 8).forEach(function (l) { h += '<div class="exp">' + esc(l) + "</div>"; }); }
    if (g.n) h += '<div class="note">' + esc(g.n) + "</div>";
    return h + "</div>";
  }
  function renderUni(name, u) {
    var h = '<div class="th"><b style="color:var(--unique)">' + esc(name) + '</b><div class="sub">' + esc(u.b || "") + "</div></div><div class='tb'>";
    if (u.r) h += '<div class="req">' + esc(u.r) + "</div>";
    (u.i || []).forEach(function (l) { h += '<div class="imp">' + esc(l) + "</div>"; });
    if ((u.i || []).length && (u.e || []).length) h += "<hr>";
    (u.e || []).forEach(function (l) { h += '<div class="exp">' + esc(l) + "</div>"; });
    if (u.n) h += '<div class="note">' + esc(u.n) + "</div>";
    return h + "</div>";
  }

  function place(el) {
    var r = el.getBoundingClientRect();
    var tw = tip.offsetWidth, th = tip.offsetHeight;
    var x = Math.min(window.innerWidth - tw - 8, Math.max(8, r.left));
    var y = r.bottom + 8;
    if (y + th > window.innerHeight - 8) y = Math.max(8, r.top - th - 8);
    tip.style.left = x + "px"; tip.style.top = y + "px";
  }

  var current = null;
  function show(el) {
    var key = el.getAttribute("data-tip");
    if (!key) return;
    current = el;
    loadTips().then(function (d) {
      if (current !== el) return;
      var kind = key.charAt(0), name = key.slice(2);
      var html = "";
      if (kind === "g" && d.g[name]) html = renderGem(name, d.g[name]);
      else if (kind === "u" && d.u[name]) html = renderUni(name, d.u[name]);
      else if (kind === "k" && d.k && d.k[name]) html = '<div class="th"><b>' + esc(name) + '</b></div><div class="tb">' + esc(d.k[name]) + "</div>";
      if (!html) return;
      tip.innerHTML = html;
      tip.classList.add("on");
      place(el);
    });
  }
  function hide() { current = null; tip.classList.remove("on"); }

  document.addEventListener("mouseover", function (e) {
    var el = e.target.closest && e.target.closest("[data-tip]");
    if (el) show(el); else if (current && !e.target.closest("#tip")) hide();
  });
  document.addEventListener("focusin", function (e) {
    var el = e.target.closest && e.target.closest("[data-tip]");
    if (el) show(el);
  });
  document.addEventListener("click", function (e) {
    var el = e.target.closest && e.target.closest("[data-tip]");
    if (el && window.matchMedia("(hover: none)").matches) {
      if (current === el && tip.classList.contains("on")) { hide(); } else { show(el); }
      if (el.tagName === "A" && !el.getAttribute("href")) e.preventDefault();
    } else if (!el) hide();
  });
  window.addEventListener("scroll", function () { if (current) hide(); }, { passive: true });

  /* odštevalnik */
  function countdown() {
    var box = document.querySelector("[data-countdown]");
    if (!box) return;
    var target = new Date(box.getAttribute("data-countdown")).getTime();
    function tick() {
      var d = target - Date.now();
      if (d <= 0) { box.innerHTML = '<span class="live-badge">Path of Exile 2 1.0 je zunaj – liga Conquerors of Wraeclast teče</span>'; return; }
      var days = Math.floor(d / 864e5), h = Math.floor(d % 864e5 / 36e5), m = Math.floor(d % 36e5 / 6e4), s = Math.floor(d % 6e4 / 1e3);
      box.innerHTML = [["dni", days], ["ur", h], ["minut", m], ["sekund", s]].map(function (p) {
        return '<div class="u"><span class="n">' + String(p[1]).padStart(2, "0") + '</span><span class="l">' + p[0] + "</span></div>";
      }).join("");
      setTimeout(tick, 1000);
    }
    tick();
  }

  /* kazalo: označi trenutni razdelek */
  function tocSpy() {
    var links = document.querySelectorAll(".toc a[href^='#']");
    if (!links.length || !("IntersectionObserver" in window)) return;
    var map = {};
    links.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var obs = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (en.isIntersecting) {
          links.forEach(function (a) { a.style.color = ""; });
          var a = map[en.target.id]; if (a) a.style.color = "var(--gold2)";
        }
      });
    }, { rootMargin: "-80px 0px -70% 0px" });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) obs.observe(el); });
  }

  document.addEventListener("DOMContentLoaded", function () { countdown(); tocSpy(); });
  window.PoE2 = { loadTips: loadTips, esc: esc, base: base };
})();
