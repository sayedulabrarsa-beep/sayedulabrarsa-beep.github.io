SLUG = "onset-peak-duration-of-drug-action"
DATE = "2026-11-28"
IMGDIR = "onset-peak-duration"
PREFIX = "onset-peak-duration"
COVER = "onset-peak-duration-cover"
HUB = "/blog/how-medicines-work-in-the-body-series/"
REFS = [
 ("Open RN. Nursing Pharmacology, 1.9 Examining Effect (onset, peak and duration)", "https://opentextbc.ca/nursingpharmacology/chapter/1-9-examining-effect/"),
 ("Open RN. Nursing Pharmacology, 1.10 Medication Safety (therapeutic window)", "https://opentextbooks.uregina.ca/pharmacology/?p=48"),
 ("StatPearls. ED50 (therapeutic index)", "https://www.statpearls.com/point-of-care/20894"),
 ("StatPearls. Drug Bioavailability. NCBI Bookshelf", "https://www.ncbi.nlm.nih.gov/books/NBK557852/"),
 ("MSD Manual Consumer Version. Drug Administration", "https://www.msdmanuals.com/home/drugs/administration-and-kinetics-of-drugs/drug-administration"),
 ("MSD Manual Professional Edition. Drug Absorption", "https://www.msdmanuals.com/professional/clinical-pharmacology/pharmacokinetics/drug-absorption"),
 ("NHS. Antidepressants", "https://www.nhs.uk/mental-health/talking-therapies-medicine-treatments/medicines-and-psychiatry/ssri-antidepressants/"),
 ("NHS Specialist Pharmacy Service. Advising on missed or delayed doses of medicines", "https://www.sps.nhs.uk/articles/what-should-people-do-if-they-miss-a-dose-of-their-medicine/"),
]
EN = dict(
 title="Onset, Peak and Duration of Drug Action Explained",
 h1="Onset, Peak and Duration: When Does a Medicine Start and Stop Working?",
 description="Onset of action, peak effect and duration of action in simple words, with the therapeutic window and why you should not double a slow dose.",
 keywords="onset of action, peak effect, duration of action, therapeutic window, concentration-time curve",
 eyebrow="PHARMA BLOG · PHARMACOLOGY · 6 MIN READ",
 lead="How to read the time curve of a medicine: when it starts working, when it is strongest, how long it lasts, and why a slow start is not a reason to take more.",
 cover_alt="Onset, peak and duration cover: a clock and a capsule with a glowing curve rising and falling behind them, and the title When a medicine starts and stops.",
 cover_caption="Onset, Peak and Duration: When Does a Medicine Start and Stop Working? · A simple pharmacology explainer",
 quick="Onset is when a medicine first starts to produce its intended effect. Peak effect is when that effect is greatest. This is not necessarily the same as the peak blood concentration (Cmax), which is measured at Tmax. Duration is how long the intended effect lasts.",
 sections=[
  dict(h2="1. Three simple words", html="<ul><li><strong>Onset of action:</strong> the time when the medicine first begins to take effect.</li><li><strong>Peak effect:</strong> the time when the medicine produces its greatest intended effect. Do not confuse this with <em>Cmax</em>, the highest measured plasma concentration, or <em>Tmax</em>, the time it occurs. Peak effect and peak concentration do not always happen at the same time.</li><li><strong>Duration of action:</strong> the length of time the medicine produces its desired effect.</li></ul>"),
  dict(h2="2. Reading the concentration–time curve", html="<p>If you measure the drug concentration in plasma after a dose and plot it against time, you get a concentration–time curve. It rises as the drug is absorbed, reaches its maximum concentration (<strong>Cmax</strong>) at <strong>Tmax</strong>, and then falls as the body distributes and eliminates the drug (see <a href=\"/blog/drug-half-life-explained/\">Drug Half-Life</a>). This curve shows concentration, not the medicine's clinical effect; the time of peak effect may differ.</p><p>Two lines help explain the curve. Below the <strong>minimum effective level</strong>, the medicine is not doing enough. Above the <strong>toxic level</strong>, harmful effects become more likely. The space between them is the <strong>therapeutic window</strong>. For medicines where a clinically useful plasma concentration range is established, the curve can show when measured concentration enters or leaves that range. This may help interpret exposure, but it does not directly establish clinical onset or duration; those depend on the medicine's pharmacodynamic effect and the response being measured.</p>",
       fig=("onset-peak-duration-therapeutic-window-curve", "Illustrative plasma concentration–time curve with a shaded therapeutic window between a minimum effective concentration and a level where toxicity becomes more likely. It marks Cmax at the highest measured plasma concentration and shows time spent within the illustrative concentration range. It does not directly show clinical onset, peak effect or duration.", "Illustrative concentration–time curve: Cmax and time within an example concentration range.")),
  dict(h2="3. Narrow and wide windows", html="<p>Some medicines have a wide gap between the effective level and the toxic level. Others have a narrow gap, so a small change in the level matters. Pharmacists use the <strong>therapeutic index</strong> to describe this safety margin. StatPearls names warfarin, lithium and theophylline as examples of medicines with a narrow therapeutic index; they need close monitoring by the treating team.</p>"),
  dict(h2="4. Why some medicines act in minutes and others in weeks", html="<p><strong>Route matters.</strong> A medicine given into a vein is delivered straight into the blood and acts faster than by other routes (MSD Manual). A medicine placed under the tongue can also act quickly; StatPearls describes sublingual nitroglycerin acting in about 2 minutes, with a short duration.</p><p><strong>Form matters.</strong> Slow-release (SR, ER or CR) tablets are designed to release the drug over a longer time, reduce how often you take it, and limit ups and downs in the blood level. The trade-off is that they are not meant for a quick effect.</p><p><strong>The medicine's job matters.</strong> Some medicines work only after the body slowly adapts. The NHS says antidepressants usually take 1 to 2 weeks to start having an effect and can take up to 8 weeks to work fully. A slow start does not always mean the medicine is not working.</p>",
       fig=("onset-iv-tablet-slow-release-comparison", "Illustrative curves comparing an IV injection that peaks immediately, an ordinary tablet that rises to a peak within a short time, and a slow-release tablet that rises slowly and stays flatter for longer.", "Route and form change how fast and how long a medicine works (illustrative).")),
  dict(h2="5. Why you should not double a dose when it feels slow", html="<p>If a medicine seems slow, it is tempting to take another tablet. This can push the level above the window. The NHS Specialist Pharmacy Service advises: never take a double dose to make up for a forgotten dose unless a prescriber has told you to, because doses taken too close together can increase the risk of side effects.</p><p>If a medicine does not seem to work, or wears off too early, talk to your doctor or pharmacist. They may change the timing, the form or the medicine itself.</p>",
       fig=("why-not-double-a-dose-curve", "Illustrative chart: a dose taken as directed stays within the therapeutic window, while extra doses taken early push the drug level above the toxic level line.", "Extra doses taken early can push the level too high (illustrative).")),
  dict(h2="6. Key takeaways", html="<p>Onset, peak and duration describe the timing of a medicine's effect. They depend on the route, the form, the half-life and the way the medicine works.</p>",
       fig=("onset-peak-duration-key-takeaways", "Onset, peak and duration key takeaways card listing five points: onset, peak, duration, route and form change timing, and do not double a dose.", "Drug timing in five points.")),
 ],
 takeaways=["Onset is when the intended effect begins; peak effect is when it is greatest; duration is how long it lasts. Cmax and Tmax describe peak plasma concentration, not necessarily peak effect.", "For some medicines, measured concentration within an established therapeutic range can support treatment decisions. The relationship between concentration and clinical benefit varies by medicine; the curve alone does not prove whether or how well a person is responding.", "IV and under-the-tongue routes act fast; slow-release tablets act longer.", "Some medicines, such as antidepressants, need weeks for full effect.", "Never double a dose because it feels slow; ask your doctor or pharmacist."],
 faqs=[
  ("What is the difference between onset and peak effect?", "Onset is when the intended effect first begins. Peak effect is when that effect is greatest. It is different from Cmax (the highest measured plasma concentration) and Tmax (the time Cmax occurs); peak effect and peak concentration do not always coincide."),
  ("What is the therapeutic window?", "For medicines with an established therapeutic range, it is the range of concentrations expected to provide benefit while keeping the risk of toxicity acceptable. The range is medicine-specific and does not mean every concentration within it produces the same response or is risk-free."),
  ("Why does my medicine take so long to work?", "It can depend on the route, the dosage form, how long the medicine takes to build up, and how it works. Some medicines, like antidepressants, can take several weeks for their full effect. Ask your pharmacist what to expect."),
  ("Can I take an extra tablet if the first one has not worked yet?", "Do not take an extra dose on your own. Doses taken too close together can raise the risk of side effects. Follow the label or ask your doctor or pharmacist."),
  ("Does a slow-release tablet work faster if I crush it?", "Do not crush or chew slow-release tablets unless the leaflet or your pharmacist says it is safe. Crushing can release the whole dose at once."),
 ],
 series=dict(prev=("/blog/bioavailability-explained/", "Bioavailability: How Much Medicine Reaches the Bloodstream?"),
             next=(HUB, "Series hub: How Medicines Work in the Body"),
             hub=(HUB, "How Medicines Work in the Body: the full 7-part series")),
 related=[("/blog/drug-half-life-explained/", "Drug Half-Life: How Long Does a Medicine Stay in the Body?"),
          ("/blog/bioavailability-explained/", "Bioavailability: How Much Medicine Reaches the Bloodstream?"),
          ("/blog/drug-absorption-how-medicine-enters-bloodstream/", "Drug Absorption: How Does Medicine Enter the Bloodstream?"),
          ("/blog/how-do-medicines-work-in-the-body/", "How Do Medicines Work Inside the Human Body?")],
)
BN = dict(
 title="ওষুধ কখন কাজ শুরু করে, কখন থামে? অনসেট, পিক ও ডিউরেশন",
 h1="ওষুধ কখন কাজ শুরু করে, কখন থামে? অনসেট, পিক ও ডিউরেশন সহজ ভাষায়",
 description="ওষুধ কাজ করতে কতক্ষণ লাগে? অনসেট, পিক ও ডিউরেশন সহজ ভাষায়, থেরাপিউটিক উইন্ডো, আর ধীরে কাজ করলে কেন ডোজ দ্বিগুণ করবেন না।",
 keywords="ওষুধ কাজ করতে কতক্ষণ লাগে, onset of action, peak effect, duration of action, থেরাপিউটিক উইন্ডো",
 eyebrow="PHARMA BLOG · ফার্মাকোলজি · ৬ মিনিটে পড়ুন",
 lead="ওষুধের সময়-রেখা কীভাবে পড়বেন: কখন কাজ শুরু হয়, কখন সবচেয়ে বেশি, কতক্ষণ থাকে, আর ধীরে শুরু হলে কেন বেশি খাবেন না।",
 cover_alt="অনসেট, পিক ও ডিউরেশন বিষয়ক কভার: একটি ঘড়ি ও ক্যাপসুলের পেছনে উঠে-নামা আলোর রেখা, শিরোনাম ‘ওষুধ কখন কাজ শুরু করে, কখন থামে’।",
 cover_caption="ওষুধ কখন কাজ শুরু করে, কখন থামে? · ফার্মাকোলজির সহজ ব্যাখ্যা",
 quick="অনসেট হলো ওষুধের কাঙ্ক্ষিত প্রভাব প্রথম শুরু হওয়ার সময়। পিক ইফেক্ট হলো সেই প্রভাব সবচেয়ে বেশি হওয়ার সময়। এটি রক্তরসে ওষুধের সর্বোচ্চ ঘনত্ব (Cmax) বা সেই সময় (Tmax)-এর সঙ্গে সব সময় এক নয়। ডিউরেশন হলো কাঙ্ক্ষিত প্রভাব যতক্ষণ থাকে।",
 sections=[
  dict(h2="১. তিনটি সহজ শব্দ", html="<ul><li><strong>অনসেট (onset of action):</strong> যে সময়ে ওষুধ প্রথম কাজ করতে শুরু করে।</li><li><strong>পিক ইফেক্ট (peak effect):</strong> যে সময়ে ওষুধের কাঙ্ক্ষিত প্রভাব সবচেয়ে বেশি হয়। এটিকে <em>Cmax</em> (রক্তরসে সর্বোচ্চ ঘনত্ব) বা <em>Tmax</em> (Cmax হওয়ার সময়)-এর সঙ্গে গুলিয়ে ফেলবেন না। পিক ইফেক্ট ও সর্বোচ্চ ঘনত্ব সব সময় একই সময়ে নাও ঘটতে পারে।</li><li><strong>ডিউরেশন (duration of action):</strong> ওষুধ যতক্ষণ কাঙ্ক্ষিত কাজ করে, সেই সময়কাল।</li></ul>"),
  dict(h2="২. ঘনত্ব–সময় রেখা কীভাবে পড়বেন", html="<p>একটি ট্যাবলেট খাওয়ার পর রক্তে ওষুধের মাত্রা মেপে সময়ের সাথে আঁকলে একটি রেখা পাওয়া যায়। শোষণের সাথে এটি ওঠে, শিখরে পৌঁছায়, তারপর শরীর ওষুধ সরাতে থাকলে নামে (পড়ুন <a href=\"/blog/drug-half-life-explained-bangla/\">ওষুধের হাফ-লাইফ</a>)।</p><p>দুটি ধারণা বিষয়টি বুঝতে সাহায্য করে। <strong>ন্যূনতম কার্যকর ঘনত্ব</strong> ও <strong>বিষাক্ততার ঝুঁকি বাড়তে পারে এমন ঘনত্ব</strong>—এ দুটির মাঝের পরিসরকে <strong>থেরাপিউটিক উইন্ডো</strong> বলা হয়। যেসব ওষুধের ক্ষেত্রে এমন রক্তরসের ঘনত্ব-পরিসর নির্ধারিত আছে, সেখানে রেখাটি ঘনত্ব কখন ওই পরিসরে ঢুকছে বা বের হচ্ছে তা দেখাতে পারে। তবে এটি সরাসরি clinical onset বা duration দেখায় না; সেগুলো ওষুধের pharmacodynamic effect এবং কোন প্রতিক্রিয়া মাপা হচ্ছে তার ওপর নির্ভর করে।</p>",
       fig=("onset-peak-duration-therapeutic-window-curve", "প্রতীকী রক্তরসের ঘনত্ব–সময় রেখা: একটি উদাহরণমূলক therapeutic concentration range, সর্বোচ্চ পরিমাপ করা ঘনত্বে Cmax এবং ওই ঘনত্ব-পরিসরে থাকার সময় দেখানো হয়েছে। এটি সরাসরি clinical onset, peak effect বা duration দেখায় না।", "প্রতীকী ঘনত্ব–সময় রেখা: Cmax ও উদাহরণমূলক ঘনত্ব-পরিসরে থাকার সময়।")),
  dict(h2="৩. সরু ও চওড়া উইন্ডো", html="<p>কিছু ওষুধে কার্যকর মাত্রা আর বিষাক্ত মাত্রার মাঝে অনেক ফাঁক থাকে। কিছু ওষুধে ফাঁক সরু, তাই মাত্রার সামান্য পরিবর্তনও গুরুত্বপূর্ণ। এই নিরাপত্তার ব্যবধান বোঝাতে ফার্মাসিস্টরা <strong>থেরাপিউটিক ইনডেক্স</strong> ব্যবহার করেন। StatPearls অনুযায়ী warfarin, lithium ও theophylline সরু থেরাপিউটিক ইনডেক্সের ওষুধের উদাহরণ; এগুলোতে চিকিৎসা-দলের নিবিড় পর্যবেক্ষণ লাগে।</p>"),
  dict(h2="৪. কিছু ওষুধ মিনিটে, কিছু সপ্তাহে কাজ করে কেন", html="<p><strong>পথের প্রভাব।</strong> শিরায় দেওয়া ওষুধ সরাসরি রক্তে যায় এবং অন্য পথের চেয়ে দ্রুত কাজ করে (MSD Manual)। জিভের নিচে রাখা ওষুধও দ্রুত কাজ করতে পারে; StatPearls অনুযায়ী sublingual nitroglycerin প্রায় ২ মিনিটে কাজ শুরু করে এবং অল্প সময় থাকে।</p><p><strong>রূপের প্রভাব।</strong> ধীরে-নিঃসৃত (SR, ER বা CR) ট্যাবলেট দীর্ঘ সময় ধরে ওষুধ ছাড়ার জন্য তৈরি, যাতে কম বার খেতে হয় এবং রক্তে মাত্রার ওঠানামা কম হয়। তবে এগুলো দ্রুত প্রভাবের জন্য নয়।</p><p><strong>ওষুধের কাজের ধরন।</strong> কিছু ওষুধ শরীর ধীরে মানিয়ে নেওয়ার পরই কাজ করে। NHS অনুযায়ী অ্যান্টিডিপ্রেস্যান্ট সাধারণত ১–২ সপ্তাহে কাজ শুরু করে এবং পুরো প্রভাব আসতে ৮ সপ্তাহ পর্যন্ত লাগতে পারে। ধীরে শুরু মানেই ওষুধ কাজ করছে না, এমন নয়।</p>",
       fig=("onset-iv-tablet-slow-release-comparison", "প্রতীকী রেখায় তুলনা: IV ইনজেকশন সঙ্গে সঙ্গে শীর্ষে, সাধারণ ট্যাবলেট অল্প সময়ে শীর্ষে ওঠে, আর ধীরে-নিঃসৃত ট্যাবলেট ধীরে ওঠে ও দীর্ঘ সময় সমতল থাকে।", "পথ ও রূপ ঠিক করে ওষুধ কত দ্রুত ও কতক্ষণ কাজ করবে (প্রতীকী)।")),
  dict(h2="৫. ধীরে কাজ করলে কেন ডোজ দ্বিগুণ করবেন না", html="<p>ওষুধ ধীরে কাজ করছে মনে হলে আরেকটি ট্যাবলেট খেতে ইচ্ছে হতে পারে। এতে মাত্রা উইন্ডোর ওপরে উঠে যেতে পারে। NHS Specialist Pharmacy Service-এর পরামর্শ: চিকিৎসক না বললে ভুলে যাওয়া ডোজ পূরণ করতে কখনো দ্বিগুণ ডোজ নেবেন না, কারণ খুব কাছাকাছি ডোজ নিলে পার্শ্বপ্রতিক্রিয়ার ঝুঁকি বাড়ে।</p><p>ওষুধ কাজ না করলে বা আগেভাগে প্রভাব শেষ হয়ে গেলে চিকিৎসক বা ফার্মাসিস্টের সাথে কথা বলুন। তাঁরা সময়, রূপ বা ওষুধটিই বদলাতে পারেন।</p>",
       fig=("why-not-double-a-dose-curve", "প্রতীকী চার্ট: নির্দেশিত ডোজে মাত্রা থেরাপিউটিক উইন্ডোর ভেতরে থাকে, আর আগেভাগে বাড়তি ডোজ নিলে মাত্রা বিষাক্ত মাত্রার রেখার ওপরে উঠে যায়।", "আগেভাগে বাড়তি ডোজ মাত্রাকে বেশি উঁচুতে তুলতে পারে (প্রতীকী)।")),
  dict(h2="৬. মূল কথা", html="<p>অনসেট, পিক ও ডিউরেশন বলে ওষুধের প্রভাবের সময়। এগুলো নির্ভর করে পথ, রূপ, হাফ-লাইফ ও ওষুধের কাজের ধরনের ওপর।</p>",
       fig=("onset-peak-duration-key-takeaways", "অনসেট, পিক ও ডিউরেশনের মূল কথা কার্ডে পাঁচটি পয়েন্ট: শুরু, সর্বোচ্চ, স্থায়িত্ব, পথ ও রূপ সময় বদলায়, এবং দ্বিগুণ ডোজ নয়।", "পাঁচ কথায় ওষুধের সময়।")),
 ],
 takeaways=["অনসেট হলো কাঙ্ক্ষিত প্রভাব শুরুর সময়; পিক ইফেক্ট হলো প্রভাব সবচেয়ে বেশি হওয়ার সময়; ডিউরেশন হলো প্রভাব কতক্ষণ থাকে। Cmax ও Tmax রক্তরসে সর্বোচ্চ ঘনত্ব বোঝায়, পিক ইফেক্ট নয়।", "কিছু ওষুধের ক্ষেত্রে নির্ধারিত therapeutic range-এর মধ্যে ঘনত্ব থাকা চিকিৎসার সিদ্ধান্তে সহায়তা করতে পারে। তবে ঘনত্ব ও clinical benefit-এর সম্পর্ক ওষুধভেদে আলাদা; শুধু রেখা দেখে রোগীর সাড়া নিশ্চিত বলা যায় না।", "IV ও জিভের নিচের পথ দ্রুত কাজ করে; ধীরে-নিঃসৃত ট্যাবলেট বেশি সময় কাজ করে।", "অ্যান্টিডিপ্রেস্যান্টের মতো কিছু ওষুধের পুরো প্রভাবে কয়েক সপ্তাহ লাগে।", "ধীরে কাজ করছে বলে কখনো ডোজ দ্বিগুণ করবেন না; চিকিৎসক বা ফার্মাসিস্টকে জিজ্ঞেস করুন।"],
 faqs=[
  ("অনসেট ও পিক ইফেক্টের পার্থক্য কী?", "অনসেট হলো কাঙ্ক্ষিত প্রভাব প্রথম শুরু হওয়ার সময়। পিক ইফেক্ট হলো প্রভাব সবচেয়ে বেশি হওয়ার সময়। Cmax হলো রক্তরসে সর্বোচ্চ ঘনত্ব এবং Tmax হলো সেই ঘনত্বে পৌঁছানোর সময়; পিক ইফেক্ট ও সর্বোচ্চ ঘনত্ব সব সময় একই সময়ে ঘটে না।"),
  ("থেরাপিউটিক উইন্ডো কী?", "যেসব ওষুধের নির্ধারিত therapeutic range আছে, সেগুলোর ক্ষেত্রে এটি এমন ঘনত্বের পরিসর যেখানে উপকার পাওয়ার সম্ভাবনা থাকে এবং বিষাক্ততার ঝুঁকি গ্রহণযোগ্য রাখার চেষ্টা করা হয়। এই পরিসর ওষুধভেদে আলাদা; এর প্রতিটি ঘনত্বে একই রকম সাড়া পাওয়া যায় বা কোনো ঝুঁকি থাকে না—এমন নয়।"),
  ("আমার ওষুধ কাজ করতে এত সময় লাগছে কেন?", "এটি নির্ভর করতে পারে পথ, ডোজেজ ফর্ম, ওষুধ জমে উঠতে কত সময় লাগে এবং ওষুধের কাজের ধরনের ওপর। অ্যান্টিডিপ্রেস্যান্টের মতো কিছু ওষুধের পুরো প্রভাবে কয়েক সপ্তাহ লাগতে পারে। কী আশা করবেন, ফার্মাসিস্টকে জিজ্ঞেস করুন।"),
  ("প্রথম ট্যাবলেট কাজ না করলে কি আরেকটি খেতে পারি?", "নিজে থেকে বাড়তি ডোজ নেবেন না। খুব কাছাকাছি ডোজ নিলে পার্শ্বপ্রতিক্রিয়ার ঝুঁকি বাড়ে। লেবেল মেনে চলুন বা চিকিৎসক কিংবা ফার্মাসিস্টকে জিজ্ঞেস করুন।"),
  ("ধীরে-নিঃসৃত ট্যাবলেট গুঁড়ো করলে কি দ্রুত কাজ করে?", "লিফলেট বা ফার্মাসিস্ট নিরাপদ না বললে ধীরে-নিঃসৃত ট্যাবলেট গুঁড়ো করবেন না বা চিবাবেন না। গুঁড়ো করলে পুরো ডোজ একসাথে বেরিয়ে যেতে পারে।"),
 ],
 series=dict(prev=("/blog/bioavailability-explained-bangla/", "বায়োঅ্যাভেইলেবিলিটি: ওষুধের কতটুকু রক্তে পৌঁছায়?"),
             next=(HUB.rstrip("/") + "-bangla/", "সিরিজ হাব: শরীরে ওষুধ কীভাবে কাজ করে"),
             hub=(HUB.rstrip("/") + "-bangla/", "শরীরে ওষুধ কীভাবে কাজ করে: পুরো ৭ পর্বের সিরিজ")),
 related=[("/blog/drug-half-life-explained-bangla/", "ওষুধের হাফ-লাইফ: একটি ওষুধ শরীরে কতক্ষণ থাকে?"),
          ("/blog/bioavailability-explained-bangla/", "বায়োঅ্যাভেইলেবিলিটি: ওষুধের কতটুকু রক্তে পৌঁছায়?"),
          ("/blog/drug-absorption-how-medicine-enters-bloodstream-bangla/", "ওষুধের শোষণ: ওষুধ কীভাবে রক্তে প্রবেশ করে?"),
          ("/blog/how-do-medicines-work-in-the-body-bangla/", "ওষুধ শরীরে কীভাবে কাজ করে?")],
)

