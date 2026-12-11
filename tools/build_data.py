"""Pripravi podatke za stran: gemi, unikati, valute, patch vrstice in tips.json.

Vhod: data/poe2db/*.json, data/patch/patch10.json
Izhod: data/site/*.json, docs/assets/tips.json
"""
import re
from collections import defaultdict

from common import DATA, DOCS, load, save

POE = DATA / "poe2db"
SITE = DATA / "site"
SITE.mkdir(parents=True, exist_ok=True)

NEW_ASC = {"Knight", "Master at Arms", "Assassin", "Infiltrator"}
DESC_FIX = {"Parry": "Ready your Buckler to parry the next Hit you would take, Blocking the Hit and retaliating with a quick sweep that leaves enemies off balance, causing them to take massively increased Attack damage for a short duration. Parrying causes you to accumulate Heavy Stun buildup. You cannot Evade a Hit you could parry, but Evasion instead grants an equal chance to avoid this Heavy Stun buildup."}
TOOLTIP_JUNK = ("Place into", "Right click", "Shift click", "This is a Support Gem", "skill triggered by support",
                "Can be socketed", "Community Wiki")


# ------------------------------------------------------------------ PATCH
def flatten_patch(p):
    """Vse vrstice patcha: (sekcija, podsekcija, besedilo, [podvrstice])."""
    out = []

    def sub_texts(items):
        res = []
        for x in items or []:
            res.append(x["t"] if isinstance(x, dict) else str(x))
        return res

    for s in p["sections"]:
        for it in s["items"]:
            out.append((s["title"], "", it["t"], sub_texts(it.get("s"))))
        for sub in s.get("subs", []):
            for it in sub["items"]:
                out.append((s["title"], sub["title"], it["t"], sub_texts(it.get("s"))))
    return out


def lines_for_name(flat, name, sections=None):
    """Patch vrstice, ki se začnejo z imenom (npr. 'Heft: ...', 'Heft now ...')."""
    res = []
    pat = re.compile(r"^(?:The\s+)?" + re.escape(name) + r"(?::|\s|'s\s|,)")
    for sec, sub, t, kids in flat:
        if sections and sec not in sections:
            continue
        if pat.match(t):
            res.append({"t": t, "s": kids})
    return res


# ------------------------------------------------------------------ GEMI
def color_from_req(req):
    r = req or ""
    for k in ("Str", "Dex", "Int"):
        if re.search(r"\+?\d+\s*" + k, r):
            return k.lower()
    return None


def parse_tooltip(tt, name):
    """Iz poe2db tooltipa razbere opis in statistike."""
    if not tt:
        return "", [], ""
    lines = [l for l in tt if l and not l.startswith("- ") and not l.startswith(TOOLTIP_JUNK)]
    req = ""
    desc = ""
    stats = []
    start = 0
    for i, l in enumerate(lines):
        if "Requirements" in l or l.startswith("Requires"):
            req = l
            start = i + 1
    if not start:
        # brez zahtev: preskoči ime, oznake, lastnosti (Key: value)
        for i, l in enumerate(lines[1:], 1):
            if ":" in l[:30] or l in ("Support", "Skill") or "," in l and len(l) < 80 and l.istitle():
                start = i + 1
    rest = lines[start:]
    if rest:
        desc = rest[0]
        for l in rest[1:]:
            if l in ("Support", name):
                continue
            stats.append(l)
    return desc, stats[:14], req


def class_tiers():
    """Tier skillov novih razredov s poe2db strani razreda (seznam SkillCrafting)."""
    from common import CACHE, lines_of
    tiers = {}
    for cls in ("Duelist", "Shadow"):
        f = CACHE / "poe2db" / f"{cls}.html"
        if not f.exists():
            continue
        L = lines_of(f.read_text(encoding="utf-8", errors="ignore"))
        idx = [k for k, l in enumerate(L) if "SkillCrafting" in l]
        if not idx:
            continue
        lvl = None
        for l in L[idx[-1] + 1: idx[-1] + 160]:
            if l.isdigit():
                lvl = int(l)
                if lvl >= 14:
                    break
            elif lvl and len(l) < 40:
                tiers.setdefault(l, lvl)
            elif lvl:
                break
    return tiers


CLASS_TIERS = {}

