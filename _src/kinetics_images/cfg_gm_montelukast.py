"""Montelukast explainer graphics."""
from gm_cfg import *
OUT = "assets/img/blog/montelukast"
PREFIX = "montelukast"
RECIPE = recipe(TEAL, 'rgba(216,168,78,.55)', CHAR, CORAL, TEAL, STEEL, CHAR, CORAL)
SRC = ('FDA label (DailyMed); MedlinePlus', 'FDA লেবেল (DailyMed); মেডলাইনপ্লাস')
SOCIAL = dict(ts=(64, 68), pw=540, a=30)
CFG = build(dict(
  kick=('Generic medicine guide', 'জেনেরিক ওষুধ গাইড'),
  title=('<i>Montelukast</i>: use it, know the warning', '<i>মন্টেলুকাস্ট</i>: ব্যবহার ও সতর্কতা'),
  sub=('A daily preventer, not a rescue medicine.', 'দৈনিক প্রতিরোধক, জরুরি ওষুধ নয়।')),
  dict(kick=("Key takeaways", "মূল কথা"), title=('Montelukast in <i>5 points</i>', 'মন্টেলুকাস্ট <i>৫ কথায়</i>'),
   legend=[(('Daily preventer', 'For asthma and allergic rhinitis.'), ('দৈনিক প্রতিরোধক', 'অ্যাজমা ও অ্যালার্জিক রাইনাইটিসে।')), (('Not for attacks', 'Keep your rescue plan.'), ('টানের জন্য নয়', 'রেসকিউ পরিকল্পনা বহাল রাখুন।')), (('Evening dose', 'For asthma, once daily in the evening.'), ('সন্ধ্যায় ডোজ', 'অ্যাজমায় দিনে একবার সন্ধ্যায়।')), (('Boxed warning', 'Mood or behaviour change: stop, call a doctor.'), ('বক্সড সতর্কতা', 'মেজাজ বা আচরণ বদলালে বন্ধ করে ডাক্তারকে জানান।')), (('No steroid swap', 'Do not replace steroids on your own.'), ('স্টেরয়েড বদল নয়', 'নিজে থেকে স্টেরয়েডের বদলে দেবেন না।'))], src=SRC), "gm-montelukast-cover", 30)
CFG["cover"]["src"] = SRC
NAMES = {"cover": "montelukast-asthma-allergy-medicine-cover", "takeaways": "montelukast-key-takeaways"}