# ---- Image + SEO layer (24 Nov): the user's 3 AI pictures so far (window, routes, weeks), descriptive alt text ----
EN_FIG = {
 "window": ("therapeutic-window-capsule-safe-range", "A teal and white capsule glowing inside a curved gauge, labelled Inside the window: effective and safe, illustrating the therapeutic window between too low and too high a drug level.", "Therapeutic window: not too low, not too high."),
 "routes": ("routes-of-administration-injection-tablet-slow-release", "A tray with an injection vial, an IV line, a tablet and a slow-release capsule, each labelled, showing how the route of administration and dosage form change onset and duration of drug action.", "Injection, IV line, tablet and slow-release capsule: route and form change how fast and how long a medicine works."),
 "weeks": ("medicine-full-effect-takes-weeks-pill-organizer", "A weekly pill organizer beside a desk calendar and a glass of water, labelled Same time, every day, showing that some medicines need weeks of regular use for their full effect.", "Some medicines, such as antidepressants, need weeks of regular use for their full effect."),
}
BN_FIG = {
 "window": ("therapeutic-window-capsule-safe-range", "বাঁকা গেজের ভেতরে আলোকিত সবুজ-সাদা ক্যাপসুল; লেখা ‘উইন্ডোর ভেতরে: কার্যকর ও নিরাপদ’—খুব কম ও খুব বেশি মাত্রার মাঝের থেরাপিউটিক উইন্ডো।", "থেরাপিউটিক উইন্ডো: কমও নয়, বেশিও নয়।"),
 "routes": ("routes-of-administration-injection-tablet-slow-release", "ট্রেতে ইনজেকশনের ভায়াল, IV লাইন, ট্যাবলেট ও ধীরে-নিঃসৃত ক্যাপসুল, প্রতিটির নাম লেখা—প্রয়োগের পথ ও ওষুধের রূপ কীভাবে কাজ শুরুর সময় ও স্থায়িত্ব বদলায়।", "ইনজেকশন, IV লাইন, ট্যাবলেট ও ধীরে-নিঃসৃত ক্যাপসুল: পথ ও রূপ ঠিক করে ওষুধ কত দ্রুত ও কতক্ষণ কাজ করবে।"),
 "weeks": ("medicine-full-effect-takes-weeks-pill-organizer", "ডেস্ক ক্যালেন্ডার ও পানির গ্লাসের পাশে সাপ্তাহিক পিল অর্গানাইজার; লেখা ‘প্রতিদিন একই সময়ে’—কিছু ওষুধের পুরো প্রভাবে কয়েক সপ্তাহ নিয়মিত সেবন লাগে।", "অ্যান্টিডিপ্রেস্যান্টের মতো কিছু ওষুধের পুরো প্রভাবে কয়েক সপ্তাহ নিয়মিত সেবন লাগে।"),
}
def _layer(d, F):
    s = d["sections"]
    s[2]["figs"] = [F["window"]]
    s[3]["figs"] = [F["routes"], s[3].pop("fig"), F["weeks"]]
