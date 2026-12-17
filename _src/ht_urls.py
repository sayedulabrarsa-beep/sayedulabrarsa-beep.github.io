"""Health Tips article URLs: /health-tips/<slug>/ instead of /blog/<slug>/.

Most generators in _src/ still read and write blog/<slug>/index.html. This script
wraps them so they keep working:

  python3 _src/ht_urls.py restore   # FIRST: bring Health Tips pages back to blog/ for the generators
  ... run any generators ...
  python3 _src/ht_urls.py move      # LAST: move them to health-tips/, leave redirect pages at the
                                    # old /blog/ addresses, and rewrite links across the site

Both steps are safe to run repeatedly. Slugs come from _src/data/health_tips.json
(English page <slug> and Bangla page <slug>-bangla).
"""
import json, re, shutil, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
SITE = "https://sayedulabrar.site"
MARK = "<!-- ht-redirect -->"
SLUGS = json.loads((R / "_src/data/health_tips.json").read_text(encoding="utf-8"))["slugs"]
PAGES = [p for s in SLUGS for p in (s, s + "-bangla")]
TEXT_EXT = {".html", ".xml", ".json", ".txt", ".js", ".xsl", ".webmanifest"}
SKIP_DIRS = {".git", "_src", "node_modules"}


def is_stub(p):
    return p.exists() and MARK in p.read_text(encoding="utf-8")[:400]


def target_snippet(page):
    """Title and meta description of the real article, so the old /blog/ URL that Google still lists
    shows the real search snippet instead of a blank 'Moved' title."""
    f = R / "health-tips" / page / "index.html"
    if not f.exists():
        return None, None
    h = f.read_text(encoding="utf-8")
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    d = re.search(r'<meta name="description" content="(.*?)"', h, re.S)
    return (t.group(1).strip() if t else None), (d.group(1).strip() if d else None)


def stub(page):
    new = f"/health-tips/{page}/"
    bn = page.endswith("-bangla")
    t, d = target_snippet(page)
    title = t or ('নতুন ঠিকানায় সরানো হয়েছে' if bn else 'Moved to Health Tips')
    desc = f'<meta name="description" content="{d}">\n' if d else ""
    return f"""<!DOCTYPE html>
{MARK}
<html lang="{'bn' if bn else 'en'}"><head><meta charset="utf-8">
<title>{title}</title>
<meta name="robots" content="noindex,follow">
{desc}<link rel="canonical" href="{SITE}{new}">
<meta http-equiv="refresh" content="0; url={new}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<script>location.replace("{new}"+location.search+location.hash);</script>
</head><body style="font-family:sans-serif;padding:2rem">
<p>{'এই লেখাটি এখন হেলথ টিপস বিভাগে আছে:' if bn else 'This article has moved to Health Tips:'} <a href="{new}">{SITE}{new}</a></p>
</body></html>
"""


def text_files():
    for p in R.rglob("*"):
        if p.is_file() and p.suffix in TEXT_EXT and not (set(p.relative_to(R).parts) & SKIP_DIRS):
            yield p


def rewrite(to_new):
    # '/blog/<page>/' but not image folders like '/assets/img/blog/<page>/'
    alt = "|".join(re.escape(p) for p in sorted(PAGES, key=len, reverse=True))
    if to_new:
        rx = re.compile(r"(?<!img)/blog/(" + alt + r")(?=/|\")")
        rep = r"/health-tips/\1"
    else:
        rx = re.compile(r"/health-tips/(" + alt + r")(?=/|\")")
        rep = r"/blog/\1"
    n = 0
    for p in text_files():
        if p.name == "index.html" and p.parent.name in PAGES and p.parent.parent.name == "blog" and is_stub(p):
            continue
        s = p.read_text(encoding="utf-8", errors="strict") if p.stat().st_size < 30_000_000 else None
        if s is None:
            continue
        t = rx.sub(rep, s)
        if t != s:
            p.write_text(t, encoding="utf-8"); n += 1
    return n


def move():
    moved = 0
    for page in PAGES:
        old = R / "blog" / page / "index.html"
        new = R / "health-tips" / page / "index.html"
        if old.exists() and not is_stub(old):
            new.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(old, new); moved += 1
        if new.exists():
            old.parent.mkdir(parents=True, exist_ok=True)
            old.write_text(stub(page), encoding="utf-8")
    n = rewrite(True)
    print(f"ht_urls move: {moved} pages moved to /health-tips/, links rewritten in {n} files")


def restore():
    back = 0
    for page in PAGES:
        old = R / "blog" / page / "index.html"
        new = R / "health-tips" / page / "index.html"
        if new.exists() and (not old.exists() or is_stub(old)):
            old.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(new, old); back += 1
    n = rewrite(False)
    print(f"ht_urls restore: {back} pages back in blog/ for the generators, links reset in {n} files")


if __name__ == "__main__":
    {"move": move, "restore": restore}[sys.argv[1] if len(sys.argv) > 1 else "move"]()
