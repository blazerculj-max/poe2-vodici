"""Zgradi vse strani v docs/.

Zaženi: python3 build_data.py && python3 build_site.py
"""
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

SITE = DATA / "site"
LAUNCH_ISO = "2026-12-11T19:00:00Z"  # 20:00 CET

TAG_SL = {
    "starter": "League starter", "budget": "Poceni", "hc": "Hardcore", "ssf": "SSF", "melee": "Melee",
    "ranged": "Ranged", "caster": "Caster", "minion": "Minioni", "endgame": "Endgame", "new10": "Nov v 1.0",
}
RATING_SL = [("clear", "Čiščenje"), ("boss", "Šefi"), ("def", "Obramba"), ("budget", "Poceni"), ("easy", "Enostavnost")]
ATTR_SL = {"str": "Strength", "dex": "Dexterity", "int": "Intelligence"}
STATUS_BADGE = {"new": ("new", "Novo 1.0"), "changed": ("changed", "Spremenjeno"), "removed": ("removed", "Odstranjeno"),
                "renamed": ("removed", "Preimenovano")}
SKIP_SECTIONS = {"Bug Fixes", "Microtransaction Changes", "User Interface Changes", "New Platforms and Languages", "Uvod"}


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
    nodes = load(DATA / "poe2db" / "ascendancy_nodes.json")
    acts = load(DATA / "poe2db" / "acts.json")
    Ctx.gems = gems
    Ctx.uniques = uniques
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
    """Opis ascendancy vozlišča: ročno (classes.py) ali iz poe2db (0.5)."""
    c, a = asc_info(asc_name)
    for n in (a or {}).get("nodes", []) or []:
        if n[0] == node:
            return inline(n[1]), "sl"
    for n in nodes_db:
        if n["asc"] == asc_name and n["name"] == node:
            return esc(" · ".join(n["lines"][:4])), "en"
    return "", ""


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
    data = (f'data-f data-cls="{esc(b["cls"])}" data-tags="{esc(" ".join(b["tags"]))}" data-tier="{b["tier"]}" '
            f'data-text="{esc((b["name"] + " " + b["asc"] + " " + b["cls"] + " " + b["dmg"]).lower())}"')
    return (f'<a class="card build-card" href="{base}buildi/{b["slug"]}.html" {data}>'
            f'<span class="tier {b["tier"]}">{b["tier"]}</span><div><h3>{esc(b["name"])}</h3>'
            f'<div class="small muted">{esc(b["cls"])} · <b style="color:var(--gold2)">{esc(b["asc"])}</b> · {esc(b["dmg"])}</div>'
            f'<div class="meta">{attrs}{tags}</div><p>{esc(b["summary"])}</p></div></a>')


def n_supports(n):
    if n == 0:
        return ""
    return f"{n} " + {1: "support", 2: "supporta", 3: "supporti", 4: "supporti"}.get(n, "supportov")


def skill_setup(s):
    main = R.gem_tag(s["main"])
    sups = "".join(R.gem_tag(x) for x in s["supports"]) or '<span class="dim small">brez supportov (Spirit / ascendancy skill)</span>'
    return (f'<div class="skill-setup"><div class="sh"><span class="main">{main}</span>'
            f'<span class="dim small">{n_supports(len(s["supports"]))}</span></div>'
            f'<div class="sb">{sups}</div><div class="note">{inline(s["note"])}</div></div>')


