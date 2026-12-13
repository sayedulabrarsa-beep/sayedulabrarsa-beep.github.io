"""Code-drawn section diagrams for the generic-medicine guides (batch 1), EN + BN.

Run from the repo root:  python3 _src/kinetics_images/gm_diagrams.py
Writes 1600x900 WebP files to assets/img/blog/<drug>/.
All wording comes from the article text itself (no new claims, no dose figures).
"""
import os, sys, pathlib, io
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONTS = (ROOT / "_src/kinetics_images").as_uri()

TEAL, CHAR, CORAL, CREAM = "#174F52", "#253238", "#E98250", "#F7F1E6"
SAGE, WHITE, GOLD, STEEL = "#DCEBE7", "#FFFFFF", "#D8A84E", "#526D82"
RED = "#B6402E"

CSS = f"""
@font-face{{font-family:Pop;src:url({FONTS}/poppins-latin-800-normal.woff2);font-weight:800}}
@font-face{{font-family:Pop;src:url({FONTS}/poppins-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Int;src:url({FONTS}/inter-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Int;src:url({FONTS}/inter-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:HS;src:url({FONTS}/hind-siliguri-bengali-500-normal.woff2);font-weight:500;unicode-range:U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC}}
@font-face{{font-family:HS;src:url({FONTS}/hind-siliguri-bengali-700-normal.woff2);font-weight:700;unicode-range:U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC}}
@font-face{{font-family:HS;src:url({FONTS}/hind-siliguri-latin-700-normal.woff2);font-weight:700}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1600px;height:900px;overflow:hidden;background:{CREAM};font-family:Int,Inter,HS,sans-serif;color:{CHAR};padding:70px 80px 110px;position:relative;display:flex;flex-direction:column;justify-content:center}}
body.bn{{font-family:HS,Int,Inter,sans-serif}}
.kick{{display:flex;align-items:center;gap:14px;font:600 24px Int,Inter;letter-spacing:.14em;text-transform:uppercase;color:var(--k)}}
.kick:before{{content:"";width:56px;height:4px;background:var(--line);border-radius:2px}}
body.bn .kick{{font:700 30px HS;letter-spacing:.02em;text-transform:none}}
h1{{font:800 66px/1.08 Pop,Poppins,HS;text-transform:uppercase;color:var(--h);margin-top:14px;letter-spacing:-.01em}}
body.bn h1{{font:700 66px/1.25 HS;text-transform:none}}
h1 i{{font-style:normal;color:var(--kw)}}
.row{{display:flex;gap:22px;margin-top:44px;align-items:stretch}}
.card{{flex:1;background:{WHITE};border-radius:22px;padding:32px 28px 36px;border-top:8px solid var(--edge);box-shadow:0 6px 22px rgba(37,50,56,.08);position:relative}}
.card .n{{width:50px;height:50px;border-radius:50%;background:var(--badge);color:#fff;font:800 24px Pop,Poppins,HS;display:flex;align-items:center;justify-content:center;margin-bottom:16px}}
body.bn .card .n{{font:700 26px HS}}
.card b{{display:block;font:800 34px/1.15 Pop,Poppins,HS;color:{CHAR}}}
body.bn .card b{{font:700 36px/1.3 HS}}
.card p{{font:500 29px/1.4 Int,Inter,HS;margin-top:10px;color:{CHAR}}}
body.bn .card p{{font:500 31px/1.45 HS}}
.arrow{{flex:none;align-self:center;font:800 44px Pop,Poppins;color:var(--edge)}}
.note{{margin-top:36px;background:var(--notebg);border-left:8px solid var(--noteedge);border-radius:14px;padding:20px 28px;font:600 30px/1.35 Int,Inter,HS;color:{CHAR}}}
body.bn .note{{font:700 32px/1.45 HS}}
.tier b{{font-size:31px}}
.tier ul{{margin-top:12px;padding-left:0;list-style:none}}
.tier li{{font:500 28px/1.4 Int,Inter,HS;padding-left:26px;position:relative;margin-top:6px}}
body.bn .tier li{{font:500 31px/1.45 HS}}
.tier li:before{{content:"";position:absolute;left:4px;top:.62em;width:10px;height:10px;border-radius:50%;background:var(--dot)}}
.tag{{display:inline-block;font:700 21px Int,Inter,HS;letter-spacing:.06em;text-transform:uppercase;padding:6px 14px;border-radius:999px;color:#fff;background:var(--dot);margin-bottom:14px}}
body.bn .tag{{font:700 25px HS;letter-spacing:0;text-transform:none}}
.foot{{position:absolute;left:80px;right:80px;bottom:40px;display:flex;justify-content:space-between;font:500 21px Int,Inter,HS;color:{STEEL}}}
body.bn .foot{{font:500 24px HS}}
.tl{{display:flex;align-items:flex-end;gap:0;margin-top:54px;position:relative}}
"""

