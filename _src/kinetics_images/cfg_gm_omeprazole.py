"""Omeprazole explainer graphics."""
from gm_cfg import *
OUT = "assets/img/blog/omeprazole"
PREFIX = "omeprazole"
RECIPE = recipe(CHAR, 'linear-gradient(transparent 20%,rgba(220,235,231,1) 20%)', TEAL, CORAL, TEAL, STEEL, CORAL, STEEL)
SRC = ('StatPearls (NCBI); DailyMed', 'স্ট্যাটপার্লস (NCBI); DailyMed')
SOCIAL = dict(ts=(64, 68), pw=540, a=34)
CFG = build(dict(
  kick=('Generic medicine guide', 'জেনেরিক ওষুধ গাইড'),
  title=('<i>Omeprazole</i>: timing and long-term use', '<i>ওমেপ্রাজল</i>: সময় ও দীর্ঘমেয়াদি ব্যবহার'),
  sub=('A proton pump inhibitor for ulcers and reflux.', 'আলসার ও রিফ্লাক্সের প্রোটন পাম্প ইনহিবিটর।')),
  dict(kick=("Key takeaways", "মূল কথা"), title=('Omeprazole in <i>5 points</i>', 'ওমেপ্রাজল <i>৫ কথায়</i>'),
   legend=[(('Acid pump blocker', 'A PPI that lowers stomach acid.'), ('অ্যাসিড পাম্প বন্ধ করে', 'PPI, পেটের অ্যাসিড কমায়।')), (('Before meals', '30 to 60 minutes before eating.'), ('খাবারের আগে', 'খাবারের ৩০–৬০ মিনিট আগে।')), (('Lowest dose', 'Shortest time that works.'), ('কম ডোজ', 'যতটা কম সময় চলে।')), (('Long term', 'Review: B12, magnesium, C. difficile.'), ('দীর্ঘমেয়াদে', 'পর্যালোচনা: বি১২, ম্যাগনেসিয়াম, সি. ডিফিসাইল।')), (('Interactions', 'Clopidogrel, warfarin: ask first.'), ('মিথস্ক্রিয়া', 'ক্লোপিডোগ্রেল, ওয়ারফারিন: আগে জিজ্ঞেস করুন।'))], src=SRC), "gm-omeprazole-cover", 34)
CFG["cover"]["src"] = SRC
NAMES = {"cover": "omeprazole-acid-medicine-cover", "takeaways": "omeprazole-key-takeaways"}
