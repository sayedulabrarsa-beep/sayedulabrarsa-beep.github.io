#!/usr/bin/env python3
"""DGDA BE notice article: Abrar's 6 section pictures (1 Dec 2026) with EN/BN headings on the empty left side.
Source pictures: _src/qa3_images/src12/dn-photo-*.jpg. Output: dn-photo-*.webp and -bn.webp (1600x900)."""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[2]
FD = R / '_src/stability_images/fonts/'
D = R / 'assets/img/blog/dgda-be-notice'
def U(p): return 'data:font/woff2;base64,' + base64.b64encode((FD / p).read_bytes()).decode()
def I(p): return 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode()
ITEMS = [
 ("notice",   "THE NOTICE", "BE studies are now <i>required</i>", "DGDA notice, 29 Nov 2026. It applies from the date of the notice.",
              "বিজ্ঞপ্তি", "বায়োইকুইভ্যালেন্স এখন <i>বাধ্যতামূলক</i>", "ডিজিডিএ বিজ্ঞপ্তি, ২৯ নভেম্বর ২০২৬; জারির তারিখ থেকেই কার্যকর।"),
 ("report",   "NEW MOLECULES", "A full <i>BE report</i> with registration", "From a DGDA-approved CRO, following WHO standards.",
              "নতুন মলিকিউল", "নিবন্ধনের সঙ্গে পূর্ণ <i>BE রিপোর্ট</i>", "ডিজিডিএ-অনুমোদিত CRO থেকে, WHO মান অনুযায়ী।"),
 ("forms",    "GENERICS IN FOCUS", "Which products <i>come first</i>", "Oral tablets and capsules, modified-release, oral suspensions, patches and implants.",
              "জেনেরিকে বিশেষ নজর", "কোন পণ্যগুলো <i>আগে</i>", "মুখে খাওয়ার ট্যাবলেট-ক্যাপসুল, মডিফায়েড-রিলিজ, ওরাল সাসপেনশন, প্যাচ ও ইমপ্লান্ট।"),
 ("same",     "IN SIMPLE WORDS", "Same medicine, <i>same exposure</i>", "BE checks that a generic reaches the blood like the reference product.",
              "সহজ ভাষায়", "একই ওষুধ, রক্তে <i>একই মাত্রা</i>", "BE যাচাই করে, জেনেরিক ওষুধ রক্তে রেফারেন্স ওষুধের মতোই পৌঁছায় কি না।"),
 ("next",     "STILL OPEN", "Questions to <i>watch</i>", "Deadlines for existing products, the CRO list, exemptions and rollout steps.",
              "এখনও খোলা", "যে প্রশ্নগুলোর <i>উত্তর বাকি</i>", "বিদ্যমান পণ্যের সময়সীমা, CRO তালিকা, ছাড় ও বাস্তবায়নের ধাপ।"),
 ("counter",  "AT THE COUNTER", "What it means for <i>patients</i>", "The aim: generics with proof that they work like the reference medicine.",
              "ফার্মেসির কাউন্টারে", "রোগীর জন্য এর <i>অর্থ</i>", "লক্ষ্য: রেফারেন্স ওষুধের মতো কাজ করার প্রমাণসহ জেনেরিক ওষুধ।"),
]
CSS = f"""@font-face{{font-family:S;font-weight:800;src:url('{U('sora-latin-800-normal.woff2')}')}}
@font-face{{font-family:S;font-weight:600;src:url('{U('sora-latin-600-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;src:url('{U('noto-serif-bengali-bengali-800-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:600;src:url('{U('noto-serif-bengali-bengali-600-normal.woff2')}')}}
*{{box-sizing:border-box;margin:0}}
body{{width:1600px;height:900px;overflow:hidden;position:relative;font-family:S,B;color:#F7F1E6;background-size:cover;background-position:center}}
body.bn{{font-family:B,S}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(13,46,51,.72) 0,rgba(13,46,51,.45) 34%,rgba(13,46,51,0) 52%)}}
.t{{position:absolute;left:72px;top:50%;transform:translateY(-50%);width:470px}}
.k{{display:inline-block;font-weight:800;letter-spacing:.14em;font-size:21px;color:#173d43;background:#D8A84E;border-radius:999px;padding:9px 22px}}
.bn .k{{letter-spacing:.02em;font-size:23px}}
h1{{font-weight:800;font-size:54px;line-height:1.12;margin:24px 0 20px;text-shadow:0 2px 18px rgba(0,0,0,.25)}}
.bn h1{{font-size:50px;line-height:1.32}}
h1 i{{font-style:normal;color:#F3A06F}}
p{{font-weight:600;font-size:24px;line-height:1.45;color:#e2f0ec}}
.bn p{{font-size:24px;line-height:1.6}}
.c{{position:absolute;left:72px;bottom:46px;font-weight:600;font-size:20px;color:#D8A84E;letter-spacing:.02em}}"""
def page(bg, k, h, p, bn):
    cr = "© সাইয়্যেদুল আবরার · sayedulabrar.site" if bn else "© Sayedul Abrar · sayedulabrar.site"
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{"bn" if bn else ""}" style="background-image:url({bg})">'
            f'<div class="shade"></div><div class="t"><span class="k">{k}</span><h1>{h}</h1><p>{p}</p></div><div class="c">{cr}</div></body></html>')
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1600, 'height': 900})
    for key, k, h, p, kb, hb, pb in ITEMS:
        bg = I(R / '_src/qa3_images/src12' / f'dn-photo-{key}.jpg')
        for bn, args in ((False, (k, h, p)), (True, (kb, hb, pb))):
            pg.set_content(page(bg, *args, bn)); pg.wait_for_timeout(250)
            assert pg.evaluate("document.querySelector('.t').getBoundingClientRect().bottom") < 830, key
            out = D / f'dn-photo-{key}{"-bn" if bn else ""}.png'
            pg.screenshot(path=str(out))
    b.close()
from PIL import Image
for f in D.glob('dn-photo-*.png'):
    Image.open(f).convert('RGB').save(f.with_suffix('.webp'), 'WEBP', quality=82, method=6); f.unlink()
print('ok')
