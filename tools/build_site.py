"""Zgradi vse strani v docs/.

Zaženi: python3 build_data.py && python3 build_site.py
"""
import json
import re
import sys
from collections import defaultdict

from common import CONTENT, DATA, DOCS, load, slug
import render as R
from render import Ctx, esc, hero, inline, layout, md, toc_html

sys.path.insert(0, str(CONTENT))
from builds import BUILDS  # noqa: E402
from classes import CLASSES  # noqa: E402
import guides as G  # noqa: E402
import viri as V  # noqa: E402
import igra as P  # noqa: E402
import meta as M  # noqa: E402
import page_deadeye  # noqa: E402

SITE = DATA / "site"
CDN = "https://cdn.poe2db.tw/image/Art/2DItems/"
LAUNCH_ISO = "2026-12-11T19:00:00Z"  # 20:00 CET

TAG_SL = {
    "starter": "League starter", "budget": "Budget", "hc": "Hardcore", "ssf": "SSF", "melee": "Melee",
    "ranged": "Ranged", "caster": "Caster", "minion": "Minioni", "endgame": "Endgame", "new10": "Nov v 1.0",
}
RATING_SL = [("clear", "Mapping"), ("boss", "Bossing"), ("def", "Defence"), ("budget", "Poceni"), ("easy", "Enostavnost")]
ATTR_SL = {"str": "Strength", "dex": "Dexterity", "int": "Intelligence"}
STATUS_BADGE = {"new": ("new", "Novo 1.0"), "changed": ("changed", "Spremenjeno"), "removed": ("removed", "Odstranjeno"),
                "renamed": ("removed", "Preimenovano")}
SKIP_SECTIONS = {"Bug Fixes", "Microtransaction Changes", "User Interface Changes", "New Platforms and Languages", "Uvod"}


def json_dumps(o):
    return json.dumps(o, separators=(",", ":"))


def write(path, html_):
    p = DOCS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html_, encoding="utf-8")


def img(src, alt="", cls="", size=None):
    if not src:
        return ""
    s = f' width="{size}" height="{size}"' if size else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<img src="{esc(src)}" alt="{esc(alt)}" loading="lazy" decoding="async" '
            f'referrerpolicy="no-referrer"{s}{c} onerror="this.style.visibility=\'hidden\'">')


def badge(kind, text):
    return f'<span class="badge {kind}">{esc(text)}</span>'


def status_badge(st):
    if not st:
        return ""
    k, t = STATUS_BADGE[st]
    return badge(k, t)


def patch_list(lines, limit=8):
    if not lines:
        return ""
    h = "<ul>"
    for l in lines[:limit]:
        t = l["t"] if isinstance(l, dict) else l
        kids = l.get("s", []) if isinstance(l, dict) else []
        h += f"<li>{esc(t)}"
        if kids:
            h += "<ul>" + "".join(f"<li>{esc(k)}</li>" for k in kids[:6]) + "</ul>"
        h += "</li>"
    return h + "</ul>"


# ------------------------------------------------------------------ PODATKI
def load_all():
    gems = load(SITE / "gems.json")
    uniques = load(SITE / "uniques.json")
    currency = load(SITE / "currency.json")
    flat = [tuple(x) for x in load(SITE / "flat_patch.json")]
    patch = load(DATA / "patch" / "patch10.json")
    nodes = load(SITE / "asc_nodes.json")
    acts = load(DATA / "poe2db" / "acts.json")
    Ctx.gems = gems
    Ctx.uniques = uniques
    Ctx.cur = {i["name"]: i.get("icon") for v in currency.values() for i in v}
    Ctx.removed = set(patch["removed_supports"])
    Ctx.renamed = patch["renamed"]
    return gems, uniques, currency, flat, patch, nodes, acts


def asc_norm(name):
    return {"Witch Hunter": "Witchhunter", "Witch-hunter": "Witchhunter"}.get(name, name)


def asc_patch(flat, asc):
    out = []
    for sec, sub, t, kids in flat:
        if sec == "Ascendancy Changes" and asc_norm(sub) == asc:
            out.append({"t": t, "s": kids})
    return out


def search_patch(flat, keywords, limit=8):
    """Patch vrstice za build: najprej tiste, ki se začnejo s ključno besedo."""
    scored = []
    seen = set()
    for i, (sec, sub, t, kids) in enumerate(flat):
        if sec in SKIP_SECTIONS or sec.startswith("Bug Fixes"):
            continue
        best = 0
        for k_i, kw in enumerate(keywords):
            w = 10 - k_i  # prve ključne besede so pomembnejše
            if asc_norm(sub) == kw:
                best = max(best, 30 + w)
            elif re.match(r"^(?:The\s+)?" + re.escape(kw) + r"\b", t):
                best = max(best, 20 + w)
            elif re.search(r"\b" + re.escape(kw) + r"\b", t):
                best = max(best, 5 + w)
        if best and t not in seen:
            seen.add(t)
            scored.append((-best, i, {"t": t, "s": kids}))
    scored.sort(key=lambda x: (x[0], x[1]))
    return [x[2] for x in scored[:limit]]


def class_of(name):
    return next(c for c in CLASSES if c["name"] == name)


def asc_info(asc_name):
    for c in CLASSES:
        for a in c["ascendancies"]:
            if a["name"] == asc_name:
                return c, a
    return None, None


def node_desc(asc_name, node, nodes_db):
    """Opis ascendancy node: ročno (classes.py) ali iz uradnega treeja."""
    c, a = asc_info(asc_name)
    for n in (a or {}).get("nodes", []) or []:
        if n[0] == node:
            return inline(n[1]), "sl"
    for n in nodes_db:
        if n["asc"] == asc_name and n["name"] == node:
            return asc_lines(n), "en"
    return "", ""


def asc_lines(n):
    out = []
    ch = [x[8:] for x in n["lines"] if x.startswith("Choice: ")]
    base = [x for x in n["lines"] if not x.startswith("Choice: ")]
    if base:
        out.append(esc(" · ".join(base)))
    if ch:
        out.append("<b>Izbira:</b> " + " / ".join(esc(x) for x in ch))
    return " ".join(out)


def asc_steps(b):
    """Ascendancy po Trialih: vsak korak je seznam nodov (2 pointa na Trial)."""
    return [list(x) if isinstance(x, (tuple, list)) else [x] for x in b["asc_order"]]


def check_asc(b):
    """Opozori, če vrstni red ni izvedljiv: neznan node, manjkajoč predpogoj ali več kot 2 pointa na Trial."""
    g = load(SITE / "asc_graph.json")[b["asc"]]
    by_id = {v: k for k, v in g["names"].items()}
    have, spent = {g["start"], *g["free"]}, 0
    for i, step in enumerate(asc_steps(b), 1):
        for name in step:
            goal = g["names"].get(name)
            if not goal:
                Ctx.warnings.append(f"[{b['slug']}] neznan ascendancy node: {name}")
                continue
            # najkrajša pot od že vzetih nodov; prehod čez drug notable je dražji, da ga izbere le, če mora
            dist, par, todo = {k: 0 for k in have}, {}, set(have)
            while todo:
                u = min(todo, key=lambda x: (dist[x], x))
                todo.discard(u)
                for v in g["adj"].get(u, []):
                    w = dist[u] + (1 if v == goal or v not in by_id else 50)
                    if v not in have and w < dist.get(v, 999):
                        dist[v], par[v] = w, u
                        todo.add(v)
            u, path = goal, []
            while u in par:
                path.append(u)
                u = par[u]
            miss = [by_id[x] for x in path[1:] if x in by_id]
            if miss:
                Ctx.warnings.append(f"[{b['slug']}] {name} rabi prej: {', '.join(miss)}")
            have |= set(path)
            spent += len(path)
        if spent > 2 * i:
            Ctx.warnings.append(f"[{b['slug']}] do {i}. Triala {spent} pointov (na voljo {2 * i})")


# ------------------------------------------------------------------ KOMPONENTE
def rating_bars(r):
    h = '<div class="stat-bars">'
    for k, label in RATING_SL:
        v = r.get(k, 0)
        h += (f'<div class="bar"><span>{label}</span><span class="tr"><span class="fl" style="width:{v * 20}%"></span></span>'
              f'<span class="v">{v}</span></div>')
    return h + "</div>"


