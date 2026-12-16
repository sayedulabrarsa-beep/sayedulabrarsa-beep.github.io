# ক্যাম্পেইন ২৫ — ফার্মাসিউটিক্যাল ক্লিনিং ভ্যালিডেশন: GMP-এর ব্যবহারিক গাইড
**সম্পাদকীয় খসড়া | বাংলা | প্রকাশিত নয়**

**প্রস্তাবিত শিরোনাম:** ফার্মাসিউটিক্যাল ক্লিনিং ভ্যালিডেশন: Cleaning Procedure, Residue Limit, Sampling ও GMP  
**প্রস্তাবিত স্লাগ:** `pharmaceutical-cleaning-validation-gmp-guide-bangla`  
**পাঠক:** ফার্মাসিউটিক্যাল Production, QA, QC, Validation, Engineering, Microbiology ও Pharmacy পেশাজীবী।

## ভূমিকা
ফার্মাসিউটিক্যাল প্রতিষ্ঠানে একই equipment একাধিক product, strength, batch বা process stage-এর জন্য ব্যবহৃত হতে পারে। আগের product-এর residue, cleaning agent, microorganism বা অন্য contaminant থেকে গেলে তা পরবর্তী product-এ contamination ঘটাতে পারে এবং product-এর identity, strength, quality, purity বা safety প্রভাবিত করতে পারে।

Cleaning validation হলো নথিভুক্ত প্রমাণ, যার মাধ্যমে দেখানো হয় যে অনুমোদিত cleaning procedure নির্ধারিত অবস্থায় প্রাসঙ্গিক residue-কে বৈজ্ঞানিকভাবে যুক্তিসংগত ও পূর্বনির্ধারিত গ্রহণযোগ্য সীমায় ধারাবাহিকভাবে নামিয়ে আনতে পারে। এটি শুধু visual check, এক দিনের swab result বা equipment clean—এমন certificate নয়। এটি পরিকল্পিত lifecycle activity; এতে risk assessment, procedure design, sampling, analytical method, acceptance criteria, execution, review এবং চলমান verification অন্তর্ভুক্ত।

সঠিক পদ্ধতি নির্ভর করে equipment, product, cleaning process, residue hazard, facility design এবং প্রযোজ্য regulatory requirement-এর ওপর। সব product ও site-এর জন্য একটিমাত্র residue limit বা validation protocol উপযুক্ত নয়।

## ১. Cleaning Validation, Cleaning Verification ও Routine Cleaning
তিনটি বিষয় সম্পর্কিত হলেও এক নয়:

- **Routine cleaning:** স্বাভাবিক কার্যক্রমে equipment পরিষ্কারের জন্য অনুমোদিত ও নথিভুক্ত কাজ।
- **Cleaning validation:** নির্ধারিত cleaning procedure নির্দিষ্ট অবস্থায় ধারাবাহিকভাবে কাঙ্ক্ষিত ফল দিতে সক্ষম—তার নথিভুক্ত প্রমাণ।
- **Cleaning verification:** কোনো নির্দিষ্ট cleaning operation বা cycle নির্ধারিত requirement পূরণ করেছে কি না তার পরীক্ষা। Site quality system অনুযায়ী implementation, ongoing monitoring বা change-এর পর verification করা হতে পারে।

Validation সফল হলেও প্রতিবার অনুমোদিত cleaning SOP অনুসরণ করতে হবে। একইভাবে, একটি acceptable swab result একাই প্রমাণ করে না যে cleaning procedure ধারাবাহিকভাবে কার্যকর।

## ২. কোন Residue ও Contaminant বিবেচনা করতে হবে?
Cleaning programme-এ contamination-এর সম্ভাব্য উৎস মূল্যায়ন করা উচিত:

১. **Previous product residue:** Active Pharmaceutical Ingredient (API), excipient, intermediate, degradation product ও process-related impurity।  
২. **Cleaning-agent residue:** Detergent, alkaline বা acidic agent, solvent এবং অন্যান্য cleaning chemical।  
৩. **Microbiological contamination:** Bioburden এবং প্রাসঙ্গিক ক্ষেত্রে objectionable microorganism বা endotoxin।  
৪. **অন্যান্য contaminant:** Lubricant, dust, fibre, particulate, raw material এবং maintenance activity-এর residue।  
৫. **Cross-contamination risk:** Shared equipment, utensil, product-contact surface, transfer line বা কঠিনভাবে পরিষ্কারযোগ্য component থেকে residue স্থানান্তর।

Product-contact surface-এর পাশাপাশি non-contact area-ও বিবেচনা করতে হবে, যেখান থেকে residue product-এ পৌঁছাতে বা স্থানান্তরিত হতে পারে।

## ৩. Risk-based Cleaning Validation Strategy তৈরি
Study design-এর আগে equipment, product এবং cleaning process বুঝতে হবে।

Documented risk assessment-এ বিবেচনা করা যেতে পারে:
- Product-এর potency, toxicity ও pharmacological activity।
- Cleaning medium-এ solubility এবং residue-এর physical property।
- Cleanability, stickiness, drying behaviour ও degradation।
- Equipment design, surface material, geometry ও accessibility।
- Shared নাকি dedicated equipment।
- Product-contact area ও residue transfer-এর সম্ভাবনা।
- Cleaning method: manual, automated নাকি Clean-in-Place (CIP)।
- Cleaning-agent-এর বৈশিষ্ট্য ও water quality।
- Microbiological risk এবং equipment storage condition।
- পূর্ববর্তী cleaning failure, deviation ও trend data।

বৈজ্ঞানিকভাবে justified হলে worst-case product বা equipment train নির্বাচন করে একটি group-এর প্রতিনিধিত্ব করা যেতে পারে। শুধু সর্বোচ্চ dose বা সবচেয়ে potent API দেখে worst case নির্বাচন করা উচিত নয়। Solubility, toxicity, cleanability, stability, analytical detectability এবং প্রকৃত equipment/cleaning process বিবেচনা করতে হবে। নির্বাচিত case কেন cleaning procedure-কে যথাযথভাবে challenge করে, তা নথিভুক্ত করুন।

## ৪. Cleaning Procedure তৈরি ও নিয়ন্ত্রণ
Validated cleaning process-কে operator বাস্তবে যেভাবে কাজ করেন, সেটিই প্রতিফলিত করতে হবে। SOP যথেষ্ট বিস্তারিত, ব্যবহারযোগ্য ও controlled হওয়া উচিত।

Equipment ও cleaning method অনুযায়ী নির্ধারণ করুন:
- Equipment identification এবং কোন কোন অংশ পরিষ্কার করতে হবে।
- Equipment খুলতে হবে কি না এবং কীভাবে খুলতে হবে।
- Bulk residue অপসারণের pre-cleaning ধাপ।
- Cleaning-agent-এর পরিচয়, concentration ও preparation।
- Water quality এবং rinsing requirement।
- Cleaning sequence, contact time ও temperature।
- Automated system-এর mechanical action, flow, pressure ও coverage।
- প্রযোজ্য ক্ষেত্রে rinse volume, duration ও endpoint।
- Drying method এবং stagnant water প্রতিরোধ।
- Inspection ও sampling point।
- Clean-hold time এবং storage condition।
- Dirty-hold time: production শেষ হওয়া থেকে cleaning শুরু করার সর্বোচ্চ justified সময়।
- Operator responsibility, safety precaution ও required record।

Manual cleaning-এর ক্ষেত্রে operator technique ও training গুরুত্বপূর্ণ variable হতে পারে। CIP-এর ক্ষেত্রে cleaning solution প্রয়োজনীয় surface-এ পৌঁছায় ও contact করে কি না এবং critical operating range ঠিক আছে কি না যাচাই করতে হবে। Programmed cycle শেষ হয়েছে বলেই automated cleaning কার্যকর—এমন ধরে নেওয়া যাবে না।

