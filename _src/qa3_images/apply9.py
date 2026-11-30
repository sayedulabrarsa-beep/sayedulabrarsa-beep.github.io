#!/usr/bin/env python3
"""Relative vs Absolute Risk: add the 10 pictures, key-takeaways section, alt/captions/SEO, sitemap, feed, cards, stacks."""
import re, json, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent.parent
SITE = "https://sayedulabrar.site"; V = "?v=rr-20261130"; TODAY = "2026-11-30"
AIEN, AIBN = " AI-generated photo-style illustration.", " AI-তৈরি ছবি-ধাঁচের চিত্র।"
D = "/assets/img/blog/relative-absolute-risk/"
def esc(s): return html.escape(s, quote=True)
src = (R / "_src/qa3_images/apply8.py").read_text(encoding="utf-8"); a = src.index("def io("); b = src.index("\n", a); exec(src[a:b])  # io()
a = src.index("def seo("); b = src.index("def w750("); exec(src[a:b])
KEYS = ["cover", "risk", "absolute", "relative", "diff", "nnt", "both", "mistakes", "checklist", "take"]
ALT = {
 "cover": ("Relative risk vs absolute risk: brass balance scales with a stack of tablets in one pan and a single tablet in the other, beside a clipboard and pen. By pharmacist Sayedul Abrar.", "Relative risk বনাম absolute risk: পিতলের দাঁড়িপাল্লার এক পাল্লায় ট্যাবলেটের স্তূপ, অন্য পাল্লায় একটি ট্যাবলেট, পাশে ক্লিপবোর্ড ও কলম। ফার্মাসিস্ট সাইয়্যেদুল আবরার।"),
 "risk": ("What does risk mean in a study? A grid of 100 white tablets with two coral tablets, showing a few events among many people at risk.", "গবেষণায় risk বলতে কী বোঝায়? ১০০টি সাদা ট্যাবলেটের গ্রিডে দুটি কমলা ট্যাবলেট, যা ঝুঁকিতে থাকা অনেক মানুষের মধ্যে অল্প কয়েকটি ঘটনা বোঝায়।"),
 "absolute": ("Absolute risk explained: two glass jars of white beads, one with more coral beads than the other, comparing the number of events in two groups.", "Absolute risk ব্যাখ্যা: সাদা পুঁতিভরা দুটি কাচের জার, একটিতে অন্যটির চেয়ে বেশি কমলা পুঁতি, যা দুই গ্রুপের ঘটনার সংখ্যার তুলনা বোঝায়।"),
 "relative": ("Relative risk explained: two stacks of teal blocks, the right stack about half the height of the left, like a risk ratio of 0.5.", "Relative risk ব্যাখ্যা: সবুজ-নীল ব্লকের দুটি স্তূপ, ডানটি বাঁটির প্রায় অর্ধেক উচ্চতার, যেন ০.৫ risk ratio।"),
 "diff": ("The same relative reduction, a different absolute benefit: a tall coral level halved in one pair of measuring cylinders and a nearly empty level halved in the other.", "একই relative reduction, ভিন্ন absolute উপকার: এক জোড়া মাপের সিলিন্ডারে উঁচু কমলা স্তর অর্ধেক হচ্ছে, অন্য জোড়ায় প্রায় ফাঁকা স্তর অর্ধেক হচ্ছে।"),
 "nnt": ("Number needed to treat (NNT): a 10 by 10 grid of white figures with one coral figure, showing how many people are treated for one to benefit.", "Number needed to treat (NNT): সাদা প্রতীকের ১০×১০ গ্রিডে একটি কমলা প্রতীক, যা একজনের উপকারের জন্য কতজনকে চিকিৎসা দিতে হয় তা বোঝায়।"),
 "both": ("Why both measures matter: a magnifying glass over a teal bar chart beside a kitchen scale holding a coral tablet.", "দুটি পরিমাপই কেন জরুরি: সবুজ-নীল বার চার্টের ওপর ম্যাগনিফাইং গ্লাস, পাশে কমলা ট্যাবলেটসহ রান্নাঘরের স্কেল।"),
 "mistakes": ("Common mistakes when reading risk results: five cards showing coins, a die, an hourglass, a magnifying glass and a sliding ruler.", "ঝুঁকির ফল পড়ার সাধারণ ভুল: কয়েন, ছক্কা, বালুঘড়ি, ম্যাগনিফাইং গ্লাস ও স্লাইডিং রুলার দেখানো পাঁচটি কার্ড।"),
 "checklist": ("A five-step reading checklist: a spiral notebook with five coral tabs, a printed paper with a chart, reading glasses, a pen and a desk lamp.", "পড়ার পাঁচ ধাপের চেকলিস্ট: পাঁচটি কমলা ট্যাবসহ স্পাইরাল নোটবুক, চার্টসহ ছাপা কাগজ, চশমা, কলম ও টেবিল ল্যাম্প।"),
 "take": ("Key takeaways on relative and absolute risk: a glowing light bulb on books beside a clipboard checklist, tablets and a stethoscope.", "Relative ও absolute risk-এর মূল কথা: বইয়ের ওপর জ্বলন্ত বাল্ব, পাশে চেকলিস্ট ক্লিপবোর্ড, ট্যাবলেট ও স্টেথোস্কোপ।"),
}
ALT["relative"] = (ALT["relative"][0], ALT["relative"][1].replace("বাঁটির", "বাঁদিকেরটির"))
CAP = {
 "cover": ("Relative and absolute risk answer different questions.", "Relative ও absolute risk আলাদা প্রশ্নের উত্তর দেয়।"),
 "risk": ("Risk is the proportion of people with the event during a stated period.", "Risk হলো নির্দিষ্ট সময়ে ঘটনাটি ঘটা মানুষের অনুপাত।"),
 "absolute": ("Absolute risk is the chance of the event in one group; compare both groups.", "Absolute risk হলো একটি গ্রুপে ঘটনার সম্ভাবনা; দুই গ্রুপই তুলনা করুন।"),
 "relative": ("Relative risk compares two risks as a ratio.", "Relative risk দুটি ঝুঁকিকে অনুপাত হিসেবে তুলনা করে।"),
 "diff": ("The same relative cut can prevent many events or only a few, depending on the starting risk.", "শুরুর ঝুঁকির ওপর নির্ভর করে একই relative কমায় অনেক বা অল্প ঘটনা রোধ হতে পারে।"),
 "nnt": ("NNT is 1 divided by the absolute risk reduction (as a proportion).", "NNT হলো absolute risk reduction (অনুপাত হিসেবে) দিয়ে ১-কে ভাগ করা।"),
 "both": ("Relative shows strength; absolute shows real-world size.", "Relative দেখায় প্রভাবের শক্তি; absolute দেখায় বাস্তব পরিমাণ।"),
 "mistakes": ("Watch for percentage points, odds and hazard ratios, uncertainty and time horizon.", "শতাংশ-পয়েন্ট, odds ও hazard ratio, অনিশ্চয়তা এবং সময়সীমার দিকে নজর রাখুন।"),
 "checklist": ("A short routine to use whenever a paper or headline reports a risk reduction.", "কোনো paper বা শিরোনামে ঝুঁকি কমার কথা থাকলে অনুসরণ করার ছোট রুটিন।"),
 "take": ("Always ask: relative to what, how many people, over what time?", "সবসময় জিজ্ঞাসা করুন: কীসের তুলনায়, কতজন মানুষ, কত সময়ে?"),
}
TAKE = {"en": ("9. Key takeaways", "Key takeaways", ["Risk is the number of people with the event divided by the number at risk, over a stated period.", "Absolute risk shows the size of a difference; relative risk shows proportional change.", "The same relative reduction can mean very different absolute benefits when the baseline risk differs.", "Absolute risk reduction is the difference between the two risks; NNT is 1 divided by that difference (as a proportion).", "Before trusting a result, check the outcome, comparator, baseline risk, time period and confidence interval."]),
        "bn": ("৯. মূল কথা", "মূল কথা", ["Risk হলো নির্দিষ্ট সময়ে ঘটনাটি ঘটা মানুষের সংখ্যাকে ঝুঁকিতে থাকা মানুষের সংখ্যা দিয়ে ভাগ করা।", "Absolute risk পার্থক্যের আকার দেখায়; relative risk দেখায় আনুপাতিক পরিবর্তন।", "শুরুর ঝুঁকি আলাদা হলে একই relative reduction-এর absolute উপকার অনেক আলাদা হতে পারে।", "Absolute risk reduction হলো দুই ঝুঁকির পার্থক্য; NNT হলো সেই পার্থক্য (অনুপাত হিসেবে) দিয়ে ১-কে ভাগ।", "ফলাফল বিশ্বাস করার আগে outcome, comparator, শুরুর ঝুঁকি, সময়কাল ও confidence interval দেখে নিন।"])}
