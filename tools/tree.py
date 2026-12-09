"""Pasivno drevo: prenos uradnega izvoza, kompakten JSON za pregledovalnik in samodejni načrt točk za buildi.

Vir: https://github.com/grindinggear/poe2-skilltree-export (data.json)
  python3 tree.py           – uporabi shranjen data.json
  python3 tree.py --force   – na novo prenese data.json (npr. ko GGG objavi 1.0)
"""
import json
import re
import subprocess
import sys
from collections import deque

from common import CONTENT, DATA, DOCS, fetch, save

sys.path.insert(0, str(CONTENT))
from tree_plans import DEF, TREE  # noqa: E402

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

    def score(n):
        t = node_type(n)
        if t == 4:
            return 0
        if t == 2:
            return 40 if n.get("name") in keystones else -999
        text = " ".join(clean(s) for s in n.get("stats", []))
        s = sum(w for p, w in pats if p.search(text))
        if t == 1:
            s *= 2.6
        elif t == 3:
            s = 2.5  # jewel socket
        elif t == 5:
            s = 0.35  # +5 atribut: prehod
        return s
    return score


def plan(d, keep, adj, start, cfg, budget=BUDGET):
    N = d["nodes"]
    score = score_fn(cfg)
    sc = {k: score(N[k]) for k in keep}
    other_starts = {k for k in keep if node_type(N[k]) == 4 and k != start}
    alloc = [start]
    allocated = {start}
    order = []
    while len(order) < budget:
        # BFS iz vseh dodeljenih vozlišč
        par = {k: None for k in allocated}
        dist = {k: 0 for k in allocated}
        q = deque(allocated)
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


def main():
    force = "--force" in sys.argv
    d, ver = load_tree(force)
    keep, adj = build_graph(d)
    view = export_viewer(d, keep, adj, ver)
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
          f"tree.json {round((DOCS / 'assets' / 'tree.json').stat().st_size / 1024)} KB, načrtov: {len(plans)}")


if __name__ == "__main__":
    main()