# ------------------------------------------------------------------ STRANI
def page_index(gems, uniques, patch):
    starters = [b for b in BUILDS if "starter" in b["tags"] and b["tier"] == "S"]
    extra = (f'<div class="countdown" data-countdown="{LAUNCH_ISO}" aria-label="Odštevanje do izida 1.0"></div>'
             f'<p class="small dim">Izid: <b>četrtek, 11. 12. 2026, ob 20:00</b> (CET) · liga Conquerors of Wraeclast</p>')
    h = hero("Path of Exile 2 · 1.0 · Conquerors of Wraeclast",
             'Vodiči za <span class="g">PoE2 1.0</span>',
             "Buildi, leveling, crafting, unikati, gemi in vse spremembe polnega izida, zbrano na enem mestu v slovenščini. "
             "Imena iz igre ostanejo v angleščini.", big=True, extra=extra)
    navs = [
        ("buildi.html", "⚔", "Buildi", f"{len(BUILDS)} build vodičev za 26 ascendancyjev (Master at Arms po izidu), z oceno in levelingom."),
        ("razredi.html", "♜", "Razredi", "10 razredov in 27 ascendancyjev, vključno z novima Duelist in Shadow."),
        ("leveling.html", "➶", "Leveling", "Kampanja v 6 aktih: pravila, trajne nagrade, skilli po razredih."),
        ("crafting.html", "⚒", "Crafting", "Valute, esence, omeni, desecration, rune in novi ligaški material."),
        ("predmeti.html", "◆", "Unikati", f"{len(uniques)} unikatov z iskalnikom; novi in spremenjeni v 1.0."),
        ("gemi.html", "✧", "Gemi", f"{len(gems)} skill, support in spirit gemov; odstranjeni in preimenovani."),
        ("endgame.html", "⌘", "Endgame", "Atlas, Waystoni, nov Atlas Tree (75 točk), pinnacle šefi."),
        ("liga.html", "⚑", "Liga", "Conquerors of Wraeclast: vojska, gradovi, frakcije in poveljniki."),
        ("osnove.html", "☰", "Osnove", "Mehanike igre in vse, kar je 1.0 spremenil (crit, ailmenti, flaski)."),
        ("patch.html", "✎", "Patch 1.0", f"Celotne patch notes ({sum(len(s['items']) + sum(len(x['items']) for x in s['subs']) for s in patch['sections'])} vrstic) z iskalnikom."),
    ]
    body = f'<div class="callout info">{md(G.STATUS)}</div>' if getattr(G, "STATUS", "") else ""
    body += '<section><div class="grid g3">'
    for href, ico, t, d in navs:
        body += f'<a class="card navcard" href="{href}"><div class="card-ico">{ico}</div><h3>{t}</h3><p>{d}</p></a>'
    body += "</div></section>"
    body += ('<section><div class="sec-head"><h2>Najboljši <span class="g">league starterji</span></h2>'
             '<p>Naša izbira za začetek lige: poceni, varni in dovolj močni za prve mape. Ocene so pred izidom; po izidu jih preverimo.</p></div>'
             '<div class="grid g2">' + "".join(build_card(b) for b in starters) + '</div>'
             '<p><a class="btn" href="buildi.html">Vsi buildi →</a></p></section>')
    body += '<section class="prose">' + md(G.PATCH_SUMMARY) + '<p><a class="btn" href="patch.html">Celotne patch notes →</a></p></section>'
    body += '<section><div class="sec-head"><h2>Razredi</h2></div><div class="grid g3">'
    for c in CLASSES:
        body += class_card(c)
    body += "</div></section>"
    write("index.html", layout("index.html", "PoE2 vodiči", body, "Slovenski vodiči za Path of Exile 2 1.0: buildi, leveling, crafting, unikati, gemi in patch notes.",
                               active="index.html", hero=h))


def class_card(c, base=""):
    attrs = "".join(badge(a, ATTR_SL[a]) for a in c["attrs"])
    new = badge("new", "Nov v 1.0") if c.get("new") else ""
    ascs = "".join(badge("new" if a.get("new") else "gold", a["name"]) for a in c["ascendancies"])
    return (f'<a class="card class-card" href="{base}razredi.html#{c["id"]}"><div class="top"><span class="ico">{c["letter"]}</span>'
            f'<div><h3>{c["name"]}</h3><div class="attrs">{attrs}{new}</div></div></div>'
            f'<p class="small muted" style="margin:0">{esc(c["tagline"])}</p><div class="asc-list">{ascs}</div></a>')


