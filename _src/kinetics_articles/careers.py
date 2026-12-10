"""Pharmacy careers in Bangladesh (EN + BN, calendar B4). General guide from public sources; no personal career claims."""
SLUG = "pharmacy-careers-in-bangladesh-b-pharm"
IMGDIR = "pharmacy-careers"
PREFIX = "pharmacy-careers"
COVER = "pharmacy-careers-bangladesh-cover"
DATE = "2026-12-10"
IMGV = "1"
REFS = [
    ("Government of Bangladesh, Laws of Bangladesh. The Pharmacy Ordinance, 1976", "https://bdlaws.minlaw.gov.bd/act-details-513.html"),
    ("Directorate General of Drug Administration (DGDA). About the organisation and its functions (page last updated 4 March 2021)", "https://dgda.portal.gov.bd/site/page/89391a5c-e203-49a0-9c30-39f23d85e045/-"),
    ("East West University, Department of Pharmacy. Career perspectives", "https://fse.ewubd.edu/pharmacy-department/career-perspectives"),
    ("Dhaka Tribune, 28 September 2020. Will graduate pharmacists finally be recruited at government hospitals?", "https://www.dhakatribune.com/bangladesh/nation/224650/will-graduate-pharmacists-finally-be-recruited-at"),
    ("VDB Loi. The Drug and Cosmetics Act 2023, Act No. 29 of 18 September 2023", "https://www.vdb-loi.com/bd_publications/the-drug-and-cosmetics-act-2023-act-no-29-dated-18-september-2023-passed-by-the-bangladesh-parliament/"),
]
REL_EN = [("/blog/what-is-the-pharmaceutical-industry/", "Pharmaceutical Industry in Bangladesh: How Does It Work?"),
          ("/blog/pharmaceutical-product-management-bangladesh/", "Pharmaceutical Product Management in Bangladesh"),
          ("/blog/quality-assurance-vs-quality-control-pharmaceuticals/", "Quality Assurance vs Quality Control")]
REL_BN = [("/blog/what-is-the-pharmaceutical-industry-bangla/", "বাংলাদেশের ওষুধ শিল্প কীভাবে কাজ করে?"),
          ("/blog/pharmaceutical-product-management-bangladesh-bangla/", "বাংলাদেশে ফার্মাসিউটিক্যাল প্রোডাক্ট ম্যানেজমেন্ট"),
          ("/blog/quality-assurance-vs-quality-control-pharmaceuticals-bangla/", "Quality Assurance ও Quality Control-এর পার্থক্য")]