_layer(EN, EN_FIG); _layer(BN, BN_FIG)
EN.update(
 keywords="onset of action, peak effect, duration of action, onset peak duration, therapeutic window, concentration-time curve, how long does a medicine take to work, routes of administration, do not double a dose",
 about=["Onset of action", "Duration of action", "Therapeutic window", "Pharmacokinetics"])
BN.update(
 keywords="ওষুধ কাজ করতে কতক্ষণ লাগে, অনসেট পিক ডিউরেশন, onset of action, ওষুধের কাজের স্থায়িত্ব, থেরাপিউটিক উইন্ডো, দ্বিগুণ ডোজ নয়",
 about=["ওষুধের কাজ শুরুর সময়", "ওষুধের কাজের স্থায়িত্ব", "থেরাপিউটিক উইন্ডো", "ফার্মাকোকাইনেটিক্স"])

# ---- 24 Nov (later): the user's remaining pictures ON-1 cover, ON-2 time curve, ON-6 don't double, ON-7 key takeaways ----
EN_FIG.update({
 "curvephoto": ("onset-of-action-time-to-effect-stopwatch-tablet", "A stopwatch, a glass of water and a white tablet with a glowing arc of light, labelled Dose taken and Onset → peak → duration, showing that onset of action, peak and duration are timed from the dose.", "Onset, peak and duration are all measured from the moment you take the dose."),
 "doublephoto": ("do-not-double-a-dose-tablets-alarm-clock", "A hand reaching for a second tablet beside a glass of water and an alarm clock, labelled Wait for the next dose time, warning not to double a dose when a medicine seems slow.", "Never double a dose unless your prescriber tells you to."),
 "takeaways": ("onset-peak-duration-key-takeaways", "Onset, peak and duration key takeaways beside an hourglass and a teal and white capsule: onset, peak, duration, route and form, and do not double a dose.", "Drug timing in five points."),
})
BN_FIG.update({
 "curvephoto": ("onset-of-action-time-to-effect-stopwatch-tablet", "স্টপওয়াচ, পানির গ্লাস ও সাদা ট্যাবলেটের পাশে আলোর বৃত্ত; লেখা ‘ডোজ নেওয়া হলো’ ও ‘শুরু → সর্বোচ্চ → স্থায়িত্ব’—ওষুধের কাজ শুরু, সর্বোচ্চ ও স্থায়িত্ব মাপা হয় ডোজ থেকে।", "ওষুধ খাওয়ার মুহূর্ত থেকেই শুরু, সর্বোচ্চ ও স্থায়িত্ব মাপা হয়।"),
 "doublephoto": ("do-not-double-a-dose-tablets-alarm-clock", "পানির গ্লাস ও অ্যালার্ম ঘড়ির পাশে দ্বিতীয় ট্যাবলেটের দিকে হাত; লেখা ‘পরের ডোজের সময় পর্যন্ত অপেক্ষা’—ওষুধ ধীরে কাজ করলেও ডোজ দ্বিগুণ না করার সতর্কতা।", "চিকিৎসক না বললে কখনো ডোজ দ্বিগুণ করবেন না।"),
 "takeaways": ("onset-peak-duration-key-takeaways", "বালুঘড়ি ও সবুজ-সাদা ক্যাপসুলের পাশে ওষুধের সময়ের পাঁচটি মূল কথা: শুরু, সর্বোচ্চ, স্থায়িত্ব, পথ ও রূপ, এবং দ্বিগুণ ডোজ নয়।", "পাঁচ কথায় ওষুধের সময়।"),
})
def _layer2(d, F):
    s = d["sections"]
    s[1]["figs"] = [F["curvephoto"]] + s[1].get("figs", [s[1].pop("fig")] if s[1].get("fig") else [])
    s[1].pop("fig", None)
    s[4]["figs"] = [F["doublephoto"]] + ([s[4].pop("fig")] if s[4].get("fig") else s[4].get("figs", []))
    s[5].pop("fig", None); s[5]["figs"] = [F["takeaways"]]
