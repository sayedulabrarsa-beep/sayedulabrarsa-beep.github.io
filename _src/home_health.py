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
    items = []
    for sl in slugs:
        p = R / "blog" / sl / "index.html"
        if not p.exists(): continue
        s = p.read_text(encoding="utf-8")
        if re.search(r'name="robots" content="noindex', s): continue
        title = re.sub(r"\s*\|\s*Sayedul Abrar\s*$", "", meta(s, "property", "og:title"))
        img = meta(s, "property", "og:image").replace(SITE, "")
        alt = meta(s, "property", "og:image:alt") or title
        rd = re.search(r"(\d+(?:[–-]\d+)?)\s*MIN", s, re.I)
        dt = re.search(r'"datePublished":\s*"([^"]+)"', s)
        items.append((dt.group(1) if dt else "", sl, title, img, alt, rd.group(1) if rd else ""))
    items.sort(key=lambda x: x[0], reverse=True)   # newest first (stable for equal dates)
    e = html.escape
    cards = []
    for k, (dt, sl, title, img, alt, rd) in enumerate(items):
        on = " is-active" if k == 0 else ""
        meta_txt = (rd + " min read · " if rd else "") + "English + বাংলা"
        link = f"/blog/{sl}/"
        lazy = 'loading="lazy" ' if k > 4 else ""
        cards.append((f'<a class="hh-slide{on}" href="{link}" aria-label="{e(title, quote=True)}"><img src="{e(img)}" alt="{e(alt, quote=True)}" width="1200" height="630" {lazy}decoding="async">'
                      f'<span class="hh-shade" aria-hidden="true"></span><span class="hh-rowtitle" aria-hidden="true">{e(title)}</span><span class="hh-go" aria-hidden="true">↗</span></a>',
                      f'<a class="hh-cap{on}" href="{link}" tabindex="-1"><span class="hh-tag">HEALTH TIPS</span><strong>{e(title)}</strong>'
                      f'<span class="hh-meta">{meta_txt} · Read article ↗</span></a>'))
    arrow = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path d="%s" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    sec = (START + '\n  <section class="hh-section" aria-labelledby="hh-title">\n    <svg class="hh-wave" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M0 0H1440V30C1200 78 960 80 720 48 480 16 240 18 0 62Z"/></svg>\n'
           '    <div class="hh-head"><div><p class="hh-script">Simple health advice for families</p>'
           '<h2 id="hh-title">Featured from Health Tips</h2></div><div class="hh-side"><p class="rot" data-rot="Danger signs, in plain words|Home care that makes sense|When to see a doctor|Careful guides for every family">Danger signs, in plain words</p>'
           '<a href="/health-tips/">Explore all Health Tips ↗</a></div></div>\n'
           '    <div class="hh-fan" style="--n:10" role="group" aria-label="Featured Health Tips articles. Hover, focus or tap a card to expand it.">' + "".join(c[0] for c in cards) + '</div>\n'
           '    <div class="hh-bar"><button class="hh-nav hh-prev" type="button" aria-label="Previous articles">' + arrow % "M15 5l-7 7 7 7" + '</button>'
           '<div class="hh-caps" aria-live="polite">' + "".join(c[1] for c in cards) + '</div>'
           '<button class="hh-nav hh-next" type="button" aria-label="Next articles">' + arrow % "M9 5l7 7-7 7" + '</button></div>\n'
           '    <div class="hh-pager" aria-hidden="true"><span class="hh-dots"></span><span class="hh-count"></span></div>\n'
           '    <script src="/assets/home-health.js?v=2" defer></script>\n  </section>\n  ' + END)
    p = R / "index.html"; h = p.read_text(encoding="utf-8")
    if START in h:
        h = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: sec, h, flags=re.S)
    else:
        h = h.replace("<!--stacks:end-->", "<!--stacks:end-->\n\n  " + sec, 1)
    if "home-health.css" not in h:
        h = h.replace('<link rel="stylesheet" href="/assets/home-theme.css', '<link rel="stylesheet" href="/assets/home-health.css?v=6">\n<link rel="stylesheet" href="/assets/home-theme.css', 1)
    p.write_text(h, encoding="utf-8")
    print("home health cards:", len(cards))
main()
