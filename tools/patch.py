#!/usr/bin/env python3
"""Uradne 1.0.0 patch notes (pathofexile2.com) -> data/patch/patch10.json.

Iz dokumenta (ProseMirror JSON) naredi razdelke z alinejami in izlušči:
- nove skille, supporte in unikate,
- odstranjene in preimenovane supporte,
- predelane (Reworked) unikate.
"""
import re
import sys

from common import DATA, fetch, load, save

URL = "https://pathofexile2.com/internal-api/community/posts/683"
SRC = DATA / "patch" / "1.0.0.json"


def inline(n):
    out = ""
    for c in n.get("content", []) or []:
        if c["type"] == "text":
            out += c["text"]
        elif c["type"] == "hardBreak":
            out += " "
        elif c["type"] == "image":
            pass
        else:
            out += inline(c)
    return out


def items_of(lst):
    res = []
    for li in lst.get("content", []):
        text = ""
        subs = []
        for c in li.get("content", []):
            if c["type"] == "paragraph":
                t = inline(c).strip()
                if t:
                    text = (text + " " + t).strip()
            elif c["type"] in ("bulletList", "orderedList"):
                subs += items_of(c)
        res.append({"t": text, "s": subs} if subs else {"t": text})
    return res


def main():
    if "--force" in sys.argv or not SRC.exists():
        fetch(URL, SRC, force=True)
    d = load(SRC)
    doc = d["data"]["content"]["content"]
    sections = []
    cur = None
    sub = None
    for n in doc:
        t = n["type"]
        if t == "heading":
            lvl = n["attrs"]["level"]
            title = inline(n).strip()
            if lvl == 1:
                continue
            if lvl == 2:
                cur = {"title": title, "intro": [], "items": [], "subs": []}
                sections.append(cur)
                sub = None
            else:
                sub = {"title": title, "items": []}
                if cur is None:
                    cur = {"title": "Uvod", "intro": [], "items": [], "subs": []}
                    sections.append(cur)
                cur["subs"].append(sub)
        elif t == "paragraph":
            txt = inline(n).strip()
            if txt and cur is not None:
                (sub or cur).setdefault("intro", []).append(txt)
            elif txt:
                cur = {"title": "Uvod", "intro": [txt], "items": [], "subs": []}
                sections.append(cur)
        elif t in ("bulletList", "orderedList"):
            if cur is None:
                cur = {"title": "Uvod", "intro": [], "items": [], "subs": []}
                sections.append(cur)
            (sub or cur)["items"] += items_of(n)

    # izluščki
    def all_items(sec):
        for it in sec["items"]:
            yield it
        for s in sec.get("subs", []):
            for it in s["items"]:
                yield it

    new_skills, new_supports, new_uniques, reworked_uniques = {}, [], [], []
    removed_supports, renamed = [], {}
    for sec in sections:
        for it in all_items(sec):
            t = it["t"]
            m = re.match(r"New (?:(\w+) )?(?:Persistent )?Skill: (.+?)\.?$", t)
            if m:
                new_skills[m.group(2).strip()] = sec["title"].replace("New Class: The ", "")
            m = re.match(r"New (?:\w+ )*Skill: (.+?)\.?$", t)
            if m and m.group(1).strip() not in new_skills:
                new_skills[m.group(1).strip()] = sec["title"]
            m = re.match(r"New Support: (.+?)\.?$", t)
            if m:
                new_supports.append(m.group(1).strip())
            m = re.match(r"New Unique [Ii]tem: (.+?)\.?$", t)
            if m:
                new_uniques.append(m.group(1).strip())
            m = re.match(r"Reworked Unique [Ii]tem: (.+?)\.?$", t)
            if m:
                reworked_uniques.append(m.group(1).strip())
            if sec["title"] == "Support Gem Changes":
                m = re.match(r"(.+?)(?: Support)?: (?:Can no longer be obtained|Has been removed)", t)
                if m:
                    for nm in re.split(r",\s*|\s+and\s+", m.group(1)):
                        removed_supports.append(nm.strip())
                m = re.match(r"(.+?)(?: Support)?: Has been (?:reworked, and )?renamed (?:to )?([A-Z][^.,]+?)(?: Support)?[.,]", t)
                if m:
                    renamed[m.group(1).strip()] = m.group(2).strip()
    # razširi "Bleed I, II, III, and IV" -> Bleed I, Bleed II ...
    exp = []
    for nm in removed_supports:
        exp.append(nm)
    fixed = []
    last_base = ""
    for nm in exp:
        nm = re.sub(r"^and\s+", "", nm).replace("Lighting Penetration", "Lightning Penetration")
        if re.fullmatch(r"I{1,3}|IV", nm) and last_base:
            fixed.append(f"{last_base} {nm}")
        else:
            m = re.match(r"(.+?) (I{1,3}|IV)$", nm)
            last_base = m.group(1) if m else nm
            fixed.append(nm)
    for k, v in list(renamed.items()):
        m = re.match(r"(.+?) (I{1,3}|IV)$", k)
    out = {
        "title": d["data"]["title"],
        "date": d["data"]["createTime"],
        "url": "https://pathofexile2.com/community/post/683",
        "sections": sections,
        "new_skills": new_skills,
        "new_supports": new_supports,
        "new_uniques": new_uniques,
        "reworked_uniques": reworked_uniques,
        "removed_supports": sorted(set(fixed) - set(renamed)),
        "renamed": renamed,
    }
    save(DATA / "patch" / "patch10.json", out)
    n = sum(len(list(all_items(s))) for s in sections)
    print(f"razdelki: {len(sections)}, alineje: {n}, novi skilli: {len(new_skills)}, novi supporti: {len(new_supports)}, "
          f"novi unikati: {len(new_uniques)}, predelani: {len(reworked_uniques)}, odstranjeni supporti: {len(set(fixed))}, "
          f"preimenovani: {len(renamed)}")


if __name__ == "__main__":
    main()
