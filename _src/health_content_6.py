# Health Tips articles, part 6: child fever and rash (measles or dengue). Written 3 Dec 2026.
D = "2026-12-03"


def tbl(label, head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div class="table-scroll" role="region" aria-label="{label}" tabindex="0"><table class="compare-table"><thead><tr>{th}</tr></thead>'
            f'<tbody>{tr}</tbody></table></div>')


ARTICLES = [
# ------------------------------------------------------------------ 2. Fever and rash: measles or dengue
{
"slug": "child-fever-and-rash-measles-or-dengue-when-to-worry", "date": D, "mins": 6, "pal": "teal", "pal2": "sage", "icon": "thermo",
"about": "Fever with rash in children", "related": ["measles-symptoms-mr-vaccine-bangladesh", "dengue-danger-signs-when-to-go-to-hospital", "paracetamol-safety-and-proper-use", "how-to-make-and-give-ors-correctly"],
"img": {
 "cover": {"file": "child-fever-rash-measles-dengue-cover", "v": 3, "full": True, "photo": "fever-rash-cover.png", "alt": "Illustration of a mother at home touching her feverish daughter's forehead; the child has small red spots on her cheek and neck. Title: Fever and rash, measles or dengue. By Sayedul Abrar, Pharmacist.",
   "cap": "Child with fever and rash: measles, dengue or something else?",
   "alt_bn": "ঘরে মা জ্বরে আক্রান্ত মেয়ের কপালে হাত রেখেছেন; শিশুটির গালে ও গলায় ছোট লালচে দাগ। শিরোনাম: জ্বর ও র‍্যাশ, হাম না ডেঙ্গু। লেখক ফার্মাসিস্ট সাইয়্যেদুল আবরার।",
   "cap_bn": "শিশুর জ্বর ও র‍্যাশ: হাম, ডেঙ্গু না অন্য কিছু?"},
 "takeaways": {"file": "child-fever-rash-measles-dengue-key-takeaways", "alt": "Fever and rash key takeaways card: do not guess at home, both measles and dengue are around, check breathing and fluids, paracetamol only until a doctor decides, dengue danger signs can start when fever falls, press a glass on the rash.",
   "cap": "Five things to remember when a child has fever and rash.",
   "alt_bn": "জ্বর ও র‍্যাশের মূল কথা: বাসায় আন্দাজ করবেন না, হাম ও ডেঙ্গু দুটোই আছে, শ্বাস ও তরল দেখুন, ডাক্তার ঠিক না করা পর্যন্ত শুধু প্যারাসিটামল, জ্বর কমলে ডেঙ্গুর বিপদচিহ্ন শুরু হতে পারে, র‍্যাশে গ্লাস চেপে দেখুন।",
   "cap_bn": "শিশুর জ্বর ও র‍্যাশে মনে রাখার পাঁচটি কথা।"}},
"en": {
 "title": "Child With Fever and Rash: Measles, Dengue or Something Else?",
 "h1": "Child With Fever and Rash: Measles or Dengue?",
 "short": "Child With Fever and Rash: Measles or Dengue?", "card": "A side-by-side guide and when to go to hospital.",
 "desc": "A child with fever and rash in Bangladesh could have measles or dengue. See the differences, safe home care, painkillers to avoid and when to go to hospital.",
 "kw": "fever and rash child, measles or dengue, dengue rash, measles rash, child fever rash Bangladesh, dengue warning signs, জ্বর ও র‍্যাশ, হাম না ডেঙ্গু, Sayedul Abrar",
 "tag": "CHILD HEALTH", "lead": "Measles and dengue are both active in Bangladesh, and both can cause fever with a rash. You cannot tell them apart reliably at home, but a few clues and a few rules can keep your child safe while you get help.",
 "cover_title": 'Fever and rash: <span class="a">measles</span> or <span class="b">dengue</span>?', "cover_sub": "A side-by-side guide and danger signs.",
 "img_points": ["Do not guess at home", "Check breathing and fluids", "Paracetamol only until a doctor decides", "Dengue danger signs can start as fever falls", "Press a glass on the rash"],
 "quick": "Both measles and dengue are circulating in Bangladesh. Measles usually begins with <strong>cough, runny nose and red eyes</strong> before the rash. Dengue brings <strong>high fever, severe headache, pain behind the eyes and body ache</strong>, and its danger signs <strong>often appear when the fever has gone</strong>. Until a doctor has decided which it is, give <strong>paracetamol only</strong> (WHO advises avoiding ibuprofen and aspirin in dengue), push fluids, and go to hospital for fast breathing, repeated vomiting, bleeding, severe belly pain, drowsiness or a rash that does not fade under a glass.",
 "story": ("A story from Dhaka (illustrative, fictional)", [
   "Tuhin’s six-year-old daughter had a high fever for three days with a bad headache, then a rash on her chest. A relative said it was measles, another said dengue. Tuhin was about to give her a leftover painkiller from home.",
   "Instead he rang the family doctor, who asked about cough and red eyes, how long the fever had lasted, and when the rash began. The doctor told him to give only paracetamol, to keep her drinking, and to bring her in for a check. On day four the fever fell, and she became very sleepy and complained of belly pain. He remembered what the doctor had said, that this could be the moment to worry, and took her straight to the hospital."]),
 "sections": [
  ("Why this is confusing right now", "<p>Bangladesh is dealing with two outbreaks together. Measles has caused 1,393 deaths since 15 March (bdnews24, 30 November 2026), and dengue has had a very heavy year, with press reports of DGHS figures showing well over 500 deaths by late November. Check the latest numbers from the DGHS.</p><p>Both illnesses start with a fever, and both can come with a rash, which is why parents and even relatives often guess wrong. Guessing at home is risky, because the right care, and the danger signs, are different.</p>"),
  ("Measles and dengue side by side", tbl("Measles compared with dengue", ["", "Measles", "Dengue"], [
     ["How it spreads", "Through the air, very contagious. Can stay in a room for up to 2 hours.", "By the bite of an infected Aedes mosquito. It does not usually spread directly from person to person."],
     ["First days", "Fever with runny nose, cough and red watery eyes. White spots may appear inside the cheeks.", "High fever, severe headache, pain behind the eyes, muscle and joint pain, nausea and vomiting."],
     ["The rash", "Starts 3 to 5 days after the first symptoms, on the face and behind the ears, then spreads down the body over about 3 days.", "Rash is one of the listed symptoms, but how and when it appears varies. The rash alone does not settle it."],
     ["The dangerous phase", "Pneumonia, brain inflammation, severe diarrhoea with dehydration, eye damage. Watch the breathing.", "Warning signs often appear after the fever has gone: severe belly pain, persistent vomiting, rapid breathing, bleeding from gums or nose, blood in vomit or stool, restlessness, cold pale skin."],
     ["Pain relief", "Paracetamol as the label or doctor directs.", "Paracetamol. WHO says to avoid ibuprofen and aspirin because they may raise the bleeding risk."],
     ["Prevention", "MR vaccine.", "Reduce mosquito breeding by emptying containers that hold standing water, and use mosquito protection."]]) + "<p>Other infections can also cause fever with a rash, and a child can have more than one problem. A doctor, and sometimes a test, decides.</p>"),
  ("What to check first at home", "<ul><li><strong>Breathing:</strong> is it fast, noisy or hard? Does the chest pull in?</li><li><strong>Fluids:</strong> is the child drinking, passing urine as usual, and crying with tears?</li><li><strong>Alertness:</strong> is the child unusually sleepy, floppy, or hard to wake?</li><li><strong>The rash:</strong> press the side of a clear drinking glass firmly on the spots. If the spots <strong>do not fade</strong>, this is an emergency. NHS advises calling emergency services or going to A&amp;E.</li><li><strong>Timeline:</strong> write down the day the fever began, when cough or red eyes started, and when the rash appeared. Doctors will ask.</li><li><strong>Contacts:</strong> has anyone near the child had measles? Has the child been bitten by mosquitoes recently?</li></ul>"),
  ("Safe care while you wait for the doctor", "<ul><li><strong>Fluids and rest.</strong> Offer small, frequent sips. Use oral rehydration solution if there is vomiting or diarrhoea. See <a href='/blog/how-to-make-and-give-ors-correctly/'>how to make and give ORS correctly</a>.</li><li><strong>Paracetamol only</strong> for fever or pain, as the label or your doctor says, based on weight. See <a href='/blog/paracetamol-safety-and-proper-use/'>paracetamol safety and proper use</a>.</li><li><strong>Do not give ibuprofen or aspirin</strong> until a doctor has said it is not dengue.</li><li><strong>Do not give antibiotics</strong> on your own. Both illnesses are viral.</li><li>Keep the child at home and away from babies, pregnant women and other children until a doctor has said measles is not likely.</li></ul>"),
  ("When the fever falls, stay alert", "<p>With dengue, the fever may settle and the child may seem to be getting better, and this can be exactly when warning signs start. If your child becomes weak, restless, very thirsty, has severe belly pain, keeps vomiting, breathes fast, or shows any bleeding or cold pale skin, go to hospital immediately. WHO says these signs often appear after the fever has gone, and that people infected a second time are at greater risk of severe dengue.</p><p>See also <a href='/blog/dengue-danger-signs-when-to-go-to-hospital/'>dengue danger signs: when to go to hospital</a> and <a href='/blog/measles-symptoms-mr-vaccine-bangladesh/'>measles (haam): symptoms, care and the MR vaccine</a>.</p>"),
  ("What to tell the doctor", "<ul><li>The day the fever started and the highest reading you noted.</li><li>When cough, red eyes or headache began, and when the rash appeared and where.</li><li>What the child has eaten and drunk, and how often urine was passed.</li><li>Every medicine given, with times, including any painkiller.</li><li>The MR vaccination card, and whether anyone nearby has measles or dengue.</li></ul>"),
 ],
 "doctor_intro": "Take a child with fever and rash to hospital immediately if they have:",
 "doctor": ["Fast, hard or noisy breathing", "A rash that does not fade when a glass is pressed on it, or a stiff neck", "Severe belly pain, repeated vomiting, or bleeding from the gums, nose or in vomit or stool", "A seizure, extreme drowsiness, or the child is limp or hard to wake", "Refusal to drink, or much less urine than usual, or cold pale skin"],
 "takeaways": ["Do not guess at home. Measles and dengue are both around.", "Check breathing, fluids and alertness first.", "Paracetamol only until a doctor decides. Avoid ibuprofen and aspirin.", "Dengue danger signs can start as the fever falls.", "A rash that does not fade under a glass is an emergency."],
 "faq": [
  ("Can a child have measles and dengue together?", "There is no reliable figure to quote here. A child can have more than one infection, so let a doctor assess."),
  ("Is a rash always present in dengue?", "No. The rash is one possible symptom among many. Most people have mild or no symptoms."),
  ("Why avoid ibuprofen?", "WHO advises avoiding ibuprofen and aspirin in dengue because they can increase the risk of bleeding. Use paracetamol unless your doctor says otherwise."),
  ("Do antibiotics help?", "Not for these viral infections. A doctor may prescribe them for a separate bacterial complication."),
  ("Is there a vaccine?", "Yes for measles (MR vaccine). Dengue vaccines are not covered in this article, so ask your doctor."),
 ],
 "refs": ["World Health Organization (WHO). Dengue and severe dengue, fact sheet.", "World Health Organization (WHO). Measles, fact sheet.", "NHS (UK). Measles: symptoms, treatment and when to get help.", "bdnews24. Death toll from measles and its symptoms reaches 1,393 since Mar 15, 30 November 2026.", "Press reports of DGHS dengue figures (The Business Standard and The Daily Star, via NatureWorldNews, 23 November 2026). Check DGHS for current figures."],
},
"bn": {
 "title": "শিশুর জ্বর ও র‍্যাশ: হাম, ডেঙ্গু না অন্য কিছু?",
 "h1": "শিশুর জ্বর ও র‍্যাশ: হাম না ডেঙ্গু?",
 "short": "শিশুর জ্বর ও র‍্যাশ: হাম না ডেঙ্গু?", "card": "পাশাপাশি তুলনা আর কখন হাসপাতালে যাবেন।",
 "desc": "বাংলাদেশে শিশুর জ্বর ও র‍্যাশ হাম বা ডেঙ্গু হতে পারে। দুটির পার্থক্য, বাসায় নিরাপদ যত্ন, যে ব্যথানাশক এড়াবেন ও কখন হাসপাতালে যাবেন।",
 "kw": "শিশুর জ্বর ও র‍্যাশ, হাম না ডেঙ্গু, ডেঙ্গুর র‍্যাশ, হামের র‍্যাশ, ডেঙ্গুর বিপদচিহ্ন, শিশুর জ্বরে প্যারাসিটামল, সাইয়্যেদুল আবরার",
 "tag": "শিশুস্বাস্থ্য", "lead": "বাংলাদেশে এখন হাম ও ডেঙ্গু দুটোই সক্রিয়, আর দুটোতেই জ্বরের সঙ্গে র‍্যাশ হতে পারে। বাসায় নির্ভরযোগ্যভাবে আলাদা করা যায় না, তবে কয়েকটি ইঙ্গিত আর কয়েকটি নিয়ম জানা থাকলে চিকিৎসা পাওয়ার আগ পর্যন্ত শিশুকে নিরাপদ রাখা যায়।",
 "cover_title": 'জ্বর ও র‍্যাশ: <span class="a">হাম</span> না <span class="b">ডেঙ্গু</span>?', "cover_sub": "পাশাপাশি তুলনা ও বিপদচিহ্ন।",
 "img_points": ["বাসায় আন্দাজ করবেন না", "শ্বাস ও তরল দেখুন", "ডাক্তারের সিদ্ধান্ত পর্যন্ত শুধু প্যারাসিটামল", "জ্বর কমলেও ডেঙ্গুর বিপদ হতে পারে", "র‍্যাশে গ্লাস চেপে দেখুন"],
 "quick": "বাংলাদেশে হাম ও ডেঙ্গু দুটোই ছড়াচ্ছে। হামে র‍্যাশের আগে সাধারণত <strong>কাশি, সর্দি ও লাল চোখ</strong> থাকে। ডেঙ্গুতে থাকে <strong>তীব্র জ্বর, প্রচণ্ড মাথাব্যথা, চোখের পেছনে ব্যথা ও গা-হাত-পায়ে ব্যথা</strong>, আর বিপদচিহ্ন <strong>প্রায়ই জ্বর নেমে যাওয়ার পর</strong> আসে। কোনটি তা ডাক্তার ঠিক না করা পর্যন্ত <strong>শুধু প্যারাসিটামল</strong> দিন (ডেঙ্গুতে আইবুপ্রোফেন ও অ্যাসপিরিন এড়াতে WHO পরামর্শ দেয়), বেশি করে তরল খাওয়ান, আর দ্রুত শ্বাস, বারবার বমি, রক্তক্ষরণ, তীব্র পেটব্যথা, ঝিমানো বা গ্লাস চাপলেও না-মেলানো র‍্যাশ হলে হাসপাতালে যান।",
 "story": ("ঢাকার একটি গল্প (কাল্পনিক, বোঝানোর জন্য)", [
   "তুহিনের ছয় বছরের মেয়ের তিন দিন ধরে তীব্র জ্বর ও প্রচণ্ড মাথাব্যথা ছিল, তারপর বুকে র‍্যাশ দেখা দিল। এক আত্মীয় বললেন হাম, আরেকজন বললেন ডেঙ্গু। তুহিন বাসায় পড়ে থাকা একটি ব্যথার ওষুধ দিতে যাচ্ছিলেন।",
   "তার বদলে তিনি পারিবারিক ডাক্তারকে ফোন করলেন। ডাক্তার জিজ্ঞেস করলেন কাশি আর লাল চোখ আছে কি না, জ্বর কত দিনের, র‍্যাশ কবে থেকে। তিনি বললেন শুধু প্যারাসিটামল দিতে, বেশি করে তরল খাওয়াতে, আর পরীক্ষা করাতে নিয়ে আসতে। চতুর্থ দিনে জ্বর নেমে গেল, কিন্তু মেয়েটি খুব ঝিমাতে লাগল আর পেটব্যথার কথা বলল। তুহিনের মনে পড়ল ডাক্তারের কথা, এই সময়টাতেই বেশি সতর্ক হতে হয়। তিনি সঙ্গে সঙ্গে হাসপাতালে নিয়ে গেলেন।"]),
 "sections": [
  ("এখন কেন এত গোলমাল", "<p>বাংলাদেশ একসঙ্গে দুটি প্রাদুর্ভাব সামলাচ্ছে। ১৫ মার্চের পর থেকে হামে মৃত্যু ১,৩৯৩ (বিডিনিউজ২৪, ৩০ নভেম্বর ২০২৬), আর ডেঙ্গুর এ বছর খুব ভারী, ডিজিএইচএসের সংখ্যা উদ্ধৃত করে সংবাদে নভেম্বরের শেষে মৃত্যু ৫০০-র বেশি বলা হয়েছে। সর্বশেষ সংখ্যা ডিজিএইচএস থেকে দেখে নিন।</p><p>দুটি রোগই জ্বর দিয়ে শুরু হয় এবং দুটিতেই র‍্যাশ হতে পারে, তাই অভিভাবক এমনকি আত্মীয়রাও প্রায়ই ভুল আন্দাজ করেন। বাসায় আন্দাজ করা ঝুঁকিপূর্ণ, কারণ সঠিক যত্ন ও বিপদচিহ্ন দুটির আলাদা।</p>"),
  ("হাম ও ডেঙ্গু পাশাপাশি", tbl("হাম ও ডেঙ্গুর তুলনা", ["", "হাম", "ডেঙ্গু"], [
     ["কীভাবে ছড়ায়", "বাতাসের মাধ্যমে, খুব সংক্রামক। একটি ঘরে প্রায় ২ ঘণ্টা পর্যন্ত থাকতে পারে।", "সংক্রমিত এডিস মশার কামড়ে। সাধারণত সরাসরি মানুষ থেকে মানুষে ছড়ায় না।"],
     ["প্রথম কয়েক দিন", "জ্বরের সঙ্গে সর্দি, কাশি ও লাল পানি-ঝরা চোখ। গালের ভেতরে সাদা দাগ দেখা দিতে পারে।", "তীব্র জ্বর, প্রচণ্ড মাথাব্যথা, চোখের পেছনে ব্যথা, পেশি ও গিঁটে ব্যথা, বমি বমি ভাব ও বমি।"],
     ["র‍্যাশ", "প্রথম লক্ষণের ৩ থেকে ৫ দিন পর মুখ ও কানের পেছনে শুরু হয়ে প্রায় ৩ দিনে শরীরের নিচে ছড়ায়।", "র‍্যাশ লক্ষণগুলোর মধ্যে আছে, কিন্তু কীভাবে ও কখন আসে তা ভিন্ন হয়। শুধু র‍্যাশ দেখে সিদ্ধান্ত নেওয়া যায় না।"],
     ["বিপজ্জনক ধাপ", "নিউমোনিয়া, মস্তিষ্কের প্রদাহ, পানিশূন্যতাসহ তীব্র ডায়রিয়া, চোখের ক্ষতি। শ্বাসের দিকে নজর রাখুন।", "বিপদচিহ্ন প্রায়ই জ্বর নেমে যাওয়ার পর আসে: তীব্র পেটব্যথা, ক্রমাগত বমি, দ্রুত শ্বাস, মাড়ি বা নাক থেকে রক্ত, বমি বা মলে রক্ত, অস্থিরতা, ঠান্ডা ফ্যাকাশে ত্বক।"],
     ["ব্যথা ও জ্বরের ওষুধ", "লেবেল বা ডাক্তারের কথামতো প্যারাসিটামল।", "প্যারাসিটামল। রক্তক্ষরণের ঝুঁকি বাড়তে পারে বলে WHO আইবুপ্রোফেন ও অ্যাসপিরিন এড়াতে বলে।"],
     ["প্রতিরোধ", "এমআর টিকা।", "জমা পানির পাত্র খালি করে মশার প্রজনন কমান এবং মশার কামড় থেকে সুরক্ষা নিন।"]]) + "<p>অন্য সংক্রমণেও জ্বরের সঙ্গে র‍্যাশ হতে পারে, আর একটি শিশুর একাধিক সমস্যাও থাকতে পারে। সিদ্ধান্ত নেন ডাক্তার, কখনো পরীক্ষা করে।</p>"),
  ("বাসায় আগে কী দেখবেন", "<ul><li><strong>শ্বাস:</strong> দ্রুত, শব্দ-সহ বা কষ্টের? বুক ভেতরে ঢুকে যাচ্ছে কি?</li><li><strong>তরল:</strong> শিশু কি পান করছে, স্বাভাবিকভাবে প্রস্রাব হচ্ছে, কাঁদলে চোখে পানি আসছে?</li><li><strong>সজাগ ভাব:</strong> অস্বাভাবিক ঝিমানো, নেতিয়ে পড়া, বা জাগানো কঠিন?</li><li><strong>র‍্যাশ:</strong> একটি পরিষ্কার পানির গ্লাসের পাশ র‍্যাশের ওপর জোরে চেপে ধরুন। দাগ <strong>না মিলালে</strong> এটি জরুরি অবস্থা। NHS জরুরি সেবা ডাকতে বা জরুরি বিভাগে যেতে বলে।</li><li><strong>সময়রেখা:</strong> কোন দিন জ্বর শুরু, কবে কাশি বা লাল চোখ শুরু, কবে র‍্যাশ এল, লিখে রাখুন। ডাক্তার জিজ্ঞেস করবেন।</li><li><strong>সংস্পর্শ:</strong> শিশুর কাছাকাছি কারও হাম হয়েছে কি? সম্প্রতি মশার কামড় খেয়েছে কি?</li></ul>"),
  ("ডাক্তারের জন্য অপেক্ষার সময় নিরাপদ যত্ন", "<ul><li><strong>তরল ও বিশ্রাম।</strong> অল্প অল্প করে বারবার খাওয়ান। বমি বা ডায়রিয়া থাকলে খাওয়ার স্যালাইন দিন। পড়ুন <a href='/blog/how-to-make-and-give-ors-correctly-bangla/'>খাওয়ার স্যালাইন সঠিকভাবে বানানো ও খাওয়ানো</a>।</li><li>জ্বর বা ব্যথায় <strong>শুধু প্যারাসিটামল</strong>, ওজন অনুযায়ী লেবেল বা ডাক্তারের কথামতো। পড়ুন <a href='/blog/paracetamol-safety-and-proper-use-bangla/'>প্যারাসিটামলের নিরাপদ ব্যবহার</a>।</li><li>ডেঙ্গু নয় বলে ডাক্তার না বলা পর্যন্ত <strong>আইবুপ্রোফেন বা অ্যাসপিরিন দেবেন না</strong>।</li><li>নিজে থেকে <strong>অ্যান্টিবায়োটিক দেবেন না</strong>। দুটি রোগই ভাইরাসজনিত।</li><li>হাম নয় বলে ডাক্তার না বলা পর্যন্ত শিশুকে বাসায় রাখুন, শিশু, গর্ভবতী নারী ও অন্য বাচ্চাদের থেকে দূরে।</li></ul>"),
  ("জ্বর নেমে গেলেও সতর্ক থাকুন", "<p>ডেঙ্গুতে জ্বর কমে যেতে পারে এবং শিশুটিকে ভালো হচ্ছে বলে মনে হতে পারে, আর ঠিক তখনই বিপদচিহ্ন শুরু হতে পারে। শিশু দুর্বল, অস্থির বা খুব তৃষ্ণার্ত হলে, তীব্র পেটব্যথা, ক্রমাগত বমি, দ্রুত শ্বাস, কোনো রক্তক্ষরণ বা ঠান্ডা ফ্যাকাশে ত্বক দেখা দিলে সঙ্গে সঙ্গে হাসপাতালে যান। WHO বলে, এই লক্ষণ প্রায়ই জ্বর নেমে যাওয়ার পর আসে, আর দ্বিতীয়বার সংক্রমিত হলে গুরুতর ডেঙ্গুর ঝুঁকি বেশি।</p><p>আরও পড়ুন <a href='/blog/dengue-danger-signs-when-to-go-to-hospital-bangla/'>ডেঙ্গুর বিপদচিহ্ন: কখন হাসপাতালে যাবেন</a> ও <a href='/blog/measles-symptoms-mr-vaccine-bangladesh-bangla/'>হাম: লক্ষণ, যত্ন ও এমআর টিকা</a>।</p>"),
  ("ডাক্তারকে কী বলবেন", "<ul><li>জ্বর কোন দিন শুরু, আর সর্বোচ্চ কত মেপেছেন।</li><li>কাশি, লাল চোখ বা মাথাব্যথা কবে শুরু, র‍্যাশ কবে ও কোথায় শুরু।</li><li>শিশু কী খেয়েছে ও পান করেছে, কতবার প্রস্রাব করেছে।</li><li>যত ওষুধ দিয়েছেন, সময়সহ, ব্যথার ওষুধ হলে সেটিও।</li><li>এমআর টিকার কার্ড, আর আশপাশে কারও হাম বা ডেঙ্গু আছে কি না।</li></ul>"),
 ],
 "doctor_intro": "জ্বর ও র‍্যাশ নিয়ে শিশুর নিচের কিছু হলে সঙ্গে সঙ্গে হাসপাতালে নিন:",
 "doctor": ["দ্রুত, কষ্টকর বা শব্দ-সহ শ্বাস", "গ্লাস চাপলেও না-মেলানো র‍্যাশ, বা ঘাড় শক্ত", "তীব্র পেটব্যথা, বারবার বমি, বা মাড়ি, নাক, বমি বা মলে রক্ত", "খিঁচুনি, অতিরিক্ত ঝিমানো, নেতিয়ে পড়া বা জাগানো কঠিন", "পান করতে না চাওয়া, প্রস্রাব স্বাভাবিকের চেয়ে অনেক কম, বা ঠান্ডা ফ্যাকাশে ত্বক"],
 "takeaways": ["বাসায় আন্দাজ করবেন না। হাম ও ডেঙ্গু দুটোই আছে।", "আগে শ্বাস, তরল ও সজাগ ভাব দেখুন।", "ডাক্তারের সিদ্ধান্ত পর্যন্ত শুধু প্যারাসিটামল। আইবুপ্রোফেন ও অ্যাসপিরিন এড়ান।", "জ্বর নামার সময় ডেঙ্গুর বিপদচিহ্ন শুরু হতে পারে।", "গ্লাস চাপলেও না-মেলানো র‍্যাশ জরুরি অবস্থা।"],
 "faq": [
  ("একই শিশুর কি একসঙ্গে হাম ও ডেঙ্গু হতে পারে?", "কতবার হয় তার নির্ভরযোগ্য সংখ্যা আমি দিতে পারছি না। তবে একটি শিশুর একাধিক সংক্রমণ হতে পারে, তাই ডাক্তারকে দিয়ে দেখান।"),
  ("ডেঙ্গুতে কি সবসময় র‍্যাশ হয়?", "না। র‍্যাশ অনেক সম্ভাব্য লক্ষণের একটি। বেশিরভাগ মানুষের উপসর্গ হালকা বা থাকেই না।"),
  ("আইবুপ্রোফেন কেন এড়াব?", "ডেঙ্গুতে রক্তক্ষরণের ঝুঁকি বাড়াতে পারে বলে WHO আইবুপ্রোফেন ও অ্যাসপিরিন এড়াতে বলে। ডাক্তার অন্যথা না বললে প্যারাসিটামল দিন।"),
  ("অ্যান্টিবায়োটিক কি কাজ করে?", "এই ভাইরাসজনিত রোগে নয়। আলাদা ব্যাকটেরিয়াজনিত জটিলতা হলে ডাক্তার দিতে পারেন।"),
  ("টিকা আছে কি?", "হামের জন্য আছে (এমআর টিকা)। ডেঙ্গুর টিকা নিয়ে এখানে আলোচনা করছি না, ডাক্তারকে জিজ্ঞেস করুন।"),
 ],
 "refs": ["বিশ্ব স্বাস্থ্য সংস্থা (WHO)। Dengue and severe dengue, ফ্যাক্টশিট।", "বিশ্ব স্বাস্থ্য সংস্থা (WHO)। Measles, ফ্যাক্টশিট।", "NHS (যুক্তরাজ্য)। Measles: symptoms, treatment and when to get help।", "বিডিনিউজ২৪। Death toll from measles and its symptoms reaches 1,393 since Mar 15, ৩০ নভেম্বর ২০২৬।", "ডিজিএইচএসের ডেঙ্গু সংখ্যার সংবাদ প্রতিবেদন (দ্য বিজনেস স্ট্যান্ডার্ড ও দ্য ডেইলি স্টার, NatureWorldNews-এর মাধ্যমে, ২৩ নভেম্বর ২০২৬)। বর্তমান সংখ্যা ডিজিএইচএস থেকে দেখে নিন।"],
},
},
]