def fig(k, lang, hero=False):
    b = lang == "bn"; n = "" if not b else "-bn"
    return f'<figure class="rr-figure"><img src="{D}rr-{k}{n}.webp{V}" alt="{esc(ALT[k][b])}" width="1600" height="900" {"fetchpriority=\"high\"" if hero else "loading=\"lazy\""} decoding="async"><figcaption>{CAP[k][b]}{AIBN if b else AIEN}</figcaption></figure>'
def page(lang):
    p = R / f"blog/relative-risk-vs-absolute-risk{'' if lang=='en' else '-bangla'}/index.html"; h = p.read_text(encoding="utf-8"); b = lang == "bn"
    if "rr-cover" in h: return
    figs = re.findall(r'<figure class="rr-figure">.*?</figure>', h, re.S); assert len(figs) == 2
    cmp_fig, steps_fig = figs
    h = h.replace(cmp_fig, fig("cover", lang, True), 1)
    def after_h2(h, sec, new):
        m = re.search(r'(<section id="' + sec + r'"><h2>.*?</h2>)', h, re.S); assert m, sec
        return h[:m.end()] + new + h[m.end():]
    for sec, k in (("risk", "risk"), ("absolute", "absolute"), ("relative", "relative"), ("arr-nnt", "nnt"), ("both", "both"), ("mistakes", "mistakes")): h = after_h2(h, sec, fig(k, lang))
    h = after_h2(h, "same-effect", fig("diff", lang) + cmp_fig)
    h = h.replace(steps_fig, "", 1); h = after_h2(h, "checklist", fig("checklist", lang) + steps_fig)
    t = TAKE[lang]
    sec = f'<section id="takeaways"><h2>{t[0]}</h2>{fig("take", lang)}<ul>' + "".join(f"<li>{x}</li>" for x in t[2]) + "</ul></section>"
    i = h.index('<section id="faqs">'); h = h[:i] + sec + h[i:]
    m = re.search(r'<li><a href="#faqs">', h); h = h[:m.start()] + f'<li><a href="#takeaways">{t[1]}</a></li>' + h[m.start():]
    og = ALT["cover"][b].split(" By pharmacist")[0].split(" ফার্মাসিস্ট সাইয়্যেদুল")[0]
    h = seo(h, "rr", D, lang, KEYS, og)
    h = h.replace(f"{SITE}{D}rr-social-{lang}.jpg{V}", f"{SITE}{D}rr-social-{lang}.jpg{V}")
    p.write_text(h, encoding="utf-8")
