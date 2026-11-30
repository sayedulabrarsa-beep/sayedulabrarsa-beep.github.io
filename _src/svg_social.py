#!/usr/bin/env python3
"""Make 1200x630 JPG share images from SVG article covers (Facebook, LinkedIn and WhatsApp do not show SVG og:images)
and point og:image / twitter:image of pages that still use an SVG at the JPG. Safe to re-run.
Usage: python3 _src/svg_social.py"""
import pathlib, re, io
from playwright.sync_api import sync_playwright
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://sayedulabrar.site"

def render(pg, svg, jpg):
    pg.goto(svg.as_uri()); pg.wait_for_timeout(600)
    im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((1120, 630), Image.LANCZOS)
    bg = Image.new("RGB", (1200, 630), im.getpixel((4, 4))); bg.paste(im, (40, 0))
    bg.save(jpg, "JPEG", quality=86, optimize=True, progressive=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1600, "height": 900})
    for p in sorted((R / "blog").glob("*/index.html")):
        t = p.read_text(encoding="utf-8")
        m = re.search(r'property="og:image" content="([^"]+\.svg)"', t)
        if not m:
            continue
        svg = R / m.group(1).replace(SITE, "").lstrip("/")
        jpg = svg.with_name(svg.stem + "-social.jpg")
        if not jpg.exists():
            render(pg, svg, jpg)
        u = SITE + "/" + str(jpg.relative_to(R))
        for prop in ("og:image", "og:image:secure_url"):
            t = re.sub(rf'(<meta property="{prop}" content=")[^"]+\.svg(")', lambda m: m.group(1) + u + m.group(2), t)
        t = re.sub(r'(<meta name="twitter:image" content=")[^"]+\.svg(")', lambda m: m.group(1) + u + m.group(2), t)
        t = t.replace('<meta property="og:image:type" content="image/svg+xml">', '<meta property="og:image:type" content="image/jpeg">')
        t = re.sub(r'<meta property="og:image:width" content="\d+"><meta property="og:image:height" content="\d+">',
                   '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">', t)
        p.write_text(t, encoding="utf-8")
        print(p.relative_to(R), "->", jpg.name)
    br.close()