_layer2(EN, EN_FIG); _layer2(BN, BN_FIG)
EN.update(cover_alt="Onset, peak and duration explained: a white capsule with a glowing light trail beside a wall clock and a glass of water, and the title When a medicine starts and stops.")
BN.update(cover_alt="অনসেট, পিক ও ডিউরেশন: দেয়ালঘড়ি ও পানির গ্লাসের পাশে আলোর রেখাসহ সাদা ক্যাপসুল, শিরোনাম ‘ওষুধ কখন কাজ শুরু করে, কখন থামে’।")

# ---- 25 Nov: the user's second picture set (9 pictures): new compositions, new alt text, two new figures (form, safety) ----
def _alt(F, key, alt, cap=None):
    n, _a, c = F[key]; F[key] = (n, alt, cap or c)
EN_FIG.update({"form": ("tablet-and-capsule-form-changes-drug-timing", "", ""), "safety": ("medicine-safety-stay-inside-safe-range", "", "")})
BN_FIG.update({"form": ("tablet-and-capsule-form-changes-drug-timing", "", ""), "safety": ("medicine-safety-stay-inside-safe-range", "", "")})
for key, alt, cap in [
 ("curvephoto", "A silver stopwatch with a blank dial beside a glass of water and a white tablet on a linen cloth, with a glowing arc of light above and the labels Dose taken and Onset → peak → duration, showing that the onset of action is timed from the dose.", None),
 ("window", "A white capsule floating between two glowing golden lines inside a translucent stomach outline, labelled Inside the window: effective and safe, illustrating the therapeutic window between a drug level that is too low and one that is too high.", None),
 ("safety", "A glowing glass shield behind a cut-away stomach with a blister pack and tablets in front, under the title Stay inside the safe range, a reminder to take medicines as directed and to ask before changing a dose or its timing.", "Take a medicine as directed and ask before changing the dose or timing."),
 ("routes", "Forms of medicine on a stone tray: an IV drip bag, syrup, a tablet, a capsule, a nasal spray, an inhaler and cream, labelled IV drip: fastest, Syrup, Tablet, Capsule and Inhaler, showing that the route and form of a medicine change its onset and duration of action.", "An IV drip acts fastest; tablets, capsules, syrups and other forms act at their own pace."),
 ("form", "A cut-away stomach with a white tablet and an open capsule spilling small granules on a stone plate, labelled Tablet and Capsule, showing that the dosage form changes how a medicine is released and how fast it acts.", "Tablet and capsule: the dosage form changes the timing of drug release."),
 ("weeks", "A desk calendar with a highlighted row and a glowing arrow beside a glass of water, two tablets and a capsule, labelled Same time, every day, showing that some medicines need weeks of regular use for their full effect.", None),
 ("doublephoto", "A hand holding two white tablets beside a glass of water and an alarm clock with a blank face, labelled Wait for the next dose time, warning not to double a dose when a medicine seems slow.", None),
 ("takeaways", "Onset, peak and duration key takeaways beside a glass hourglass with teal sand and a white capsule: onset, peak, duration, route and form change timing, and do not double a dose.", None)]:
    _alt(EN_FIG, key, alt, cap)
