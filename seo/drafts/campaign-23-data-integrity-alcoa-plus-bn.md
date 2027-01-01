# ক্যাম্পেইন ২৩ — ফার্মাসিউটিক্যাল ডেটা ইন্টেগ্রিটি ও ALCOA+
**সম্পাদকীয় খসড়া | বাংলা | প্রকাশিত নয়**

**প্রস্তাবিত শিরোনাম:** ফার্মাসিউটিক্যাল ডেটা ইন্টেগ্রিটি: ALCOA+ নীতি, GMP ডকুমেন্টেশন ও কমপ্লায়েন্স  
**প্রস্তাবিত স্লাগ:** `pharmaceutical-data-integrity-alcoa-plus-bangla`  
**পাঠক:** ফার্মেসি ও ফার্মাসিউটিক্যাল শিক্ষার্থী, QA/QC পেশাজীবী, Production টিম, Laboratory personnel, IT/CSV specialist এবং ওষুধশিল্পে আগ্রহী পাঠক।

## ভূমিকা
ফার্মাসিউটিক্যাল শিল্পে গুরুত্বপূর্ণ সিদ্ধান্তের ভিত্তি হলো রেকর্ড। কোনো batch release, reject, investigate বা recall করা হবে কি না—তা নির্ভর করতে পারে manufacturing record, laboratory result, equipment log, environmental monitoring, distribution record এবং অন্যান্য তথ্যের ওপর। এসব রেকর্ড অসম্পূর্ণ হলে, পরিবর্তনের ইতিহাস বোঝা না গেলে বা পুরো কার্যক্রম পুনর্গঠন করা সম্ভব না হলে সিদ্ধান্তের ওপর আস্থা কমে যায়।

**Data integrity** হলো data-এর এমন বৈশিষ্ট্য, যার মাধ্যমে তা সম্পূর্ণ, সামঞ্জস্যপূর্ণ, নির্ভুল, বিশ্বাসযোগ্য ও নির্ভরযোগ্য থাকে এবং পুরো lifecycle জুড়ে এই বৈশিষ্ট্য বজায় থাকে। এটি শুধু IT-এর কাজ নয়, আবার শুধু পরিষ্কার হাতের লেখার বিষয়ও নয়। People, procedure, facility, equipment, software, governance এবং সঠিক তথ্য দেওয়ার সাংগঠনিক সংস্কৃতি—সবকিছুই এর সঙ্গে জড়িত।

ALCOA+ নীতি নির্ভরযোগ্য GxP record বোঝার একটি ব্যবহারিক কাঠামো। WHO-এর ২০২১ সালের guideline paper, electronic এবং hybrid system-সহ GxP কার্যক্রমের জন্য প্রযোজ্য দিকনির্দেশনা দেয়। PIC/S PI 041-1 (কার্যকর ১ জুলাই ২০২১) GMP/GDP inspection-এ data management ও integrity নিয়ে নির্দেশনা দেয়। FDA-এর ২০১৮ সালের guidance যুক্তরাষ্ট্রের drug CGMP-এর প্রেক্ষাপটে data integrity ব্যাখ্যা করে। এগুলো গুরুত্বপূর্ণ reference হলেও প্রতিটি নথির আইনগত scope ও প্রযোজ্যতা এক নয়।

## ১. Data Integrity কী?
Data integrity বলতে বোঝায়—তথ্য সম্পূর্ণ, সামঞ্জস্যপূর্ণ ও নির্ভুল থাকবে এবং যে কাজে ব্যবহার করা হচ্ছে, সে কাজের জন্য তা বিশ্বাসযোগ্য হবে। নিয়ন্ত্রিত pharmaceutical environment-এ রেকর্ড দেখে সংশ্লিষ্ট কাজ ও সিদ্ধান্ত পুনর্গঠন করা সম্ভব হওয়া উচিত।

Data lifecycle-এর মধ্যে থাকতে পারে:
- Data তৈরি ও প্রথমবার রেকর্ড করা।
- Processing, calculation, review ও approval।
- Modification, correction, reprocessing ও transfer।
- Report, batch decision ও regulatory submission-এ ব্যবহার।
- Storage, backup, archival ও retrieval।
- Retention period শেষে অনুমোদিত পদ্ধতিতে disposition।