def build_card(b, base=""):
    tags = "".join(badge("gold" if t == "starter" else ("new" if t == "new10" else ""), TAG_SL.get(t, t)) for t in b["tags"])
    c = class_of(b["cls"])
    attrs = "".join(badge(a, ATTR_SL[a][:3].upper()) for a in c["attrs"])
    bf = best_for(b)
    data = (f'data-f data-best="{bf}" data-cls="{esc(b["cls"])}" data-tags="{esc(" ".join(b["tags"]))}" data-tier="{b["tier"]}" '
            f'data-text="{esc((b["name"] + " " + b["asc"] + " " + b["cls"] + " " + b["dmg"]).lower())}"')
    return (f'<a class="card build-card a-{build_attr(b)}" href="{base}buildi/{b["slug"]}.html" {data}>'
            f'<div class="bc-ico"><span class="socket">{R.icon(gem_icon(b["skills"][0]["main"]), "", 52)}</span>'
            f'<span class="tier {b["tier"]}">{b["tier"]}</span></div><div><h3>{esc(b["name"])}</h3>'
            f'<div class="small muted">{esc(b["cls"])} · <b style="color:var(--gold2)">{esc(b["asc"])}</b> · {esc(b["dmg"])}</div>'
            f'<div class="meta"><span class="badge best-badge {"green" if bf == "mapping" else ("new" if bf == "bossing" else "gold")}">★ {BEST_SL[bf]}</span>{attrs}{tags}</div><p>{esc(b["summary"])}</p></div></a>')


def gem_icon(name):
    return Ctx.gems.get(name, {}).get("icon", "")


def build_attr(b):
    """Barva builda: barva glavnega gema, sicer prvi atribut classa."""
    col = Ctx.gems.get(b["skills"][0]["main"], {}).get("color")
    return col if col in ("str", "dex", "int") else class_of(b["cls"])["attrs"][0]


def n_supports(n):
    if n == 0:
        return ""
    return f"{n} " + {1: "support", 2: "supporta", 3: "supporti", 4: "supporti"}.get(n, "supportov")


def skill_setup(s):
    main = R.gem_tag(s["main"])
    sups = "".join(R.gem_tag(x) for x in s["supports"]) or '<span class="dim small">brez supportov (Spirit / ascendancy skill)</span>'
    ico = gem_icon(s["main"])
    sock = f'<span class="socket sm">{R.icon(ico, "", 30)}</span>' if ico else ""
    return (f'<div class="skill-setup"><div class="sh"><span class="main">{sock}{main}</span>'
            f'<span class="dim small">{n_supports(len(s["supports"]))}</span></div>'
            f'<div class="sb">{sups}</div><div class="note">{inline(s["note"])}</div></div>')


# ------------------------------------------------------------------ STRANI
def page_index(gems, uniques, patch):
    starters = [b for b in BUILDS if "starter" in b["tags"] and b["tier"] == "S"]
    extra = (f'<div class="countdown" data-countdown="{LAUNCH_ISO}" aria-label="Odštevanje do izida 1.0"></div>'
             f'<p class="small dim">Izid: <b>petek, 11. 12. 2026, ob 20:00</b> (CET) · liga Conquerors of Wraeclast</p>')
    h = hero("Path of Exile 2 · 1.0 · Conquerors of Wraeclast",
             'Vodiči za <span class="g">PoE2 1.0</span>',
             "Buildi, leveling, crafting, uniqui, gemi in vse spremembe polnega izida, zbrano na enem mestu v slovenščini. "
             "Imena iz igre ostanejo v angleščini.", big=True, extra=extra)
    navs = [
        ("deadeye.html", gem_icon("Lightning Arrow"), "Lightning Arrow Deadeye", "Vse verzije, kaj je matematično najboljše (s kalkulatorjem), budget, leveling in video vodiči."),
        ("buildi.html", gem_icon("Boneshatter"), "Buildi", f"{len(BUILDS)} build vodičev za vseh 27 ascendancyjev, z oceno in levelingom."),
        ("razredi.html", CDN + "Currency/Sanctum/BalbalaCoin1.webp", "Classi", "10 classov in 27 ascendancyjev, vključno z novima Duelist in Shadow."),
        ("leveling.html", CDN + "QuestItems/Skillbooks/BileSoakedTome.webp", "Leveling", "Kampanja v 6 aktih: pravila, trajne nagrade, skilli po classih."),
        ("crafting.html", CDN + "Currency/CurrencyAddModToRare.webp", "Crafting", "Currency, essence, omeni, desecration, rune in novi league material."),
        ("predmeti.html", uniques.get("Astramentis", {}).get("icon", ""), "Uniqui", f"{len(uniques)} uniquov z iskalnikom; novi in spremenjeni v 1.0."),
        ("gemi.html", CDN + "Gems/UncutSkillGem.webp", "Gemi", f"{len(gems)} skill, support in spirit gemov; odstranjeni in preimenovani."),
        ("endgame.html", CDN + "Maps/EndgameMaps/EndgameMap15.webp", "Endgame", "Atlas, Waystoni, nov Atlas Tree (75 pointov), pinnacle bossi."),
        ("liga.html", CDN + "Currency/CurrencyModValues.webp", "Liga", "Conquerors of Wraeclast: vojska, gradovi, frakcije in poveljniki."),
        ("osnove.html", CDN + "Currency/CurrencyIdentification.webp", "Osnove", "Mehanike igre in vse, kar je 1.0 spremenil (crit, ailmenti, flaski)."),
        ("patch.html", CDN + "Currency/CurrencyRerollRare.webp", "Patch 1.0", f"Celotne patch notes ({sum(len(s['items']) + sum(len(x['items']) for x in s['subs']) for s in patch['sections'])} vrstic) z iskalnikom."),
        ("viri.html", CDN + "Currency/CurrencyDuplicate.webp", "Viri buildov", "Mobalytics, Maxroll, poe.ninja ladder in Path of Building: kje najti še več buildov."),
    ]
    body = f'<div class="callout info">{md(G.STATUS)}</div>' if getattr(G, "STATUS", "") else ""
    body += '<section><div class="grid g3">'
    for href, ico, t, d in navs:
        body += (f'<a class="card navcard" href="{href}"><span class="socket">{R.icon(ico, "", 44)}</span>'
                 f'<div><h3>{t}</h3><p>{d}</p></div></a>')
    body += "</div></section>"
    body += ('<section><div class="sec-head"><h2>Najboljši <span class="g">league starterji</span></h2>'
             '<p>Naša izbira za začetek lige: poceni, varni in dovolj močni za prve mape. Ocene so pred izidom; po izidu jih preverimo.</p></div>'
             '<div class="grid g2">' + "".join(build_card(b) for b in starters) + '</div>'
             '<p><a class="btn" href="buildi.html">Vsi buildi →</a></p></section>')
    body += '<section class="prose">' + md(G.PATCH_SUMMARY) + '<p><a class="btn" href="patch.html">Celotne patch notes →</a></p></section>'
    body += '<section><div class="sec-head"><h2>Classi</h2></div><div class="grid g3">'
    for c in CLASSES:
        body += class_card(c)
    body += "</div></section>"
    write("index.html", layout("index.html", "PoE2 vodiči", body, "Slovenski vodiči za Path of Exile 2 1.0: buildi, leveling, crafting, uniqui, gemi in patch notes.",
                               active="index.html", hero=h))


def class_card(c, base=""):
    attrs = "".join(badge(a, ATTR_SL[a]) for a in c["attrs"])
    new = badge("new", "Nov v 1.0") if c.get("new") else ""
    ascs = "".join(badge("new" if a.get("new") else "gold", a["name"]) for a in c["ascendancies"])
    return (f'<a class="card class-card a-{c["attrs"][0]}" href="{base}razredi.html#{c["id"]}"><div class="top"><span class="ico">{c["letter"]}</span>'
            f'<div><h3>{c["name"]}</h3><div class="attrs">{attrs}{new}</div></div></div>'
            f'<p class="small muted" style="margin:0">{esc(c["tagline"])}</p><div class="asc-list">{ascs}</div></a>')