## ৫. Dirty-hold Time ও Clean-hold Time
দুটি সময় বিশেষভাবে গুরুত্বপূর্ণ:

- **Dirty-hold time:** Manufacturing শেষ হওয়া থেকে cleaning শুরু হওয়া পর্যন্ত সময়। এই সময়ে residue শুকিয়ে, শক্ত হয়ে বা অপসারণে কঠিন হয়ে যেতে পারে।
- **Clean-hold time:** Cleaning শেষ হওয়া থেকে equipment পরবর্তী ব্যবহারের আগ পর্যন্ত সময়। সংরক্ষণের সময় equipment-এর অবস্থা ও পরিবেশ অনুযায়ী moisture, dust বা microbial growth-এর ঝুঁকি থাকতে পারে।

এই সময়সীমা যুক্তিসংগতভাবে নির্ধারণ ও প্রয়োজন অনুযায়ী challenge করতে হবে। Study design-এ বাস্তবসম্মত বা যথাযথ challenging condition ব্যবহার করা উচিত; কৃত্রিমভাবে সহজ cleaning condition নয়।

## ৬. Worst-case Product ও Equipment নির্বাচন
একই equipment-এ একাধিক product তৈরি হলে বৈজ্ঞানিকভাবে justified bracketing বা grouping strategy অপ্রয়োজনীয় পুনরাবৃত্তি কমাতে পারে।

বিবেচ্য বিষয়:
- Toxicological বা pharmacological hazard।
- Cleaning medium-এ solubility।
- Surface-এ adhesion, viscosity ও residue শুকানোর আচরণ।
- Degradation বা reaction product।
- নির্দিষ্ট surface থেকে অপসারণের কঠিনতা।
- Analytical method-এর sensitivity ও specificity।
- Equipment-এর surface area, design ও accessibility।
- Cleaning-agent-এর compatibility ও কার্যকারিতা।

একটি equipment train-এর জন্য নির্বাচিত worst-case product অন্য train-এর জন্য worst case নাও হতে পারে। Grouping-এর rationale নথিভুক্ত করতে হবে। Product mix, formulation, equipment বা cleaning method পরিবর্তিত হলে reassessment করতে হবে।

## ৭. বৈজ্ঞানিকভাবে যুক্তিসংগত Residue Limit নির্ধারণ
Residue limit নথিভুক্ত, বৈজ্ঞানিকভাবে justified, বাস্তবসম্মত, অর্জনযোগ্য এবং যাচাইযোগ্য হতে হবে। এটি পরবর্তী product-কে সুরক্ষা দেবে এবং প্রাসঙ্গিক toxicological, pharmacological, quality ও microbiological risk বিবেচনা করবে।

সম্ভাব্য পদ্ধতি:
- **Health-Based Exposure Limit (HBEL):** Toxicological assessment, অনেক ক্ষেত্রে Permitted Daily Exposure (PDE), cross-contamination limit নির্ধারণে সহায়তা করতে পারে।
- **Product-specific limit:** সংশ্লিষ্ট product ও process-এর বৈশিষ্ট্যের ওপর ভিত্তি করে।
- **Microbiological limit:** Product, process ও route of administration অনুযায়ী justified হলে।
- **Cleaning-agent limit:** Cleaning chemical-এর বৈশিষ্ট্য, সম্ভাব্য exposure এবং তা শনাক্ত করার সক্ষমতার ওপর ভিত্তি করে।
- **Visual cleanliness:** Cleaning-এর পর দৃশ্যমান residue না থাকা গুরুত্বপূর্ণ criterion; তবে সাধারণত একে একমাত্র evidence হিসেবে ব্যবহার করা উচিত নয়।