এই পুরো lifecycle-এ data এবং সেটি বোঝার জন্য প্রয়োজনীয় contextual information সুরক্ষিত রাখতে হয়।

## ২. ALCOA+: Data Integrity-এর নয়টি বৈশিষ্ট্য
ALCOA পাঁচটি মৌলিক বৈশিষ্ট্য বোঝায়। এর সঙ্গে “plus” হিসেবে সাধারণত আরও চারটি বৈশিষ্ট্য যুক্ত করা হয়।

### A — Attributable
কাজটি কে করেছেন বা data কে record করেছেন এবং কখন করেছেন—তা শনাক্ত করা সম্ভব হতে হবে। Individual user account, signature, timestamp এবং controlled record attribution accountability নিশ্চিত করতে সাহায্য করে। Shared login এই attribution দুর্বল করে।

### L — Legible
রেকর্ড পুরো retention period জুড়ে পড়ার উপযোগী ও বোধগম্য থাকতে হবে। হাতে লেখা entry পরিষ্কার হতে হবে এবং electronic record ব্যবহারযোগ্যভাবে retrieve করা যেতে হবে।

### C — Contemporaneous
কাজ করার সময়ই, অথবা অনুমোদিত procedure যতটুকু অনুমতি দেয় তত দ্রুত, record করতে হবে। অনেক পরে লিখলে স্মৃতিনির্ভর ভুল ও retrospective reconstruction-এর ঝুঁকি বাড়ে।

### O — Original
মূল record অথবা যাচাইকৃত true copy সংরক্ষণ করতে হবে। Electronic system-এ original data বলতে শুধু print করা summary নয়; প্রাসঙ্গিক electronic file, metadata, audit trail এবং processing information-ও অন্তর্ভুক্ত হতে পারে।

### A — Accurate
Data যেন কাজ, পর্যবেক্ষণ বা ফলাফল সঠিকভাবে উপস্থাপন করে। উপযুক্ত method, প্রয়োজন অনুযায়ী calibrated equipment, controlled calculation এবং documented review ব্যবহার করতে হবে। ভুল সংশোধনের সময় আগের entry আড়াল করা যাবে না।

### Plus: Complete
সংশ্লিষ্ট সব তথ্য রাখতে হবে। Repeat, invalidated, aborted বা অস্বাভাবিক result যদি record-এর অংশ হয়, সেগুলোও প্রাসঙ্গিকভাবে সংরক্ষণ করতে হবে। পছন্দের conclusion সমর্থন করে এমন result-ই শুধু রাখা যাবে না।

### Plus: Consistent
Record-এর ধারাবাহিকতা, date/time এবং ধাপগুলোর পারস্পরিক সম্পর্ক সামঞ্জস্যপূর্ণ ও traceable হতে হবে। Change, repeat test বা reprocessing-এর ব্যাখ্যা থাকা দরকার।

### Plus: Enduring
প্রয়োজনীয় retention period জুড়ে record সংরক্ষিত ও সুরক্ষিত থাকতে হবে। Paper ও electronic record-এর জন্য উপযুক্ত পরিবেশ, security এবং media control দরকার।

### Plus: Available
Review, investigation, inspection বা অন্য বৈধ প্রয়োজনে অনুমোদিত ব্যক্তিরা যেন record retrieve করতে পারেন।

ALCOA+ একটি কার্যকর framework; এটি নির্দিষ্ট আইন, validated system control বা প্রতিষ্ঠানের অনুমোদিত SOP-এর বিকল্প নয়।

## ৩. Paper, Electronic ও Hybrid Record
Record-এর মাধ্যম যাই হোক, data integrity প্রযোজ্য।

**Paper record**-এর উদাহরণ হলো batch manufacturing record, logbook, worksheet, equipment-use record, cleaning record এবং signed form। ভালো practice-এর মধ্যে রয়েছে controlled form, পরিষ্কার ও সময়মতো entry, শনাক্তযোগ্য signature, traceable correction এবং নিরাপদ সংরক্ষণ।

**Electronic record** তৈরি হতে পারে laboratory instrument, manufacturing equipment, LIMS, ERP, electronic batch record system, spreadsheet এবং অন্যান্য application থেকে। নিয়ন্ত্রণের মধ্যে থাকতে পারে unique user access, role-based permission, secure timestamp, audit trail, intended use অনুযায়ী validation, backup এবং retrieval ব্যবস্থা।

