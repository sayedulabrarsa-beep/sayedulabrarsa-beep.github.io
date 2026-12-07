#!/usr/bin/env python3
"""Draws the Health Tips article images with a headless browser (correct Bangla shaping):
cover 1600x900 (EN + BN), key-takeaways picture 1600x900 (EN + BN) and social card 1200x630 jpg (EN + BN).
Palette: Abrar's Universal Medical Editorial Palette (Deep Teal, Charcoal, Amber Coral, Warm Cream,
Soft Sage, Muted Gold, Steel Blue). Needs: pip install playwright pillow; Hind Siliguri font files in
HS_DIR (npm pack @fontsource/hind-siliguri). Run: python3 _src/health_article_images.py [slug ...]
"""
import asyncio, io, os, pathlib, sys
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
R = pathlib.Path(__file__).resolve().parent.parent
from health_articles import load_all, R

HS_DIR = os.environ.get("HS_DIR", "/home/claude/fonts/package/files")
PAL = {
 "teal":  ("#174F52", "#F7F1E6", "#E98250", "#DCEBE7"),
 "char":  ("#253238", "#F7F1E6", "#D8A84E", "#DCEBE7"),
 "steel": ("#526D82", "#FFFFFF", "#F7C66B", "#F7F1E6"),
 "cream": ("#F7F1E6", "#253238", "#E98250", "#174F52"),
 "sage":  ("#DCEBE7", "#174F52", "#E98250", "#253238"),
}
ICONS = {  # simple line icons, 24x24 viewBox
 "drop": '<path d="M12 2.7C9 7 6 10.2 6 14a6 6 0 0 0 12 0c0-3.8-3-7-6-11.3z"/>',
 "lungs": '<path d="M12 3v8M12 11c-1.5 1-3 1.5-4 1.5M12 11c1.5 1 3 1.5 4 1.5"/><path d="M8 6.5C5 7 3 11 3 16c0 2.5 1.5 4 3.5 4S10 18.5 10 16v-6.5M16 6.5c3 .5 5 4.5 5 9.5 0 2.5-1.5 4-3.5 4S14 18.5 14 16v-6.5"/>',
 "thermo": '<path d="M14 14.8V4a2 2 0 0 0-4 0v10.8a4 4 0 1 0 4 0z"/><path d="M12 9v7"/>',
 "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M7 11h3l1-2 2 4 1-2h3"/>',
 "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "tree": '<path d="M12 21v-8M12 13c-3 0-5-2-5-5 3 0 5 2 5 5zM12 13c3 0 5-2 5-5-3 0-5 2-5 5zM12 9c0-3 1.5-5 3-6M12 9c0-3-1.5-5-3-6"/>',
 "glass": '<path d="M6 3h12l-1.5 17a1 1 0 0 1-1 .9h-7a1 1 0 0 1-1-.9z"/><path d="M6.5 8h11"/><path d="M10 13h4M12 11v4"/>',
 "hand": '<path d="M7 11V5a1.5 1.5 0 0 1 3 0v5M10 10V3.5a1.5 1.5 0 0 1 3 0V10M13 10V4.5a1.5 1.5 0 0 1 3 0V12M16 12V7.5a1.5 1.5 0 0 1 3 0V14c0 4-3 7-7 7s-6-2-7.5-5L3 12.5a1.5 1.5 0 0 1 2.5-1.6L7 13"/>',
 "drop2": '<path d="M12 3c-3 4-5 7-5 10a5 5 0 0 0 10 0c0-3-2-6-5-10z"/><path d="M10 14h4M12 12v4"/>',
 "bowl": '<path d="M3 11h18a9 9 0 0 1-18 0z"/><path d="M8 7c0-1 1-1.5 1-2.5M12 7c0-1 1-1.5 1-2.5M16 7c0-1 1-1.5 1-2.5"/>',
 "cloud": '<path d="M7 18h10a4 4 0 0 0 .5-8A6 6 0 0 0 6 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M4 21h4M10 21h10"/>',
 "child": '<circle cx="12" cy="5" r="2.5"/><path d="M8 21l1-8-3-3M16 21l-1-8 3-3M9 13h6M12 8v5"/>',
}

