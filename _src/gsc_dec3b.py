"""3 Dec 2026 (b): extra searched-wording FAQs on pages that already exist (heartburn EN/BN, cold chain BN)."""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
src=open("_src/gsc_dec3_improve.py",encoding="utf8").read()
head,rest=src.split("report = []",1)
loop=rest.split("# --- redirect stubs")[0]
exec(head)
ADD={
 "health-tips/heartburn-vs-acid-reflux-vs-gerd-bangla":("PPI কী?",[
  ("অ্যাসিড রিফ্লাক্সের লক্ষণ কী?","অ্যাসিড রিফ্লাক্সের সাধারণ লক্ষণ হলো বুকের মাঝখানে জ্বালাপোড়া, মুখে টক বা তেতো স্বাদ বা খাবার উঠে আসা, বুকে অস্বস্তি, গিলতে অসুবিধা এবং দীর্ঘদিনের কাশি বা গলা বসে যাওয়া। উপসর্গ প্রায়ই খাওয়ার পর ও রাতে বাড়ে। গিলতে ব্যথা বা বুকে ব্যথা হলে ডাক্তার দেখান।"),
  ("GERD মানে কী? (বাংলায় অর্থ)","GERD-এর পূর্ণরূপ Gastroesophageal Reflux Disease (গ্যাস্ট্রোইসোফেজিয়াল রিফ্লাক্স ডিজিজ)। এটি এমন অবস্থা, যেখানে পাকস্থলীর ভেতরের জিনিস বারবার খাদ্যনালিতে উঠে আসে এবং কষ্টদায়ক উপসর্গ বা সমস্যা তৈরি করে।"),
  ("রিফ্লাক্স মানে কী?","রিফ্লাক্স মানে পাকস্থলীর ভেতরের জিনিস খাদ্যনালিতে উঠে আসা। খাদ্যনালি ও পাকস্থলীর মাঝের পেশির বলয় (LES) ভুল সময়ে ঢিলা হলে বা ঠিকমতো বন্ধ না হলে এমন হতে পারে।"),
  ("আমার অ্যাসিড রিফ্লাক্স না GERD, কীভাবে বুঝব?","নিজে নিশ্চিত করা কঠিন। রিফ্লাক্স মাঝেমধ্যে হতে পারে, কিন্তু তা বারবার ফিরে এসে কষ্টদায়ক উপসর্গ বা সমস্যা তৈরি করলে তাকে GERD বলা হয়। উপসর্গ বারবার হলে, গিলতে ব্যথা হলে বা বুকে ব্যথা হলে ডাক্তারের পরামর্শ নিন।"),
 ]),
 "health-tips/heartburn-vs-acid-reflux-vs-gerd":("What is a PPI?",[
  ("What are the symptoms of acid reflux?","Common symptoms are a burning feeling behind the breastbone, a sour or bitter taste or food coming back up, chest discomfort, trouble or pain when swallowing, and a long-lasting cough or hoarse voice. Symptoms are often worse after meals and at night. Chest pain can also come from the heart, so see a doctor if you are unsure."),
  ("What does GERD stand for?","GERD stands for gastroesophageal reflux disease. It is reflux that keeps coming back and causes troublesome symptoms or problems, rather than an occasional episode of stomach contents flowing back up into the food pipe."),
  ("How do I know if I have acid reflux or GERD?","You cannot be sure on your own. Reflux can happen occasionally, but when it keeps coming back and causes troublesome symptoms or problems, it is called GERD. See a doctor if symptoms are frequent, if swallowing is painful, or if you have chest pain."),
 ]),
 "blog/pharmaceutical-cold-chain-medicines-storage-transport-bangla":("বাংলাদেশে DGDA নির্দেশিকায় কী আছে?",[
  ("ফার্মাসিউটিক্যাল কোল্ড চেইন কী?","ফার্মাসিউটিক্যাল কোল্ড চেইন হলো সময় ও তাপমাত্রা-সংবেদনশীল ওষুধের জন্য নিয়ন্ত্রিত, পর্যবেক্ষণ করা ও নথিভুক্ত যাত্রাপথ। এটি প্রস্তুতকারক, গুদাম, পরিবহনকারী, বিতরণকারী, ফার্মেসি বা হাসপাতাল এবং রোগীকে যুক্ত করে। প্রয়োজনীয় তাপমাত্রা ওষুধের লেবেল নির্ধারণ করে।"),
  ("ওষুধের তাপমাত্রা-নিয়ন্ত্রিত পরিবহন বলতে কী বোঝায়?","এর অর্থ তাপমাত্রা-সংবেদনশীল ওষুধ প্রস্তুতকারকের নির্ধারিত শর্তের মধ্যে রেখে পরিবহন করা, উপযুক্ত প্যাকেজিং, প্রশিক্ষিত কর্মী এবং প্রতিটি হস্তান্তরে নির্ভরযোগ্য তাপমাত্রার রেকর্ড সহ। WHO TRS 961, Annex 9-এ সংরক্ষণ ও পরিবহনের মডেল নির্দেশিকা আছে।"),
  ("ওষুধের কোল্ড চেইন কেন গুরুত্বপূর্ণ?","একটি ওষুধ নির্ধারিত মান নিয়েই কারখানা ছাড়তে পারে, কিন্তু রোগীর কাছে পৌঁছানোর আগে তাপ, জমে যাওয়া, দেরি বা বিদ্যুৎ বিভ্রাটের মুখে পড়তে পারে। নিয়ন্ত্রিত কোল্ড চেইন শুধু ফ্রিজের ভেতরে নয়, প্রতিটি হস্তান্তরে মান রক্ষায় সাহায্য করে।"),
 ]),
}
RENAME=[]
report=[]
exec(loop)
for r in report: print(r)
