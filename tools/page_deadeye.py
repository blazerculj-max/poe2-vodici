"""Stran deadeye.html: besedilo iz content/deadeye.py, številke iz la_math.py."""
import json

import deadeye as D
import la_math as LM
from render import Ctx, esc, hero, inline, layout, md, toc_html

DEF = {"pmin": 129, "pmax": 215, "emin": 1, "emax": 60, "aps": 1.15, "flat": 75, "inc": 170, "ias": 45, "lvl": 16, "bursts": 4, "em": True, "gw": True}
ROWS = [("la", "Lightning Arrow sam"), ("rods", "Lightning Arrow + rodi"), ("ice", "Ice Shot sam"), ("snipe", "Perfekten Snipe (brez freeza)")]


def stars(n):
    return f'<span class="stars" aria-label="{n} od 5">{"★" * n}<span class="dim">{"★" * (5 - n)}</span></span>'


def num(x, step=100):
    """12345 -> 12.300 (slovenski zapis)."""
    return f"{round(x / step) * step:,.0f}".replace(",", ".")


def dec(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def values():
    c = [(g, l) for g, l in LM.GEARS]
    b, bl = LM.BUDGET, 16
    rng = lambda f: (min(f(g, l) for g, l in c), max(f(g, l) for g, l in c))
    sn = rng(lambda g, l: LM.snipe_hit(g, l, False) / LM.la_hit(g, l))
    fr = rng(lambda g, l: LM.snipe_hit(g, l, True) / LM.la_hit(g, l))
    asc, sup = LM.asc_rows(), LM.support_rows()
    gear = dict(LM.gear_rows())
    bows = {r[0]: r for r in LM.bow_rows()}
    pk = LM.pack(20)
    mana = lambda g, l: LM.LA_MANA[l] * 1.2 * 1.2 * LM.aps(g, .2, .2)  # cost multiplier EA II in Charged Shots II
    return {
        "snipe_x": f"{sn[0]:.0f}–{sn[1]:.0f}", "frozen_x": f"{fr[0]:.0f}–{fr[1]:.0f}",
        "r2": dec(LM.la_rods(b, bl, 2) / LM.la_rods(b, bl, 0)), "r8": dec(LM.la_rods(b, bl, 8) / LM.la_rods(b, bl, 0)),
        "pack_pct": f"{LM.gain_pct(*pk):.0f}",
        "em": f"{asc['em']:.0f}", "gw": f"{asc['gw']:.0f}", "pb_lo": f"{asc['pb_lo']:.0f}",
        "voltaic": f"{sup['voltaic']:.0f}", "ele_rod": f"{sup['ele_rod']:.0f}", "both": f"{sup['both']:.0f}",
        "crit10": dec(LM.crit_gain(.10)), "inc10": dec(gear["Passive: 10 % increased damage"]),
        "mana16": f"{mana(b, 16):.0f}", "mana20": f"{mana(LM.GOOD, 20):.0f}",
        "widow": f"{bows['Widowhail'][4] / bows['Heavy Bow'][4] * 100:.0f}",
        "qflat": f"{gear['Quiver: Adds 1–60 Lightning Damage']:.0f}",
        "quiver": f"{gear['Quiver: 43 % increased Damage with Bow Skills']:.0f}",
    }


def fill(text, v):
    for k, x in v.items():
        text = text.replace("{" + k + "}", str(x))
    return text


def table(head, rows, num_cols=()):
    h = "<div class=\"tbl-wrap\"><table><thead><tr>" + "".join(f"<th>{inline(x)}</th>" for x in head) + "</tr></thead><tbody>"
    for r in rows:
        h += "<tr>" + "".join(f'<td{" class=\"num\"" if i in num_cols else ""}>{x if str(x).startswith("<") else inline(str(x))}</td>' for i, x in enumerate(r)) + "</tr>"
    return h + "</tbody></table></div>"


def bars(r):
    top = max(r[k] for k, _ in ROWS)
    out = ""
    for k, label in ROWS:
        out += (f'<div class="db-row" data-row="{k}"><span class="db-l">{esc(label)}</span><span class="db-track"><i style="width:{r[k] / top * 100:.1f}%"></i></span>'
                f'<span class="db-v"><b>{num(r[k])}</b> <span class="dim">{dec(r[k] / r["la"])}×</span></span></div>')
    return out


def field(key, label, step="1", lo="0", hi="", hint=""):
    v = DEF[key]
    return (f'<label>{esc(label)}<input type="number" inputmode="decimal" name="{key}" value="{v}" min="{lo}"{f" max={hi!r}" if hi else ""} step="{step}">'
            + (f'<span class="dim small">{esc(hint)}</span>' if hint else "") + "</label>")


def calculator():
    r = LM.calc(DEF["pmin"], DEF["pmax"], DEF["emin"], DEF["emax"], DEF["aps"], DEF["flat"], DEF["inc"], DEF["ias"], DEF["lvl"], DEF["bursts"])
    data = {"LA": LM.LA, "ROD": LM.ROD, "ICE": LM.ICE, "SNIPE": LM.SNIPE, "rows": [k for k, _ in ROWS]}
    h = f'<div class="card dmg" data-dmg="{esc(json.dumps(data, separators=(",", ":")))}">'
    h += '<div class="dmg-h"><b>DPS na mirujočem bossu</b> <span class="dim small" data-dmg-sub>budget gear, gem level 16, 4 bursti na strel</span></div>'
    h += f'<div class="dmg-bars" role="img" aria-label="Primerjava DPS-a štirih načinov igranja; točne vrednosti so izpisane ob stolpcih.">{bars(r)}</div>'
    h += (f'<p class="small dmg-one">En perfekten Snipe = <b data-one="snipe">{r["one_snipe"] / r["one_la"]:.0f}</b> Lightning Arrow strelov, '
          f'na zamrznjenem bossu <b data-one="frozen">{r["one_frozen"] / r["one_la"]:.0f}</b>.</p>')
    h += '<form class="dmg-form"><fieldset><legend>Tvoj bow (številke z itema)</legend>'
    h += field("pmin", "Physical min") + field("pmax", "Physical max") + field("emin", "Elemental min") + field("emax", "Elemental max") + field("aps", "Attacks per Second", "0.01", "0.5", "3")
    h += '</fieldset><fieldset><legend>Ostalo</legend>'
    h += field("flat", "Flat damage z gearja", hint="povprečje z ringov, gloves in quiverja") + field("inc", "Increased damage (%)", hint="tree, quiver in jeweli skupaj") + field("ias", "Attack speed (%)", hint="brez supporta in Tailwinda")
    h += (f'<label><span>Gem level: <b data-out="lvl">{DEF["lvl"]}</b></span><input type="range" name="lvl" min="5" max="20" value="{DEF["lvl"]}"></label>'
          f'<label><span>Bursti rodov na strel: <b data-out="bursts">{DEF["bursts"]}</b></span><input type="range" name="bursts" min="1" max="10" value="{DEF["bursts"]}"></label>')
    h += '<label class="ck"><input type="checkbox" name="em" checked> Endless Munitions</label><label class="ck"><input type="checkbox" name="gw" checked> Gathering Winds (10 Tailwind)</label>'
    h += '</fieldset></form><noscript><p class="small">Za spreminjanje vrednosti potrebuješ JavaScript.</p></noscript></div>'
    return h


def gear_table():
    rows = [("Lightning Arrow sam", lambda g, l: LM.la_rods(g, l, 0)), ("+ rodi, 2 bursta na strel", lambda g, l: LM.la_rods(g, l, 2)),
            ("+ rodi, 4 bursti na strel", lambda g, l: LM.la_rods(g, l, 4)), ("+ rodi, 8 burstov na strel", lambda g, l: LM.la_rods(g, l, 8)),
            ("Ice Shot sam", LM.ice_dps), ("Perfekten Snipe", lambda g, l: LM.snipe_dps(g, l, False)),
            ("En Snipe na zamrznjenem bossu (damage)", lambda g, l: LM.snipe_hit(g, l, True))]
    step = lambda x: 10 if x < 10000 else 100
    body = []
    for label, f in rows:
        body.append([label] + [num(f(g, l), step(f(g, l))) for g, l in LM.GEARS])
    return ('<h3 id="tabela">Isti build s tremi gearji</h3>' + table(["", "Konec kampanje (gem 14)", "Budget mape (gem 16)", "Dober gear (gem 20)"], body, (1, 2, 3))
            + '<p class="small dim">Konec kampanje: Artillery Bow s 60 % phys. Budget: Heavy Bow s 120 % phys. Dober gear: Obliterator Bow 250–452 phys in flat damage na vseh kosih, kot v Fubgunovem planerju.</p>')


def support_tables():
    s = LM.support_rows()
    a = table(["Support v Lightning Arrow", "Na bossu z rodi", "V mapah"], [[f"{{{{g:{n}}}}}", f"+{x:.0f} %", f"+{y:.0f} %"] for n, x, y in s["la"]], (1, 2))
    b = table(["Support v Lightning Rod", "Na bossu z rodi"], [[f"{{{{g:{n}}}}}", f"+{x:.0f} %"] for n, x in s["rod"]], (1,))
    return f'<div class="grid g2">{a}{b}</div>'


def build(write, builds, gem_icon):
    Ctx.page = "deadeye"
    v = values()
    t = lambda s: fill(s, v)
    toc = [(2, "nakratko", "Na kratko"), (2, "verzije", "Katere verzije obstajajo"), (2, "matematika", "Kaj je matematično najboljše")]
    m = '<h2 id="nakratko">Na kratko</h2><dl class="qa">' + "".join(f"<dt>{esc(q)}</dt><dd>{inline(t(a))}</dd>" for q, a in D.TLDR) + "</dl>"
    # verzije
    m += '<h2 id="verzije">Katere verzije obstajajo</h2><p class="muted">Vse štiri igraš z istim ascendancyjem. Prvi dve delita bow, quiver in večino treeja, zato lahko med njima menjaš.</p><div class="grid g2">'
    for name, who, cl, bo, ce, ea, desc, src, url, own in D.VARIANTS:
        links = (f'<a href="{own}">Naš build →</a>' if own else "") + f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(src)} ↗</a>'
        m += (f'<div class="card var-card"><h3>{esc(name)}</h3><span class="badge gold">{esc(who)}</span><p>{inline(desc)}</p>'
              + ('<div class="var-r">' + "".join(f"<span>{lab} {stars(x)}</span>" for lab, x in (("Mape", cl), ("Bossi", bo), ("Poceni", ce), ("Enostavno", ea))) + "</div>" if cl else "")
              + f'<div class="src-links">{links}</div></div>')
    m += '</div><p class="small dim">Ocene 1–5 so naša presoja iz vodičev in računa spodaj, pred podatki iz lige.</p>' + md(D.VARIANTS_NOTE)
    # matematika
    m += '<h2 id="matematika">Kaj je matematično najboljše</h2>' + md(t(D.MATH_INTRO)) + calculator()
    m += md(t(D.MATH_RODS), toc) + gear_table() + md(t(D.MATH_LIMITS)) + md(t(D.ASC_TEXT), toc) + md(t(D.SUPPORT_TEXT), toc) + support_tables() + md(t(D.SUPPORT_NOTE))
    m += md(t(D.GEAR_TEXT), toc) + table(["Mod", "DPS na bossu"], [[n, f"+{dec(x)} %"] for n, x in LM.gear_rows()], (1,)) + md(t(D.GEAR_NOTE))
    ref = dict((r[0], r) for r in LM.bow_rows())["Heavy Bow"]
    m += table(["Bow", "Level", "Physical", "APS", "Na bossu", "Sam Lightning Arrow"],
               [[(f"{{{{u:{n}}}}} + isti quiver" if n == "Widowhail" else n), req, ph, dec(a, 2), f"{x / ref[4] * 100:.0f} %", f"{y / ref[5] * 100:.0f} %"] for n, req, ph, a, x, y in LM.bow_rows()], (1, 2, 3, 4, 5))
    m += '<p class="small dim">100 % = Heavy Bow. Vsi (razen Widowhaila) s 120 % increased Physical Damage in +18 flat.</p>' + md(t(D.BOW_NOTE))
    # budget
    toc.append((2, "budget", "Prijetna budget verzija"))
    m += '<h2 id="budget">Prijetna budget verzija</h2>' + md(t(D.BUDGET))
    # leveling
    toc.append((2, "leveling", "Leveling po levelih"))
    m += '<h2 id="leveling">Leveling po levelih</h2>' + md(D.LEVELING_INTRO)
    for ph in next(b for b in builds if b["slug"] == "lightning-arrow-deadeye")["leveling"]:
        m += f'<div class="phase"><div class="ph"><span class="lv">{esc(ph["lv"])}</span><b>{esc(ph["title"])}</b></div>{md(ph["text"])}</div>'
    m += md(D.LEVELING_OUTRO)
    # rotacije
    toc.append((2, "rotacija", "Kako igraš"))
    m += '<h2 id="rotacija">Kako igraš</h2><div class="grid g3">' + "".join(
        f'<div class="card"><h3>{esc(n)}</h3><ol class="rot">{"".join(f"<li>{inline(x)}</li>" for x in st)}</ol></div>' for n, st in D.ROTATIONS) + "</div>"
    m += '<p class="small muted">To je Lightning Arrow. Rotacija za Ice Shot + Snipe je na strani <a href="buildi/ice-shot-deadeye.html#igra">Ice Shot Deadeye</a>.</p>'
    # video
    toc.append((2, "video", "Video vodiči"))
    m += '<h2 id="video">Video vodiči</h2>'
    for title, vids in D.VIDEOS:
        m += f"<h3>{esc(title)}</h3><div class=\"vids\">"
        for ch, nm, vid, ln, patch, why in vids:
            m += (f'<div class="vid"><div><a class="vid-t" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">{esc(nm)} ↗</a>'
                  f'<p class="small muted">{inline(why)}</p></div><div class="vid-m"><b>{esc(ch)}</b><span class="small dim">{esc(ln + " · " if ln else "")}patch {esc(patch)}</span></div></div>')
        m += "</div>"
    m += f'<p class="small dim">{esc(D.VIDEO_NOTE)}</p>'
    toc.append((2, "viri", "Viri"))
    m += '<h2 id="viri">Viri</h2><ul class="small">' + "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(n)} ↗</a></li>' for n, u in D.SOURCES) + "</ul>"
    h = hero("Ranger · Deadeye · 1.0", 'Lightning Arrow <span class="g">Deadeye</span>', esc(D.LEAD), ico=gem_icon("Lightning Arrow"), attr="dex",
             extra='<p style="margin-top:16px"><a class="btn" href="buildi/lightning-arrow-deadeye.html">Build: Lightning Arrow</a> <a class="btn ghost" href="buildi/ice-shot-deadeye.html">Build: Ice Shot</a></p>')
    body = f'<div class="two-col"><article class="prose">{m}</article><aside>{toc_html(toc)}</aside></div>'
    write("deadeye.html", layout("deadeye.html", "Lightning Arrow Deadeye", body, D.LEAD, active="buildi.html", hero=h, scripts=["deadeye.js"]))
