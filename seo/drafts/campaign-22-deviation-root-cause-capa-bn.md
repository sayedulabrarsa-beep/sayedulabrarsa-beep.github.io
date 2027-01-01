# ক্যাম্পেইন ২২ — ফার্মাসিউটিক্যাল ডেভিয়েশন, মূল কারণ বিশ্লেষণ ও CAPA
**সম্পাদকীয় খসড়া | বাংলা | প্রকাশিত নয়**

**প্রস্তাবিত শিরোনাম:** ফার্মাসিউটিক্যাল ডেভিয়েশন, মূল কারণ বিশ্লেষণ ও CAPA: GMP-এর ব্যবহারিক গাইড  
**প্রস্তাবিত স্লাগ:** `pharmaceutical-deviation-root-cause-analysis-capa-bangla`  
**পাঠক:** ফার্মেসি ও ফার্মাসিউটিক্যাল শিক্ষার্থী, QA/QC পেশাজীবী, প্রোডাকশন টিম এবং ওষুধশিল্পে আগ্রহী পাঠক।

## ভূমিকা
ফার্মাসিউটিক্যাল কার্যক্রমে অনুমোদিত নির্দেশনা, প্রতিষ্ঠিত পদ্ধতি, নির্ধারিত specification, process parameter অথবা প্রত্যাশিত অবস্থার বাইরে কোনো ঘটনা ঘটলে তাকে সাধারণভাবে deviation বলা হয়। Dispensing, manufacturing, packaging, laboratory testing, storage, utility কিংবা distribution—বিভিন্ন পর্যায়ে deviation ঘটতে পারে।

Deviation report কেবল একটি ফর্ম পূরণ বা বন্ধ করার বিষয় নয়। এটি pharmaceutical quality system-এর গুরুত্বপূর্ণ অংশ। এর মাধ্যমে কী ঘটেছে, পণ্যের গুণমানে প্রভাব পড়েছে কি না, তাৎক্ষণিকভাবে কী নিয়ন্ত্রণ দরকার এবং একই ঘটনা পুনরায় ঠেকাতে কী ব্যবস্থা নেওয়া উচিত—এসব নির্ধারণ করা হয়। ICH Q10 অনুযায়ী deviation, nonconformance, complaint, recall, audit, inspection finding এবং quality trend থেকে CAPA কার্যক্রম শুরু হতে পারে। তদন্তের গভীরতা ও নথিপত্রের মাত্রা ঝুঁকির সঙ্গে সামঞ্জস্যপূর্ণ হওয়া উচিত।

## ১. Deviation, Nonconformance ও Change-এর পার্থক্য
**Deviation** হলো অনুমোদিত বা প্রত্যাশিত অবস্থার বাইরে অনিয়োজিত বিচ্যুতি। **Nonconformance** হলো নির্দিষ্ট কোনো requirement পূরণ না হওয়া; এটি deviation, test, audit বা inspection-এর মাধ্যমে শনাক্ত হতে পারে। অন্যদিকে **planned change** হলো এমন পরিবর্তন, যা বাস্তবায়নের আগে change control-এর মাধ্যমে মূল্যায়ন ও অনুমোদন করা হয়।

কোনো পরিবর্তন ঘটার পর সেটিকে retroactively approved change হিসেবে দেখানো উচিত নয়। প্রতিষ্ঠানের অনুমোদিত SOP এবং প্রযোজ্য নিয়ন্ত্রক শর্ত অনুযায়ী পরিভাষা ও classification নির্ধারণ করতে হবে।

## ২. ফার্মাসিউটিক্যাল কার্যক্রমে Deviation-এর উদাহরণ
- Production: অনুমোদিত process parameter নির্ধারিত সীমার বাইরে চলে যাওয়া।
- Packaging: অপ্রত্যাশিত mix-up, reconciliation discrepancy অথবা line-clearance সমস্যা।
- QC laboratory: যন্ত্র, পরিবেশ বা পরীক্ষাপদ্ধতির কোনো ঘটনা পরীক্ষার ফলকে প্রভাবিত করতে পারে।
- Warehouse: temperature excursion বা অনুমোদিত storage condition-এর বাইরে চলে যাওয়া।
- Documentation: প্রয়োজনীয় contemporaneous record অসম্পূর্ণ থাকা বা ভুলভাবে entry সংশোধন করা।
- Utility: water, HVAC বা compressed-air system-এর alarm থেকে নিয়ন্ত্রণ হারানোর আশঙ্কা তৈরি হওয়া।

