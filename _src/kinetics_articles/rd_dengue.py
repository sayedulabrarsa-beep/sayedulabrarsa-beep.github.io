"""DRAFT (12 Dec 2026): dengue still rising in December. Health Tips candidate. Not scheduled.
News facts: DGHS release via TBS/BSS (11 Dec 2026) and AFP via Malay Mail (10 Dec 2026), both opened 12 Dec.
General dengue facts follow the WHO dengue fact sheet and MedlinePlus; those two pages were NOT opened in this run: check wording before release.
No medicine doses are given. Needs doctor/pharmacist review."""
SLUG = "dengue-still-rising-december-bangladesh-children"
IMGDIR = "dengue-december"
PREFIX = "dengue-december"
COVER = "dengue-december-cover"
DATE = "2026-12-13"
IMGV = "1"
REFS = [
    ("The Business Standard (BSS). One dies of dengue, 417 new patients hospitalised in 24 hrs, 11 December 2026", "https://www.tbsnews.net/bangladesh/health/one-dies-dengue-417-new-patients-hospitalised-24-hrs-1630306"),
    ("Malay Mail (AFP). Bangladesh dengue cases surge as record heat and rain fuel mosquito breeding, 10 December 2026", "https://www.malaymail.com/news/world/2026/12/10/bangladesh-dengue-cases-surge-as-record-heat-and-rain-fuel-mosquito-breeding/246552"),
    ("World Health Organization. Dengue and severe dengue: fact sheet", "https://www.who.int/news-room/fact-sheets/detail/dengue-and-severe-dengue"),
    ("MedlinePlus (US National Library of Medicine). Dengue", "https://medlineplus.gov/dengue.html"),
]
RELATED_EN = [("/health-tips/dengue-danger-signs-when-to-go-to-hospital/", "Dengue Danger Signs: When to Go to the Hospital"),
              ("/health-tips/child-fever-and-rash-measles-or-dengue-when-to-worry/", "Child Fever and Rash: Measles or Dengue? When to Worry"),
              ("/health-tips/measles-symptoms-mr-vaccine-bangladesh/", "Measles Symptoms and the MR Vaccine in Bangladesh")]
RELATED_BN = [("/health-tips/dengue-danger-signs-when-to-go-to-hospital-bangla/", "ডেঙ্গুর বিপদচিহ্ন: কখন হাসপাতালে যাবেন"),
              ("/health-tips/child-fever-and-rash-measles-or-dengue-when-to-worry-bangla/", "শিশুর জ্বর ও র‍্যাশ: হাম নাকি ডেঙ্গু? কখন দুশ্চিন্তা করবেন"),
              ("/health-tips/measles-symptoms-mr-vaccine-bangladesh-bangla/", "হামের লক্ষণ ও বাংলাদেশে এমআর টিকা")]

