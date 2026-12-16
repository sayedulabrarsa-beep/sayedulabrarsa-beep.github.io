#!/usr/bin/env python3
"""Relative vs Absolute Risk: user's 10 text-free pictures -> titled 1600x900 WebP (EN+BN), share image + card."""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make7 as m7, make8 as m8
m = m7.m
from PIL import Image
from playwright.sync_api import sync_playwright
R, BG = m.R, m.BG
ART = m8.art("RRF", "outfit-latin", "baloo-da-2-bengali", "#174F52", "#C2452F", "#E98250", "#F7F1E6", "#D8A84E", "rgba(216,168,78,.45)")
IDS = {"6db0b5f0": "cover", "efea1b7d": "risk", "532ed604": "absolute", "e9813166": "relative", "548bdda4": "diff", "eafbf021": "nnt", "1e0ecb37": "both", "b0f98f8c": "mistakes", "4f42e299": "checklist", "1d9bd35a": "take"}
Z = {"cover": (36, 40, 760, 250), "risk": (30, 130, 640, 620), "absolute": (30, 130, 610, 620), "relative": (30, 100, 560, 600), "diff": (30, 130, 590, 620), "nnt": (30, 130, 580, 620),
     "both": (30, 100, 440, 560), "mistakes": (30, 150, 410, 600), "checklist": (30, 120, 420, 640), "take": (30, 120, 430, 640)}
T = {
 "cover": (("RISK · MEDICAL STUDIES", "ঝুঁকি · চিকিৎসা গবেষণা"), ("Relative risk <i>vs absolute risk</i>", "Relative risk <i>বনাম absolute risk</i>"), (["Read study results without being misled."], ["গবেষণার ফল পড়ুন বিভ্রান্ত না হয়ে।"])),
 "risk": (("1 · RISK", "১ · ঝুঁকি"), ("What does <i>“risk”</i> mean?", "<i>“Risk”</i> বলতে কী বোঝায়?"), (["Risk = events ÷ people at risk", "Always name the time period"], ["Risk = ঘটনা ÷ ঝুঁকিতে থাকা মানুষ", "সময়কাল সবসময় উল্লেখ করুন"])),
 "absolute": (("2 · ABSOLUTE RISK", "২ · ABSOLUTE RISK"), ("Count the <i>real events</i>", "<i>প্রকৃত ঘটনা</i> গুনুন"), (["Look at both groups", "Example: 20 vs 10 per 1,000"], ["দুই গ্রুপই দেখুন", "যেমন: প্রতি ১,০০০-এ ২০ বনাম ১০"])),
 "relative": (("3 · RELATIVE RISK", "৩ · RELATIVE RISK"), ("Compare <i>two risks</i>", "<i>দুটি ঝুঁকির</i> তুলনা"), (["A ratio, not a count", "RR 0.5 = half the risk"], ["অনুপাত, সংখ্যা নয়", "RR 0.5 = ঝুঁকি অর্ধেক"])),
 "diff": (("4 · SAME RELATIVE CUT", "৪ · একই RELATIVE কমা"), ("Same cut, <i>different benefit</i>", "একই কমা, <i>ভিন্ন উপকার</i>"), (["Halved from a high start: big gain", "Halved from a low start: small gain"], ["উঁচু থেকে অর্ধেক: বড় লাভ", "নিচু থেকে অর্ধেক: ছোট লাভ"])),
 "nnt": (("5 · ARR AND NNT", "৫ · ARR ও NNT"), ("How many treated <i>for one to benefit?</i>", "<i>একজনের উপকারে</i> কতজনকে চিকিৎসা?"), (["ARR = difference in risk", "NNT = 1 ÷ ARR"], ["ARR = ঝুঁকির পার্থক্য", "NNT = ১ ÷ ARR"])),
 "both": (("6 · BOTH MEASURES", "৬ · দুই পরিমাপ"), ("Use <i>both</i> measures", "<i>দুটি</i> পরিমাপই ব্যবহার করুন"), (["Relative: strength of effect", "Absolute: real-world size"], ["Relative: প্রভাবের শক্তি", "Absolute: বাস্তব পরিমাণ"])),
 "mistakes": (("7 · COMMON MISTAKES", "৭ · সাধারণ ভুল"), ("Five traps <i>to avoid</i>", "এড়িয়ে চলুন <i>পাঁচটি ফাঁদ</i>"), (["Percent vs percentage points", "Odds, hazard, uncertainty, time"], ["শতাংশ বনাম শতাংশ-পয়েন্ট", "Odds, hazard, অনিশ্চয়তা, সময়"])),
 "checklist": (("8 · READING CHECKLIST", "৮ · পড়ার চেকলিস্ট"), ("Five steps <i>to read results</i>", "ফল পড়ার <i>পাঁচ ধাপ</i>"), (["Count events", "Group risks", "Relative effect", "Absolute difference", "Interval and follow-up"], ["ঘটনা গুনুন", "গ্রুপের ঝুঁকি", "Relative effect", "Absolute পার্থক্য", "Interval ও follow-up"])),
 "take": (("KEY TAKEAWAYS", "মূল কথা"), ("Ask: <i>relative to what?</i>", "প্রশ্ন করুন: <i>কীসের তুলনায়?</i>"), (["How many people?", "Over what time?", "Both measures reported?"], ["কতজন মানুষ?", "কত সময়ে?", "দুটি পরিমাপই আছে কি?"])),
}
SOC = (("PHARMA BLOG · MEDICAL STUDIES", "PHARMA BLOG · চিকিৎসা গবেষণা"), ("<i>Relative Risk</i> vs Absolute Risk: Understanding Medical Study Results", "<i>Relative risk</i> বনাম absolute risk: গবেষণার ফল বোঝার সহজ গাইড"), ("Read study results without being misled", "গবেষণার ফল পড়ুন বিভ্রান্ত না হয়ে"))
def body(key, lang, social=False):
    b = 1 if lang == "bn" else 0; BY = m.BY[b]
    if social:
        return m7.box(lang, SOC[0][b], SOC[1][b], [], 36, 56, 800, 330, False, sub=SOC[2][b], by=BY, uid="a") + m7.FITJS
    kick, title, rows = T[key][0][b], T[key][1][b], T[key][2][b]; x, y, w, h = Z[key]
    if key == "cover": return m7.box(lang, kick, title, [], x, y, w, h, False, sub=rows[0], by=BY, uid="a", tf=54) + m7.FITJS
    return m7.box(lang, kick, title, rows, x, y, w, h, False, False, tf=50, uid="a") + m7.FITJS