প্রকৃত পরিস্থিতি অনুযায়ী limit-setting approach নির্বাচন ও justification করতে হবে। Universal 10 ppm rule, therapeutic dose-এর নির্দিষ্ট ভগ্নাংশ বা একক surface limit-কে risk-based scientific assessment-এর স্বয়ংক্রিয় বিকল্প হিসেবে ব্যবহার করবেন না। Product, dosage form, route ও hazard অনুযায়ী approach ভিন্ন হতে পারে। Analytical method-এর sensitivity নির্ধারিত limit যাচাইয়ের উপযোগী হতে হবে।

## ৮. Sampling Method: Swab, Rinse ও Visual Inspection

### Visual Inspection
Visual examination-এর মাধ্যমে দৃশ্যমান product residue, stain, deposit বা cleaning-agent-এর চিহ্ন শনাক্ত করা যায়। এটি গুরুত্বপূর্ণ, তবে এর সীমাবদ্ধতা বুঝতে হবে। Surface দেখতে পরিষ্কার হলেও measurable residue থাকতে পারে। শুধু visual inspection দিয়ে সম্পূর্ণ cleaning validation conclusion দেওয়া যথেষ্ট নয়।

### Swab Sampling (Direct Surface Sampling)
নির্ধারিত surface area থেকে উপযুক্ত swab ও solvent ব্যবহার করে sample নেওয়া হয়।

সুবিধা:
- নির্দিষ্ট location target করা যায়।
- Difficult-to-clean area ও residue hot spot পরীক্ষা করা যায়।
- Method performance প্রতিষ্ঠিত থাকলে sampled area অনুযায়ী quantitative result পাওয়া যায়।

সীমাবদ্ধতা:
- Surface-এ সরাসরি পৌঁছাতে হয়।
- Swab material, solvent, pressure, technique ও recovery-এর ওপর ফল নির্ভর করে।
- ছোট area-এর sample পুরো equipment-এর প্রতিনিধিত্ব নাও করতে পারে।

Sampling location হিসেবে seal, joint, valve, gasket, corner, transfer port, filter বা residue জমার সম্ভাবনাযুক্ত স্থান যুক্তিসহ নির্বাচন করা যেতে পারে।

### Rinse Sampling (Indirect Sampling)
নির্দিষ্ট পরিমাণ উপযুক্ত rinse fluid equipment-এর ভেতর বা ওপর দিয়ে প্রবাহিত করে sample সংগ্রহ করা হয়।

সুবিধা:
- বড় বা inaccessible surface cover করতে পারে।
- Closed system ও কিছু CIP application-এ উপযোগী।
- Soluble residue বা cleaning-agent-এর trace পরীক্ষা করতে সহায়তা করতে পারে।

সীমাবদ্ধতা:
- Rinse fluid স্থানীয় residue dilute করে দিতে পারে।
- সব surface-এ rinse সমানভাবে পৌঁছায় না।
- Swab-এর তুলনায় নির্দিষ্ট location সম্পর্কে কম তথ্য দেয়।

Rinse sampling-এর বৈজ্ঞানিক rationale থাকতে হবে এবং প্রয়োজন অনুযায়ী direct surface sampling-এর সঙ্গে ব্যবহার করা যেতে পারে। Residue, equipment design ও study objective অনুযায়ী method নির্বাচন করতে হবে।

## ৯. Sampling Recovery Study
কোনো result negative হলেই surface-এ residue নেই—এমন প্রমাণ হয় না। Recovery কম হওয়া বা sampling method উপযুক্ত না হওয়ার কারণেও এমন result আসতে পারে।

Recovery study-তে representative surface-এ নির্দিষ্ট পরিমাণ residue রেখে নির্বাচিত sampling technique কতটা residue সংগ্রহ ও recover করতে পারে তা মূল্যায়ন করতে হবে। বিবেচনা করুন:
- Swab বা rinse material এবং solvent।
- Surface type ও finish।
- Sampled area বা rinse volume।
- Sampling technique ও operator consistency।
- Extraction এবং sample preparation।
- Collection ও storage-এর সময় residue-এর stability।
- Recovery calculation এবং প্রযোজ্য ক্ষেত্রে justified correction।