def page_builds():
    h = hero("Buildi · pred izidom 1.0", 'Build <span class="g">vodiči</span>',
             f"{len(BUILDS)} buildov za vse classe. Vsak ima skille s supporti, vrstni red ascendancyja, gear, leveling in vse 1.0 spremembe, ki ga zadevajo.")
    tiers = {"S": "Najmočnejši in najbolj zanesljivi", "A": "Zelo dobri, malo več investicije ali znanja", "B": "Dobri, nišni ali negotovi pred izidom"}
    body = (f'<div class="callout warn"><b class="t">Ocene so pred izidom (preverjeno {M.DATE})</b><p>Tiere smo primerjali s tier listami in creatorji '
            f'pred izidom in jih ponekod popravili (<a href="#meta">primerjava spodaj</a>). Ladder podatkov še ni: igra izide 11. 12. ob 20:00, '
            f'po izidu jih preverimo s poe.ninja.</p><p>{inline(M.SAFEST)}</p></div>')
    body += '<div class="toolbar"><input type="search" placeholder="Išči build, skill, ascendancy …" data-search aria-label="Išči build">'
    body += '<div class="chips" data-chips="best"><button class="chip" data-v="mapping">Najboljši za mapping</button><button class="chip" data-v="bossing">Najboljši za bossing</button><button class="chip" data-v="both">Oboje</button></div>'
    body += '<div class="chips" data-chips="cls">' + "".join(f'<button class="chip" data-v="{c["name"]}">{c["name"]}</button>' for c in CLASSES) + "</div>"
    body += '<div class="chips" data-chips="tags">' + "".join(f'<button class="chip" data-v="{k}">{v}</button>' for k, v in TAG_SL.items()) + "</div>"
    body += '<span class="count" data-count></span></div>'
    body += '<div data-filter-list>'
    for t, d in tiers.items():
        bs = [b for b in BUILDS if b["tier"] == t]
        body += f'<section data-group><div class="sec-head"><h2><span class="tier {t}" style="display:inline-grid;vertical-align:middle;margin-right:8px">{t}</span>Tier {t}</h2><p>{d}</p></div><div class="grid g2">'
        body += "".join(build_card(b) for b in bs) + "</div></section>"
    body += "</div>"
    body += meta_section()
    # tabela
    body += ('<section><h2>Primerjava vseh buildov</h2><p class="muted small">Klikni na naslov stolpca za razvrščanje (npr. po bossingu ali ceni). Ocene 1–5.</p>'
             '<div class="tbl-wrap"><table data-sortable><thead><tr><th>Tier</th><th>Build</th><th>Ascendancy</th><th>Najboljši za</th>'
             + "".join(f"<th>{l}</th>" for _, l in RATING_SL) + "<th>Skupaj</th></tr></thead><tbody>")
    for b in sorted(BUILDS, key=lambda x: (x["tier"], -sum(x["ratings"].values()))):
        tot = sum(b["ratings"].values())
        body += (f'<tr><td data-v="{"SAB".index(b["tier"])}"><span class="tier {b["tier"]}">{b["tier"]}</span></td><td><a href="buildi/{b["slug"]}.html">{esc(b["name"])}</a></td>'
                 f'<td>{esc(b["asc"])}</td><td>{BEST_SL[best_for(b)]}</td>' + "".join(f'<td class="num">{b["ratings"][k]}</td>' for k, _ in RATING_SL)
                 + f'<td class="num"><b>{tot}</b></td></tr>')
    body += "</tbody></table></div></section>"
    body += ('<section class="card cta"><span class="socket">' + R.icon(CDN + "Currency/CurrencyDuplicate.webp", "", 44) + '</span>'
             '<div><h3>Še več buildov</h3><p class="muted">Mobalytics, Maxroll, poe.ninja ladder, Path of Building in skupnost: '
             'kje najti nove builde in kako po izidu preveriš, kaj res igrajo top igralci.</p></div>'
             '<a class="btn" href="viri.html">Viri buildov →</a></section>')
    write("buildi.html", layout("buildi.html", "Buildi", body, "Build vodiči za Path of Exile 2 1.0.", active="buildi.html", hero=h, scripts=["filter.js"]))


TRIAL_LV = [25, 45, 60, 75]
TRIAL_SL = ["1. Trial (~lvl 25)", "2. Trial (~lvl 45)", "3. Trial (~lvl 60)", "4. Trial (~lvl 75)"]
ASC_EXTRA = {  # skilli iz ascendancyja, ki v opisu noda niso zapisani kot "Grants Skill"
    "Explosive Concoction": "Brew Concoction", "Shattering Concoction": "Brew Concoction",
    "Herald of Chayula": "Herald of the Dreamer", "Keeper of the Flame": "Order of the Keepers",
    "Dreamer's Path": "Order of the Keepers", "Demon Magus": "Vassal of K'Tash", "Covenant of K'Tash": "Infernal Covenant",
    "Exsanguinate": "Blood Barbs", "Blood Reservoir": "Sanguine Tides", "Dominate": "Dominion of Blood",
    "Summon Squire": "Esteemed Mentor", "Vaal Standard": "Bannerlord", "Liberator's Chariot": "Glorious Entrance",
    "Bloodstalker": "First Blood", "Ancestral Spirits": "Answered Call",
}


def asc_skill_map(nodes_db):
    m = {}
    for n in nodes_db:
        for l in n["lines"]:
            for mm in re.finditer(r"Grants Skill:\s*(.+?)(?:\s{2,}| · |$)", l):
                m[mm.group(1).strip()] = n["name"]
    m.update(ASC_EXTRA)
    return m


def best_for(b):
    if b.get("best"):
        return b["best"]
    r = b["ratings"]
    d = r["clear"] - r["boss"]
    return "mapping" if d >= 1 else ("bossing" if d <= -1 else "both")


BEST_SL = {"mapping": "Mapping", "bossing": "Bossing", "both": "Mapping in bossing"}
BEST_TXT = {"mapping": "Najmočnejši v mappingu; za bosse rabi več investicije.",
            "bossing": "Najmočnejši na bossih; clear map je počasnejši.",
            "both": "Uravnotežen: enako dober v mapah in na bossih."}


def overview(b):
    bf = best_for(b)
    r = b["ratings"]
    lvl = lambda v, words: words[min(len(words) - 1, max(0, v - 1))]
    cost = lvl(r["budget"], ["Drag", "Srednje drag", "Srednje", "Poceni", "Zelo poceni"])
    diff = lvl(r["easy"], ["Zahteven", "Zahteven", "Srednji", "Enostaven", "Zelo enostaven"])
    yes = lambda t: f'<span class="yes">✓</span>' if t in b["tags"] else '<span class="no">–</span>'
    stars = lambda v: "★" * v + '<span class="dim">' + "★" * (5 - v) + "</span>"
    return (f'<section class="overview" aria-label="Hitri pregled">'
            f'<div class="ov-best ov-{bf}"><span class="k">Najboljši za</span><b>{BEST_SL[bf]}</b><span class="small">{BEST_TXT[bf]}</span></div>'
            f'<div class="ov-grid">'
            f'<div><span class="k">Mapping</span><b class="stars">{stars(r["clear"])}</b></div>'
            f'<div><span class="k">Bossing</span><b class="stars">{stars(r["boss"])}</b></div>'
            f'<div><span class="k">Defence</span><b class="stars">{stars(r["def"])}</b></div>'
            f'<div><span class="k">Cena</span><b>{cost}</b></div>'
            f'<div><span class="k">Težavnost</span><b>{diff}</b></div>'
            f'<div><span class="k">Damage</span><b>{esc(b["dmg"])}</b></div>'
            f'<div><span class="k">League start</span><b>{yes("starter")}</b></div>'
            f'<div><span class="k">Hardcore</span><b>{yes("hc")}</b></div>'
            f'<div><span class="k">SSF</span><b>{yes("ssf")}</b></div>'
            f'</div></section>')


