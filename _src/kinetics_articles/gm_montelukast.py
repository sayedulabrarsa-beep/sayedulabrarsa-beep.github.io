"""Montelukast explainer (EN + BN). Facts: FDA/DailyMed montelukast label (rev. 1/2026) and MedlinePlus (rev. 15 Nov 2026). Label dose by age is shown as printed and flagged for the user's review."""
SLUG = "montelukast-uses-side-effects-warning"
IMGDIR = "montelukast"
PREFIX = "montelukast"
COVER = "montelukast-asthma-allergy-medicine-cover"
DATE = "2026-12-17"
IMGV = "1"
REFS = [
    ("DailyMed (US NLM/FDA). Montelukast sodium prescribing information, including boxed warning", "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=da038cf6-cfad-43a4-ab8e-d81d028d6087"),
    ("MedlinePlus (US National Library of Medicine). Montelukast: drug information", "https://medlineplus.gov/druginfo/meds/a600014.html"),
]
RELATED_EN = [("/blog/cetirizine-uses-side-effects-how-to-take/", "Cetirizine: Uses, How to Take It and Side Effects"),
              ("/blog/generic-name-vs-brand-name/", "Generic Name vs Brand Name: The Simple Guide to Reading Any Medicine Label"),
              ("/blog/prescription-vs-otc-medicines-bangladesh/", "Prescription vs OTC Medicines in Bangladesh")]
RELATED_BN = [("/blog/cetirizine-uses-side-effects-how-to-take-bangla/", "সেটিরিজিন কিসের ওষুধ?"),
              ("/blog/generic-name-vs-brand-name-bangla/", "জেনেরিক নাম ও ব্র্যান্ড নামের পার্থক্য"),
              ("/blog/prescription-vs-otc-medicines-bangladesh-bangla/", "বাংলাদেশে প্রেসক্রিপশন ও ওটিসি ওষুধের পার্থক্য")]