Acceptance limit-এর কাছাকাছি relevant concentration-এ recovery প্রদর্শন করা উচিত। Recovery performance গ্রহণের rationale থাকতে হবে; সব method-এর জন্য একই arbitrary percentage ব্যবহার করবেন না।

## ১০. Analytical Method ও Method Suitability
Residue অনুযায়ী analytical method নির্বাচন করতে হবে এবং established acceptance criteria যাচাইয়ের জন্য method-এর যথেষ্ট sensitivity ও specificity থাকতে হবে।

সম্ভাব্য technique:
- নির্দিষ্ট API বা related compound-এর জন্য HPLC বা UPLC।
- Specificity ও sensitivity যথেষ্ট হলে UV/visible spectrophotometry।
- উপযুক্ত organic residue-এর জন্য justified non-specific method হিসেবে Total Organic Carbon (TOC)।
- প্রাসঙ্গিক cleaning-agent বা rinse endpoint-এর জন্য conductivity বা pH।
- Bioburden বা justified microbiological assessment-এর জন্য microbiological method।

Specificity, accuracy, precision, range, detection limit, quantitation limit, sample stability এবং swab material, solvent বা cleaning-agent-এর interference মূল্যায়ন করতে হবে। Analytical method-এর Limit of Detection (LOD) ও Limit of Quantitation (LOQ) residue limit ও sampling process-এর উপযোগী হওয়া জরুরি। যে method প্রয়োজনীয় মাত্রা নির্ভরযোগ্যভাবে শনাক্ত করতে পারে না, সেটি দিয়ে কাঙ্ক্ষিত conclusion সমর্থন করা যাবে না।

## ১১. Cleaning Validation Protocol
Study শুরু হওয়ার আগে protocol অনুমোদিত হতে হবে। এতে সাধারণত থাকবে:
১. Objective, scope ও validation strategy।  
২. Equipment identification, drawing ও surface-area basis।  
৩. Worst-case rationale-সহ product ও cleaning-agent নির্বাচন।  
৪. Responsibility ও required training।  
৫. Approved cleaning SOP ও critical parameter।  
৬. প্রযোজ্য ক্ষেত্রে dirty-hold ও clean-hold time study design।  
৭. Sampling location, method ও rationale।  
৮. প্রযোজ্য swab/rinse recovery study requirement।  
৯. Analytical method, sample handling ও LOD/LOQ।  
১০. বৈজ্ঞানিকভাবে justified acceptance criteria।  
১১. Rationale-সহ cleaning run-এর সংখ্যা ও sequence।  
১২. Deviation management ও retest rule।  
১৩. Data review, report approval ও revalidation trigger।

Successful run-এর সংখ্যা risk, process knowledge, variability এবং applicable guidance বা site requirement অনুযায়ী justified হতে হবে। নির্দিষ্ট সংখ্যক consecutive run সব পরিস্থিতিতে যথেষ্ট—এমন ধরে নেওয়া যাবে না।

## ১২. Routine বা Justified Challenging Condition-এ Study পরিচালনা
Validation study-তে প্রকৃত equipment use এবং approved cleaning procedure প্রতিফলিত হওয়া উচিত। অস্বাভাবিকভাবে ছোট batch, অতিরিক্ত pre-cleaning, বাড়তি manual step বা routine-এর বাইরে সহজ condition ব্যবহার করে study সহজ করা যাবে না।

Execution-এর সময়:
- Equipment ও product identity নিশ্চিত করুন।
- Production শেষ ও cleaning শুরুর সময় নথিভুক্ত করুন।
- Cleaning-agent preparation ও critical parameter যাচাই করুন।
- প্রতিটি required cleaning step ও operator record করুন।
- পূর্বনির্ধারিত location inspect ও sample করুন।
- Sample identity, chain of custody ও storage condition বজায় রাখুন।
- Raw data কাজের সময়ই নথিভুক্ত করুন।
- Deviation ও অপ্রত্যাশিত observation তদন্ত করুন।