def gem_unlocks(b, asc_map):
    """Seznam (level, html_oznaka, opis) za vse geme builda."""
    rows = []
    seen = set()
    for si, s in enumerate(b["skills"]):
        for i, name in enumerate([s["main"]] + s["supports"]):
            if name in seen:
                continue
            seen.add(name)
            g = Ctx.gems.get(name, {})
            node = asc_map.get(name)
            k = next((j for j, st in enumerate(asc_steps(b)) if node in st), None) if node else None
            if k is not None:
                rows.append((TRIAL_LV[min(k, 3)], name, f"Ascendancy: {node} ({TRIAL_SL[min(k, 3)]})", i == 0 and si == 0))
            elif node:
                rows.append((TRIAL_LV[0], name, f"Ascendancy: {node}", i == 0 and si == 0))
            elif g.get("unlock"):
                kind = "Uncut Support Gem" if g["type"] == "support" else ("Uncut Spirit Gem" if g["type"] == "spirit" else "Uncut Skill Gem")
                rows.append((g["unlock"], name, f"{kind} tier {g['tier']}", i == 0 and si == 0))
            else:
                rows.append((None, name, "nov v 1.0, level še ni znan", i == 0 and si == 0))
    for name in re.findall(r"\{\{g:([^}|]+)", " ".join(x["text"] for x in b["leveling"])):  # skilli samo za leveling
        g = Ctx.gems.get(name, {})
        if name not in seen and name not in asc_map and g.get("unlock") and g["type"] != "support":
            seen.add(name)
            rows.append((g["unlock"], name, f"Uncut {'Spirit' if g['type'] == 'spirit' else 'Skill'} Gem tier {g['tier']} · za leveling", False))
    rows.sort(key=lambda x: (x[0] is None, x[0] or 0, not x[3]))
    return rows


KIND_SL = {"skill": "Skill", "support": "Support", "spirit": "Spirit", "meta": "Meta"}
PHASES = [("Najprej", "glavni skill in prva dva supporta (gem ima na začetku 2 support socketa)"),
          ("Nato", "setup, combo in utility skilli s prvim supportom"),
          ("Ko dobiš Spirit", "+30 Spirit v Aktu 1 (Freythorn) in +30 v Aktu 3 (The Azak Bog)"),
          ("Kasneje", "ostali supporti: 3., 4. in 5. socket dodaš z Lesser, Greater in Perfect Jeweller's Orb")]


def gem_kind(name):
    g = Ctx.gems.get(name, {})
    t = g.get("tags", [])
    if g.get("type") == "support":
        return "support"
    if g.get("type") == "spirit" or "Persistent" in t:
        return "spirit"
    if "Meta" in t:
        return "meta"
    return "skill"


def gem_order(b, unlocks):
    """Vrstni red gemov po fazah: glavni skill, setup/utility, spirit, ostali supporti."""
    info = {name: (lv, desc) for lv, name, desc, _ in unlocks}
    main = b["skills"][0]
    seen = set()
    phases = [[], [], [], []]

    def add(ph, name, role):
        if name not in seen:
            seen.add(name)
            phases[ph].append((name, role))

    lvl = lambda n: info.get(n, (None, ""))[0] or 999
    add(0, main["main"], "<b>primarni damage</b>")
    early = sorted(main["supports"], key=lambda n: (lvl(n), main["supports"].index(n)))[:2]
    for x in early:
        add(0, x, f"za {esc(main['main'])}")
    for sk in b["skills"][1:]:
        ph = 2 if gem_kind(sk["main"]) == "spirit" else 1
        add(ph, sk["main"], inline(sk["note"]))
        if sk["supports"]:
            add(ph, sk["supports"][0], f"za {esc(sk['main'])}")
    for x in main["supports"]:
        add(3, x, f"za {esc(main['main'])}")
    for sk in b["skills"][1:]:
        for x in sk["supports"][1:]:
            add(3, x, f"za {esc(sk['main'])}")
    phases[3].sort(key=lambda it: lvl(it[0]))
    h = '<div class="gem-order">'
    n = 0
    for (title, sub), items in zip(PHASES, phases):
        if not items:
            continue
        n += 1
        h += f'<div class="go-ph"><span class="go-n">{n}</span><div><b>{title}</b><span>{sub}</span></div></div><ul>'
        for name, role in items:
            lv, desc = info.get(name, (None, ""))
            when = (re.sub(r"^Ascendancy: (.+?) \((.+)\)$", r"Ascendancy: \1 · \2", desc) if desc.startswith("Ascendancy")
                    else (f"~level {lv}" if lv else "po izidu"))
            k = gem_kind(name)
            h += (f'<li><span class="kind {k}">{KIND_SL[k]}</span><span class="go-g">{R.gem_tag(name)}</span>'
                  f'<span class="go-r">{role}</span><span class="go-w">{esc(when)}</span></li>')
        h += "</ul>"
    return h + "</div>"


def play_section(b, unlocks):
    p = P.PLAY.get(b["slug"])
    if not p:
        Ctx.warnings.append(f"[{Ctx.page}] manjka PLAY v igra.py")
        return ""
    ico = gem_icon(b["skills"][0]["main"])
    h = '<h2 id="igra">Kako igraš</h2>'
    h += (f'<div class="play-dmg a-{build_attr(b)}"><span class="socket">{R.icon(ico, "", 48)}</span><div>'
          f'<span class="k">Primarni damage</span><p>{inline(p["dmg"])}</p></div></div>')
    h += '<h3>Combo in rotacija</h3><ol class="combo">' + "".join(f"<li>{inline(x)}</li>" for x in p["combo"]) + "</ol>"
    h += ('<h3>Vrstni red gemov</h3><p class="muted small">Kaj vzameš najprej in kaj kasneje. Leveli so približni. '
          'Splošna pravila so na strani <a href="../osnove.html#izbira-gemov">Osnove → Kako izbiraš geme</a>.</p>')
    return h + gem_order(b, unlocks)


def tier_change(prev, now):
    if not prev or prev == now:
        return '<span class="dim">–</span>'
    up = "SAB".index(now) < "SAB".index(prev)
    return f'<span class="chg {"up" if up else "down"}">{prev} → {now} {"↑" if up else "↓"}</span>'


def meta_callout(b):
    row = M.ROWS.get(b["slug"])
    if not row:
        return ""
    prev, txt = row
    chg = f"Tier {prev} → {b['tier']}. " if prev and prev != b["tier"] else ""
    return (f'<div class="callout info"><b class="t">Meta pred izidom ({M.DATE})</b><p>{chg}{inline(txt)} '
            f'<a href="../buildi.html#meta">Vsi buildi in viri →</a></p></div>')


def meta_section():
    h = (f'<section id="meta"><h2>Meta pred izidom <span class="g">({M.DATE})</span></h2>'
         '<p class="muted">Kaj o naših buildih pravijo tier liste in creatorji dan pred izidom. Kjer se je več virov strinjalo, smo tier popravili. '
         'Pravo meto bo pokazal ladder na poe.ninja nekaj dni po začetku lige.</p>'
         '<div class="tbl-wrap"><table class="meta-tbl"><thead><tr><th>Build</th><th>Tier</th><th>Sprememba</th><th>Kaj pravijo viri</th></tr></thead><tbody>')
    for b in sorted(BUILDS, key=lambda x: ("SAB".index(x["tier"]), x["name"])):
        prev, txt = M.ROWS.get(b["slug"], (None, ""))
        h += (f'<tr><td><a href="buildi/{b["slug"]}.html">{esc(b["name"])}</a></td><td><span class="tier {b["tier"]}">{b["tier"]}</span></td>'
              f'<td>{tier_change(prev, b["tier"])}</td><td class="small">{inline(txt)}</td></tr>')
    h += '</tbody></table></div><p class="small muted">Viri: ' + " · ".join(
        f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(n)}</a> ({esc(d)})' for n, u, d in M.SOURCES) + "</p></section>"
    return h


def tree_brackets(plan, tnodes):
    """Razdeli načrt na skupine po 10 levelov: [(do_levela, naslov, [node])]."""
    groups = []
    order = plan["order"]
    edges = [(2, 10)] + [(a, a + 9) for a in range(11, 100, 10)]
    for lo, hi in edges:
        ids = [x for i, x in enumerate(order, 1) if lo <= i + 1 <= hi]
        if ids:
            groups.append((hi, f"Level {lo}–{hi}", ids))
    extra = order[99:]
    if extra:
        groups.append((100 + len(extra), "Pointi iz questov", extra))
    return groups


def bracket_html(groups, tnodes):
    h = '<ol class="brackets">'
    for hi, title, ids in groups:
        nots = [tnodes[i] for i in ids if i in tnodes and tnodes[i][3] in (1, 2, 3)]
        small = defaultdict(int)
        for i in ids:
            n = tnodes.get(i)
            if n and n[3] in (0, 5):
                small[n[6]] += 1
        h += f'<li data-bracket="{hi}"><button class="bh" type="button"><b>{esc(title)}</b><span class="dim small">{len(ids)} pointov · pokaži na treeju</span></button><div class="bb">'
        if nots:
            h += "".join(f'<a href="#drevo" class="nt t{n[3]}" data-node="{n[0]}">{esc(n[6])}</a>' for n in nots)
        if small:
            h += '<div class="sm">' + ", ".join(f"{c}× {esc(nm)}" if c > 1 else esc(nm) for nm, c in sorted(small.items(), key=lambda x: -x[1])) + "</div>"
        h += "</div></li>"
    return h + "</ol>"