EN = dict(
    title="Dengue Still Rising in December: Danger Signs in Children",
    h1="Why Dengue Is Still Rising in December and When a Child Needs a Hospital",
    description="Dengue cases are still high in December 2026. See why, the warning signs in children, why fever with rash needs a doctor, and how to cut mosquito breeding.",
    keywords="dengue in winter Bangladesh, dengue December 2026, dengue symptoms children, dengue warning signs, dengue and measles, dengue prevention Bangladesh",
    eyebrow="Health Tips · Seasonal alert",
    lead="Dengue is usually a monsoon illness, yet hospitals are still receiving patients in December. Here is what the latest figures say, which signs mean a child must be seen urgently, and what helps at home.",
    cover_alt="Abstract illustration of a water drop above ripples in teal and orange, representing standing water and dengue mosquito breeding",
    cover_caption="Standing water is where the dengue mosquito breeds.",
    quick="Official figures on 11 December 2026 show dengue is still sending hundreds of people to hospital each day. Fever with severe stomach pain, repeated vomiting, bleeding, or a very sleepy or restless child needs urgent medical care. Do not wait at home.",
    about=["Dengue", "Aedes mosquito", "Measles", "Fever in children"],
    sections=[
        dict(h2="1. What the latest figures say", html="<p>According to the Directorate General of Health Services (DGHS) release reported by The Business Standard on 11 December 2026, <strong>417 people were admitted to hospital with dengue in 24 hours and one died</strong>. For the year so far the release reports <strong>189,865 hospital admissions and 546 deaths</strong>, with 2,825 patients still under treatment. For comparison, the same report gives 102,861 infections and 413 deaths for the whole of 2025.</p><p>A wire report from AFP (10 December) says November was unusually hot, with a record 35.6°C, and rainfall was more than double the monthly average. It quotes an entomologist who expects cases to stay high in December and January if the rain lingers. These are the reporters' and experts' statements, not a forecast we can verify.</p>"),
        dict(h2="2. Why dengue can continue into winter", html="<p>Dengue is spread by <em>Aedes</em> mosquitoes, which lay eggs in clean standing water such as buckets, flower-pot saucers, discarded containers and roof gutters. Warm, wet weather lets them keep breeding. When winter is late or warm, the season can run longer than people expect. The mosquito bites mainly in the daytime, so a mosquito net at night is not enough on its own.</p>"),
        dict(h2="3. Common symptoms", html="<p>Most people with dengue have a mild illness. WHO lists these common symptoms, usually starting 4 to 10 days after a bite:</p><ul><li>sudden high fever</li><li>severe headache and pain behind the eyes</li><li>muscle and joint pain</li><li>nausea, vomiting and a rash</li></ul><p>Dengue cannot be confirmed by symptoms alone. A doctor decides which tests are needed.</p>"),
        dict(h2="4. Warning signs: when to go to hospital at once", html="<p>Severe dengue can develop around the time the fever goes down, which is when families often relax. Go to a hospital immediately if a child or adult has any of these:</p><ul><li>severe or continuous stomach pain</li><li>repeated vomiting, or cannot keep fluids down</li><li>bleeding from the nose or gums, blood in vomit or stool</li><li>fast breathing, cold or clammy skin</li><li>unusual sleepiness, restlessness or irritability</li><li>very little urine, or a child who is too weak to drink</li></ul><p>This list follows WHO warning signs. Your doctor may add others.</p>"),
        dict(h2="5. Fever with a rash: dengue or measles?", html="<p>The AFP report says doctors in Dhaka are seeing two to three children a day with <strong>both</strong> measles and dengue. That figure comes from doctors quoted by one news agency, so treat it as a signal, not a national number. The practical lesson is simple: <strong>a child with fever and rash should be examined by a doctor</strong>. Parents cannot tell measles, dengue and other rash illnesses apart at home. Measles is preventable with the MR vaccine, so check your child's vaccine card.</p>"),
        dict(h2="6. What you can do at home while seeking care", html="<ul><li>Give plenty of fluids, such as oral rehydration solution (ORS), water and soups, as advised by the doctor, and let the patient rest.</li><li>Ask the doctor which fever medicine is suitable. Many guidelines advise avoiding aspirin and ibuprofen-type pain relievers in suspected dengue because of bleeding risk. Do not start any medicine on your own or give an adult's medicine to a child.</li><li>Keep the patient under a mosquito net during the day too, so they do not infect other mosquitoes and then others.</li><li>Follow the doctor's advice about blood tests and follow-up visits, even after the fever has gone.</li></ul>"),
        dict(h2="7. Stop the mosquito from breeding", html="<ul><li>Empty and scrub water containers, flower-pot saucers, coolers and trays <strong>at least once a week</strong>.</li><li>Cover water storage and remove discarded tins, tyres and plastic.</li><li>Clear roof gutters and keep drains flowing.</li><li>Use window screens, repellent and long sleeves, including in the daytime.</li></ul>"),
    ],
    takeaways=["Dengue was still sending around 400 people a day to hospital on 11 December 2026 (DGHS, as reported).", "Warm, wet weather lets Aedes mosquitoes keep breeding into winter.", "Stomach pain, repeated vomiting, bleeding or unusual sleepiness are warning signs: go to hospital at once.", "Fever with rash in a child needs a doctor; measles and dengue can occur together.", "Do not give aspirin or ibuprofen-type medicines unless a doctor says so.", "Empty standing water every week."],
    faqs=[
        ("Is dengue still a risk in December in Bangladesh?", "Yes. The DGHS release reported on 11 December 2026 recorded 417 hospital admissions and one death in 24 hours, so the risk has not ended with the monsoon."),
        ("What are the warning signs of severe dengue?", "WHO lists severe stomach pain, persistent vomiting, bleeding from the nose or gums, fast breathing, and unusual tiredness or restlessness. These need urgent hospital care."),
        ("Can a child have measles and dengue together?", "A news report from Dhaka says some children have both at once. Any child with fever and rash should be examined by a doctor."),
        ("Can I give paracetamol, aspirin or ibuprofen for dengue fever?", "Ask a doctor. Many guidelines advise avoiding aspirin and ibuprofen-type medicines in suspected dengue. Use any fever medicine only as your doctor or pharmacist directs."),
        ("When does dengue become dangerous?", "Severe dengue can appear as the fever falls, usually after a few days of illness. This is why warning signs matter even when the temperature looks better."),
        ("How can I prevent dengue at home?", "Empty or cover anything that holds standing water every week, use screens and repellent, and wear covering clothes, because the mosquito bites in the daytime."),
    ],
    series=dict(),
    related=RELATED_EN,
)

