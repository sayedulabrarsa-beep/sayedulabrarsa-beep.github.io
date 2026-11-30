#!/usr/bin/env python3
"""Research-paper + Bioequivalence articles: add the user's pictures, alt/captions, SEO, sitemap, feed, cards."""
import re, json, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent.parent
SITE = "https://sayedulabrar.site"; V = "?v=p3-20261130"; TODAY = "2026-11-30"
AIEN, AIBN = " AI-generated photo-style illustration.", " AI-তৈরি ছবি-ধাঁচের চিত্র।"
def esc(s): return html.escape(s, quote=True)
src = (R / "_src/qa3_images/apply8.py").read_text(encoding="utf-8"); a = src.index("def io("); b = src.index("\n", a); exec(src[a:b])
a = src.index("def seo("); b = src.index("def w750("); exec(src[a:b])
SETS = {
 "rp": dict(dir="read-medical-research", slug="how-to-read-medical-research-paper", fig="rp-figure", keys=["cover", "question", "design", "abstract", "methods", "results", "bias", "transp", "applic", "routine"],
  sec={"question": "question", "design": "study-design", "abstract": "abstract", "methods": "methods", "results": "results", "bias": "bias", "transp": "transparency", "applic": "applicability", "routine": "routine"},
  old=("research-paper-cover-en-social", "research-paper-cover-bn-social", "research-paper-cover-en-social-w750"),
  ALT={
   "cover": ("How to read a medical research paper: an open journal with a teal highlighter, a coral tab and reading glasses on a desk, with a cup of tea nearby. By pharmacist Sayedul Abrar.", "মেডিকেল রিসার্চ পেপার কীভাবে পড়বেন: ডেস্কে খোলা জার্নাল, তাতে সবুজ-নীল হাইলাইটার, কমলা ট্যাব ও পড়ার চশমা, পাশে এক কাপ চা। ফার্মাসিস্ট সাইয়্যেদুল আবরার।"),
   "question": ("Start with the research question: a coral question-mark paper clip on a blank card beside four linked teal puzzle tokens.", "গবেষণার প্রশ্ন দিয়ে শুরু করুন: ফাঁকা কার্ডে কমলা প্রশ্নচিহ্ন আকৃতির পেপার ক্লিপ, পাশে জোড়া লাগানো চারটি সবুজ-নীল ধাঁধার টুকরো।"),
   "design": ("Identify the study design: brass balance scales, a winding path with pins, two jars of teal and coral tablets and a stack of binders on a shelf.", "গবেষণার ধরন শনাক্ত করুন: তাকে পিতলের দাঁড়িপাল্লা, পিনসহ আঁকাবাঁকা পথ, সবুজ-নীল ও কমলা ট্যাবলেটের দুটি জার এবং বাইন্ডারের স্তূপ।"),
   "abstract": ("The abstract is only a summary: a small closed book with a coral ribbon bookmark resting on a thick stack of paper.", "Abstract শুধু সারসংক্ষেপ: মোটা কাগজের স্তূপের ওপর কমলা ফিতার বুকমার্কসহ ছোট বন্ধ বই।"),
   "methods": ("Examine the methods: a teal tray holding a blister pack of white tablets, a stopwatch and a blank clipboard.", "Methods যাচাই করুন: সবুজ-নীল ট্রেতে সাদা ট্যাবলেটের ব্লিস্টার প্যাক, স্টপওয়াচ ও ফাঁকা ক্লিপবোর্ড।"),
   "results": ("Interpret the results beyond the headline: a magnifying glass over a teal bar chart, with a coral pencil beside it.", "শিরোনামের বাইরে ফলাফল পড়ুন: সবুজ-নীল বার চার্টের ওপর ম্যাগনিফাইং গ্লাস, পাশে কমলা পেনসিল।"),
   "bias": ("Look for bias and limitations: a spirit level and a wooden ruler with a coral tag on a desk.", "Bias ও সীমাবদ্ধতা খুঁজুন: ডেস্কে স্পিরিট লেভেল এবং কমলা ট্যাগসহ কাঠের রুলার।"),
   "transp": ("Check transparency and reporting: a clear glass panel in front of a stack of clipped documents, with a coral open envelope.", "স্বচ্ছতা ও রিপোর্টিং যাচাই করুন: ক্লিপ আঁটা কাগজের স্তূপের সামনে স্বচ্ছ কাচের ফলক, পাশে কমলা খোলা খাম।"),
   "applic": ("Ask whether the findings apply: a teal paper map of Bangladesh with a coral location pin and a white tablet, beside a stethoscope.", "ফলাফল প্রযোজ্য কি না জিজ্ঞাসা করুন: কমলা লোকেশন পিনসহ বাংলাদেশের সবুজ-নীল কাগজের মানচিত্র, একটি সাদা ট্যাবলেট ও পাশে স্টেথোস্কোপ।"),
   "routine": ("A five-step reading routine: five cream stepping stones across a teal pond toward a glowing coral lantern.", "পড়ার পাঁচ ধাপের রুটিন: সবুজ-নীল পুকুরের ওপর পাঁচটি ক্রিম রঙের পাথর, শেষে জ্বলন্ত কমলা লণ্ঠন।")},
  CAP={
   "cover": ("A practical way to read a paper without being misled by the headline.", "শিরোনামে বিভ্রান্ত না হয়ে পেপার পড়ার ব্যবহারিক উপায়।"),
   "question": ("Write the research question in one sentence and check its PICO elements.", "গবেষণার প্রশ্ন এক বাক্যে লিখুন এবং PICO উপাদানগুলো দেখুন।"),
   "design": ("The design shapes what a study can and cannot show.", "গবেষণার ধরন ঠিক করে একটি study কী দেখাতে পারে আর কী পারে না।"),
   "abstract": ("The abstract is a summary, not the evidence itself.", "Abstract সারসংক্ষেপ, প্রমাণ নয়।"),
   "methods": ("Check who took part, how many, and compared with what.", "কারা অংশ নিয়েছে, কতজন এবং কীসের সঙ্গে তুলনা, তা দেখুন।"),
   "results": ("Look at the size of the effect and its uncertainty, not only the headline.", "শুধু শিরোনাম নয়, প্রভাবের আকার ও অনিশ্চয়তাও দেখুন।"),
   "bias": ("Ask where bias or confounding could have crept in.", "কোথায় bias বা confounding ঢুকতে পারে, তা ভাবুন।"),
   "transp": ("Registration, funding, conflicts of interest and data access.", "Registration, অর্থায়ন, স্বার্থের সংঘাত ও ডেটার প্রাপ্যতা।"),
   "applic": ("A sound result still has to fit your patient, country and setting.", "ভালো ফলাফলও আপনার রোগী, দেশ ও পরিবেশের সঙ্গে মিলতে হবে।"),
   "routine": ("Question, design, methods, results, applicability.", "প্রশ্ন, ধরন, methods, results, প্রযোজ্যতা।")}),
 "bq": dict(dir="bioequivalence", slug="bioequivalence-studies-how-generic-medicines-compared", fig="be-figure", keys=["cover", "meaning", "why", "pk", "design", "washout", "ci", "waiver", "dgda", "take"],
  sec={"meaning": "what-is-bioequivalence", "why": "why-study", "pk": "what-measured", "design": "study-design", "ci": "eighty-twenty-five", "waiver": "biowaiver", "dgda": "bangladesh-dgda", "take": "what-results-mean"},
  old=("bioequivalence-cover-social", "bioequivalence-cover-social", "bioequivalence-cover-social-w750"),
  ALT={
   "cover": ("Bioequivalence studies: two glass jars of white tablets balanced on a teal scale, with a blister pack and books nearby. By pharmacist Sayedul Abrar.", "Bioequivalence study: সবুজ-নীল দাঁড়িপাল্লায় সাদা ট্যাবলেটভরা দুটি কাচের জার, পাশে ব্লিস্টার প্যাক ও বই। ফার্মাসিস্ট সাইয়্যেদুল আবরার।"),
   "meaning": ("What bioequivalence means: two matching jars of white tablets on a level teal scale with an equals sign at the pivot.", "Bioequivalence-এর অর্থ: সমান অবস্থানের সবুজ-নীল দাঁড়িপাল্লায় সাদা ট্যাবলেটভরা দুটি একই রকম জার, মাঝখানে সমান চিহ্ন।"),
   "why": ("Why bioequivalence studies are needed: a stethoscope beside a stack of documents with five icon tabs (magnifier, flask, chart, scales, target) and a laptop showing a chart.", "Bioequivalence study কেন দরকার: স্টেথোস্কোপের পাশে পাঁচটি আইকন ট্যাবসহ (ম্যাগনিফায়ার, ফ্লাস্ক, চার্ট, দাঁড়িপাল্লা, লক্ষ্যবস্তু) কাগজের স্তূপ এবং চার্টসহ ল্যাপটপ।"),
   "pk": ("AUC, Cmax and Tmax: a laptop showing a concentration–time curve with labelled markers for the peak (Cmax), the time of the peak (Tmax) and the area under the curve (AUC).", "AUC, Cmax ও Tmax: ল্যাপটপের পর্দায় concentration–time curve, যাতে peak (Cmax), peak-এর সময় (Tmax) ও curve-এর নিচের ক্ষেত্র (AUC) চিহ্নিত।"),
   "design": ("A typical crossover design: the test product (T) and reference product (R) separated by a washout, shown as Sequence 1 (T then R) and Sequence 2 (R then T), with a blister pack and blood sample tubes.", "সাধারণ crossover design: মাঝে washout রেখে test (T) ও reference (R) product, Sequence 1 (T তারপর R) ও Sequence 2 (R তারপর T) হিসেবে দেখানো; পাশে ব্লিস্টার প্যাক ও রক্তের নমুনার টিউব।"),
   "washout": ("The washout period: a clipboard comparing two capsules across a row of volunteers, with a magnifying glass, an hourglass and a blister pack of tablets.", "Washout পর্যায়: একসারি স্বেচ্ছাসেবকের ওপর দুটি ক্যাপসুলের তুলনা দেখানো ক্লিপবোর্ড, পাশে ম্যাগনিফাইং গ্লাস, বালুঘড়ি ও ট্যাবলেটের ব্লিস্টার প্যাক।"),
   "ci": ("The 80–125% interval: a 90% confidence interval bar with a diamond marker sitting inside the 80% and 125% limits, on a clipboard with a magnifying glass and tablets.", "৮০–১২৫% সীমা: ক্লিপবোর্ডে ৮০% ও ১২৫% সীমার ভেতরে ডায়মন্ড চিহ্নসহ ৯০% confidence interval বার, পাশে ম্যাগনিফাইং গ্লাস ও ট্যাবলেট।"),
   "waiver": ("Biowaivers: a laboratory dissolution tester with beakers and paddles beside books, tablets, a blister pack and capsules.", "Biowaiver: বই, ট্যাবলেট, ব্লিস্টার প্যাক ও ক্যাপসুলের পাশে বিকার ও প্যাডলসহ ল্যাবরেটরির dissolution টেস্টার।"),
   "dgda": ("Bangladesh DGDA context: books, a checklist clipboard, a wooden stamp, a tablet strip and a bottle in front of a government-style building with the Bangladesh flag.", "বাংলাদেশে DGDA-এর প্রেক্ষাপট: বাংলাদেশের পতাকাসহ সরকারি ধাঁচের ভবনের সামনে বই, চেকলিস্ট ক্লিপবোর্ড, কাঠের সিল, ট্যাবলেটের স্ট্রিপ ও একটি বোতল।"),
   "take": ("What a bioequivalence result can tell you: a clipboard checklist with ticks beside medicine boxes, blister packs, a magnifier and laboratory glassware.", "BE result কী জানায়: ওষুধের বাক্স, ব্লিস্টার প্যাক, ম্যাগনিফায়ার ও ল্যাবের কাচের পাত্রের পাশে টিক চিহ্নসহ চেকলিস্ট ক্লিপবোর্ড।")},
  CAP={
   "cover": ("BE studies compare drug exposure, not the appearance of tablets.", "BE study ওষুধের exposure তুলনা করে, ট্যাবলেটের চেহারা নয়।"),
   "meaning": ("Test (T) and reference (R) are compared for rate and extent of absorption.", "Test (T) ও reference (R) শোষণের হার ও পরিমাণে তুলনা করা হয়।"),
   "why": ("The same active ingredient does not by itself show similar exposure.", "একই active ingredient থাকলেই কাছাকাছি exposure প্রমাণ হয় না।"),
   "pk": ("AUC reflects extent of absorption; Cmax and Tmax reflect its rate.", "AUC শোষণের পরিমাণ, Cmax ও Tmax শোষণের হার বোঝায়।"),
   "design": ("A common design: two sequences, two periods, with a washout in between.", "প্রচলিত নকশা: দুই sequence, দুই period এবং মাঝে washout।"),
   "washout": ("The washout is defined in the protocol to limit carry-over between periods.", "Protocol-এ নির্ধারিত washout দুই period-এর মধ্যে carry-over কমায়।"),
   "ci": ("The 90% confidence interval of the T/R ratio is judged against the usual 80–125% limits.", "T/R ratio-এর ৯০% confidence interval সাধারণ ৮০–১২৫% সীমার সঙ্গে মিলিয়ে দেখা হয়।"),
   "waiver": ("A waiver depends on dissolution data and criteria set by the regulator.", "Waiver নির্ভর করে dissolution ডেটা ও নিয়ন্ত্রক সংস্থার শর্তের ওপর।"),
   "dgda": ("Always check current DGDA guidance for local requirements.", "স্থানীয় প্রয়োজনের জন্য সবসময় বর্তমান DGDA নির্দেশিকা দেখে নিন।"),
   "take": ("A BE result supports a regulatory decision; it is one part of the overall assessment.", "BE result নিয়ন্ত্রক সিদ্ধান্তে সহায়ক; এটি সামগ্রিক মূল্যায়নের একটি অংশ।")}),
}
def fig(S, pre, k, lang, hero=False):
    b = lang == "bn"; n = "" if not b else "-bn"; D = f"/assets/img/blog/{S['dir']}/"
    return f'<figure class="{"hero-visual" if hero else S["fig"]}"><img src="{D}{pre}-{k}{n}.webp{V}" alt="{esc(S["ALT"][k][b])}" width="1600" height="900" {"fetchpriority=\"high\"" if hero else "loading=\"lazy\""} decoding="async"><figcaption>{S["CAP"][k][b]}{AIBN if b else AIEN}</figcaption></figure>'