# level gema -> potreben level lika (iz poe2db 1.0 podatkov, vmesne vrednosti interpolirane)
GEM_REQ = {1: 1, 2: 3, 3: 6, 4: 10, 5: 14, 6: 18, 7: 22, 8: 26, 9: 31, 10: 36, 11: 41, 12: 46, 13: 52, 14: 58,
           15: 64, 16: 69, 17: 73, 18: 78, 19: 84, 20: 90}
# tier supporta -> item level Uncut Support Gema (≈ level območja)
SUP_REQ = {1: 1, 2: 16, 3: 33, 4: 45, 5: 55}


def unlock_level(typ, tier):
    if not tier:
        return None
    try:
        t = int(tier)
    except (TypeError, ValueError):
        return None
    if typ == "support":
        return SUP_REQ.get(t)
    return GEM_REQ.get(t)


def build_gems(p, flat):
    CLASS_TIERS.update(class_tiers())
    raw = load(POE / "gems.json")
    new_sup = set(p["new_supports"])
    new_skills = set(p["new_skills"])
    removed = set(p["removed_supports"])
    names = {g["name"] for g in raw}
    removed |= {r + " I" for r in removed if r + " I" in names and r not in names}
    renamed = dict(p["renamed"])
    renamed.update({k + " I": v for k, v in p["renamed"].items() if k + " I" in names and k not in names})
    renamed_to = {v: k for k, v in renamed.items()}
    gem_sections = {"Support Gem Changes", "Skill Changes", "Other New Skills", "New Class: The Duelist",
                    "New Class: The Shadow", "Ascendancy Changes", "Player Changes"}
    out = {}
    for g in raw:
        name = g["name"]
        v10 = g.get("v10") or {}
        typ = g["type"]
        desc = v10.get("desc") or g.get("desc") or ""
        tdesc, tstats, treq = parse_tooltip(g.get("tooltip"), name)
        if not desc:
            desc = tdesc
        desc = re.sub(r"^Tier:\s*\d+\s*", "", desc)
        stats = v10.get("stats") or tstats
        req = v10.get("req") or treq
        lv = next((x.split(":", 1)[1].strip() for x in v10.get("props", []) if x.startswith("Level:")), None)
        if v10.get("req") and lv and req.startswith("Level"):
            req = f"Gem lvl {lv}: {req}"
        if name in new_sup or desc.startswith("Supports ") or (req or "").startswith("Support Requirements"):
            typ = "support"
        color = g.get("color")
        if not color or color == "white":
            color = color_from_req(req) or "white"
        status = None
        if name in removed:
            status = "removed"
        elif name in renamed:
            status = "renamed"
        elif g.get("new10") is True or name in new_sup or name in new_skills:
            status = "new"
        elif g.get("new10") == "changed":
            status = "changed"
        patch = lines_for_name(flat, name, gem_sections)
        if name in renamed_to:
            patch += lines_for_name(flat, renamed_to[name], gem_sections)
        if patch and status is None:
            status = "changed"
        icon = v10.get("icon10") or g.get("icon") or ""
        tier = g.get("tier") or CLASS_TIERS.get(name)
        out[name] = {
            "name": name, "type": typ, "tier": tier, "color": color,
            "tags": [t for t in g.get("tags", []) if t != "Support"], "icon": icon,
            "desc": desc, "stats": stats, "req": req, "status": status,
            "renamed_to": renamed.get(name), "renamed_from": renamed_to.get(name),
            "cls": new_skills_cls(p, name), "patch": patch[:6], "href": g.get("href", ""),
            "unlock": unlock_level(typ, tier),
        }
    # začasni in interni zapisi v poe2db
    for name in [n for n, g in out.items() if "[DNT" in n or ("[DNT-UNUSED]" in g["desc"] and not g["patch"])]:
        del out[name]
    for n, g in out.items():
        if g["desc"].startswith("[DNT"):  # interna različica skilla, opis ne velja za igralca
            g["desc"] = DESC_FIX.get(n, "")
            g["stats"] = [x for x in g["stats"] if "[DNT" not in x]
    # skilli, ki jih dajo ascendancy nodi (uradni tree)
    asc_file = SITE / "asc_skills.json"
    flat_text = [x for _, _, t, kids in flat for x in [t, *[k["t"] if isinstance(k, dict) else str(k) for k in kids or []]]]
    for name, a in (load(asc_file) if asc_file.exists() else {}).items():
        g = out.get(name)
        if g:
            if not g["desc"] or g["desc"] == "Hidden":
                g["desc"], g["stats"] = a["desc"], a["stats"]
            continue
        out[name] = {"name": name, "type": "spirit" if "Persistent" in a["tags"] else "skill", "tier": None, "color": "white",
                     "tags": a["tags"], "icon": a["icon"], "desc": a["desc"], "stats": a["stats"], "req": f"Ascendancy: {a['asc']} ({a['node']})",
                     "status": "new" if name in new_skills or a["asc"] in NEW_ASC or any(f"Grants Skill: {name}." in x for x in flat_text) else None, "renamed_to": renamed.get(name), "renamed_from": renamed_to.get(name),
                     "cls": new_skills_cls(p, name), "patch": lines_for_name(flat, name)[:4], "href": "", "unlock": None}
    # novi gemi iz patcha, ki jih poe2db še nima
    for name in sorted(new_sup | new_skills):
        if name in out:
            continue
        typ = "support" if name in new_sup else "skill"
        sec_lines = lines_for_name(flat, name) or [{"t": t, "s": k} for _, _, t, k in flat if name in t][:2]
        desc = ""
        for l in sec_lines:
            m = re.match(r"^(?:New (?:Skill|Support)(?: Gem)?:\s*)?" + re.escape(name) + r"[.:]?\s*(.*)$", l["t"])
            if m and m.group(1):
                desc = m.group(1)
                break
        out[name] = {"name": name, "type": typ, "tier": None, "color": "white", "tags": [], "icon": "",
                     "desc": desc, "stats": [], "req": "", "status": "new", "renamed_to": None,
                     "renamed_from": renamed_to.get(name), "cls": new_skills_cls(p, name),
                     "patch": sec_lines[:4], "href": "", "unlock": None}
    return out


