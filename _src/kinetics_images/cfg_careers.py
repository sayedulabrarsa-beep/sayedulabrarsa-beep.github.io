"""Pharmacy careers figures: code-drawn only (no photos)."""
OUT = "assets/img/blog/pharmacy-careers"
PREFIX = "pharmacy-careers"
NAMES = {"cover": "pharmacy-careers-bangladesh-cover", "reg": "pharmacy-careers-registration-steps", "take": "pharmacy-careers-key-takeaways"}
RECIPE = ".title{color:#174F52}.title em{color:#E98250}.kick{color:#526D82}.kick:before{background:#D8A84E}.byline{background:#174F52}"
SRC = ("Pharmacy Ordinance 1976; DGDA; East West University", "Pharmacy Ordinance 1976; DGDA; East West University")
def rows(items, vb_w=908, vb_h=742):
    def f(bn):
        out = ""; n = len(items); h = (vb_h - 40 - (n - 1) * 16) / n
        for i, (en, b, col) in enumerate(items):
            t, s = b if bn else en
            y = 20 + i * (h + 16); num = str(i + 1).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")) if bn else str(i + 1)
            out += (f'<rect x="24" y="{y}" width="{vb_w-48}" height="{h}" rx="18" fill="#F7F1E6"/><rect x="24" y="{y}" width="12" height="{h}" rx="6" fill="{col}"/>'
                    f'<circle cx="100" cy="{y+h/2}" r="34" fill="{col}"/><text class="b" x="100" y="{y+h/2+11}" text-anchor="middle" font-size="32" style="fill:#fff">{num}</text>'
                    f'<text class="b" x="165" y="{y+h/2-6}" font-size="34">{t}</text><text x="165" y="{y+h/2+34}" font-size="26">{s}</text>')
        return out
    return f
PATHS = rows([
    (("Industry", "Production, QA, QC, R&amp;D, marketing"), ("ওষুধ শিল্প", "প্রোডাকশন, QA, QC, R&amp;D, মার্কেটিং"), "#174F52"),
    (("Hospital &amp; community", "Safe medicine use and counselling"), ("হাসপাতাল ও কমিউনিটি", "নিরাপদ ওষুধ ব্যবহার ও পরামর্শ"), "#E98250"),
    (("Regulation &amp; government", "DGDA and other public bodies"), ("নিয়ন্ত্রণ ও সরকারি চাকরি", "DGDA ও অন্যান্য প্রতিষ্ঠান"), "#526D82"),
    (("Research &amp; teaching", "Studies, labs and universities"), ("গবেষণা ও শিক্ষকতা", "গবেষণা, ল্যাব ও বিশ্ববিদ্যালয়"), "#D8A84E"),
    (("Further study", "M.Pharm, PhD, study abroad"), ("উচ্চশিক্ষা", "M.Pharm, PhD, বিদেশে পড়া"), "#174F52")])
STEPS = rows([
    (("Recognised pharmacy degree", "Check your programme is recognised"), ("স্বীকৃত ফার্মেসি ডিগ্রি", "প্রোগ্রাম স্বীকৃত কি না যাচাই করুন"), "#174F52"),
    (("Apply to the Pharmacy Council", "Confirm current documents and fees"), ("ফার্মেসি কাউন্সিলে আবেদন", "বর্তমান কাগজপত্র ও ফি জেনে নিন"), "#526D82"),
    (("Registered pharmacist", "Degree holders: Register A"), ("রেজিস্টার্ড ফার্মাসিস্ট", "ডিগ্রিধারী: Register A"), "#E98250")])
TAKE = rows([
    (("Register first", "Required to practise as a pharmacist"), ("আগে রেজিস্ট্রেশন", "প্র্যাকটিসের জন্য আবশ্যক"), "#174F52"),
    (("Explore more than one path", "Industry, hospital, regulation, research"), ("একাধিক পথ দেখুন", "শিল্প, হাসপাতাল, নিয়ন্ত্রণ, গবেষণা"), "#E98250"),
    (("Verify current rules", "Read the latest official circulars"), ("বর্তমান নিয়ম যাচাই", "সর্বশেষ সরকারি বিজ্ঞপ্তি পড়ুন"), "#526D82")])
CFG = {
 "cover": dict(svg=PATHS, kick=("Pharmacy careers", "ফার্মেসি ক্যারিয়ার"), title=("Where can a <em>B.Pharm</em> take you?", "<em>B.Pharm</em>-এর পর কোথায় যাবেন?"), sub=("Five paths in Bangladesh", "বাংলাদেশে পাঁচটি পথ"), byline=True, src=SRC, ts=(66, 66)),
 "reg": dict(svg=STEPS, kick=("Step one", "প্রথম ধাপ"), title=("Pharmacist <em>registration</em>", "ফার্মাসিস্ট <em>রেজিস্ট্রেশন</em>"), sub=("Needed before you practise", "প্র্যাকটিসের আগে দরকার"), src=("Pharmacy Ordinance, 1976", "Pharmacy Ordinance, 1976"), ts=(60, 64)),
 "take": dict(svg=TAKE, kick=("Remember", "মনে রাখুন"), title=("Key <em>takeaways</em>", "মূল <em>কথা</em>"), src=SRC, ts=(70, 74)),
}
def social(bn):
    items = [("ওষুধ শিল্প" if bn else "Industry", "#174F52"), ("হাসপাতাল" if bn else "Hospital", "#E98250"), ("সরকারি চাকরি" if bn else "Regulation", "#526D82"), ("গবেষণা" if bn else "Research", "#D8A84E"), ("উচ্চশিক্ষা" if bn else "Further study", "#174F52")]
    out = ""
    for i, (t, c) in enumerate(items):
        y = 16 + i * 90
        out += f'<rect x="18" y="{y}" width="504" height="76" rx="16" fill="#F7F1E6"/><rect x="18" y="{y}" width="10" height="76" rx="5" fill="{c}"/><circle cx="72" cy="{y+38}" r="14" fill="{c}"/><text class="b" x="108" y="{y+50}" font-size="33">{t}</text>'
    return out
SOCIAL = dict(svg=social, cx=608, pw=500, ts=(50, 52), byline=False, src=("", ""))
