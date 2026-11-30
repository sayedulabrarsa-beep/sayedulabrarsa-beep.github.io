"""Fexofenadine explainer graphics."""
from gm_cfg import *
OUT = "assets/img/blog/fexofenadine"
PREFIX = "fexofenadine"
RECIPE = recipe(CHAR, 'linear-gradient(transparent 82%,#D8A84E 82%)', TEAL, CORAL, GOLD, STEEL, TEAL, GOLD)
SRC = ('MedlinePlus (US NLM)', 'মেডলাইনপ্লাস (US NLM)')
SOCIAL = dict(ts=(64, 68), pw=540, a=26)
CFG = build(dict(
  kick=('Generic medicine guide', 'জেনেরিক ওষুধ গাইড'),
  title=('<i>Fexofenadine</i>: water, not juice', '<i>ফেক্সোফেনাডিন</i>: পানি, জুস নয়'),
  sub=('An allergy antihistamine and its two small rules.', 'অ্যালার্জির অ্যান্টিহিস্টামিন ও দুটি ছোট নিয়ম।')),
  dict(kick=("Key takeaways", "মূল কথা"), title=('Fexofenadine in <i>5 points</i>', 'ফেক্সোফেনাডিন <i>৫ কথায়</i>'),
   legend=[(('Antihistamine', 'Eases allergy symptoms and hives.'), ('অ্যান্টিহিস্টামিন', 'অ্যালার্জি ও আমবাতের উপসর্গ কমায়।')), (('Water only', 'No orange, grapefruit or apple juice.'), ('শুধু পানি', 'কমলা, গ্রেপফ্রুট বা আপেলের জুস নয়।')), (('Antacids', 'Keep Al/Mg antacids a few hours apart.'), ('অ্যান্টাসিড', 'Al/Mg অ্যান্টাসিড কয়েক ঘণ্টা আগে-পরে।')), (('Kidney disease', 'Tell your doctor first.'), ('কিডনির রোগ', 'আগে ডাক্তারকে জানান।')), (('Emergency', 'Swelling or breathing trouble: get help.'), ('জরুরি', 'ফোলা বা শ্বাসকষ্টে সাহায্য নিন।'))], src=SRC), "gm-fexofenadine-cover", 26)
CFG["cover"]["src"] = SRC
NAMES = {"cover": "fexofenadine-allergy-medicine-cover", "takeaways": "fexofenadine-key-takeaways"}