def new_skills_cls(p, name):
    v = p["new_skills"].get(name)
    if v in ("Duelist", "Shadow"):
        return v
    return None


# ------------------------------------------------------------------ UNIKATI
CLS_NORMAL = {
    "Body Armour": "Body Armours", "Belt": "Belts", "Bow": "Bows", "Helmet": "Helmets", "Quarterstaff": "Quarterstaves",
    "Sceptre": "Sceptres", "Spear": "Spears", "Staff": "Staves", "Wand": "Wands", "Two Hand Sword": "Two Hand Swords",
    "One Hand Sword": "One Hand Swords", "Ring": "Rings", "Amulet": "Amulets", "Glove": "Gloves", "Gloves": "Gloves",
    "Boots": "Boots", "Shield": "Shields", "Buckler": "Bucklers", "Focus": "Foci", "Quiver": "Quivers",
    "Crossbow": "Crossbows", "Jewel": "Jewels", "Charm": "Charms", "Talisman": "Talismans", "Dagger": "Daggers",
    "Trap": "Traps", "Claw": "Claws", "One Hand Mace": "One Hand Maces", "Two Hand Mace": "Two Hand Maces",
    "Tablet": "Tablets", "Relic": "Relics", "Life Flask": "Life Flasks", "Mana Flask": "Mana Flasks",
    "Tower Shield": "Shields", "Crest Shield": "Shields", "Targe": "Shields",
}

GROUPS = [
    ("Weapons", {"One Hand Maces", "Two Hand Maces", "Bows", "Crossbows", "Spears", "Quarterstaves", "Wands", "Staves",
                "Sceptres", "One Hand Swords", "Two Hand Swords", "Daggers", "Traps", "Claws", "Talismans", "Flails"}),
    ("Armour", {"Body Armours", "Helmets", "Gloves", "Boots", "Shields", "Bucklers", "Foci", "Quivers"}),
    ("Jewellery", {"Rings", "Amulets", "Belts"}),
    ("Ostalo", {"Jewels", "Charms", "Life Flasks", "Mana Flasks", "Tablets", "Relics"}),
]
CLS_SL = {k: k for k in [
    "Body Armours",
    "Helmets",
    "Gloves",
    "Boots",
    "Shields",
    "Bucklers",
    "Foci",
    "Quivers",
    "Rings",
    "Amulets",
    "Belts",
    "Jewels",
    "Charms",
    "Life Flasks",
    "Mana Flasks",
    "Tablets",
    "Relics",
    "One Hand Maces",
    "Two Hand Maces",
    "Bows",
    "Crossbows",
    "Spears",
    "Quarterstaves",
    "Wands",
    "Staves",
    "Sceptres",
    "One Hand Swords",
    "Two Hand Swords",
    "Daggers",
    "Traps",
    "Claws",
    "Talismans",
    "Flails",
]}
CLS_SL["Drugo"] = "Drugo"