def level_plan(b, unlocks, groups, tnodes):
    rows = []
    edges = [(1, 10)] + [(a, a + 9) for a in range(11, 100, 10)]
    for lo, hi in edges:
        gem_cells = [f'<span class="gl">{R.gem_tag(n)}<i>{lv}</i></span>' for lv, n, how, main in unlocks if lv and lo <= lv <= hi]
        asc = [f'<b>{esc(node)}</b> <span class="dim small">{TRIAL_SL[k].split(" (")[0]}</span>' for k, st in enumerate(asc_steps(b)[:4]) for node in st if lo <= TRIAL_LV[k] <= hi]
        nots = []
        for g_hi, title, ids in groups:
            if g_hi == hi or (hi == 10 and g_hi == 10):
                nots = [tnodes[i] for i in ids if i in tnodes and tnodes[i][3] in (1, 2)]
        not_html = ", ".join(f'<a href="#drevo" data-node="{n[0]}">{esc(n[6])}</a>' for n in nots) or '<span class="dim">samo small nodi na poti</span>'
        rows.append(f'<tr><td class="num"><a href="#drevo" data-goto-level="{hi}">{lo}–{hi}</a></td><td>{" ".join(gem_cells) or "<span class=dim>–</span>"}</td>'
                    f'<td>{" ".join(asc) or "<span class=dim>–</span>"}</td><td class="small">{not_html}</td></tr>')
    return ('<div class="tbl-wrap"><table class="levelplan"><thead><tr><th>Level</th><th>Novi gemi</th><th>Ascendancy</th><th>Notable nodi</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table></div>")


def page_build(b, flat, nodes_db, asc_map, plans, tnodes, tree_ver):
    Ctx.page = f"buildi/{b['slug']}"
    base = "../"
    c, a = asc_info(b["asc"])
    plan = plans.get(b["slug"])
    toc = [(2, "zakaj", "Zakaj v 1.0"), (2, "igra", "Kako igraš"), (2, "skilli", "Skilli in supporti"), (2, "leveling", "Leveling po levelih"),
           (2, "drevo", "Passive tree"), (2, "ascendancy", "Ascendancy"), (2, "oprema", "Gear"), (2, "obramba", "Defence"),
           (2, "plusi", "Plusi in minusi"), (2, "patch", "1.0 spremembe")]
    tags = "".join(badge("gold" if t == "starter" else ("new" if t == "new10" else ""), TAG_SL.get(t, t)) for t in b["tags"])
    extra = f'<div class="meta flex" style="gap:8px;flex-wrap:wrap;margin-top:14px"><span class="tier {b["tier"]}">{b["tier"]}</span>{tags}{badge("blue", b["dmg"])}</div>'
    h = hero(f'Build · <a href="{base}razredi.html#{c["id"]}">{b["cls"]}</a> · {b["asc"]}', esc(b["name"]), esc(b["summary"]), extra=extra,
             ico=gem_icon(b["skills"][0]["main"]), attr=build_attr(b))
    unlocks = gem_unlocks(b, asc_map)
    groups = tree_brackets(plan, tnodes) if plan else []
    m = ""
    if b["asc"] == "Deadeye":
        m += ('<div class="callout tip"><b class="t">Podrobna stran za bow Deadeye</b><p>Primerjava verzij, izračun damagea s kalkulatorjem, budget gear in video vodiči: '
              '<a href="../deadeye.html">Lightning Arrow Deadeye →</a></p></div>')
    m += f'<h2 id="zakaj">Zakaj v 1.0</h2><div class="callout ok">{md(b["why10"])}</div>'
    m += meta_callout(b)
    m += play_section(b, unlocks)
    m += '<h2 id="skilli">Skilli in supporti</h2><p class="muted small">Hover (ali tap) na gem pokaže opis. Supporti so razvrščeni po pomembnosti; zadnje lahko med levelanjem izpustiš.</p>'
    m += "".join(skill_setup(s) for s in b["skills"])
    # leveling
    m += '<h2 id="leveling">Leveling po levelih</h2>'
    for ph in b["leveling"]:
        m += f'<div class="phase"><div class="ph"><span class="lv">{esc(ph["lv"])}</span><b>{esc(ph["title"])}</b></div>{md(ph["text"])}</div>'
    m += ('<h3>Načrt po levelih</h3><p class="small muted">Kaj dobiš v vsakem obdobju: nove geme, ascendancy in notable node. '
          'Klik na level pokaže stanje na treeju. Leveli gemov so približni (Uncut gem tega tiera dropa v zonah okoli tega levela).</p>')
    m += level_plan(b, unlocks, groups, tnodes)
    m += '<details class="act"><summary><b>Kdaj dobiš posamezen gem</b><span class="dim small">' + str(len(unlocks)) + ' gemov</span></summary><div class="ab"><div class="tbl-wrap"><table><thead><tr><th>~Level</th><th>Gem</th><th>Vir</th></tr></thead><tbody>'
    m += "".join(f'<tr><td class="num">{lv or "?"}</td><td>{R.gem_tag(n)}{" <span class=\"badge gold\">glavni skill</span>" if main else ""}</td><td class="small muted">{esc(how)}</td></tr>' for lv, n, how, main in unlocks)
    m += "</tbody></table></div></div></details>"
    # drevo
    m += '<h2 id="drevo">Passive tree</h2>'
    m += md(b["tree"])
    if plan:
        note = ("GGG ga je pred izidom objavil z oznako preview, zato ga po izidu še enkrat preverimo. " if "preview" in tree_ver else "")
        m += (f'<div class="callout info"><b class="t">Uradni tree {esc(tree_ver)}</b><p>{note}Načrt je samodejno izračunan iz ključnih besed builda (damage, defence, weapon). '
              'Je dobro izhodišče, ne pa edina prava pot. Point n ≈ level n+1; pointi iz questov niso šteti, zato boš malo pred načrtom.</p></div>')
        m += (f'<div class="tree-wrap"><div class="tree-viewer" data-plan="{esc(json_dumps({"start": plan["start"], "order": plan["order"]}))}" data-level="30">'
              '<div class="tree-top"><label class="tree-lv"><span data-level-label>Level 30</span>'
              f'<input type="range" min="1" max="{len(plan["order"]) + 1}" value="30" aria-label="Level chara"></label>'
              '<div class="tree-btns"><button type="button" data-act="out" aria-label="Pomanjšaj">−</button><button type="button" data-act="in" aria-label="Povečaj">+</button>'
              '<button type="button" data-act="plan">Cel načrt</button><button type="button" data-act="all">Cel tree</button></div></div>'
              '<canvas aria-label="Passive tree z označenim načrtom"></canvas><div class="tree-tip" hidden></div>'
              '<div class="tree-legend"><span><i class="lg on"></i>allocated</span><span><i class="lg nw"></i>trenutno obdobje (10 levelov)</span><span><i class="lg key"></i>keystone</span><span><i class="lg jw"></i>jewel socket</span><span class="dim">kolešček / dva prsta: zoom · vleka: premik</span></div>'
              '<noscript><p class="small">Za prikaz treeja potrebuješ JavaScript; seznam pointov je spodaj.</p></noscript></div>')
        m += '<h3>Katere node vzeti</h3>' + bracket_html(groups, tnodes) + "</div>"
    else:
        m += '<div class="callout info"><p>Načrt treeja za ta build dodamo ob izidu 1.0.</p></div>'
    # ascendancy
    m += f'<h2 id="ascendancy">Ascendancy: {esc(b["asc"])}</h2>'
    m += f'<p class="muted">{inline(a["summary"])}</p>' if a else ""
    m += '<ol class="steps">'
    lang_en = False
    check_asc(b)
    for i, st in enumerate(asc_steps(b), 1):
        label = TRIAL_SL[i - 1] if i <= 4 else ""
        m += f'<li><p><b>{" + ".join(esc(n) for n in st)}</b> <span class="dim small">· {label}</span></p>'
        for n in st:
            d, lang = node_desc(b["asc"], n, nodes_db)
            lang_en = lang_en or lang == "en"
            m += f'<p class="small muted">{(esc(n) + ": ") if len(st) > 1 and d else ""}{d}</p>' if d else ""
        m += "</li>"
    m += "</ol>"
    if lang_en:
        m += '<p class="small dim">Vsak Trial da 2 pointa. Opisi nodov v angleščini so iz uradnega 1.0 treeja.</p>'
    m += f'<h2 id="oprema">Gear</h2>{md(b["gear"])}'
    m += f'<h2 id="obramba">Defence</h2>{md(b["defense"])}'
    m += ('<h2 id="plusi">Plusi in minusi</h2><div class="pros-cons">'
          f'<div class="card pro"><b>Plusi</b><ul>{"".join(f"<li>{inline(x)}</li>" for x in b["pros"])}</ul></div>'
          f'<div class="card con"><b>Minusi</b><ul>{"".join(f"<li>{inline(x)}</li>" for x in b["cons"])}</ul></div></div>')
    pl = search_patch(flat, b["patch"], limit=10)
    m += ('<h2 id="patch">1.0 spremembe, ki zadevajo ta build</h2>'
          '<p class="small muted">Samodejno izbrane vrstice iz uradnih patch notes (v angleščini).</p>'
          f'<div class="patchbox">{patch_list(pl, 10) or "<p>Ni najdenih vrstic.</p>"}</div>')
    side = toc_html(toc) + f'<div class="card" style="margin-top:14px"><b>Ocena</b>{rating_bars(b["ratings"])}</div>'
    others = [x for x in BUILDS if x["cls"] == b["cls"] and x["slug"] != b["slug"]]
    if others:
        side += '<div class="card" style="margin-top:14px"><b>Drugi buildi za ' + esc(b["cls"]) + "</b>" + "".join(
            f'<p class="small" style="margin:6px 0 0"><a href="{o["slug"]}.html">{esc(o["name"])}</a></p>' for o in others) + "</div>"
    body = overview(b) + f'<div class="two-col"><article class="prose">{m}</article><aside>{side}</aside></div>'
    write(f"buildi/{b['slug']}.html", layout(f"buildi/{b['slug']}.html", b["name"], body, b["summary"], active="buildi.html", hero=h,
                                             scripts=["tree.js"] if plan else []))


def page_classes(flat, nodes_db):
    Ctx.page = "razredi"
    h = hero("10 classov · 27 ascendancyjev", 'Classi in <span class="g">ascendancy</span>',
             "Vsak class z začetnim levelingom in vsi ascendancy podrazredi z opisi nodov in spremembami v 1.0.")
    body = '<section><div class="grid g3">' + "".join(class_card(c) for c in CLASSES) + "</div></section>"
    for c in CLASSES:
        attrs = " · ".join(ATTR_SL[a] for a in c["attrs"])
        new = " " + badge("new", "Nov v 1.0") if c.get("new") else ""
        body += f'<section id="{c["id"]}" class="prose"><h2><span class="g">{c["name"]}</span>{new}</h2>'
        body += f'<p class="lead" style="font-size:1.05rem">{esc(c["tagline"])}</p><p>{inline(c["desc"])}</p>'
        body += (f'<div class="tbl-wrap"><table><tbody><tr><th>Atributi</th><td>{attrs}</td></tr><tr><th>Weapons</th><td>{esc(c["weapons"])}</td></tr>'
                 f'<tr><th>Start na treeju</th><td>{esc(c["start"])}</td></tr><tr><th>Leveling</th><td>{inline(c["leveling"])}</td></tr></tbody></table></div>')
        for a in c["ascendancies"]:
            bs = [b for b in BUILDS if b["asc"] == a["name"]]
            anew = " " + badge("new", "Nov") if a.get("new") else ""
            body += f'<div class="card" style="margin:16px 0"><h3 style="margin-top:0">{esc(a["name"])}{anew}</h3>'
            body += f'<p class="small" style="color:var(--gold2)">{esc(a["focus"])}</p><p>{inline(a["summary"])}</p>'
            hand = a.get("nodes")
            if hand:
                body += '<details class="act" style="margin:10px 0 0"><summary><b>Nodi (1.0)</b></summary><div class="ab"><ul>' + "".join(
                    f"<li><b>{esc(n[0])}</b>: {inline(n[1])}</li>" for n in hand) + "</ul></div></details>"
            elif a.get("note"):
                body += f'<div class="callout info"><p>{inline(a["note"])}</p></div>'
            else:
                db = [n for n in nodes_db if n["asc"] == a["name"]]
                if db:
                    body += ('<details class="act" style="margin:10px 0 0"><summary><b>Nodi (1.0)</b> <span class="dim small">(uradni tree)</span></summary><div class="ab"><ul>' + "".join(
                        f'<li><b>{esc(n["name"])}</b>: <span class="muted">{asc_lines(n)}</span></li>' for n in db) + "</ul></div></details>")
            pl = asc_patch(flat, a["name"])
            if pl:
                body += f'<div class="patchbox" style="margin-top:10px"><b>1.0 spremembe</b>{patch_list(pl, 20)}</div>'
            if bs:
                body += '<p style="margin:10px 0 0">' + " ".join(f'<a class="btn" href="buildi/{b["slug"]}.html">{esc(b["name"])} →</a>' for b in bs) + "</p>"
            body += "</div>"
        body += "</section>"
    write("razredi.html", layout("razredi.html", "Classi", body, "Classi in ascendancy v Path of Exile 2 1.0.", active="razredi.html", hero=h))


def guide_page(path, title, eyebrow, title_html, lead, text, desc, after="", before=""):
    Ctx.page = path
    toc = []
    content = before + md(text, toc) + after
    body = f'<div class="two-col"><article class="prose">{content}</article><aside>{toc_html(toc)}</aside></div>'
    write(path, layout(path, title, body, desc, active=path, hero=hero(eyebrow, title_html, lead)))


def page_leveling(acts):
    after = '<h2 id="akti">Akti 1–6: zone in questi</h2><p class="muted small">Zone z levelom monstrov, bossi in trajnimi nagradami. Vir: poe2db. Akta 5 in 6 sta nova; podatki zanju so datamine pred izidom in še niso popolni.</p>'
    for act in acts[:6]:
        areas = [a for a in act["areas"] if a["name"] not in ("The Hideaway", "The Ziggurat Refuge")]
        if act["act"] > 4:  # poe2db še nima pravega vrstnega reda
            areas = sorted(areas, key=lambda a: a["level"])
        after += f'<details class="act"{" open" if act["act"] == 1 else ""}><summary><h3>Akt {act["act"]}</h3>{badge("new", "Nov v 1.0") if act["act"] > 4 else ""}<span class="dim small">{len(areas)} območij · lvl {min(a["level"] for a in areas)}–{max(a["level"] for a in areas)}</span></summary><div class="ab">'
        after += '<div class="tbl-wrap"><table><thead><tr><th>Lvl</th><th>Zona</th><th>Bossi in zanimivosti</th><th>Nagrada</th></tr></thead><tbody>'
        seen = set()
        for a in areas:
            if a["name"] in seen:
                continue
            seen.add(a["name"])
            bosses = [x for x in dict.fromkeys(a["bosses"]) if not re.match(r"^(\d|\+|\d+%)", x) and "Broken Boss" not in x][:3]
            rew = " / ".join(r.replace(" | 1 Broken Boss Faces", "").replace(" | ", " / ") for r in a["rewards"] if r)
            after += (f'<tr><td class="num">{a["level"]}</td><td>{esc(a["name"])}</td><td class="small muted">{esc(", ".join(bosses))}</td>'
                      f'<td class="small">{"<span class=reward>✦ " + esc(rew) + "</span>" if rew else ""}</td></tr>')
        after += "</tbody></table></div>"
        qs = [q for q in act.get("quests", []) if q.get("reward")]
        if qs:
            after += '<h4>Questi z nagradami</h4><ul class="small">' + "".join(
                f'<li><b>{esc(q["name"])}</b> <span class="dim">({"neobvezna" if q["type"] == "Optional" else "glavna"})</span>: {esc(q["reward"])}</li>' for q in qs) + "</ul>"
        after += "</div></details>"
    after += md(G.LEVELING_OUTRO, None)
    guide_page("leveling.html", "Leveling", "Kampanja · 6 aktov", 'Leveling <span class="g">vodič</span>',
               "Kako hitro in varno skozi kampanjo: pravila, vse trajne nagrade in začetni skilli za vsak class.",
               G.LEVELING_INTRO, "Leveling vodič za Path of Exile 2 1.0.", after=after)


CUR_SHOW_ALL = {"currency", "omen", "abyss", "catalyst", "emotion", "vaal", "expedition", "splinter", "soulcore", "idol"}


def page_crafting(currency):
    from build_data import CUR_CATS
    after = '<h2 id="seznam">Seznam currency in materialov</h2><p class="muted small">Opisi so iz igre (poe2db). Klikni kategorijo za seznam.</p>'
    for key, title, d in CUR_CATS:
        items = currency.get(key, [])
        if not items:
            continue
        if key == "essence":
            items = [x for x in items if not x["name"].startswith(("Lesser ", "Greater ", "Essence of the Body", "Perfect "))
                     or x["name"].startswith("Perfect ")]
        if key == "runesmith":
            items = [x for x in items if not x["name"].startswith("Thaumaturgic Flux (Level") or x["name"].endswith("(Level 20)")]
        after += f'<details class="act"><summary><h3>{esc(title)}</h3><span class="dim small">{len(items)} · {esc(d)}</span></summary><div class="ab"><div class="item-grid">'
        for x in items:
            lines = "".join(f'<div class="exp">{esc(l)}</div>' for l in x["lines"][:3])
            bonded = "".join(f'<div class="imp">{esc(l)}</div>' for l in x["bonded"][:2])
            after += (f'<div class="item"><div class="ih">{img(x["icon"], x["name"], size=40)}<div><b style="color:var(--gold2)">{esc(x["name"])}</b>'
                      f'<span class="sub">{esc(x["stack"])}</span></div></div><div class="ib">{lines}{bonded}</div></div>')
        after += "</div></div></details>"
    guide_page("crafting.html", "Crafting", "Currency · essence · omeni", 'Crafting <span class="g">vodič</span>',
               "Od prve Orb of Transmutation do Perfect Essence: kako narediti dober item za vsak budget, in kaj je novega v 1.0.",
               G.CRAFTING, "Crafting vodič za Path of Exile 2 1.0.", after=after)


def page_uniques(uniques):
    Ctx.page = "predmeti"
    h = hero("Uniqui · 1.0", 'Unique <span class="g">itemi</span>',
             f"{len(uniques)} uniquov z iskalnikom. Novi in spremenjeni v 1.0 so označeni; za nove brez podatkov dopolnimo po izidu.")
    groups = ["Weapons", "Armour", "Jewellery", "Ostalo"]
    clss = sorted({u["cls"] for u in uniques.values()}, key=lambda c: (groups.index(next((g for g in groups if any(x["cls"] == c and x["group"] == g for x in uniques.values())), "Ostalo")), c))
    body = '<div class="toolbar"><input type="search" placeholder="Išči ime, bazo ali mod …" data-search aria-label="Išči unique">'
    body += '<div class="chips" data-chips="group">' + "".join(f'<button class="chip" data-v="{g}">{g}</button>' for g in groups) + "</div>"
    body += '<select data-select="cls" aria-label="Vrsta itema"><option value="">Vse vrste</option>' + "".join(
        f'<option value="{esc(c)}">{esc(next(u["cls_sl"] for u in uniques.values() if u["cls"] == c))}</option>' for c in clss) + "</select>"
    body += '<div class="chips" data-chips="status"><button class="chip" data-v="new">Novi 1.0</button><button class="chip" data-v="changed">Spremenjeni</button></div>'
    body += '<span class="count" data-count></span></div><div class="item-grid" data-filter-list>'
    order = sorted(uniques.values(), key=lambda u: (0 if u["status"] == "new" else (1 if u["status"] == "changed" else 2), u["name"]))
    for u in order:
        text = " ".join([u["name"], u["base"], u["cls_sl"]] + u["implicits"] + u["explicits"]).lower()
        props = "".join(f'<div class="prop">{esc(p)}</div>' for p in u["props"][:3])
        req = f'<div class="req">{esc(u["req"])}</div>' if u["req"] else ""
        imp = "".join(f'<div class="imp">{esc(l)}</div>' for l in u["implicits"])
        exp = "".join(f'<div class="exp">{esc(l)}</div>' for l in u["explicits"])
        sep = "<hr>" if imp and exp else ""
        pend = '<div class="dim">Nov unique v 1.0. Modi bodo znani po izidu.</div>' if u.get("pending") else ""
        desc = f'<div class="dim small" style="font-style:italic;margin-top:6px">{esc(u["desc"])}</div>' if u["desc"] else ""
        patch = f'<div class="patch"><b>1.0:</b>{patch_list(u["patch"], 6)}</div>' if u["patch"] else ""
        body += (f'<div class="item" data-f data-group="{esc(u["group"])}" data-cls="{esc(u["cls"])}" data-status="{u["status"] or ""}" data-text="{esc(text)}">'
                 f'<div class="ih">{img(u["icon"], u["name"], size=48)}<div><b>{esc(u["name"])}</b><span class="sub">{esc(u["base"] or u["cls_sl"])}</span> {status_badge(u["status"])}</div></div>'
                 f'<div class="ib">{props}{req}{"<hr>" if (props or req) and (imp or exp) else ""}{imp}{sep}{exp}{pend}{desc}{patch}</div></div>')
    body += "</div>"
    write("predmeti.html", layout("predmeti.html", "Uniqui", body, "Unique itemi v Path of Exile 2 1.0.", active="predmeti.html", hero=h, scripts=["filter.js"]))


def page_gems(gems, patch):
    Ctx.page = "gemi"
    h = hero("Gemi · 1.0", 'Skill, support in <span class="g">spirit gemi</span>',
             f"{len(gems)} gemov z opisi. V 1.0 je 58 novih skillov, 70 novih supportov, 49 odstranjenih in 29 preimenovanih.")
    body = '<details class="act"><summary><h3>Odstranjeni in preimenovani supporti</h3><span class="dim small">49 odstranjenih · 29 preimenovanih</span></summary><div class="ab">'
    body += '<div class="grid g2"><div><h4>Preimenovani</h4><div class="tbl-wrap"><table><thead><tr><th>Prej</th><th>Zdaj</th></tr></thead><tbody>'
    body += "".join(f"<tr><td class='muted'>{esc(a)}</td><td>{R.gem_tag(b) if b in gems else esc(b)}</td></tr>" for a, b in sorted(patch["renamed"].items()))
    body += "</tbody></table></div></div><div><h4>Odstranjeni</h4><p class='small muted'>Ti supporti se ob prijavi izbrišejo.</p><p>"
    body += " ".join(f'<span class="badge removed">{esc(x)}</span>' for x in sorted(patch["removed_supports"]))
    body += "</p></div></div></div></details>"
    body += '<div class="toolbar"><input type="search" placeholder="Išči gem, oznako ali opis …" data-search aria-label="Išči gem">'
    body += '<div class="chips" data-chips="type"><button class="chip" data-v="skill">Skill</button><button class="chip" data-v="support">Support</button><button class="chip" data-v="spirit">Spirit</button></div>'
    body += '<div class="chips" data-chips="color"><button class="chip" data-v="str">Str</button><button class="chip" data-v="dex">Dex</button><button class="chip" data-v="int">Int</button></div>'
    body += '<div class="chips" data-chips="status"><button class="chip" data-v="new">Novi</button><button class="chip" data-v="changed">Spremenjeni</button><button class="chip" data-v="removed">Odstranjeni</button><button class="chip" data-v="renamed">Preimenovani</button></div>'
    body += '<span class="count" data-count></span></div><div class="card gem-list" style="padding:0" data-filter-list>'
    order = sorted(gems.values(), key=lambda g: ({"new": 0, "changed": 1, None: 2, "renamed": 3, "removed": 4}[g["status"]], g["type"] != "skill", g["name"]))
    for g in order:
        col = {"str": "var(--str)", "dex": "var(--dex)", "int": "var(--int)"}.get(g["color"], "var(--text)")
        meta = " · ".join(x for x in [g["type"].capitalize(), f"tier {g['tier']}" if g["tier"] else "", ", ".join(g["tags"][:5]), g.get("cls") or ""] if x)
        ren = ""
        if g["renamed_to"]:
            ren = f'<div class="small" style="color:var(--ember)">V 1.0 preimenovan v <b>{esc(g["renamed_to"])}</b></div>'
        elif g["renamed_from"]:
            ren = f'<div class="small dim">Prej: {esc(g["renamed_from"])}</div>'
        stats = "".join(f"<div>{esc(s)}</div>" for s in g["stats"][:5])
        desc = esc(g["desc"]) if g["desc"] else '<span class="dim">Opis bo znan po izidu.</span>'
        patch_ = f'<details style="margin-top:6px"><summary class="small" style="cursor:pointer;color:var(--ember)">1.0 spremembe ({len(g["patch"])})</summary><div class="patchbox" style="margin-top:6px">{patch_list(g["patch"], 6)}</div></details>' if g["patch"] else ""
        text = " ".join([g["name"], g["desc"], " ".join(g["tags"]), g.get("renamed_to") or "", g.get("renamed_from") or ""]).lower()
        body += (f'<div class="gem-row" data-f data-type="{g["type"]}" data-color="{g["color"]}" data-status="{g["status"] or ""}" data-text="{esc(text)}">'
                 f'{img(g["icon"], g["name"], size=40) or "<span></span>"}<div><div class="gn" style="color:{col}">{esc(g["name"])} {status_badge(g["status"])}</div>'
                 f'<div class="gt">{esc(meta)}</div>{ren}<div class="gd">{desc}</div><div class="gs">{stats}</div>{patch_}</div></div>')
    body += "</div>"
    write("gemi.html", layout("gemi.html", "Gemi", body, "Skill, support in spirit gemi v Path of Exile 2 1.0.", active="gemi.html", hero=h, scripts=["filter.js"]))


def page_patch(patch):
    Ctx.page = "patch"
    total = sum(len(s["items"]) + sum(len(x["items"]) for x in s["subs"]) for s in patch["sections"])
    h = hero("Uradne patch notes · 1.0.0", 'Patch <span class="g">1.0</span>',
             f'Celotne uradne patch notes ({total} vrstic) z iskalnikom. Vir: <a href="https://pathofexile2.com/community/post/683" target="_blank" rel="noopener">pathofexile2.com</a>.')
    body = '<section class="prose">' + md(G.PATCH_SUMMARY) + "</section>"
    body += ('<div class="toolbar"><input type="search" placeholder="Išči v patch notes (npr. Boneshatter, Exposure, Titan) …" data-patch-search aria-label="Išči v patch notes">'
             '<button class="btn" type="button" data-expand>Razširi vse</button><span class="count" data-count></span></div><div data-patch>')

    def items_html(items):
        h_ = "<ul>"
        for it in items:
            h_ += f"<li>{esc(it['t'])}"
            if it.get("s"):
                h_ += "<ul>" + "".join(f"<li>{esc(x['t'] if isinstance(x, dict) else x)}</li>" for x in it["s"]) + "</ul>"
            h_ += "</li>"
        return h_ + "</ul>"

    for s in patch["sections"]:
        n = len(s["items"]) + sum(len(x["items"]) for x in s["subs"])
        if not n:
            continue
        body += f'<details class="pn-sec" id="{slug(s["title"])}"><summary>{esc(s["title"])}<span class="count">{n}</span></summary><div class="pb">'
        if s["items"]:
            body += items_html(s["items"])
        for sub in s["subs"]:
            body += f"<h4>{esc(sub['title'])}</h4>" + items_html(sub["items"])
        body += "</div></details>"
    body += "</div>"
    write("patch.html", layout("patch.html", "Patch 1.0", body, "Uradne Path of Exile 2 1.0.0 patch notes z iskalnikom.", active="patch.html", hero=h, scripts=["filter.js"]))


def page_viri():
    Ctx.page = "viri"
    h = hero("Viri · buildi in meta", 'Kje najti <span class="g">še več buildov</span>', esc(V.INTRO))
    toc = [(2, s["id"], s["title"]) for s in V.SECTIONS] + [(2, "postopek", "Kako najdeš build po izidu")]
    m = ""
    for s in V.SECTIONS:
        m += f'<h2 id="{s["id"]}">{esc(s["title"])}</h2><p class="muted">{esc(s["lead"])}</p><div class="grid g2">'
        for it in s["items"]:
            links = "".join(f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)} ↗</a>' for t, u in it["links"])
            m += (f'<div class="card src-card"><div class="src-h"><span class="socket">{R.icon(CDN + it["icon"] + ".webp", "", 40)}</span>'
                  f'<div><h3><a href="{esc(it["url"])}" target="_blank" rel="noopener">{esc(it["name"])} ↗</a></h3>'
                  f'<span class="badge gold">{esc(it["tag"])}</span></div></div>'
                  f'<p>{inline(it["desc"])}</p><p class="small when"><b>Kdaj:</b> {inline(it["when"])}</p>'
                  + (f'<div class="src-links">{links}</div>' if links else "") + "</div>")
        m += "</div>"
    m += ('<h2 id="postopek">Kako najdeš build po izidu</h2><p class="muted">Postopek, ki ga uporabljajo izkušeni igralci, '
          'ko se liga začne in vodičev še ni dovolj.</p><ol class="steps">'
          + "".join(f"<li><p>{inline(x)}</p></li>" for x in V.STEPS) + "</ol>")
    m += ('<div class="callout tip"><b class="t">Naši buildi</b><p>Vseh ' + str(len(BUILDS)) + ' naših buildov s passive treejem po levelih je na strani '
          '<a href="buildi.html">Buildi</a>. Po izidu jih preverimo s podatki s poe.ninja.</p></div>')
    body = f'<div class="two-col"><article class="prose">{m}</article><aside>{toc_html(toc)}</aside></div>'
    write("viri.html", layout("viri.html", "Viri buildov", body, "Kje najti build vodiče za Path of Exile 2 1.0: Mobalytics, Maxroll, poe.ninja, Path of Building.",
                              active="viri.html", hero=h))