def page(pre, S, lang):
    p = R / f"blog/{S['slug']}{'' if lang=='en' else '-bangla'}/index.html"; h = p.read_text(encoding="utf-8"); b = lang == "bn"; D = f"/assets/img/blog/{S['dir']}/"
    if f"{pre}-cover" in h: return
    h, n = re.subn(r'<figure class="hero-visual">.*?</figure>', lambda m: fig(S, pre, "cover", lang, True), h, count=1, flags=re.S); assert n == 1
    def after_h2(h, sec, new, after_fig=False):
        m = re.search(r'<section id="' + sec + r'"><h2>.*?</h2>', h, re.S); assert m, sec; i = m.end()
        if after_fig:
            j = h.index("</figure>", i) + 9; i = j
        return h[:i] + new + h[i:]
    for k, sec in S["sec"].items(): h = after_h2(h, sec, fig(S, pre, k, lang))
    if pre == "bq":  # washout picture goes after the existing design diagram
        pass
        # the design picture was inserted right after the h2; the existing diagram follows later in the section
    og = S["ALT"]["cover"][b].split(" By pharmacist")[0].split(" ফার্মাসিস্ট সাইয়্যেদুল")[0]
    h = seo(h, pre, D, lang, S["keys"], og)
    p.write_text(h, encoding="utf-8")
