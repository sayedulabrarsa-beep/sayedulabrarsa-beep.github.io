"""Omeprazole explainer (EN + BN). Facts: StatPearls omeprazole (updated 7 Feb 2023). Label doses shown as printed and flagged for review."""
SLUG = "omeprazole-uses-side-effects-how-to-take"
IMGDIR = "omeprazole"
PREFIX = "omeprazole"
COVER = "omeprazole-acid-medicine-cover"
DATE = "2026-12-19"
IMGV = "1"
REFS = [
    ("StatPearls (NCBI Bookshelf). Omeprazole", "https://www.ncbi.nlm.nih.gov/sites/books/NBK539786/"),
    ("DailyMed (US NLM/FDA). Omeprazole delayed-release capsules: medication guide", "https://dailymed.nlm.nih.gov/dailymed/medguide.cfm?setid=f26025f6-d093-4aad-8c3b-be0bde1d8032"),
]
RELATED_EN = [("/blog/when-to-take-ppi-before-meals/", "When to Take a PPI: Before Meals, Common Mistakes"),
              ("/blog/heartburn-vs-acid-reflux-vs-gerd/", "Heartburn vs Acid Reflux vs GERD"),
              ("/blog/generic-name-vs-brand-name/", "Generic Name vs Brand Name: The Simple Guide to Reading Any Medicine Label")]
RELATED_BN = [("/blog/when-to-take-ppi-before-meals-bangla/", "পিপিআই কখন খাবেন: খাবারের আগে না পরে"),
              ("/blog/heartburn-vs-acid-reflux-vs-gerd-bangla/", "হার্টবার্ন, অ্যাসিড রিফ্লাক্স ও জার্ডের পার্থক্য"),
              ("/blog/generic-name-vs-brand-name-bangla/", "জেনেরিক নাম ও ব্র্যান্ড নামের পার্থক্য")]