EN = dict(
    title="Montelukast: Uses, Side Effects and the Mood Warning",
    h1="Montelukast: What It Is Used For, How to Take It and the Boxed Warning",
    description="Montelukast treats asthma and allergic rhinitis but is not for sudden attacks. Learn evening dosing, side effects and the FDA boxed warning on mood changes.",
    keywords="montelukast uses, montelukast side effects, montelukast boxed warning, montelukast mood changes, montelukast asthma, montelukast allergic rhinitis, how to take montelukast",
    eyebrow="Generic medicine guide · Leukotriene receptor antagonist",
    lead="Montelukast is a daily medicine for asthma and allergies. It is useful, but it comes with a boxed warning about mood and behaviour changes that every user and parent should know.",
    cover_alt="Montelukast guide: a tablet beside a lung outline and a warning triangle about mood changes",
    cover_caption="Montelukast is a daily preventer for asthma and allergic rhinitis, not a rescue medicine.",
    quick="Montelukast blocks leukotrienes, substances that drive asthma and allergy symptoms. It prevents symptoms; it does not stop a sudden asthma attack. Report any mood, behaviour or sleep change to a doctor right away.",
    about=["Montelukast", "Leukotriene receptor antagonist", "Asthma", "Allergic rhinitis"],
    sections=[
        dict(h2="1. What is montelukast?", html="<p>Montelukast is a <strong>generic name</strong> for a <strong>leukotriene receptor antagonist (LTRA)</strong>. It is sold under many brands as tablets, chewable tablets and oral granules. Read <a href=\"/blog/generic-name-vs-brand-name/\">generic name vs brand name</a> if the two terms are confusing.</p>"),
        dict(h2="2. What is montelukast used for?", html="<p>The US label lists three uses:</p><ul><li><strong>Asthma:</strong> long-term prevention and treatment, from 12 months of age.</li><li><strong>Exercise-induced bronchoconstriction:</strong> prevention, from 6 years of age.</li><li><strong>Allergic rhinitis:</strong> seasonal (from 2 years) and perennial (from 6 months).</li></ul><p><strong>Important:</strong> montelukast is <strong>not for treating a sudden asthma attack</strong>. Keep your doctor's rescue plan.</p>"),
        dict(h2="3. How does montelukast work?", html="<p>Leukotrienes are substances in the body that tighten the airways and inflame the nose and lungs. Montelukast <strong>blocks their action</strong>, which helps prevent asthma and allergy symptoms. It works as a daily preventer, so it must be taken regularly.</p>"),
        dict(h2="4. The boxed warning: mood and behaviour", html="<p>The FDA label carries a <strong>boxed warning</strong>, the strongest kind, for <strong>serious neuropsychiatric events</strong>. For allergic rhinitis, montelukast should be reserved for people who do not respond to, or cannot use, other treatments. For asthma and exercise-induced bronchoconstriction, the doctor weighs benefits and risks.</p><div class=\"note\"><strong>What to do:</strong> if you or your child shows changes in behaviour, new mood or sleep symptoms, or any suicidal thoughts, stop montelukast and contact a healthcare provider immediately.</div>"),
        dict(h2="5. How to take montelukast", html="<ul><li><strong>Asthma:</strong> once daily in the <strong>evening</strong>, with or without food.</li><li><strong>Exercise-induced bronchoconstriction:</strong> one dose at least 2 hours before exercise.</li><li><strong>Allergic rhinitis:</strong> once daily, at any time relative to food.</li><li>If you have both asthma and allergic rhinitis, take <strong>one dose in the evening</strong>.</li></ul><div class=\"note\"><strong>Label doses (for review):</strong> the US label gives one 10 mg tablet from 15 years of age, one 5 mg chewable tablet for 6 to 14 years, and 4 mg (chewable tablet or granules) for 2 to 5 years; 4 mg granules for younger children. Packs in Bangladesh can differ. Always follow your prescriber and the pack label.</div>"),
        dict(h2="6. Side effects and cautions", html="<p><strong>Common:</strong> headache, heartburn, stomach pain, tiredness, diarrhoea; in studies also upper respiratory infection, fever and cough.</p><ul><li>If you are <strong>sensitive to aspirin</strong>, keep avoiding aspirin and NSAIDs while on montelukast.</li><li>Chewable tablets contain <strong>aspartame (phenylalanine)</strong>: tell your doctor if you have phenylketonuria.</li><li>Do not suddenly replace a steroid medicine with montelukast.</li></ul>"),
        dict(h2="7. Key points", html="<p>Treat montelukast as a daily preventer, keep your rescue inhaler plan, and watch mood and sleep, especially in children.</p>",
             figs=[("montelukast-key-takeaways", "Key takeaways about montelukast: daily preventer, not for sudden attacks, evening dose for asthma, report mood changes", "Montelukast in five points.")]),
    ],
    takeaways=["Montelukast is a daily preventer for asthma and allergic rhinitis.", "It is not for a sudden asthma attack.", "Take the asthma dose in the evening.", "The boxed warning covers serious mood and behaviour changes: stop and call a doctor.", "Do not swap it for steroids on your own."],
    faqs=[
        ("What is montelukast used for?", "Montelukast is used to prevent and treat asthma, prevent exercise-induced bronchoconstriction, and relieve seasonal or perennial allergic rhinitis."),
        ("Can montelukast stop an asthma attack?", "No. The label says it is not for reversing bronchospasm in an acute asthma attack. Use your doctor's rescue plan."),
        ("What is the montelukast boxed warning?", "It warns of serious neuropsychiatric events. If behaviour changes, new mood or sleep symptoms or suicidal thoughts appear, stop it and contact a healthcare provider immediately."),
        ("When should I take montelukast?", "For asthma, take it once daily in the evening. For exercise-induced bronchoconstriction, take it at least 2 hours before exercise."),
        ("What are common side effects?", "Headache, heartburn, stomach pain, tiredness and diarrhoea are listed by MedlinePlus."),
        ("Does montelukast contain aspartame?", "The chewable tablets do, which forms phenylalanine. People with phenylketonuria should tell their doctor before using them."),
    ],
    series=dict(), related=RELATED_EN,
)

