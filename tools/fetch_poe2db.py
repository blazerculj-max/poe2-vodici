#!/usr/bin/env python3
"""Prenese strani s poe2db.tw (CC BY-NC-SA 3.0) v cache/poe2db in jih razčleni v data/poe2db/*.json.

Uporaba:
  tools/fetch_poe2db.py            # uporabi predpomnilnik, prenese le manjkajoče
  tools/fetch_poe2db.py --force    # znova prenese seznamske strani (po novem patchu)
  tools/fetch_poe2db.py --hovers   # prenese tudi opise (tooltipe) za support geme in nove 1.0 geme
"""
import re
import sys

from common import CACHE, DATA, fetch, lines_of, save, strip_tags

BASE = "https://poe2db.tw/us/"
PC = CACHE / "poe2db"
CARD_SPLIT = '<div class="col"><div class="d-flex border-top rounded">'
FORCE = "--force" in sys.argv
HOVERS = "--hovers" in sys.argv

LIST_PAGES = [
    "Unique_item", "Skill_Gems", "Support_Gems", "Spirit_Gems",
    "Conquerors_of_Wraeclast_gems", "Conquerors_of_Wraeclast_uniques",
    "Ascendancy_class", "Act_1", "Act_2", "Act_3", "Act_4", "Act_5", "Act_6", "Quest",
    "Stackable_Currency", "Essence", "Omen", "Runes", "Soul_Core", "Idol", "Catalysts",
    "Waystone", "Atlas", "Pinnacle_Boss", "Abyss", "Breach", "Delirium", "Expedition", "Ritual",
    "Trial_of_the_Sekhemas", "Crafting", "Desecrated_Modifiers",
    "Knight", "Master_at_Arms", "Assassin", "Infiltrator", "Duelist", "Shadow",
]


def page(name, force=False):
    return fetch(BASE + name, PC / f"{name}.html", force=force)


def hover(key):
    """Tooltip za data-hover ključ (?s=...)."""
    safe = re.sub(r"[^A-Za-z0-9]", "_", key)[-80:]
    return fetch(BASE + "hover" + key, PC / "hover" / f"{safe}.html", delay=1.0)


def tab_section(s, tab_id, next_ids=None):
    i = s.find(f'id="{tab_id}"')
    if i < 0:
        return ""
    j = len(s)
    for m in re.finditer(r'id="([A-Za-z0-9_]+)"[^>]*class="tab-pane|class="tab-pane[^"]*"[^>]*id="([^"]+)"', s[i + 10:]):
        j = i + 10 + m.start()
        break
    return s[i:j]


# ---------- gemi ----------
GEM_ROW = re.compile(
    r'<tr data-filters="([^"]*)"><td><a class="([^"]+)"[^>]*data-hover="([^"]+)"[^>]*href="/us/([^"]+)">'
    r'<img[^>]*src="([^"]+)"[^>]*/></a><td><a[^>]*>([^<]+)</a>\s*(?:\((\d+)\))?<div class="gem_tags small">(.*?)</div>',
    re.S)


def parse_gem_rows(seg, gtype):
    out = []
    for m in GEM_ROW.finditer(seg):
        filters, color, hov, href, icon, name, tier, tags = m.groups()
        tags = [strip_tags(t).strip() for t in strip_tags(tags).split(",") if strip_tags(t).strip()]
        out.append({
            "name": strip_tags(name), "type": gtype, "tier": int(tier) if tier else None,
            "color": {"gem_blue": "int", "gem_red": "str", "gem_green": "dex"}.get(color, "white"),
            "tags": tags, "icon": icon, "href": href, "hover": hov,
        })
    return out


def parse_summary(s, tab_id):
    """Opisi gemov iz zavihka Summary: kartice z imenom, oznakami in opisom."""
    seg = tab_section(s, tab_id)
    desc = {}
    for body in seg.split(CARD_SPLIT)[1:]:
        nm = re.search(r'<div><a class="[^"]+"[^>]*>(.*?)</a></div>', body, re.S)
        if not nm:
            continue
        rest = body[nm.end():]
        rest = re.sub(r'<div class="default">.*?</div>', "", rest, count=1, flags=re.S)
        desc[strip_tags(nm.group(1))] = strip_tags(rest)
    return desc


