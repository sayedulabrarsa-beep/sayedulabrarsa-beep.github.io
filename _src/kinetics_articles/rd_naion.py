"""DRAFT (12 Dec 2026): GLP-1 eye-risk (NAION) label change. Health Tips candidate. Not scheduled.
Sources opened 12 Dec: Wisevoter (4 Dec 2026, SECONDARY summary) and Pharmacy Times (11 Dec 2026, mentions NAION warning on orforglipron label).
The FDA announcement itself was NOT opened: verify figures and wording on fda.gov / DailyMed before release. No doses. Highest-risk draft: needs doctor/pharmacist review."""
SLUG = "glp1-eye-warning-naion-label-change-explained"
IMGDIR = "glp1-eye-warning"
PREFIX = "glp1-eye-warning"
COVER = "glp1-eye-warning-cover"
DATE = "2026-12-20"
IMGV = "1"
REFS = [
    ("Wisevoter. FDA adds eye-disorder risk to GLP-1 drug labels, 4 December 2026 (secondary report; verify on the FDA site)", "https://wisevoter.com/world/us/2026/12/04/fda-adds-naion-risk-glp1-drug-labels"),
    ("Pharmacy Times. FDA approves orforglipron for type 2 diabetes, 11 December 2026", "https://www.pharmacytimes.com/view/fda-approves-orforglipron-for-type-2-diabetes"),
]
RELATED_EN = [("/health-tips/weight-loss-injections-semaglutide-tirzepatide-safety/", "Weight-Loss Injections: Semaglutide and Tirzepatide Safety"),
              ("/blog/relative-risk-vs-absolute-risk/", "Relative Risk vs Absolute Risk"),
              ("/blog/side-effects-vs-adverse-drug-reactions/", "Side Effects vs Adverse Drug Reactions")]
RELATED_BN = [("/health-tips/weight-loss-injections-semaglutide-tirzepatide-safety-bangla/", "ওজন কমানোর ইনজেকশন: সেমাগ্লুটাইড ও টিরজেপাটাইডের নিরাপত্তা"),
              ("/blog/relative-risk-vs-absolute-risk-bangla/", "আপেক্ষিক ঝুঁকি বনাম পরম ঝুঁকি"),
              ("/blog/side-effects-vs-adverse-drug-reactions-bangla/", "পার্শ্বপ্রতিক্রিয়া ও প্রতিকূল ওষুধ প্রতিক্রিয়ার পার্থক্য")]

