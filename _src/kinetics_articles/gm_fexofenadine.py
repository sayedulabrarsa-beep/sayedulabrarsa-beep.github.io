"""Fexofenadine explainer (EN + BN). Facts: MedlinePlus fexofenadine (revised 15 Mar 2026). MedlinePlus prints no numeric dose, so none is given."""
SLUG = "fexofenadine-uses-side-effects-how-to-take"
IMGDIR = "fexofenadine"
PREFIX = "fexofenadine"
COVER = "fexofenadine-allergy-medicine-cover"
DATE = "2026-12-16"
IMGV = "1"
REFS = [
    ("MedlinePlus (US National Library of Medicine). Fexofenadine: drug information", "https://medlineplus.gov/druginfo/meds/a697035.html"),
    ("MedlinePlus. Allergic rhinitis", "https://medlineplus.gov/allergicrhinitis.html"),
]
RELATED_EN = [("/blog/cetirizine-uses-side-effects-how-to-take/", "Cetirizine: Uses, How to Take It and Side Effects"),
              ("/blog/generic-name-vs-brand-name/", "Generic Name vs Brand Name: The Simple Guide to Reading Any Medicine Label"),
              ("/blog/prescription-vs-otc-medicines-bangladesh/", "Prescription vs OTC Medicines in Bangladesh")]
RELATED_BN = [("/blog/cetirizine-uses-side-effects-how-to-take-bangla/", "সেটিরিজিন কিসের ওষুধ?"),
              ("/blog/generic-name-vs-brand-name-bangla/", "জেনেরিক নাম ও ব্র্যান্ড নামের পার্থক্য"),
              ("/blog/prescription-vs-otc-medicines-bangladesh-bangla/", "বাংলাদেশে প্রেসক্রিপশন ও ওটিসি ওষুধের পার্থক্য")]

