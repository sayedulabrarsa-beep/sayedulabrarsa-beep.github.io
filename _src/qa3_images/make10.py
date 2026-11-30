#!/usr/bin/env python3
"""How to Read a Medical Research Paper (rp) + Bioequivalence Studies (bq): user's text-free pictures -> titled 1600x900 WebP (EN+BN), share images, cards."""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make7 as m7, make8 as m8
m = m7.m
from PIL import Image
from playwright.sync_api import sync_playwright
R, BG = m.R, m.BG
ART = m8.art("RRF", "outfit-latin", "baloo-da-2-bengali", "#174F52", "#C2452F", "#E98250", "#F7F1E6", "#D8A84E", "rgba(216,168,78,.45)")
SETS = {
 "rp": {"dir": "read-medical-research", "ids": {"c339616d": "cover", "aec6e6d2": "question", "e91844cb": "design", "d88fcb45": "abstract", "f96e03fe": "methods", "7179747d": "results", "a44baa73": "bias", "269a5eaf": "transp", "f4905a4d": "applic", "b1073380": "routine"},
  "Z": {"cover": (36, 40, 700, 280), "question": (30, 130, 540, 620), "design": (30, 110, 440, 640), "abstract": (30, 130, 500, 620), "methods": (30, 130, 530, 620), "results": (30, 130, 440, 620),
        "bias": (30, 130, 470, 620), "transp": (30, 130, 560, 620), "applic": (30, 130, 640, 620), "routine": (30, 130, 390, 640)},
  "T": {
   "cover": (("MEDICAL RESEARCH · BEGINNER’S GUIDE", "চিকিৎসা গবেষণা · শুরুর গাইড"), ("How to read a <i>medical research paper</i>", "<i>মেডিকেল রিসার্চ পেপার</i> কীভাবে পড়বেন?"), (["A practical five-step approach."], ["পাঁচ ধাপের ব্যবহারিক পদ্ধতি।"])),
   "question": (("1 · THE QUESTION", "১ · গবেষণার প্রশ্ন"), ("Start with <i>the research question</i>", "শুরু করুন <i>গবেষণার প্রশ্ন</i> দিয়ে"), (["Say it in one sentence", "Population, intervention, comparison, outcome"], ["এক বাক্যে বলুন", "Population, intervention, comparison, outcome"])),
   "design": (("2 · STUDY DESIGN", "২ · গবেষণার ধরন"), ("Identify <i>the study design</i>", "শনাক্ত করুন <i>গবেষণার ধরন</i>"), (["Trial, cohort, case-control, review", "Design shapes what it can show"], ["Trial, cohort, case-control, review", "ধরন ঠিক করে কী দেখানো সম্ভব"])),
   "abstract": (("3 · THE ABSTRACT", "৩ · ABSTRACT"), ("The abstract is <i>a summary</i>", "Abstract হলো <i>সারসংক্ষেপ</i>"), (["It is not the full evidence", "Read the methods and results"], ["এটি পূর্ণ প্রমাণ নয়", "Methods ও results পড়ুন"])),
   "methods": (("4 · THE METHODS", "৪ · METHODS"), ("Examine <i>the methods</i>", "যাচাই করুন <i>methods</i>"), (["Who took part", "How many", "Compared with what"], ["কারা অংশ নিয়েছে", "কতজন", "কীসের সঙ্গে তুলনা"])),
   "results": (("5 · THE RESULTS", "৫ · RESULTS"), ("Look past <i>the headline</i>", "শিরোনামের <i>বাইরে দেখুন</i>"), (["Size of the effect", "Confidence interval"], ["প্রভাবের আকার", "Confidence interval"])),
   "bias": (("6 · BIAS AND LIMITS", "৬ · BIAS ও সীমাবদ্ধতা"), ("Where could it <i>go wrong?</i>", "কোথায় <i>ভুল হতে পারে?</i>"), (["Bias and confounding", "Limitations the authors state"], ["Bias ও confounding", "লেখকদের উল্লেখ করা সীমাবদ্ধতা"])),
   "transp": (("7 · TRANSPARENCY", "৭ · স্বচ্ছতা"), ("Check <i>transparency</i> and reporting", "যাচাই করুন <i>স্বচ্ছতা</i> ও রিপোর্টিং"), (["Registration", "Funding", "Conflicts of interest", "Data availability"], ["Registration", "অর্থায়ন", "স্বার্থের সংঘাত", "ডেটা পাওয়া যায় কি না"])),
   "applic": (("8 · APPLICABILITY", "৮ · প্রযোজ্যতা"), ("Do the findings <i>apply to you?</i>", "ফলাফল কি <i>আপনার ক্ষেত্রে খাটে?</i>"), (["Your patient", "Your country", "Your setting"], ["আপনার রোগী", "আপনার দেশ", "আপনার পরিবেশ"])),
   "routine": (("KEY TAKEAWAYS", "মূল কথা"), ("A <i>five-step</i> routine", "পাঁচ ধাপের <i>রুটিন</i>"), (["Question", "Design", "Methods", "Results", "Applicability"], ["প্রশ্ন", "ধরন", "Methods", "Results", "প্রযোজ্যতা"])),
  },
  "SOC": (("PHARMA BLOG · MEDICAL RESEARCH", "PHARMA BLOG · চিকিৎসা গবেষণা"), ("How to read a <i>medical research paper</i>", "<i>মেডিকেল রিসার্চ পেপার</i> কীভাবে পড়বেন?"), ("A practical beginner’s guide", "নতুনদের জন্য ব্যবহারিক গাইড")), "SZ": (36, 56, 700, 330), "LAB": {}},
 "bq": {"dir": "bioequivalence", "ids": {"706db022": "cover", "dfc0913b": "meaning", "52168ddb": "why", "cd5441e3": "pk", "89e0166f": "design", "8ddafbf4": "washout", "0f838121": "ci", "dede3080": "waiver", "caf27371": "dgda", "9cef397b": "take"},
  "Z": {"cover": (36, 40, 620, 330), "meaning": (30, 100, 640, 520), "why": (30, 110, 380, 600), "pk": (30, 70, 640, 370), "design": (30, 110, 500, 640), "washout": (30, 60, 590, 330),
        "ci": (30, 80, 620, 440), "waiver": (30, 110, 540, 640), "dgda": (30, 110, 520, 640), "take": (30, 90, 520, 450)},
  "T": {
   "cover": (("PHARMA BLOG · GENERIC MEDICINES", "PHARMA BLOG · জেনেরিক ওষুধ"), ("<i>Bioequivalence</i> studies: how are generic medicines compared?", "<i>বায়োইকুইভ্যালেন্স</i> স্টাডি: জেনেরিক ওষুধ কীভাবে তুলনা করা হয়?"), (["Comparing drug exposure, not tablet appearance."], ["ওষুধের exposure তুলনা, ট্যাবলেটের চেহারা নয়।"])),
   "meaning": (("1 · MEANING", "১ · অর্থ"), ("What is <i>bioequivalence?</i>", "<i>Bioequivalence</i> বলতে কী বোঝায়?"), (["Test (T) vs reference (R)", "Rate and extent of absorption"], ["Test (T) বনাম reference (R)", "শোষণের হার ও পরিমাণ"])),
   "why": (("2 · WHY STUDIES", "২ · কেন study"), ("Why are <i>studies needed?</i>", "<i>Study কেন দরকার?</i>"), (["Same ingredient is not enough", "Similar exposure must be shown"], ["একই উপাদানই যথেষ্ট নয়", "কাছাকাছি exposure দেখাতে হয়"])),
   "pk": (("3 · AUC, CMAX, TMAX", "৩ · AUC, CMAX, TMAX"), ("What do they <i>measure?</i>", "এগুলো কী <i>মাপে?</i>"), (["Extent of absorption (AUC)", "Rate of absorption (Cmax, Tmax)"], ["শোষণের পরিমাণ (AUC)", "শোষণের হার (Cmax, Tmax)"])),
   "design": (("4 · STUDY DESIGN", "৪ · STUDY DESIGN"), ("A typical <i>crossover</i> study", "একটি সাধারণ <i>crossover</i> study"), (["Same volunteers take T and R", "A washout between periods"], ["একই স্বেচ্ছাসেবক T ও R নেন", "দুই পর্যায়ের মাঝে washout"])),
   "washout": (("4 · THE WASHOUT", "৪ · WASHOUT"), ("Time between <i>the two periods</i>", "<i>দুই পর্যায়ের</i> মাঝের সময়"), (["Defined in the protocol", "Limits carry-over between doses"], ["Protocol-এ নির্ধারিত", "ডোজের carry-over কমায়"])),
   "ci": (("5 · THE 80–125% LIMITS", "৫ · ৮০–১২৫% সীমা"), ("<i>90% confidence interval</i> inside the limits", "সীমার ভেতরে <i>৯০% confidence interval</i>"), (["Geometric mean ratio, T/R", "Usual limits: 80–125%"], ["Geometric mean ratio, T/R", "সাধারণ সীমা: ৮০–১২৫%"])),
   "waiver": (("6 · BIOWAIVERS", "৬ · BIOWAIVER"), ("When can a study <i>be waived?</i>", "কখন study <i>মওকুফ হতে পারে?</i>"), (["Dissolution data", "Regulator-defined criteria"], ["Dissolution ডেটা", "নিয়ন্ত্রক সংস্থার নির্ধারিত শর্ত"])),
   "dgda": (("7 · BANGLADESH", "৭ · বাংলাদেশ"), ("Bangladesh <i>DGDA</i> context", "বাংলাদেশে <i>DGDA</i>-এর প্রেক্ষাপট"), (["Regulator and local rules", "Check current guidance"], ["নিয়ন্ত্রক সংস্থা ও স্থানীয় নিয়ম", "বর্তমান নির্দেশিকা দেখে নিন"])),
   "take": (("KEY TAKEAWAYS", "মূল কথা"), ("What a <i>BE result</i> can tell you", "<i>BE result</i> কী জানায়"), (["Similar exposure, assessed statistically", "Supports a regulatory decision"], ["পরিসংখ্যানে যাচাই করা কাছাকাছি exposure", "নিয়ন্ত্রক সিদ্ধান্তে সহায়ক"])),
  },
  "SOC": (("PHARMA BLOG · GENERIC MEDICINES", "PHARMA BLOG · জেনেরিক ওষুধ"), ("<i>Bioequivalence</i> studies: how are generic medicines compared?", "<i>Bioequivalence</i> study: জেনেরিক ওষুধ কীভাবে তুলনা করা হয়?"), ("Comparing drug exposure, not tablet appearance", "ওষুধের exposure তুলনা, ট্যাবলেটের চেহারা নয়")), "SZ": (36, 56, 640, 340),
  # blank pills drawn in the pictures: (text, x, y, w, h, bg, fg)
  "LAB": {"pk": [("Cmax", 1150, 180, 200, 64, "#E98250", "#fff"), ("AUC", 1299, 327, 197, 66, "#174F52", "#fff"), ("Tmax", 1034, 485, 112, 54, "#174F52", "#fff")],
          "design": [("Test (T)", 610, 304, 270, 54, "#0F5E63", "#fff"), ("Reference (R)", 1195, 304, 300, 54, "#0F5E63", "#fff"), ("Washout", 954, 402, 182, 82, "#FCE8B8", "#174F52"),
                     ("Sequence 1: T → R", 634, 581, 368, 58, "#BFE3DD", "#174F52"), ("Sequence 2: R → T", 1088, 581, 392, 58, "#F9D5BC", "#174F52")],
          "ci": [("80%", 957, 556, 0, 44, None, "#174F52"), ("125%", 1275, 556, 0, 44, None, "#174F52")]}},
}
def labels(items):
    out = ""
    for t, x, y, w, h, bg, fg in items:
        fs = h * 0.46
        if w: fs = min(fs, w / (len(t) * 0.60))
        st = f"left:{x}px;top:{y}px;width:{w}px;height:{h}px;" if w else f"left:{x-60}px;top:{y}px;width:120px;height:{h}px;"
        out += f"<div style=\"position:absolute;{st}display:flex;align-items:center;justify-content:center;font:800 {fs:.0f}px/1 'RRF',sans-serif;color:{fg};{'background:'+bg+';border-radius:14px;' if bg else ''}white-space:nowrap\">{t}</div>"
    return out