for key, alt, cap in [
 ("curvephoto", "পানির গ্লাস ও সাদা ট্যাবলেটের পাশে ফাঁকা ডায়ালের স্টপওয়াচ, ওপরে আলোর বাঁকা রেখা; লেখা ‘ডোজ নেওয়া হলো’ ও ‘শুরু → সর্বোচ্চ → স্থায়িত্ব’—ওষুধের কাজ শুরুর সময় ডোজ নেওয়ার মুহূর্ত থেকে মাপা হয়।", None),
 ("window", "দুটি আলোকিত সোনালি রেখার মাঝখানে ভাসমান সাদা ক্যাপসুল; লেখা ‘উইন্ডোর ভেতরে: কার্যকর ও নিরাপদ’—খুব কম ও খুব বেশি মাত্রার মাঝের থেরাপিউটিক উইন্ডো বোঝাচ্ছে।", None),
 ("safety", "কাটা পাশ দেখানো পাকস্থলীর পেছনে আলোকিত কাচের ঢাল, সামনে ব্লিস্টার প্যাক ও ট্যাবলেট; শিরোনাম ‘থাকুন নিরাপদ সীমার ভেতরে’—নির্দেশমতো ওষুধ খাওয়া এবং ডোজ বা সময় বদলানোর আগে জিজ্ঞেস করার স্মারক।", "নির্দেশমতো ওষুধ খান; ডোজ বা সময় বদলানোর আগে জিজ্ঞেস করুন।"),
 ("routes", "পাথরের ট্রেতে ওষুধের বিভিন্ন রূপ: IV ড্রিপের ব্যাগ, সিরাপ, ট্যাবলেট, ক্যাপসুল, নাকের স্প্রে, ইনহেলার ও ক্রিম; লেখা ‘IV ড্রিপ: সবচেয়ে দ্রুত’, ‘সিরাপ’, ‘ট্যাবলেট’, ‘ক্যাপসুল’, ‘ইনহেলার’—পথ ও রূপ বদলালে কাজ শুরু ও স্থায়িত্ব বদলায়।", "IV ড্রিপে সবচেয়ে দ্রুত; ট্যাবলেট, ক্যাপসুল, সিরাপ ও অন্য রূপ নিজের গতিতে কাজ করে।"),
 ("form", "কাটা পাশ দেখানো পাকস্থলীর সামনে পাথরের প্লেটে একটি সাদা ট্যাবলেট ও খোলা ক্যাপসুল থেকে ছড়িয়ে পড়া ছোট দানা; লেখা ‘ট্যাবলেট’ ও ‘ক্যাপসুল’—ডোজেজ ফর্ম বদলালে ওষুধ ছাড়ার ধরন ও গতি বদলায়।", "ট্যাবলেট ও ক্যাপসুল: ওষুধের রূপ বদলালে সময়ও বদলায়।"),
 ("weeks", "পানির গ্লাস, দুটি ট্যাবলেট ও একটি ক্যাপসুলের পাশে ডেস্ক ক্যালেন্ডারে একটি সারি চিহ্নিত ও আলোকিত তীর; লেখা ‘প্রতিদিন একই সময়ে’—কিছু ওষুধের পুরো প্রভাবে কয়েক সপ্তাহ নিয়মিত খেতে হয়।", None),
 ("doublephoto", "পানির গ্লাস ও ফাঁকা মুখের অ্যালার্ম ঘড়ির পাশে হাতে দুটি সাদা ট্যাবলেট; লেখা ‘পরের ডোজের সময় পর্যন্ত অপেক্ষা’—ওষুধ ধীরে কাজ করলেও ডোজ দ্বিগুণ না করার সতর্কতা।", None),
 ("takeaways", "বালুঘড়ি ও সাদা ক্যাপসুলের পাশে ওষুধের সময়ের পাঁচটি মূল কথা: শুরু, সর্বোচ্চ, স্থায়িত্ব, পথ ও রূপ সময় বদলায়, এবং দ্বিগুণ ডোজ নয়।", None)]:
    _alt(BN_FIG, key, alt, cap)
