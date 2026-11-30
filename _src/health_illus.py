"""In-article illustrations for Health Tips pages (added 30 Nov 2026, pictures supplied by Abrar).

Each entry: section index it follows (0-based, same index in English and Bangla), file name
(in /assets/img/health/<slug>/, one picture for both languages: it has no text), width, height,
English alt, Bangla alt, English caption, Bangla caption.
Read by _src/health_articles.py, so the pictures survive every rebuild.
"""
ILLUS = {
 "how-to-make-and-give-ors-correctly": [
  (1, "ors-steps-illustration", 1600, 900,
   "Illustration of a mother making ORS: washing hands with soap, pouring clean water into a measuring jug, emptying one whole packet, stirring, and covering the jug.",
   "ওরস্যালাইন বানানোর ছবি: সাবান দিয়ে হাত ধোয়া, মাপের জগে বিশুদ্ধ পানি নেওয়া, পুরো এক প্যাকেট ঢালা, নাড়া এবং জগ ঢেকে রাখা।",
   "Wash hands, measure the water, add the whole packet, stir, cover. Use a measured jug or bottle, not a guessed glass.",
   "হাত ধুন, পানি মাপুন, পুরো প্যাকেট দিন, নাড়ুন, ঢেকে রাখুন। আন্দাজের গ্লাস নয়, মাপা জগ বা বোতল ব্যবহার করুন।"),
  (3, "ors-giving-child-illustration", 1600, 900,
   "Illustration in four panels: a tired child with diarrhoea, the mother giving ORS slowly with a spoon, the child taking small sips, and the child smiling with a thumbs up.",
   "চার ভাগের ছবি: ডায়রিয়ায় দুর্বল শিশু, মা চামচে ধীরে ধীরে ওরস্যালাইন খাওয়াচ্ছেন, শিশু অল্প অল্প চুমুক দিচ্ছে, আর শেষে শিশু হাসছে।",
   "Small sips, often and slowly, with a spoon or cup. Keep feeding as usual.",
   "চামচ বা কাপে অল্প অল্প করে, বারবার, ধীরে দিন। স্বাভাবিক খাবারও চালিয়ে যান।"),
 ],
 "child-cold-or-pneumonia-danger-signs": [
  (1, "child-breathing-check-illustration", 1600, 900,
   "Illustration: a mother calms her sick child, times his breathing with her watch, holds him close, and takes him to a clinic where a doctor welcomes them.",
   "ছবি: মা অসুস্থ শিশুকে শান্ত করছেন, ঘড়ি দেখে শ্বাস গুনছেন, কোলে নিচ্ছেন, তারপর ক্লিনিকে নিয়ে যাচ্ছেন যেখানে ডাক্তার অপেক্ষা করছেন।",
   "Count the breaths for one full minute by the clock while the child is calm. If breathing is fast, take the child to a doctor.",
   "শিশু শান্ত থাকা অবস্থায় ঘড়ি দেখে পুরো এক মিনিট শ্বাস গুনুন। শ্বাস দ্রুত হলে ডাক্তারের কাছে নিন।"),
  (2, "chest-indrawing-illustration", 1600, 900,
   "Illustration comparing a healthy, smiling child with a sick child whose lower chest pulls in under the ribs while breathing in (chest indrawing).",
   "তুলনার ছবি: বাঁ পাশে সুস্থ হাসিখুশি শিশু, ডান পাশে অসুস্থ শিশু যার শ্বাস নেওয়ার সময় পাঁজরের নিচে বুক দেবে যাচ্ছে।",
   "Left: normal. Right: the lower chest pulls in when the child breathes in. This is a danger sign: see a doctor quickly.",
   "বাঁয়ে স্বাভাবিক। ডানে শ্বাস নেওয়ার সময় বুকের নিচের অংশ দেবে যাচ্ছে। এটি বিপদচিহ্ন: দ্রুত ডাক্তার দেখান।"),
 ],
 "food-poisoning-what-to-do-at-home": [
  (1, "food-poisoning-symptoms-illustration", 1600, 900,
   "Illustration of a woman on a sofa holding her stomach in pain and thinking about the toilet, showing stomach cramps and loose stools.",
   "ছবি: সোফায় বসে পেট চেপে ধরা এক নারী, পেটে মোচড় আর বারবার টয়লেটে যাওয়ার কথা ভাবছেন।",
   "Stomach cramps and loose stools are common signs of food poisoning.",
   "পেটে মোচড় আর পাতলা পায়খানা ফুড পয়জনিংয়ের সাধারণ লক্ষণ।"),
  (2, "food-poisoning-recovery-illustration", 1600, 447,
   "Illustration of light food (soft rice, banana and a light soup) beside hands being washed with soap under a tap.",
   "ছবি: হালকা খাবার (নরম ভাত, কলা ও পাতলা স্যুপ) আর কলের পানিতে সাবান দিয়ে হাত ধোয়া।",
   "When you feel ready, eat light food. Wash hands with soap after the toilet and before cooking or eating.",
   "খেতে পারলে হালকা খাবার খান। টয়লেটের পর এবং রান্না বা খাওয়ার আগে সাবান দিয়ে হাত ধুন।"),
 ],
}
