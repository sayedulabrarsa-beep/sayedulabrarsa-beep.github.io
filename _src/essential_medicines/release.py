"""One-off release helper for the Essential Medicines pair: sitemap entries, Pharma Blog card, articles.json. Does not touch any other article."""
import re, html, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]; SITE="https://sayedulabrar.site"; slug="essential-medicines-who-list-bangladesh"; D="2026-12-19"
sm = (R/"sitemap.xml").read_text()
for s,rel in ((slug,""),(slug+"-bangla","")):
    url=f"{SITE}/blog/{s}/"
    if f"<loc>{url}</loc>" in sm: continue
    src=(R/f"blog/{s}/index.html").read_text()
    og=re.search(r'<meta property="og:image:secure_url" content="([^"]+)"',src).group(1)
    alt=re.search(r'<meta property="og:image:alt" content="([^"]*)"',src).group(1)
    b=f'<url><loc>{url}</loc><lastmod>{D}</lastmod><image:image><image:loc>{og}</image:loc><image:title>{alt}</image:title></image:image>'
    m=re.search(r'<img src="(/assets/img/blog/essential-medicines/[^"?]+)[^"]*" alt="([^"]*)"',src)
    b+=f'<image:image><image:loc>{SITE+m.group(1)}</image:loc><image:title>{m.group(2)}</image:title></image:image></url>'
    sm=sm.replace("</urlset>","  "+b+"\n</urlset>")
(R/"sitemap.xml").write_text(sm)
bi=R/"blog/index.html"; bh=bi.read_text(); href=f"/blog/{slug}/"
if href not in bh:
    en=(R/f"blog/{slug}/index.html").read_text(); bn=(R/f"blog/{slug}-bangla/index.html").read_text()
    g=lambda s,n,a="name": html.unescape(re.search(r'<meta '+a+'="'+n+r'" content="([^"]*)"',s).group(1))
    h1=lambda s: html.unescape(re.sub(r'<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S).group(1))).strip()
    te,tb,de,db=h1(en),h1(bn),g(en,"description"),g(bn,"description")
    img=f"/assets/img/blog/essential-medicines/em-social-en.jpg"; alt=g(en,"og:image:alt","property")
    card=(f'<article class="pb-feature-card" data-topics="regulation policy essential medicines bangladesh who" data-search="{html.escape(te+" "+tb+" "+de+" "+db,quote=True)}">'
     f'<a href="{href}" class="pb-card-image"><img src="{img}" alt="{html.escape(alt,quote=True)}" loading="lazy"><span class="pb-image-label">NEW · REGULATION &amp; POLICY</span></a>'
     f'<div class="pb-card-copy"><p class="pb-card-meta">REGULATION &amp; POLICY <span>·</span> 6 MIN READ</p><h3><a href="{href}">{html.escape(te)}</a></h3><p>{html.escape(de)}</p><p class="pb-bangla" lang="bn">{html.escape(db)}</p>'
     f'<a class="pb-read-link" href="{href}">Read in English ↗</a><a class="pb-bangla-link" href="/blog/{slug}-bangla/">বাংলায় পড়ুন ↗</a></div></article>')
    o='<div class="pb-featured-grid">'; assert o in bh
    bh=bh.replace(o,o+card,1); bi.write_text(bh)
ap=R/"_src/data/articles.json"; a=json.loads(ap.read_text())
a[slug]={"tag_en":"Regulation & Policy","tag_bn":"নীতি ও নিয়ন্ত্রণ","title_en":"Essential Medicines Explained: The WHO List and Bangladesh","title_bn":"অত্যাবশ্যকীয় ওষুধ (Essential Medicines): WHO তালিকা ও বাংলাদেশ","desc_en":"What essential medicines are, the WHO 2025 list, and Bangladesh's National Drug Policy 2016.","desc_bn":"Essential medicine কী, WHO ২০২৫ তালিকা এবং বাংলাদেশের National Drug Policy ২০১৬।","img":"/assets/img/blog/essential-medicines/em-card-en-w750.webp"}
ap.write_text(json.dumps(a,ensure_ascii=False,indent=1))
print("done")