BN = dict(
    title="ডিসেম্বরেও ডেঙ্গু বাড়ছে: শিশুর বিপদচিহ্ন ও করণীয়",
    h1="শীতেও ডেঙ্গু কেন বাড়ছে, আর শিশুকে কখন হাসপাতালে নেবেন",
    description="২০২৬ সালের ডিসেম্বরেও ডেঙ্গু রোগী বেশি। কেন, শিশুর বিপদচিহ্ন কী, জ্বরের সাথে র‍্যাশ হলে কেন ডাক্তার দেখাবেন, আর মশা কীভাবে ঠেকাবেন।",
    keywords="শীতে ডেঙ্গু, ডিসেম্বরে ডেঙ্গু, ডেঙ্গুর লক্ষণ শিশু, ডেঙ্গুর বিপদচিহ্ন, হাম ও ডেঙ্গু একসাথে, ডেঙ্গু প্রতিরোধ",
    eyebrow="হেলথ টিপস · মৌসুমি সতর্কতা",
    lead="ডেঙ্গু সাধারণত বর্ষার অসুখ, তবু ডিসেম্বরেও হাসপাতালে রোগী আসছে। সর্বশেষ সংখ্যা কী বলছে, শিশুর কোন লক্ষণে জরুরি চিকিৎসা লাগে, আর ঘরে কী করবেন, জেনে নিন।",
    cover_alt="নীল-সবুজ ও কমলা রঙে জলের ফোঁটা ও ঢেউয়ের বিমূর্ত ছবি, জমে থাকা পানি ও ডেঙ্গুর মশার প্রজননের প্রতীক",
    cover_caption="জমে থাকা পানিতেই ডেঙ্গুর মশা ডিম পাড়ে।",
    quick="১১ ডিসেম্বর ২০২৬-এর সরকারি হিসাবে প্রতিদিন কয়েকশো মানুষ ডেঙ্গু নিয়ে হাসপাতালে ভর্তি হচ্ছেন। জ্বরের সাথে তীব্র পেটব্যথা, বারবার বমি, রক্তপাত, বা শিশু খুব ঝিমিয়ে থাকলে বা অস্থির হলে এখনই চিকিৎসা নিন। ঘরে অপেক্ষা করবেন না।",
    about=["ডেঙ্গু", "এডিস মশা", "হাম", "শিশুর জ্বর"],
    sections=[
        dict(h2="১. সর্বশেষ সংখ্যা কী বলছে", html="<p>স্বাস্থ্য অধিদপ্তরের (ডিজিএইচএস) বিজ্ঞপ্তি অনুযায়ী, যা ১১ ডিসেম্বর ২০২৬ দ্য বিজনেস স্ট্যান্ডার্ড প্রকাশ করেছে, <strong>২৪ ঘণ্টায় ৪১৭ জন ডেঙ্গু নিয়ে হাসপাতালে ভর্তি হয়েছেন এবং একজনের মৃত্যু হয়েছে</strong>। এ বছর এখন পর্যন্ত <strong>১,৮৯,৮৬৫ জন ভর্তি ও ৫৪৬ জনের মৃত্যু</strong> জানানো হয়েছে; ২,৮২৫ জন এখনও চিকিৎসাধীন। তুলনায় একই প্রতিবেদনে ২০২৫ সালের পুরো বছরে ১,০২,৮৬১ জন আক্রান্ত ও ৪১৩ জনের মৃত্যুর কথা আছে।</p><p>এএফপির একটি প্রতিবেদনে (১০ ডিসেম্বর) বলা হয়েছে, নভেম্বর ছিল অস্বাভাবিক গরম, সর্বোচ্চ তাপমাত্রা ৩৫.৬ ডিগ্রি সেলসিয়াস (রেকর্ড), আর বৃষ্টি মাসের গড়ের দ্বিগুণের বেশি। একজন কীটতত্ত্ববিদ বলেছেন, বৃষ্টি থাকলে ডিসেম্বর-জানুয়ারিতেও রোগী বেশি থাকতে পারে। এগুলো প্রতিবেদক ও বিশেষজ্ঞের বক্তব্য, আমরা নিজে যাচাই করা পূর্বাভাস নয়।</p>"),
        dict(h2="২. শীতেও ডেঙ্গু কেন থাকতে পারে", html="<p>ডেঙ্গু ছড়ায় <em>এডিস</em> মশার কামড়ে। এরা বালতি, ফুলের টবের নিচের পাত্র, ফেলে দেওয়া কৌটা ও ছাদের নালার মতো পরিষ্কার জমা পানিতে ডিম পাড়ে। গরম ও বৃষ্টির আবহাওয়ায় প্রজনন চলতেই থাকে। শীত দেরিতে এলে বা কম পড়লে মৌসুম দীর্ঘ হতে পারে। এই মশা মূলত দিনে কামড়ায়, তাই শুধু রাতে মশারি যথেষ্ট নয়।</p>"),
        dict(h2="৩. সাধারণ লক্ষণ", html="<p>বেশিরভাগ রোগীর অসুখ মৃদু হয়। ডব্লিউএইচও-র তালিকায় সাধারণ লক্ষণ হলো (সাধারণত কামড়ের ৪ থেকে ১০ দিন পর শুরু):</p><ul><li>হঠাৎ তীব্র জ্বর</li><li>প্রচণ্ড মাথাব্যথা ও চোখের পেছনে ব্যথা</li><li>মাংসপেশি ও গাঁটে ব্যথা</li><li>বমি বমি ভাব, বমি ও র‍্যাশ</li></ul><p>শুধু লক্ষণ দেখে ডেঙ্গু নিশ্চিত করা যায় না। কোন পরীক্ষা লাগবে, তা ডাক্তার ঠিক করবেন।</p>"),
        dict(h2="৪. বিপদচিহ্ন: কখন সঙ্গে সঙ্গে হাসপাতালে যাবেন", html="<p>জ্বর কমে আসার সময়েই গুরুতর ডেঙ্গু দেখা দিতে পারে, আর তখনই পরিবার নিশ্চিন্ত হয়ে যায়। শিশু বা বড় কারও এসব থাকলে সঙ্গে সঙ্গে হাসপাতালে যান:</p><ul><li>তীব্র বা একটানা পেটব্যথা</li><li>বারবার বমি, বা তরল পেটে থাকছে না</li><li>নাক বা মাড়ি থেকে রক্ত, বমি বা পায়খানায় রক্ত</li><li>দ্রুত শ্বাস, ঠান্ডা বা ঘামে ভেজা ত্বক</li><li>অস্বাভাবিক ঝিমুনি, অস্থিরতা বা খিটখিটে ভাব</li><li>প্রস্রাব খুব কম, বা শিশু এত দুর্বল যে খেতে পারছে না</li></ul><p>এই তালিকা ডব্লিউএইচও-র সতর্ক লক্ষণ অনুসরণ করেছে। ডাক্তার আরও কিছু যোগ করতে পারেন।</p>"),
        dict(h2="৫. জ্বরের সাথে র‍্যাশ: ডেঙ্গু নাকি হাম?", html="<p>এএফপির প্রতিবেদনে বলা হয়েছে, ঢাকার চিকিৎসকেরা প্রতিদিন দুই থেকে তিনটি শিশুকে দেখছেন যাদের <strong>একই সময়ে হাম ও ডেঙ্গু দুটোই</strong> আছে। এটি একটি সংবাদ সংস্থায় উদ্ধৃত চিকিৎসকদের কথা, তাই এটি দেশব্যাপী সংখ্যা নয়, একটি ইঙ্গিত মাত্র। ব্যবহারিক শিক্ষা সহজ: <strong>জ্বর ও র‍্যাশ থাকলে শিশুকে ডাক্তার দেখান</strong>। বাড়িতে হাম, ডেঙ্গু ও অন্য র‍্যাশের অসুখ আলাদা করা যায় না। হাম এমআর টিকায় প্রতিরোধযোগ্য, তাই শিশুর টিকার কার্ড দেখে নিন।</p>"),
        dict(h2="৬. চিকিৎসা নেওয়ার সময় ঘরে কী করবেন", html="<ul><li>ডাক্তারের পরামর্শমতো প্রচুর তরল দিন, যেমন খাবার স্যালাইন (ওআরএস), পানি ও স্যুপ, আর রোগীকে বিশ্রামে রাখুন।</li><li>কোন জ্বরের ওষুধ উপযুক্ত, ডাক্তারকে জিজ্ঞেস করুন। রক্তপাতের ঝুঁকির কারণে অনেক নির্দেশিকায় সন্দেহভাজন ডেঙ্গুতে অ্যাসপিরিন ও আইবুপ্রোফেন-জাতীয় ব্যথার ওষুধ এড়াতে বলা হয়। নিজে থেকে কোনো ওষুধ শুরু করবেন না, বড়দের ওষুধ শিশুকে দেবেন না।</li><li>দিনেও রোগীকে মশারির নিচে রাখুন, যাতে মশা তাকে কামড়ে অন্যদের ছড়াতে না পারে।</li><li>জ্বর চলে গেলেও রক্ত পরীক্ষা ও ফলো-আপ নিয়ে ডাক্তারের পরামর্শ মানুন।</li></ul>"),
        dict(h2="৭. মশার প্রজনন থামান", html="<ul><li>পানির পাত্র, ফুলের টবের নিচের প্লেট, কুলার ও ট্রে <strong>প্রতি সপ্তাহে অন্তত একবার</strong> খালি করে ঘষে ধুয়ে নিন।</li><li>পানি ঢেকে রাখুন, ফেলে দেওয়া কৌটা, টায়ার ও প্লাস্টিক সরান।</li><li>ছাদের নালা ও ড্রেন পরিষ্কার রাখুন।</li><li>জানালায় জাল, মশা তাড়ানোর ক্রিম বা স্প্রে ও পুরো হাতা জামা ব্যবহার করুন, দিনেও।</li></ul>"),
    ],
    takeaways=["১১ ডিসেম্বর ২০২৬-এ প্রতিদিন প্রায় ৪০০ জন ডেঙ্গু নিয়ে হাসপাতালে ভর্তি হচ্ছিলেন (ডিজিএইচএস, প্রতিবেদন অনুযায়ী)।", "গরম ও বৃষ্টির আবহাওয়ায় এডিস মশা শীতেও প্রজনন চালিয়ে যেতে পারে।", "পেটব্যথা, বারবার বমি, রক্তপাত বা অস্বাভাবিক ঝিমুনি বিপদচিহ্ন: সঙ্গে সঙ্গে হাসপাতালে যান।", "শিশুর জ্বরের সাথে র‍্যাশ হলে ডাক্তার দেখান; হাম ও ডেঙ্গু একসাথে হতে পারে।", "ডাক্তার না বললে অ্যাসপিরিন বা আইবুপ্রোফেন-জাতীয় ওষুধ দেবেন না।", "প্রতি সপ্তাহে জমা পানি খালি করুন।"],
    faqs=[
        ("ডিসেম্বরেও কি বাংলাদেশে ডেঙ্গুর ঝুঁকি আছে?", "হ্যাঁ। ১১ ডিসেম্বর ২০২৬-এ প্রকাশিত ডিজিএইচএস বিজ্ঞপ্তিতে ২৪ ঘণ্টায় ৪১৭ জন ভর্তি ও একজনের মৃত্যুর তথ্য আছে, তাই বর্ষা শেষ হলেও ঝুঁকি শেষ হয়নি।"),
        ("গুরুতর ডেঙ্গুর বিপদচিহ্ন কী?", "ডব্লিউএইচও-র তালিকায় আছে তীব্র পেটব্যথা, একটানা বমি, নাক বা মাড়ি থেকে রক্ত, দ্রুত শ্বাস, অস্বাভাবিক দুর্বলতা বা অস্থিরতা। এসব হলে জরুরি হাসপাতাল দরকার।"),
        ("একই শিশুর কি হাম ও ডেঙ্গু একসাথে হতে পারে?", "ঢাকার একটি সংবাদ প্রতিবেদনে বলা হয়েছে, কিছু শিশুর দুটোই একসাথে হচ্ছে। জ্বরের সাথে র‍্যাশ থাকলে ডাক্তার দেখান।"),
        ("ডেঙ্গুর জ্বরে প্যারাসিটামল, অ্যাসপিরিন বা আইবুপ্রোফেন দেওয়া যাবে?", "ডাক্তারকে জিজ্ঞেস করুন। সন্দেহভাজন ডেঙ্গুতে অনেক নির্দেশিকায় অ্যাসপিরিন ও আইবুপ্রোফেন-জাতীয় ওষুধ এড়াতে বলা হয়। জ্বরের ওষুধ ডাক্তার বা ফার্মাসিস্টের নির্দেশমতোই খান।"),
        ("ডেঙ্গু কখন বিপজ্জনক হয়?", "জ্বর কমার সময়, সাধারণত অসুখের কয়েক দিন পর, গুরুতর ডেঙ্গু দেখা দিতে পারে। তাই তাপমাত্রা ভালো দেখালেও বিপদচিহ্ন গুরুত্বপূর্ণ।"),
        ("ঘরে ডেঙ্গু কীভাবে ঠেকাবেন?", "প্রতি সপ্তাহে জমা পানির পাত্র খালি বা ঢেকে দিন, জানালায় জাল ও মশা তাড়ানোর ক্রিম ব্যবহার করুন এবং ঢাকা পোশাক পরুন, কারণ মশা দিনে কামড়ায়।"),
    ],
    series=dict(),
    related=RELATED_BN,
)