EN = dict(
    title="GLP-1 Medicines and the New Eye Warning (NAION) Explained",
    h1="GLP-1 Medicines and the New Eye-Risk Label: What It Means and What It Does Not",
    description="GLP-1 labels now mention a rare eye condition, NAION. What was reported, how to read relative and absolute risk, and what to do if you use one.",
    keywords="GLP-1 eye side effect, NAION semaglutide, Ozempic vision loss, FDA GLP-1 label change, Wegovy Mounjaro eye warning, sudden vision loss medicine",
    eyebrow="Health Tips · Reading a safety notice",
    lead="A label change on popular GLP-1 medicines has made headlines. This guide explains what was reported, how to read the numbers, and why a label warning is not the same as a reason to stop treatment.",
    cover_alt="Abstract illustration of a stylised eye with a teal and orange iris on a pale blue background, representing an eye safety warning",
    cover_caption="A label warning is information for patients and doctors, not an instruction to stop.",
    quick="Secondary reports say the FDA required GLP-1 labels to mention a rare eye condition called NAION. The reported numbers are small, and cause is not established. Do not stop your medicine on your own. If you have sudden vision loss, get urgent eye care.",
    about=["GLP-1 receptor agonists", "NAION", "Drug labels", "Pharmacovigilance"],
    sections=[
        dict(h2="1. What was reported", html="<p>A secondary news summary (Wisevoter, 4 December 2026) says that on 9 November 2026 the US Food and Drug Administration (FDA) <strong>required makers of GLP-1 medicines, including those sold as Wegovy, Mounjaro and Ozempic, to add a possible increased risk of NAION to their labelling</strong>. It says a related warning was also added to the prescribing information for Zepbound. Pharmacy Times (11 December 2026) also notes a NAION warning in the label of the newly approved oral GLP-1 orforglipron.</p><p><strong>Important:</strong> we have not yet read the FDA's own announcement. Please check the FDA site or the medicine label for the exact wording.</p>"),
        dict(h2="2. What is NAION?", html="<p>NAION stands for <strong>non-arteritic anterior ischaemic optic neuropathy</strong>. In simple terms, the optic nerve at the back of the eye gets too little blood flow. It usually causes <strong>sudden, painless loss of vision in one eye</strong>, often noticed on waking. It is rare and has several known risk factors unrelated to these medicines.</p>"),
        dict(h2="3. Reading the numbers: relative vs absolute risk", html="<p>The same summary reports an FDA analysis of 134,253 patients in 126 clinical trials. NAION occurred at <strong>6.4 per 100,000 person-years</strong> on the medicines and <strong>3.8 per 100,000 person-years</strong> in comparison groups.</p><ul><li><strong>Relative view:</strong> 6.4 divided by 3.8 is about 1.7 times, which sounds large.</li><li><strong>Absolute view:</strong> the difference is about 2.6 extra cases per 100,000 person-years. That means very few people are affected.</li></ul><p>Both views are true, which is why the absolute number matters. The summary also says the data cited do not establish that the drug directly causes the difference, and that the label change by itself does not mean a patient should stop treatment. We could not see how these figures were adjusted, so treat them as reported.</p>"),
        dict(h2="4. Why do regulators add label warnings?", html="<p>A label update means a signal was noticed and doctors and patients should know about it. It is part of medicine safety monitoring (pharmacovigilance). It is not the same as a withdrawal or a ban. Labels are updated as evidence grows, and the benefits of a medicine for diabetes or weight management are weighed against its risks for each person by the prescriber.</p>"),
        dict(h2="5. If you or a family member use a GLP-1 medicine", html="<ul><li><strong>Do not stop or change your medicine on your own.</strong> Stopping can affect blood sugar or weight control.</li><li>If you have <strong>sudden loss or blurring of vision in one eye, or sudden darkening of part of your vision</strong>, seek urgent eye care and tell the doctor which medicines you use.</li><li>Tell your doctor if you have had optic nerve or other eye problems before, or have eye disease linked to diabetes. They can decide whether anything needs to change or whether an eye check is advisable.</li><li>Keep routine diabetic eye checks.</li><li>You can report suspected side effects to your doctor, pharmacist or DGDA's reporting channel.</li></ul>"),
        dict(h2="6. How to read any safety notice", html="<ol><li>Find the original notice from the regulator, not only the headline.</li><li>Look for absolute numbers, not only \"X times higher\".</li><li>Check if it says the drug <em>caused</em> the problem or only that they were seen together.</li><li>Read what it asks patients to do. Often it is \"talk to your doctor\", not \"stop\".</li></ol>"),
    ],
    takeaways=["Secondary reports say the FDA required a possible NAION risk to be added to GLP-1 labels (9 November 2026).", "NAION is a rare optic-nerve condition causing sudden, painless vision loss in one eye.", "Reported rates were 6.4 vs 3.8 per 100,000 person-years: about 2.6 extra cases per 100,000 person-years.", "The data do not establish that the drug directly causes this.", "Do not stop the medicine on your own. Sudden vision loss needs urgent eye care.", "Always check the regulator's original notice."],
    faqs=[
        ("What did the FDA change on GLP-1 labels?", "A secondary report says that from 9 November 2026 the labels must mention a possible increased risk of NAION. Check the FDA site for the exact wording."),
        ("What is NAION?", "It is a rare eye condition in which the optic nerve gets too little blood flow, usually causing sudden painless vision loss in one eye."),
        ("How big is the reported risk?", "The report cites 6.4 per 100,000 person-years on the medicines versus 3.8 in comparison groups. The absolute difference is small, and the report says cause is not established."),
        ("Should I stop semaglutide or tirzepatide?", "Not on your own. A label change does not by itself mean a person should stop. Talk to your prescriber about your own situation."),
        ("Which symptoms need urgent care?", "Sudden loss or blurring of vision in one eye, or sudden darkening of part of your vision, need urgent eye care."),
        ("Does this apply to all GLP-1 medicines?", "The reports describe a class-wide label requirement, and one also names an oral GLP-1 label. Check the label of the specific product."),
    ],
    series=dict(),
    related=RELATED_EN,
)