এসব উদাহরণ থেকেই batch-এর চূড়ান্ত সিদ্ধান্ত নেওয়া যায় না। প্রকৃত তথ্য, process knowledge এবং অনুমোদিত procedure অনুযায়ী প্রতিটি ঘটনা মূল্যায়ন করতে হয়।

## ৩. Deviation শনাক্ত হলে প্রথম করণীয়
প্রথম লক্ষ্য হওয়া উচিত মানুষ, পণ্য এবং প্রমাণ সুরক্ষিত রাখা—কাউকে দোষারোপ করা নয়।

১. **পরিস্থিতি নিরাপদ করুন।** অনুমোদিত পদ্ধতি অনুযায়ী প্রয়োজন হলে সংশ্লিষ্ট কার্যক্রম বন্ধ বা isolate করুন।  
২. **সম্ভাব্য প্রভাবিত উপকরণ নিয়ন্ত্রণ করুন।** অনুমোদিত ব্যক্তির মূল্যায়ন না হওয়া পর্যন্ত প্রয়োজন অনুযায়ী segregation বা quarantine করুন।  
৩. **সংশ্লিষ্ট বিভাগকে দ্রুত জানান।** প্রতিষ্ঠানের SOP অনুযায়ী Quality Unit এবং সংশ্লিষ্ট operational owner-কে অবহিত করুন।  
৪. **প্রমাণ সংরক্ষণ করুন।** সংশ্লিষ্ট record, electronic audit trail, sample, equipment data এবং process information অক্ষত রাখুন।  
৫. **সময়মতো বাস্তব তথ্য লিখুন।** কী দেখা গেছে, কোথায় ও কখন ঘটেছে, কে শনাক্ত করেছেন, কোন process বা batch জড়িত এবং তাৎক্ষণিক কী ব্যবস্থা নেওয়া হয়েছে—তা লিখুন।  
৬. **অনুমানকে সত্য হিসেবে লিখবেন না।** পর্যবেক্ষণ ও সম্ভাব্য কারণ আলাদা রাখুন। রেকর্ড backdate, alter বা reconstruct করে ঘটনাকে অন্যভাবে দেখানো যাবে না।

নোটিফিকেশন, containment ও escalation-এর সুনির্দিষ্ট ধাপ প্রতিষ্ঠানের অনুমোদিত SOP-তে থাকতে হবে।

## ৪. Classification ও Risk Assessment
অনেক প্রতিষ্ঠান minor, major ও critical-এর মতো শ্রেণি ব্যবহার করে। তবে সংজ্ঞা ও সীমা প্রতিষ্ঠান এবং SOP অনুযায়ী ভিন্ন হতে পারে। শুধু একটি label দিয়ে প্রকৃত ঝুঁকি বোঝা যায় না। মূল্যায়নে প্রাসঙ্গিকভাবে বিবেচনা করতে হবে:

- পণ্যের identity, strength, quality, purity বা safety-তে সম্ভাব্য প্রভাব।
- Batch বা product ইতিমধ্যে release বা distribute হয়েছে কি না।
- একটি process, একাধিক batch, product, equipment train, site বা supplier জড়িত কি না।
- সমস্যাটি শনাক্ত হওয়ার সম্ভাবনা এবং অশনাক্ত থেকে যাওয়ার ঝুঁকি।
- ঘটনার স্থায়িত্ব, পুনরাবৃত্তি এবং পূর্বের অনুরূপ ঘটনা।
- Data integrity এবং প্রমাণের নির্ভরযোগ্যতা।
- রোগী বা ব্যবহারকারীর সম্ভাব্য ঝুঁকি।

ঝুঁকি অনুযায়ী তদন্তের পরিধি, আনুষ্ঠানিকতা ও documentation নির্ধারণ করা উচিত। প্রয়োজনে Production, Engineering, QC, QA, Supply Chain, Regulatory Affairs এবং অন্যান্য বিশেষজ্ঞকে যুক্ত করতে হবে। Batch disposition বা বাজার-সংক্রান্ত সিদ্ধান্ত অনুমোদিত বিভাগকে প্রযোজ্য স্থানীয় নিয়ম অনুসারে নিতে হবে।