EN = dict(
    title="Omeprazole: Uses, How to Take It and Long-Term Risks",
    h1="Omeprazole: What It Is Used For, When to Take It and What to Know About Long-Term Use",
    description="Omeprazole is a proton pump inhibitor for ulcers, reflux and heartburn. Learn when to take it, side effects, long-term risks and drug interactions.",
    keywords="omeprazole uses, omeprazole side effects, when to take omeprazole, omeprazole before meals, omeprazole long term, omeprazole clopidogrel, proton pump inhibitor",
    eyebrow="Generic medicine guide · Proton pump inhibitor",
    lead="Omeprazole is one of the most prescribed acid medicines. This guide covers what it treats, the right timing, side effects, the cautions of long-term use and key interactions.",
    cover_alt="Omeprazole guide: a capsule beside a stomach outline with a clock showing before-meal timing",
    cover_caption="Omeprazole reduces stomach acid and works best taken before a meal.",
    quick="Omeprazole is a proton pump inhibitor (PPI) that switches off the stomach's acid pumps. Take it 30 to 60 minutes before a meal, use the lowest dose for the shortest time, and review long-term use with a doctor.",
    about=["Omeprazole", "Proton pump inhibitor", "GERD", "Peptic ulcer"],
    sections=[
        dict(h2="1. What is omeprazole?", html="<p>Omeprazole is a <strong>generic name</strong> for a <strong>proton pump inhibitor (PPI)</strong>, sold under many brands as capsules, tablets and suspension. See <a href=\"/blog/generic-name-vs-brand-name/\">generic name vs brand name</a> for how names work.</p>"),
        dict(h2="2. What is omeprazole used for?", html="<p>StatPearls lists these approved uses:</p><ul><li>peptic (duodenal and gastric) ulcers, most healing within 4 weeks</li><li>GERD, and healing of erosive esophagitis</li><li><em>H. pylori</em> infection, in combination with antibiotics</li><li>conditions with too much acid, such as Zollinger-Ellison syndrome</li><li>occasional heartburn (over-the-counter use)</li></ul><p>Not sure how heartburn, reflux and GERD differ? See <a href=\"/blog/heartburn-vs-acid-reflux-vs-gerd/\">Heartburn vs Acid Reflux vs GERD</a>.</p>"),
        dict(h2="3. How does omeprazole work?", html="<p>Acid is made by tiny \"pumps\" (H+/K+ ATPase) in the stomach lining. Omeprazole <strong>binds to these pumps and switches them off</strong>. It starts to act within about an hour, peaks at about 2 hours, and the effect lasts around 72 hours because the pump is blocked, so it builds up over the first days of daily use.</p>"),
        dict(h2="4. How to take omeprazole", html="<ul><li>Take it <strong>30 to 60 minutes before a meal</strong>. If twice a day, take it before breakfast and before dinner.</li><li>Swallow capsules and tablets whole. A capsule may be opened onto a spoonful of applesauce.</li><li>Use the <strong>lowest effective dose for the shortest time</strong>.</li></ul><div class=\"note\"><strong>Label doses (for review):</strong> StatPearls prints 20 mg daily for up to 4 weeks for GERD without erosions (up to 8 weeks with erosions). Other conditions use other doses and combinations. Your prescriber decides the dose; follow the pack label.</div><p>Timing matters; read <a href=\"/blog/when-to-take-ppi-before-meals/\">when to take a PPI</a>.</p>"),
        dict(h2="5. Side effects", html="<p>Reported in trials: headache (about 7%), abdominal pain, nausea, diarrhoea, vomiting and flatulence. Rarely: allergic reactions, rash, lupus-type reactions and acute kidney inflammation (tubulointerstitial nephritis).</p>"),
        dict(h2="6. Long-term use: what to watch", html="<ul><li><strong>Low vitamin B12</strong> and <strong>low magnesium</strong> with prolonged use; your doctor may monitor.</li><li><strong><em>C. difficile</em> diarrhoea</strong> is linked with PPI use.</li><li><strong>Fractures:</strong> a possible link with long-term or high-dose use, though newer studies suggest it may not be causal.</li><li>Older adults: review the need after about 8 weeks.</li></ul><p>These are reasons to review, not to stop on your own. Ask your doctor before stopping a long-term PPI.</p>"),
        dict(h2="7. Interactions and special groups", html="<ul><li><strong>Clopidogrel:</strong> omeprazole may reduce its antiplatelet effect; tell your doctor if you take both.</li><li><strong>Warfarin:</strong> INR and bleeding risk may rise; monitoring is advised.</li><li><strong>Rilpivirine</strong>-containing medicines must not be combined.</li><li>St John's wort and rifampin can lower omeprazole levels.</li><li>Pregnancy: omeprazole crosses the placenta; discuss with your doctor.</li></ul>",
             figs=[("omeprazole-key-takeaways", "Key takeaways about omeprazole: take 30 to 60 minutes before meals, lowest dose shortest time, review long-term use, check interactions", "Omeprazole in five points.")]),
    ],
    takeaways=["Omeprazole is a PPI that blocks the stomach's acid pumps.", "Take it 30 to 60 minutes before a meal.", "Use the lowest dose for the shortest time.", "Long-term use needs review: B12, magnesium, C. difficile.", "Check interactions, especially clopidogrel and warfarin."],
    faqs=[
        ("What is omeprazole used for?", "Omeprazole treats peptic ulcers, GERD and erosive esophagitis, helps clear H. pylori with antibiotics, treats high-acid conditions and relieves occasional heartburn."),
        ("When should I take omeprazole?", "Take it 30 to 60 minutes before a meal. If you take it twice a day, take it before breakfast and before dinner."),
        ("How long can I take omeprazole?", "Use the lowest effective dose for the shortest time. For symptomatic GERD, StatPearls cites up to 4 weeks, or up to 8 weeks with erosions. Longer use should be reviewed by a doctor."),
        ("Does omeprazole have long-term risks?", "Prolonged use is linked with low vitamin B12, low magnesium, C. difficile diarrhoea and, possibly, fractures. These are reasons for review, not for stopping on your own."),
        ("Can I take omeprazole with clopidogrel?", "Omeprazole may reduce clopidogrel's antiplatelet activity. Ask your doctor or pharmacist before combining them."),
        ("Can I take omeprazole in pregnancy?", "Omeprazole crosses the placenta. Discuss use with your doctor during pregnancy."),
    ],
    series=dict(), related=RELATED_EN,
)