EN = dict(
    title="Pharmacy Careers in Bangladesh: Where a B.Pharm Can Go",
    h1="Pharmacy Careers in Bangladesh: Where a B.Pharm Can Take You",
    description="Careers after B.Pharm in Bangladesh: pharmacist registration, industry, hospital, regulatory, research and further study, with official sources.",
    keywords="pharmacy career in Bangladesh, career after B.Pharm, B.Pharm jobs Bangladesh, pharmacist registration Bangladesh, Pharmacy Council of Bangladesh, hospital pharmacist, regulatory affairs",
    eyebrow="Pharmacy careers",
    about=["Pharmacy career", "Pharmacist registration", "Pharmaceutical industry in Bangladesh"],
    lead="A pharmacy degree opens more than one door. Here are the main paths, what each one involves and what to check before you choose.",
    quick="After a recognised pharmacy degree you can register as a pharmacist and work in industry, hospital or community pharmacy, drug regulation, or research and teaching.",
    cover_alt="Pharmacy careers in Bangladesh: five paths for a B.Pharm graduate, covering industry, hospital, regulatory, research and further study",
    cover_caption="Five main directions after a B.Pharm.",
    sections=[
        dict(h2="Start with pharmacist registration", html="""<p>The Pharmacy Ordinance, 1976 sets up the Pharmacy Council of Bangladesh (PCB), which keeps the registers of pharmacists. The Ordinance says no person shall practise as a pharmacist unless registered.</p>
<p>Holders of a pharmacy degree recognised by the Council qualify for <strong>Register A</strong>. Diploma holders and those who pass an approved pharmacy examination qualify for Register B.</p>
<p>Rules and procedures can change after a law is passed. Before you apply, ask PCB for the current documents, fees and renewal rules, and check that your university programme is recognised.</p>""",
             figs=[("pharmacy-careers-registration-steps", "Three steps: recognised pharmacy degree, application to the Pharmacy Council of Bangladesh, registered pharmacist", "From degree to registration.")]),
        dict(h2="1. Pharmaceutical industry", html="""<p>Pharmaceutical companies are a major employer of pharmacy graduates. Common areas include:</p>
<ul><li><strong>Production and production planning:</strong> making medicines in batches under <a href="/blog/good-manufacturing-practices-pharmaceutical-quality/">Good Manufacturing Practices (GMP)</a>.</li>
<li><strong>Quality assurance and quality control:</strong> building quality into the process and testing the product. See <a href="/blog/quality-assurance-vs-quality-control-pharmaceuticals/">QA vs QC</a>.</li>
<li><strong>Research and development:</strong> formulation and analytical method work.</li>
<li><strong>Regulatory affairs:</strong> preparing registration documents and keeping products compliant.</li>
<li><strong>Marketing, product management and sales:</strong> linking medicine knowledge with ethical communication. See <a href="/blog/pharmaceutical-product-management-bangladesh/">product management</a>.</li>
<li><strong>Supply chain and inventory:</strong> getting the right product to the right place in good condition.</li></ul>"""),
        dict(h2="2. Hospital and community pharmacy", html="""<p>A hospital pharmacist helps with the safe supply and use of medicines: checking prescriptions, counselling patients, watching for <a href="/blog/drug-interactions-explained/">drug interactions</a> and managing stock. Community and model pharmacies need the same care at the counter.</p>
<p>Hiring of graduate pharmacists in government hospitals has been slow. In September 2020, Dhaka Tribune reported that the health ministry had asked the Pharmacy Council to act on filling vacant posts, and that earlier circulars had not been carried out. That report is several years old, so check the latest official job circulars for the position today.</p>"""),
        dict(h2="3. Drug regulation and government work", html="""<p>The Directorate General of Drug Administration (DGDA) is responsible for the quality, efficacy and safety of medicines. Its work includes drug licences and inspection of pharmaceutical establishments. The Drug and Cosmetics Act, 2023 is a key law to read if this path interests you.</p>
<p>East West University's pharmacy department also lists the Pharmacy Council and BCSIR (Bangladesh Council of Scientific and Industrial Research) among government bodies that recruit pharmacy graduates. Posts, eligibility and exams depend on each circular.</p>"""),
        dict(h2="4. Research, teaching and further study", html="""<p>Graduates who enjoy questions and writing can move towards research or university teaching. This usually means a master's degree and, for many academic careers, a PhD. Others study abroad.</p>
<p>Useful areas to explore include <a href="/blog/clinical-trial-phases-explained/">clinical trials</a>, <a href="/blog/pharmacovigilance-drug-safety-after-approval/">pharmacovigilance</a> (drug safety monitoring) and <a href="/blog/bioequivalence-studies-how-generic-medicines-compared/">bioequivalence studies</a>.</p>"""),
        dict(h2="How to choose your path", html="""<p>These are practical suggestions, not rules:</p>
<ol><li>Ask what you enjoy most: laboratory work, patients, rules and documents, communication or research.</li>
<li>Do an industrial or hospital placement before deciding.</li>
<li>Talk to two or three people who already do the job. Ask what a normal week looks like.</li>
<li>Read real job circulars and note the skills they repeat.</li>
<li>Build clear writing, spreadsheet and presentation skills. They help in every path.</li></ol>"""),
        dict(h2="Key takeaways", html="""<ul><li>Register with the Pharmacy Council of Bangladesh before practising as a pharmacist.</li>
<li>Industry offers several roles, from production to product management.</li>
<li>Hospital pharmacy is important, but check the latest government recruitment position.</li>
<li>Regulation, research and teaching are also open, often with extra study or exams.</li></ul>""",
             figs=[("pharmacy-careers-key-takeaways", "Key takeaways: register first, explore industry, hospital, regulatory and research paths, and verify current rules", "Register first, then explore and verify.")]),
    ],
    faqs=[("Is a B.Pharm degree enough to practise as a pharmacist in Bangladesh?", "A degree is not the last step. The Pharmacy Ordinance, 1976 says a person must be a registered pharmacist to practise. A degree recognised by the Pharmacy Council of Bangladesh qualifies the holder for Register A."),
          ("What jobs can I do after B.Pharm?", "Common options are production, quality assurance, quality control, research and development, regulatory affairs, marketing and product management, supply chain, hospital or community pharmacy, government posts, research and teaching."),
          ("Do I need an M.Pharm?", "Not for every job. It is useful for research, teaching and some specialised roles. Check the requirements in the job circulars you are aiming for."),
          ("Which pharmacy career is best?", "There is no single best choice. It depends on your interests, strengths and the openings available when you apply.")],
    related=REL_EN,
)
BN = dict(
    title="বাংলাদেশে ফার্মেসি ক্যারিয়ার: B.Pharm-এর পর কোথায় যাবেন",
    h1="বাংলাদেশে ফার্মেসি ক্যারিয়ার: B.Pharm আপনাকে কোথায় নিয়ে যেতে পারে",
    description="B.Pharm-এর পর ক্যারিয়ার: ফার্মাসিস্ট রেজিস্ট্রেশন, ওষুধ শিল্প, হাসপাতাল, রেগুলেটরি, গবেষণা ও উচ্চশিক্ষা, নির্ভরযোগ্য সূত্রসহ।",
    keywords="বাংলাদেশে ফার্মেসি ক্যারিয়ার, B.Pharm এর পর চাকরি, ফার্মাসিস্ট রেজিস্ট্রেশন, ফার্মেসি কাউন্সিল অব বাংলাদেশ, হাসপাতাল ফার্মাসিস্ট",
    eyebrow="ফার্মেসি ক্যারিয়ার",
    about=["Pharmacy career", "Pharmacist registration"],
    lead="ফার্মেসি ডিগ্রি একটি নয়, কয়েকটি পথ খুলে দেয়। প্রধান পথগুলো কী, কোথায় কী কাজ, আর বেছে নেওয়ার আগে কী যাচাই করবেন, তা এখানে সহজভাবে দেওয়া হলো।",
    quick="স্বীকৃত ফার্মেসি ডিগ্রির পর ফার্মাসিস্ট হিসেবে রেজিস্ট্রেশন করে ওষুধ শিল্প, হাসপাতাল বা কমিউনিটি ফার্মেসি, ওষুধ নিয়ন্ত্রণ, গবেষণা বা শিক্ষকতায় কাজ করা যায়।",
    cover_alt="বাংলাদেশে B.Pharm গ্র্যাজুয়েটের পাঁচটি ক্যারিয়ার পথ: শিল্প, হাসপাতাল, রেগুলেটরি, গবেষণা ও উচ্চশিক্ষা",
    cover_caption="B.Pharm-এর পর পাঁচটি প্রধান পথ।",
    sections=[
        dict(h2="প্রথম ধাপ: ফার্মাসিস্ট রেজিস্ট্রেশন", html="""<p>Pharmacy Ordinance, 1976 অনুযায়ী ফার্মেসি কাউন্সিল অব বাংলাদেশ (PCB) ফার্মাসিস্টদের রেজিস্টার রাখে। এই আইনে বলা আছে, রেজিস্টার্ড ফার্মাসিস্ট না হলে কেউ ফার্মাসিস্ট হিসেবে প্র্যাকটিস করতে পারবেন না।</p>
<p>কাউন্সিল-স্বীকৃত ফার্মেসি ডিগ্রিধারীরা <strong>Register A</strong>-তে অন্তর্ভুক্ত হওয়ার যোগ্য। ডিপ্লোমাধারী এবং অনুমোদিত ফার্মেসি পরীক্ষায় উত্তীর্ণরা Register B-তে।</p>
<p>নিয়ম পরে বদলাতে পারে। আবেদনের আগে PCB থেকে বর্তমান কাগজপত্র, ফি ও নবায়নের নিয়ম জেনে নিন, এবং আপনার বিশ্ববিদ্যালয়ের প্রোগ্রাম স্বীকৃত কি না যাচাই করুন।</p>""",
             figs=[("pharmacy-careers-registration-steps", "তিনটি ধাপ: স্বীকৃত ফার্মেসি ডিগ্রি, ফার্মেসি কাউন্সিলে আবেদন, রেজিস্টার্ড ফার্মাসিস্ট", "ডিগ্রি থেকে রেজিস্ট্রেশন।")]),
        dict(h2="১. ওষুধ শিল্প", html="""<p>ওষুধ কোম্পানি ফার্মেসি গ্র্যাজুয়েটদের বড় কর্মক্ষেত্র। সাধারণ বিভাগগুলো:</p>
<ul><li><strong>প্রোডাকশন ও প্রোডাকশন প্ল্যানিং:</strong> <a href="/blog/good-manufacturing-practices-pharmaceutical-quality-bangla/">GMP</a> মেনে ব্যাচে ওষুধ তৈরি।</li>
<li><strong>Quality Assurance ও Quality Control:</strong> প্রক্রিয়ায় মান নিশ্চিত করা ও পণ্য পরীক্ষা। পড়ুন <a href="/blog/quality-assurance-vs-quality-control-pharmaceuticals-bangla/">QA বনাম QC</a>।</li>
<li><strong>গবেষণা ও উন্নয়ন (R&amp;D):</strong> ফর্মুলেশন ও অ্যানালিটিক্যাল পদ্ধতির কাজ।</li>
<li><strong>রেগুলেটরি অ্যাফেয়ার্স:</strong> রেজিস্ট্রেশনের নথি তৈরি ও নিয়ম মেনে চলা।</li>
<li><strong>মার্কেটিং, প্রোডাক্ট ম্যানেজমেন্ট ও সেলস:</strong> ওষুধের জ্ঞান ও নৈতিক যোগাযোগ। পড়ুন <a href="/blog/pharmaceutical-product-management-bangladesh-bangla/">প্রোডাক্ট ম্যানেজমেন্ট</a>।</li>
<li><strong>সাপ্লাই চেইন ও ইনভেন্টরি:</strong> সঠিক পণ্য ভালো অবস্থায় সঠিক জায়গায় পৌঁছানো।</li></ul>"""),
        dict(h2="২. হাসপাতাল ও কমিউনিটি ফার্মেসি", html="""<p>হাসপাতাল ফার্মাসিস্ট ওষুধের নিরাপদ সরবরাহ ও ব্যবহারে সাহায্য করেন: প্রেসক্রিপশন যাচাই, রোগীকে পরামর্শ, <a href="/blog/drug-interactions-explained-bangla/">ড্রাগ ইন্টারঅ্যাকশন</a> খেয়াল করা ও স্টক ব্যবস্থাপনা। কমিউনিটি ও মডেল ফার্মেসিতেও একই যত্ন দরকার।</p>
<p>সরকারি হাসপাতালে গ্র্যাজুয়েট ফার্মাসিস্ট নিয়োগ ধীরগতিতে হয়েছে। ২০২০ সালের সেপ্টেম্বরে Dhaka Tribune জানায়, স্বাস্থ্য মন্ত্রণালয় শূন্য পদ পূরণে ফার্মেসি কাউন্সিলকে ব্যবস্থা নিতে বলেছিল, এবং আগের নির্দেশনা বাস্তবায়িত হয়নি। প্রতিবেদনটি কয়েক বছর আগের, তাই বর্তমান অবস্থা জানতে সর্বশেষ সরকারি নিয়োগ বিজ্ঞপ্তি দেখুন।</p>"""),
        dict(h2="৩. ওষুধ নিয়ন্ত্রণ ও সরকারি চাকরি", html="""<p>ঔষধ প্রশাসন অধিদপ্তর (DGDA) ওষুধের মান, কার্যকারিতা ও নিরাপত্তার দায়িত্বে। ড্রাগ লাইসেন্স ও ওষুধ প্রতিষ্ঠান পরিদর্শনও তাদের কাজ। এই পথে আগ্রহ থাকলে ঔষধ ও কসমেটিকস আইন, ২০২৩ পড়ুন।</p>
<p>ইস্ট ওয়েস্ট ইউনিভার্সিটির ফার্মেসি বিভাগের তালিকায় ফার্মেসি কাউন্সিল ও BCSIR-ও ফার্মেসি গ্র্যাজুয়েট নিয়োগ দেয় এমন সরকারি প্রতিষ্ঠান। পদ, যোগ্যতা ও পরীক্ষা প্রতিটি বিজ্ঞপ্তি অনুযায়ী ভিন্ন।</p>"""),
        dict(h2="৪. গবেষণা, শিক্ষকতা ও উচ্চশিক্ষা", html="""<p>প্রশ্ন খুঁজতে ও লিখতে ভালো লাগলে গবেষণা বা বিশ্ববিদ্যালয়ে শিক্ষকতা বেছে নিতে পারেন। সাধারণত মাস্টার্স লাগে, আর অনেক একাডেমিক ক্যারিয়ারে PhD। কেউ কেউ বিদেশে পড়তে যান।</p>
<p>আগ্রহের বিষয় হতে পারে <a href="/blog/clinical-trial-phases-explained-bangla/">ক্লিনিক্যাল ট্রায়াল</a>, <a href="/blog/pharmacovigilance-drug-safety-after-approval-bangla/">ফার্মাকোভিজিল্যান্স</a> (ওষুধের নিরাপত্তা পর্যবেক্ষণ) এবং <a href="/blog/bioequivalence-studies-how-generic-medicines-compared-bangla/">বায়োইকুইভ্যালেন্স স্টাডি</a>।</p>"""),
        dict(h2="নিজের পথ কীভাবে বেছে নেবেন", html="""<p>এগুলো বাস্তব পরামর্শ, বাধ্যতামূলক নিয়ম নয়:</p>
<ol><li>ভাবুন কোনটা বেশি ভালো লাগে: ল্যাবের কাজ, রোগী, নিয়ম ও নথি, যোগাযোগ, নাকি গবেষণা।</li>
<li>সিদ্ধান্তের আগে শিল্প বা হাসপাতালে ইন্টার্নশিপ করুন।</li>
<li>ওই কাজ করছেন এমন দুই-তিনজনের সাথে কথা বলুন।</li>
<li>আসল নিয়োগ বিজ্ঞপ্তি পড়ে বারবার চাওয়া দক্ষতাগুলো লিখে রাখুন।</li>
<li>পরিষ্কার লেখা, স্প্রেডশিট ও প্রেজেন্টেশন দক্ষতা বাড়ান।</li></ol>"""),
        dict(h2="মূল কথা", html="""<ul><li>প্র্যাকটিসের আগে ফার্মেসি কাউন্সিলে রেজিস্ট্রেশন করুন।</li>
<li>ওষুধ শিল্পে প্রোডাকশন থেকে প্রোডাক্ট ম্যানেজমেন্ট পর্যন্ত নানা কাজ আছে।</li>
<li>হাসপাতাল ফার্মেসি গুরুত্বপূর্ণ, তবে সরকারি নিয়োগের সর্বশেষ অবস্থা যাচাই করুন।</li>
<li>নিয়ন্ত্রণ, গবেষণা ও শিক্ষকতাও খোলা, অনেক সময় বাড়তি পড়াশোনা বা পরীক্ষা লাগে।</li></ul>""",
             figs=[("pharmacy-careers-key-takeaways", "মূল কথা: আগে রেজিস্ট্রেশন, তারপর পথ খোঁজা এবং বর্তমান নিয়ম যাচাই", "আগে রেজিস্ট্রেশন, তারপর যাচাই করে পথ বেছে নিন।")]),
    ],
    faqs=[("বাংলাদেশে ফার্মাসিস্ট হিসেবে কাজ করতে শুধু B.Pharm ডিগ্রিই কি যথেষ্ট?", "ডিগ্রিই শেষ ধাপ নয়। Pharmacy Ordinance, 1976 অনুযায়ী প্র্যাকটিস করতে রেজিস্টার্ড ফার্মাসিস্ট হতে হয়। কাউন্সিল-স্বীকৃত ডিগ্রিধারী Register A-র যোগ্য।"),
          ("B.Pharm-এর পর কী কী চাকরি করা যায়?", "প্রোডাকশন, QA, QC, গবেষণা ও উন্নয়ন, রেগুলেটরি অ্যাফেয়ার্স, মার্কেটিং ও প্রোডাক্ট ম্যানেজমেন্ট, সাপ্লাই চেইন, হাসপাতাল বা কমিউনিটি ফার্মেসি, সরকারি পদ, গবেষণা ও শিক্ষকতা।"),
          ("M.Pharm কি জরুরি?", "সব চাকরির জন্য নয়। গবেষণা, শিক্ষকতা ও কিছু বিশেষায়িত কাজে সাহায্য করে। আপনার লক্ষ্যের চাকরির বিজ্ঞপ্তি দেখে নিন।"),
          ("কোন ফার্মেসি ক্যারিয়ার সবচেয়ে ভালো?", "সবার জন্য একটি সেরা পথ নেই। আপনার আগ্রহ, দক্ষতা ও সে সময়ের সুযোগের ওপর নির্ভর করে।")],
    related=REL_BN,
)