## ৫. Root Cause Analysis: শুধু লক্ষণ নয়, কারণ খুঁজুন
Root Cause Analysis (RCA) হলো প্রমাণভিত্তিক পদ্ধতিতে ঘটনার অন্তর্নিহিত কারণ বা কারণগুলো শনাক্ত করার প্রক্রিয়া। “Operator error” বলা অনেক সময় শুধু তাৎক্ষণিক ঘটনাটি বোঝায়; কিন্তু কেন সিস্টেমে এমন ভুল হওয়ার সুযোগ ছিল, তা ব্যাখ্যা করে না।

### 5 Whys
প্রমাণের ভিত্তিতে ধারাবাহিকভাবে “কেন?” প্রশ্ন করা হয়। এটি চিন্তাকে কাঠামোবদ্ধ করার উপায়; ঠিক পাঁচবার প্রশ্ন করতেই হবে এমন নয়। একাধিক contributing factor থাকলে জোর করে একটি কারণ নির্ধারণ করা উচিত নয়।

### Fishbone বা Ishikawa Diagram
সম্ভাব্য কারণগুলোকে People, Methods, Machines, Materials, Measurement এবং Environment-এর মতো বিভাগে সাজানো হয়। এটি সম্ভাব্য কারণ সংগঠিত করতে সাহায্য করে, কিন্তু নিজে কোনো কারণ প্রমাণ করে না।

### Process Mapping ও Timeline
ঘটনার ধারাবাহিকতা, hand-off, alarm, intervention এবং decision-এর সময়ক্রম তৈরি করা হয়। বাস্তব record-এর সঙ্গে অনুমোদিত process তুলনা করে কোথায় নিয়ন্ত্রণ হারিয়েছে তা খোঁজা হয়।

### Data ও Evidence Review
প্রাসঙ্গিক batch record, equipment log, calibration ও maintenance history, training record, environmental data, audit trail, sample, supplier information এবং আগের deviation পর্যালোচনা করা যেতে পারে। কোন প্রমাণ দরকার তা ঘটনার প্রকৃতির ওপর নির্ভর করে।

বিশ্বাসযোগ্য root-cause conclusion-এ কোন প্রমাণ দেখা হয়েছে, বিকল্প ব্যাখ্যা কীভাবে মূল্যায়ন করা হয়েছে, কারণের সঙ্গে ঘটনার সম্পর্ক কী এবং কোথায় অনিশ্চয়তা রয়ে গেছে—তা স্পষ্ট থাকতে হবে। কারণ নিশ্চিত করা না গেলে অনুমানকে সত্য না দেখিয়ে তদন্তকে inconclusive হিসেবে নথিভুক্ত করুন।

## ৬. Correction, Corrective Action ও Preventive Action
এই তিনটি ধারণা আলাদা:

- **Correction বা তাৎক্ষণিক নিয়ন্ত্রণ:** শনাক্ত সমস্যাটি এখনই সামাল দেয়—যেমন প্রভাবিত উপকরণ আলাদা রাখা বা অনুমোদিত পদ্ধতিতে নিশ্চিত documentation error সংশোধন করা।
- **Corrective Action:** বিদ্যমান সমস্যার প্রতিষ্ঠিত কারণ দূর করে পুনরাবৃত্তির সম্ভাবনা কমায়।
- **Preventive Action:** ঝুঁকি বা trend signal-এর ভিত্তিতে সম্ভাব্য সমস্যা ঘটার আগেই ব্যবস্থা নেয়।

শুধু correction করলে systemic cause থেকে যেতে পারে। আবার প্রতিটি বিচ্ছিন্ন ঘটনার জন্য বড় CAPA দরকার হয় না; সিদ্ধান্তের কারণ ও risk-based rationale নথিভুক্ত করতে হবে।

## ৭. কার্যকর CAPA Plan তৈরি
একটি ব্যবহারযোগ্য CAPA record-এ থাকা উচিত:

১. নিশ্চিত সমস্যা এবং সংশ্লিষ্ট investigation reference।  
২. Root cause এবং তার পক্ষে প্রমাণ।  
৩. Risk ও scope assessment—অন্য batch বা product প্রভাবিত হতে পারে কি না।  
৪. প্রতিটি action, দায়িত্বপ্রাপ্ত ব্যক্তি, deadline এবং প্রয়োজনীয় resource।  
৫. প্রয়োজনীয় document, training, equipment, process বা system change।  
৬. Action থেকে validation, qualification বা regulatory assessment দরকার কি না।  
৭. Approval এবং implementation evidence।  
৮. Effectiveness check-এর পদ্ধতি, review period এবং গ্রহণযোগ্যতার মানদণ্ড।

Action নির্দিষ্ট ও যাচাইযোগ্য হতে হবে। “Operator-কে retrain করা” তখনই উপযুক্ত হতে পারে, যখন প্রমাণিত competency gap ঘটনার কারণের অংশ। কিন্তু দুর্বল process design, অস্পষ্ট instruction, অনুপযুক্ত equipment বা অতিরিক্ত workload থাকলে শুধু training যথেষ্ট নয়।

## ৮. Effectiveness Verification ও Closure
Action বাস্তবায়ন করা আর সেটি কার্যকর প্রমাণ করা এক বিষয় নয়। Effectiveness check-এর উদ্দেশ্য হলো নির্ধারিত সময়ে দেখা—গৃহীত ব্যবস্থা মূল কারণ সমাধান করেছে কি না এবং সমস্যাটি আবার ঘটেছে কি না।

ঝুঁকি ও ঘটনার ধরন অনুযায়ী পরবর্তী batch বা record পর্যালোচনা, recurrence trend, process-performance data, audit finding, competency assessment অথবা সংশোধিত process পর্যবেক্ষণের প্রমাণ ব্যবহার করা যেতে পারে। সময়সীমা, পরিধি ও প্রমাণ ছাড়া “পুনরাবৃত্তি হয়নি” লেখা দুর্বল effectiveness check।

Action কার্যকর না হলে investigation পুনরায় পর্যালোচনা করতে হবে, root cause পুনর্বিবেচনা করতে হবে এবং CAPA সংশোধন করতে হবে। অনুমোদিত ব্যক্তিরা প্রয়োজনীয় action ও effectiveness criteria পূরণ হয়েছে নিশ্চিত করার পর closure অনুমোদন করবেন।

## ৯. Deviation Trending ও Management Oversight
একটি deviation record একক ঘটনা বোঝায়; অনেকগুলো record একসঙ্গে বৃহত্তর সমস্যা দেখাতে পারে। Periodic review-এর মাধ্যমে equipment failure, documentation error, process drift, supplier issue, overdue investigation বা বারবার ব্যর্থ CAPA শনাক্ত করা যায়।

প্রাসঙ্গিক indicator হতে পারে process অনুযায়ী deviation frequency, recurrence rate, investigation ageing, overdue status, repeat root cause, CAPA effectiveness এবং containment-এর সময়। তবে সংখ্যা প্রসঙ্গসহ বিশ্লেষণ করতে হবে। Report-এর সংখ্যা বাড়া কখনো উন্নত reporting culture-এর লক্ষণও হতে পারে।

## ১০. তদন্তে সাধারণ ভুল
- Process ও system না দেখে শুধু ব্যক্তিকে দোষ দেওয়া।
- প্রমাণ সংগ্রহের আগে conclusion লিখে ফেলা।
- Correction-কে সম্পূর্ণ CAPA মনে করা।
- অন্য batch, product বা site-এর সম্ভাব্য প্রভাব না দেখা।
- Record backdate বা reconstruct করা।
- “সতর্ক থাকুন” বা “SOP মেনে চলুন”-এর মতো অস্পষ্ট action দেওয়া।
- Implementation-এর পর effectiveness evidence ছাড়াই CAPA বন্ধ করা।
- ঝুঁকি নির্বিশেষে সব deviation-এ একই মাত্রার তদন্ত করা।

## ১১. ব্যবহারিক উদাহরণ
**পরিস্থিতি:** Packaging line-এ reconciliation-এর হিসাব প্রত্যাশিত সংখ্যার সঙ্গে মিলছে না।

**তাৎক্ষণিক ব্যবস্থা:** অনুমোদিত পদ্ধতি অনুযায়ী line থামিয়ে নিরাপদ করুন; সংশ্লিষ্ট material ও product আলাদা রাখুন; QA এবং packaging supervisor-কে জানান; reconciliation sheet, line record ও প্রাসঙ্গিক electronic data সংরক্ষণ করুন।

