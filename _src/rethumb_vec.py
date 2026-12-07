#!/usr/bin/env python3
"""Vector thumbnails for EBM and SRMA (no photo source existed). Same V2.0 look as rethumb.py."""
import asyncio, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import rethumb as T
from PIL import Image
EBM = '''<svg viewBox="0 0 620 630" width="620" height="630" xmlns="http://www.w3.org/2000/svg" font-family="IN,sans-serif">
<circle cx="310" cy="215" r="150" fill="#2F6F8F" fill-opacity=".85"/><circle cx="195" cy="415" r="150" fill="#9A4A24" fill-opacity=".85"/><circle cx="425" cy="415" r="150" fill="#3F8A5A" fill-opacity=".85"/>
<g fill="#FFF8EC" text-anchor="middle" font-weight="700" font-size="{fs}">
<text x="310" y="160">{a1}</text><text x="310" y="{a2y}">{a2}</text><text x="150" y="400">{b1}</text><text x="150" y="{b2y}">{b2}</text><text x="470" y="400">{c1}</text><text x="470" y="{c2y}">{c2}</text></g>
<circle cx="310" cy="345" r="62" fill="#FFF8EC"/><path d="M280 345 l22 22 l40 -46" fill="none" stroke="#9A4A24" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
SR = '''<svg viewBox="0 0 620 630" width="620" height="630" xmlns="http://www.w3.org/2000/svg" font-family="IN,sans-serif">
<g fill="#FFF8EC" stroke="#5B3F8C" stroke-width="5"><rect x="40" y="70" width="150" height="190" rx="10" transform="rotate(-6 115 165)"/><rect x="70" y="110" width="150" height="190" rx="10" transform="rotate(4 145 205)"/><rect x="50" y="170" width="150" height="190" rx="10"/></g>
<g stroke="#5B3F8C" stroke-width="7" stroke-linecap="round"><path d="M75 205h90M75 235h90M75 265h60M75 295h90"/></g>
<path d="M250 130 h150 l-45 120 v110 l-60 -35 v-75 z" fill="#5B3F8C"/>
<path d="M300 400 h20" stroke="#5B3F8C" stroke-width="0"/>
<g transform="translate(60 400)"><rect width="500" height="200" rx="18" fill="#FFF8EC" stroke="#5B3F8C" stroke-width="5"/>
<path d="M300 20 v160" stroke="#253238" stroke-width="4" stroke-dasharray="8 8"/>
<g stroke="#5B3F8C" stroke-width="8" stroke-linecap="round"><path d="M230 45h130M250 80h100M215 115h120"/></g>
<g fill="#5B3F8C"><rect x="287" y="37" width="26" height="16"/><rect x="292" y="72" width="16" height="16"/><rect x="293" y="107" width="14" height="16"/></g>
<path d="M240 150 l60 -22 l60 22 l-60 22 z" fill="#E98250" stroke="#253238" stroke-width="4"/></g>
<path d="M420 200 l60 0 m-20 -20 l20 20 l-20 20" stroke="#5B3F8C" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
ITEMS = {
 "evidence-based-medicine-guide": ("#9A4A24", EBM, "PHARMA BLOG · RESEARCH", "ফার্মা ব্লগ · গবেষণা", "Evidence-Based Medicine", "প্রমাণভিত্তিক চিকিৎসা", "Best evidence, clinical skill, patient values", "সেরা প্রমাণ, ক্লিনিক্যাল দক্ষতা, রোগীর মূল্যবোধ"),
 "systematic-review-vs-meta-analysis": ("#5B3F8C", SR, "PHARMA BLOG · RESEARCH", "ফার্মা ব্লগ · গবেষণা", "Systematic Review vs Meta-Analysis", "সিস্টেমেটিক রিভিউ বনাম মেটা-অ্যানালাইসিস", "How studies are searched, then combined", "গবেষণা কীভাবে খোঁজা ও একত্র করা হয়"),
}
LAB = {"en": dict(fs=27, a1="Research", a2="evidence", a2y=192, b1="Clinical", b2="expertise", b2y=432, c1="Patient", c2="values", c2y=432),
       "bn": dict(fs=27, a1="গবেষণার", a2="প্রমাণ", a2y=192, b1="ক্লিনিক্যাল", b2="দক্ষতা", b2y=432, c1="রোগীর", c2="মূল্যবোধ", c2y=432)}
def page(slug, L):
    A, svg, bE, bB, tE, tB, sE, sB = ITEMS[slug]; bn = L == "bn"
    h = T.page("relative-risk-vs-absolute-risk", L)  # reuse styles by regex swap
    import re
    css = h[:h.index("</style>") + 8]
    css = re.sub(r"background:#[0-9A-Fa-f]{6}\}", f"background:{T.mix('#FCF8F0', A, .075)}}}", css, 1)
    css = css.replace("#345B88", A)
    art = svg.format(**LAB[L]) if "{fs}" in svg else svg
    return css + f'<div style="position:absolute;right:0;top:0">{art}</div><div class="t"><div class="b">{bB if bn else bE}</div><h1>{tB if bn else tE}</h1><p>{sB if bn else sE}</p></div><div class="c">By Sayedul Abrar</div>'
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={"width": 1200, "height": 630})
        for slug in ITEMS:
            for L in ("en", "bn"):
                await pg.set_content(page(slug, L)); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
                await pg.screenshot(path="/tmp/_rv.png"); Image.open("/tmp/_rv.png").convert("RGB").save(T.OUT / f"{slug}-{L}.jpg", quality=90)
            print("vec", slug)
        await br.close()
asyncio.run(main())