EN = dict(
    title="Fexofenadine: Uses, How to Take It and Side Effects",
    h1="Fexofenadine: What It Is Used For, How to Take It and What to Watch For",
    description="Fexofenadine is an antihistamine for allergy symptoms and hives. Learn how to take it, why fruit juice matters, antacid timing, side effects and warnings.",
    keywords="fexofenadine uses, fexofenadine side effects, fexofenadine fruit juice, how to take fexofenadine, fexofenadine antihistamine, fexofenadine hives, fexofenadine allergy",
    eyebrow="Generic medicine guide · Antihistamine",
    lead="Fexofenadine is a widely used allergy medicine. This guide explains what it treats, how it works, the small rules that help it work (juice and antacids) and when to get help.",
    cover_alt="Fexofenadine allergy medicine guide: a tablet and a glass of water beside spring flowers",
    cover_caption="Fexofenadine is an antihistamine for allergy symptoms and hives.",
    quick="Fexofenadine blocks histamine to ease sneezing, runny nose, itchy eyes and hives. Take it with water, not fruit juice, and keep aluminium or magnesium antacids a few hours apart.",
    about=["Fexofenadine", "Antihistamine", "Allergic rhinitis", "Urticaria"],
    sections=[
        dict(h2="1. What is fexofenadine?", html="<p>Fexofenadine is a <strong>generic (active ingredient) name</strong>. It is sold under many brand names as tablets, gelcaps, orally dissolving tablets and suspension. It is an <strong>antihistamine</strong>. To see how generic and brand names fit together, read <a href=\"/blog/generic-name-vs-brand-name/\">generic name vs brand name</a>.</p>"),
        dict(h2="2. What is fexofenadine used for?", html="<p>MedlinePlus lists these uses:</p><ul><li>runny nose and sneezing</li><li>red, itchy, watering eyes</li><li>itching of the nose or throat</li><li>itching and redness caused by <strong>hives</strong></li></ul>"),
        dict(h2="3. How does fexofenadine work?", html="<p>Fexofenadine <strong>blocks the effects of histamine</strong>, the substance your body releases during an allergic reaction. With histamine blocked, allergy symptoms ease. It treats symptoms; it does not remove the cause of the allergy.</p>"),
        dict(h2="4. How to take fexofenadine", html="<ul><li>Take it <strong>with water</strong>, once or twice a day depending on the product.</li><li><strong>Do not take it with fruit juice</strong> such as orange, grapefruit or apple juice.</li><li>If you take an <strong>antacid containing aluminium or magnesium</strong>, take it a few hours before or after fexofenadine.</li><li>Take it at about the same time(s) every day. Shake the suspension well before each use.</li><li><strong>Missed dose:</strong> take it when you remember; if the next dose is near, skip it. Never double up.</li></ul><div class=\"note\"><strong>Dose:</strong> strengths differ by product and age. Follow the pack label or your prescriber. No dose figure is given here on purpose.</div>"),
        dict(h2="5. Side effects", html="<p><strong>Common:</strong> headache, drowsiness or tiredness, indigestion and nausea. Tell your doctor if they are severe or do not go away.</p><p><strong>Call a doctor immediately</strong> for hives, rash, itching, difficulty breathing or swallowing, or swelling of the face, throat, tongue, lips, eyes, hands, feet or legs. Also call if hives last longer than 6 weeks.</p>"),
        dict(h2="6. Who should be careful?", html="<p>Tell your doctor or pharmacist if you have <strong>kidney disease</strong>, if you are pregnant or breast-feeding, or if you take other medicines or supplements. Orally disintegrating tablets may contain aspartame, which matters for people with phenylketonuria (PKU).</p>"),
        dict(h2="7. Key points", html="<p>Fexofenadine is simple to use, but two habits matter: water instead of fruit juice, and spacing from aluminium or magnesium antacids.</p>",
             figs=[("fexofenadine-key-takeaways", "Key takeaways about fexofenadine: take with water, avoid fruit juice, space antacids, ask about kidney disease", "Fexofenadine in five points.")]),
    ],
    takeaways=["Fexofenadine is an antihistamine for allergy symptoms and hives.", "Take it with water, not fruit juice.", "Keep aluminium or magnesium antacids a few hours apart.", "Tell your doctor about kidney disease.", "Swelling or trouble breathing needs urgent help."],
    faqs=[
        ("What is fexofenadine used for?", "Fexofenadine relieves allergy symptoms such as runny nose, sneezing, itchy or watery eyes and itchy nose or throat. It also eases itching and redness from hives."),
        ("Why not take fexofenadine with fruit juice?", "MedlinePlus advises taking it with water and not with fruit juices such as orange, grapefruit or apple juice."),
        ("Can I take fexofenadine with an antacid?", "If your antacid contains aluminium or magnesium, take it a few hours before or after fexofenadine."),
        ("Does fexofenadine cause drowsiness?", "Drowsiness or tiredness is listed as a common side effect, though not everyone gets it. Tell your doctor if it is severe or does not go away."),
        ("What if I miss a dose?", "Take it as soon as you remember. If the next dose is near, skip the missed one. Do not take a double dose."),
        ("When should I call a doctor?", "Call right away for hives, rash, trouble breathing or swallowing, or swelling of the face or throat. Hives lasting over 6 weeks also need a doctor."),
    ],
    series=dict(), related=RELATED_EN,
)