def page_builds():
    h = hero("Buildi · pred izidom 1.0", 'Build <span class="g">vodiči</span>',
             f"{len(BUILDS)} buildov za vse razrede. Vsak ima skille s supporti, vrstni red ascendancyja, opremo, leveling in vse 1.0 spremembe, ki ga zadevajo.")
    tiers = {"S": "Najmočnejši in najbolj zanesljivi", "A": "Zelo dobri, malo več investicije ali znanja", "B": "Dobri, nišni ali negotovi pred izidom"}
    body = ('<div class="callout warn"><b class="t">Ocene so pred izidom</b><p>Buildi so naša analiza iz uradnih 1.0 patch notes in moči arhetipov v 0.5. '
            'Po izidu 11. 12. jih preverimo z dejanskimi podatki (poe.ninja) in posodobimo. Novi razredi (Duelist, Shadow) so najmanj preverjeni.</p></div>')
    body += '<div class="toolbar"><input type="search" placeholder="Išči build, skill, ascendancy …" data-search aria-label="Išči build">'
    body += '<div class="chips" data-chips="cls">' + "".join(f'<button class="chip" data-v="{c["name"]}">{c["name"]}</button>' for c in CLASSES) + "</div>"
    body += '<div class="chips" data-chips="tags">' + "".join(f'<button class="chip" data-v="{k}">{v}</button>' for k, v in TAG_SL.items()) + "</div>"
    body += '<span class="count" data-count></span></div>'
    body += '<div data-filter-list>'
    for t, d in tiers.items():
        bs = [b for b in BUILDS if b["tier"] == t]
        body += f'<section data-group><div class="sec-head"><h2><span class="tier {t}" style="display:inline-grid;vertical-align:middle;margin-right:8px">{t}</span>Tier {t}</h2><p>{d}</p></div><div class="grid g2">'
        body += "".join(build_card(b) for b in bs) + "</div></section>"
    body += "</div>"
    # tabela
    body += '<section><h2>Pregled vseh buildov</h2><div class="tbl-wrap"><table><thead><tr><th>Tier</th><th>Build</th><th>Razred</th>' + "".join(f"<th>{l}</th>" for _, l in RATING_SL) + "</tr></thead><tbody>"
    for b in sorted(BUILDS, key=lambda x: (x["tier"], x["cls"])):
        body += (f'<tr><td><span class="tier {b["tier"]}">{b["tier"]}</span></td><td><a href="buildi/{b["slug"]}.html">{esc(b["name"])}</a></td>'
                 f'<td>{esc(b["asc"])}</td>' + "".join(f'<td class="num">{b["ratings"][k]}</td>' for k, _ in RATING_SL) + "</tr>")
    body += "</tbody></table></div></section>"
    write("buildi.html", layout("buildi.html", "Buildi", body, "Build vodiči za Path of Exile 2 1.0.", active="buildi.html", hero=h, scripts=["filter.js"]))