Manual cleaning-এর ক্ষেত্রে প্রাসঙ্গিক হলে operator-to-operator variability মূল্যায়ন করুন। Automated cleaning-এর ক্ষেত্রে critical cycle parameter, coverage ও normal operating range যাচাই করুন।

## ১৩. Microbiological বিবেচনা
Cleaning programme-এ microbial contamination এবং cleaning-এর পর microbial proliferation-এর সম্ভাবনা বিবেচনা করতে হবে। Water quality, product residue, equipment design, drying, storage, clean-hold time এবং intended product—সবই প্রাসঙ্গিক হতে পারে।

Microbiological sampling ও acceptance criteria risk-based এবং product/process-এর উপযোগী হতে হবে। Cleaning, sanitisation ও sterilisation আলাদা কার্যক্রম: cleaning residue অপসারণ করে, sanitisation microbial contamination কমায় এবং sterilisation হলো নির্ধারিত assurance level-এ viable microorganism নির্মূলের জন্য validated process। একটিকে অন্যটির বিকল্প ধরে নেওয়া যাবে না।

Equipment এমনভাবে সংরক্ষণ করতে হবে যাতে recontamination বা microbial growth প্রতিরোধ হয়। Stagnant water ও অনিয়ন্ত্রিত storage condition এড়িয়ে চলুন।

## ১৪. Deviation, Failure ও “Cleaning Until Clean”
Sample acceptance criterion অতিক্রম করলে বা cleaning cycle ব্যর্থ হলে:
- Original result নথিভুক্ত ও সংরক্ষণ করুন।
- Product, equipment ও সম্ভাব্য cross-contamination impact মূল্যায়ন করুন।
- Cleaning procedure, operator, equipment, sampling, analytical method ও utility তদন্ত করুন।
- Root cause এবং অন্য equipment বা batch প্রভাবিত হয়েছে কি না নির্ধারণ করুন।
- প্রয়োজন অনুযায়ী correction ও CAPA নিন।
- কেবল approved procedure অনুযায়ী পুনরায় cleaning করুন এবং ঘটনাটি নথিভুক্ত করুন।
- Revalidation বা অতিরিক্ত verification দরকার কি না মূল্যায়ন করুন।

Investigation ও পূর্বনির্ধারিত rule ছাড়া pass result না আসা পর্যন্ত বারবার cleaning ও sampling করা validation-এর গ্রহণযোগ্য বিকল্প নয়। Failed result বাদ দেবেন না বা পরে limit পরিবর্তন করবেন না।

## ১৫. Cleaning Validation Report ও Lifecycle Maintenance
Final report-এ protocol, execution, result, deviation, recovery data, analytical method suitability, acceptance-criteria assessment, limitation ও conclusion-এর সারাংশ থাকা উচিত। Validated state কোন product, equipment, cleaning procedure ও operating condition-এর জন্য প্রযোজ্য—তা স্পষ্ট করতে হবে।

Validation-এর পর নিয়ন্ত্রণ বজায় রাখতে:
- Approved SOP নিয়মিত অনুসরণ।
- Cleaning record ও equipment cleanliness-status identification।
- Result, deviation ও trend-এর periodic review।
- যুক্তিসংগত frequency-তে ongoing verification।
- Training ও competency assessment।
- Equipment ও cleaning system maintenance।
- Cleaning-agent ও water quality control।
- Change control এবং worst-case assumption পুনর্মূল্যায়ন।
- Change, failure, adverse trend বা নতুন risk অনুযায়ী revalidation বা targeted verification।

প্রতিটি process-এর জন্য একই নির্দিষ্ট সময় পরপর revalidation বাধ্যতামূলক—এমন নয়। পদ্ধতি ও frequency evidence-সমর্থিত, risk-based এবং applicable requirement-এর সঙ্গে সামঞ্জস্যপূর্ণ হওয়া উচিত।