**Hybrid system**-এ paper ও electronic record একসঙ্গে থাকে। কোন record authoritative, কীভাবে record link হবে, metadata ও audit trail কোথায় থাকবে এবং পুরো record কীভাবে পুনর্গঠন করা যাবে—তা স্পষ্টভাবে নির্ধারণ করতে হবে। Paper printout-এ source electronic system-এর সব তথ্য নাও থাকতে পারে।

## ৪. Raw Data, Metadata ও Audit Trail
**Raw data** হলো মূল record এবং সংশ্লিষ্ট source information, যা কার্যক্রম পুনর্গঠন ও মূল্যায়নের জন্য প্রয়োজন। প্রযুক্তি ও process অনুযায়ী এর ধরন ভিন্ন হতে পারে।

**Metadata** হলো data-এর অর্থ বোঝার জন্য প্রয়োজনীয় contextual information। উদাহরণ: date ও time, user identity, instrument বা equipment ID, sample ID, method version, unit, processing parameter এবং material বা batch identifier।

**Audit trail** হলো computer-generated, secure এবং time-stamped electronic record, যার মাধ্যমে electronic record তৈরি, পরিবর্তন বা মুছে ফেলার সঙ্গে সম্পর্কিত কার্যক্রম পুনর্গঠন করা যায়। কে পরিবর্তন করেছেন, কী পরিবর্তন হয়েছে, কখন হয়েছে এবং system/procedure অনুযায়ী প্রয়োজন হলে কেন হয়েছে—এটি বোঝাতে পারে। Audit trail সাধারণ activity log-এর সমার্থক নয়। Audit trail থাকলেই data integrity নিশ্চিত হয় না; এটিকে সুরক্ষিত, accessible এবং ঝুঁকি ও অনুমোদিত procedure অনুযায়ী review করতে হয়।

উদাহরণ হিসেবে একটি chromatographic data package-এ original acquisition data, sequence information, method, processing parameter, integration change, user attribution, audit trail এবং final report দরকার হতে পারে। শুধু printed chromatogram রাখলে result কীভাবে তৈরি ও process হয়েছে, তা বোঝার জন্য প্রয়োজনীয় তথ্য বাদ পড়তে পারে।

## ৫. Pharmaceutical Operation-এ সাধারণ Data Integrity Risk
- কাজের পরে যথাযথ traceability ছাড়া record করা।
- Shared user account বা অনুপযুক্ত access privilege।
- Uncontrolled spreadsheet বা formula change নথিভুক্ত না করা।
- Original result delete, overwrite বা বেছে বেছে বাদ দেওয়া।
- Documented justification ছাড়া analytical data reprocess করা।
- Metadata অনুপস্থিত থাকা বা audit-trail review অসম্পূর্ণ হওয়া।
- Clock setting নিয়ন্ত্রণহীন বা timestamp অসামঞ্জস্যপূর্ণ হওয়া।
- Backup, restore testing বা long-term archival দুর্বল হওয়া।
- Paper ও electronic record মিলিয়ে দেখা না যাওয়া।
- Data পরিবর্তন, বাদ দেওয়া বা বেছে উপস্থাপনের চাপ।
- বাস্তবে যেভাবে কাজ হয়, SOP তার সঙ্গে না মেলা।

Risk assessment-এ data-এর criticality, process, system design, user access, change শনাক্ত করার সক্ষমতা এবং product quality বা patient safety-তে সম্ভাব্য প্রভাব বিবেচনা করা উচিত।

## ৬. Data Governance: প্রতিষ্ঠানের সবার দায়িত্ব
Data integrity-এর জন্য স্পষ্ট governance এবং shared accountability দরকার।

**Senior Management:** প্রত্যাশা নির্ধারণ, পর্যাপ্ত resource প্রদান এবং সমস্যা জানাতে নিরাপদ সাংগঠনিক সংস্কৃতি তৈরি করবে।

**Quality Assurance:** Quality system তদারকি, প্রাসঙ্গিক procedure অনুমোদন, risk assessment নিশ্চিত এবং গুরুত্বপূর্ণ data-integrity concern review করবে।

**QC ও Laboratory Team:** অনুমোদিত method অনুসরণ, source data ও metadata সংরক্ষণ, repeat বা reprocess কাজ নথিভুক্ত এবং result যথাযথভাবে review নিশ্চিত করবে।

