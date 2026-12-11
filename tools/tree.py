"""Pasivno drevo: prenos uradnega izvoza, kompakten JSON za pregledovalnik in samodejni načrt točk za buildi.

Vir: https://github.com/grindinggear/poe2-skilltree-export (data.json)
  python3 tree.py           – uporabi shranjen data.json
  python3 tree.py --force   – na novo prenese data.json (npr. ko GGG objavi 1.0)
"""
import json
import random
import re
import subprocess
import sys
from collections import deque

from common import CONTENT, DATA, DOCS, fetch, save

sys.path.insert(0, str(CONTENT))
from tree_plans import DEF, GATES, TREE  # noqa: E402

TDIR = DATA / "tree"
RAW = TDIR / "data.json"
URL = "https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/main/data.json"
BUDGET = 118  # točk do ~lvl 100 (99 iz levelov + naloge)

# razred -> ime začetka v izvozu (Duelist si deli začetek z Mercenaryjem, Shadow z Monkom)
CLASS_IN_EXPORT = {"Warrior": "Warrior", "Ranger": "Ranger", "Huntress": "Huntress", "Mercenary": "Mercenary",
                   "Monk": "Monk", "Sorceress": "Sorceress", "Witch": "Witch", "Druid": "Druid",
                   "Duelist": "Duelist", "Shadow": "Shadow"}


def version():
    try:
        out = subprocess.run(["gh", "api", "repos/grindinggear/poe2-skilltree-export/commits?per_page=1",
                              "--jq", ".[0].commit.message"], capture_output=True, text=True, timeout=30)
        v = out.stdout.strip().splitlines()[0] if out.stdout.strip() else ""
    except Exception:
        v = ""
    return v


def clean(s):
    s = re.sub(r"\[([^\]|]+)\|([^\]]+)\]", r"\2", s)
    return re.sub(r"\[([^\]]+)\]", r"\1", s)


def load_tree(force=False):
    if force or not RAW.exists():
        fetch(URL, RAW, force=True)
        v = version()
        if v:
            (TDIR / "version.txt").write_text(v)
    d = json.loads(RAW.read_text(encoding="utf-8"))
    ver = (TDIR / "version.txt").read_text().strip() if (TDIR / "version.txt").exists() else "?"
    return d, ver


def node_type(n):
    if n.get("classStartIndex") is not None:
        return 4
    if n.get("isKeystone"):
        return 2
    if n.get("isJewelSocket"):
        return 3
    if n.get("isNotable"):
        return 1
    if n.get("isGenericAttribute"):
        return 5
    return 0


def usable(n):
    return not (n.get("ascendancyId") or n.get("isMastery") or n.get("unlockConstraint") or n.get("isBlighted")
                or n.get("isAscendancyStart") or "x" not in n)


def build_graph(d):
    N = d["nodes"]
    keep = {k for k, n in N.items() if k != "root" and usable(n)}
    adj = {k: set() for k in keep}
    for k in keep:
        n = N[k]
        for o in n.get("out", []) + n.get("in", []):
            o = str(o)
            if o in keep:
                adj[k].add(o)
                adj[o].add(k)
    return keep, adj


def export_viewer(d, keep, adj, ver):
    N = d["nodes"]
    idx = {}
    nodes = []
    groups = {}
    for k in sorted(keep, key=int):
        n = N[k]
        idx[k] = len(nodes)
        g = str(n["group"])
        if g not in groups:
            gg = d["groups"].get(g, {})
            groups[g] = [round(gg.get("x", 0)), round(gg.get("y", 0))]
        nodes.append([int(k), round(n["x"]), round(n["y"]), node_type(n), int(g), n.get("orbit", 0), clean(n.get("name", "")),
                      [clean(s) for s in n.get("stats", [])]])
    edges = set()
    for k, ns in adj.items():
        for o in ns:
            a, b = sorted((int(k), int(o)))
            edges.add((a, b))
    xs = [x[1] for x in nodes]
    ys = [x[2] for x in nodes]
    out = {"v": ver, "b": [min(xs), min(ys), max(xs), max(ys)], "g": groups, "n": nodes, "e": sorted(edges)}
    save(DOCS / "assets" / "tree.json", out, indent=None)
    return out


def class_starts(d):
    """razred -> id začetnega vozlišča."""
    names = [c["name"] for c in d["classes"]]
    res = {}
    for k, n in d["nodes"].items():
        for ci in n.get("classStartIndex") or []:
            if ci < len(names):
                res[names[ci]] = k
    return res


