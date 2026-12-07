#!/usr/bin/env python3
"""Premium 1200x630 thumbnails (Master Instruction V2.0): big bold headline in ONE article colour, tinted card,
art cropped from the existing picture on the right, EN + BN. Usage: python3 _src/rethumb.py [slug ...]"""
import asyncio, base64, io, json, os, sys, pathlib
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent
FD = os.environ.get("HS_DIR", "/home/claude/fonts/package/files")
INTER = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
OUT = R / "assets/img/thumbs"; OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(R / "_src"))
# slug: (art path, crop start fraction, normalise cream?, accent, badge EN, badge BN, title EN, title BN, sub EN, sub BN)
ITEMS = {
 "relative-risk-vs-absolute-risk": ("assets/img/blog/relative-risk-vs-absolute-risk/rr-card.webp", .50, True, "#345B88", "PHARMA BLOG · RESEARCH", "ফার্মা ব্লগ · গবেষণা", "Relative Risk vs Absolute Risk", "আপেক্ষিক ঝুঁকি বনাম পরম ঝুঁকি", "Read study results without being misled", "গবেষণার ফল পড়ুন বিভ্রান্ত না হয়ে"),
 "different-types-of-medicine-dosage-forms": ("assets/img/blog/dosage-forms/dosage-forms-social-en.jpg", .42, True, "#176C70", "PHARMA BLOG · BASICS", "ফার্মা ব্লগ · মৌলিক", "Medicine Dosage Forms", "ওষুধের ডোজ ফর্ম", "Tablets, capsules, liquids and more", "ট্যাবলেট, ক্যাপসুল, সিরাপ ও আরও"),
 "square-pharmaceuticals-company-profile-bangladesh": ("assets/img/blog/square-pharmaceuticals-company-profile-bangladesh/square-profile-card.webp", .40, True, "#1F5C73", "PHARMA BLOG · COMPANY", "ফার্মা ব্লগ · কোম্পানি", "Square Pharmaceuticals PLC", "স্কয়ার ফার্মাসিউটিক্যালস", "Company profile and top products", "কোম্পানি পরিচিতি ও শীর্ষ ব্র্যান্ড"),
 "bioequivalence-studies-how-generic-medicines-compared": ("assets/img/blog/bioequivalence-studies/bq-card.webp", .40, True, "#843D53", "PHARMA BLOG · GENERICS", "ফার্মা ব্লগ · জেনেরিক", "How Generic Medicines Are Compared", "জেনেরিক ওষুধ কীভাবে তুলনা হয়", "Bioequivalence: drug exposure, not looks", "জৈব-সমতুল্যতা: শরীরে ওষুধের পরিমাণ"),
 "pharmaceutical-regulatory-inspections-what-inspectors-check": ("assets/img/blog/regulatory-inspections/regulatory-inspections-card.webp", .44, False, "#4B5963", "PHARMA BLOG · REGULATION", "ফার্মা ব্লগ · নিয়ন্ত্রণ", "What Do Regulatory Inspectors Check?", "পরিদর্শকরা কী যাচাই করেন?", "Scope, evidence, findings and CAPA", "পরিধি, প্রমাণ, ফলাফল ও CAPA"),
 "out-of-specification-oos-results-pharma-investigation": ("assets/img/blog/oos-results/oos-card.webp", .40, False, "#5E4A8C", "PHARMA BLOG · QUALITY", "ফার্মা ব্লগ · মান", "Out-of-Specification (OOS) Results", "আউট-অফ-স্পেসিফিকেশন (OOS) ফল", "How failed tests are investigated", "ব্যর্থ পরীক্ষা কীভাবে তদন্ত হয়"),
 "pharmaceutical-cold-chain-medicines-storage-transport": ("assets/img/blog/cold-chain/cold-chain-card.webp", .40, True, "#1B6E8A", "PHARMA BLOG · SAFETY", "ফার্মা ব্লগ · নিরাপত্তা", "Pharmaceutical Cold Chain", "ফার্মাসিউটিক্যাল কোল্ড চেইন", "Keeping medicines cool, end to end", "ওষুধ ঠান্ডা রাখা, শুরু থেকে শেষ"),
 "pharmacogenetics-how-genes-affect-medicine-response": ("assets/img/blog/pharmacogenetics/pharmacogenetics-social-en.jpg", .44, True, "#A83F58", "PHARMA BLOG · GENETICS", "ফার্মা ব্লগ · জিনতত্ত্ব", "Can Your Genes Change Medicine Response?", "জিন কি ওষুধের প্রতিক্রিয়া বদলায়?", "Gene-drug links and testing limits", "জিন-ওষুধ সম্পর্ক ও পরীক্ষার সীমা"),
 "pharmaceutical-marketing-strategy-bangladesh": ("assets/img/blog/pharma-marketing-strategy/pharma-marketing-strategy-card.webp", .52, True, "#B8641A", "PHARMA BLOG · MARKETING", "ফার্মা ব্লগ · মার্কেটিং", "Pharma Marketing Strategy in Bangladesh", "বাংলাদেশে ফার্মা মার্কেটিং কৌশল", "A practical, ethical framework", "একটি বাস্তব ও নৈতিক কাঠামো"),
 "clinical-trial-phases-explained": ("assets/img/blog/clinical-trial-phases/clinical-trial-phases-card.webp", .44, True, "#38734E", "PHARMA BLOG · RESEARCH", "ফার্মা ব্লগ · গবেষণা", "Clinical Trial Phases Explained", "ক্লিনিক্যাল ট্রায়ালের ধাপ", "From first-in-human to post-marketing", "প্রথম মানব-পরীক্ষা থেকে বাজার-পরবর্তী"),
 "ppi-acid-medicine-market-bangladesh": ("assets/img/blog/ppi-acid-medicine-market-bangladesh/acid-medicine-spending-1-in-8-taka-bangladesh-en-card.webp", .40, True, "#A8412D", "PHARMA BLOG · MARKET", "ফার্মা ব্লগ · বাজার", "1 in Every 8 Taka on Acid Medicine", "প্রতি ৮ টাকায় ১ টাকা অ্যাসিডের ওষুধে", "Bangladesh's acid-reducing market", "বাংলাদেশের অ্যাসিড-কমানো ওষুধের বাজার"),
 "pharmaceutical-product-management-bangladesh": ("assets/img/blog/pharma-product-management/pharma-product-management-card.webp", .48, True, "#454F91", "PHARMA BLOG · MARKETING", "ফার্মা ব্লগ · মার্কেটিং", "Pharmaceutical Product Management", "ফার্মাসিউটিক্যাল প্রোডাক্ট ম্যানেজমেন্ট", "From market insight to brand growth", "বাজার-বোঝা থেকে ব্র্যান্ডের প্রবৃদ্ধি"),
 "biosimilars-explained": ("assets/img/blog/biosimilars/biosimilars-social-en.jpg", .47, True, "#66743C", "PHARMA BLOG · BIOLOGICS", "ফার্মা ব্লগ · বায়োলজিক", "Biosimilars Explained", "বায়োসিমিলার ব্যাখ্যা", "Highly similar, carefully compared", "অত্যন্ত সদৃশ, সতর্কভাবে তুলনা করা"),
 "pharmacovigilance-medicine-safety-monitoring": ("assets/img/blog/pharmacovigilance/pharmacovigilance-card.webp", .47, True, "#96516F", "PHARMA BLOG · SAFETY", "ফার্মা ব্লগ · নিরাপত্তা", "How Are Medicines Monitored for Safety?", "ওষুধের নিরাপত্তা কীভাবে পর্যবেক্ষণ হয়?", "Pharmacovigilance and the DGDA system", "ফার্মাকোভিজিল্যান্স ও ডিজিডিএ ব্যবস্থা"),
 "what-is-the-pharmaceutical-industry": ("assets/img/blog/pharma-industry/pharma-industry-cover-thumb.webp", .44, True, "#79563B", "PHARMA BLOG · INDUSTRY", "ফার্মা ব্লগ · শিল্প", "How the Pharmaceutical Industry Works", "ফার্মাসিউটিক্যাল শিল্প কীভাবে চলে", "From research to the pharmacy shelf", "গবেষণা থেকে ফার্মেসির তাক"),
 "glucosamine-alzheimers-nature-metabolism-study": ("assets/img/blog/glucosamine-alzheimers/glucosamine-and-alzheimers-nature-metabolism-study-cover.webp", .45, True, "#2F7D63", "PHARMA BLOG · RESEARCH", "ফার্মা ব্লগ · গবেষণা", "Glucosamine and Alzheimer's", "গ্লুকোজামিন ও আলঝেইমার", "A study signal, not a verdict", "একটি গবেষণা-ইঙ্গিত, রায় নয়"),
 "mpox-symptoms-transmission-prevention-bangladesh": ("assets/img/health/mpox-awareness/mpox-cover.webp", .36, True, "#68458A", "HEALTH TIPS · INFECTION", "হেলথ টিপস · সংক্রমণ", "Mpox: Symptoms, Spread and Prevention", "Mpox: লক্ষণ, ছড়ানো ও প্রতিরোধ", "Facts, not fear, for Bangladesh", "ভয় নয়, তথ্য, বাংলাদেশের জন্য"),
 "dengue-danger-signs-when-to-go-to-hospital": ("assets/img/health/dengue-danger-signs-when-to-go-to-hospital/dengue-danger-signs-cover.webp", .30, False, "#B94F36", "HEALTH TIPS · FEVER", "হেলথ টিপস · জ্বর", "Dengue: Danger Signs", "ডেঙ্গু: বিপদের লক্ষণ", "When to go to hospital", "কখন হাসপাতালে যাবেন"),
 "child-cold-or-pneumonia-danger-signs": ("assets/img/health/child-cold-or-pneumonia-danger-signs/child-cold-or-pneumonia-cover.webp", .50, False, "#315D80", "HEALTH TIPS · CHILD HEALTH", "হেলথ টিপস · শিশুর স্বাস্থ্য", "Child's Cold or Pneumonia?", "শিশুর সর্দি, নাকি নিউমোনিয়া?", "Signs parents must not miss", "যে লক্ষণ অভিভাবকের জানা জরুরি"),
}
KEEP = {"mpox-symptoms-transmission-prevention-bangladesh", "dengue-danger-signs-when-to-go-to-hospital", "child-cold-or-pneumonia-danger-signs"}
CROPB = {"dengue-danger-signs-when-to-go-to-hospital": .74, "child-cold-or-pneumonia-danger-signs": .75}
def font(path):
    return "data:font/woff2;base64," + base64.b64encode(open(path, "rb").read()).decode() if str(path).endswith("woff2") else "data:font/otf;base64," + base64.b64encode(open(path, "rb").read()).decode()