for pre, S in SETS.items():
    for l in ("en", "bn"): page(pre, S, l)
# sitemap, feed, articles.json, blog index, homepage
sm = (R / "sitemap.xml").read_text(encoding="utf-8"); fd = (R / "blog/feed.xml").read_text(encoding="utf-8")
for pre, S in SETS.items():
    D = f"/assets/img/blog/{S['dir']}/"
    for lang in ("en", "bn"):
        loc = f"{SITE}/blog/{S['slug']}{'' if lang=='en' else '-bangla'}/"; m = re.search(r"<url><loc>" + re.escape(loc) + r"</loc>.*?</url>", sm, re.S); assert m, loc
        lm = re.search(r"<lastmod>[^<]*</lastmod>", m.group(0)).group(0)
        t = lambda k: html.escape(S["ALT"][k][lang != "en"].split(":")[0].split("?")[0], quote=False)
        im = f"<image:image><image:loc>{SITE}{D}{pre}-social-{lang}.jpg</image:loc><image:title>{t('cover')}</image:title></image:image>" + "".join(f"<image:image><image:loc>{SITE}{D}{pre}-{k}{'' if lang=='en' else '-bn'}.webp</image:loc><image:title>{t(k)}</image:title></image:image>" for k in S["keys"])
        sm = sm[:m.start()] + f"<url><loc>{loc}</loc>{lm}{im}</url>" + sm[m.end():]
        f = R / f"assets/img/blog/{S['dir']}/{pre}-social-{lang}.jpg"
        fd, n = re.subn(r'(<link>' + re.escape(loc) + r'</link>(?:(?!</item>).)*?)<enclosure[^>]*/>', lambda mm: mm.group(1) + f'<enclosure url="{SITE}{D}{f.name}" type="image/jpeg" length="{f.stat().st_size}"/>', fd, count=1, flags=re.S); assert n == 1, loc
    for fp in ("assets/articles.json", "_src/data/articles.json"):
        t = (R / fp).read_text(encoding="utf-8"); t = re.sub(r'("slug": "' + S["slug"] + r'".*?"img": ")[^"]*"', lambda m: m.group(1) + f"{D}{pre}-card.webp\"", t, count=1, flags=re.S); (R / fp).write_text(t, encoding="utf-8")
    for fp in ("blog/index.html", "index.html"):
        t = (R / fp).read_text(encoding="utf-8"); o = S["old"]
        t = t.replace(f"{D}{o[2]}.webp", f"{D}{pre}-card-w750.webp")
        t = t.replace(f"{D}{o[0]}.jpg", f"{D}{pre}-social-en.jpg") if pre == "bq" else t.replace(f"{D}{o[0]}.jpg", f"{D}{pre}-social-en.jpg").replace(f"{D}{o[1]}.jpg", f"{D}{pre}-social-bn.jpg")
        (R / fp).write_text(t, encoding="utf-8")
(R / "sitemap.xml").write_text(sm, encoding="utf-8"); (R / "blog/feed.xml").write_text(fd, encoding="utf-8")
print("ok")