## ১৬. Change Control-এর Trigger
প্রাসঙ্গিক পরিবর্তন হলে cleaning validation strategy পুনর্মূল্যায়ন করুন। যেমন:
- নতুন product, formulation, strength বা process।
- নতুন equipment বা equipment-train modification।
- Product-contact surface material বা finish পরিবর্তন।
- Cleaning-agent, concentration বা supplier পরিবর্তন।
- Manual বা CIP procedure সংশোধন।
- Batch size বা campaign length পরিবর্তন।
- Analytical method বা sampling technique পরিবর্তন।
- Significant repair, relocation বা utility change।
- বারবার cleaning failure, residue trend বা microbial issue।

Impact assessment নথিভুক্ত করে নির্ধারণ করুন বিদ্যমান evidence এখনও যথেষ্ট কি না, targeted verification যথেষ্ট কি না, নাকি অতিরিক্ত validation দরকার।

## ১৭. ব্যবহারিক উদাহরণ: Shared Tablet Manufacturing Equipment
একটি প্রতিষ্ঠানে একই equipment ব্যবহার করে দুটি tablet product তৈরি হয়। Product A-এর residue নির্বাচিত cleaning medium-এ Product B-এর তুলনায় কম soluble।

Risk-based study-তে:
১. দুই product-এর toxicological ও pharmacological hazard মূল্যায়ন।  
২. Solubility, cleanability ও residue-drying behaviour তুলনা।  
৩. সংশ্লিষ্ট equipment train-এর জন্য justified worst-case product নির্বাচন।  
৪. Cleaning step, detergent concentration, water quality, time, temperature ও mechanical action নির্ধারণ।  
৫. Compression tooling interface, seal, discharge point ও transfer connection-এর মতো কঠিন স্থান চিহ্নিত।  
৬. বৈজ্ঞানিকভাবে justified residue limit ও উপযুক্ত analytical method নির্ধারণ।  
৭. Representative surface-এ swab recovery প্রদর্শন এবং inaccessible area-এর জন্য justified হলে rinse sampling।  
৮. Representative condition-এ approved procedure পরিচালনা।  
৯. Procedure validated ঘোষণা করার আগে সব result ও deviation review।

এটি কেবল উদাহরণ। প্রকৃত limit, sampling location, method ও run-এর সংখ্যা product-specific evidence এবং applicable requirement অনুযায়ী নির্ধারণ করতে হবে।

## ১৮. যেসব সাধারণ ভুল এড়াতে হবে
- Visual cleanliness-কে একমাত্র acceptance criterion ধরা।
- বৈজ্ঞানিক rationale ছাড়া universal residue limit ব্যবহার।
- শুধু dose বা potency দেখে worst-case product নির্বাচন।
- Cleaning-agent ও microbiological residue উপেক্ষা।
- Sampling location-এর rationale না থাকা।
- Recovery study ছাড়া swab বা rinse method ব্যবহার।
- Limit-এর জন্য যথেষ্ট sensitive নয় এমন analytical method ব্যবহার।
- Routine SOP থেকে ভিন্ন procedure validate করা।
- কৃত্রিমভাবে সহজ study condition ব্যবহার।
- Dirty-hold ও clean-hold time উপেক্ষা।
- Sample pass না করা পর্যন্ত বারবার cleaning।
- Product, equipment বা procedure পরিবর্তনের পর reassessment না করা।

