"""Add two code-drawn section diagrams to each generic-medicine guide (batch 1), EN + BN.

Run once on a fresh main checkout, after _src/kinetics_images/gm_diagrams.py:
    python3 _src/nextweek/upgrade_dec14.py
Touches only the 8 health-tips pages below. Article text unchanged.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SITE = "https://sayedulabrar.site"
BN_DIG = "০১২৩৪৫৬৭৮৯"

# drug: (slug, [(before_h2_id, stem, alt_en, cap_en, alt_bn, cap_bn), ...])
PLAN = {
 "cetirizine": ("cetirizine-uses-side-effects-how-to-take", [
   ("s4", "cetirizine-how-it-works-histamine",
    "Diagram: an allergy trigger makes the body release histamine, histamine causes sneezing and itching, and cetirizine blocks histamine so symptoms ease",
    "How cetirizine works: it blocks histamine; it does not cure the allergy.",
    "চিত্র: অ্যালার্জির কারণে শরীর হিস্টামিন ছাড়ে, হিস্টামিনে হাঁচি ও চুলকানি হয়, সেটিরিজিন হিস্টামিন আটকে উপসর্গ কমায়",
    "সেটিরিজিন কীভাবে কাজ করে: হিস্টামিন আটকায়; অ্যালার্জি সারায় না।"),
   ("s7", "cetirizine-side-effects-when-to-act",
    "Cetirizine side effects in three levels: common effects to mention to a doctor, signs to call a doctor now, and emergency signs such as mouth or tongue swelling",
    "Cetirizine side effects: common, call your doctor now, or get emergency help.",
    "সেটিরিজিনের পার্শ্বপ্রতিক্রিয়া তিন স্তরে: সাধারণ, সঙ্গে সঙ্গে ডাক্তারকে জানানোর লক্ষণ, আর মুখ ফোলার মতো জরুরি লক্ষণ",
    "সেটিরিজিনের পার্শ্বপ্রতিক্রিয়া: সাধারণ, এখনই ডাক্তারকে জানান, নাকি জরুরি সাহায্য।")]),
 "fexofenadine": ("fexofenadine-uses-side-effects-how-to-take", [
   ("s5", "fexofenadine-water-juice-antacid-timing",
    "How to take fexofenadine: with water, not with orange, grapefruit or apple juice, and a few hours apart from aluminium or magnesium antacids",
    "Two habits that matter: water instead of fruit juice, and spacing from antacids.",
    "ফেক্সোফেনাডিন খাওয়ার নিয়ম: পানি দিয়ে খান, কমলা, গ্রেপফ্রুট বা আপেলের জুস দিয়ে নয়, আর অ্যালুমিনিয়াম-ম্যাগনেসিয়াম অ্যান্টাসিড থেকে কয়েক ঘণ্টা ব্যবধান",
    "দুটি জরুরি অভ্যাস: জুসের বদলে পানি, আর অ্যান্টাসিডের সঙ্গে ব্যবধান।"),
   ("s6", "fexofenadine-side-effects-when-to-act",
    "Fexofenadine side effects: common effects such as headache, urgent signs such as swelling or trouble breathing, and hives lasting over 6 weeks",
    "Fexofenadine side effects: common, call a doctor now, or see a doctor.",
    "ফেক্সোফেনাডিনের পার্শ্বপ্রতিক্রিয়া: মাথাব্যথার মতো সাধারণ, ফোলা বা শ্বাসকষ্টের মতো জরুরি লক্ষণ, আর ৬ সপ্তাহের বেশি আমবাত",
    "ফেক্সোফেনাডিনের পার্শ্বপ্রতিক্রিয়া: সাধারণ, এখনই জানান, নাকি ডাক্তার দেখান।")]),
 "montelukast": ("montelukast-uses-side-effects-warning", [
   ("s4", "montelukast-how-it-works-leukotrienes",
    "Diagram: leukotrienes tighten the airways and inflame the nose and lungs; montelukast blocks them and works as a daily preventer, not for a sudden asthma attack",
    "How montelukast works: a daily preventer, not a rescue medicine.",
    "চিত্র: লিউকোট্রিন শ্বাসনালি সংকুচিত করে ও প্রদাহ তৈরি করে; মন্টেলুকাস্ট এদের আটকায়, এটি দৈনিক প্রতিরোধক, হঠাৎ টানের ওষুধ নয়",
    "মন্টেলুকাস্ট কীভাবে কাজ করে: দৈনিক প্রতিরোধক, রেসকিউ ওষুধ নয়।"),
   ("s5", "montelukast-boxed-warning-mood-sleep",
    "Montelukast boxed warning: watch for behaviour, mood or sleep changes or suicidal thoughts, then stop it and contact a healthcare provider immediately",
    "The boxed warning: what to watch and what to do.",
    "মন্টেলুকাস্টের বক্সড সতর্কতা: আচরণ, মেজাজ বা ঘুমের পরিবর্তন বা আত্মহত্যার চিন্তা দেখা দিলে ওষুধ বন্ধ করে সঙ্গে সঙ্গে স্বাস্থ্যসেবাদাতার সঙ্গে যোগাযোগ",
    "বক্সড সতর্কতা: কী খেয়াল রাখবেন, কী করবেন।")]),
 "omeprazole": ("omeprazole-uses-side-effects-how-to-take", [
   ("s5", "omeprazole-acid-pump-timing",
    "Omeprazole timing: take it 30 to 60 minutes before a meal; it starts in about 1 hour, peaks at about 2 hours and its effect lasts about 72 hours",
    "Omeprazole timing: before the meal, not after.",
    "ওমেপ্রাজলের সময়: খাবারের ৩০ থেকে ৬০ মিনিট আগে খান; প্রায় ১ ঘণ্টায় কাজ শুরু, ২ ঘণ্টায় সর্বোচ্চ, প্রভাব প্রায় ৭২ ঘণ্টা",
    "ওমেপ্রাজলের সময়: খাবারের আগে, পরে নয়।"),
   ("s7", "omeprazole-long-term-use-review",
    "Long-term omeprazole use: review vitamin B12, magnesium, C. difficile diarrhoea, possible fracture link, and the need after about 8 weeks in older adults",
    "Long-term PPI use: reasons to review with your doctor, not to stop on your own.",
    "দীর্ঘমেয়াদি ওমেপ্রাজল: ভিটামিন বি১২, ম্যাগনেসিয়াম, সি. ডিফিসাইল ডায়রিয়া, হাড় ভাঙার সম্ভাব্য সম্পর্ক এবং বয়স্কদের ৮ সপ্তাহ পর পুনর্বিবেচনা",
    "দীর্ঘমেয়াদি পিপিআই: ডাক্তারের সঙ্গে পর্যালোচনার কারণ, নিজে বন্ধ করার নয়।")]),
}

def fig_html(drug, stem, alt, cap, n, bn):
    src = f"/assets/img/blog/{drug}/{stem}{'-bn' if bn else ''}.webp?v=1"
    label = f"চিত্র {BN_DIG[n]}" if bn else f"Figure {n}"
    return (f'<figure class="article-figure"><a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{alt}" '
            f'width="1600" height="900" loading="lazy" decoding="async"></a><figcaption>{label} · {cap}</figcaption></figure>')

def img_obj(drug, stem, alt, cap, bn):
    u = f"{SITE}/assets/img/blog/{drug}/{stem}{'-bn' if bn else ''}.webp"
    return {"@type": "ImageObject", "contentUrl": u, "url": u, "name": cap, "caption": cap, "description": alt,
            "width": 1600, "height": 900, "inLanguage": "bn-BD" if bn else "en-BD", "encodingFormat": "image/webp",
            "creator": {"@type": "Person", "name": "Sayedul Abrar", "url": f"{SITE}/about/"},
            "creditText": "Sayedul Abrar", "copyrightNotice": "© 2026 Sayedul Abrar"}

def patch_jsonld(h, objs):
    def rep(m):
        d = json.loads(m.group(1))
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        hit = False
        for g in nodes:
            if isinstance(g, dict) and g.get("@type") == "BlogPosting":
                im = g.get("image")
                im = im if isinstance(im, list) else ([im] if im else [])
                have = {json.dumps(x, sort_keys=True) for x in im}
                im += [o for o in objs if json.dumps(o, sort_keys=True) not in have]
                g["image"] = im; hit = True
        if not hit: return m.group(0)
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, h, flags=re.S)

def main():
    for drug, (slug, figs) in PLAN.items():
        for bn in (False, True):
            p = ROOT / "health-tips" / (slug + ("-bangla" if bn else "")) / "index.html"
            h = p.read_text(encoding="utf-8")
            if figs[0][1] in h:
                print("already done:", p.relative_to(ROOT)); continue
            # existing takeaways figure becomes the last number
            h = h.replace("চিত্র ১ ·", "চিত্র ৩ ·") if bn else h.replace("Figure 1 ·", "Figure 3 ·")
            objs = []
            for n, (h2, stem, ae, ce, ab, cb) in enumerate(figs, 1):
                alt, cap = (ab, cb) if bn else (ae, ce)
                marker = f'<h2 id="{h2}"'
                assert h.count(marker) == 1, (p, marker)
                h = h.replace(marker, fig_html(drug, stem, alt, cap, n, bn) + marker)
                objs.append(img_obj(drug, stem, alt, cap, bn))
            h = patch_jsonld(h, objs)
            p.write_text(h, encoding="utf-8")
            print("updated:", p.relative_to(ROOT))

if __name__ == "__main__":
    main()