def page(lang, kick, title, inner, theme, src):
    by = "Sayedul Abrar · pharmacist" if lang == "en" else "সাইয়্যেদুল আবরার · ফার্মাসিস্ট"
    general = "General information, not a dose guide" if lang == "en" else "সাধারণ তথ্য, ডোজের নির্দেশনা নয়"
    vars_ = ";".join(f"--{k}:{v}" for k, v in theme.items())
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{lang}" style="{vars_}"><div class="kick">{kick}</div><h1>{title}</h1>{inner}
<div class="foot"><span>{by}</span><span>{general} · {src}</span></div></body></html>"""

def flow(steps, arrow="→"):
    out = []
    for i, (h, p) in enumerate(steps):
        if i: out.append(f'<div class="arrow">{arrow}</div>')
        out.append(f'<div class="card"><div class="n">{i+1 if isinstance(i,int) else i}</div><b>{h}</b><p>{p}</p></div>')
    return '<div class="row">' + "".join(out) + "</div>"

def flow_bn(steps):
    digits = "০১২৩৪৫৬৭৮৯"
    out = []
    for i, (h, p) in enumerate(steps):
        if i: out.append('<div class="arrow">→</div>')
        out.append(f'<div class="card"><div class="n">{digits[i+1]}</div><b>{h}</b><p>{p}</p></div>')
    return '<div class="row">' + "".join(out) + "</div>"

def tiers(cols):
    out = []
    for tag, color, head, items in cols:
        lis = "".join(f"<li>{x}</li>" for x in items)
        out.append(f'<div class="card tier" style="--edge:{color};--dot:{color}"><span class="tag">{tag}</span><b>{head}</b><ul>{lis}</ul></div>')
    return '<div class="row">' + "".join(out) + "</div>"

def note(text):
    return f'<div class="note">{text}</div>'

GREEN, AMBER = "#3C7A5A", "#C27A1E"

# ---------- figure definitions: (drug, file stem, {lang: (kick, title, inner)}, theme, src) ----------
FIGS = []

# Cetirizine — teal headline, coral keyword
T_CET = dict(k=STEEL, line=CORAL, h=TEAL, kw=CORAL, edge=TEAL, badge=CORAL, notebg=SAGE, noteedge=CORAL)
FIGS.append(("cetirizine", "cetirizine-how-it-works-histamine", {
  "en": ("How it works", "Cetirizine <i>blocks histamine</i>", flow([
      ("Trigger", "Pollen, dust or another allergy trigger reaches the body."),
      ("Histamine", "The body releases histamine."),
      ("Symptoms", "Sneezing, itching, runny nose, itchy eyes, hives."),
      ("Cetirizine", "Blocks histamine's action, so symptoms ease.")]) +
      note("It eases the symptoms. It does not cure the allergy itself.")),
  "bn": ("কীভাবে কাজ করে", "সেটিরিজিন <i>হিস্টামিন আটকায়</i>", flow_bn([
      ("কারণ", "পরাগ, ধুলা বা অন্য অ্যালার্জির উৎস শরীরে আসে।"),
      ("হিস্টামিন", "শরীর হিস্টামিন ছাড়ে।"),
      ("উপসর্গ", "হাঁচি, চুলকানি, নাক দিয়ে পানি, চোখ চুলকানো, আমবাত।"),
      ("সেটিরিজিন", "হিস্টামিনের কাজ আটকে দেয়, তাই উপসর্গ কমে।")]) +
      note("এটি উপসর্গ কমায়। অ্যালার্জি নিজে সারায় না।"))}, T_CET, ("MedlinePlus", "মেডলাইনপ্লাস")))
FIGS.append(("cetirizine", "cetirizine-side-effects-when-to-act", {
  "en": ("Side effects", "When to <i>act</i>", tiers([
      ("Common", GREEN, "Tell your doctor if severe or lasting", ["Drowsiness", "Excessive tiredness", "Dry mouth"]),
      ("Call now", AMBER, "Call your doctor immediately", ["Rash", "Difficulty breathing", "Difficulty swallowing"]),
      ("Emergency", RED, "Get emergency help", ["Swelling of mouth or tongue", "Wheezing or drooling", "Dizziness or fainting"])]) +
      note("Cetirizine is not a substitute for an epinephrine injector.")),
  "bn": ("পার্শ্বপ্রতিক্রিয়া", "কখন <i>ব্যবস্থা নেবেন</i>", tiers([
      ("সাধারণ", GREEN, "তীব্র হলে বা না কমলে ডাক্তারকে জানান", ["ঘুম ঘুম ভাব", "অতিরিক্ত ক্লান্তি", "মুখ শুকিয়ে যাওয়া"]),
      ("এখনই জানান", AMBER, "সঙ্গে সঙ্গে ডাক্তারকে জানান", ["ফুসকুড়ি", "শ্বাস নিতে কষ্ট", "গিলতে কষ্ট"]),
      ("জরুরি", RED, "জরুরি সাহায্য নিন", ["মুখ বা জিভ ফুলে যাওয়া", "শোঁ শোঁ শব্দ", "মাথা ঘোরা বা অজ্ঞান ভাব"])]) +
      note("সেটিরিজিন এপিনেফ্রিন ইনজেকশনের বিকল্প নয়।"))}, T_CET, ("MedlinePlus", "মেডলাইনপ্লাস")))

# Fexofenadine — charcoal headline, gold keyword
T_FEX = dict(k=TEAL, line=GOLD, h=CHAR, kw="#A97A1F", edge=STEEL, badge=GOLD, notebg=WHITE, noteedge=GOLD)
FIGS.append(("fexofenadine", "fexofenadine-water-juice-antacid-timing", {
  "en": ("How to take it", "Two habits that <i>matter</i>", tiers([
      ("Do", GREEN, "Take it with water", ["Once or twice a day, as the product says", "About the same time(s) daily", "Shake the suspension well"]),
      ("Avoid", RED, "Not with fruit juice", ["Orange juice", "Grapefruit juice", "Apple juice"]),
      ("Space out", AMBER, "Aluminium or magnesium antacids", ["Take the antacid a few hours before or after fexofenadine"])]) +
      note("Dose differs by product and age: follow the pack label or your prescriber.")),
  "bn": ("খাওয়ার নিয়ম", "দুটি <i>জরুরি অভ্যাস</i>", tiers([
      ("করুন", GREEN, "পানি দিয়ে খান", ["পণ্যভেদে দিনে একবার বা দুবার", "প্রতিদিন প্রায় একই সময়ে", "সাসপেনশন ভালো করে ঝাঁকিয়ে নিন"]),
      ("এড়ান", RED, "ফলের জুস দিয়ে নয়", ["কমলার জুস", "গ্রেপফ্রুট জুস", "আপেলের জুস"]),
      ("ব্যবধান রাখুন", AMBER, "অ্যালুমিনিয়াম বা ম্যাগনেসিয়াম অ্যান্টাসিড", ["ফেক্সোফেনাডিনের কয়েক ঘণ্টা আগে বা পরে খান"])]) +
      note("পণ্য ও বয়সভেদে ডোজ আলাদা: প্যাকের লেবেল বা ডাক্তারের নির্দেশ মানুন।"))}, T_FEX, ("MedlinePlus", "মেডলাইনপ্লাস")))
FIGS.append(("fexofenadine", "fexofenadine-side-effects-when-to-act", {
  "en": ("Side effects", "Common or <i>urgent</i>?", tiers([
      ("Common", GREEN, "Tell your doctor if severe or lasting", ["Headache", "Drowsiness or tiredness", "Indigestion, nausea"]),
      ("Call now", RED, "Call a doctor immediately", ["Hives, rash or itching", "Trouble breathing or swallowing", "Swelling of face, throat, lips, eyes, hands or legs"]),
      ("Also call", AMBER, "See a doctor if", ["Hives last longer than 6 weeks"])])),
  "bn": ("পার্শ্বপ্রতিক্রিয়া", "সাধারণ না <i>জরুরি</i>?", tiers([
      ("সাধারণ", GREEN, "তীব্র হলে বা না কমলে ডাক্তারকে জানান", ["মাথাব্যথা", "ঘুম ঘুম ভাব বা ক্লান্তি", "অম্বল, বমি বমি ভাব"]),
      ("এখনই জানান", RED, "সঙ্গে সঙ্গে ডাক্তারকে জানান", ["আমবাত, ফুসকুড়ি বা চুলকানি", "শ্বাস নিতে বা গিলতে কষ্ট", "মুখ, গলা, ঠোঁট, চোখ বা হাত-পা ফোলা"]),
      ("আরও", AMBER, "ডাক্তার দেখান যদি", ["আমবাত ৬ সপ্তাহের বেশি থাকে"])]))}, T_FEX, ("MedlinePlus", "মেডলাইনপ্লাস")))

# Montelukast — steel headline, coral keyword
T_MON = dict(k=CORAL, line=TEAL, h=STEEL, kw=TEAL, edge=STEEL, badge=TEAL, notebg="#FBE3D6", noteedge=RED)
FIGS.append(("montelukast", "montelukast-how-it-works-leukotrienes", {
  "en": ("How it works", "A daily <i>preventer</i>", flow([
      ("Leukotrienes", "Substances in the body that tighten the airways."),
      ("Inflammation", "They also inflame the nose and lungs."),
      ("Montelukast", "Blocks their action."),
      ("Prevention", "Helps prevent asthma and allergy symptoms when taken regularly.")]) +
      note("Not for a sudden asthma attack. Keep your doctor's rescue plan.")),
  "bn": ("কীভাবে কাজ করে", "দৈনিক <i>প্রতিরোধক</i>", flow_bn([
      ("লিউকোট্রিন", "শরীরের পদার্থ যা শ্বাসনালি সংকুচিত করে।"),
      ("প্রদাহ", "নাক ও ফুসফুসে প্রদাহও তৈরি করে।"),
      ("মন্টেলুকাস্ট", "এদের কাজ আটকে দেয়।"),
      ("প্রতিরোধ", "নিয়মিত খেলে অ্যাজমা ও অ্যালার্জির উপসর্গ প্রতিরোধে সাহায্য করে।")]) +
      note("হঠাৎ অ্যাজমার টানের জন্য নয়। ডাক্তারের রেসকিউ পরিকল্পনা রাখুন।"))}, T_MON, ("FDA label", "এফডিএ লেবেল")))
FIGS.append(("montelukast", "montelukast-boxed-warning-mood-sleep", {
  "en": ("Boxed warning", "Watch <i>mood and sleep</i>", tiers([
      ("Watch for", AMBER, "In you or your child", ["Changes in behaviour", "New mood symptoms", "New sleep problems", "Any suicidal thoughts"]),
      ("Then", RED, "Act at once", ["Stop montelukast", "Contact a healthcare provider immediately"]),
      ("Doctor decides", STEEL, "Benefit and risk", ["Allergic rhinitis: only if other treatments do not work or cannot be used", "Asthma: the doctor weighs benefit and risk"])])),
  "bn": ("বক্সড সতর্কতা", "<i>মেজাজ ও ঘুমে</i> নজর রাখুন", tiers([
      ("খেয়াল রাখুন", AMBER, "আপনার বা সন্তানের", ["আচরণে পরিবর্তন", "নতুন মেজাজের সমস্যা", "নতুন ঘুমের সমস্যা", "আত্মহত্যার কোনো চিন্তা"]),
      ("তখন", RED, "সঙ্গে সঙ্গে", ["মন্টেলুকাস্ট বন্ধ করুন", "দ্রুত স্বাস্থ্যসেবাদাতার সঙ্গে যোগাযোগ করুন"]),
      ("ডাক্তার ঠিক করবেন", STEEL, "উপকার ও ঝুঁকি", ["অ্যালার্জিক রাইনাইটিস: অন্য চিকিৎসায় কাজ না হলে বা সহ্য না হলে", "অ্যাজমা: ডাক্তার উপকার ও ঝুঁকি মাপেন"])]))}, T_MON, ("FDA label", "এফডিএ লেবেল")))

# Omeprazole — teal headline, gold keyword
T_OME = dict(k=STEEL, line=GOLD, h=TEAL, kw="#A97A1F", edge=TEAL, badge=GOLD, notebg=SAGE, noteedge=TEAL)
FIGS.append(("omeprazole", "omeprazole-acid-pump-timing", {
  "en": ("Timing", "Before the meal, <i>not after</i>", flow([
      ("Take it", "30 to 60 minutes before a meal. Swallow whole."),
      ("About 1 hour", "Starts to act on the stomach's acid pumps."),
      ("About 2 hours", "Effect peaks."),
      ("About 72 hours", "Effect lasts, because the pump stays blocked; builds up over the first days.")]) +
      note("Twice a day? Before breakfast and before dinner. Use the lowest effective dose for the shortest time.")),
  "bn": ("সময়", "খাবারের আগে, <i>পরে নয়</i>", flow_bn([
      ("খান", "খাবারের ৩০ থেকে ৬০ মিনিট আগে। গোটা গিলুন।"),
      ("প্রায় ১ ঘণ্টা", "পাকস্থলীর অ্যাসিড পাম্পে কাজ শুরু হয়।"),
      ("প্রায় ২ ঘণ্টা", "প্রভাব সর্বোচ্চ হয়।"),
      ("প্রায় ৭২ ঘণ্টা", "পাম্প আটকে থাকায় প্রভাব থাকে; প্রথম কয়েক দিনে জমে ওঠে।")]) +
      note("দিনে দুবার হলে সকালের নাশতা ও রাতের খাবারের আগে। সবচেয়ে কম কার্যকর ডোজ, সবচেয়ে কম সময়।"))}, T_OME, ("StatPearls", "স্ট্যাটপার্লস")))
FIGS.append(("omeprazole", "omeprazole-long-term-use-review", {
  "en": ("Long-term use", "What to <i>review</i>", tiers([
      ("Blood levels", STEEL, "With prolonged use", ["Low vitamin B12", "Low magnesium", "Your doctor may monitor"]),
      ("Gut and bones", AMBER, "Linked or possible", ["C. difficile diarrhoea", "Fractures: possible link with long-term or high-dose use"]),
      ("Older adults", TEAL, "Check the need", ["Review the need after about 8 weeks"])]) +
      note("These are reasons to review, not to stop on your own. Ask your doctor before stopping a long-term PPI.")),
  "bn": ("দীর্ঘমেয়াদি ব্যবহার", "কী <i>পুনর্বিবেচনা</i> করবেন", tiers([
      ("রক্তের মাত্রা", STEEL, "দীর্ঘদিন খেলে", ["ভিটামিন বি১২ কমতে পারে", "ম্যাগনেসিয়াম কমতে পারে", "ডাক্তার পরীক্ষা করতে পারেন"]),
      ("অন্ত্র ও হাড়", AMBER, "সম্পর্ক বা সম্ভাব্য সম্পর্ক", ["সি. ডিফিসাইল ডায়রিয়া", "হাড় ভাঙা: দীর্ঘমেয়াদি বা বেশি ডোজে সম্ভাব্য সম্পর্ক"]),
      ("বয়স্করা", TEAL, "প্রয়োজন যাচাই", ["প্রায় ৮ সপ্তাহ পর প্রয়োজন পুনর্বিবেচনা"])]) +
      note("এগুলো পর্যালোচনার কারণ, নিজে থেকে বন্ধ করার কারণ নয়। বন্ধ করার আগে ডাক্তারকে জিজ্ঞেস করুন।"))}, T_OME, ("StatPearls", "স্ট্যাটপার্লস")))


def main():
    only = set(sys.argv[1:])
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1600, "height": 900})
        for drug, stem, langs, theme, src in FIGS:
            if only and drug not in only: continue
            for lang, (kick, title, inner) in langs.items():
                html = page(lang, kick, title, inner, theme, src[0] if lang == "en" else src[1])
                tmp = ROOT / "_src/kinetics_images/_gm_tmp.html"
                tmp.write_text(html, encoding="utf-8")
                pg.goto(tmp.as_uri(), wait_until="load")
                pg.evaluate("document.fonts.ready.then(()=>[...document.fonts].filter(f=>f.status!=='loaded').length)")
                over = pg.evaluate("document.documentElement.scrollHeight > 900 || [...document.querySelectorAll('.card,.note')].some(e=>e.getBoundingClientRect().bottom>850)")
                png = pg.screenshot(type="png")
                out = ROOT / "assets/img/blog" / drug / (stem + ("-bn" if lang == "bn" else "") + ".webp")
                Image.open(io.BytesIO(png)).convert("RGB").save(out, "WEBP", quality=84, method=6)
                print(out.relative_to(ROOT), f"{out.stat().st_size//1024} KB", "OVERFLOW" if over else "ok")
        b.close()
    (ROOT / "_src/kinetics_images/_gm_tmp.html").unlink(missing_ok=True)

if __name__ == "__main__":
    main()