def page_build(b, flat, nodes_db):
    Ctx.page = f"buildi/{b['slug']}"
    base = "../"
    c, a = asc_info(b["asc"])
    toc = [(2, "zakaj", "Zakaj v 1.0"), (2, "skilli", "Skilli in supporti"), (2, "ascendancy", "Ascendancy"),
           (2, "drevo", "Pasivno drevo"), (2, "oprema", "Oprema"), (2, "leveling", "Leveling"), (2, "obramba", "Obramba"),
           (2, "plusi", "Prednosti in slabosti"), (2, "patch", "1.0 spremembe")]
    tags = "".join(badge("gold" if t == "starter" else ("new" if t == "new10" else ""), TAG_SL.get(t, t)) for t in b["tags"])
    extra = f'<div class="meta flex" style="gap:8px;flex-wrap:wrap;margin-top:14px"><span class="tier {b["tier"]}">{b["tier"]}</span>{tags}{badge("blue", b["dmg"])}</div>'
    h = hero(f'Build · <a href="{base}razredi.html#{c["id"]}">{b["cls"]}</a> · {b["asc"]}', esc(b["name"]), esc(b["summary"]), extra=extra)
    m = ""
    m += f'<h2 id="zakaj">Zakaj v 1.0</h2><div class="callout ok">{md(b["why10"])}</div>'
    m += '<h2 id="skilli">Skilli in supporti</h2><p class="muted small">Premakni miško (ali tapni) na gem za opis. Supporti so razporejeni po pomembnosti; zadnje lahko pri levelingu izpustiš.</p>'
    m += "".join(skill_setup(s) for s in b["skills"])
    m += f'<h2 id="ascendancy">Ascendancy: {esc(b["asc"])}</h2>'
    m += f'<p class="muted">{inline(a["summary"])}</p>' if a else ""
    m += '<ol class="steps">'
    lang_en = False
    for i, n in enumerate(b["asc_order"], 1):
        d, lang = node_desc(b["asc"], n, nodes_db)
        lang_en = lang_en or lang == "en"
        label = ["1. Trial (lvl ~25)", "2. Trial (kampanja)", "3. Trial (endgame)", "4. Trial (endgame)"][i - 1] if i <= 4 else ""
        m += f'<li><p><b>{esc(n)}</b> <span class="dim small">· {label}</span></p>' + (f'<p class="small muted">{d}</p>' if d else "") + "</li>"
    m += "</ol>"
    if lang_en:
        m += '<p class="small dim">Opisi vozlišč v angleščini so iz poe2db (0.5); 1.0 spremembe so spodaj v razdelku 1.0 spremembe.</p>'
    m += f'<h2 id="drevo">Pasivno drevo</h2>{md(b["tree"])}'
    m += '<div class="callout info"><p>Uradni JSON drevesa za 1.0 bo objavljen tik pred izidom. Takrat dodamo točne poti in povezave do planerja.</p></div>'
    m += f'<h2 id="oprema">Oprema</h2>{md(b["gear"])}'
    m += '<h2 id="leveling">Leveling</h2>'
    for ph in b["leveling"]:
        m += f'<div class="phase"><div class="ph"><span class="lv">{esc(ph["lv"])}</span><b>{esc(ph["title"])}</b></div>{md(ph["text"])}</div>'
    m += f'<h2 id="obramba">Obramba</h2>{md(b["defense"])}'
    m += ('<h2 id="plusi">Prednosti in slabosti</h2><div class="pros-cons">'
          f'<div class="card pro"><b>Prednosti</b><ul>{"".join(f"<li>{inline(x)}</li>" for x in b["pros"])}</ul></div>'
          f'<div class="card con"><b>Slabosti</b><ul>{"".join(f"<li>{inline(x)}</li>" for x in b["cons"])}</ul></div></div>')
    pl = search_patch(flat, b["patch"], limit=10)
    m += ('<h2 id="patch">1.0 spremembe, ki zadevajo ta build</h2>'
          '<p class="small muted">Samodejno izbrane vrstice iz uradnih patch notes (v angleščini).</p>'
          f'<div class="patchbox">{patch_list(pl, 10) or "<p>Ni najdenih vrstic.</p>"}</div>')
    side = toc_html(toc) + f'<div class="card" style="margin-top:14px"><b>Ocena</b>{rating_bars(b["ratings"])}</div>'
    others = [x for x in BUILDS if x["cls"] == b["cls"] and x["slug"] != b["slug"]]
    if others:
        side += '<div class="card" style="margin-top:14px"><b>Drugi buildi za ' + esc(b["cls"]) + "</b>" + "".join(
            f'<p class="small" style="margin:6px 0 0"><a href="{o["slug"]}.html">{esc(o["name"])}</a></p>' for o in others) + "</div>"
    body = f'<div class="two-col"><article class="prose">{m}</article><aside>{side}</aside></div>'
    write(f"buildi/{b['slug']}.html", layout(f"buildi/{b['slug']}.html", b["name"], body, b["summary"], active="buildi.html", hero=h))


