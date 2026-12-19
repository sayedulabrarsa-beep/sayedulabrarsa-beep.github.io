"""Keeps the Health Tips section in sync.

Articles listed in _src/data/health_tips.json keep their /blog/ URLs, but:
  - their cards are removed from the Pharma Blog grid (blog/index.html), which also removes them
    from the Pharma Blog ring, article board and library (all built from that grid),
  - they are removed from the Pharma Blog's Blog JSON-LD,
  - their cards are listed on /health-tips/ (between <!--HT-CARDS--> markers), with ItemList schema.
Articles still marked noindex (not yet released) are skipped and picked up after release.
Run after apply_editorial_calendar.py, blog_stacks.py and seo_feeds.py. Safe to re-run.
"""
import html, json, re
from pathlib import Path

R = Path(__file__).resolve().parents[1]
SITE = "https://sayedulabrar.site"
CARD_RE = re.compile(r'<article class="pb-feature-card.*?</article>', re.S)


def slug_of(card):
    m = re.search(r'href="/blog/([^/"#]+)/"', card)
    return m.group(1) if m else None


def meta(s, attr, name):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(name)), s)
    return html.unescape(m.group(1)) if m else ""


def released(slug):
    p = R / "blog" / slug / "index.html"
    if not p.exists():
        return False
    s = p.read_text(encoding="utf-8")
    return not re.search(r'name="robots" content="noindex', s)


def published(slug):
    """Publish date (YYYY-MM-DD) from the article's own JSON-LD, used to show the newest articles first."""
    for base in ("blog", "health-tips"):
        p = R / base / slug / "index.html"
        if p.exists():
            m = re.search(r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})', p.read_text(encoding="utf-8"))
            if m:
                return m.group(1)
    return ""


def build_card(slug):
    """Card in the Pharma Blog card format, made from the article's own metadata."""
    s = (R / "blog" / slug / "index.html").read_text(encoding="utf-8")
    title = re.sub(r"\s*\|\s*Sayedul Abrar\s*$", "", meta(s, "property", "og:title")) or slug
    desc = meta(s, "name", "description")
    img = meta(s, "property", "og:image").replace(SITE, "")
    alt = meta(s, "property", "og:image:alt") or title
    eb = re.search(r'class="eyebrow">(.*?)</p>', s, re.S)
    parts = [x.strip() for x in re.sub(r"<[^>]+>", "", eb.group(1)).split("·")] if eb else []
    rd = re.search(r"(\d+(?:[–-]\d+)?)\s*MIN", " ".join(parts), re.I)
    tag = next((x for x in parts[1:] if "MIN" not in x.upper()), "Health tips").upper()
    bn = ""
    bp = R / "blog" / (slug + "-bangla") / "index.html"
    if bp.exists():
        b = bp.read_text(encoding="utf-8")
        bt = re.sub(r"\s*\|\s*Sayedul Abrar\s*$", "", meta(b, "property", "og:title"))
        bd = meta(b, "name", "description")
        bn = (f'<p class="pb-bangla" lang="bn">{html.escape(bd)}</p>' if bd else "") + \
             f'<a class="pb-bangla-link" lang="bn" href="/blog/{slug}-bangla/">বাংলায় পড়ুন ↗</a>'
        bt_attr = f' data-bn-title="{html.escape(bt, quote=True)}"' if bt else ""
    else:
        bt_attr = ""
    e = html.escape
    return (f'<article class="pb-feature-card" data-topics="health tips"{bt_attr}>'
            f'<a href="/blog/{slug}/" class="pb-card-image"><img src="{e(img)}" alt="{e(alt, quote=True)}" width="1200" height="630" loading="lazy" decoding="async">'
            f'<span class="pb-image-label">HEALTH TIPS</span></a>'
            f'<div class="pb-card-copy"><p class="pb-card-meta">{e(tag)} <span>·</span> {(rd.group(1) + " MIN READ") if rd else "EASY READ"}</p>'
            f'<h3><a href="/blog/{slug}/">{e(title)}</a></h3><p>{e(desc)}</p>{bn}'
            f'<a class="pb-read-link" href="/blog/{slug}/">Read in English ↗</a></div></article>')


def main():
    slugs = json.loads((R / "_src/data/health_tips.json").read_text(encoding="utf-8"))["slugs"]
    blog_p, ht_p = R / "blog/index.html", R / "health-tips/index.html"
    blog, ht = blog_p.read_text(encoding="utf-8"), ht_p.read_text(encoding="utf-8")

    known = {}
    for c in CARD_RE.findall(ht):
        if slug_of(c):
            known[slug_of(c)] = c
    # Pharma Blog: take out every listed article (released or not)
    for c in CARD_RE.findall(blog):
        sl = slug_of(c)
        if sl in slugs:
            known.setdefault(sl, c)
            blog = blog.replace(c, "", 1)
    left = len(CARD_RE.findall(blog))
    blog = re.sub(r'(id="pb-card-count" role="status">)\d+ articles', lambda m: m.group(1) + str(left) + " articles", blog)

    def strip_jsonld(m):
        d = json.loads(m.group(2))
        d["blogPost"] = [p for p in d.get("blogPost", []) if not any(f"/blog/{s}/" in p.get("url", "") or f"/blog/{s}-bangla/" in p.get("url", "") for s in slugs)]
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)
    blog = re.sub(r'(<script type="application/ld\+json" id="blog-jsonld">)(.*?)(</script>)', strip_jsonld, blog, flags=re.S)
    blog_p.write_text(blog, encoding="utf-8")

    # Health Tips: listed order, released only
    live = [s for s in slugs if released(s)]
    cards = []
    for s in live:
        c = known.get(s) or build_card(s)
        c = re.sub(r'(<span class="pb-image-label">)[^<]*(</span>)', r"\1HEALTH TIPS\2", c, count=1)
        dp = published(s)
        if dp:
            c = re.sub(r' data-published="[^"]*"', "", c, count=1)
            c = re.sub(r'<article class="(pb-feature-card[^"]*)"', lambda m: '<article class="%s" data-published="%s"' % (m.group(1), dp), c, count=1)
        cards.append(c)
    n = len(cards)
    ht = re.sub(r"<!--HT-CARDS-->.*?<!--/HT-CARDS-->", lambda m: "<!--HT-CARDS-->" + "".join(cards) + "<!--/HT-CARDS-->", ht, flags=re.S)
    ht = re.sub(r"(<!--HT-N-->)\d+(<!--/HT-N-->)", lambda m: m.group(1) + str(n) + m.group(2), ht)
    ht = re.sub(r"(<!--HT-N2-->)\d+(<!--/HT-N2-->)", lambda m: m.group(1) + str(n) + m.group(2), ht)

    def fix_ld(m):
        if '"ItemList"' not in m.group(2):
            return m.group(0)
        d = json.loads(m.group(2))
        for g in d.get("@graph", []):
            if g.get("@type") == "ItemList":
                g["itemListElement"] = [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/blog/{s}/"} for i, s in enumerate(live)]
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)
    ht = re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)', fix_ld, ht, flags=re.S)
    ht_p.write_text(ht, encoding="utf-8")
    print(f"health tips: {n} articles listed; pharma blog grid: {left} cards")


if __name__ == "__main__":
    main()
