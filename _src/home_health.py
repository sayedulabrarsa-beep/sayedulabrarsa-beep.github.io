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

def main():
    slugs = json.loads((R / "_src/data/health_tips.json").read_text(encoding="utf-8"))["slugs"]
    cards = []
    for sl in slugs:
        p = R / "blog" / sl / "index.html"
        if not p.exists(): continue
        s = p.read_text(encoding="utf-8")
        if re.search(r'name="robots" content="noindex', s): continue
        title = re.sub(r"\s*\|\s*Sayedul Abrar\s*$", "", meta(s, "property", "og:title"))
        img = meta(s, "property", "og:image").replace(SITE, "")
        alt = meta(s, "property", "og:image:alt") or title
        rd = re.search(r"(\d+(?:[–-]\d+)?)\s*MIN", s, re.I)
        e = html.escape
        on = " is-active" if len(cards) == 1 else ""
        meta_txt = (rd.group(1) + " min read · " if rd else "") + "English + বাংলা"
        link = f"/blog/{sl}/"
        cards.append((f'<a class="hh-slide{on}" href="{link}" aria-label="{e(title, quote=True)}"><img src="{e(img)}" alt="{e(alt, quote=True)}" width="1200" height="630" loading="lazy" decoding="async">'
                      f'<span class="hh-shade" aria-hidden="true"></span><span class="hh-rowtitle" aria-hidden="true">{e(title)}</span><span class="hh-go" aria-hidden="true">↗</span></a>',
                      f'<a class="hh-cap{on}" href="{link}" tabindex="-1"><span class="hh-tag">HEALTH TIPS</span><strong>{e(title)}</strong>'
                      f'<span class="hh-meta">{meta_txt} · Read article ↗</span></a>'))
        if len(cards) == 6: break
    sec = (START + '\n  <section class="hh-section" aria-labelledby="hh-title">\n    <div class="hh-head"><div><p class="hh-script">Simple health advice for families</p>'
           '<h2 id="hh-title">Featured from Health Tips</h2></div><div class="hh-side"><p>Clear, careful health guides for everyday readers: danger signs, home care and when to see a doctor. Different from my Pharma Blog.</p>'
           '<a href="/health-tips/">Explore all Health Tips ↗</a></div></div>\n    <div class="hh-fan" style="--n:%d" role="group" aria-label="Featured Health Tips articles. Hover, focus or tap a card to expand it.">' % len(cards) + "".join(c[0] for c in cards) + '</div>\n    <div class="hh-caps" aria-live="polite">' + "".join(c[1] for c in cards) + '</div>\n    <script src="/assets/home-health.js?v=1" defer></script>\n  </section>\n  ' + END)
    p = R / "index.html"; h = p.read_text(encoding="utf-8")
    if START in h:
        h = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: sec, h, flags=re.S)
    else:
        h = h.replace("<!--stacks:end-->", "<!--stacks:end-->\n\n  " + sec, 1)
    if "home-health.css" not in h:
        h = h.replace('<link rel="stylesheet" href="/assets/home-theme.css', '<link rel="stylesheet" href="/assets/home-health.css?v=3">\n<link rel="stylesheet" href="/assets/home-theme.css', 1)
    p.write_text(h, encoding="utf-8")
    print("home health cards:", len(cards))
main()