def score_fn(cfg):
    weights = dict(cfg["kw"])
    for k, v in DEF[cfg.get("def", "life")].items():
        weights[k] = max(weights.get(k, 0), v)
    pats = [(re.compile(k, re.I), w) for k, w in weights.items()]
    keystones = set(cfg.get("keystones", []))
    # vrstice o stvareh, ki jih build ne uporablja (minioni, totemi, drug weapon ...), ne štejejo
    closed = [re.compile(rx, re.I) for name, rx in GATES.items() if name not in cfg.get("uses", [])]

    def line_score(line):
        if any(g.search(line) for g in closed):
            return 0
        v = sum(w for p, w in pats if p.search(line))
        if re.search(r"placement range|light radius|stun recovery|reflected back", line, re.I):
            return 0
        if re.search(r"low life|while surrounded|while ignited|curse on you|each different", line, re.I):
            v *= 0.35
        if re.search(r"\b(reduced|less) (maximum|attack speed|cast speed|(spell |attack |melee |projectile )?damage|(spell )?area)|^lose |^-\d|\btake \d+% (more|increased)", line, re.I):
            v = -v
        return v

    def score(n):
        t = node_type(n)
        if t == 4:
            return 0
        if t == 2:
            return 40 if n.get("name") in keystones else -999
        s = sum(line_score(x) for st in n.get("stats", []) for x in clean(st).split("\n"))
        if t == 1:
            s *= 2.6
        elif t == 3:
            s = 2.5  # jewel socket
        elif t == 5:
            s = 0.35  # +5 atribut: prehod
        return s
    return score


def route_order(d, adj, start, sc, stages):
    """Pot po vnaprej izbranih notablih (cfg["route"]: seznam obdobij). V vsakem obdobju gre najprej k najbližjemu."""
    N = d["nodes"]
    alloc, order = {start}, []
    for names in stages:
        want = set(names)
        while want:
            par, q, hit = {k: None for k in sorted(alloc, key=int)}, deque(sorted(alloc, key=int)), None
            while q and hit is None:
                u = q.popleft()
                for v in sorted(adj[u], key=lambda k: (-max(sc.get(k, 0), 0), int(k))):
                    if v in par or v not in sc or node_type(N[v]) in (2, 4):
                        continue
                    par[v] = u
                    if N[v].get("name") in want and node_type(N[v]) == 1:
                        hit = v
                        break
                    q.append(v)
            if hit is None:
                raise SystemExit(f"route: ne najdem notablov {sorted(want)}")
            want.discard(N[hit]["name"])
            path = []
            while hit not in alloc:
                path.append(hit)
                hit = par[hit]
            for u in reversed(path):
                alloc.add(u)
                order.append(u)
    return order


def plan(d, keep, adj, start, cfg, budget=BUDGET, tries=8):
    """Najboljši načrt od več poskusov. Enakovredne poti razreši stalno seme, zato je rezultat vsakič isti."""
    score = score_fn(cfg)
    sc = {k: score(d["nodes"][k]) for k in sorted(keep, key=int)}

    def value(order):  # šteje tudi, kako dober je načrt sredi levelinga
        return sum(sum(sc[k] for k in order[:n]) / n for n in (30, 60, 90, budget))

    pre = route_order(d, adj, start, sc, cfg["route"]) if cfg.get("route") else []
    best = None
    for seed in range(tries):
        rnd = random.Random(seed)
        nb = {}
        for k in sc:
            nb[k] = sorted(adj[k], key=int)
            rnd.shuffle(nb[k])
        order = plan_once(d, keep, nb, start, sc, budget, pre)
        if best is None or value(order) > best[0]:
            best = (value(order), order)
    return best[1]


def plan_once(d, keep, adj, start, sc, budget, pre=()):
    N = d["nodes"]
    other_starts = {k for k in keep if node_type(N[k]) == 4 and k != start}
    allocated = {start, *pre}
    order = list(pre)
    while len(order) < budget:
        # BFS iz vseh dodeljenih vozlišč
        roots = [start] + order
        par = {k: None for k in roots}
        dist = {k: 0 for k in roots}
        q = deque(roots)
        while q:
            u = q.popleft()
            if dist[u] >= 14:
                continue
            for v in adj[u]:
                if v in dist or v in other_starts or sc.get(v, 0) <= -100:
                    continue
                dist[v] = dist[u] + 1
                par[v] = u
                q.append(v)
        best = None
        for v, dv in dist.items():
            if dv == 0 or sc[v] <= 0:
                continue
            if node_type(N[v]) in (0, 5) and sc[v] < 1:
                continue
            tot = 0
            u = v
            while u not in allocated:
                tot += max(sc[u], 0)
                u = par[u]
            if dv > budget - len(order):
                continue
            val = tot / (dv ** 1.08)
            if best is None or val > best[0]:
                best = (val, v)
        if best is None:
            break
        path = []
        u = best[1]
        while u not in allocated:
            path.append(u)
            u = par[u]
        for u in reversed(path):
            allocated.add(u)
            order.append(u)
    return order[:budget]


