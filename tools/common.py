"""Skupne funkcije: prenos s predpomnilnikom (curl), pretvorba HTML v besedilo, poti."""
import html
import json
import os
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "cache"
DATA = ROOT / "data"
CONTENT = ROOT / "content"
DOCS = ROOT / "docs"

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

_last = [0.0]


def fetch(url, dest, force=False, delay=1.2, binary=False):
    """Prenese URL v datoteko dest (če še ne obstaja) in vrne vsebino."""
    dest = Path(dest)
    if dest.exists() and dest.stat().st_size > 0 and not force:
        return dest.read_bytes() if binary else dest.read_text(encoding="utf-8", errors="replace")
    dest.parent.mkdir(parents=True, exist_ok=True)
    wait = delay - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    tmp = dest.with_suffix(dest.suffix + ".part")
    r = subprocess.run(["curl", "-sL", "--max-time", "90", "-A", UA, "-o", str(tmp),
                        "-w", "%{http_code}", url], capture_output=True, text=True)
    _last[0] = time.time()
    code = r.stdout.strip()
    if code != "200" or not tmp.exists():
        if tmp.exists():
            tmp.unlink()
        raise RuntimeError(f"{url} -> HTTP {code}")
    tmp.rename(dest)
    return dest.read_bytes() if binary else dest.read_text(encoding="utf-8", errors="replace")


def strip_tags(s):
    s = re.sub(r"<script.*?</script>", "", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", "", s, flags=re.S)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = s.replace("—", "–")
    s = re.sub(r"[ \t\xa0]+", " ", s)
    return s.strip()


def lines_of(s):
    """HTML odsek -> seznam vrstic besedila (po blokovnih elementih)."""
    s = re.sub(r"<script.*?</script>", "", s, flags=re.S)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</(div|tr|li|p|h\d|td|th)>", "\n", s)
    t = html.unescape(re.sub(r"<[^>]+>", "", s)).replace("—", "–")
    out = []
    for ln in t.split("\n"):
        ln = re.sub(r"[ \t\xa0]+", " ", ln).strip()
        if ln:
            out.append(ln)
    return out


def slug(s):
    s = s.lower().replace("'", "").replace("’", "")
    s = re.sub(r"[^a-z0-9čšž]+", "-", s)
    return s.strip("-")


def load(path, default=None):
    p = Path(path)
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8"))


def save(path, obj, indent=1):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=indent), encoding="utf-8")
