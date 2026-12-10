"""Postavitev strani, mini-markdown in oznake za geme/unikate."""
import html
import re
from datetime import datetime, timezone

from common import slug

NAV = [
    ("index.html", "Domov"),
    ("buildi.html", "Buildi"),
    ("razredi.html", "Classi"),
    ("leveling.html", "Leveling"),
    ("crafting.html", "Crafting"),
    ("predmeti.html", "Uniqui"),
    ("gemi.html", "Gemi"),
    ("endgame.html", "Endgame"),
    ("liga.html", "Liga"),
    ("osnove.html", "Osnove"),
    ("patch.html", "Patch 1.0"),
    ("viri.html", "Viri"),
]

FONTS = ("https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800"
         "&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap")

VERSION = datetime.now(timezone.utc).strftime("%Y%m%d%H%M")


class Ctx:
    """Podatki, ki jih potrebuje izris oznak (gemi, uniqui) in seznam opozoril."""
    gems = {}
    uniques = {}
    cur = {}
    removed = set()
    renamed = {}
    warnings = []
    page = ""


def esc(s):
    return html.escape(str(s), quote=True)


def icon(src, cls, size=None):
    """Majhna ikona iz igre (gem, currency); ob napaki se skrije."""
    if not src:
        return ""
    sz = f' width="{size}" height="{size}"' if size else ""
    return (f'<img class="{cls}" src="{esc(src)}" alt=""{sz} loading="lazy" decoding="async" '
            f'referrerpolicy="no-referrer" onerror="this.remove()">')


def gem_tag(name, label=None):
    g = Ctx.gems.get(name)
    if g is None:
        Ctx.warnings.append(f"[{Ctx.page}] neznan gem: {name}")
        return f'<span class="gem white">{esc(label or name)}</span>'
    if name in Ctx.removed:
        Ctx.warnings.append(f"[{Ctx.page}] gem odstranjen v 1.0: {name}")
    if name in Ctx.renamed:
        Ctx.warnings.append(f"[{Ctx.page}] gem preimenovan v 1.0: {name} -> {Ctx.renamed[name]}")
    cls = g.get("color", "white")
    sup = " sup" if g.get("type") == "support" else ""
    ico = icon(g.get("icon"), "gi") if not sup else ""
    return f'<span class="gem {cls}{sup}" tabindex="0" data-tip="g:{esc(name)}">{ico}{esc(label or name)}</span>'


def uni_tag(name, label=None):
    if name not in Ctx.uniques:
        Ctx.warnings.append(f"[{Ctx.page}] neznan unique: {name}")
        return f'<span class="uni">{esc(label or name)}</span>'
    return f'<span class="uni" tabindex="0" data-tip="u:{esc(name)}">{esc(label or name)}</span>'


def inline(s):
    """Inline oznake: **krepko**, *ležeče*, `koda`, [povezava](url), {{g:Gem}}, {{u:Unique}}, {{c:currency}}."""
    out = []
    pos = 0
    pat = re.compile(r"\{\{([guc]):([^}|]+)(?:\|([^}]+))?\}\}")
    for m in pat.finditer(s):
        out.append(_basic(s[pos:m.start()]))
        kind, name, label = m.group(1), m.group(2).strip(), m.group(3)
        if kind == "g":
            out.append(gem_tag(name, label))
        elif kind == "u":
            out.append(uni_tag(name, label))
        else:
            out.append(f'<span class="cur">{icon(Ctx.cur.get(name), "ci")}{esc(label or name)}</span>')
        pos = m.end()
    out.append(_basic(s[pos:]))
    return "".join(out)


def _basic(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
               lambda m: f'<a href="{m.group(2)}"' + (' target="_blank" rel="noopener"' if m.group(2).startswith("http") else "") + f">{m.group(1)}</a>", s)
    return s