def hover_lines(key):
    s = hover(key)
    ln = lines_of(s)
    # tooltip se v odgovoru ponovi dvakrat; vzemi prvo polovico
    half = len(ln) // 2
    if half and ln[:half] == ln[half:2 * half]:
        ln = ln[:half]
    return ln


def gems():
    sk = page("Skill_Gems", FORCE)
    su = page("Support_Gems", FORCE)
    sp = page("Spirit_Gems", FORCE)
    cow = page("Conquerors_of_Wraeclast_gems", FORCE)
    out = []
    out += parse_gem_rows(tab_section(sk, "SkillGems"), "skill")
    out += parse_gem_rows(tab_section(su, "SupportGems"), "support")
    out += parse_gem_rows(tab_section(sp, "SpiritGems"), "spirit")
    descs = parse_summary(sk, "SkillGemsSummary")
    descs.update(parse_summary(sp, "SpiritGemsSummary"))
    seen = {}
    for g in out:
        g["desc"] = descs.get(g["name"], "")
        seen.setdefault(g["name"], g)
    # nove 1.0 (Conquerors of Wraeclast) gemi
    i = cow.find("Conquerors of Wraeclast Gem /")
    for c in parse_cards(cow[i:] if i > 0 else cow):
        if c["base"]:
            continue  # unikat
        tags = [t.strip() for t in (c["props"][0] if c["props"] else "").split(",") if t.strip()]
        is_sup = c["sub"].lower().startswith("support") or "Support" in tags
        g10 = {"desc": c["desc"], "stats": c["explicits"], "quality": c["quality"], "req": c["req"],
               "props": c["props"][1:], "icon10": c["icon"]}
        if c["name"] in seen:
            seen[c["name"]]["new10"] = "changed"
            seen[c["name"]]["v10"] = g10
        else:
            seen[c["name"]] = {"name": c["name"], "type": "support" if is_sup else ("spirit" if "Persistent" in tags else "skill"),
                               "tier": None, "color": "white", "tags": tags, "icon": c["icon"], "href": "",
                               "hover": c["hover"], "desc": c["desc"], "new10": True, "v10": g10, "sub": c["sub"]}
    if HOVERS:
        for g in seen.values():
            if (g["type"] == "support" or not g.get("desc")) and not g.get("v10"):
                try:
                    g["tooltip"] = hover_lines(g.get("hover10") or g["hover"])
                except Exception as e:  # noqa
                    print("hover napaka", g["name"], e)
    else:
        for g in seen.values():
            key = g.get("hover10") or g["hover"]
            safe = re.sub(r"[^A-Za-z0-9]", "_", key)[-80:]
            if (PC / "hover" / f"{safe}.html").exists():
                g["tooltip"] = hover_lines(key)
    res = sorted(seen.values(), key=lambda g: (g["type"], g["name"]))
    save(DATA / "poe2db" / "gems.json", res)
    print("gemi:", len(res), "novi 1.0:", sum(1 for g in res if g.get("new10")))


# ---------- kartice (seznami unikatov in 1.0 strani) ----------