def plain(s):
    s = re.sub(r"<[^>]+>\{([^}]*)\}", r"\1", clean(str(s)))
    return re.sub(r"\s*\n\s*", " ", s).strip()


def granted(raw):
    """Skill, ki ga da ascendancy node -> zapis v obliki gema."""
    pages = [pg for t in raw.get("gemTabs", []) for pg in t.get("pages", [])]
    tags = plain(raw["properties"][0]["name"]) if raw.get("properties") else ""
    return {"name": plain(raw["typeLine"]), "desc": plain(raw.get("secDescrText", "")), "icon": raw.get("gemSkill", ""),
            "tags": [t.strip() for t in tags.split(",") if t.strip()],
            "stats": [plain(x) for pg in pages[:2] for x in pg.get("stats", [])][:8]}


def ascendancies(d):
    """Uradni opisi ascendancy nodov, povezave med njimi (za preverjanje pointov) in skilli, ki jih dajo."""
    N, over = d["nodes"], d.get("skillOverrides", {})
    adj = {}
    for k, n in N.items():
        for o in n.get("out", []) + n.get("in", []):
            adj.setdefault(k, set()).add(str(o))
            adj.setdefault(str(o), set()).add(k)
    nodes, skills, graph = [], {}, {}
    for c in d["classes"]:
        for a in c.get("ascendancies", []):
            if not a.get("name"):
                continue
            pairs = a.get("overridePairs") if isinstance(a.get("overridePairs"), dict) else {}
            base = re.sub(r"b$", "", a["id"])
            own = {k: {**n, **{f: v for f, v in over.get(str(pairs.get(k)), {}).items() if f in ("name", "stats", "grantedSkill", "variantEffects")}}
                   for k, n in N.items() if n.get("ascendancyId") == base}
            start = next(k for k, n in own.items() if n.get("isAscendancyStart"))
            graph[a["name"]] = {"start": start, "free": [k for k, n in own.items() if n.get("isFree")],
                                "names": {n["name"]: k for k, n in own.items() if n.get("isNotable")},
                                "adj": {k: sorted(v for v in adj.get(k, ()) if v in own) for k in own}}
            for k, n in own.items():
                if not (n.get("isNotable") or n.get("isMultipleChoiceOption")):
                    continue
                lines = [plain(x) for x in n.get("stats", [])]
                for v in n.get("variantEffects") or []:
                    lines.append("Choice: " + " · ".join(plain(x) for x in v.get("stats", [])))
                    if v.get("grantedSkill"):
                        g = granted(v["grantedSkill"])
                        skills[g["name"]] = {**g, "asc": a["name"], "node": n["name"]}
                if n.get("grantedSkill"):
                    g = granted(n["grantedSkill"])
                    skills[g["name"]] = {**g, "asc": a["name"], "node": n["name"]}
                nodes.append({"name": n["name"], "asc": a["name"], "char": c["name"], "lines": [x for x in lines if x]})
    save(DATA / "site" / "asc_graph.json", graph)
    save(DATA / "site" / "asc_nodes.json", nodes)
    save(DATA / "site" / "asc_skills.json", skills)
    return nodes, skills


def main():
    force = "--force" in sys.argv
    d, ver = load_tree(force)
    keep, adj = build_graph(d)
    view = export_viewer(d, keep, adj, ver)
    anodes, askills = ascendancies(d)
    starts = class_starts(d)
    plans = {}
    for slug, cfg in TREE.items():
        from builds import BUILDS
        b = next(x for x in BUILDS if x["slug"] == slug)
        start = starts.get(CLASS_IN_EXPORT[b["cls"]])
        if not start:
            print("ni začetka za", b["cls"])
            continue
        order = plan(d, keep, adj, start, cfg)
        nots = [d["nodes"][k]["name"] for k in order if node_type(d["nodes"][k]) in (1, 2)]
        plans[slug] = {"start": int(start), "order": [int(k) for k in order], "notables": nots}
    save(DATA / "site" / "tree_plans.json", plans)
    print(f"drevo {ver}: {len(view['n'])} vozlišč, {len(view['e'])} povezav, "
          f"tree.json {round((DOCS / 'assets' / 'tree.json').stat().st_size / 1024)} KB, načrtov: {len(plans)}, ascendancy nodov: {len(anodes)}, ascendancy skillov: {len(askills)}")


if __name__ == "__main__":
    main()