def md(text, toc=None):
    """Mini-markdown -> HTML. toc: seznam, kamor se dodajo (nivo, id, naslov)."""
    lines = text.strip("\n").split("\n")
    out = []
    i = 0
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(x.strip() for x in para)) + "</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if not st:
            flush()
            i += 1
            continue
        m = re.match(r"^(#{2,4})\s+(.*?)(?:\s*\{#([\w-]+)\})?$", st)
        if m:
            flush()
            lvl = len(m.group(1))
            title = m.group(2)
            hid = m.group(3) or slug(re.sub(r"\{\{.*?\}\}", "", title))
            if toc is not None and lvl <= 3:
                toc.append((lvl, hid, re.sub(r"\{\{[guc]:([^}|]+)(?:\|([^}]+))?\}\}", lambda mm: mm.group(2) or mm.group(1), title)))
            out.append(f'<h{lvl} id="{hid}">{inline(title)}</h{lvl}>')
            i += 1
            continue
        m = re.match(r"^>\s*\[!(tip|warn|info|ok)\]\s*(.*)$", st)
        if m:
            flush()
            kind, title = m.group(1), m.group(2)
            body = []
            i += 1
            while i < len(lines) and lines[i].strip().startswith(">"):
                body.append(lines[i].strip()[1:].lstrip())
                i += 1
            inner = md("\n".join(body)) if body else ""
            t = f'<b class="t">{inline(title)}</b>' if title else ""
            out.append(f'<div class="callout {kind}">{t}{inner}</div>')
            continue
        if st.startswith(":::steps"):
            flush()
            items = []
            i += 1
            cur = None
            while i < len(lines) and not lines[i].strip().startswith(":::"):
                l2 = lines[i]
                if re.match(r"^\s*-\s+", l2) and not l2.startswith("  "):
                    if cur is not None:
                        items.append(cur)
                    cur = [re.sub(r"^\s*-\s+", "", l2)]
                elif cur is not None:
                    cur.append(l2[2:] if l2.startswith("  ") else l2)
                i += 1
            if cur is not None:
                items.append(cur)
            i += 1
            out.append('<ol class="steps">' + "".join(f"<li>{md(chr(10).join(it))}</li>" for it in items) + "</ol>")
            continue
        if st.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            head = cells[0]
            body = [r for r in cells[1:] if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
            h = '<div class="tbl-wrap"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            for r in body:
                h += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(h + "</tbody></table></div>")
            continue
        if re.match(r"^(\s*)([-*]|\d+\.)\s+", ln):
            flush()
            block = []
            while i < len(lines) and (re.match(r"^(\s*)([-*]|\d+\.)\s+", lines[i]) or (lines[i].startswith("   ") and lines[i].strip())):
                block.append(lines[i])
                i += 1
            out.append(_list(block))
            continue
        if st.startswith("<"):
            flush()
            out.append(st)
            i += 1
            continue
        para.append(st)
        i += 1
    flush()
    return "\n".join(out)


def _list(block):
    def indent(l):
        return len(l) - len(l.lstrip(" "))

    def build(items, start):
        base = indent(items[start])
        ordered = bool(re.match(r"^\s*\d+\.", items[start]))
        h = "<ol>" if ordered else "<ul>"
        i = start
        while i < len(items) and indent(items[i]) >= base:
            if indent(items[i]) == base and re.match(r"^\s*([-*]|\d+\.)\s+", items[i]):
                text = re.sub(r"^\s*([-*]|\d+\.)\s+", "", items[i])
                i += 1
                while i < len(items) and not re.match(r"^\s*([-*]|\d+\.)\s+", items[i]) and indent(items[i]) > base:
                    text += " " + items[i].strip()
                    i += 1
                sub = ""
                if i < len(items) and indent(items[i]) > base:
                    sub, i = build(items, i)
                h += f"<li>{inline(text)}{sub}</li>"
            else:
                i += 1
        return h + ("</ol>" if ordered else "</ul>"), i

    html_, _ = build(block, 0)
    return html_


def toc_html(toc, title="Na tej strani"):
    if not toc:
        return ""
    h = f'<nav class="toc" aria-label="{esc(title)}"><b>{esc(title)}</b>'
    for lvl, hid, t in toc:
        h += f'<a class="l{lvl}" href="#{hid}">{esc(t)}</a>'
    return h + "</nav>"


def layout(path, title, body, desc="", active=None, extra_head="", scripts=(), hero=""):
    depth = path.count("/")
    base = "../" * depth
    nav = "".join(
        f'<a href="{base}{href}"' + (' aria-current="page"' if href == active else "") + f">{label}</a>"
        for href, label in NAV)
    scripts_html = "".join(f'<script src="{base}assets/{s}?v={VERSION}" defer></script>' for s in scripts)
    full_title = f"{title} · PoE2 vodiči" if title != "PoE2 vodiči" else title
    return f"""<!doctype html>
<html lang="sl" data-base="{base}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0c0a08">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{base}assets/style.css?v={VERSION}">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
{extra_head}
</head>
<body>
<div class="topbar"><div class="wrap"><a class="brand" href="{base}index.html"><span class="sigil" aria-hidden="true"><svg viewBox="0 0 24 24" width="16" height="16"><path d="M12 2l2.6 7.4L22 12l-7.4 2.6L12 22l-2.6-7.4L2 12l7.4-2.6z" fill="currentColor"/></svg></span><span>PoE2 <b>1.0</b> <span class="txt-long">vodiči</span></span></a><nav aria-label="Strani">{nav}</nav></div></div>
{hero}
<main class="wrap">
{body}
</main>
<footer><div class="foot-orn" aria-hidden="true"><span></span></div><div class="wrap">
<div>Neuradna stran za <strong>Path of Exile 2 · 1.0 · Conquerors of Wraeclast</strong>. Imena skillov, itemov in mehanik so v angleščini, kot v igri.</div>
<div>Viri: uradne <a href="https://pathofexile2.com/community/post/683" target="_blank" rel="noopener">1.0.0 patch notes</a>, <a href="https://poe2db.tw" target="_blank" rel="noopener">poe2db.tw</a> (CC BY-NC-SA 3.0), <a href="https://repoe-fork.github.io/poe2/" target="_blank" rel="noopener">RePoE</a>. Slike itemov in skillov so last Grinding Gear Games. Stran ni povezana z GGG.</div>
<div class="dim">Posodobljeno {datetime.now().strftime("%-d. %-m. %Y ob %H:%M")}</div>
</div></footer>
<script src="{base}assets/app.js?v={VERSION}" defer></script>
{scripts_html}
</body>
</html>
"""


def embers(n=18):
    """Deterministične iskre za veliko glavo (brez JS)."""
    out = []
    for i in range(n):
        x = (i * 37 + 11) % 100
        d = 7 + (i * 13) % 9
        dl = -((i * 29) % 17)
        sz = 2 + (i * 7) % 3
        out.append(f'<i style="--x:{x}%;--d:{d}s;--dl:{dl}s;--s:{sz}px"></i>')
    return '<div class="embers" aria-hidden="true">' + "".join(out) + "</div>"


def hero(eyebrow, title_html, lead_html, big=False, extra="", ico="", attr=""):
    """Glava strani. ico: URL ikone (npr. glavni skill builda), attr: str/dex/int za barvo."""
    cls = "hero" + (" big" if big else "") + (f" a-{attr}" if attr else "") + (" has-ico" if ico else "")
    sock = (f'<div class="socket xl">{icon(ico, "", 84)}</div>') if ico else ""
    fx = embers() if big else ""
    return (f'<header class="{cls}">{fx}<div class="wrap"><div class="hero-in">{sock}<div class="hero-tx">'
            f'<div class="eyebrow">{eyebrow}</div><h1>{title_html}</h1><p class="lead">{lead_html}</p>{extra}</div></div></div>'
            f'<div class="hero-orn" aria-hidden="true"><span></span></div></header>')
