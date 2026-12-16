#!/usr/bin/env python3
"""Builds the Health Tips articles (English page + -bangla page each) from _src/health_content_*.py.

Pages keep the /blog/<slug>/ URL pattern like every article on the site, use the
how-do-medicines-work-in-the-body pages as the layout template, and are listed on /health-tips/
(add the slug to _src/data/health_tips.json, then run _src/health_tips.py).
References are listed as text only (no links), as Abrar asked on 30 Nov 2026.
Images: python3 _src/health_article_images.py (cover, key-takeaways picture, social card).
Run from the repo root:  python3 _src/health_articles.py
"""
import html, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "_src"))
B = "https://sayedulabrar.site"
TPL = "how-do-medicines-work-in-the-body"
esc = lambda x: html.escape(x, quote=True)
BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
MONTHS_BN = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

STYLE = ('<style id="ht-article-style">.article-content .faq details{border:1px solid var(--line);border-radius:12px;margin:10px 0;padding:14px 16px}'
         '.article-content .faq summary{font-weight:700;cursor:pointer;min-height:24px}.article-content .faq details p{margin:12px 0 0}'
         '.article-content .table-scroll{max-width:100%;overflow-x:auto;border-radius:12px;margin:18px 0 26px;border:1px solid var(--line)}'
         '.article-content .compare-table{width:100%;border-collapse:collapse;min-width:520px}.article-content .compare-table th,.article-content .compare-table td{padding:12px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}'
         '.article-content .compare-table th{background:#edf6f3;color:#173d43}.article-content .compare-table tr:last-child td{border-bottom:0}'
         '.article-content .story{background:#f7f1e6;border-left:5px solid #e98250;border-radius:14px;padding:18px 20px;margin:22px 0;color:#253238}'
         '.article-content .story h2{margin-top:0}'
         '.article-content .doctor-box{background:#fff4ef;border:2px solid #e98250;border-radius:16px;padding:18px 20px;margin:26px 0;color:#253238}'
         '.article-content .doctor-box h2{margin-top:0;color:#a2471c}.article-content .doctor-box li{margin:6px 0}'
         '.article-content .steps{counter-reset:s;list-style:none;padding-left:0}.article-content .steps li{counter-increment:s;position:relative;padding:4px 0 10px 46px}'
         '.article-content .steps li:before{content:counter(s);position:absolute;left:0;top:2px;width:32px;height:32px;border-radius:50%;background:#174f52;color:#fff;font-weight:700;display:grid;place-items:center}'
         '.article-content .references li{margin:6px 0}'
         'html[data-theme="dark"] .article-content .story,html[data-theme="dark"] .article-content .doctor-box{background:#1d2a2d;color:#e8efec}'
         'html[data-theme="dark"] .article-content .doctor-box h2{color:#f0a37c}'
         '.ht-player{position:relative;border-radius:16px;overflow:hidden;cursor:pointer;background:#f7f1e6}'
         '.ht-player video{width:100%;height:auto;display:block}'
         '.ht-play{position:absolute;inset:0;width:100%;border:0;background:rgba(23,79,82,.12);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;cursor:pointer;color:#fff;font:600 15px/1.2 Poppins,"Hind Siliguri",sans-serif;transition:opacity .25s}'
         '.ht-play span{width:74px;height:74px;border-radius:50%;background:#e98250;box-shadow:0 6px 22px rgba(0,0,0,.25);position:relative;animation:htpulse 1.8s ease-in-out infinite}'
         '.ht-play span:after{content:"";position:absolute;left:29px;top:22px;border-style:solid;border-width:15px 0 15px 24px;border-color:transparent transparent transparent #fff}'
         '.ht-play em{font-style:normal;background:rgba(23,79,82,.88);padding:6px 12px;border-radius:999px}'
         '.ht-anim.playing .ht-play{opacity:0}@keyframes htpulse{50%{transform:scale(1.08)}}@media (prefers-reduced-motion:reduce){.ht-play span{animation:none}}'
         '.ht-credit{display:block;margin-top:4px;font-size:.92em;opacity:.85}.ht-credit a{color:inherit}</style>'
         '<script>addEventListener("DOMContentLoaded",function(){document.querySelectorAll(".ht-anim").forEach(function(f){var v=f.querySelector("video");f.querySelector(".ht-player").addEventListener("click",function(){if(v.paused){v.play();f.classList.add("playing")}else{v.pause();f.classList.remove("playing")}})})})</script>')