def page_classes(flat, nodes_db):
    Ctx.page = "razredi"
    h = hero("10 razredov · 27 ascendancyjev", 'Razredi in <span class="g">ascendancy</span>',
             "Vsak razred z začetnim levelingom in vsi ascendancy podrazredi z opisi vozlišč in spremembami v 1.0.")
    body = '<section><div class="grid g3">' + "".join(class_card(c) for c in CLASSES) + "</div></section>"
    for c in CLASSES:
        attrs = " · ".join(ATTR_SL[a] for a in c["attrs"])
        new = " " + badge("new", "Nov v 1.0") if c.get("new") else ""
        body += f'<section id="{c["id"]}" class="prose"><h2><span class="g">{c["name"]}</span>{new}</h2>'
        body += f'<p class="lead" style="font-size:1.05rem">{esc(c["tagline"])}</p><p>{inline(c["desc"])}</p>'
        body += (f'<div class="tbl-wrap"><table><tbody><tr><th>Atributi</th><td>{attrs}</td></tr><tr><th>Orožja</th><td>{esc(c["weapons"])}</td></tr>'
                 f'<tr><th>Začetek na drevesu</th><td>{esc(c["start"])}</td></tr><tr><th>Leveling</th><td>{inline(c["leveling"])}</td></tr></tbody></table></div>')
        for a in c["ascendancies"]:
            bs = [b for b in BUILDS if b["asc"] == a["name"]]
            anew = " " + badge("new", "Nov") if a.get("new") else ""
            body += f'<div class="card" style="margin:16px 0"><h3 style="margin-top:0">{esc(a["name"])}{anew}</h3>'
            body += f'<p class="small" style="color:var(--gold2)">{esc(a["focus"])}</p><p>{inline(a["summary"])}</p>'
            hand = a.get("nodes")
            if hand:
                body += '<details class="act" style="margin:10px 0 0"><summary><b>Vozlišča (1.0)</b></summary><div class="ab"><ul>' + "".join(
                    f"<li><b>{esc(n[0])}</b>: {inline(n[1])}</li>" for n in hand) + "</ul></div></details>"
            elif a.get("note"):
                body += f'<div class="callout info"><p>{inline(a["note"])}</p></div>'
            else:
                db = [n for n in nodes_db if n["asc"] == a["name"]]
                if db:
                    body += ('<details class="act" style="margin:10px 0 0"><summary><b>Vozlišča</b> <span class="dim small">(poe2db, 0.5; 1.0 spremembe spodaj)</span></summary><div class="ab"><ul>' + "".join(
                        f'<li><b>{esc(n["name"])}</b>: <span class="muted">{esc(" · ".join(n["lines"][:4]))}</span></li>' for n in db) + "</ul></div></details>")
            pl = asc_patch(flat, a["name"])
            if pl:
                body += f'<div class="patchbox" style="margin-top:10px"><b>1.0 spremembe</b>{patch_list(pl, 20)}</div>'
            if bs:
                body += '<p style="margin:10px 0 0">' + " ".join(f'<a class="btn" href="buildi/{b["slug"]}.html">{esc(b["name"])} →</a>' for b in bs) + "</p>"
            body += "</div>"
        body += "</section>"
    write("razredi.html", layout("razredi.html", "Razredi", body, "Razredi in ascendancy v Path of Exile 2 1.0.", active="razredi.html", hero=h))


