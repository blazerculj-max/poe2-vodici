/* PoE2 vodiči: pregledovalnik pasivnega drevesa z načrtom točk po levelih */
(function () {
  "use strict";
  var base = document.documentElement.getAttribute("data-base") || "";
  var dataP = null;
  function loadTree() {
    if (!dataP) dataP = fetch(base + "assets/tree.json").then(function (r) { return r.json(); });
    return dataP;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  var COL = {
    edge: "#3a3127", edgeOn: "#c9a25c", edgeNew: "#e8834a",
    node: "#2b241c", nodeStroke: "#5e4e3a", on: "#d6af66", onNotable: "#f3d495", nw: "#e8834a",
    key: "#8f6fd1", jewel: "#5f9fd6", start: "#d6af66", bg: "#0b0907"
  };
  var R = { 0: 22, 1: 40, 2: 58, 3: 34, 4: 62, 5: 22 };

  function Viewer(el) {
    this.el = el;
    this.plan = JSON.parse(el.getAttribute("data-plan"));
    this.level = parseInt(el.getAttribute("data-level") || "100", 10);
    this.canvas = el.querySelector("canvas");
    this.ctx = this.canvas.getContext("2d");
    this.tip = el.querySelector(".tree-tip");
    this.slider = el.querySelector("input[type=range]");
    this.label = el.querySelector("[data-level-label]");
    this.scale = 0.05; this.ox = 0; this.oy = 0;
    var self = this;
    this.ready = loadTree().then(function (d) { self.init(d); return self; });
  }

  Viewer.prototype.init = function (d) {
    var self = this;
    this.d = d;
    this.byId = {};
    d.n.forEach(function (n, i) { self.byId[n[0]] = i; });
    this.rank = {};
    this.rank[this.plan.start] = 0;
    this.plan.order.forEach(function (id, i) { self.rank[id] = i + 1; });
    this.edges = d.e.map(function (e) { return [self.byId[e[0]], self.byId[e[1]]]; }).filter(function (e) { return e[0] != null && e[1] != null; });
    this.resize();
    this.fitPlan();
    window.addEventListener("resize", function () { self.resize(); self.draw(); });
    this.bind();
    this.setLevel(this.level);
    this.el.classList.add("ready");
  };

  Viewer.prototype.resize = function () {
    var r = this.canvas.getBoundingClientRect();
    var dpr = window.devicePixelRatio || 1;
    this.w = r.width; this.h = r.height;
    this.canvas.width = Math.round(r.width * dpr); this.canvas.height = Math.round(r.height * dpr);
    this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };

  Viewer.prototype.fit = function (ids) {
    var self = this, minx = 1e9, miny = 1e9, maxx = -1e9, maxy = -1e9;
    ids.forEach(function (id) {
      var n = self.d.n[self.byId[id]]; if (!n) return;
      minx = Math.min(minx, n[1]); maxx = Math.max(maxx, n[1]); miny = Math.min(miny, n[2]); maxy = Math.max(maxy, n[2]);
    });
    if (minx > maxx) { var b = this.d.b; minx = b[0]; miny = b[1]; maxx = b[2]; maxy = b[3]; }
    var pad = 500;
    var s = Math.min(this.w / (maxx - minx + 2 * pad), this.h / (maxy - miny + 2 * pad));
    this.scale = Math.max(0.012, Math.min(0.6, s));
    this.ox = this.w / 2 - (minx + maxx) / 2 * this.scale;
    this.oy = this.h / 2 - (miny + maxy) / 2 * this.scale;
  };
  Viewer.prototype.fitPlan = function () {
    var upto = Math.max(1, this.level - 1);
    this.fit([this.plan.start].concat(this.plan.order.slice(0, Math.max(upto, 20))));
  };
  Viewer.prototype.fitAll = function () { this.fit([]); this.draw(); };

  Viewer.prototype.points = function () { return Math.max(0, this.level - 1); };
  Viewer.prototype.state = function (id) {
    var r = this.rank[id];
    if (r == null) return 0;
    var p = this.points();
    if (r === 0) return 1;
    if (r > p) return 0;
    var lv = this.level;
    var lo = lv <= 10 ? 2 : Math.floor((lv - 1) / 10) * 10 + 1;
    return r + 1 >= lo ? 2 : 1;
  };

  Viewer.prototype.setLevel = function (lv) {
    var max = this.plan.order.length + 1;
    this.level = Math.max(1, Math.min(max, lv));
    if (this.slider) this.slider.value = this.level;
    var p = this.points();
    if (this.label) this.label.textContent = (this.level > 100 ? "Level 100 + " + (this.level - 100) + " iz nalog" : "Level " + this.level) + " · " + Math.min(p, this.plan.order.length) + " točk";
    var items = this.el.parentNode.querySelectorAll("[data-bracket]");
    for (var i = 0; i < items.length; i++) {
      var hi = parseInt(items[i].getAttribute("data-bracket"), 10);
      items[i].classList.toggle("on", hi <= this.level + 9 && hi > this.level - 1);
      items[i].classList.toggle("done", hi <= this.level - 1);
    }
    this.draw();
  };

  Viewer.prototype.toScreen = function (x, y) { return [x * this.scale + this.ox, y * this.scale + this.oy]; };

  Viewer.prototype.draw = function () {
    if (!this.d) return;
    var c = this.ctx, self = this, d = this.d, s = this.scale;
    c.fillStyle = COL.bg; c.fillRect(0, 0, this.w, this.h);
    var W = this.w, H = this.h;
    function vis(x, y) { return x > -60 && y > -60 && x < W + 60 && y < H + 60; }
    // povezave
    c.lineCap = "round";
    var passes = [0, 1, 2];
    passes.forEach(function (pass) {
      c.beginPath();
      c.strokeStyle = pass === 0 ? COL.edge : (pass === 1 ? COL.edgeOn : COL.edgeNew);
      c.lineWidth = pass === 0 ? Math.max(0.7, 10 * s) : Math.max(2.4, 26 * s);
      self.edges.forEach(function (e) {
        var a = d.n[e[0]], b = d.n[e[1]];
        var sa = self.state(a[0]), sb = self.state(b[0]);
        var on = sa && sb ? (sa === 2 || sb === 2 ? 2 : 1) : 0;
        if (on !== pass) return;
        var p = self.toScreen(a[1], a[2]), q = self.toScreen(b[1], b[2]);
        if (!vis(p[0], p[1]) && !vis(q[0], q[1])) return;
        if (a[4] === b[4] && a[5] === b[5] && a[5] > 0) {
          var g = d.g[a[4]];
          if (g) {
            var cx = g[0] * s + self.ox, cy = g[1] * s + self.oy;
            var r = Math.hypot(p[0] - cx, p[1] - cy);
            var a1 = Math.atan2(p[1] - cy, p[0] - cx), a2 = Math.atan2(q[1] - cy, q[0] - cx);
            var da = a2 - a1;
            while (da > Math.PI) da -= 2 * Math.PI;
            while (da < -Math.PI) da += 2 * Math.PI;
            c.moveTo(p[0], p[1]);
            c.arc(cx, cy, r, a1, a1 + da, da < 0);
            return;
          }
        }
        c.moveTo(p[0], p[1]); c.lineTo(q[0], q[1]);
      });
      c.stroke();
    });
    // vozlišča
    d.n.forEach(function (n) {
      var p = self.toScreen(n[1], n[2]);
      if (!vis(p[0], p[1])) return;
      var t = n[3], st = self.state(n[0]);
      var r = Math.max(st ? (t === 0 || t === 5 ? 3 : 5.5) : (t === 0 || t === 5 ? 1.8 : 3.4), R[t] * s * (st ? 1.25 : 1));
      c.beginPath();
      if (t === 3) { c.moveTo(p[0], p[1] - r); c.lineTo(p[0] + r, p[1]); c.lineTo(p[0], p[1] + r); c.lineTo(p[0] - r, p[1]); c.closePath(); }
      else c.arc(p[0], p[1], r, 0, 2 * Math.PI);
      if (st === 2) c.fillStyle = COL.nw;
      else if (st === 1) c.fillStyle = t === 1 || t === 2 || t === 4 ? COL.onNotable : COL.on;
      else c.fillStyle = t === 2 ? "#3a2f52" : (t === 3 ? "#1d2c3a" : COL.node);
      c.fill();
      if (t !== 0 && t !== 5 || st) {
        c.lineWidth = Math.max(1, 5 * s);
        c.strokeStyle = st ? "#1a1206" : (t === 2 ? COL.key : (t === 3 ? COL.jewel : COL.nodeStroke));
        c.stroke();
      }
    });
    // imena notable vozlišč pri večji povečavi
    if (s > 0.07) {
      c.font = "600 " + Math.round(Math.max(10, Math.min(13, 150 * s))) + "px Inter, sans-serif";
      c.textAlign = "center"; c.fillStyle = "rgba(243,212,149,.92)";
      d.n.forEach(function (n) {
        if (n[3] !== 1 && n[3] !== 2) return;
        if (!self.state(n[0]) && s < 0.2) return;
        if (n[3] === 0 || n[3] === 5) return;
        var p = self.toScreen(n[1], n[2]);
        if (!vis(p[0], p[1])) return;
        c.fillText(n[6], p[0], p[1] - R[n[3]] * s - 5);
      });
    }
  };

  Viewer.prototype.hit = function (mx, my) {
    var best = null, bd = 1e9, self = this;
    this.d.n.forEach(function (n, i) {
      var p = self.toScreen(n[1], n[2]);
      var r = Math.max(8, R[n[3]] * self.scale + 4);
      var dd = Math.hypot(p[0] - mx, p[1] - my);
      if (dd < r && dd < bd) { bd = dd; best = i; }
    });
    return best;
  };

  Viewer.prototype.showTip = function (i, mx, my) {
    if (i == null) { this.tip.hidden = true; return; }
    var n = this.d.n[i];
    var r = this.rank[n[0]];
    var kind = ["Mala pasivka", "Notable", "Keystone", "Jewel socket", "Začetek", "Atribut"][n[3]];
    var h = "<b>" + esc(n[6]) + "</b><span class='k'>" + kind + (r ? " · točka " + r + " (≈ lvl " + (r + 1) + ")" : "") + "</span>";
    n[7].forEach(function (l) { h += "<div>" + esc(l) + "</div>"; });
    this.tip.innerHTML = h;
    this.tip.hidden = false;
    var tw = this.tip.offsetWidth, th = this.tip.offsetHeight;
    var x = Math.min(this.w - tw - 6, mx + 14), y = my + 14;
    if (y + th > this.h - 6) y = Math.max(6, my - th - 10);
    this.tip.style.left = Math.max(6, x) + "px"; this.tip.style.top = y + "px";
  };

  Viewer.prototype.zoomAt = function (f, mx, my) {
    var ns = Math.max(0.01, Math.min(1.2, this.scale * f));
    f = ns / this.scale;
    this.ox = mx - (mx - this.ox) * f; this.oy = my - (my - this.oy) * f;
    this.scale = ns; this.draw();
  };

  Viewer.prototype.focus = function (id) {
    var n = this.d.n[this.byId[id]]; if (!n) return;
    this.scale = Math.max(this.scale, 0.18);
    this.ox = this.w / 2 - n[1] * this.scale; this.oy = this.h / 2 - n[2] * this.scale;
    this.draw();
    var p = this.toScreen(n[1], n[2]);
    this.showTip(this.byId[id], p[0], p[1]);
  };

  Viewer.prototype.bind = function () {
    var self = this, cv = this.canvas, drag = null, pinch = null, moved = false;
    function pos(e) { var r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
    cv.addEventListener("wheel", function (e) {
      e.preventDefault(); var p = pos(e);
      self.zoomAt(e.deltaY < 0 ? 1.18 : 1 / 1.18, p[0], p[1]);
    }, { passive: false });
    cv.addEventListener("pointerdown", function (e) {
      if (e.pointerType === "touch") return;
      drag = pos(e); moved = false; cv.setPointerCapture(e.pointerId);
    });
    cv.addEventListener("pointermove", function (e) {
      if (e.pointerType === "touch") return;
      var p = pos(e);
      if (drag) {
        var dx = p[0] - drag[0], dy = p[1] - drag[1];
        if (Math.abs(dx) + Math.abs(dy) > 2) moved = true;
        self.ox += dx; self.oy += dy; drag = p; self.draw(); self.tip.hidden = true;
      } else self.showTip(self.hit(p[0], p[1]), p[0], p[1]);
    });
    cv.addEventListener("pointerup", function () { drag = null; });
    cv.addEventListener("pointerleave", function () { drag = null; self.tip.hidden = true; });
    // dotik: en prst premik, dva prsta povečava, tap = opis
    cv.addEventListener("touchstart", function (e) {
      if (e.touches.length === 1) { drag = pos(e.touches[0]); moved = false; }
      else if (e.touches.length === 2) {
        var a = pos(e.touches[0]), b = pos(e.touches[1]);
        pinch = { d: Math.hypot(a[0] - b[0], a[1] - b[1]), c: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2] }; drag = null;
      }
    }, { passive: true });
    cv.addEventListener("touchmove", function (e) {
      e.preventDefault();
      if (pinch && e.touches.length === 2) {
        var a = pos(e.touches[0]), b = pos(e.touches[1]);
        var dd = Math.hypot(a[0] - b[0], a[1] - b[1]);
        self.zoomAt(dd / pinch.d, pinch.c[0], pinch.c[1]); pinch.d = dd; moved = true;
      } else if (drag && e.touches.length === 1) {
        var p = pos(e.touches[0]);
        var dx = p[0] - drag[0], dy = p[1] - drag[1];
        if (Math.abs(dx) + Math.abs(dy) > 3) moved = true;
        self.ox += dx; self.oy += dy; drag = p; self.draw(); self.tip.hidden = true;
      }
    }, { passive: false });
    cv.addEventListener("touchend", function (e) {
      if (!moved && drag) { self.showTip(self.hit(drag[0], drag[1]), drag[0], drag[1]); }
      if (e.touches.length === 0) { drag = null; pinch = null; }
    });
    if (this.slider) this.slider.addEventListener("input", function () { self.setLevel(parseInt(self.slider.value, 10)); });
    this.el.querySelectorAll("[data-act]").forEach(function (b) {
      b.addEventListener("click", function () {
        var a = b.getAttribute("data-act");
        if (a === "in") self.zoomAt(1.35, self.w / 2, self.h / 2);
        else if (a === "out") self.zoomAt(1 / 1.35, self.w / 2, self.h / 2);
        else if (a === "plan") { self.fit([self.plan.start].concat(self.plan.order)); self.draw(); }
        else if (a === "all") self.fitAll();
      });
    });
  };

  Viewer.prototype.gotoLevel = function (lv, fit) {
    this.setLevel(lv);
    if (fit) { this.fitPlan(); this.draw(); }
  };

  document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll(".tree-viewer").forEach(function (el) {
      var inst = null;
      function go() { if (!inst) inst = new Viewer(el); return inst.ready; }
      if ("IntersectionObserver" in window) {
        var io = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { go(); io.disconnect(); } }, { rootMargin: "400px" });
        io.observe(el);
      } else go();
      function center() { el.scrollIntoView({ behavior: "smooth", block: "center" }); }
      var wrap = el.parentNode;
      wrap.querySelectorAll("[data-bracket] .bh").forEach(function (h) {
        h.addEventListener("click", function () {
          var lv = parseInt(h.parentNode.getAttribute("data-bracket"), 10);
          go().then(function (v) { v.gotoLevel(lv, false); center(); });
        });
      });
      wrap.querySelectorAll("[data-node]").forEach(function (a) {
        a.addEventListener("click", function (e) {
          e.preventDefault();
          var id = parseInt(a.getAttribute("data-node"), 10);
          center();
          go().then(function (v) {
            var r = v.rank[id];
            if (r && r + 1 > v.level) v.setLevel(r + 1);
            setTimeout(function () { v.focus(id); }, 300);
          });
        });
      });
      document.querySelectorAll("[data-goto-level]").forEach(function (a) {
        a.addEventListener("click", function (e) {
          e.preventDefault();
          var lv = parseInt(a.getAttribute("data-goto-level"), 10);
          center();
          go().then(function (v) { v.gotoLevel(lv, true); });
        });
      });
    });
  });
})();