def txt(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def table(label, head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-scroll" role="region" aria-label="{esc(label)}" tabindex="0"><table class="compare-table"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ul(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol_steps(items):
    return '<ol class="steps">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def fig(a, key, bn, hero=False):
    img = a["img"][key]
    src = f'/assets/img/health/{a["slug"]}/{img["file"]}{"-bn" if bn else ""}.webp?v={img.get("v", 1)}'
    alt = img["alt_bn" if bn else "alt"]
    cap = img["cap_bn" if bn else "cap"]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    tip = "বড় করে দেখতে ছবিতে চাপুন।" if bn else "Tap the image to view it full size."
    return (f'<figure class="hero-visual"><a href="{src}" target="_blank" rel="noopener" aria-label="{esc(tip)}">'
            f'<img src="{src}" alt="{esc(alt)}" width="1600" height="900" {load} decoding="async"></a>'
            f'<figcaption class="caption">{cap} {tip}</figcaption></figure>')


def illus_fig(a, it, bn):
    _, f, w, h, alt, alt_bn, cap, cap_bn = it[:8]
    poster = it[8] if len(it) > 8 else None
    d = f'/assets/img/health/{a["slug"]}/'
    a_txt = esc(alt_bn if bn else alt)
    credit = ('<span class="ht-credit">ছবি: <a href="/about/" rel="author">সাইয়্যেদুল আবরার</a> · <a href="/">sayedulabrar.site</a></span>' if bn else
              '<span class="ht-credit">Illustration: <a href="/about/" rel="author">Sayedul Abrar</a> · <a href="/">sayedulabrar.site</a></span>')
    if poster:  # thumbnail first; tap to play or pause the short silent loop
        lbl = "ভিডিও চালাতে চাপুন" if bn else "Tap to play the animation"
        return (f'<figure class="hero-visual ht-anim"><div class="ht-player">'
                f'<video src="{d}{f}.mp4?v=2" poster="{d}{poster}.webp?v=2" width="{w}" height="{h}" muted loop playsinline preload="none" aria-label="{a_txt}"></video>'
                f'<button type="button" class="ht-play" aria-label="{esc(lbl)}"><span aria-hidden="true"></span><em>{lbl}</em></button></div>'
                f'<figcaption class="caption">{cap_bn if bn else cap} {credit}</figcaption></figure>')
    src = f'{d}{f}.webp?v=2'
    tip = "বড় করে দেখতে ছবিতে চাপুন।" if bn else "Tap the image to view it full size."
    return (f'<figure class="hero-visual"><a href="{src}" target="_blank" rel="noopener" aria-label="{esc(tip)}">'
            f'<img src="{src}" alt="{a_txt}" width="{w}" height="{h}" loading="lazy" decoding="async"></a>'
            f'<figcaption class="caption">{cap_bn if bn else cap} {tip} {credit}</figcaption></figure>')


def body(a, L):
    bn = L == "bn"; c = a[L]
    out = [f'<div class="quick"><strong>{"সহজ উত্তর" if bn else "Quick answer"}:</strong> {c["quick"]}</div>']
    s_h, s_ps = c["story"]
    out.append(f'<div class="story"><h2>{s_h}</h2>' + "".join(f"<p>{p}</p>" for p in s_ps) + "</div>")
    from health_illus import ILLUS
    for i, (h, h_html) in enumerate(c["sections"]):
        out.append(f"<h2>{h}</h2>\n{h_html}")
        for it in ILLUS.get(a["slug"], []):
            if it[0] == i:
                out.append(illus_fig(a, it, bn))
    out.append(f'<div class="doctor-box"><h2>{"কখন ডাক্তারের কাছে যাবেন" if bn else "When to see a doctor"}</h2>'
               f'<p>{c["doctor_intro"]}</p>{ul(c["doctor"])}</div>')
    out.append(f'<h2>{"মূল কথা" if bn else "Key takeaways"}</h2>\n{fig(a, "takeaways", bn)}\n<div class="takeaways">{ul(c["takeaways"])}</div>')
    out.append(f'<h2>{"সাধারণ প্রশ্নোত্তর" if bn else "Frequently asked questions"}</h2>')
    out.append('<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{x}</p></details>" for q, x in c["faq"]) + "</div>")
    h = "সূত্র" if bn else "References"
    note = ("<p><strong>সম্পাদকীয় নোট:</strong> এই লেখা নিচের সংস্থাগুলোর প্রকাশিত নির্দেশনার ভিত্তিতে সহজ ভাষায় লেখা। নির্দেশনা সময়ের সঙ্গে বদলাতে পারে; সর্বশেষ তথ্যের জন্য সংস্থাগুলোর অফিসিয়াল প্রকাশনা দেখুন।</p>" if bn else
            "<p><strong>Editorial note:</strong> This article explains, in simple words, the published guidance of the organisations below. Guidance can change, so check their official publications for the latest version.</p>")
    out.append(f'<section class="references"><h2>{h}</h2><ol>' + "".join(f"<li>{r}</li>" for r in c["refs"]) + f"</ol>{note}</section>")
    return "\n".join(out)


def related(a, L, all_articles):
    bn = L == "bn"
    others = [x for x in all_articles if x["slug"] != a["slug"]]
    pick = [x for x in others if x["slug"] in a.get("related", [])] or others[:4]
    cards = "".join(f'<a class="related-card" href="/blog/{x["slug"]}{"-bangla" if bn else ""}/"><strong>{x[L]["short"]}</strong><span>{x[L]["card"]}</span></a>' for x in pick[:4])
    return f'<section class="related"><h2>{"আরও পড়ুন" if bn else "Continue learning"}</h2><div class="related-track">{cards}</div></section>'


def build(a, L, all_articles):
    bn = L == "bn"; c = a[L]; slug = a["slug"]
    en_url, bn_url = f"/blog/{slug}/", f"/blog/{slug}-bangla/"
    url = bn_url if bn else en_url; full = B + url
    y, mo, d = (int(x) for x in a["date"].split("-"))
    date_txt = f"{str(d).translate(BN_DIGITS)} {MONTHS_BN[mo-1]} {str(y).translate(BN_DIGITS)}" if bn else f"{d} {MONTHS_EN[mo-1]} {y}"
    tpl = (R / "blog" / (TPL + ("-bangla" if bn else "")) / "index.html").read_text(encoding="utf-8")
    i0 = tpl.index('<main id="main">'); z = tpl.index("</article>")
    head, tail = tpl[:i0], tpl[z:]
    author = re.search(r'<section class="author-card".*?</section>', tpl, re.S).group(0)
    base = f'{B}/assets/img/health/{slug}/'
    _cv = "?v=2" if a["img"]["cover"].get("photo") else ""
    cover = f'{base}{a["img"]["cover"]["file"]}{"-bn" if bn else ""}.webp{_cv}'
    social = f'{base}{slug}-social{"-bn" if bn else ""}.jpg{_cv}'
    head = re.sub(r"<title>.*?</title>", f"<title>{html.escape(c['title'])} | Sayedul Abrar</title>", head, count=1, flags=re.S)

    def meta(attr, name, val):
        nonlocal head
        pat = rf'(<meta {attr}="{re.escape(name)}" content=")[^"]*(")'
        assert re.search(pat, head), name
        head = re.sub(pat, lambda x: x.group(1) + esc(val) + x.group(2), head, count=1)
    meta("name", "description", c["desc"]); meta("name", "keywords", c["kw"])
    meta("property", "article:published_time", a["date"]); meta("property", "article:modified_time", a["date"])
    meta("property", "og:title", c["short"]); meta("property", "og:description", c["desc"]); meta("property", "og:url", full)
    meta("property", "og:image", social); meta("property", "og:image:alt", c["img_alt_social"] if "img_alt_social" in c else c["short"])
    meta("property", "og:image:width", "1200"); meta("property", "og:image:height", "630")
    meta("name", "twitter:title", c["short"]); meta("name", "twitter:description", c["desc"]); meta("name", "twitter:image", social); meta("name", "twitter:image:alt", c["short"])
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{full}">', head, count=1)
    head = re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*"><link rel="alternate" hreflang="bn" href="[^"]*"><link rel="alternate" hreflang="x-default" href="[^"]*">',
                  f'<link rel="alternate" hreflang="en" href="{B}{en_url}"><link rel="alternate" hreflang="bn" href="{B}{bn_url}"><link rel="alternate" hreflang="x-default" href="{B}{en_url}">', head, count=1)
    # Health Tips is the current section in the menu
    head = head.replace('<a href="/blog/" aria-current="page">', '<a href="/blog/">').replace('<a href="/health-tips/">', '<a href="/health-tips/" aria-current="page">', 1)
    main_html = body(a, L)
    imgs = [cover, f'{base}{a["img"]["takeaways"]["file"]}{"-bn" if bn else ""}.webp']
    from health_illus import ILLUS
    imgs += [f'{base}{it[8] if len(it) > 8 else it[1]}.webp' for it in ILLUS.get(slug, [])]
    blog = {"@context": "https://schema.org", "@type": "BlogPosting", "@id": full + "#article", "headline": c["short"], "alternativeHeadline": c["h1"],
            "description": c["desc"], "inLanguage": "bn-BD" if bn else "en-BD", "articleSection": "Health Tips", "datePublished": a["date"], "dateModified": a["date"],
            "image": imgs, "thumbnailUrl": cover,
            "author": {"@type": "Person", "@id": B + "/#person", "name": "Sayedul Abrar", "url": B + "/about/", "jobTitle": "Pharmacist"},
            "publisher": {"@type": "Person", "@id": B + "/#person", "name": "Sayedul Abrar", "url": B + "/"},
            "mainEntityOfPage": {"@type": "WebPage", "@id": full}, "keywords": c["kw"], "isAccessibleForFree": True,
            "isPartOf": {"@type": "CollectionPage", "@id": B + "/health-tips/#page", "name": "Health Tips", "url": B + "/health-tips/"},
            "about": [{"@type": "MedicalCondition", "name": a["about"]}],
            "wordCount": len(txt(main_html).split())}
    if bn: blog["translationOfWork"] = {"@id": B + en_url + "#article"}
    else: blog["workTranslation"] = {"@id": B + bn_url + "#article"}
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "bn-BD" if bn else "en-BD",
             "mainEntity": [{"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(x)}} for q, x in c["faq"]]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": "Health Tips", "item": B + "/health-tips/"},
        {"@type": "ListItem", "position": 3, "name": c["short"], "item": full}]}
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>', head, re.S)
    assert len(lds) >= 2, len(lds)
    j = lambda dd: '<script type="application/ld+json">' + json.dumps(dd, ensure_ascii=False, separators=(",", ":")) + "</script>"
    head = head.replace(lds[0], j(blog) + j(faqld) + j(crumbs), 1)
    for extra in lds[1:]: head = head.replace(extra, "", 1)
    head = head.replace("</head>", STYLE + "</head>", 1)
    sw = ('<nav class="lang-switch" aria-label="Language">'
          f'<a{"" if bn else " class=\"active\""} href="{en_url}" lang="en">English</a><a{" class=\"active\"" if bn else ""} href="{bn_url}" lang="bn">বাংলা</a></nav>')
    by = (f'লিখেছেন <a href="/about/" rel="author">সাইয়্যেদুল আবরার</a>, ফার্মাসিস্ট · প্রকাশিত <time datetime="{a["date"]}">{date_txt}</time>' if bn else
          f'By <a href="/about/" rel="author">Sayedul Abrar</a>, pharmacist · Published <time datetime="{a["date"]}">{date_txt}</time>')
    mins = str(a["mins"]).translate(BN_DIGITS) if bn else str(a["mins"])
    eyebrow = f'HEALTH TIPS · {c["tag"]} · {mins} {"মিনিটে পড়ুন" if bn else "MIN READ"}'
    disc = ('<div class="disclaimer"><strong>শিক্ষামূলক সতর্কতা:</strong> এই লেখাটি সাধারণ সচেতনতার জন্য, ব্যক্তিগত চিকিৎসা পরামর্শ নয়। কোনো ওষুধ শুরু, বন্ধ বা ডোজ বদলানোর আগে রেজিস্টার্ড ডাক্তার বা ফার্মাসিস্টের পরামর্শ নিন। জরুরি অবস্থায় দেরি না করে নিকটস্থ হাসপাতালে যান।</div>' if bn else
            '<div class="disclaimer"><strong>Educational disclaimer:</strong> This article is for general awareness and is not personal medical advice. Ask a registered doctor or pharmacist before starting, stopping or changing any medicine. In an emergency, go to the nearest hospital without delay.</div>')
    main = (f'<main id="main"><section class="page-head"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{c["h1"]}</h1><p>{c["lead"]}</p></div></section>'
            f'<section class="wrap"><article class="article-content">\n{sw}\n{fig(a, "cover", bn, hero=True)}\n<p class="byline-seo">{by}</p>\n'
            f'{main_html}\n{disc}\n{author}\n{related(a, L, all_articles)}\n')
    out = head + main + tail
    for part in (head, tail):
        assert TPL not in part, "template slug leaked: " + part[part.index(TPL)-200:part.index(TPL)+50]
    out = re.sub(r"/assets/blog-related\.js\?v=[^\"]*", "/assets/blog-related.js?v=ae13-20261130", out)
    dd = R / "blog" / (slug + ("-bangla" if bn else "")); dd.mkdir(exist_ok=True)
    (dd / "index.html").write_text(out, encoding="utf-8")
    return blog["wordCount"]


def load_all():
    arts = []
    for p in sorted((R / "_src").glob("health_content_*.py")):
        ns = {}
        exec(compile(p.read_text(encoding="utf-8"), str(p), "exec"), ns)
        arts += ns["ARTICLES"]
    return arts


if __name__ == "__main__":
    arts = load_all()
    only = set(sys.argv[1:])
    for a in arts:
        if only and a["slug"] not in only: continue
        w = [build(a, L, arts) for L in ("en", "bn")]
        print(a["slug"], "words en/bn:", w)