def guide_page(path, title, eyebrow, title_html, lead, text, desc, after="", before=""):
    Ctx.page = path
    toc = []
    content = before + md(text, toc) + after
    body = f'<div class="two-col"><article class="prose">{content}</article><aside>{toc_html(toc)}</aside></div>'
    write(path, layout(path, title, body, desc, active=path, hero=hero(eyebrow, title_html, lead)))


def page_leveling(acts):
    after = '<h2 id="akti">Akti 1–4: območja in naloge</h2><p class="muted small">Območja z nivojem pošasti, šefi in trajnimi nagradami. Podatki iz poe2db (0.5); 1.0 lahko spremeni nivoje.</p>'
    for act in acts[:4]:
        areas = act["areas"]
        after += f'<details class="act"{" open" if act["act"] == 1 else ""}><summary><h3>Akt {act["act"]}</h3><span class="dim small">{len(areas)} območij · lvl {min(a["level"] for a in areas)}–{max(a["level"] for a in areas)}</span></summary><div class="ab">'
        after += '<div class="tbl-wrap"><table><thead><tr><th>Lvl</th><th>Območje</th><th>Šefi in zanimivosti</th><th>Nagrada</th></tr></thead><tbody>'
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
            after += '<h4>Naloge z nagradami</h4><ul class="small">' + "".join(
                f'<li><b>{esc(q["name"])}</b> <span class="dim">({"neobvezna" if q["type"] == "Optional" else "glavna"})</span>: {esc(q["reward"])}</li>' for q in qs) + "</ul>"
        after += "</div></details>"
    after += ('<details class="act"><summary><h3>Akt 5</h3>' + badge("new", "Nov v 1.0") + '</summary><div class="ab"><p>Vrnitev v Oriath. Znane naloge iz podatkov: '
              '<b>The Siege of Oriath</b>, <b>Infiltrating Oriath</b>, <b>Pinned Down</b>, <b>Pleasure and Pain</b> ter neobvezni <b>Plumbing the Depths</b> in <b>Trarthan Gladiator</b>. '
              'Območja in nagrade dodamo po izidu.</p></div></details>'
              '<details class="act"><summary><h3>Akt 6</h3>' + badge("new", "Nov v 1.0") + '</summary><div class="ab"><p>Zadnji akt zgodbe: konec Twilight Order in Zveri (the Beast). '
              'Podatki bodo na voljo po izidu 11. 12.</p></div></details>')
    after += md(G.LEVELING_OUTRO, None)
    guide_page("leveling.html", "Leveling", "Kampanja · 6 aktov", 'Leveling <span class="g">vodič</span>',
               "Kako hitro in varno skozi kampanjo: pravila, vse trajne nagrade in začetni skilli za vsak razred.",
               G.LEVELING_INTRO, "Leveling vodič za Path of Exile 2 1.0.", after=after)


CUR_SHOW_ALL = {"currency", "omen", "abyss", "catalyst", "emotion", "vaal", "expedition", "splinter", "soulcore", "idol"}


def page_crafting(currency):
    from build_data import CUR_CATS
    after = '<h2 id="seznam">Seznam valut in materialov</h2><p class="muted small">Opisi so iz igre (poe2db, 0.5). Klikni kategorijo za seznam.</p>'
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
    guide_page("crafting.html", "Crafting", "Valute · esence · omeni", 'Crafting <span class="g">vodič</span>',
               "Od prve Orb of Transmutation do Perfect Essence: kako narediti dober predmet za vsak budget, in kaj je novega v 1.0.",
               G.CRAFTING, "Crafting vodič za Path of Exile 2 1.0.", after=after)