BN = dict(
    title="ওমেপ্রাজল কিসের ওষুধ? খাওয়ার নিয়ম, পার্শ্বপ্রতিক্রিয়া ও দীর্ঘমেয়াদি ঝুঁকি",
    h1="ওমেপ্রাজল (Omeprazole) কিসের ওষুধ? কখন খাবেন ও দীর্ঘমেয়াদে কী জানবেন",
    description="ওমেপ্রাজল পেটের অ্যাসিড কমানোর পিপিআই ওষুধ। আলসার, গ্যাস্ট্রিক ও রিফ্লাক্সে কখন খাবেন, পার্শ্বপ্রতিক্রিয়া, দীর্ঘমেয়াদি ঝুঁকি ও ওষুধের মিথস্ক্রিয়া জানুন।",
    keywords="ওমেপ্রাজল কিসের ওষুধ, ওমেপ্রাজল এর কাজ কি, ওমেপ্রাজল খাওয়ার নিয়ম, ওমেপ্রাজল পার্শ্বপ্রতিক্রিয়া, omeprazole bangla, গ্যাস্ট্রিকের ওষুধ",
    eyebrow="জেনেরিক ওষুধ গাইড · প্রোটন পাম্প ইনহিবিটর",
    lead="ওমেপ্রাজল সবচেয়ে বেশি দেওয়া অ্যাসিডের ওষুধগুলোর একটি। কী কাজে লাগে, কখন খাবেন, পার্শ্বপ্রতিক্রিয়া, দীর্ঘমেয়াদি ব্যবহারের সতর্কতা ও গুরুত্বপূর্ণ মিথস্ক্রিয়া এখানে সহজ ভাষায় জানুন।",
    cover_alt="ওমেপ্রাজল গাইড: পাকস্থলীর রেখাচিত্র ও খাবারের আগে সময় বোঝানো ঘড়ির পাশে একটি ক্যাপসুল",
    cover_caption="ওমেপ্রাজল পেটের অ্যাসিড কমায় এবং খাবারের আগে খেলে সবচেয়ে ভালো কাজ করে।",
    quick="ওমেপ্রাজল প্রোটন পাম্প ইনহিবিটর (PPI), যা পাকস্থলীর অ্যাসিড তৈরির পাম্প বন্ধ করে। খাবারের ৩০ থেকে ৬০ মিনিট আগে খান, সবচেয়ে কম ডোজ সবচেয়ে কম সময়ের জন্য নিন, আর দীর্ঘদিন খেলে ডাক্তারের সঙ্গে পর্যালোচনা করুন।",
    about=["ওমেপ্রাজল", "প্রোটন পাম্প ইনহিবিটর", "জার্ড", "পেপটিক আলসার"],
    sections=[
        dict(h2="১. ওমেপ্রাজল কী?", html="<p>ওমেপ্রাজল একটি <strong>জেনেরিক নাম</strong>, যা <strong>প্রোটন পাম্প ইনহিবিটর (PPI)</strong> দলের ওষুধ। বিভিন্ন ব্র্যান্ডে ক্যাপসুল, ট্যাবলেট ও সাসপেনশন পাওয়া যায়। নামের পার্থক্য বুঝতে পড়ুন <a href=\"/blog/generic-name-vs-brand-name-bangla/\">জেনেরিক নাম ও ব্র্যান্ড নামের পার্থক্য</a>।</p>"),
        dict(h2="২. ওমেপ্রাজল কী কাজে ব্যবহার হয়?", html="<p>স্ট্যাটপার্লস অনুযায়ী অনুমোদিত ব্যবহার:</p><ul><li>পেপটিক (ডুওডেনাল ও গ্যাস্ট্রিক) আলসার, বেশিরভাগ ক্ষেত্রে ৪ সপ্তাহে সেরে যায়</li><li>জার্ড (GERD) ও ইরোসিভ ইসোফ্যাজাইটিস সারানো</li><li><em>এইচ. পাইলোরি</em> সংক্রমণে অ্যান্টিবায়োটিকের সঙ্গে</li><li>অতিরিক্ত অ্যাসিড তৈরির রোগ, যেমন জোলিঙ্গার-এলিসন সিনড্রোম</li><li>মাঝে মাঝে বুক জ্বালা (ওটিসি ব্যবহার)</li></ul><p>বুক জ্বালা, রিফ্লাক্স ও জার্ডের পার্থক্য বুঝতে দেখুন <a href=\"/blog/heartburn-vs-acid-reflux-vs-gerd-bangla/\">হার্টবার্ন, অ্যাসিড রিফ্লাক্স ও জার্ড</a>।</p>"),
        dict(h2="৩. ওমেপ্রাজল কীভাবে কাজ করে?", html="<p>পাকস্থলীর আস্তরণের ক্ষুদ্র \"পাম্প\" (H+/K+ ATPase) অ্যাসিড তৈরি করে। ওমেপ্রাজল <strong>এই পাম্পে আটকে গিয়ে তা বন্ধ করে দেয়</strong>। প্রায় এক ঘণ্টার মধ্যে কাজ শুরু হয়, প্রায় ২ ঘণ্টায় সর্বোচ্চ হয় এবং পাম্প আটকে থাকায় প্রভাব প্রায় ৭২ ঘণ্টা থাকে; তাই নিয়মিত খেলে প্রথম কয়েক দিনে প্রভাব জমে ওঠে।</p>"),
        dict(h2="৪. ওমেপ্রাজল খাওয়ার নিয়ম", html="<ul><li>খাবারের <strong>৩০ থেকে ৬০ মিনিট আগে</strong> খান। দিনে দুবার হলে সকালের নাশতার আগে ও রাতের খাবারের আগে।</li><li>ক্যাপসুল ও ট্যাবলেট গোটা গিলুন। প্রয়োজনে ক্যাপসুল খুলে এক চামচ আপেল-সসে মিশিয়ে খাওয়া যায়।</li><li><strong>সবচেয়ে কম কার্যকর ডোজ, সবচেয়ে কম সময়ের জন্য</strong> ব্যবহার করুন।</li></ul><div class=\"note\"><strong>লেবেলের ডোজ (পর্যালোচনার জন্য):</strong> ইরোসন ছাড়া জার্ডে স্ট্যাটপার্লসে দিনে ২০ মিগ্রা, সর্বোচ্চ ৪ সপ্তাহ (ইরোসন থাকলে ৮ সপ্তাহ পর্যন্ত) লেখা আছে। অন্য রোগে ভিন্ন ডোজ ও সংমিশ্রণ হয়। ডোজ ডাক্তার ঠিক করেন; প্যাকের লেবেল মানুন।</div><p>সময়ের গুরুত্ব বুঝতে পড়ুন <a href=\"/blog/when-to-take-ppi-before-meals-bangla/\">পিপিআই কখন খাবেন</a>।</p>"),
        dict(h2="৫. পার্শ্বপ্রতিক্রিয়া", html="<p>পরীক্ষায় জানা গেছে: মাথাব্যথা (প্রায় ৭%), পেটব্যথা, বমি বমি ভাব, ডায়রিয়া, বমি ও পেটে গ্যাস। বিরল ক্ষেত্রে: অ্যালার্জি, ফুসকুড়ি, লুপাসের মতো প্রতিক্রিয়া ও কিডনিতে তীব্র প্রদাহ (টিউবুলোইন্টারস্টিশিয়াল নেফ্রাইটিস)।</p>"),
        dict(h2="৬. দীর্ঘমেয়াদি ব্যবহারে কী খেয়াল রাখবেন", html="<ul><li>দীর্ঘদিন খেলে <strong>ভিটামিন বি১২</strong> ও <strong>ম্যাগনেসিয়াম</strong> কমতে পারে; ডাক্তার পরীক্ষা করতে পারেন।</li><li>পিপিআইয়ের সঙ্গে <strong><em>সি. ডিফিসাইল</em> ডায়রিয়ার</strong> সম্পর্ক পাওয়া গেছে।</li><li><strong>হাড় ভাঙা:</strong> দীর্ঘমেয়াদি বা বেশি ডোজে সম্ভাব্য সম্পর্ক বলা হয়েছে, তবে নতুন গবেষণায় এটি কারণ নাও হতে পারে।</li><li>বয়স্কদের ক্ষেত্রে প্রায় ৮ সপ্তাহ পর প্রয়োজন পুনর্বিবেচনা করুন।</li></ul><p>এগুলো পর্যালোচনার কারণ, নিজে থেকে বন্ধ করার কারণ নয়। দীর্ঘদিনের পিপিআই বন্ধ করার আগে ডাক্তারকে জিজ্ঞেস করুন।</p>"),
        dict(h2="৭. মিথস্ক্রিয়া ও বিশেষ ক্ষেত্র", html="<ul><li><strong>ক্লোপিডোগ্রেল:</strong> ওমেপ্রাজল এর রক্ত জমাট-রোধী কাজ কমাতে পারে; দুটোই খেলে ডাক্তারকে জানান।</li><li><strong>ওয়ারফারিন:</strong> INR ও রক্তক্ষরণের ঝুঁকি বাড়তে পারে; পর্যবেক্ষণ দরকার।</li><li><strong>রিলপিভিরিন</strong>যুক্ত ওষুধের সঙ্গে একসঙ্গে দেওয়া যায় না।</li><li>সেন্ট জনস ওয়ার্ট ও রিফাম্পিন ওমেপ্রাজলের মাত্রা কমাতে পারে।</li><li>গর্ভাবস্থা: ওমেপ্রাজল প্লাসেন্টা পার হয়; ডাক্তারের সঙ্গে আলোচনা করুন।</li></ul>",
             figs=[("omeprazole-key-takeaways", "ওমেপ্রাজলের মূল কথা: খাবারের ৩০–৬০ মিনিট আগে খান, কম ডোজ কম সময়, দীর্ঘমেয়াদে পর্যালোচনা, মিথস্ক্রিয়া দেখুন", "ওমেপ্রাজল পাঁচ কথায়।")]),
    ],
    takeaways=["ওমেপ্রাজল PPI, যা পাকস্থলীর অ্যাসিড পাম্প বন্ধ করে।", "খাবারের ৩০–৬০ মিনিট আগে খান।", "সবচেয়ে কম ডোজ, সবচেয়ে কম সময়।", "দীর্ঘমেয়াদে বি১২, ম্যাগনেসিয়াম ও সি. ডিফিসাইল খেয়াল রাখুন।", "ক্লোপিডোগ্রেল ও ওয়ারফারিনের সঙ্গে মিথস্ক্রিয়া দেখুন।"],
    faqs=[
        ("ওমেপ্রাজল কিসের ওষুধ?", "ওমেপ্রাজল পেপটিক আলসার, জার্ড ও ইরোসিভ ইসোফ্যাজাইটিসের চিকিৎসা করে, অ্যান্টিবায়োটিকের সঙ্গে এইচ. পাইলোরি দূর করতে সাহায্য করে এবং মাঝে মাঝে বুক জ্বালা কমায়।"),
        ("ওমেপ্রাজল কখন খাব?", "খাবারের ৩০ থেকে ৬০ মিনিট আগে। দিনে দুবার হলে সকালের নাশতার আগে ও রাতের খাবারের আগে।"),
        ("কতদিন ওমেপ্রাজল খাওয়া যায়?", "সবচেয়ে কম কার্যকর ডোজ, সবচেয়ে কম সময়ের জন্য। উপসর্গযুক্ত জার্ডে স্ট্যাটপার্লসে ৪ সপ্তাহ, ইরোসন থাকলে ৮ সপ্তাহের কথা আছে। এর বেশি হলে ডাক্তারের পর্যালোচনা দরকার।"),
        ("ওমেপ্রাজলের দীর্ঘমেয়াদি ঝুঁকি আছে কি?", "দীর্ঘদিন খেলে ভিটামিন বি১২ ও ম্যাগনেসিয়াম কমা, সি. ডিফিসাইল ডায়রিয়া এবং সম্ভবত হাড় ভাঙার সম্পর্ক বলা হয়েছে। এগুলো পর্যালোচনার কারণ, নিজে থেকে বন্ধ করার কারণ নয়।"),
        ("ক্লোপিডোগ্রেলের সঙ্গে ওমেপ্রাজল খাওয়া যায় কি?", "ওমেপ্রাজল ক্লোপিডোগ্রেলের কাজ কমাতে পারে। একসঙ্গে খাওয়ার আগে ডাক্তার বা ফার্মাসিস্টকে জিজ্ঞেস করুন।"),
        ("গর্ভাবস্থায় ওমেপ্রাজল খাওয়া যায় কি?", "ওমেপ্রাজল প্লাসেন্টা পার হয়। গর্ভাবস্থায় ব্যবহারের আগে ডাক্তারের সঙ্গে আলোচনা করুন।"),
    ],
    series=dict(), related=RELATED_BN,
)