def norm_cls(u):
    c = u.get("cls") or ""
    if not c:
        props = u.get("props") or []
        c = props[0] if props else ""
    c = CLS_NORMAL.get(c, c)
    if c not in CLS_SL:
        c = "Drugo"
    return c


def group_of(c):
    for g, members in GROUPS:
        if c in members:
            return g
    return "Ostalo"


def build_uniques(p, flat):
    raw = load(POE / "uniques.json")
    new_u = set(p["new_uniques"])
    rew_u = set(p["reworked_uniques"])
    uniq_flat = [x for x in flat if x[0] == "Unique Items"]
    by_name = {}
    for sec, sub, t, kids in uniq_flat:
        m = re.match(r"^(New|Rebalanced|Reworked) Unique item:\s*(.+?)\.?$", t)
        if m:
            by_name.setdefault(m.group(2), {"kind": m.group(1), "lines": []})["lines"] += kids
    out = {}
    for u in raw:
        name = u["name"]
        if name in out and not u.get("new10"):
            continue
        c = norm_cls(u)
        pi = by_name.get(name)
        status = None
        if name in new_u or (pi and pi["kind"] == "New"):
            status = "new"
        elif name in rew_u or (pi and pi["kind"] in ("Reworked", "Rebalanced")):
            status = "changed"
        out[name] = {
            "name": name, "base": u.get("base", ""), "cls": c, "group": group_of(c), "cls_sl": CLS_SL.get(c, c),
            "props": [x for x in (u.get("props") or [])[1:] if x][:4], "req": u.get("req", ""),
            "implicits": u.get("implicits", []), "explicits": [e for e in u.get("explicits", []) if e and not e.startswith("[")],
            "desc": u.get("desc", ""), "icon": u.get("icon", ""), "status": status,
            "v10": bool(u.get("new10")), "patch": (pi or {}).get("lines", [])[:6],
        }
    # novi unikati iz patcha brez podatkov
    for name in sorted(new_u):
        if name not in out:
            out[name] = {"name": name, "base": "", "cls": "Drugo", "group": "Ostalo", "cls_sl": "Še neznano",
                         "props": [], "req": "", "implicits": [], "explicits": [], "desc": "", "icon": "",
                         "status": "new", "v10": False, "patch": [], "pending": True}
    return out


# ------------------------------------------------------------------ VALUTE
def cur_cat(x):
    n = x["name"]
    c = x["cat"]
    if c != "currency":
        return c
    if "Essence" in n:
        return "essence"
    if "Catalyst" in n:
        return "catalyst"
    if "Liquid" in n:
        return "emotion"
    if re.search(r"Jawbone|Rib$|Collarbone|Cranium|Vertebrae", n):
        return "abyss"
    if "Splinter" in n:
        return "splinter"
    if re.search(r"Vaal|Sacrifice|Crystallised Corruption|Core Destabiliser|Ancient Infuser|Architect", n):
        return "vaal"
    if re.search(r"Artifact|Rogue's Marker|Exotic Coinage", n):
        return "expedition"
    if re.search(r"Verisium|Alloy|Flux|Crest of", n):
        return "runesmith"
    return "currency"