BN = dict(
    title="জিএলপি-১ ওষুধ ও চোখের নতুন সতর্কতা (NAION): সহজ ব্যাখ্যা",
    h1="জিএলপি-১ ওষুধে চোখের ঝুঁকির নতুন লেবেল: এর মানে কী, আর কী নয়",
    description="এফডিএ জিএলপি-১ ওষুধের লেবেলে বিরল চোখের সমস্যা NAION যোগ করতে বলেছে। কী বলা হয়েছে, ঝুঁকির সংখ্যা কীভাবে পড়বেন, আর ওষুধ খেলে কী করবেন।",
    keywords="জিএলপি-১ ওষুধের চোখের ঝুঁকি, NAION সেমাগ্লুটাইড, ওজেম্পিক দৃষ্টি হারানো, এফডিএ জিএলপি-১ লেবেল, হঠাৎ দৃষ্টি হারানো ওষুধ",
    eyebrow="হেলথ টিপস · সতর্কবার্তা কীভাবে পড়বেন",
    lead="জনপ্রিয় জিএলপি-১ ওষুধের লেবেল বদলের খবর সংবাদ শিরোনামে এসেছে। কী বলা হয়েছে, সংখ্যাগুলো কীভাবে পড়বেন, আর লেবেলের সতর্কতা মানেই কেন ওষুধ বন্ধ করা নয়, এখানে ব্যাখ্যা।",
    cover_alt="হালকা নীল পটভূমিতে নীল-সবুজ ও কমলা মণিসহ একটি চোখের বিমূর্ত ছবি, চোখের নিরাপত্তা সতর্কতার প্রতীক",
    cover_caption="লেবেলের সতর্কতা রোগী ও ডাক্তারের জন্য তথ্য, ওষুধ বন্ধ করার নির্দেশ নয়।",
    quick="দ্বিতীয় সূত্রের প্রতিবেদন অনুযায়ী এফডিএ জিএলপি-১ ওষুধের লেবেলে NAION নামের বিরল চোখের সমস্যার ঝুঁকি যোগ করতে বলেছে। সংখ্যা ছোট, আর কারণ প্রতিষ্ঠিত নয়। নিজে থেকে ওষুধ বন্ধ করবেন না। হঠাৎ দৃষ্টি হারালে জরুরি চোখের চিকিৎসা নিন।",
    about=["জিএলপি-১ রিসেপ্টর অ্যাগোনিস্ট", "NAION", "ওষুধের লেবেল", "ফার্মাকোভিজিল্যান্স"],
    sections=[
        dict(h2="১. কী প্রতিবেদন হয়েছে", html="<p>একটি দ্বিতীয় সূত্রের সংবাদ সারসংক্ষেপে (উইজভোটার, ৪ ডিসেম্বর ২০২৬) বলা হয়েছে, ৯ নভেম্বর ২০২৬ যুক্তরাষ্ট্রের ফুড অ্যান্ড ড্রাগ অ্যাডমিনিস্ট্রেশন (এফডিএ) <strong>ওয়েগোভি, মাউনজারো ও ওজেম্পিকসহ জিএলপি-১ ওষুধ নির্মাতাদের লেবেলে NAION-এর সম্ভাব্য বাড়তি ঝুঁকি যোগ করতে বলেছে</strong>। এতে আরও বলা হয়েছে, জেপবাউন্ডের প্রেসক্রাইবিং তথ্যেও সংশ্লিষ্ট সতর্কতা যোগ হয়েছে। ফার্মেসি টাইমস (১১ ডিসেম্বর ২০২৬) নতুন অনুমোদিত মুখে খাওয়ার জিএলপি-১ ওরফরগ্লিপ্রনের লেবেলেও NAION সতর্কতার কথা লিখেছে।</p><p><strong>গুরুত্বপূর্ণ:</strong> আমরা এখনও এফডিএর নিজস্ব ঘোষণা পড়ে দেখিনি। সঠিক শব্দাবলির জন্য এফডিএর সাইট বা ওষুধের লেবেল দেখুন।</p>"),
        dict(h2="২. NAION কী?", html="<p>NAION-এর পুরো নাম <strong>নন-আর্টেরাইটিক অ্যান্টেরিয়র ইসকেমিক অপটিক নিউরোপ্যাথি</strong>। সহজ কথায়, চোখের পেছনের অপটিক স্নায়ুতে রক্ত চলাচল কমে যায়। এতে সাধারণত <strong>একটি চোখে হঠাৎ, ব্যথাহীনভাবে দৃষ্টি কমে যায়</strong>, প্রায়ই ঘুম থেকে উঠে টের পাওয়া যায়। এটি বিরল, আর এই ওষুধ ছাড়াও এর আলাদা কিছু ঝুঁকির কারণ আছে।</p>"),
        dict(h2="৩. সংখ্যা কীভাবে পড়বেন: আপেক্ষিক ও পরম ঝুঁকি", html="<p>একই সারসংক্ষেপে ১২৬টি ক্লিনিক্যাল ট্রায়ালের ১,৩৪,২৫৩ জন রোগীর ওপর এফডিএর বিশ্লেষণের কথা আছে। NAION হয়েছে ওষুধ গ্রহণকারীদের মধ্যে <strong>প্রতি ১ লাখ ব্যক্তি-বছরে ৬.৪</strong> এবং তুলনামূলক দলে <strong>৩.৮</strong>।</p><ul><li><strong>আপেক্ষিক দৃষ্টিতে:</strong> ৬.৪ কে ৩.৮ দিয়ে ভাগ করলে প্রায় ১.৭ গুণ, যা শুনতে বড় লাগে।</li><li><strong>পরম দৃষ্টিতে:</strong> পার্থক্য প্রায় ২.৬, অর্থাৎ প্রতি ১ লাখ ব্যক্তি-বছরে অতিরিক্ত প্রায় ২.৬ জন। এতে খুব কম মানুষ আক্রান্ত হন।</li></ul><p>দুটোই সত্য, তাই পরম সংখ্যাটি গুরুত্বপূর্ণ। সারসংক্ষেপে আরও বলা হয়েছে, উদ্ধৃত তথ্যে প্রমাণিত নয় যে ওষুধই সরাসরি এই পার্থক্য ঘটায়, এবং লেবেল বদলের অর্থ নিজে থেকে রোগীর চিকিৎসা বন্ধ করা নয়। সংখ্যাগুলো কীভাবে সমন্বয় করা হয়েছে আমরা দেখতে পাইনি, তাই এগুলো প্রতিবেদনের তথ্য হিসেবেই নিন।</p>"),
        dict(h2="৪. নিয়ন্ত্রক সংস্থা কেন লেবেলে সতর্কতা যোগ করে?", html="<p>লেবেল হালনাগাদ মানে একটি সংকেত নজরে এসেছে এবং ডাক্তার ও রোগীর তা জানা দরকার। এটি ওষুধ নিরাপত্তা পর্যবেক্ষণের (ফার্মাকোভিজিল্যান্স) অংশ। এটি ওষুধ প্রত্যাহার বা নিষিদ্ধ করা নয়। প্রমাণ বাড়লে লেবেল হালনাগাদ হয়, আর ডায়াবেটিস বা ওজন ব্যবস্থাপনায় ওষুধের উপকারিতা প্রতিটি রোগীর ঝুঁকির সাথে মিলিয়ে চিকিৎসক বিবেচনা করেন।</p>"),
        dict(h2="৫. আপনি বা পরিবারের কেউ জিএলপি-১ ওষুধ নিলে", html="<ul><li><strong>নিজে থেকে ওষুধ বন্ধ বা বদল করবেন না।</strong> হঠাৎ বন্ধ করলে রক্তে শর্করা বা ওজন নিয়ন্ত্রণে প্রভাব পড়তে পারে।</li><li><strong>একটি চোখে হঠাৎ দৃষ্টি কমে গেলে বা ঝাপসা হলে, অথবা দৃষ্টির কিছু অংশ হঠাৎ অন্ধকার হলে</strong> জরুরি চোখের চিকিৎসা নিন এবং কোন ওষুধ খান ডাক্তারকে জানান।</li><li>আগে অপটিক স্নায়ু বা চোখের অন্য সমস্যা থাকলে, বা ডায়াবেটিসজনিত চোখের রোগ থাকলে ডাক্তারকে বলুন। কিছু বদলাতে হবে কি না বা চোখ পরীক্ষা দরকার কি না, তিনি ঠিক করবেন।</li><li>ডায়াবেটিসের নিয়মিত চোখ পরীক্ষা চালিয়ে যান।</li><li>সন্দেহজনক পার্শ্বপ্রতিক্রিয়া ডাক্তার, ফার্মাসিস্ট বা ডিজিডিএর রিপোর্টিং ব্যবস্থায় জানাতে পারেন।</li></ul>"),
        dict(h2="৬. যেকোনো সতর্কবার্তা কীভাবে পড়বেন", html="<ol><li>শুধু শিরোনাম নয়, নিয়ন্ত্রক সংস্থার মূল বিজ্ঞপ্তি খুঁজুন।</li><li>শুধু \"কত গুণ বেশি\" নয়, পরম সংখ্যাও দেখুন।</li><li>ওষুধই সমস্যার <em>কারণ</em> বলা হয়েছে, নাকি দুটো একসাথে দেখা গেছে মাত্র, দেখুন।</li><li>রোগীকে কী করতে বলা হয়েছে পড়ুন। অনেক সময় বলা থাকে \"ডাক্তারের সাথে কথা বলুন\", \"বন্ধ করুন\" নয়।</li></ol>"),
    ],
    takeaways=["দ্বিতীয় সূত্রের প্রতিবেদন অনুযায়ী এফডিএ জিএলপি-১ লেবেলে NAION-এর সম্ভাব্য ঝুঁকি যোগ করতে বলেছে (৯ নভেম্বর ২০২৬)।", "NAION অপটিক স্নায়ুর বিরল সমস্যা, যাতে একটি চোখে হঠাৎ ব্যথাহীন দৃষ্টি কমে।", "প্রতিবেদিত হার প্রতি ১ লাখ ব্যক্তি-বছরে ৬.৪ বনাম ৩.৮: অতিরিক্ত প্রায় ২.৬।", "তথ্যে প্রমাণিত নয় যে ওষুধ সরাসরি এর কারণ।", "নিজে ওষুধ বন্ধ করবেন না। হঠাৎ দৃষ্টি হারালে জরুরি চোখের চিকিৎসা নিন।", "সবসময় নিয়ন্ত্রক সংস্থার মূল বিজ্ঞপ্তি দেখুন।"],
    faqs=[
        ("এফডিএ জিএলপি-১ লেবেলে কী বদলেছে?", "একটি দ্বিতীয় সূত্রের প্রতিবেদন অনুযায়ী ৯ নভেম্বর ২০২৬ থেকে লেবেলে NAION-এর সম্ভাব্য বাড়তি ঝুঁকির কথা থাকতে হবে। সঠিক শব্দের জন্য এফডিএর সাইট দেখুন।"),
        ("NAION কী?", "এটি চোখের বিরল সমস্যা, যাতে অপটিক স্নায়ুতে রক্ত চলাচল কমে যায় এবং সাধারণত একটি চোখে হঠাৎ ব্যথাহীন দৃষ্টি কমে।"),
        ("প্রতিবেদিত ঝুঁকি কতটা?", "প্রতিবেদনে ওষুধ গ্রহণকারীদের প্রতি ১ লাখ ব্যক্তি-বছরে ৬.৪ এবং তুলনামূলক দলে ৩.৮ বলা হয়েছে। পরম পার্থক্য ছোট, আর প্রতিবেদনে কারণ প্রতিষ্ঠিত নয় বলা হয়েছে।"),
        ("আমি কি সেমাগ্লুটাইড বা টিরজেপাটাইড বন্ধ করব?", "নিজে নয়। লেবেল বদলের অর্থ নিজে থেকে চিকিৎসা বন্ধ করা নয়। আপনার নিজের অবস্থা নিয়ে ডাক্তারের সাথে কথা বলুন।"),
        ("কোন লক্ষণে জরুরি চিকিৎসা দরকার?", "একটি চোখে হঠাৎ দৃষ্টি কমে যাওয়া বা ঝাপসা হওয়া, বা দৃষ্টির কিছু অংশ হঠাৎ অন্ধকার হওয়া হলে জরুরি চোখের চিকিৎসা নিন।"),
        ("এটি কি সব জিএলপি-১ ওষুধের জন্য?", "প্রতিবেদনে সব শ্রেণির জন্য লেবেল-সংক্রান্ত নির্দেশের কথা আছে, আর আরেকটি প্রতিবেদনে একটি মুখে খাওয়ার জিএলপি-১ লেবেলের কথা আছে। আপনার ওষুধের নির্দিষ্ট লেবেল দেখুন।"),
    ],
    series=dict(),
    related=RELATED_BN,
)
