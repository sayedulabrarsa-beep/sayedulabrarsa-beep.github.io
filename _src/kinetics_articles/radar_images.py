#!/usr/bin/env python3
"""Text-free placeholder covers (1600x900 webp EN+BN, 1200x630 social jpg EN+BN) for the 12 Dec 2026 radar drafts.
No text inside images (no Bangla font on the build machine). Replace with proper illustrations before release if wanted."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent.parent
SETS = {  # imgdir: (cover name, prefix, top colour, bottom colour, accent, motif)
 "dengue-december": ("dengue-december-cover", "dengue-december", (231,244,242), (190,222,218), (233,130,80), "drop"),
 "medicine-prices": ("medicine-prices-cover", "medicine-prices", (250,243,230), (236,222,196), (35,110,120), "strip"),
 "glp1-eye-warning": ("glp1-eye-warning-cover", "glp1-eye-warning", (232,240,247), (200,218,236), (35,110,120), "eye"),
 "orforglipron": ("orforglipron-pill-cover", "orforglipron", (240,238,248), (214,208,236), (233,130,80), "pill"),
}
def art(w, h, top, bot, acc, motif):
    im = Image.new("RGB", (w, h), top); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h; d.line([(0, y), (w, y)], fill=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3)))
    cx, cy, s = w//2, h//2, h/900
    ov = Image.new("RGBA", (w, h), (0,0,0,0)); o = ImageDraw.Draw(ov)
    o.ellipse([cx-330*s, cy-330*s, cx+330*s, cy+330*s], fill=acc+(40,))
    if motif == "drop":
        o.polygon([(cx, cy-220*s), (cx-130*s, cy+40*s), (cx+130*s, cy+40*s)], fill=acc+(230,))
        o.ellipse([cx-130*s, cy-60*s, cx+130*s, cy+200*s], fill=acc+(230,))
        for k in range(3): o.arc([cx-300*s-k*40*s, cy+170*s, cx+300*s+k*40*s, cy+260*s+k*20*s], 0, 180, fill=(35,110,120,200), width=int(8*s))
    elif motif == "strip":
        o.rounded_rectangle([cx-330*s, cy-130*s, cx+330*s, cy+130*s], 40*s, fill=(255,255,255,235), outline=acc+(255,), width=int(8*s))
        for i in range(5): o.ellipse([cx-270*s+i*115*s, cy-55*s, cx-170*s+i*115*s, cy+45*s], fill=acc+(220,))
        o.polygon([(cx+220*s, cy-250*s), (cx+300*s, cy-170*s), (cx+260*s, cy-170*s), (cx+260*s, cy-100*s), (cx+180*s, cy-100*s), (cx+180*s, cy-170*s), (cx+140*s, cy-170*s)], fill=(200,60,50,230))
    elif motif == "eye":
        o.ellipse([cx-300*s, cy-150*s, cx+300*s, cy+150*s], fill=(255,255,255,240), outline=acc+(255,), width=int(8*s))
        o.ellipse([cx-100*s, cy-100*s, cx+100*s, cy+100*s], fill=acc+(235,)); o.ellipse([cx-40*s, cy-40*s, cx+40*s, cy+40*s], fill=(20,40,50,255))
    elif motif == "pill":
        o.rounded_rectangle([cx-260*s, cy-110*s, cx+260*s, cy+110*s], 110*s, fill=(255,255,255,240), outline=acc+(255,), width=int(8*s))
        o.rounded_rectangle([cx-260*s, cy-110*s, cx, cy+110*s], 110*s, fill=acc+(235,))
        o.rectangle([cx-150*s, cy-110*s, cx, cy+110*s], fill=acc+(235,))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    return im.filter(ImageFilter.GaussianBlur(0.4))
for imgdir, (cover, prefix, top, bot, acc, motif) in SETS.items():
    out = R / "assets/img/blog" / imgdir; out.mkdir(parents=True, exist_ok=True)
    a = art(1600, 900, top, bot, acc, motif)
    a.save(out / f"{cover}.webp", quality=88); a.save(out / f"{cover}-bn.webp", quality=88)
    b = art(1200, 630, top, bot, acc, motif)
    b.save(out / f"{prefix}-social-en.jpg", quality=88); b.save(out / f"{prefix}-social-bn.jpg", quality=88)
    print(imgdir, "ok")