def parse_cards(s):
    out = []
    parts = s.split(CARD_SPLIT)[1:]
    for body in parts:
        end = body.find(CARD_SPLIT)
        img = re.search(r'<img[^>]*src="([^"]+)"', body)
        hov = re.search(r'data-hover="([^"]+)"', body)
        fg = body.find('<div class="flex-grow-1 ms-2">')
        nm = (re.search(r'<span class="uniqueName">(.*?)</span>', body, re.S)
              or (re.compile(r'<a [^>]*>(.*?)</a>', re.S).search(body, fg) if fg >= 0 else None))
        if not nm:
            continue
        name = strip_tags(nm.group(1))
        tl = re.search(r'<span class="uniqueTypeLine">(.*?)</span>', body, re.S)
        # vrstica pod imenom (razred predmeta ali tip gema)
        after = body[nm.end():]
        sub = re.search(r'</div>\s*<div>([^<]{1,40})</div>', after)
        card = {
            "name": name,
            "base": strip_tags(tl.group(1)) if tl else "",
            "sub": strip_tags(sub.group(1)) if sub else "",
            "props": [strip_tags(x) for x in re.findall(r'<div class="property">(.*?)</div>', body, re.S)],
            "req": next((strip_tags(x).replace("Requires:", "").strip()
                         for x in re.findall(r'<div class="requirements">(.*?)</div>', body, re.S)), ""),
            "desc": " ".join(strip_tags(x) for x in re.findall(r'<div class="secDescrText">(.*?)</div>', body, re.S)),
            "implicits": [strip_tags(x) for x in re.findall(r'<div class="implicitMod">(.*?)</div>', body, re.S)],
            "explicits": [strip_tags(x) for x in re.findall(r'<div class="explicitMod">(.*?)</div>', body, re.S)],
            "quality": [strip_tags(x) for x in re.findall(r'<div class="qualityMod">(.*?)</div>', body, re.S)],
            "bonded": [strip_tags(x) for x in re.findall(r'<div class="bondedMod">(.*?)</div>', body, re.S)][1:],
            "icon": img.group(1) if img else "",
            "hover": hov.group(1) if hov else "",
        }
        card["implicits"] = [x for x in card["implicits"] if x]
        card["explicits"] = [x for x in card["explicits"] if x]
        out.append(card)
    return out


# ---------- unikati ----------
UNI_CARD = re.compile(
    r'<div class="col"><div class="d-flex border-top rounded"><div class="flex-shrink-0">'
    r'<a[^>]*data-hover="([^"]+)"[^>]*><img[^>]*src="([^"]+)"[^>]*/></a></div>'
    r'<div class="flex-grow-1 ms-2">(.*?)</div></div></div>(?=<div class="col">|</div></div>)', re.S)


def parse_unique_card(hov, icon, body):
    name = strip_tags(re.search(r'<span class="uniqueName">(.*?)</span>', body, re.S).group(1))
    base_m = re.search(r'<span class="uniqueTypeLine">(.*?)</span>', body, re.S)
    base = strip_tags(base_m.group(1)) if base_m else ""
    after = body[body.find("</a></div>") + 10:]
    cls_m = re.match(r"\s*<div>(.*?)</div>", after, re.S)
    cls = strip_tags(cls_m.group(1)) if cls_m else ""
    req_m = re.search(r'<div class="requirements">(.*?)</div>', body, re.S)
    req = strip_tags(req_m.group(1)).replace("Requires:", "").strip() if req_m else ""
    imp = [strip_tags(x) for x in re.findall(r'<div class="implicitMod">(.*?)</div>', body, re.S)]
    exp = [strip_tags(x) for x in re.findall(r'<div class="explicitMod">(.*?)</div>', body, re.S)]
    props = [strip_tags(x) for x in re.findall(r'<div class="property">(.*?)</div>', body, re.S)]
    return {"name": name, "base": base, "cls": cls, "req": req, "props": props,
            "implicits": [x for x in imp if x], "explicits": [x for x in exp if x],
            "icon": icon, "hover": hov}


def uniques():
    s = page("Unique_item", FORCE)
    cow = page("Conquerors_of_Wraeclast_uniques", FORCE)
    out = {}
    for c in parse_cards(s):
        c["cls"] = c.pop("sub")
        out.setdefault(c["name"], c)
    newc = 0
    for c in parse_cards(cow):
        if not c["base"]:
            continue
        c["cls"] = c.pop("sub") or next((p for p in c["props"] if len(p) < 30), "")
        c["new10"] = True
        newc += 1
        if c["name"] in out and not c["cls"]:
            c["cls"] = out[c["name"]]["cls"]
        out[c["name"]] = c
    res = sorted(out.values(), key=lambda u: (u["cls"], u["name"]))
    save(DATA / "poe2db" / "uniques.json", res)
    print("unikati:", len(res), "z 1.0 podatki:", newc)