**তদন্ত:** Line-clearance record, issued ও returned material quantity, reject, sample, equipment setting, operator interview এবং প্রাসঙ্গিক access বা audit-trail record পর্যালোচনা করুন। এটি counting error, documentation failure, component loss নাকি সম্ভাব্য mix-up—তা প্রমাণের ভিত্তিতে নির্ধারণ করুন। অন্য batch বা product প্রভাবিত হওয়ার প্রমাণ থাকলে তদন্তের পরিধি বাড়ান।

**RCA ও CAPA:** যদি প্রমাণে অস্পষ্ট reconciliation step এবং অনুপযুক্ত counting control-কে কারণ হিসেবে পাওয়া যায়, তাহলে procedure সংশোধন, counting method উন্নত করা, equipment suitability মূল্যায়ন এবং staff competency যাচাই করার মতো action বিবেচনা করা যেতে পারে। চূড়ান্ত CAPA অবশ্যই প্রকৃত প্রমাণের ভিত্তিতে হবে।

**Effectiveness:** যুক্তিসংগত সময়ের মধ্যে পরবর্তী reconciliation record পর্যালোচনা করে নিশ্চিত করুন যে discrepancy সঠিকভাবে শনাক্ত, তদন্ত ও সমাধান হচ্ছে।

## ১২. বাংলাদেশের প্রেক্ষাপট
বাংলাদেশে কার্যরত pharmaceutical organisation-কে Directorate General of Drug Administration (DGDA)-এর প্রযোজ্য আইন, বিধি, নির্দেশনা, লাইসেন্স এবং পণ্য-নির্দিষ্ট বাধ্যবাধকতা অনুসরণ করতে হবে। ICH Q10, WHO guidance বা FDA-এর মতো আন্তর্জাতিক reference quality-system উন্নয়নে সহায়ক হতে পারে; তবে এগুলোকে যাচাই ছাড়া বাংলাদেশের আইন হিসেবে উপস্থাপন করা যাবে না। Compliance decision নেওয়ার আগে প্রযোজ্য স্থানীয় regulatory position নিশ্চিত করতে হবে।

## মূল কথা
- Deviation দ্রুত ও বাস্তব তথ্যসহ নথিভুক্ত করুন।
- সিদ্ধান্তের আগে ঝুঁকি নিয়ন্ত্রণ করুন এবং প্রমাণ সংরক্ষণ করুন।
- Risk assessment অনুযায়ী তদন্তের পরিধি নির্ধারণ করুন।
- RCA tool ব্যবহার করুন, কিন্তু প্রমাণের বিকল্প হিসেবে নয়।
- প্রকৃত কারণের সঙ্গে সামঞ্জস্য রেখে CAPA নিন।
- Closure-এর আগে effectiveness যাচাই করুন।
- Trend review-এর মাধ্যমে systemic improvement খুঁজুন।

## তথ্যসূত্র
১. ICH. **Q10: Pharmaceutical Quality System**, বিশেষত section 3.2.2, CAPA System. https://database.ich.org/sites/default/files/Q10%20Guideline.pdf  
২. WHO. **WHO Expert Committee on Specifications for Pharmaceutical Preparations, TRS 1052, Annex 4** (2024), laboratory quality-management এবং corrective/preventive action. https://cdn.who.int/media/docs/default-source/medicines/norms-and-standards/guidelines/quality-control/trs1052_annex4.pdf  
৩. US FDA. **Compliance Program 7356.843: Postapproval Inspections**, investigation ও CAPA programme. https://www.fda.gov/media/164791/download  
৪. US FDA. **Q7: Good Manufacturing Practice Guidance for Active Pharmaceutical Ingredients**. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q7a-good-manufacturing-practice-guidance-active-pharmaceutical-ingredients

**শিক্ষামূলক সতর্কীকরণ:** এই নিবন্ধটি সাধারণ শিক্ষামূলক উদ্দেশ্যে তৈরি। এটি প্রযোজ্য আইন, regulatory advice, প্রতিষ্ঠানের অনুমোদিত SOP অথবা অনুমোদিত Quality Unit-এর সিদ্ধান্তের বিকল্প নয়।