def uri(im, q=92):
    b = io.BytesIO(); im.convert("RGB").save(b, "JPEG", quality=q); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
def mix(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x * (1 - t) + y * t) for x, y in zip(a, b))
ARTS = {a["slug"]: a["img"].split("?")[0].lstrip("/") for a in json.load(open(R / "assets/articles.json"))}
def art(path, frac, norm, slug=None):
    p = R / (ARTS[slug] if slug in ARTS and slug not in KEEP else path)
    if not p.exists():
        alt = [f for f in p.parent.glob(p.stem.replace("-w750", "") + ".*")]; p = alt[0] if alt else p
    im = Image.open(p).convert("RGB"); w, h = im.size
    if norm:
        px = [im.getpixel((x, y)) for x in range(3, int(w*.03)+3, 3) for y in range(int(h*.35), int(h*.95), max(h//12, 1))]
        cr = [sorted(q[i] for q in px)[len(px)//2] for i in range(3)]
        if min(cr) > 215:
            lut = [[min(255, round(v * 255 / cr[i])) for v in range(256)] for i in range(3)]
            r, g, b = im.split(); im = Image.merge("RGB", (r.point(lut[0]), g.point(lut[1]), b.point(lut[2])))
        else: norm = False
    im = im.crop((int(w * frac), 0, w, int(h * (.5 if slug == "out-of-specification-oos-results-pharma-investigation" else CROPB.get(slug, .86)))))
    return uri(im), norm, im.size
def page(slug, L):
    pth, frac, norm, A, bE, bB, tE, tB, sE, sB = ITEMS[slug]; bn = L == "bn"
    u, norm, (cw, ch) = art(pth, frac, norm, slug)
    badge, title, sub = (bB, tB, sB) if bn else (bE, tE, sE)
    BG = mix("#FCF8F0", A, .075)
    pic_w = 650
    return f"""<style>@font-face{{font-family:MR;font-weight:800;src:url({font(FD+"/manrope-latin-800-normal.woff2")})}}
@font-face{{font-family:HS;font-weight:700;src:url({font(FD+"/hind-siliguri-bengali-700-normal.woff2")})}}
@font-face{{font-family:HS;font-weight:500;src:url({font(FD+"/hind-siliguri-bengali-500-normal.woff2")})}}
@font-face{{font-family:IN;font-weight:500;src:url({font(INTER)})}}
body{{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;background:{BG}}}
.pic{{position:absolute;right:0;top:0;height:630px;width:{pic_w}px;object-fit:cover;object-position:center;{'mix-blend-mode:multiply;' if norm else ''}-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 18%)}}
.t{{position:absolute;left:46px;top:0;height:630px;width:510px;display:flex;flex-direction:column;justify-content:center}}
.b{{align-self:flex-start;background:{A};color:#FFF8EC;font:700 {24 if bn else 20}px {'HS' if bn else 'IN'},sans-serif;letter-spacing:{0 if bn else 2}px;padding:8px 20px;border-radius:30px;margin-bottom:24px}}
h1{{margin:0;color:{A};font:{700 if bn else 800} {60 if bn else 58}px/{1.2 if bn else 1.08} {'HS' if bn else 'MR'},sans-serif}}
p{{margin:20px 0 0;color:#253238;font:500 {30 if bn else 28}px/1.35 {'HS' if bn else 'IN'},sans-serif}}
.c{{position:absolute;left:46px;bottom:30px;color:{A};font:500 21px IN,sans-serif}}</style>
<img class="pic" src="{u}"><div class="t"><div class="b">{badge}</div><h1>{title}</h1><p>{sub}</p></div><div class="c">By Sayedul Abrar</div>"""
async def main(only):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={"width": 1200, "height": 630})
        for slug in ITEMS:
            if only and slug not in only: continue
            for L in ("en", "bn"):
                await pg.set_content(page(slug, L)); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
                await pg.screenshot(path="/tmp/_rt.png")
                Image.open("/tmp/_rt.png").convert("RGB").save(OUT / f"{slug}-{L}.jpg", quality=90)
            print("thumb", slug)
        await br.close()
if __name__ == "__main__": asyncio.run(main(sys.argv[1:]))
