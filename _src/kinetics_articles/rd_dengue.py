"""DRAFT (12 Dec 2026): dengue still rising in December. Health Tips candidate. Not scheduled.
News facts: DGHS release via TBS/BSS (11 Dec 2026) and AFP via Malay Mail (10 Dec 2026), both opened 12 Dec.
General dengue facts follow the WHO dengue fact sheet and MedlinePlus; both checked 13 Dec 2026 and wording corrected (medicine advice, warning signs, timing, co-infection quote, figures).
No medicine doses are given. Needs doctor/pharmacist review."""
SLUG = "dengue-still-rising-december-bangladesh-children"
IMGDIR = "dengue-december"
PREFIX = "dengue-december"
COVER = "dengue-december-cover"
DATE = "2026-12-15"
IMGV = "1"
REFS = [
    ("Dhaka Tribune. Three more die of dengue, 529 hospitalized, 14 December 2026", "https://www.dhakatribune.com/bangladesh/health/427531/three-more-die-of-dengue-529-hospitalized"),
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
    quick="Official figures on 14 December 2026 show 529 people admitted to hospital with dengue in 24 hours. Fever with severe stomach pain, repeated vomiting, bleeding, or a very sleepy or restless child needs urgent medical care. Do not wait at home.",
    about=["Dengue", "Aedes mosquito", "Measles", "Fever in children"],
    sections=[
        dict(h2="1. What the latest figures say", html="<p>According to Directorate General of Health Services (DGHS) figures reported by the Dhaka Tribune on 14 December 2026, <strong>529 people were admitted to hospital with dengue in the 24 hours to 8 AM that day, and three died</strong>. For the year so far it reports <strong>191,540 hospital admissions and 553 deaths</strong>, with 2,473 patients still under treatment. For comparison, a DGHS release reported by The Business Standard on 11 December gives 102,861 infections and 413 deaths for the whole of 2025. The 2026 total is hospital admissions and the 2025 figure is reported as infections, so the two are not directly comparable.</p><p>A wire report from AFP (10 December) says November was unusually hot, with a record 35.6°C, and rainfall was more than double the monthly average. It quotes an entomologist who expects cases to stay high in December and January if the rain lingers. These are the reporters' and experts' statements, not a forecast we can verify.</p>"),
        dict(h2="2. Why dengue can continue into winter", html="<p>Dengue is spread by <em>Aedes</em> mosquitoes, which lay eggs in clean standing water such as buckets, flower-pot saucers, discarded containers and roof gutters. Warm, wet weather lets them keep breeding. When winter is late or warm, the season can run longer than people expect. The mosquito bites mainly in the daytime, so a mosquito net at night is not enough on its own.</p>"),
        dict(h2="3. Common symptoms", html="<p>WHO says most people who get dengue have no symptoms, and most who do get ill have a mild illness. WHO lists these common symptoms, usually starting 4 to 10 days after infection:</p><ul><li>sudden high fever</li><li>severe headache and pain behind the eyes</li><li>muscle and joint pain</li><li>nausea, vomiting and a rash</li></ul><p>Dengue cannot be confirmed by symptoms alone. A doctor decides which tests are needed.</p>"),
        dict(h2="4. Warning signs: when to go to hospital at once", html="<p>Severe dengue often begins after the fever has gone away (MedlinePlus says about 24 to 48 hours after), which is when families often relax. Go to a hospital immediately if a child or adult has any of these:</p><ul><li>severe or continuous stomach pain</li><li>repeated vomiting (3 or more times in 24 hours)</li><li>bleeding from the nose or gums, blood in vomit or stool</li><li>fast breathing, pale or cold skin</li><li>unusual tiredness or sleepiness, restlessness or irritability</li><li>being very thirsty, or feeling very weak</li></ul><p>This list follows WHO and MedlinePlus. Your doctor may add others.</p>"),
        dict(h2="5. Fever with a rash: dengue or measles?", html="<p>In the AFP report, a paediatrician in Dhaka says he sees two to three children almost every day with <strong>both</strong> measles and dengue. That is one doctor quoted by one news agency, so treat it as a signal, not a national number. The practical lesson is simple: <strong>a child with fever and rash should be examined by a doctor</strong>. Parents cannot tell measles, dengue and other rash illnesses apart at home. Measles is preventable with the MR vaccine, so check your child's vaccine card.</p>"),
        dict(h2="6. What you can do at home while seeking care", html="<ul><li>Give plenty of fluids, such as oral rehydration solution (ORS), water and soups, as advised by the doctor, and let the patient rest.</li><li>WHO and MedlinePlus say paracetamol (acetaminophen) can be used for fever and pain. Avoid aspirin and ibuprofen-type medicines (NSAIDs), because they can raise the risk of bleeding. Ask a doctor or pharmacist for the right dose, especially for a child, and do not give an adult's medicine to a child.</li><li>Keep the patient under a mosquito net during the day too, so they do not infect other mosquitoes and then others.</li><li>Follow the doctor's advice about blood tests and follow-up visits, even after the fever has gone.</li></ul>"),
        dict(h2="7. Stop the mosquito from breeding", html="<ul><li>Empty and scrub water containers, flower-pot saucers, coolers and trays <strong>at least once a week</strong>.</li><li>Cover water storage and remove discarded tins, tyres and plastic.</li><li>Clear roof gutters and keep drains flowing.</li><li>Use window screens, repellent and long sleeves, including in the daytime.</li></ul>"),
    ],
    takeaways=["529 people were admitted to hospital with dengue in the 24 hours to 8 AM on 14 December 2026 (DGHS, as reported).", "Warm, wet weather lets Aedes mosquitoes keep breeding into winter.", "Stomach pain, repeated vomiting, bleeding or unusual sleepiness are warning signs: go to hospital at once.", "Fever with rash in a child needs a doctor; measles and dengue can occur together.", "WHO advises paracetamol for fever and pain, and avoiding aspirin and ibuprofen-type medicines.", "Empty standing water every week."],
    faqs=[
        ("Is dengue still a risk in December in Bangladesh?", "Yes. DGHS figures reported on 14 December 2026 recorded 529 hospital admissions and three deaths in 24 hours, so the risk has not ended with the monsoon."),
        ("What are the warning signs of severe dengue?", "WHO and MedlinePlus list severe stomach pain, persistent vomiting, bleeding from the nose or gums, blood in vomit or stool, fast breathing, and unusual tiredness or restlessness. These need urgent hospital care."),
        ("Can a child have measles and dengue together?", "A Dhaka paediatrician quoted by AFP says he sees some children with both at once. Any child with fever and rash should be examined by a doctor."),
        ("Can I give paracetamol, aspirin or ibuprofen for dengue fever?", "WHO and MedlinePlus say paracetamol can be used for fever and pain, and aspirin and ibuprofen should be avoided because they can raise the risk of bleeding. Ask a doctor or pharmacist for the right dose, especially for a child."),
        ("When does dengue become dangerous?", "Severe dengue often begins after the fever has gone away, about 24 to 48 hours later according to MedlinePlus. This is why warning signs matter even when the temperature looks better."),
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
    quick="১৪ ডিসেম্বর ২০২৬-এর সরকারি হিসাবে ২৪ ঘণ্টায় ৫২৯ জন ডেঙ্গু নিয়ে হাসপাতালে ভর্তি হয়েছেন। জ্বরের সাথে তীব্র পেটব্যথা, বারবার বমি, রক্তপাত, বা শিশু খুব ঝিমিয়ে থাকলে বা অস্থির হলে এখনই চিকিৎসা নিন। ঘরে অপেক্ষা করবেন না।",
    about=["ডেঙ্গু", "এডিস মশা", "হাম", "শিশুর জ্বর"],
    sections=[
        dict(h2="১. সর্বশেষ সংখ্যা কী বলছে", html="<p>স্বাস্থ্য অধিদপ্তরের (ডিজিএইচএস) হিসাব অনুযায়ী, যা ১৪ ডিসেম্বর ২০২৬ ঢাকা ট্রিবিউন প্রকাশ করেছে, <strong>সেদিন সকাল ৮টা পর্যন্ত ২৪ ঘণ্টায় ৫২৯ জন ডেঙ্গু নিয়ে হাসপাতালে ভর্তি হয়েছেন এবং তিনজনের মৃত্যু হয়েছে</strong>। এ বছর এখন পর্যন্ত <strong>১,৯১,৫৪০ জন ভর্তি ও ৫৫৩ জনের মৃত্যু</strong> জানানো হয়েছে; ২,৪৭৩ জন এখনও চিকিৎসাধীন। তুলনায় ১১ ডিসেম্বর দ্য বিজনেস স্ট্যান্ডার্ডে প্রকাশিত ডিজিএইচএস বিজ্ঞপ্তিতে ২০২৫ সালের পুরো বছরে ১,০২,৮৬১ জন আক্রান্ত ও ৪১৩ জনের মৃত্যুর কথা আছে। ২০২৬-এর সংখ্যাটি হাসপাতালে ভর্তির, আর ২০২৫-এর সংখ্যাটি আক্রান্তের হিসাবে জানানো হয়েছে, তাই দুটি সরাসরি তুলনীয় নয়।</p><p>এএফপির একটি প্রতিবেদনে (১০ ডিসেম্বর) বলা হয়েছে, নভেম্বর ছিল অস্বাভাবিক গরম, সর্বোচ্চ তাপমাত্রা ৩৫.৬ ডিগ্রি সেলসিয়াস (রেকর্ড), আর বৃষ্টি মাসের গড়ের দ্বিগুণের বেশি। একজন কীটতত্ত্ববিদ বলেছেন, বৃষ্টি থাকলে ডিসেম্বর-জানুয়ারিতেও রোগী বেশি থাকতে পারে। এগুলো প্রতিবেদক ও বিশেষজ্ঞের বক্তব্য, আমরা নিজে যাচাই করা পূর্বাভাস নয়।</p>"),
        dict(h2="২. শীতেও ডেঙ্গু কেন থাকতে পারে", html="<p>ডেঙ্গু ছড়ায় <em>এডিস</em> মশার কামড়ে। এরা বালতি, ফুলের টবের নিচের পাত্র, ফেলে দেওয়া কৌটা ও ছাদের নালার মতো পরিষ্কার জমা পানিতে ডিম পাড়ে। গরম ও বৃষ্টির আবহাওয়ায় প্রজনন চলতেই থাকে। শীত দেরিতে এলে বা কম পড়লে মৌসুম দীর্ঘ হতে পারে। এই মশা মূলত দিনে কামড়ায়, তাই শুধু রাতে মশারি যথেষ্ট নয়।</p>"),
        dict(h2="৩. সাধারণ লক্ষণ", html="<p>ডব্লিউএইচও বলছে, ডেঙ্গু হলে বেশিরভাগ মানুষের কোনো লক্ষণ থাকে না, আর যাদের অসুখ হয় তাদের বেশিরভাগেরই মৃদু হয়। ডব্লিউএইচও-র তালিকায় সাধারণ লক্ষণ হলো (সাধারণত সংক্রমণের ৪ থেকে ১০ দিন পর শুরু):</p><ul><li>হঠাৎ তীব্র জ্বর</li><li>প্রচণ্ড মাথাব্যথা ও চোখের পেছনে ব্যথা</li><li>মাংসপেশি ও গাঁটে ব্যথা</li><li>বমি বমি ভাব, বমি ও র‍্যাশ</li></ul><p>শুধু লক্ষণ দেখে ডেঙ্গু নিশ্চিত করা যায় না। কোন পরীক্ষা লাগবে, তা ডাক্তার ঠিক করবেন।</p>"),
        dict(h2="৪. বিপদচিহ্ন: কখন সঙ্গে সঙ্গে হাসপাতালে যাবেন", html="<p>গুরুতর ডেঙ্গু প্রায়ই জ্বর চলে যাওয়ার পরে শুরু হয় (মেডলাইনপ্লাস অনুযায়ী প্রায় ২৪ থেকে ৪৮ ঘণ্টা পর), আর তখনই পরিবার নিশ্চিন্ত হয়ে যায়। শিশু বা বড় কারও এসব থাকলে সঙ্গে সঙ্গে হাসপাতালে যান:</p><ul><li>তীব্র বা একটানা পেটব্যথা</li><li>বারবার বমি (২৪ ঘণ্টায় ৩ বা তার বেশি বার)</li><li>নাক বা মাড়ি থেকে রক্ত, বমি বা পায়খানায় রক্ত</li><li>দ্রুত শ্বাস, ফ্যাকাশে বা ঠান্ডা ত্বক</li><li>অস্বাভাবিক ক্লান্তি বা ঝিমুনি, অস্থিরতা বা খিটখিটে ভাব</li><li>খুব বেশি পিপাসা, বা খুব দুর্বল লাগা</li></ul><p>এই তালিকা ডব্লিউএইচও ও মেডলাইনপ্লাস অনুসরণ করেছে। ডাক্তার আরও কিছু যোগ করতে পারেন।</p>"),
        dict(h2="৫. জ্বরের সাথে র‍্যাশ: ডেঙ্গু নাকি হাম?", html="<p>এএফপির প্রতিবেদনে ঢাকার একজন শিশু বিশেষজ্ঞ বলেছেন, তিনি প্রায় প্রতিদিন দুই থেকে তিনটি শিশু দেখছেন যাদের <strong>একই সময়ে হাম ও ডেঙ্গু দুটোই</strong> আছে। এটি একটি সংবাদ সংস্থায় উদ্ধৃত একজন চিকিৎসকের কথা, তাই এটি দেশব্যাপী সংখ্যা নয়, একটি ইঙ্গিত মাত্র। ব্যবহারিক শিক্ষা সহজ: <strong>জ্বর ও র‍্যাশ থাকলে শিশুকে ডাক্তার দেখান</strong>। বাড়িতে হাম, ডেঙ্গু ও অন্য র‍্যাশের অসুখ আলাদা করা যায় না। হাম এমআর টিকায় প্রতিরোধযোগ্য, তাই শিশুর টিকার কার্ড দেখে নিন।</p>"),
        dict(h2="৬. চিকিৎসা নেওয়ার সময় ঘরে কী করবেন", html="<ul><li>ডাক্তারের পরামর্শমতো প্রচুর তরল দিন, যেমন খাবার স্যালাইন (ওআরএস), পানি ও স্যুপ, আর রোগীকে বিশ্রামে রাখুন।</li><li>ডব্লিউএইচও ও মেডলাইনপ্লাস বলছে, জ্বর ও ব্যথায় প্যারাসিটামল ব্যবহার করা যায়। অ্যাসপিরিন ও আইবুপ্রোফেন-জাতীয় ওষুধ (এনএসএআইডি) এড়িয়ে চলুন, কারণ এগুলো রক্তপাতের ঝুঁকি বাড়াতে পারে। সঠিক ডোজ ডাক্তার বা ফার্মাসিস্টের কাছ থেকে জেনে নিন, বিশেষ করে শিশুর জন্য, আর বড়দের ওষুধ শিশুকে দেবেন না।</li><li>দিনেও রোগীকে মশারির নিচে রাখুন, যাতে মশা তাকে কামড়ে অন্যদের ছড়াতে না পারে।</li><li>জ্বর চলে গেলেও রক্ত পরীক্ষা ও ফলো-আপ নিয়ে ডাক্তারের পরামর্শ মানুন।</li></ul>"),
        dict(h2="৭. মশার প্রজনন থামান", html="<ul><li>পানির পাত্র, ফুলের টবের নিচের প্লেট, কুলার ও ট্রে <strong>প্রতি সপ্তাহে অন্তত একবার</strong> খালি করে ঘষে ধুয়ে নিন।</li><li>পানি ঢেকে রাখুন, ফেলে দেওয়া কৌটা, টায়ার ও প্লাস্টিক সরান।</li><li>ছাদের নালা ও ড্রেন পরিষ্কার রাখুন।</li><li>জানালায় জাল, মশা তাড়ানোর ক্রিম বা স্প্রে ও পুরো হাতা জামা ব্যবহার করুন, দিনেও।</li></ul>"),
    ],
    takeaways=["১৪ ডিসেম্বর ২০২৬ সকাল ৮টা পর্যন্ত ২৪ ঘণ্টায় ৫২৯ জন ডেঙ্গু নিয়ে হাসপাতালে ভর্তি হয়েছেন (ডিজিএইচএস, প্রতিবেদন অনুযায়ী)।", "গরম ও বৃষ্টির আবহাওয়ায় এডিস মশা শীতেও প্রজনন চালিয়ে যেতে পারে।", "পেটব্যথা, বারবার বমি, রক্তপাত বা অস্বাভাবিক ঝিমুনি বিপদচিহ্ন: সঙ্গে সঙ্গে হাসপাতালে যান।", "শিশুর জ্বরের সাথে র‍্যাশ হলে ডাক্তার দেখান; হাম ও ডেঙ্গু একসাথে হতে পারে।", "জ্বর ও ব্যথায় ডব্লিউএইচও প্যারাসিটামলের কথা বলে, আর অ্যাসপিরিন ও আইবুপ্রোফেন-জাতীয় ওষুধ এড়াতে বলে।", "প্রতি সপ্তাহে জমা পানি খালি করুন।"],
    faqs=[
        ("ডিসেম্বরেও কি বাংলাদেশে ডেঙ্গুর ঝুঁকি আছে?", "হ্যাঁ। ১৪ ডিসেম্বর ২০২৬-এ প্রকাশিত ডিজিএইচএস হিসাবে ২৪ ঘণ্টায় ৫২৯ জন ভর্তি ও তিনজনের মৃত্যুর তথ্য আছে, তাই বর্ষা শেষ হলেও ঝুঁকি শেষ হয়নি।"),
        ("গুরুতর ডেঙ্গুর বিপদচিহ্ন কী?", "ডব্লিউএইচও ও মেডলাইনপ্লাসের তালিকায় আছে তীব্র পেটব্যথা, একটানা বমি, নাক বা মাড়ি থেকে রক্ত, বমি বা পায়খানায় রক্ত, দ্রুত শ্বাস, অস্বাভাবিক দুর্বলতা বা অস্থিরতা। এসব হলে জরুরি হাসপাতাল দরকার।"),
        ("একই শিশুর কি হাম ও ডেঙ্গু একসাথে হতে পারে?", "এএফপিতে উদ্ধৃত ঢাকার একজন শিশু বিশেষজ্ঞ বলেছেন, কিছু শিশুর দুটোই একসাথে হচ্ছে। জ্বরের সাথে র‍্যাশ থাকলে ডাক্তার দেখান।"),
        ("ডেঙ্গুর জ্বরে প্যারাসিটামল, অ্যাসপিরিন বা আইবুপ্রোফেন দেওয়া যাবে?", "ডব্লিউএইচও ও মেডলাইনপ্লাস বলছে, জ্বর ও ব্যথায় প্যারাসিটামল ব্যবহার করা যায়, আর অ্যাসপিরিন ও আইবুপ্রোফেন এড়াতে হবে কারণ এগুলো রক্তপাতের ঝুঁকি বাড়াতে পারে। সঠিক ডোজ ডাক্তার বা ফার্মাসিস্টের কাছ থেকে জেনে নিন, বিশেষ করে শিশুর জন্য।"),
        ("ডেঙ্গু কখন বিপজ্জনক হয়?", "গুরুতর ডেঙ্গু প্রায়ই জ্বর চলে যাওয়ার পরে শুরু হয়, মেডলাইনপ্লাস অনুযায়ী প্রায় ২৪ থেকে ৪৮ ঘণ্টা পর। তাই তাপমাত্রা ভালো দেখালেও বিপদচিহ্ন গুরুত্বপূর্ণ।"),
        ("ঘরে ডেঙ্গু কীভাবে ঠেকাবেন?", "প্রতি সপ্তাহে জমা পানির পাত্র খালি বা ঢেকে দিন, জানালায় জাল ও মশা তাড়ানোর ক্রিম ব্যবহার করুন এবং ঢাকা পোশাক পরুন, কারণ মশা দিনে কামড়ায়।"),
    ],
    series=dict(),
    related=RELATED_BN,
)