out = R / "assets/img/blog/relative-absolute-risk"; stamp = []; tmp = BG / "_t.html"; m.ART["dm"] = ART
with sync_playwright() as pw:
    br = pw.chromium.launch()
    def shot(html, w, h, o):
        tmp.write_text(html, encoding="utf-8"); pg = br.new_page(viewport={"width": w, "height": h}); pg.goto(tmp.as_uri()); pg.wait_for_timeout(1500); pg.screenshot(path=str(o)); pg.close()
    for iid, key in IDS.items():
        bgp = BG / f"rr-{key}.webp"; Image.open(m.SRC / f"{iid}-image.png").convert("RGB").resize((1600, 900), Image.LANCZOS).save(bgp, "WEBP", quality=92, method=6)
        for lang in ("en", "bn"):
            png = BG / "_o.png"; shot(m7.page(lang, body(key, lang), 1600, 900, bgp, 0), 1600, 900, png)
            dst = out / (f"rr-{key}" + ("" if lang == "en" else "-bn") + ".webp"); Image.open(png).convert("RGB").save(dst, "WEBP", quality=86, method=6); stamp.append([f"/assets/img/blog/relative-absolute-risk/{dst.name}", "br"])
        if key == "cover":
            for lang in ("en", "bn"):
                png = BG / "_o.png"; shot(m7.page(lang, body(key, lang, True), 1600, 840, bgp, -30), 1600, 840, png)
                sm = Image.open(png).convert("RGB").resize((1200, 630), Image.LANCZOS); sm.save(out / f"rr-social-{lang}.jpg", "JPEG", quality=88, optimize=True)
                if lang == "en": sm.save(out / "rr-card.webp", "WEBP", quality=84, method=6); sm.resize((750, 394), Image.LANCZOS).save(out / "rr-card-w750.webp", "WEBP", quality=82, method=6)
    br.close()
for x in (tmp, BG / "_o.png"): x.unlink(missing_ok=True)
json.dump(stamp, open("/tmp/stamp_rr.json", "w")); print(len(stamp), "images")