## ১৯. ব্যবহারিক Cleaning Validation Checklist
- Equipment ও product scope নির্ধারিত?
- Shared/dedicated status ও contamination risk মূল্যায়িত?
- Product ও equipment worst-case rationale নথিভুক্ত?
- Cleaning SOP অনুমোদিত এবং routine practice-এর representative?
- Cleaning-agent preparation ও critical parameter নির্ধারিত?
- Dirty-hold ও clean-hold period justified?
- Sampling location ও method-এর বৈজ্ঞানিক rationale আছে?
- প্রযোজ্য ক্ষেত্রে swab/rinse recovery study সম্পন্ন?
- Analytical method-এর specificity ও sensitivity উপযুক্ত?
- LOD/LOQ acceptance criteria-এর উপযোগী?
- Residue ও microbiological limit বৈজ্ঞানিকভাবে justified?
- Execution-এর আগে protocol অনুমোদিত?
- Representative condition-এ study সম্পন্ন?
- Deviation তদন্ত এবং original data সংরক্ষিত?
- Final report অনুমোদিত এবং limitation নির্ধারিত?
- Routine monitoring, change control ও lifecycle review প্রতিষ্ঠিত?

## ২০. বাংলাদেশের Regulatory Context
বাংলাদেশের pharmaceutical manufacturer-দের বর্তমান DGDA requirement, প্রযোজ্য জাতীয় আইন, licence condition এবং অনুমোদিত pharmaceutical quality system অনুযায়ী আইনগত ও inspection obligation নির্ধারণ করতে হবে। WHO, EU GMP ও FDA-এর reference technical guidance হিসেবে সহায়ক হতে পারে; তবে বাংলাদেশে এগুলোর আইনগত অবস্থান ও প্রযোজ্যতা যাচাই করতে হবে। বিদেশি agency-এর guidance-কে বাংলাদেশের আইন হিসেবে উপস্থাপন করবেন না।

## মূল কথা
- Cleaning validation প্রমাণ করে যে অনুমোদিত procedure ধারাবাহিকভাবে প্রাসঙ্গিক residue নিয়ন্ত্রণ করতে পারে।
- Strategy risk-based এবং product/equipment-specific হওয়া উচিত।
- Residue limit বৈজ্ঞানিকভাবে justified হতে হবে; universal shortcut গ্রহণযোগ্য নয়।
- Visual inspection গুরুত্বপূর্ণ, তবে একা যথেষ্ট নয়।
- Swab ও rinse sampling-এর সুবিধা ও সীমাবদ্ধতা আলাদা; recovery গুরুত্বপূর্ণ।
- Analytical method নির্ধারিত limit যাচাইয়ের উপযোগী হতে হবে।
- Dirty-hold time, clean-hold time ও microbiological risk বিবেচনা জরুরি।
- Validation হলো lifecycle activity; routine control, verification ও change management দিয়ে তা বজায় রাখতে হয়।

## তথ্যসূত্র
১. WHO. **WHO good manufacturing practices: validation**, WHO Technical Report Series No. 1019, Annex 3 (2019)—cleaning validation, protocol, sampling ও residue limit-সংক্রান্ত নির্দেশনা। https://www.who.int/docs/default-source/medicines/norms-and-standards/guidelines/production/trs1019-annex3-gmp-validation.pdf  
২. European Commission. **EudraLex Volume 4, EU Guidelines for Good Manufacturing Practice, Annex 15: Qualification and Validation**, section 10, Cleaning Validation (2015)। https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en  
৩. US FDA. **Questions and Answers on Current Good Manufacturing Practice Requirements: Equipment**—cleaning validation ও scientifically justified residue limit সম্পর্কে। https://www.fda.gov/drugs/guidances-drugs/questions-and-answers-current-good-manufacturing-practice-requirements-equipment  
৪. US FDA. **Q7 Good Manufacturing Practice Guidance for Active Pharmaceutical Ingredients**, section 12.7, Cleaning Validation। https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q7a-good-manufacturing-practice-guidance-active-pharmaceutical-ingredients

**শিক্ষামূলক সতর্কীকরণ:** এই নিবন্ধটি সাধারণ শিক্ষামূলক উদ্দেশ্যে তৈরি। এটি প্রযোজ্য আইন, regulatory advice, প্রতিষ্ঠানের অনুমোদিত procedure, qualified toxicological assessment অথবা অনুমোদিত Quality Unit-এর সিদ্ধান্তের বিকল্প নয়।