"""Homepage 'Featured from Health Tips' section (after the Pharma Blog stacks).
Reads the released Health Tips listed in _src/data/health_tips.json. Safe to re-run."""
import html, json, re
from pathlib import Path
R = Path(__file__).resolve().parents[1]
SITE = "https://sayedulabrar.site"
START, END = "<!--ht-home:start-->", "<!--ht-home:end-->"

def meta(s, a, n):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (a, re.escape(n)), s)
    return html.unescape(m.group(1)) if m else ""

def article(sl):
    p = R / "blog" / sl / "index.html"
    if not p.exists(): return None
    s = p.read_text(encoding="utf-8")
    if re.search(r'name="robots" content="noindex', s): return None
    t = re.sub(r"\s*\|\s*Sayedul Abrar\s*$", "", meta(s, "property", "og:title"))
    rd = re.search(r"(\d+(?:[–-]\d+)?)\s*MIN", s, re.I)
    a = {"title": t, "desc": meta(s, "property", "og:description") or meta(s, "name", "description"),
         "img": meta(s, "property", "og:image").replace(SITE, ""), "alt": meta(s, "property", "og:image:alt") or t,
         "min": rd.group(1) if rd else "", "en": f"/blog/{sl}/", "bn": "", "bn_title": ""}
    b = R / "blog" / (sl + "-bangla") / "index.html"
    if b.exists():
        a["bn"] = f"/blog/{sl}-bangla/"
        a["bn_title"] = re.sub(r"\s*\|\s*.*$", "", meta(b.read_text(encoding="utf-8"), "property", "og:title"))
    return a

def metaline(a):
    return ((a["min"] + " min read · ") if a["min"] else "") + ("English + বাংলা" if a["bn"] else "English")

def img(a):
    e = html.escape
    return f'<img src="{e(a["img"])}" alt="{e(a["alt"], quote=True)}" width="1200" height="630" loading="lazy" decoding="async">'

def main():
    e = html.escape
    slugs = json.loads((R / "_src/data/health_tips.json").read_text(encoding="utf-8"))["slugs"]
    arts = []
    for sl in slugs:
        a = article(sl)
        if a: arts.append(a)
        if len(arts) == 6: break
    # Spotlight layout: the first article large (English + Bangla buttons), the next five as a list
    L, rest = arts[0], arts[1:]
    bn_btn = f'<a class="hh-btn hh-btn-alt" lang="bn" href="{L["bn"]}">বাংলায় পড়ুন</a>' if L["bn"] else ""
    bn_t = f'<p class="hh-bn" lang="bn">{e(L["bn_title"])}</p>' if L["bn_title"] else ""
    lead = (f'<article class="hh-lead"><a class="hh-lead-pic" href="{L["en"]}" tabindex="-1" aria-hidden="true">{img(L)}</a>'
            f'<div class="hh-lead-copy"><p class="hh-meta"><span class="hh-pill">Featured</span>{metaline(L)}</p>'
            f'<h3><a href="{L["en"]}">{e(L["title"])}</a></h3>{bn_t}<p class="hh-desc">{e(L["desc"])}</p>'
            f'<div class="hh-actions"><a class="hh-btn" href="{L["en"]}">Read in English</a>{bn_btn}</div></div></article>')
    rows = "".join(f'<li><a class="hh-row" href="{a["en"]}">{img(a)}<span><h3>{e(a["title"])}</h3><span class="hh-meta">{metaline(a)}</span></span></a></li>' for a in rest)
    sec = (START + '\n  <section class="hh-section" aria-labelledby="hh-title"><div class="hh-wrap">\n    <div class="hh-head"><div><p class="hh-script">Simple health advice for families</p>'
           '<h2 id="hh-title">Featured from Health Tips</h2></div><div class="hh-side"><p>Clear, careful health guides for everyday readers: danger signs, home care and when to see a doctor. Different from my Pharma Blog.</p>'
           '<a class="hh-all" href="/health-tips/">Explore all Health Tips <span aria-hidden="true">→</span></a></div></div>\n    <div class="hh-body">' + lead + '<ol class="hh-list">' + rows + "</ol></div>\n  </div></section>\n  " + END)
    p = R / "index.html"; h = p.read_text(encoding="utf-8")
    if START in h:
        h = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: sec, h, flags=re.S)
    else:
        h = h.replace("<!--stacks:end-->", "<!--stacks:end-->\n\n  " + sec, 1)
    if "home-health.css" not in h:
        h = h.replace('<link rel="stylesheet" href="/assets/home-theme.css', '<link rel="stylesheet" href="/assets/home-health.css?v=3">\n<link rel="stylesheet" href="/assets/home-theme.css', 1)
    p.write_text(h, encoding="utf-8")
    print("home health cards:", len(arts))
main()
