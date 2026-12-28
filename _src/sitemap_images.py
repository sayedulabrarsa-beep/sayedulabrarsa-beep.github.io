#!/usr/bin/env python3
"""Keeps sitemap lastmod dates aligned with page modification metadata and adds content images.
Optional --sync-lastmod mode uses article:modified_time first, then Schema.org dateModified; only moves lastmod forward.
Pass canonical URLs to scope the update, and add --lastmod-only to skip image changes.
Default runs preserve the existing image-only workflow behaviour.
Keeps existing image entries, never removes anything, and skips logos, favicons, the author photo and srcset copies."""
import re, html, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://sayedulabrar.site"
SKIP = re.compile(r"(logo|favicon|icon-|badge|/icons/|-w\d+\.|\.svg$)", re.I)
path = R / "sitemap.xml"
sm = path.read_text(encoding="utf-8")
added = pages = updated_lastmod = 0

def page_file(url):
    rel = url[len(SITE):].strip("/")
    f = R / rel / "index.html" if rel else R / "index.html"
    return f if f.exists() else None

def page_modified(s):
    m = re.search(r'<meta\s+property="article:modified_time"\s+content="(\d{4}-\d{2}-\d{2})"', s)
    if not m:
        m = re.search(r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})"', s)
    return m.group(1) if m else None


def fix(m):
    global added, pages, updated_lastmod
    block = m.group(0)
    loc = re.search(r"<loc>([^<]+)</loc>", block).group(1)
    f = page_file(loc)
    if not f:
        return block
    s = f.read_text(encoding="utf-8")
    if 'name="robots" content="noindex' in s or 'http-equiv="refresh"' in s:
        return block
    sync_lastmod = "--sync-lastmod" in sys.argv
    lastmod_only = "--lastmod-only" in sys.argv
    lastmod_urls = {arg for arg in sys.argv[1:] if not arg.startswith("--")}
    if sync_lastmod and (not lastmod_urls or loc in lastmod_urls):
        modified = page_modified(s)
        current = re.search(r"<lastmod>(\d{4}-\d{2}-\d{2})</lastmod>", block)
        if modified and (not current or modified > current.group(1)):
            if current:
                block = block[:current.start(1)] + modified + block[current.end(1):]
            else:
                block = block.replace("</loc>", f"</loc><lastmod>{modified}</lastmod>", 1)
            updated_lastmod += 1
    if lastmod_only:
        return block
    have = set(re.findall(r"<image:loc>([^<]+)</image:loc>", block))
    new = []
    for tag in re.findall(r"<img\b[^>]*>", s):
        src = re.search(r'\ssrc="([^"]+)"', tag)
        if not src:
            continue
        u = src.group(1).split("?")[0]
        if not u.startswith("/assets/img/") or SKIP.search(u) or u.endswith("sayedul-abrar.jpg"):
            continue
        if loc == SITE + "/" and u.startswith("/assets/img/blog/"):
            continue
        full = SITE + u
        if full in have or not (R / u.lstrip("/")).exists():
            continue
        have.add(full)
        alt = re.search(r'\salt="([^"]*)"', tag)
        title = html.unescape(alt.group(1)).strip() if alt else ""
        new.append(f"<image:image><image:loc>{html.escape(full, quote=False)}</image:loc>" + (f"<image:title>{html.escape(title, quote=False)}</image:title>" if title else "") + "</image:image>")
    if not new:
        return block
    added += len(new); pages += 1
    return block.replace("</url>", "".join(new) + "</url>", 1)

sm = re.sub(r"<url>.*?</url>", fix, sm, flags=re.S)
path.write_text(sm, encoding="utf-8")
print(f"sitemap: updated {updated_lastmod} lastmod dates; added {added} image entries on {pages} pages")