def page_404():
    body = '<section class="prose" style="text-align:center;padding:60px 0"><h1>Ta stran ne obstaja</h1><p><a class="btn" href="index.html">Na začetno stran</a></p></section>'
    write("404.html", layout("404.html", "Ni najdeno", body, "", active=None))


def main():
    gems, uniques, currency, flat, patch, nodes_db, acts = load_all()
    Ctx.page = "index"
    page_index(gems, uniques, patch)
    page_builds()
    asc_map = asc_skill_map(nodes_db)
    plans = load(SITE / "tree_plans.json") if (SITE / "tree_plans.json").exists() else {}
    tj = load(DOCS / "assets" / "tree.json") if (DOCS / "assets" / "tree.json").exists() else {"n": [], "v": "?"}
    tnodes = {n[0]: n for n in tj["n"]}
    for b in BUILDS:
        page_build(b, flat, nodes_db, asc_map, plans, tnodes, tj.get("v", "?"))
    page_classes(flat, nodes_db)
    page_leveling(acts)
    page_crafting(currency)
    guide_page("osnove.html", "Osnove", "Mehanike · 1.0", 'Osnove <span class="g">igre</span>',
               "Classi, gemi, defence, ailmenti in vse mehanike, ki jih je 1.0 spremenil.", G.OSNOVE,
               "Osnove Path of Exile 2 1.0.")
    guide_page("endgame.html", "Endgame", "Atlas · Waystoni · bossi", 'Endgame <span class="g">vodič</span>',
               "Od prvega Waystona do pinnacle bossov, z novim Core Atlas Tree iz 1.0.", G.ENDGAME, "Endgame vodič za Path of Exile 2 1.0.")
    guide_page("liga.html", "Liga", "Challenge liga · 1.0", 'Conquerors of <span class="g">Wraeclast</span>',
               "Vojska, gradovi, tri frakcije, poveljniki in globalna vojna: vse o prvi ligi polnega izida.", G.LIGA,
               "Conquerors of Wraeclast liga v Path of Exile 2 1.0.")
    page_uniques(uniques)
    page_gems(gems, patch)
    page_patch(patch)
    page_viri()
    page_deadeye.build(write, BUILDS, gem_icon)
    page_404()
    (DOCS / ".nojekyll").write_text("")
    w = sorted(set(Ctx.warnings))
    print(f"strani: {len(list(DOCS.rglob('*.html')))}, opozorila: {len(w)}")
    for x in w:
        print("  ", x)


if __name__ == "__main__":
    main()