for l in ("en", "bn"): page(l)
# sitemap + feed
sm = (R / "sitemap.xml").read_text(encoding="utf-8"); fd = (R / "blog/feed.xml").read_text(encoding="utf-8")
for lang in ("en", "bn"):
    loc = f"{SITE}/blog/relative-risk-vs-absolute-risk{'' if lang=='en' else '-bangla'}/"; m = re.search(r"<url><loc>" + re.escape(loc) + r"</loc>.*?</url>", sm, re.S); assert m
    lm = re.search(r"<lastmod>[^<]*</lastmod>", m.group(0)).group(0)
    t = lambda k: html.escape(ALT[k][lang != "en"].split(":")[0].split("?")[0], quote=False)
    im = f"<image:image><image:loc>{SITE}{D}rr-social-{lang}.jpg</image:loc><image:title>{t('cover')}</image:title></image:image>" + "".join(f"<image:image><image:loc>{SITE}{D}rr-{k}{'' if lang=='en' else '-bn'}.webp</image:loc><image:title>{t(k)}</image:title></image:image>" for k in KEYS)
    sm = sm[:m.start()] + f"<url><loc>{loc}</loc>{lm}{im}</url>" + sm[m.end():]
    f = R / f"assets/img/blog/relative-absolute-risk/rr-social-{lang}.jpg"
    fd, n = re.subn(r'(<link>' + re.escape(loc) + r'</link>(?:(?!</item>).)*?)<enclosure[^>]*/>', lambda mm: mm.group(1) + f'<enclosure url="{SITE}{D}{f.name}" type="image/jpeg" length="{f.stat().st_size}"/>', fd, count=1, flags=re.S); assert n == 1, loc
(R / "sitemap.xml").write_text(sm, encoding="utf-8"); (R / "blog/feed.xml").write_text(fd, encoding="utf-8")
for fp in ("assets/articles.json", "_src/data/articles.json"):
    t = (R / fp).read_text(encoding="utf-8"); t = re.sub(r'("slug": "relative-risk-vs-absolute-risk".*?"img": ")[^"]*"', lambda m: m.group(1) + f"{D}rr-card.webp\"", t, count=1, flags=re.S); (R / fp).write_text(t, encoding="utf-8")
t = (R / "blog/index.html").read_text(encoding="utf-8")
t = t.replace(f"{D}risk-comparison-en-w750.webp", f"{D}rr-card-w750.webp").replace(f"{SITE}{D}risk-comparison-en-social.jpg", f"{SITE}{D}rr-social-en.jpg").replace(f"{SITE}{D}risk-comparison-bn-social.jpg", f"{SITE}{D}rr-social-bn.jpg").replace(f'data-bn-img="{D}risk-comparison-bn-social.jpg"', f'data-bn-img="{D}rr-social-bn.jpg"')
(R / "blog/index.html").write_text(t, encoding="utf-8")
print("ok")
