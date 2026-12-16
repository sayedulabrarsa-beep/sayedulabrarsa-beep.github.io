#!/usr/bin/env python3
"""DGDA bioequivalence notice article (dn): cover, 'what the notice says', 'what is not in it yet', share image + card. EN + BN. Run from repo root."""
import base64, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path('.').resolve()
OUT = R / 'assets/img/blog/dgda-be-notice'; OUT.mkdir(parents=True, exist_ok=True)
FD = R / '_src/stability_images/fonts/'
def U(n): return 'data:font/woff2;base64,' + base64.b64encode((FD / n).read_bytes()).decode()
CSS = f"""
@font-face{{font-family:S;font-weight:800;src:url('{U('sora-latin-800-normal.woff2')}')}}
@font-face{{font-family:S;font-weight:600;src:url('{U('sora-latin-600-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;src:url('{U('noto-serif-bengali-bengali-800-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:600;src:url('{U('noto-serif-bengali-bengali-600-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;unicode-range:U+0000-00FF;src:url('{U('noto-serif-bengali-latin-700-normal.woff2')}')}}
*{{box-sizing:border-box;margin:0}}
body{{width:var(--w);height:var(--h);overflow:hidden;font-family:S,B;color:#F7F1E6;position:relative;
 background:radial-gradient(circle at 85% 15%,#2a6b66 0,transparent 45%),linear-gradient(135deg,#0d2e33,#173d43 60%,#1d5754)}}
body.bn{{font-family:B,S}}
body:before{{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 2px,transparent 2px);background-size:36px 36px}}
.k{{display:inline-block;font-weight:800;letter-spacing:.14em;font-size:calc(var(--u)*22px);color:#173d43;background:#D8A84E;border-radius:999px;padding:calc(var(--u)*9px) calc(var(--u)*22px)}}
.bn .k{{letter-spacing:.02em}}
h1{{font-weight:800;line-height:1.12;font-size:calc(var(--u)*80px)}}
h1 i{{font-style:normal;color:#E98250}}
.bn h1{{font-size:calc(var(--u)*72px);line-height:1.25}}
.sub{{font-weight:600;font-size:calc(var(--u)*30px);line-height:1.4;color:#cfe6e1}}
.bn .sub{{font-size:calc(var(--u)*29px);line-height:1.5}}
.card{{background:#F7F1E6;color:#173d43;border-radius:calc(var(--u)*26px);padding:calc(var(--u)*34px);box-shadow:0 20px 50px rgba(0,0,0,.35)}}
.card h3{{font-weight:800;font-size:calc(var(--u)*34px);line-height:1.2;margin:calc(var(--u)*10px) 0 calc(var(--u)*12px)}}
.bn .card h3{{font-size:calc(var(--u)*32px);line-height:1.3}}
.card p{{font-weight:600;font-size:calc(var(--u)*25px);line-height:1.4;color:#33565a}}
.bn .card p{{font-size:calc(var(--u)*24px);line-height:1.5}}
.n{{display:inline-flex;width:calc(var(--u)*54px);height:calc(var(--u)*54px);border-radius:50%;background:#E98250;color:#fff;font-weight:800;font-size:calc(var(--u)*30px);align-items:center;justify-content:center}}
.chip{{display:inline-block;margin:calc(var(--u)*5px) calc(var(--u)*6px) 0 0;padding:calc(var(--u)*8px) calc(var(--u)*18px);border-radius:999px;background:#173d43;color:#F7F1E6;font-weight:600;font-size:calc(var(--u)*22px)}}
.bn .chip{{font-size:calc(var(--u)*21px)}}
.ttl{{font-weight:800;font-size:calc(var(--u)*58px);line-height:1.15}}
.ttl i{{font-style:normal;color:#E98250}}
.bn .ttl{{font-size:calc(var(--u)*54px);line-height:1.3}}
.foot{{position:absolute;left:calc(var(--u)*70px);right:calc(var(--u)*70px);bottom:calc(var(--u)*62px);font-weight:600;font-size:calc(var(--u)*24px);color:#D8A84E}}
"""
def ill(u):  # notice sheet + stamp + balance, 520x560 design box
    return f"""<svg width="{520*u}" height="{560*u}" viewBox="0 0 520 560" xmlns="http://www.w3.org/2000/svg">
<g transform="rotate(-5 250 220)"><rect x="60" y="20" width="360" height="440" rx="18" fill="#F7F1E6"/>
<rect x="100" y="60" width="150" height="16" rx="8" fill="#173d43"/><rect x="100" y="90" width="90" height="10" rx="5" fill="#8fb3ac"/>
<g fill="#c9d8d3"><rect x="100" y="140" width="280" height="12" rx="6"/><rect x="100" y="170" width="250" height="12" rx="6"/><rect x="100" y="200" width="270" height="12" rx="6"/><rect x="100" y="230" width="210" height="12" rx="6"/><rect x="100" y="270" width="280" height="12" rx="6"/><rect x="100" y="300" width="240" height="12" rx="6"/></g>
<circle cx="330" cy="395" r="52" fill="none" stroke="#E98250" stroke-width="7"/><circle cx="330" cy="395" r="40" fill="none" stroke="#E98250" stroke-width="3"/>
<text x="330" y="408" text-anchor="middle" font-family="Sora,sans-serif" font-weight="800" font-size="36" fill="#E98250">BE</text></g>
<g transform="translate(40 470)"><rect x="196" y="40" width="28" height="74" rx="6" fill="#D8A84E"/><rect x="150" y="104" width="120" height="14" rx="7" fill="#D8A84E"/>
<rect x="30" y="38" width="360" height="12" rx="6" fill="#F7F1E6"/>
<ellipse cx="80" cy="28" rx="46" ry="16" fill="#fff"/><ellipse cx="340" cy="28" rx="46" ry="16" fill="#fff"/>
<text x="80" y="34" text-anchor="middle" font-family="Sora,sans-serif" font-weight="800" font-size="20" fill="#173d43">T</text>
<text x="340" y="34" text-anchor="middle" font-family="Sora,sans-serif" font-weight="800" font-size="20" fill="#173d43">R</text></g></svg>"""
def cover(lang, w, h, u):
    bn = lang == 'bn'
    k = 'DGDA বিজ্ঞপ্তি · ২৯ নভেম্বর ২০২৬' if bn else 'DGDA NOTICE · 29 NOV 2026'
    t = 'বায়োইকুইভ্যালেন্স স্টাডি এখন <i>বাধ্যতামূলক</i>' if bn else 'Bioequivalence studies are now <i>mandatory</i>'
    s = 'নতুন DGDA বিজ্ঞপ্তিতে কী আছে — সহজ ভাষায়, আর সামনে কী হতে পারে' if bn else 'What the new DGDA notice says, in simple words — and what may come next'
    return f"""<div style="position:absolute;left:{70*u}px;top:{110*u}px;width:{(850 if bn else 820)*u}px"><span class=k>{k}</span>
<h1 style="margin-top:{30*u}px">{t}</h1><p class=sub style="margin-top:{28*u}px">{s}</p></div>
<div style="position:absolute;right:{40*u}px;top:{(h/u-560)/2*u}px">{ill(u)}</div>"""
def says(lang, w, h, u):
    bn = lang == 'bn'
    T = 'বিজ্ঞপ্তিতে <i>কী বলা হয়েছে</i>' if bn else 'What the notice <i>requires</i>'
    a1 = 'নতুন মলিকিউল নিবন্ধন' if bn else 'New molecule registration'
    a2 = 'আবেদনের সঙ্গে BE স্টাডির পূর্ণ প্রতিবেদন জমা দিতে হবে। স্টাডি করবে DGDA-অনুমোদিত CRO, WHO-এর মানদণ্ড অনুযায়ী।' if bn else 'The application must include a full BE study report, run by a DGDA-approved CRO to WHO standards.'
    b1 = 'জেনেরিক (multisource) পণ্য' if bn else 'Generic (multisource) products'
    ch = (['Immediate-release solid oral', 'Modified-release oral', 'Oral suspension', 'Transdermal patch', 'Implant'] if not bn else ['Immediate-release solid oral', 'Modified-release oral', 'Oral suspension', 'Transdermal patch', 'Implant'])
    b2 = 'বিশেষ গুরুত্ব এই ডোজ ফর্মে। অন্য সব ক্যাটাগরির ক্ষেত্রেও BE স্টাডি আবশ্যক বলা হয়েছে।' if bn else 'Special focus on these dosage forms. The notice says BE is required for all other categories too.'
    f = 'সব লাইসেন্সপ্রাপ্ত ওষুধ উৎপাদনকারী প্রতিষ্ঠানের জন্য · বিজ্ঞপ্তি প্রকাশের তারিখ থেকে' if bn else 'For all licensed manufacturers · from the date of the notice'
    chips = ''.join(f'<span class=chip>{c}</span>' for c in ch)
    return f"""<div style="position:absolute;left:{70*u}px;top:{60*u}px;right:{70*u}px"><p class=ttl>{T}</p></div>
<div style="position:absolute;left:{70*u}px;top:{(190 if not bn else 200)*u}px;width:{690*u}px;height:{350*u}px" class=card><span class=n>1</span><h3>{a1}</h3><p>{a2}</p></div>
<div style="position:absolute;left:{800*u}px;top:{(190 if not bn else 200)*u}px;width:{730*u}px;height:{350*u}px" class=card><span class=n>2</span><h3>{b1}</h3><div>{chips}</div><p style="margin-top:{16*u}px">{b2}</p></div>
<p class=foot style="bottom:{110*u}px">{f}</p>"""
def nxt(lang, w, h, u):
    bn = lang == 'bn'
    T = 'বিজ্ঞপ্তিতে <i>যা এখনো নেই</i>' if bn else 'What the notice <i>does not say</i> (yet)'
    items = ([('বিদ্যমান নিবন্ধিত পণ্যের সময়সীমা', 'এখন যেসব পণ্য বাজারে আছে, তাদের জন্য কোনো সময়সীমা উল্লেখ নেই'),
              ('অনুমোদিত CRO-র তালিকা', 'কোন প্রতিষ্ঠান স্টাডি করতে পারবে, তালিকা নেই'),
              ('ছাড় বা biowaiver', 'কোন পণ্যে স্টাডি লাগবে না, সে কথা বলা নেই'),
              ('বাস্তবায়নের ধাপ', 'কোন ডোজ ফর্ম আগে, মূল্যায়ন কীভাবে, তা স্পষ্ট নয়')] if bn else
             [('Deadline for existing products', 'No transition period is stated for products already on the market'),
              ('List of approved CROs', 'No list of who may run the studies'),
              ('Exemptions or biowaivers', 'The notice does not mention any'),
              ('Rollout steps', 'Which dosage forms first, and how reviews work, is not spelled out')])
    cards = ''
    for i, (a, b) in enumerate(items):
        x = 70 + (i % 2) * 765; y = 195 + (i // 2) * 255
        cards += f'<div class=card style="position:absolute;left:{x*u}px;top:{y*u}px;width:{695*u}px;height:{225*u}px;padding:{26*u}px {32*u}px"><span class=n style="background:#173d43;color:#D8A84E">?</span><h3 style="margin:{8*u}px 0 {8*u}px">{a}</h3><p style="font-size:{(23 if not bn else 22)*u}px">{b}</p></div>'
    f = 'DGDA-র পরবর্তী স্পষ্টীকরণের দিকে নজর রাখুন' if bn else 'Watch for further DGDA clarification'
    return f"""<div style="position:absolute;left:{70*u}px;top:{55*u}px;right:{70*u}px"><p class=ttl>{T}</p></div>{cards}<p class=foot style="bottom:{44*u}px">{f}</p>"""
def doc(inner, lang, w, h, u):
    return f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body class={lang} style='--w:{w}px;--h:{h}px;--u:{u}'>{inner}</body>"
def stamp(im, scale_w):
    pl = Image.open('/tmp/pill_%s.png' % ('en')).convert('RGBA')
    return pl
def pill(im, lang, w):
    pl = Image.open(f'/tmp/pill_{lang}.png').convert('RGBA'); s = w / 1600 * 0.8
    pl = pl.resize((int(pl.width * s), int(pl.height * s)), Image.LANCZOS)
    m = int(w * 0.016); im = im.convert('RGBA'); im.alpha_composite(pl, (w - pl.width - m, im.height - pl.height - m)); return im.convert('RGB')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1600, 'height': 900})
    jobs = []
    for lang in ('en', 'bn'):
        sfx = '-bn' if lang == 'bn' else ''
        for key, fn in (('cover', cover), ('says', says), ('next', nxt)):
            jobs.append((lang, key, f'dn-{key}{sfx}.webp', fn, 1600, 900, 1.0))
        jobs.append((lang, 'social', f'dn-social-{lang}.jpg', cover, 1200, 630, 0.75))
    for lang, key, name, fn, w, h, u in jobs:
        pg.set_viewport_size({'width': w, 'height': h})
        pg.set_content(doc(fn(lang, w, h, u), lang, w, h, u)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
        tmp = '/tmp/dn_raw.png'; pg.screenshot(path=tmp)
        im = pill(Image.open(tmp).convert('RGB'), lang, w)
        if name.endswith('.jpg'): im.save(OUT / name, 'JPEG', quality=88, optimize=True)
        else: im.save(OUT / name, 'WEBP', quality=90, method=6)
        print(name)
    b.close()
card = Image.open(OUT / 'dn-social-en.jpg'); card.save(OUT / 'dn-card.webp', 'WEBP', quality=86, method=6)
card.resize((750, 394), Image.LANCZOS).save(OUT / 'dn-card-w750.webp', 'WEBP', quality=84, method=6)