**Production ও Warehouse Team:** কাজের সময় সঠিক record করবে এবং correction, equipment log ও material traceability-এর controlled process অনুসরণ করবে।

**IT ও Automation/CSV Team:** Secure configuration, access control, system lifecycle management, backup, restoration, time synchronisation এবং change control-এ সহায়তা করবে।

**সব ব্যবহারকারী:** নিজের credential সুরক্ষিত রাখবেন, approved system ব্যবহার করবেন, ভুল বা concern দ্রুত জানাবেন এবং password share বা original record গোপন করবেন না।

Procedure ও governance document-এ data owner, system owner, process owner এবং review responsibility নির্ধারণ করা উচিত।

## ৭. Computerised System ও Access Control
GxP কাজে ব্যবহৃত computerised system তার intended use-এর উপযোগী হতে হবে এবং lifecycle জুড়ে নিয়ন্ত্রিত থাকতে হবে। System, intended use, risk এবং প্রযোজ্য requirement অনুযায়ী validation ও assurance-এর পদ্ধতি নির্ধারণ করা উচিত।

সম্ভাব্য control:
- Unique user account ও role-based access।
- Least-privilege permission এবং নিয়ন্ত্রিত administrator access।
- Secure authentication এবং role পরিবর্তন হলে অপ্রয়োজনীয় access বন্ধ করা।
- Audit-trail functionality ও উপযুক্ত review।
- Controlled configuration, change management ও version control।
- Time synchronisation ও secure timestamp।
- Backup, restoration testing, archival ও retrieval।
- Incident management এবং periodic access review।
- Interface ও data transfer-এর documented assessment।
- প্রাসঙ্গিক ক্ষেত্রে supplier ও service-provider oversight।

System কেনা বা install করলেই সেটি GxP ব্যবহারের উপযোগী প্রমাণ হয় না। বাস্তব ব্যবহারের প্রেক্ষাপটে system বোঝা, নিয়ন্ত্রণ এবং পর্যায়ক্রমে review করার দায়িত্ব প্রতিষ্ঠানের।

## ৮. QC Laboratory-তে ব্যবহারিক Control
Instrument-generated electronic record এবং analyst-এর worksheet/report—দুই ধরনের তথ্য ব্যবহারের কারণে laboratory data-তে ঝুঁকি তৈরি হতে পারে। ব্যবহারিক control-এর মধ্যে রয়েছে:

১. প্রতিটি test-এর জন্য কোন complete data package রাখতে হবে তা নির্ধারণ করুন।  
২. Individual account ও উপযুক্ত role permission ব্যবহার করুন।  
৩. Analytical method, sequence, processing parameter এবং software configuration নিয়ন্ত্রণ করুন।  
৪. প্রাসঙ্গিক original run, aborted, repeated বা atypical result সংরক্ষণ করুন।  
৫. Reprocessing বা repeat analysis-এর scientific ও procedural justification লিখুন।  
৬. অনুমোদিত procedure ও data risk অনুযায়ী audit trail review করুন।  
৭. Instrument output, worksheet, LIMS entry এবং reported result মিলিয়ে দেখুন।  
৮. Instrument clock, user identity এবং sample identifier নির্ভরযোগ্য রাখুন।  
৯. Backup ও restoration ব্যবস্থা সুরক্ষিত রাখুন এবং পরীক্ষা করুন।  
১০. Analyst ও reviewer-কে বাস্তব system এবং data lifecycle সম্পর্কে প্রশিক্ষণ দিন।

এগুলো risk-based control-এর উদাহরণ; এগুলো কোনো নির্দিষ্ট analytical procedure বা regulatory requirement-এর বিকল্প নয়।

## ৯. Manufacturing ও Packaging-এ ব্যবহারিক Control
Manufacturing ও packaging data-এর মধ্যে batch record, equipment parameter, environmental reading, line-clearance check, reconciliation, alarm, electronic record এবং manual entry থাকতে পারে।

