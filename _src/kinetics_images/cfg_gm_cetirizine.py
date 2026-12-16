"""Cetirizine explainer graphics."""
from gm_cfg import *
OUT = "assets/img/blog/cetirizine"
PREFIX = "cetirizine"
RECIPE = recipe(TEAL, 'linear-gradient(transparent 20%,rgba(233,130,80,.55) 20%)', CHAR, STEEL, TEAL, CHAR, TEAL, CORAL)
SRC = ('MedlinePlus (US NLM)', 'মেডলাইনপ্লাস (US NLM)')
SOCIAL = dict(ts=(64, 68), pw=540, a=26)
CFG = build(dict(
  kick=('Generic medicine guide', 'জেনেরিক ওষুধ গাইড'),
  title=('<i>Cetirizine</i>: uses and safe use', '<i>সেটিরিজিন</i>: কাজ ও নিরাপদ ব্যবহার'),
  sub=('An antihistamine for allergy symptoms and hives.', 'অ্যালার্জি ও আমবাতের অ্যান্টিহিস্টামিন।')),
  dict(kick=("Key takeaways", "মূল কথা"), title=('Cetirizine in <i>5 points</i>', 'সেটিরিজিন <i>৫ কথায়</i>'),
   legend=[(('Antihistamine', 'Eases allergy symptoms and hives.'), ('অ্যান্টিহিস্টামিন', 'অ্যালার্জি ও আমবাতের উপসর্গ কমায়।')), (('Once a day', 'With or without food, same time daily.'), ('দিনে একবার', 'খাবারের সঙ্গে বা ছাড়া, প্রতিদিন একই সময়ে।')), (('Drowsiness', 'Be careful driving; avoid alcohol.'), ('ঘুম ঘুম ভাব', 'গাড়ি চালানোয় সতর্ক; অ্যালকোহল এড়ান।')), (('Missed dose', 'Skip if next is near; never double.'), ('ডোজ ভুললে', 'পরেরটা কাছে হলে বাদ দিন; দ্বিগুণ নয়।')), (('Emergency', 'Face swelling or breathing trouble: get help.'), ('জরুরি', 'মুখ ফোলা বা শ্বাসকষ্টে সাহায্য নিন।'))], src=SRC), "gm-cetirizine-cover", 26)
CFG["cover"]["src"] = SRC
NAMES = {"cover": "cetirizine-allergy-medicine-cover", "takeaways": "cetirizine-key-takeaways"}