# ---------- ascendancy vozlišča ----------
def ascendancies():
    s = page("Ascendancy_class", FORCE)
    t = lines_of(tab_section(s, "AscendancyPassives") or s)
    nodes = []
    i = 0
    while i < len(t) - 2:
        if t[i + 1].startswith("Ascendancy:") and t[i + 2].startswith("Character:"):
            node = {"name": t[i], "asc": t[i + 1].split(":", 1)[1].strip(),
                    "char": t[i + 2].split(":", 1)[1].strip(), "lines": []}
            j = i + 3
            while j < len(t) and not (j + 2 < len(t) and t[j + 1].startswith("Ascendancy:")):
                if t[j].startswith("Wikis Content"):
                    break
                node["lines"].append(t[j])
                j += 1
            node["lines"] = [x for x in node["lines"] if not re.match(r"^[a-z0-9 _%]+\[[\d\-]+\]$", x)]
            nodes.append(node)
            i = j
        else:
            i += 1
    save(DATA / "poe2db" / "ascendancy_nodes.json", nodes)
    print("ascendancy vozlišča:", len(nodes))


# ---------- akti ----------
def acts():
    out = []
    for a in range(1, 7):
        s = page(f"Act_{a}", FORCE)
        t = lines_of(s)
        try:
            i = t.index("Boss", t.index("Name")) + 1
        except ValueError:
            out.append({"act": a, "areas": [], "quests": []})
            continue
        end = next((k for k in range(i, len(t)) if re.match(rf"Act {a} Quest /", t[k])), len(t))
        rows = t[i:end]
        areas = []
        k = 0
        while k < len(rows):
            name = rows[k]
            if k + 1 < len(rows) and rows[k + 1].isdigit():
                area = {"name": name, "level": int(rows[k + 1]), "info": []}
                k += 2
                while k < len(rows) and not (k + 1 < len(rows) and rows[k + 1].isdigit()):
                    area["info"].append(rows[k])
                    k += 1
                areas.append(area)
            else:
                k += 1
        # združi nagrade v oklepajih
        for ar in areas:
            txt = " | ".join(ar["info"])
            ar["rewards"] = [r.strip(" |") for r in re.findall(r"\(([^()]*)\)", txt)]
            ar["bosses"] = [x for x in ar["info"] if "·" not in x and "(" not in x and ")" not in x][:3]
            mons = next((x for x in ar["info"] if "·" in x), "")
            ar["monsters"] = mons
        # questi
        qs = []
        qi = end
        while qi < len(t):
            if t[qi] in ("Normal", "Optional") and qi + 1 < len(t) and t[qi + 1] == f"Act {a}":
                q = {"name": t[qi - 1], "type": t[qi]}
                nx = t[qi + 2] if qi + 2 < len(t) else ""
                if nx.startswith("Reward:"):
                    q["reward"] = nx.split(":", 1)[1].strip()
                qs.append(q)
            if t[qi].startswith("Text Audio"):
                break
            qi += 1
        out.append({"act": a, "areas": areas, "quests": qs})
    save(DATA / "poe2db" / "acts.json", out)
    print("akti:", [len(a["areas"]) for a in out])


def currency():
    cats = [("Stackable_Currency", "currency"), ("Essence", "essence"), ("Omen", "omen"), ("Runes", "rune"),
            ("Soul_Core", "soulcore"), ("Idol", "idol"), ("Catalysts", "catalyst")]
    out, seen = [], set()
    for pg, cat in cats:
        for c in parse_cards(page(pg)):
            if c["base"] or not any(p.startswith("Stack Size") for p in c["props"]):
                continue
            key = (cat, c["name"])
            if key in seen or c["name"] in seen:
                continue
            seen.add(key)
            seen.add(c["name"])
            lines = [x for x in c["implicits"] + c["explicits"] if x]
            out.append({"cat": cat, "name": c["name"], "icon": c["icon"], "req": c["req"],
                        "stack": next((p.split(":", 1)[1].strip() for p in c["props"] if p.startswith("Stack Size")), ""),
                        "lines": lines, "bonded": c.get("bonded", [])})
    save(DATA / "poe2db" / "currency.json", out)
    from collections import Counter
    print("valute:", dict(Counter(x["cat"] for x in out)))


def main():
    for p in LIST_PAGES:
        try:
            page(p, FORCE and p in ("Unique_item", "Skill_Gems", "Support_Gems", "Spirit_Gems"))
        except Exception as e:
            print("napaka", p, e)
    gems()
    uniques()
    ascendancies()
    acts()
    currency()


if __name__ == "__main__":
    main()