প্রতিষ্ঠানকে নিশ্চিত করতে হবে:
- কাজের সময় entry করা হচ্ছে এবং কে করেছেন তা শনাক্ত করা যাচ্ছে।
- Correction-এর সময় original entry অক্ষত থাকছে এবং approved procedure মানা হচ্ছে।
- Critical process data প্রাসঙ্গিক context ও metadata-সহ সংরক্ষিত হচ্ছে।
- Equipment access ও parameter change নিয়ন্ত্রিত।
- Electronic ও paper record মিলিয়ে দেখা যাচ্ছে।
- Deviation, alarm ও অপ্রত্যাশিত ঘটনা নথিভুক্ত ও তদন্ত করা হচ্ছে।
- Batch record review-এ শুধু final summary নয়, প্রাসঙ্গিক source record-ও দেখা হচ্ছে।

## ১০. Spreadsheet ও Manual Calculation
Calculation, trending, planning এবং reporting-এ spreadsheet বহুল ব্যবহৃত হয়। এর ঝুঁকি নির্ভর করে intended use ও সিদ্ধান্তের ওপর প্রভাবের ওপর। কোনো spreadsheet GxP decision-এ ব্যবহৃত হলে সেই ব্যবহার অনুযায়ী control দরকার।

বিবেচ্য বিষয়:
- Approved template ও controlled version।
- Formula এবং critical cell-এর editing restriction।
- গুরুত্বপূর্ণ calculation-এর independent verification।
- Intended use অনুযায়ী documented testing।
- সম্ভব হলে access control ও change history।
- Input data ও output-এর protection এবং retention।
- স্পষ্ট ownership, review ও periodic reassessment।

Password-protected spreadsheet হলেই সেটি স্বয়ংক্রিয়ভাবে validated বা compliant হয় না। File কীভাবে ব্যবহার হচ্ছে এবং তার ঝুঁকি কী—তার ভিত্তিতে control নির্ধারণ করতে হবে।

## ১১. Data Integrity Concern শনাক্ত হলে কী করবেন?
Original information delete, overwrite বা গোপন করার চেষ্টা করবেন না। অনুমোদিত deviation বা quality-event procedure অনুসরণ করুন। সংশ্লিষ্ট record, metadata, audit trail, system log এবং অন্যান্য evidence সংরক্ষণ করুন। উপযুক্ত Quality ও system owner-কে দ্রুত জানান।

তদন্তে কী ঘটেছে, কোন data, system, product ও decision প্রভাবিত হতে পারে, কোন record বা report অবিশ্বাসযোগ্য কি না এবং প্রযোজ্য নিয়ম অনুযায়ী external notification বা অন্য ব্যবস্থা দরকার কি না—তা নির্ধারণ করতে হবে। প্রাসঙ্গিক ক্ষেত্রে আগের batch decision বা submission-এর ওপর প্রভাব মূল্যায়ন করুন। Root-cause analysis ও CAPA-তে তাৎক্ষণিক দুর্বলতার পাশাপাশি systemic cause-ও বিবেচনা করতে হবে। প্রমাণ মূল্যায়নের আগে misconduct ধরে নেওয়া উচিত নয়; আবার গুরুতর signal-কে তদন্ত ছাড়া সাধারণ clerical error বলেও উড়িয়ে দেওয়া যাবে না।

## ১২. ব্যবহারিক উদাহরণ: Chromatographic Data Reprocessing
**পরিস্থিতি:** HPLC result review করার সময় analyst integration parameter পরিবর্তন করলেন এবং reported value বদলে গেল।

**সঠিক পদ্ধতি:** Original acquisition ও processing record সংরক্ষণ করুন। System-এ user শনাক্ত হচ্ছে এবং audit trail-এ change record হচ্ছে নিশ্চিত করুন। Approved procedure অনুযায়ী reprocessing-এর scientific reason নথিভুক্ত করুন। যোগ্য reviewer original ও reprocessed result, metadata, method suitability এবং reported result বা batch decision-এর ওপর প্রভাব মূল্যায়ন করবেন।

**ভুল পদ্ধতি:** Passing result না আসা পর্যন্ত reprocess করা, original run বাদ দেওয়া, অন্য ব্যক্তির account ব্যবহার করা অথবা source data ছাড়া শুধু final printed report দেওয়া।

এই উদাহরণ দেখায়—Data integrity শুধু final number ঠিক আছে কি না তা নয়; পুরো data lifecycle-এর বিষয়।