def page_uniques(uniques):
    Ctx.page = "predmeti"
    h = hero("Unikati · 1.0", 'Unikatni <span class="g">predmeti</span>',
             f"{len(uniques)} unikatov z iskalnikom. Novi in spremenjeni v 1.0 so označeni; za nove brez podatkov dopolnimo po izidu.")
    groups = ["Orožja", "Oklep", "Nakit", "Ostalo"]
    clss = sorted({u["cls"] for u in uniques.values()}, key=lambda c: (groups.index(next((g for g in groups if any(x["cls"] == c and x["group"] == g for x in uniques.values())), "Ostalo")), c))
    body = '<div class="toolbar"><input type="search" placeholder="Išči ime, bazo ali mod …" data-search aria-label="Išči unikat">'
    body += '<div class="chips" data-chips="group">' + "".join(f'<button class="chip" data-v="{g}">{g}</button>' for g in groups) + "</div>"
    body += '<select data-select="cls" aria-label="Vrsta predmeta"><option value="">Vse vrste</option>' + "".join(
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
        pend = '<div class="dim">Nov unikat v 1.0. Modi bodo znani po izidu.</div>' if u.get("pending") else ""
        desc = f'<div class="dim small" style="font-style:italic;margin-top:6px">{esc(u["desc"])}</div>' if u["desc"] else ""
        patch = f'<div class="patch"><b>1.0:</b>{patch_list(u["patch"], 6)}</div>' if u["patch"] else ""
        body += (f'<div class="item" data-f data-group="{esc(u["group"])}" data-cls="{esc(u["cls"])}" data-status="{u["status"] or ""}" data-text="{esc(text)}">'
                 f'<div class="ih">{img(u["icon"], u["name"], size=48)}<div><b>{esc(u["name"])}</b><span class="sub">{esc(u["base"] or u["cls_sl"])}</span> {status_badge(u["status"])}</div></div>'
                 f'<div class="ib">{props}{req}{"<hr>" if (props or req) and (imp or exp) else ""}{imp}{sep}{exp}{pend}{desc}{patch}</div></div>')
    body += "</div>"
    write("predmeti.html", layout("predmeti.html", "Unikati", body, "Unikatni predmeti v Path of Exile 2 1.0.", active="predmeti.html", hero=h, scripts=["filter.js"]))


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


def page_404():
    body = '<section class="prose" style="text-align:center;padding:60px 0"><h1>Ta stran ne obstaja</h1><p><a class="btn" href="index.html">Na začetno stran</a></p></section>'
    write("404.html", layout("404.html", "Ni najdeno", body, "", active=None))


def main():
    gems, uniques, currency, flat, patch, nodes_db, acts = load_all()
    Ctx.page = "index"
    page_index(gems, uniques, patch)
    page_builds()
    for b in BUILDS:
        page_build(b, flat, nodes_db)
    page_classes(flat, nodes_db)
    page_leveling(acts)
    page_crafting(currency)
    guide_page("osnove.html", "Osnove", "Mehanike · 1.0", 'Osnove <span class="g">igre</span>',
               "Razredi, gemi, obramba, ailmenti in vse mehanike, ki jih je 1.0 spremenil.", G.OSNOVE,
               "Osnove Path of Exile 2 1.0.")
    guide_page("endgame.html", "Endgame", "Atlas · Waystoni · šefi", 'Endgame <span class="g">vodič</span>',
               "Od prvega Waystona do pinnacle šefov, z novim Core Atlas Tree iz 1.0.", G.ENDGAME, "Endgame vodič za Path of Exile 2 1.0.")
    guide_page("liga.html", "Liga", "Challenge liga · 1.0", 'Conquerors of <span class="g">Wraeclast</span>',
               "Vojska, gradovi, tri frakcije, poveljniki in globalna vojna: vse o prvi ligi polnega izida.", G.LIGA,
               "Conquerors of Wraeclast liga v Path of Exile 2 1.0.")
    page_uniques(uniques)
    page_gems(gems, patch)
    page_patch(patch)
    page_404()
    (DOCS / ".nojekyll").write_text("")
    w = sorted(set(Ctx.warnings))
    print(f"strani: {len(list(DOCS.rglob('*.html')))}, opozorila: {len(w)}")
    for x in w:
        print("  ", x)


if __name__ == "__main__":
    main()