CUR_CATS = [
    ("currency", "Osnovni currency", "Orbi za craftanje itemov, quality in gem sockete."),
    ("essence", "Essence", "Zagotovljen mod: Magic → Rare ali (Perfect) zamenjava moda na Rare itemu."),
    ("omen", "Omeni", "V inventarju spremenijo učinek naslednjega currencyja, ki ga uporabiš."),
    ("abyss", "Bones (Abyss / Desecration)", "Dodajo skrit Desecrated mod, ki ga razkriješ pri Well of Souls."),
    ("rune", "Rune", "Socketable za weapone in armour (Artificer's Orb doda socket)."),
    ("soulcore", "Soul Cores", "Močnejši socketabli iz Trial of Chaos."),
    ("idol", "Idoli", "Socketabli z bonded modi."),
    ("catalyst", "Catalysti", "Quality za ringe in amulete za določeno vrsto modov."),
    ("emotion", "Distilled Emotions", "Anointanje amuletov in craftanje Time-Lost jewelov."),
    ("vaal", "Vaal in corruption", "Corruptanje itemov in ciljani Vaal currency."),
    ("runesmith", "Kalguuran runesmithing", "Verisium, Alloyi in Flux za runesmithing."),
    ("expedition", "Expedition", "Artefakti in coini za Expedition vendorje."),
    ("splinter", "Splinterji", "Deli za fragmente in boss encounterje."),
]


def build_currency():
    raw = load(POE / "currency.json")
    out = defaultdict(list)
    seen = set()
    for x in raw:
        if x["name"] in seen:
            continue
        seen.add(x["name"])
        c = cur_cat(x)
        out[c].append({"name": x["name"], "icon": x.get("icon", ""), "lines": [l for l in x.get("lines", []) if l][:4],
                       "bonded": x.get("bonded", [])[:3], "stack": x.get("stack", "")})
    return out


# ------------------------------------------------------------------ TIPS
def tips(gems, uniques, currency):
    kind_sl = {"support": "Support", "skill": "Skill", "spirit": "Spirit"}
    g = {}
    for n, x in gems.items():
        note = ""
        if x["status"] == "new":
            note = "Nov v 1.0"
        elif x["status"] == "removed":
            note = "Odstranjen v 1.0"
        elif x["status"] == "renamed":
            note = f"V 1.0 preimenovan v {x['renamed_to']}"
        elif x["status"] == "changed":
            note = "Spremenjen v 1.0 (glej stran Gemi)"
        r = x["req"]
        if x.get("unlock"):
            r = f"Dosegljiv od ~levela {x['unlock']}" + (f" · {r}" if r else "")
        g[n] = {"c": x["color"], "k": kind_sl.get(x["type"], x["type"]), "tier": x["tier"], "t": x["tags"][:6],
                "r": r, "d": x["desc"], "s": x["stats"][:8], "n": note}
    u = {}
    for n, x in uniques.items():
        note = {"new": "Nov unikat v 1.0", "changed": "Spremenjen v 1.0"}.get(x["status"], "")
        if x.get("pending"):
            note = "Nov unikat v 1.0: podrobnosti po izidu"
        u[n] = {"b": x["base"] or x["cls_sl"], "r": x["req"], "i": x["implicits"], "e": x["explicits"], "n": note}
    return {"g": g, "u": u}


def clean_patch(p):
    """Popravi imena novih skillov, kjer je v patch notes ime zlepljeno z opisom."""
    ns = {}
    for k, v in p["new_skills"].items():
        if len(k) > 40:
            k = re.split(r"[.,] ", k)[0]
        ns[k] = v
    p["new_skills"] = ns
    return p


def main():
    p = clean_patch(load(DATA / "patch" / "patch10.json"))
    flat = flatten_patch(p)
    gems = build_gems(p, flat)
    uniques = build_uniques(p, flat)
    currency = build_currency()
    save(SITE / "gems.json", gems)
    save(SITE / "uniques.json", uniques)
    save(SITE / "currency.json", currency)
    save(SITE / "flat_patch.json", flat)
    t = tips(gems, uniques, currency)
    save(DOCS / "assets" / "tips.json", t, indent=None)
    from collections import Counter
    print("gemi:", len(gems), Counter(x["type"] for x in gems.values()), Counter(x["status"] for x in gems.values()))
    print("unikati:", len(uniques), Counter(x["status"] for x in uniques.values()), "brez podatkov:",
          sum(1 for x in uniques.values() if x.get("pending")))
    print("valute:", {k: len(v) for k, v in currency.items()})
    print("tips.json:", round((DOCS / "assets" / "tips.json").stat().st_size / 1024), "KB")


if __name__ == "__main__":
    main()