## ১৩. Data Integrity Self-Assessment Checklist
প্রতিষ্ঠানের SOP ও risk assessment অনুযায়ী এই checklist পরিবর্তন করে ব্যবহার করা যেতে পারে:

- Data owner ও system owner কি স্পষ্টভাবে নির্ধারিত?
- প্রতিটি user-কে কি আলাদাভাবে শনাক্ত করা যায়?
- কাজের সময় record করা হয়?
- Original record ও প্রয়োজনীয় metadata সংরক্ষিত থাকে?
- উপযুক্ত audit trail দিয়ে change পুনর্গঠন করা যায়?
- Approved procedure ও risk অনুযায়ী audit trail review হয়?
- Repeat, aborted ও atypical result সংরক্ষণ ও ব্যাখ্যা করা হয়?
- Spreadsheet ও manual calculation নিয়ন্ত্রিত?
- Backup, restore, archival ও retrieval পরীক্ষা করা হয়?
- Paper, electronic ও hybrid record link ও reconcile করা যায়?
- Access right review করা হয় এবং প্রয়োজন শেষ হলে বন্ধ করা হয়?
- Batch বা quality decision-এর পক্ষে evidence পুনর্গঠন করা সম্ভব?
- Training ও procedure বাস্তব কাজের সঙ্গে সামঞ্জস্যপূর্ণ?
- Data-integrity event তদন্ত হয় এবং CAPA effectiveness যাচাই হয়?

## ১৪. বাংলাদেশের প্রেক্ষাপট
বাংলাদেশের pharmaceutical organisation-কে প্রযোজ্য DGDA requirement, জাতীয় আইন ও বিধি, licence condition এবং অনুমোদিত quality-system procedure অনুযায়ী data-integrity control মূল্যায়ন করতে হবে। WHO, PIC/S, FDA বা অন্য regulator-এর আন্তর্জাতিক guidance মূল্যবান technical direction দিতে পারে; তবে প্রতিটি নথির আইনগত অবস্থান ও প্রযোজ্যতা যাচাই করতে হবে। স্পষ্ট legal basis ছাড়া বিদেশি regulator-এর guidance-কে বাংলাদেশের আইন হিসেবে উপস্থাপন করা উচিত নয়।

## মূল কথা
- Data integrity শুধু IT-এর কাজ নয়; এটি প্রতিষ্ঠানের সামগ্রিক quality responsibility।
- ALCOA+ নির্ভরযোগ্য record-এর বৈশিষ্ট্য বুঝতে সাহায্য করে।
- কোনো কার্যক্রম পুনর্গঠনে raw data, metadata ও audit trail—সবই প্রয়োজন হতে পারে।
- Paper, electronic ও hybrid record-এর জন্য উপযুক্ত control দরকার।
- Access, system lifecycle, backup, review ও governance risk-based হওয়া উচিত।
- Original data কখনো গোপন, delete বা বেছে উপস্থাপন করবেন না।
- Concern নিরপেক্ষভাবে তদন্ত করুন এবং systemic cause সমাধান করুন।

## তথ্যসূত্র
১. WHO. **Guideline on data integrity**, WHO Technical Report Series No. 1033, Annex 4 (2021). https://cdn.who.int/media/docs/default-source/medicines/norms-and-standards/guidelines/inspections/trs1033-annex4-guideline-on-data-integrity.pdf  
২. PIC/S. **PI 041-1: Good Practices for Data Management and Integrity in Regulated GMP/GDP Environments** (গৃহীত ১ জুন ২০২১; কার্যকর ১ জুলাই ২০২১). https://picscheme.org/docview/4234  
৩. US FDA. **Data Integrity and Compliance With Drug CGMP: Questions and Answers, Guidance for Industry** (December 2018). https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers  
৪. WHO. **Guideline on good data and record management practices**, WHO Technical Report Series No. 996, Annex 5 (2016; ২০২১ সালের WHO guideline দ্বারা প্রতিস্থাপিত). https://www.who.int/publications/m/item/trs996-annex05

**শিক্ষামূলক সতর্কীকরণ:** এই নিবন্ধটি সাধারণ শিক্ষামূলক উদ্দেশ্যে তৈরি। এটি প্রযোজ্য আইন, regulatory advice, প্রতিষ্ঠানের অনুমোদিত SOP অথবা অনুমোদিত Quality Unit-এর সিদ্ধান্তের বিকল্প নয়।