def body(S, key, lang, social=False):
    b = 1 if lang == "bn" else 0; BY = m.BY[b]
    if social:
        x, y, w, h = S["SZ"]; return m7.box(lang, S["SOC"][0][b], S["SOC"][1][b], [], x, y, w, h, False, sub=S["SOC"][2][b], by=BY, uid="a") + m7.FITJS
    kick, title, rows = S["T"][key][0][b], S["T"][key][1][b], S["T"][key][2][b]; x, y, w, h = S["Z"][key]
    if key == "cover": return m7.box(lang, kick, title, [], x, y, w, h, False, sub=rows[0], by=BY, uid="a", tf=52) + m7.FITJS
    return m7.box(lang, kick, title, rows, x, y, w, h, False, False, tf=50, uid="a") + labels(S["LAB"].get(key, [])) + m7.FITJS
tmp = BG / "_t.html"; m.ART["dm"] = ART; stamp = []
only = sys.argv[1:]
with sync_playwright() as pw:
    br = pw.chromium.launch()
    def shot(html, w, h, o):
        tmp.write_text(html, encoding="utf-8"); pg = br.new_page(viewport={"width": w, "height": h}); pg.goto(tmp.as_uri()); pg.wait_for_timeout(1500); pg.screenshot(path=str(o)); pg.close()
    for pre, S in SETS.items():
        if only and pre not in only: continue
        out = R / "assets/img/blog" / S["dir"]
        for iid, key in S["ids"].items():
            bgp = BG / f"{pre}-{key}.webp"; Image.open(m.SRC / f"{iid}-image.png").convert("RGB").resize((1600, 900), Image.LANCZOS).save(bgp, "WEBP", quality=92, method=6)
            for lang in ("en", "bn"):
                png = BG / "_o.png"; shot(m7.page(lang, body(S, key, lang), 1600, 900, bgp, 0), 1600, 900, png)
                dst = out / (f"{pre}-{key}" + ("" if lang == "en" else "-bn") + ".webp"); Image.open(png).convert("RGB").save(dst, "WEBP", quality=86, method=6); stamp.append([f"/assets/img/blog/{S['dir']}/{dst.name}", "br"])
            if key == "cover":
                for lang in ("en", "bn"):
                    png = BG / "_o.png"; shot(m7.page(lang, body(S, key, lang, True), 1600, 840, bgp, -30), 1600, 840, png)
                    sm = Image.open(png).convert("RGB").resize((1200, 630), Image.LANCZOS); sm.save(out / f"{pre}-social-{lang}.jpg", "JPEG", quality=88, optimize=True)
                    if lang == "en": sm.save(out / f"{pre}-card.webp", "WEBP", quality=84, method=6); sm.resize((750, 394), Image.LANCZOS).save(out / f"{pre}-card-w750.webp", "WEBP", quality=82, method=6)
    br.close()
for x in (tmp, BG / "_o.png"): x.unlink(missing_ok=True)
json.dump(stamp, open("/tmp/stamp_p3.json", "w")); print(len(stamp), "images")