BN = dict(
    title="মন্টেলুকাস্ট কিসের ওষুধ? কাজ, পার্শ্বপ্রতিক্রিয়া ও সতর্কবার্তা",
    h1="মন্টেলুকাস্ট (Montelukast) কিসের ওষুধ? কাজ, খাওয়ার নিয়ম ও বক্সড সতর্কতা",
    description="মন্টেলুকাস্ট অ্যাজমা ও অ্যালার্জির প্রতিরোধক ওষুধ, হঠাৎ অ্যাজমার টান কমাতে নয়। সন্ধ্যায় খাওয়ার নিয়ম, পার্শ্বপ্রতিক্রিয়া ও মেজাজ পরিবর্তনের সতর্কতা জানুন।",
    keywords="মন্টেলুকাস্ট কিসের ওষুধ, মন্টেলুকাস্ট এর কাজ কি, মন্টেলুকাস্ট খাওয়ার নিয়ম, মন্টেলুকাস্ট পার্শ্বপ্রতিক্রিয়া, montelukast bangla, অ্যাজমার ওষুধ",
    eyebrow="জেনেরিক ওষুধ গাইড · লিউকোট্রিন রিসেপ্টর অ্যান্টাগনিস্ট",
    lead="মন্টেলুকাস্ট অ্যাজমা ও অ্যালার্জির দৈনিক প্রতিরোধক ওষুধ। এটি উপকারী, তবে মেজাজ ও আচরণ পরিবর্তন নিয়ে একটি বক্সড সতর্কতা আছে, যা প্রত্যেক ব্যবহারকারী ও অভিভাবকের জানা দরকার।",
    cover_alt="মন্টেলুকাস্ট গাইড: ফুসফুসের রেখাচিত্র ও মেজাজ পরিবর্তনের সতর্কচিহ্নের পাশে একটি ট্যাবলেট",
    cover_caption="মন্টেলুকাস্ট অ্যাজমা ও অ্যালার্জিক রাইনাইটিসের দৈনিক প্রতিরোধক, জরুরি ইনহেলার নয়।",
    quick="মন্টেলুকাস্ট লিউকোট্রিন নামের পদার্থের কাজ আটকায়, যা অ্যাজমা ও অ্যালার্জির উপসর্গ বাড়ায়। এটি উপসর্গ প্রতিরোধ করে; হঠাৎ অ্যাজমার টান থামায় না। মেজাজ, আচরণ বা ঘুমে পরিবর্তন হলে সঙ্গে সঙ্গে ডাক্তারকে জানান।",
    about=["মন্টেলুকাস্ট", "লিউকোট্রিন রিসেপ্টর অ্যান্টাগনিস্ট", "অ্যাজমা", "অ্যালার্জিক রাইনাইটিস"],
    sections=[
        dict(h2="১. মন্টেলুকাস্ট কী?", html="<p>মন্টেলুকাস্ট একটি <strong>জেনেরিক নাম</strong>, যা <strong>লিউকোট্রিন রিসেপ্টর অ্যান্টাগনিস্ট (LTRA)</strong> দলের ওষুধ। বিভিন্ন ব্র্যান্ডে ট্যাবলেট, চিবানো ট্যাবলেট ও দানা (গ্র্যানিউল) আকারে পাওয়া যায়। নাম নিয়ে দ্বিধা থাকলে পড়ুন <a href=\"/blog/generic-name-vs-brand-name-bangla/\">জেনেরিক নাম ও ব্র্যান্ড নামের পার্থক্য</a>।</p>"),
        dict(h2="২. মন্টেলুকাস্ট কী কাজে ব্যবহার হয়?", html="<p>মার্কিন লেবেলে তিনটি ব্যবহার আছে:</p><ul><li><strong>অ্যাজমা:</strong> দীর্ঘমেয়াদি প্রতিরোধ ও চিকিৎসা, ১২ মাস বয়স থেকে।</li><li><strong>ব্যায়ামজনিত শ্বাসনালি সংকোচন:</strong> প্রতিরোধ, ৬ বছর বয়স থেকে।</li><li><strong>অ্যালার্জিক রাইনাইটিস:</strong> মৌসুমি (২ বছর থেকে) ও সারা বছরের (৬ মাস থেকে)।</li></ul><p><strong>গুরুত্বপূর্ণ:</strong> মন্টেলুকাস্ট <strong>হঠাৎ অ্যাজমার টান সামলাতে নয়</strong>। ডাক্তারের দেওয়া জরুরি পরিকল্পনা (রেসকিউ ইনহেলার) বহাল রাখুন।</p>"),
        dict(h2="৩. মন্টেলুকাস্ট কীভাবে কাজ করে?", html="<p>লিউকোট্রিন শরীরের এমন পদার্থ যা শ্বাসনালি সংকুচিত করে এবং নাক ও ফুসফুসে প্রদাহ তৈরি করে। মন্টেলুকাস্ট <strong>এদের কাজ আটকে দেয়</strong>, ফলে অ্যাজমা ও অ্যালার্জির উপসর্গ প্রতিরোধ হয়। এটি দৈনিক প্রতিরোধক, তাই নিয়মিত খেতে হয়।</p>"),
        dict(h2="৪. বক্সড সতর্কতা: মেজাজ ও আচরণ", html="<p>এফডিএ লেবেলে <strong>বক্সড সতর্কতা</strong> আছে, যা সবচেয়ে কড়া ধরনের সতর্কবার্তা, <strong>গুরুতর স্নায়ু-মানসিক ঘটনা</strong> নিয়ে। অ্যালার্জিক রাইনাইটিসে অন্য চিকিৎসায় সাড়া না মিললে বা তা সহ্য না হলে তবেই মন্টেলুকাস্ট রাখা উচিত। অ্যাজমা ও ব্যায়ামজনিত সংকোচনে ডাক্তার উপকার ও ঝুঁকি মেপে সিদ্ধান্ত নেন।</p><div class=\"note\"><strong>কী করবেন:</strong> আপনার বা আপনার সন্তানের আচরণে পরিবর্তন, নতুন মেজাজ বা ঘুমের সমস্যা, বা আত্মহত্যার চিন্তা দেখা দিলে মন্টেলুকাস্ট বন্ধ করুন এবং সঙ্গে সঙ্গে স্বাস্থ্যসেবাদাতার সঙ্গে যোগাযোগ করুন।</div>"),
        dict(h2="৫. মন্টেলুকাস্ট খাওয়ার নিয়ম", html="<ul><li><strong>অ্যাজমা:</strong> দিনে একবার <strong>সন্ধ্যায়</strong>, খাবারের সঙ্গে বা ছাড়া।</li><li><strong>ব্যায়ামজনিত সংকোচন:</strong> ব্যায়ামের অন্তত ২ ঘণ্টা আগে একটি ডোজ।</li><li><strong>অ্যালার্জিক রাইনাইটিস:</strong> দিনে একবার, খাবারের সময় নিরপেক্ষ।</li><li>অ্যাজমা ও রাইনাইটিস দুটোই থাকলে <strong>সন্ধ্যায় একটি ডোজ</strong>।</li></ul><div class=\"note\"><strong>লেবেলের ডোজ (পর্যালোচনার জন্য):</strong> মার্কিন লেবেলে ১৫ বছর থেকে একটি ১০ মিগ্রা ট্যাবলেট, ৬–১৪ বছরে একটি ৫ মিগ্রা চিবানো ট্যাবলেট, ২–৫ বছরে ৪ মিগ্রা (চিবানো ট্যাবলেট বা দানা), আর ছোট শিশুদের ৪ মিগ্রা দানা বলা আছে। বাংলাদেশের প্যাক ভিন্ন হতে পারে। সবসময় ডাক্তারের নির্দেশ ও প্যাকের লেবেল মানুন।</div>"),
        dict(h2="৬. পার্শ্বপ্রতিক্রিয়া ও সতর্কতা", html="<p><strong>সাধারণ:</strong> মাথাব্যথা, বুক জ্বালা, পেটব্যথা, ক্লান্তি, ডায়রিয়া; গবেষণায় সর্দি-কাশি, জ্বরও দেখা গেছে।</p><ul><li>অ্যাসপিরিনে <strong>সংবেদনশীল</strong> হলে মন্টেলুকাস্ট চলাকালীনও অ্যাসপিরিন ও NSAID এড়িয়ে চলুন।</li><li>চিবানো ট্যাবলেটে <strong>অ্যাসপার্টেম (ফিনাইলঅ্যালানিন)</strong> আছে: ফিনাইলকিটোনুরিয়া থাকলে ডাক্তারকে জানান।</li><li>স্টেরয়েড ওষুধ হঠাৎ বন্ধ করে মন্টেলুকাস্ট দেবেন না।</li></ul>"),
        dict(h2="৭. মূল কথা", html="<p>মন্টেলুকাস্টকে দৈনিক প্রতিরোধক হিসেবে দেখুন, রেসকিউ ইনহেলারের পরিকল্পনা রাখুন এবং বিশেষ করে শিশুদের মেজাজ ও ঘুমে নজর রাখুন।</p>",
             figs=[("montelukast-key-takeaways", "মন্টেলুকাস্টের মূল কথা: দৈনিক প্রতিরোধক, হঠাৎ টানের জন্য নয়, অ্যাজমায় সন্ধ্যায় খান, মেজাজ বদলালে জানান", "মন্টেলুকাস্ট পাঁচ কথায়।")]),
    ],
    takeaways=["মন্টেলুকাস্ট অ্যাজমা ও অ্যালার্জিক রাইনাইটিসের দৈনিক প্রতিরোধক।", "হঠাৎ অ্যাজমার টানের জন্য নয়।", "অ্যাজমার ডোজ সন্ধ্যায় খান।", "বক্সড সতর্কতা: মেজাজ বা আচরণ বদলালে বন্ধ করে ডাক্তারকে জানান।", "নিজে থেকে স্টেরয়েডের বদলে দেবেন না।"],
    faqs=[
        ("মন্টেলুকাস্ট কিসের ওষুধ?", "মন্টেলুকাস্ট অ্যাজমা প্রতিরোধ ও চিকিৎসা, ব্যায়ামজনিত শ্বাসনালি সংকোচন প্রতিরোধ এবং মৌসুমি বা সারা বছরের অ্যালার্জিক রাইনাইটিসের উপসর্গ কমাতে ব্যবহার হয়।"),
        ("মন্টেলুকাস্ট কি হঠাৎ অ্যাজমার টান থামায়?", "না। লেবেলে বলা আছে এটি তীব্র অ্যাজমার আক্রমণে শ্বাসনালি খোলার জন্য নয়। ডাক্তারের জরুরি পরিকল্পনা মানুন।"),
        ("মন্টেলুকাস্টের বক্সড সতর্কতা কী?", "এটি গুরুতর স্নায়ু-মানসিক ঘটনার সতর্কতা। আচরণ বদলালে, নতুন মেজাজ বা ঘুমের সমস্যা বা আত্মহত্যার চিন্তা এলে ওষুধ বন্ধ করে সঙ্গে সঙ্গে স্বাস্থ্যসেবাদাতাকে জানান।"),
        ("মন্টেলুকাস্ট কখন খাব?", "অ্যাজমার জন্য দিনে একবার সন্ধ্যায়। ব্যায়ামজনিত সংকোচনে ব্যায়ামের অন্তত ২ ঘণ্টা আগে।"),
        ("সাধারণ পার্শ্বপ্রতিক্রিয়া কী?", "মেডলাইনপ্লাস অনুযায়ী মাথাব্যথা, বুক জ্বালা, পেটব্যথা, ক্লান্তি ও ডায়রিয়া।"),
        ("মন্টেলুকাস্টে কি অ্যাসপার্টেম আছে?", "চিবানো ট্যাবলেটে আছে, যা ফিনাইলঅ্যালানিনে রূপান্তরিত হয়। ফিনাইলকিটোনুরিয়া থাকলে ব্যবহারের আগে ডাক্তারকে জানান।"),
    ],
    series=dict(), related=RELATED_BN,
)
