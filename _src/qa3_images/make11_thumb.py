#!/usr/bin/env python3
"""Bolder DGDA thumbnail (share image + card), EN + BN. Run from repo root."""
import base64, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path('.').resolve(); OUT = R / 'assets/img/blog/dgda-be-notice'; FD = R / '_src/stability_images/fonts/'
def U(n): return 'data:font/woff2;base64,' + base64.b64encode((FD / n).read_bytes()).decode()
CSS = f"""@font-face{{font-family:S;font-weight:800;src:url('{U('sora-latin-800-normal.woff2')}')}}
@font-face{{font-family:S;font-weight:600;src:url('{U('sora-latin-600-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;src:url('{U('noto-serif-bengali-bengali-800-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:600;src:url('{U('noto-serif-bengali-bengali-600-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;unicode-range:U+0000-00FF;src:url('{U('noto-serif-bengali-latin-700-normal.woff2')}')}}
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;overflow:hidden;font-family:S,B;color:#F7F1E6;position:relative;background:radial-gradient(circle at 82% 20%,#2f7a73 0,transparent 48%),linear-gradient(135deg,#0b2a2f,#173d43 60%,#1d5754)}}
body.bn{{font-family:B,S}}
body:before{{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 2px,transparent 2px);background-size:34px 34px}}
.k{{position:absolute;left:56px;top:52px;font-weight:800;letter-spacing:.12em;font-size:23px;color:#173d43;background:#D8A84E;border-radius:99px;padding:11px 24px}}
.bn .k{{letter-spacing:.02em;font-size:25px}}
h1{{position:absolute;left:56px;top:135px;width:700px;font-weight:800;font-size:82px;line-height:1.1;letter-spacing:-.02em;text-shadow:0 4px 18px rgba(0,0,0,.25)}}
h1 i{{display:block;font-style:normal;color:#F08A52}}
.bn h1{{font-size:86px;line-height:1.2;letter-spacing:0;width:640px}}
.sub{{position:absolute;left:58px;top:440px;width:640px;font-weight:600;font-size:29px;line-height:1.35;color:#cfe6e1}}
.bn .sub{{font-size:28px;line-height:1.45}}
.ill{{position:absolute;right:6px;top:80px}}.ill svg{{width:410px;height:auto}}
"""
ILL = """<svg width="470" height="500" viewBox="0 0 470 500" xmlns="http://www.w3.org/2000/svg">
<g transform="rotate(-6 235 230)"><rect x="40" y="10" width="340" height="420" rx="20" fill="#F7F1E6"/><rect x="40" y="10" width="340" height="86" rx="20" fill="#E5D9C2"/><rect x="40" y="70" width="340" height="26" fill="#E5D9C2"/>
<text x="76" y="68" font-family="Sora,sans-serif" font-weight="800" font-size="40" fill="#173d43">DGDA</text><text x="240" y="66" font-family="Sora,sans-serif" font-weight="600" font-size="18" fill="#5c7f7a">NOTICE</text>
<g fill="#c3d3ce"><rect x="76" y="130" width="268" height="14" rx="7"/><rect x="76" y="160" width="240" height="14" rx="7"/><rect x="76" y="190" width="256" height="14" rx="7"/><rect x="76" y="220" width="200" height="14" rx="7"/></g>
<circle cx="150" cy="320" r="46" fill="#2a8a6e"/><path d="M128 322 l16 16 l30 -34" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="285" cy="335" r="62" fill="none" stroke="#E5703A" stroke-width="9"/><circle cx="285" cy="335" r="48" fill="none" stroke="#E5703A" stroke-width="3"/>
<text x="285" y="352" text-anchor="middle" font-family="Sora,sans-serif" font-weight="800" font-size="46" fill="#E5703A">BE</text></g>
<g transform="rotate(24 400 140)"><rect x="360" y="90" width="100" height="44" rx="22" fill="#D8A84E"/><path d="M410 90 h38 a22 22 0 0 1 0 44 h-38z" fill="#F7F1E6"/></g>
<g transform="rotate(-18 60 440)"><rect x="10" y="420" width="96" height="40" rx="20" fill="#F08A52"/><path d="M58 420 h28 a20 20 0 0 1 0 40 h-28z" fill="#F7F1E6"/></g></svg>"""
T = {'en': ('DGDA NOTICE · 29 NOV 2026', 'Bioequivalence is now <i>mandatory</i>', 'What the new notice says, in simple words'),
     'bn': ('DGDA বিজ্ঞপ্তি · ২৯ নভেম্বর ২০২৬', 'বায়োইকুইভ্যালেন্স এখন <i>বাধ্যতামূলক</i>', 'নতুন বিজ্ঞপ্তিতে কী আছে — সহজ ভাষায়')}
def pill(im, lang):
    pl = Image.open(f'/tmp/pill_{lang}.png').convert('RGBA'); s = 1200 / 1600 * 0.8 * 1.15
    pl = pl.resize((int(pl.width * s), int(pl.height * s)), Image.LANCZOS); m = 19
    im = im.convert('RGBA'); im.alpha_composite(pl, (1200 - pl.width - m, 630 - pl.height - m)); return im.convert('RGB')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 630})
    for lang in ('en', 'bn'):
        k, h, s = T[lang]
        pg.set_content(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body class={lang}><span class=k>{k}</span><h1>{h}</h1><p class=sub>{s}</p><div class=ill>{ILL}</div></body>")
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/dn_t.png')
        pill(Image.open('/tmp/dn_t.png').convert('RGB'), lang).save(OUT / f'dn-social-{lang}.jpg', 'JPEG', quality=90, optimize=True)
    b.close()
card = Image.open(OUT / 'dn-social-en.jpg'); card.save(OUT / 'dn-card.webp', 'WEBP', quality=88, method=6)
card.resize((750, 394), Image.LANCZOS).save(OUT / 'dn-card-w750.webp', 'WEBP', quality=86, method=6)
Image.open(OUT / 'dn-social-en.jpg').resize((750, 394), Image.LANCZOS).save(OUT / 'dn-social-en-w750.webp', 'WEBP', quality=86, method=6)