def _layer3(d, F):
    s = d["sections"]
    chart = lambda sec, name: next(f for f in s[sec]["figs"] if f[0] == name)
    c1 = chart(1, "onset-peak-duration-therapeutic-window-curve"); c3 = chart(3, "onset-iv-tablet-slow-release-comparison"); c4 = chart(4, "why-not-double-a-dose-curve")
    s[1]["figs"] = [F["curvephoto"], c1]
    s[2]["figs"] = [F["window"], F["safety"]]
    s[3]["figs"] = [F["routes"], F["form"], c3, F["weeks"]]
    s[4]["figs"] = [F["doublephoto"], c4]
    s[5]["figs"] = [F["takeaways"]]
_layer3(EN, EN_FIG); _layer3(BN, BN_FIG)
EN.update(cover_alt="Onset, peak and duration of drug action: a white capsule beside a clock with a blank dial and a glowing curve that rises and falls, with the title When a medicine starts and stops.")
BN.update(cover_alt="অনসেট, পিক ও ডিউরেশন: ফাঁকা ডায়ালের ঘড়ির পাশে সাদা ক্যাপসুল, পেছনে ওঠা-নামা করা আলোর রেখা; শিরোনাম ‘ওষুধ কখন কাজ শুরু করে, কখন থামে’।")
IMGV = "20261125"