BN = dict(
    title="ফেক্সোফেনাডিন কিসের ওষুধ? কাজ, খাওয়ার নিয়ম ও সতর্কতা",
    h1="ফেক্সোফেনাডিন (Fexofenadine) কিসের ওষুধ? কাজ, খাওয়ার নিয়ম ও সতর্কতা",
    description="ফেক্সোফেনাডিন অ্যালার্জি ও আমবাতের অ্যান্টিহিস্টামিন। কীভাবে খাবেন, ফলের জুস ও অ্যান্টাসিড কেন গুরুত্বপূর্ণ, পার্শ্বপ্রতিক্রিয়া ও সতর্কতা জানুন।",
    keywords="ফেক্সোফেনাডিন কিসের ওষুধ, ফেক্সোফেনাডিন এর কাজ কি, ফেক্সোফেনাডিন খাওয়ার নিয়ম, ফেক্সোফেনাডিন পার্শ্বপ্রতিক্রিয়া, fexofenadine bangla, অ্যালার্জির ওষুধ",
    eyebrow="জেনেরিক ওষুধ গাইড · অ্যান্টিহিস্টামিন",
    lead="ফেক্সোফেনাডিন অ্যালার্জির বহুল ব্যবহৃত ওষুধ। কী কাজে লাগে, কীভাবে কাজ করে, জুস ও অ্যান্টাসিডের ছোট নিয়ম এবং কখন ডাক্তার দেখাবেন, এখানে সহজ ভাষায় জানুন।",
    cover_alt="ফেক্সোফেনাডিন অ্যালার্জির ওষুধের গাইড: বসন্তের ফুলের পাশে একটি ট্যাবলেট ও এক গ্লাস পানি",
    cover_caption="ফেক্সোফেনাডিন অ্যালার্জি ও আমবাতের অ্যান্টিহিস্টামিন।",
    quick="ফেক্সোফেনাডিন হিস্টামিনের কাজ আটকে হাঁচি, নাক দিয়ে পানি পড়া, চোখ চুলকানো ও আমবাত কমায়। পানি দিয়ে খান, ফলের জুস দিয়ে নয়; অ্যালুমিনিয়াম বা ম্যাগনেসিয়ামযুক্ত অ্যান্টাসিড কয়েক ঘণ্টা আগে-পরে নিন।",
    about=["ফেক্সোফেনাডিন", "অ্যান্টিহিস্টামিন", "অ্যালার্জিক রাইনাইটিস", "আমবাত"],
    sections=[
        dict(h2="১. ফেক্সোফেনাডিন কী?", html="<p>ফেক্সোফেনাডিন একটি <strong>জেনেরিক (উপাদানের) নাম</strong>। বিভিন্ন ব্র্যান্ড নামে ট্যাবলেট, জেলক্যাপ, মুখে গলে যাওয়া ট্যাবলেট ও সাসপেনশন হিসেবে পাওয়া যায়। এটি একটি <strong>অ্যান্টিহিস্টামিন</strong>। জেনেরিক ও ব্র্যান্ডের সম্পর্ক জানতে পড়ুন <a href=\"/blog/generic-name-vs-brand-name-bangla/\">জেনেরিক নাম ও ব্র্যান্ড নামের পার্থক্য</a>।</p>"),
        dict(h2="২. ফেক্সোফেনাডিন কী কাজে ব্যবহার হয়?", html="<p>মেডলাইনপ্লাস অনুযায়ী ব্যবহারগুলো:</p><ul><li>নাক দিয়ে পানি পড়া ও হাঁচি</li><li>চোখ লাল, চুলকানো ও পানি পড়া</li><li>নাক বা গলা চুলকানো</li><li><strong>আমবাতের</strong> চুলকানি ও লালচে ভাব</li></ul>"),
        dict(h2="৩. ফেক্সোফেনাডিন কীভাবে কাজ করে?", html="<p>অ্যালার্জির সময় শরীর যে <strong>হিস্টামিন</strong> ছাড়ে, ফেক্সোফেনাডিন তার <strong>কাজ আটকে দেয়</strong>। ফলে অ্যালার্জির উপসর্গ কমে। এটি উপসর্গ কমায়, অ্যালার্জির কারণ দূর করে না।</p>"),
        dict(h2="৪. ফেক্সোফেনাডিন খাওয়ার নিয়ম", html="<ul><li><strong>পানি দিয়ে</strong> খান; পণ্যভেদে দিনে একবার বা দুবার।</li><li><strong>ফলের জুস দিয়ে খাবেন না</strong>: কমলা, গ্রেপফ্রুট বা আপেলের জুস।</li><li><strong>অ্যালুমিনিয়াম বা ম্যাগনেসিয়ামযুক্ত অ্যান্টাসিড</strong> খেলে ফেক্সোফেনাডিনের কয়েক ঘণ্টা আগে বা পরে খান।</li><li>প্রতিদিন প্রায় একই সময়ে খান। সাসপেনশন প্রতিবার ভালো করে ঝাঁকিয়ে নিন।</li><li><strong>ডোজ ভুলে গেলে:</strong> মনে পড়লে খান; পরের ডোজের সময় কাছে হলে বাদ দিন। দ্বিগুণ খাবেন না।</li></ul><div class=\"note\"><strong>ডোজ:</strong> পণ্য ও বয়সভেদে শক্তি আলাদা। প্যাকের লেবেল বা ডাক্তারের নির্দেশ মানুন। এই লেখায় ইচ্ছা করেই ডোজ লেখা হয়নি।</div>"),
        dict(h2="৫. পার্শ্বপ্রতিক্রিয়া", html="<p><strong>সাধারণ:</strong> মাথাব্যথা, ঘুম ঘুম ভাব বা ক্লান্তি, অম্বল ও বমি বমি ভাব। তীব্র হলে বা না কমলে ডাক্তারকে জানান।</p><p><strong>সঙ্গে সঙ্গে ডাক্তারকে জানান:</strong> আমবাত, ফুসকুড়ি, চুলকানি, শ্বাস নিতে বা গিলতে কষ্ট, অথবা মুখ, গলা, জিভ, ঠোঁট, চোখ, হাত-পা ফুলে যাওয়া। আমবাত ৬ সপ্তাহের বেশি থাকলেও ডাক্তার দেখান।</p>"),
        dict(h2="৬. কারা বিশেষ সতর্ক থাকবেন?", html="<p><strong>কিডনির রোগ</strong> থাকলে, গর্ভবতী বা বুকের দুধ খাওয়ালে এবং অন্য ওষুধ বা সাপ্লিমেন্ট খেলে ডাক্তার বা ফার্মাসিস্টকে জানান। মুখে গলে যাওয়া ট্যাবলেটে অ্যাসপার্টেম থাকতে পারে, যা ফিনাইলকিটোনুরিয়া (PKU) রোগীদের জন্য গুরুত্বপূর্ণ।</p>"),
        dict(h2="৭. মূল কথা", html="<p>ফেক্সোফেনাডিন ব্যবহার সহজ, তবে দুটি অভ্যাস জরুরি: জুসের বদলে পানি, আর অ্যালুমিনিয়াম-ম্যাগনেসিয়াম অ্যান্টাসিডের সঙ্গে ব্যবধান।</p>",
             figs=[("fexofenadine-key-takeaways", "ফেক্সোফেনাডিনের মূল কথা: পানি দিয়ে খান, ফলের জুস নয়, অ্যান্টাসিডের সঙ্গে ব্যবধান, কিডনির রোগ জানান", "ফেক্সোফেনাডিন পাঁচ কথায়।")]),
    ],
    takeaways=["ফেক্সোফেনাডিন অ্যালার্জি ও আমবাতের অ্যান্টিহিস্টামিন।", "পানি দিয়ে খান, ফলের জুস দিয়ে নয়।", "অ্যালুমিনিয়াম বা ম্যাগনেসিয়ামযুক্ত অ্যান্টাসিড কয়েক ঘণ্টা আগে-পরে নিন।", "কিডনির রোগ থাকলে ডাক্তারকে জানান।", "মুখ ফোলা বা শ্বাসকষ্টে জরুরি সাহায্য নিন।"],
    faqs=[
        ("ফেক্সোফেনাডিন কিসের ওষুধ?", "ফেক্সোফেনাডিন নাক দিয়ে পানি পড়া, হাঁচি, চোখ চুলকানো ও নাক-গলা চুলকানোর মতো অ্যালার্জির উপসর্গ এবং আমবাতের চুলকানি-লালচে ভাব কমায়।"),
        ("ফলের জুস দিয়ে ফেক্সোফেনাডিন খাওয়া যাবে না কেন?", "মেডলাইনপ্লাস পরামর্শ দেয় পানি দিয়ে খেতে, কমলা, গ্রেপফ্রুট বা আপেলের জুস দিয়ে নয়।"),
        ("অ্যান্টাসিডের সঙ্গে ফেক্সোফেনাডিন খাওয়া যায় কি?", "অ্যান্টাসিডে অ্যালুমিনিয়াম বা ম্যাগনেসিয়াম থাকলে ফেক্সোফেনাডিনের কয়েক ঘণ্টা আগে বা পরে খান।"),
        ("ফেক্সোফেনাডিনে কি ঘুম পায়?", "ঘুম ঘুম ভাব বা ক্লান্তি সাধারণ পার্শ্বপ্রতিক্রিয়ার তালিকায় আছে, তবে সবার হয় না। তীব্র হলে বা না কমলে ডাক্তারকে জানান।"),
        ("ডোজ ভুলে গেলে কী করব?", "মনে পড়লেই খান। পরের ডোজের সময় কাছে হলে ভুলে যাওয়া ডোজ বাদ দিন। দ্বিগুণ ডোজ খাবেন না।"),
        ("কখন ডাক্তার দেখাব?", "আমবাত, ফুসকুড়ি, শ্বাস নিতে বা গিলতে কষ্ট বা মুখ-গলা ফুলে গেলে সঙ্গে সঙ্গে ডাক্তারকে জানান। আমবাত ৬ সপ্তাহের বেশি থাকলেও দেখান।"),
    ],
    series=dict(), related=RELATED_BN,
)