def _ff(path):
    import base64
    return "data:font/woff2;base64," + base64.b64encode(open(path, "rb").read()).decode()
def css(bn):
    f = HS_DIR
    return f"""
@font-face{{font-family:HS;font-weight:500;src:url({_ff(f + "/hind-siliguri-bengali-500-normal.woff2")})}}
@font-face{{font-family:HS;font-weight:600;src:url({_ff(f + "/hind-siliguri-bengali-600-normal.woff2")})}}
@font-face{{font-family:HS;font-weight:700;src:url({_ff(f + "/hind-siliguri-bengali-700-normal.woff2")})}}
@font-face{{font-family:MR;font-weight:800;src:url({_ff(f + "/manrope-latin-800-normal.woff2")})}}
*{{margin:0;box-sizing:border-box}}
body{{font-family:{'HS,' if bn else ''}Poppins,Inter,sans-serif;-webkit-font-smoothing:antialiased}}
.card{{position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between}}
"""

# Per-article colour identity (Master Instruction V2.0): one dominant headline colour per article.
THEME = {
 "air-pollution-protect-your-lungs": "#4B5963",
 "bronchiolitis-wheezing-baby-winter-when-to-worry": "#1B6E8A",
 "child-fever-and-rash-measles-or-dengue-when-to-worry": "#98651F",
 "cold-cough-do-antibiotics-work-cough-syrup-safety": "#454F91",
 "do-you-need-vitamin-supplements-multivitamin": "#66743C",
 "early-signs-of-diabetes": "#5E4A8C",
 "food-poisoning-what-to-do-at-home": "#38734E",
 "high-blood-pressure-in-simple-words": "#A8412D",
 "how-to-make-and-give-ors-correctly": "#176C70",
 "how-to-spot-fake-medicine-bangladesh": "#843D53",
 "is-flu-a-winter-disease-in-bangladesh": "#79563B",
 "measles-symptoms-mr-vaccine-bangladesh": "#A83F58",
 "nipah-virus-raw-date-palm-sap-khejur-rosh": "#7A6A1F",
 "weight-loss-injections-semaglutide-tirzepatide-safety": "#345B88",
 "winter-diarrhoea-in-children-rotavirus-what-to-do": "#B8641A",
 "winter-dry-skin-cracked-lips-scabies": "#96516F",
}
def _mix(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x * (1 - t) + y * t) for x, y in zip(a, b))
def _cream_photo(path):
    """Photo as JPEG data with its cream paper colour normalised to white, so it multiplies cleanly onto a tinted card."""
    import io as _io, base64
    from PIL import Image as _I
    im = _I.open(path).convert("RGB"); w, h = im.size
    px = [im.getpixel((x, y)) for x in range(4, 24, 4) for y in range(int(h*.3), int(h*.9), int(h*.1))]
    cr = [sorted(p[i] for p in px)[len(px)//2] for i in range(3)]
    lut = [[min(255, round(v * 255 / max(cr[i], 1))) for v in range(256)] for i in range(3)]
    r, g, b = im.split(); im = _I.merge("RGB", (r.point(lut[0]), g.point(lut[1]), b.point(lut[2])))
    bf = _io.BytesIO(); im.save(bf, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(bf.getvalue()).decode()

def cover_full_html(a, L, w, h):
    """Full-bleed cover from Abrar's illustration (empty left side holds the title)."""
    import base64, io as _io
    from PIL import Image as _I
    bn = L == "bn"; c = a[L]; sc = w / 1600; cv = a["img"]["cover"]
    A = THEME.get(a["slug"])
    if A:
        u = _cream_photo(R / "_src/health_photo_src" / cv["photo"]); BG = _mix("#FCF8F0", A, 0.075); BLEND = "mix-blend-mode:multiply;"
    else:
        _b = _io.BytesIO(); _I.open(R / "_src/health_photo_src" / cv["photo"]).convert("RGB").save(_b, "JPEG", quality=92)
        u = "data:image/jpeg;base64," + base64.b64encode(_b.getvalue()).decode(); A = "#E98250"; BG = "#F7F1E6"; BLEND = ""
    by = "সাইয়্যেদুল আবরার · ফার্মাসিস্ট" if bn else "By Sayedul Abrar · Pharmacist"
    kick = "হেলথ টিপস · সহজ ভাষায়" if bn else "HEALTH TIPS · IN SIMPLE WORDS"
    cr = "ছবি: সাইয়্যেদুল আবরার · sayedulabrar.site" if bn else "Illustration: Sayedul Abrar · sayedulabrar.site"
    soc = w < 1600
    fs = (92 if bn else 84) * sc * cv.get("fs", 1) * (1.08 if soc else 1)
    tw = 640 * (1.04 if soc else 1)
    pw = cv.get("pw", 76)
    return f"""<html><head><style>{css(bn)}
.card{{width:{w}px;height:{h}px;background:{BG};color:#253238;padding:{70*sc}px {80*sc}px}}
.pic{{{BLEND}position:absolute;right:0;bottom:0;width:{pw}%;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 16%),linear-gradient(180deg,transparent 0,#000 14%);-webkit-mask-composite:source-in;mask-composite:intersect}}
.card>div,.card>p{{position:relative}}
.kick{{font-weight:700;letter-spacing:{0 if bn else 4*sc}px;font-size:{(34 if bn else 26)*sc*(1.15 if soc else 1)}px;color:{A}}}
h1{{font-family:{"HS" if bn else "MR"},sans-serif;font-weight:{700 if bn else 800};font-size:{fs}px;line-height:{1.24 if bn else 1.06};max-width:{tw*sc}px;margin-top:{16*sc}px;color:{A}}}
h1 .a,h1 .b{{color:{A}}}
.sub{{font-size:{(38 if bn else 32)*sc*(1.12 if soc else 1)}px;font-weight:500;max-width:{(tw-40)*sc}px;margin-top:{20*sc}px;line-height:1.35;color:#3a4a50}}
.by{{display:inline-flex;align-self:flex-start;background:{A};color:#FFF8EC;font-weight:700;font-size:{(30 if bn else 26)*sc*(1.12 if soc else 1)}px;padding:{12*sc}px {26*sc}px;border-radius:{40*sc}px}}
.cr{{position:absolute!important;right:{28*sc}px;bottom:{24*sc}px;background:{A};color:#FFF8EC;font-weight:600;font-size:{(22 if bn else 19)*sc*(1.15 if soc else 1)}px;padding:{9*sc}px {18*sc}px;border-radius:{30*sc}px}}
</style></head><body><div class="card"><img class="pic" src="{u}">
<div><p class="kick">{kick}</p><h1>{c["cover_title"]}</h1><p class="sub">{c["cover_sub"]}</p></div><p class="by">{by}</p><p class="cr">{cr}</p></div></body></html>"""

def cover_html(a, L, w, h):
    if a["img"]["cover"].get("full"): return cover_full_html(a, L, w, h)
    bn = L == "bn"; c = a[L]; bg, fg, acc, soft = PAL[a["pal"]]
    if a["slug"] in THEME and a["img"]["cover"].get("photo"): acc = THEME[a["slug"]]; bg = _mix("#FCF8F0", acc, 0.075)
    sc = w / 1600
    icon = ICONS[a["icon"]]
    by = "সাইয়্যেদুল আবরার · ফার্মাসিস্ট" if bn else "By Sayedul Abrar · Pharmacist"
    kick = "হেলথ টিপস · সহজ ভাষায়" if bn else "HEALTH TIPS · IN SIMPLE WORDS"
    title = c["cover_title"]
    sub = c["cover_sub"]
    fs = (132 if bn else 112) * sc * a.get("cover_scale", 1) * (0.9 if w < 1600 else 1)
    photo = a["img"]["cover"].get("photo")  # Abrar's illustration instead of the line icon
    tw = 930
    if photo:
        fs *= (0.84 if w >= 1600 else 0.76); tw = 800
        import base64, io as _io
        from PIL import Image as _I
        _b = _io.BytesIO(); _I.open(R / "_src/health_photo_src" / photo).convert("RGB").save(_b, "JPEG", quality=90)
        _u = "data:image/jpeg;base64," + base64.b64encode(_b.getvalue()).decode()
        _cr = "ছবি: সাইয়্যেদুল আবরার · sayedulabrar.site" if bn else "Illustration: Sayedul Abrar · sayedulabrar.site"
        art = (f'<div class="ph"><img src="{_u}"><span class="phc">{_cr}</span></div>')
    else:
        art = f'<div class="ic"><svg viewBox="0 0 24 24">{icon}</svg></div>'
    return f"""<html><head><style>{css(bn)}
.card{{width:{w}px;height:{h}px;background:{bg};color:{fg};padding:{70*sc}px {84*sc}px}}
.blob{{position:absolute;right:{-120*sc}px;top:{-120*sc}px;width:{760*sc}px;height:{760*sc}px;border-radius:50%;background:{soft};opacity:.16}}
.blob2{{position:absolute;right:{110*sc}px;bottom:{-260*sc}px;width:{520*sc}px;height:{520*sc}px;border-radius:50%;border:{26*sc}px solid {acc};opacity:.55}}
.ic{{position:absolute;right:{120*sc}px;top:{150*sc}px;width:{420*sc}px;height:{420*sc}px}}
.ic svg{{width:100%;height:100%;fill:none;stroke:{acc};stroke-width:1.25;stroke-linecap:round;stroke-linejoin:round}}
.kick{{font-weight:700;letter-spacing:{0 if bn else 4*sc}px;font-size:{(36 if bn else 30)*sc}px;color:{acc}}}
h1{{color:{acc if a['slug'] in THEME else fg};font-weight:800;font-size:{fs}px;line-height:{1.22 if bn else 1.02};max-width:{tw*sc}px;margin-top:{18*sc}px}}
.ph{{position:absolute;right:{70*sc}px;top:{70*sc}px;bottom:{70*sc}px;width:{640*sc}px;border-radius:{36*sc}px;overflow:hidden;box-shadow:0 {18*sc}px {50*sc}px rgba(23,79,82,.28);border:{8*sc}px solid #fff}}
.phc{{position:absolute;left:0;right:0;bottom:0;padding:{10*sc}px {16*sc}px;background:rgba(23,79,82,.88);color:#F7F1E6;font-size:{(22 if bn else 18)*sc}px;font-weight:600;text-align:center}}
.ph img{{width:100%;height:100%;object-fit:cover;object-position:{a['img']['cover'].get('photo_x','60%')} 50%}}
h1 .a{{color:{acc}}} h1 .b{{color:{acc if a['slug'] in THEME else (soft if a['pal'] in ('teal','char','steel') else '#526D82')}}}
.sub{{font-size:{(46 if bn else 38)*sc*(0.86 if photo else 1)}px;font-weight:500;max-width:{tw*sc}px;opacity:.92;margin-top:{22*sc}px;line-height:1.35}}
.by{{display:inline-flex;align-self:flex-start;gap:{12*sc}px;align-items:center;background:{acc};color:#1b2326;font-weight:700;font-size:{(32 if bn else 28)*sc}px;padding:{12*sc}px {26*sc}px;border-radius:{40*sc}px}}
</style></head><body><div class="card"><div class="blob"></div><div class="blob2"></div>{art}
<div><p class="kick">{kick}</p><h1>{title}</h1><p class="sub">{sub}</p></div><p class="by">{by}</p></div></body></html>"""

def take_html(a, L):
    bn = L == "bn"; c = a[L]; bg, fg, acc, soft = PAL[a["pal2"]]
    pts = "".join(f'<li><span>{i+1 if not bn else str(i+1).translate(str.maketrans("0123456789","০১২৩৪৫৬৭৮৯"))}</span>{p}</li>' for i, p in enumerate(c["img_points"]))
    head = "মনে রাখুন" if bn else "Remember"
    return f"""<html><head><style>{css(bn)}
.card{{width:1600px;height:900px;background:{bg};color:{fg};padding:64px 84px;justify-content:flex-start}}
.ic{{position:absolute;right:70px;top:50px;width:190px;height:190px}}
.ic svg{{width:100%;height:100%;fill:none;stroke:{acc};stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round}}
h2{{font-weight:800;font-size:{70 if bn else 74}px;line-height:1.1}} h2 small{{display:block;font-size:{36 if bn else 30}px;letter-spacing:{0 if bn else 4}px;color:{acc};margin-bottom:10px}}
ul{{list-style:none;padding:0;margin-top:34px;display:grid;gap:{20 if len(c["img_points"])<5 else 14}px}}
li{{display:flex;gap:26px;align-items:center;font-size:{42 if bn else 40}px;font-weight:{600 if bn else 600};line-height:1.25;background:rgba(255,255,255,.10);border-radius:22px;padding:{18 if len(c["img_points"])<5 else 13}px 26px}}
li span{{flex:0 0 64px;height:64px;border-radius:50%;background:{acc};color:#1b2326;display:grid;place-items:center;font-weight:800;font-size:34px}}
.by{{position:absolute;right:84px;bottom:40px;font-size:24px;opacity:.85;font-weight:600}}
</style></head><body><div class="card"><div class="ic"><svg viewBox="0 0 24 24">{ICONS[a['icon']]}</svg></div>
<h2><small>{c['short'].upper() if not bn else c['short']}</small>{head}</h2><ul>{pts}</ul>
<p class="by">{'সাইয়্যেদুল আবরার · ফার্মাসিস্ট · sayedulabrar.site' if bn else 'Sayedul Abrar · Pharmacist · sayedulabrar.site'}</p></div></body></html>"""

async def main(only):
    from playwright.async_api import async_playwright
    arts = [a for a in load_all() if not only or a["slug"] in only]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        for a in arts:
            out = R / "assets/img/health" / a["slug"]; out.mkdir(parents=True, exist_ok=True)
            for L in ("en", "bn"):
                sfx = "-bn" if L == "bn" else ""
                jobs = [(cover_html(a, L, 1600, 900), 1600, 900, out / f'{a["img"]["cover"]["file"]}{sfx}.webp'),
                        (take_html(a, L), 1600, 900, out / f'{a["img"]["takeaways"]["file"]}{sfx}.webp'),
                        (cover_html(a, L, 1200, 630), 1200, 630, out / f'{a["slug"]}-social{sfx}.jpg')]
                for h, w, hh, dest in jobs:
                    await pg.set_viewport_size({"width": w, "height": hh})
                    await pg.set_content(h); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(150)
                    over = await pg.evaluate("(()=>{const H=document.querySelector('.card').clientHeight,W=document.querySelector('.card').clientWidth;let bad=false;const ic=document.querySelector('.ic');const ir=ic?ic.getBoundingClientRect():null;for(const e of document.querySelectorAll('h1,.sub,.by,h2,li')){const r=e.getBoundingClientRect();if(r.bottom>H-4||r.right>W-4)bad=true;if(ir&&e.matches('h1,.sub')){const rg=document.createRange();rg.selectNodeContents(e);for(const q of rg.getClientRects()){if(q.right>ir.left+20&&q.bottom>ir.top&&q.top<ir.bottom)bad=true}}}const h=document.querySelector('h1'),b=document.querySelector('.by');if(h&&b&&document.querySelector('.sub').getBoundingClientRect().bottom>b.getBoundingClientRect().top-8)bad=true;return bad})()")
                    if over: print("WARNING overflow", dest.name)
                    png = await pg.screenshot(clip={"x": 0, "y": 0, "width": w, "height": hh})
                    im = Image.open(io.BytesIO(png)).convert("RGB")
                    if dest.suffix == ".jpg": im.save(dest, "JPEG", quality=86, optimize=True, progressive=True)
                    else: im.save(dest, "WEBP", quality=84, method=6)
            print("images:", a["slug"])
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(set(sys.argv[1:])))
