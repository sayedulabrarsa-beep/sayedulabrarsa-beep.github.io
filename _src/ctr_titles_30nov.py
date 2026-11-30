#!/usr/bin/env python3
"""30 Nov 2026 CTR pass: titles/descriptions matched to the exact searches Search Console shows for pages
with many impressions and no clicks (last 28 days). Sets <title>, og:title, twitter:title and the three descriptions.
Re-runnable (skips a page already set)."""
import pathlib, re, html
R = pathlib.Path(__file__).resolve().parent.parent
E = lambda s: html.escape(s, quote=True)
S = " | Sayedul Abrar"
CHANGES = {
 # 'মেয়াদ শেষ হওয়ার তারিখ' 197 impr, pos 7.4, 0 clicks
 "blog/expiry-date-vs-manufacturing-date-medicine-bangla": ("মেয়াদ শেষ হওয়ার তারিখ কী? ওষুধের EXP ও MFG পড়ার নিয়ম",
   "মেয়াদ শেষ হওয়ার তারিখ (EXP) কী, উৎপাদনের তারিখ (MFG) থেকে পার্থক্য, 07/2027 মানে কোন দিন, আর মেয়াদোত্তীর্ণ ওষুধ কেন খাবেন না।"),
 # 279 impr, pos 12: 'আয়রন ট্যাবলেট খাওয়ার নিয়ম', 'কখন খেতে হয়', 'কতদিন খেতে হয়'
 "blog/how-to-take-iron-tablets-properly-bangla": ("আয়রন ট্যাবলেট খাওয়ার নিয়ম: কখন খেতে হয়, খাবারের আগে না পরে?",
   "আয়রন ট্যাবলেট কখন খেতে হয়, খালি পেটে না খাবারের পরে, চা-দুধ থেকে কত ঘণ্টা দূরে, কতদিন খেতে হয় ও ডোজ বাদ পড়লে কী করবেন।"),
 # 110 impr, pos 8.5: 'qa and qc difference bangla'
 "blog/quality-assurance-vs-quality-control-bangla": ("QA ও QC-এর পার্থক্য বাংলায়: ওষুধশিল্পে কাজ ও উদাহরণ",
   "QA ও QC-এর পার্থক্য সহজ বাংলায়: কোয়ালিটি অ্যাসিউরেন্স প্রতিরোধ করে, কোয়ালিটি কন্ট্রোল পরীক্ষা করে। GMP, OOS ও CAPA উদাহরণসহ।"),
 # 58 impr, pos 11.8: 'api full form in pharma', 'api meaning pharma'
 "blog/active-pharmaceutical-ingredient-api-from-raw-material-to-medicine-bangla": ("API এর পূর্ণরূপ কী? ফার্মায় Active Pharmaceutical Ingredient",
   "ফার্মায় API এর পূর্ণরূপ Active Pharmaceutical Ingredient। API কী, কাঁচামাল থেকে কীভাবে তৈরি, পরীক্ষা ও GMP, সহজ বাংলায় ধাপে ধাপে।"),
 "blog/active-pharmaceutical-ingredient-api-from-raw-material-to-medicine": ("API Full Form in Pharma: Active Pharmaceutical Ingredient",
   "API full form in pharma: Active Pharmaceutical Ingredient. What an API is, how it is made, purified and tested, and how it becomes a finished medicine."),
 # 158 impr, pos 39.7, title was 73 chars
 "blog/generic-name-vs-brand-name": ("Generic Name vs Brand Name of Medicine: Simple Guide", None),
 # 48 impr, pos 6.3, 0 clicks
 "blog/drug-vs-medicine-bangla": ("ড্রাগ ও মেডিসিনের পার্থক্য কী? ওষুধ আর ড্রাগ কি একই?", None),
 # 42 impr, pos 11.6, description was exactly 160 and ended with the byline
 "blog/what-is-the-pharmaceutical-industry-bangla": (None,
   "বাংলাদেশের ওষুধ শিল্প কীভাবে কাজ করে: API, স্থানীয় উৎপাদন, DGDA-র অনুমোদন, GMP, মান নিয়ন্ত্রণ ও ফার্মেসি পর্যন্ত বিতরণ, সহজ বাংলায়।"),
}
for path, (title, desc) in CHANGES.items():
    p = R / path / "index.html"; t = p.read_text(encoding="utf-8")
    if title:
        assert len(title) <= 64, (path, len(title))
        t = re.sub(r"<title>.*?</title>", f"<title>{E(title)}{S}</title>", t, count=1, flags=re.S)
        for pat in (r'(<meta property="og:title" content=")[^"]*(")', r'(<meta name="twitter:title" content=")[^"]*(")'):
            t = re.sub(pat, lambda m: m.group(1) + E(title) + m.group(2), t, count=1)
    if desc:
        assert len(desc) <= 160, (path, len(desc))
        for pat in (r'(<meta name="description" content=")[^"]*(")', r'(<meta property="og:description" content=")[^"]*(")', r'(<meta name="twitter:description" content=")[^"]*(")'):
            t = re.sub(pat, lambda m: m.group(1) + E(desc) + m.group(2), t, count=1)
    p.write_text(t, encoding="utf-8"); print("ok", path)

# Descriptions over 160 characters (Google cuts them off); facts unchanged, only shortened.
SHORT = {
 "blog": "Pharmacist-written guides in English and Bangla on medicine safety, pharmacology, manufacturing and Bangladesh’s pharma industry, by Sayedul Abrar.",
 "blog/bioequivalence-studies-how-generic-medicines-compared": "How bioequivalence studies compare generic medicines: AUC, Cmax, crossover design, the 80–125% interval, biowaivers and Bangladesh DGDA guidance.",
 "blog/pharmaceutical-regulatory-inspections-what-inspectors-check": "How regulators plan risk-based pharma inspections, check facilities and supply chains, record findings and review CAPA, with Bangladesh DGDA context.",
 "sayedul-abrar-logo": "The official Sayedul Abrar (Abrar) logo: a gold SA monogram on black, the personal brand of a pharmacist and Product Executive in Bangladesh.",
 "community": "Sayedul Abrar’s community and student leadership: pharmacy activities, Daffodil International University links, education events and Agrojatra Foundation.",
 "vlog/mirinja-valley-december-2024": "Mirinja Valley travel guide by Sayedul Abrar: location, nearby sights, routes from Dhaka and Chattogram, best time to visit, tips and a personal diary.",
 "vlog/chapainawabganj-sona-masjid-travel-guide": "Chapainawabganj with Sayedul Abrar: Chhoto Sona Masjid, Darasbari Mosque, Tahkhana Complex, routes, distances and photos. বাংলা গাইডসহ।",
 "blog/square-pharmaceuticals-company-profile-bangladesh": "Square Pharmaceuticals PLC profile: board, head office, plants and an interactive explorer of its top brands by quarter and class (IQVIA, MAT Sep 2026).",
}
for path, desc in SHORT.items():
    assert len(desc) <= 160, (path, len(desc))
    p = R / path / "index.html"; t = p.read_text(encoding="utf-8")
    for pat in (r'(<meta name="description" content=")[^"]*(")', r'(<meta property="og:description" content=")[^"]*(")', r'(<meta name="twitter:description" content=")[^"]*(")'):
        t = re.sub(pat, lambda m: m.group(1) + E(desc) + m.group(2), t, count=1)
    p.write_text(t, encoding="utf-8"); print("desc", path, len(desc))
