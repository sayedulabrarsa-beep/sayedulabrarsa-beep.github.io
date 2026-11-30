#!/usr/bin/env python3
"""Builds the DGDA bioequivalence-notice article (EN + BN) from the bioequivalence pages' shell. Run from repo root."""
import re, json, html, pathlib
R = pathlib.Path('.')
SLUG = 'dgda-bioequivalence-notice-2026-explained'
SLUG_BN = SLUG + '-bangla'
BASE = 'https://sayedulabrar.site'
IMG = '/assets/img/blog/dgda-be-notice/'
V = '?v=dn-20261130'
TPL = {'en': R / 'blog/bioequivalence-studies-how-generic-medicines-compared/index.html',
       'bn': R / 'blog/bioequivalence-studies-how-generic-medicines-compared-bangla/index.html'}
def esc(s): return html.escape(s, quote=True)

C = {
'en': dict(
 title='DGDA Bioequivalence Notice 2026: What It Says and What Comes Next',
 h1='DGDA Makes Bioequivalence Studies Mandatory: What the Notice Says and What Comes Next',
 short='DGDA’s 29 November 2026 notice on bioequivalence (BE) studies, explained in simple words: who is affected, what is required, what is not yet stated and what may happen next.',
 sub='The DGDA notice on bioequivalence (BE) studies, explained simply, with the open questions and what may come next.',
 desc='DGDA’s 29 Nov 2026 notice makes BE study reports mandatory for new molecules and generic products. What it requires, what it leaves open and what may come next.',
 kw=['DGDA bioequivalence notice','bioequivalence study Bangladesh','BE study mandatory','DGDA notice 2026','generic medicine registration Bangladesh','WHO TRS 1003 Annex 6','WHO TRS 1052 Annex 7','CRO Bangladesh'],
 eyebrow='PHARMA BLOG · REGULATORY NEWS · 6 MIN READ',
 tag='Regulatory News', pub='30 November 2026', mins='6 min read', lead_by='By', role='Pharmacist', published='Published',
 lead='On 29 November 2026 the Directorate General of Drug Administration (DGDA) issued a notice to all licensed pharmaceutical manufacturers in Bangladesh: bioequivalence (BE) study information and reports are now mandatory for new molecule registration and for generic (multisource) products. This article explains what the notice says in plain words, what it leaves open and what may come next.',
 quick='<strong>In brief:</strong> The notice applies from its date of publication. New molecule applications need a full BE report from a DGDA-approved CRO, to WHO standards. Generic products, especially oral solids, modified-release products, oral suspensions, patches and implants, follow WHO TRS 1003 Annex 6 and TRS 1052 Annex 7, and BE is required for the other categories too. Deadlines for products already on the market are not stated.',
 toc_t='In this article', toc=[('what-happened','What DGDA announced'),('what-it-requires','What companies must do'),('plain-words','In simple words'),('not-said','What the notice does not say'),('what-next','What may come next'),('patients','What it means for patients'),('faqs','FAQs'),('references','References')],
 alt_cover='Bioequivalence studies are now mandatory: a notice sheet with a BE stamp above a balance holding a test (T) and a reference (R) product. By pharmacist Sayedul Abrar.',
 cap_cover='A DGDA notice, a BE stamp and the test-versus-reference comparison at the heart of every BE study. Illustration.',
 alt_says='What the DGDA notice requires: card 1, a full BE report with new molecule registration from a DGDA-approved CRO; card 2, BE for generic multisource products, especially oral solids, modified-release, suspensions, patches and implants.',
 cap_says='The two requirements in the notice, in one picture. Illustration.',
 alt_next='What the DGDA notice does not say yet: deadline for existing products, list of approved CROs, exemptions or biowaivers, and rollout steps.',
 cap_next='Questions the notice leaves open. Illustration.',
 s1_h='1. What did DGDA announce?',
 s1=['The notice is dated 29 November 2026 and was issued by the Director General of DGDA. It is addressed to all licensed pharmaceutical manufacturers and cites the licensing authority’s power, under Section 22(10) of the Drug and Cosmetics Act, 2023, to require clinical trial or bioequivalence (BE) study information and reports when a drug is registered or marketed. The notice makes that submission mandatory.',
     'It says the aim is to implement the provision and to ensure the quality, safety and efficacy of medicines made in the country, and that manufacturers must follow its directions from the date of the notice.'],
 s1_note='<strong>About the source:</strong> This article is based on a copy of the notice shared with the author. I have not yet confirmed it on DGDA’s own website. Please check the original with DGDA or your regulatory affairs team before acting on it.',
 s2_h='2. What must companies do?',
 s2_fig=True,
 s2_cap='The notice sets out two directions:',
 tbl_cap='The two directions in the notice',
 tbl_h=('Case','What the notice says'),
 tbl=[('New molecule registration','Every application for registering a new molecule must come with a full BE study report. The study must be run by a CRO (contract research organisation) approved by DGDA, to WHO standards.'),
      ('Generic and dosage forms','All multisource (generic) pharmaceutical products must follow the WHO TRS 1003 Annex 6 and TRS 1052 Annex 7 guidelines, with special mention of immediate-release solid oral products, modified-release oral products, oral suspensions, transdermal patches and implants. The notice adds that BE studies are required for all other categories as well.')],
 s2_after='The notice names the WHO documents by number. For the technical requirements, read those guidelines and DGDA’s own clinical trial guideline, not this summary.',
 s3_h='3. In simple words',
 s3=['<li><strong>Same ingredient is not enough proof.</strong> Two tablets can contain the same active ingredient and strength, yet release and absorb the drug differently because of their formulation.</li>',
     '<li><strong>A BE study tests that.</strong> Volunteers take the test product and the reference product, blood levels are measured, and the results are compared statistically.</li>',
     '<li><strong>The notice makes the evidence compulsory</strong> for new molecules and for generic products, instead of leaving it to the regulator’s case-by-case request.</li>',
     '<li><strong>It does not replace quality systems.</strong> GMP, batch testing and stability data still apply.</li>'],
 s3_after='For the science behind it, see <a href="/blog/bioequivalence-studies-how-generic-medicines-compared/">Bioequivalence Studies: How Are Generic Medicines Compared?</a>',
 s4_h='4. What does the notice not say?',
 s4_fig=True,
 s4_intro='A one-page notice cannot answer everything. These points are not stated in the copy I saw:',
 s4=['<li><strong>Existing products.</strong> No transition period or deadline is mentioned for products that are already registered and on the market.</li>',
     '<li><strong>Approved CROs.</strong> No list of DGDA-approved CROs or clinical units is attached. DGDA’s published GCP guideline describes an approval pathway, but the notice itself names none.</li>',
     '<li><strong>Exemptions.</strong> Biowaivers are not mentioned. The notice cites WHO TRS 1052 Annex 7, which is the WHO guidance on BCS-based biowaivers, so waivers may remain relevant for some products, but DGDA has not said so.</li>',
     '<li><strong>The new-molecule wording.</strong> The sentence about drugs “approved” by the drug regulator can be read in more than one way. Ask DGDA which applications it covers.</li>',
     '<li><strong>How it will be rolled out:</strong> which dosage forms go first, how reports are reviewed, and what happens to pending applications.</li>'],
 s5_h='5. What may come next?',
 s5_intro='Nothing below has been announced. These are reasonable things to watch for, and where I am inferring, I say so.',
 s5=['<li><strong>Clarification from DGDA.</strong> A follow-up circular, FAQ or meeting with industry bodies would be a natural way to settle the open points above. Whether and when this happens is not known.</li>',
     '<li><strong>CRO and laboratory approvals.</strong> Because studies must be run by DGDA-approved CROs, the approved list and each CRO’s scope will matter a great deal.</li>',
     '<li><strong>Company planning (my inference).</strong> Manufacturers may prioritise products by dosage form, volume and export plans, and may budget more time and cost for registrations.</li>',
     '<li><strong>Demand for skills (my inference).</strong> Clinical pharmacokinetics, bioanalytical methods and validation, biostatistics, regulatory affairs, QA and QC are likely to see more work.</li>',
     '<li><strong>Capacity.</strong> Whether the country has enough approved CROs and bioanalytical capacity for all products is an open question. I do not have verified figures, so I am not quoting any.</li>'],
 s6_h='6. What does it mean for patients and pharmacists?',
 s6=['The notice is a regulatory step. It does not recall any medicine and does not mean that medicines on the shelf today are unsafe or ineffective.',
     'Patients should not stop or switch a prescribed medicine because of this notice. Ask the prescriber or pharmacist if you have a concern. Over time, more BE evidence may support confidence in generic products, but a BE study is one part of quality, not a guarantee on its own.'],
 take_h='Key takeaways',
 take=['The notice is dated 29 November 2026 and applies from its date of publication.','New molecule applications need a full BE report from a DGDA-approved CRO, to WHO standards.','Generic (multisource) products follow WHO TRS 1003 Annex 6 and TRS 1052 Annex 7, and BE is required for other categories too.','Deadlines for existing products, approved CROs and any exemptions are not stated.','Nothing changes at the pharmacy today, and BE does not replace GMP or quality control.'],
 faq=[('Is the notice effective immediately?','It says companies must follow its directions from the date of the notice. It does not state a separate transition period for products already registered.'),
      ('Which standards does it refer to?','WHO TRS 1003 Annex 6 and WHO TRS 1052 Annex 7. Read the WHO documents for the technical requirements.'),
      ('Does every generic now need a BE study?','The notice says BE is required for all multisource (generic) products and for other categories as well. It does not mention exemptions, so confirm the exact scope with DGDA.'),
      ('Does this mean current generics are unsafe?','No. The notice is about regulatory evidence going forward and does not say any medicine is unsafe.'),
      ('Does BE replace GMP or quality testing?','No. GMP, product quality testing and stability studies are separate requirements.'),
      ('Should I stop or change my medicine?','No. Do not change a prescribed medicine because of this notice. Speak with your prescriber or pharmacist if you have questions.')],
 refs=['<li id="ref-1"><strong>DGDA Bangladesh.</strong> Notice on bioequivalence (BE) study requirements, dated 29 November 2026. Copy shared with the author; original to be verified with DGDA.</li>',
       '<li id="ref-2"><strong>DGDA Bangladesh.</strong> <em>Guidelines for Good Clinical Practice for Trials on Pharmaceutical Products</em>, Version 02, Annexure 3 (2023). <a href="https://dgda.gov.bd/sites/default/files/files/dgda.portal.gov.bd/policies/30420810_6a2d_445e_8424_958a1f66a710/2024-04-21-10-19-4da0799654c690c55b8512897ae90f8f.pdf" target="_blank" rel="noopener noreferrer">Official PDF</a>.</li>',
       '<li id="ref-3"><strong>WHO.</strong> <em>TRS 1052, Annex 7: BCS-based biowaivers</em> (2024). <a href="https://www.who.int/publications/m/item/trs1052-annex-7" target="_blank" rel="noopener noreferrer">WHO publication</a>.</li>',
       '<li id="ref-4"><strong>ICH.</strong> <em>M13A: Bioequivalence for Immediate-Release Solid Oral Dosage Forms</em> (2024). <a href="https://database.ich.org/sites/default/files/ICH_M13A_Step4_Guideline_2024_0723.pdf" target="_blank" rel="noopener noreferrer">Official guideline</a>.</li>'],
 refnote='Notice details were read from a copy shared with the author on 30 November 2026. Verify the original and any later DGDA clarification.',
 disc='<strong>Educational disclaimer:</strong> This article is a plain-language summary, not legal or regulatory advice and not advice to change any prescribed medicine. Check the original notice and consult your regulatory affairs team.',
 rel=[('/blog/bioequivalence-studies-how-generic-medicines-compared/','Bioequivalence Studies: How Are Generic Medicines Compared?'),('/blog/bioavailability-explained/','Bioavailability'),('/blog/generic-name-vs-brand-name/','Generic Name vs Brand Name'),('/blog/good-manufacturing-practices-gmp-pharmaceutical-quality/','Good Manufacturing Practices (GMP)')],
 rel_h='Related reading', faq_h='Frequently asked questions', ref_h='References and further reading',
 lang_en='English', lang_bn='বাংলা', switch='Article language',
 ogalt='Bioequivalence studies are now mandatory: a DGDA notice sheet with a BE stamp above a balance holding a test (T) and a reference (R) product.',
 locale='en_BD', inl='en-BD', toc_aria='In this article'),
'bn': dict(
 title='DGDA বায়োইকুইভ্যালেন্স বিজ্ঞপ্তি ২০২৬: কী বলা হয়েছে, সামনে কী?',
 h1='DGDA-র নতুন বিজ্ঞপ্তি: বায়োইকুইভ্যালেন্স স্টাডি এখন বাধ্যতামূলক—কী বলা হয়েছে, সামনে কী?',
 short='২৯ নভেম্বর ২০২৬ তারিখের DGDA বিজ্ঞপ্তি সহজ ভাষায়: কারা প্রভাবিত, কী করতে হবে, কী এখনো বলা হয়নি এবং সামনে কী হতে পারে।',
 sub='Bioequivalence (BE) স্টাডি নিয়ে DGDA-র বিজ্ঞপ্তি সহজ ভাষায়, সঙ্গে খোলা প্রশ্ন ও সামনের সম্ভাবনা।',
 desc='২৯ নভেম্বর ২০২৬-এর DGDA বিজ্ঞপ্তিতে নতুন molecule ও জেনেরিক পণ্যে BE study report বাধ্যতামূলক। কী বলা হয়েছে, কী বাকি, সামনে কী হতে পারে।',
 kw=['DGDA বায়োইকুইভ্যালেন্স বিজ্ঞপ্তি','বায়োইকুইভ্যালেন্স স্টাডি বাংলাদেশ','BE study বাধ্যতামূলক','DGDA বিজ্ঞপ্তি ২০২৬','জেনেরিক ওষুধ নিবন্ধন','WHO TRS 1003 Annex 6','WHO TRS 1052 Annex 7','CRO বাংলাদেশ'],
 eyebrow='ফার্মা ব্লগ · নিয়ন্ত্রক সংবাদ · ৬ মিনিট',
 tag='নিয়ন্ত্রক সংবাদ', pub='৩০ নভেম্বর ২০২৬', mins='পড়তে প্রায় ৬ মিনিট', lead_by='লেখক:', role='ফার্মাসিস্ট', published='প্রকাশিত',
 lead='২৯ নভেম্বর ২০২৬ তারিখে ঔষধ প্রশাসন অধিদপ্তর (DGDA) দেশের সব লাইসেন্সপ্রাপ্ত ওষুধ উৎপাদনকারী প্রতিষ্ঠানকে একটি বিজ্ঞপ্তি দিয়েছে: নতুন molecule নিবন্ধন এবং জেনেরিক (multisource) পণ্যের ক্ষেত্রে bioequivalence (BE) study-র তথ্য ও প্রতিবেদন এখন বাধ্যতামূলক। বিজ্ঞপ্তিতে কী বলা হয়েছে, কী বলা হয়নি এবং সামনে কী হতে পারে, এই লেখায় সহজ ভাষায় তা বলা হলো।',
 quick='<strong>সংক্ষেপে:</strong> বিজ্ঞপ্তি প্রকাশের তারিখ থেকে কার্যকর। নতুন molecule-এর আবেদনে DGDA-অনুমোদিত CRO-র করা পূর্ণ BE প্রতিবেদন লাগবে, WHO-এর মানদণ্ড অনুযায়ী। জেনেরিক পণ্য, বিশেষ করে oral solid, modified-release, oral suspension, patch ও implant, WHO TRS 1003 Annex 6 ও TRS 1052 Annex 7 অনুসরণ করবে; অন্য ক্যাটাগরিতেও BE আবশ্যক। বাজারে থাকা পণ্যের সময়সীমা বলা হয়নি।',
 toc_t='এই প্রবন্ধে', toc=[('what-happened','DGDA কী ঘোষণা করেছে'),('what-it-requires','কোম্পানিকে কী করতে হবে'),('plain-words','সহজ ভাষায়'),('not-said','যা বিজ্ঞপ্তিতে নেই'),('what-next','সামনে কী হতে পারে'),('patients','রোগীদের জন্য এর অর্থ'),('faqs','প্রশ্নোত্তর'),('references','তথ্যসূত্র')],
 alt_cover='বায়োইকুইভ্যালেন্স স্টাডি এখন বাধ্যতামূলক: BE সিলসহ একটি বিজ্ঞপ্তির পাতা, নিচে test (T) ও reference (R) পণ্য নিয়ে একটি দাঁড়িপাল্লা। ফার্মাসিস্ট সাইয়্যেদুল আবরার।',
 cap_cover='DGDA বিজ্ঞপ্তি, BE সিল এবং প্রতিটি BE study-র মূল বিষয়: test বনাম reference তুলনা। চিত্র।',
 alt_says='DGDA বিজ্ঞপ্তিতে কী আছে: কার্ড ১, নতুন molecule নিবন্ধনে DGDA-অনুমোদিত CRO-র পূর্ণ BE প্রতিবেদন; কার্ড ২, জেনেরিক multisource পণ্যে BE, বিশেষ করে oral solid, modified-release, suspension, patch ও implant।',
 cap_says='বিজ্ঞপ্তির দুটি নির্দেশনা এক ছবিতে। চিত্র।',
 alt_next='DGDA বিজ্ঞপ্তিতে যা এখনো নেই: বিদ্যমান পণ্যের সময়সীমা, অনুমোদিত CRO-র তালিকা, ছাড় বা biowaiver এবং বাস্তবায়নের ধাপ।',
 cap_next='বিজ্ঞপ্তি যেসব প্রশ্ন খোলা রেখেছে। চিত্র।',
 s1_h='১. DGDA কী ঘোষণা করেছে?',
 s1=['বিজ্ঞপ্তিটির তারিখ ২৯ নভেম্বর ২০২৬; এটি DGDA-র মহাপরিচালকের পক্ষ থেকে দেওয়া। এর প্রাপক সব লাইসেন্সপ্রাপ্ত ওষুধ উৎপাদনকারী প্রতিষ্ঠান। এতে ঔষধ ও কসমেটিকস আইন, ২০২৩-এর ধারা ২২(১০)-এর কথা বলা হয়েছে, যার আওতায় ওষুধ নিবন্ধন বা বাজারজাতকরণের সময় লাইসেন্সিং কর্তৃপক্ষ clinical trial বা bioequivalence (BE) study-র তথ্য ও প্রতিবেদন চাইতে পারে। বিজ্ঞপ্তিতে এই জমা দেওয়া বাধ্যতামূলক করা হয়েছে।',
     'বিজ্ঞপ্তি অনুযায়ী উদ্দেশ্য হলো এই বিধানের বাস্তবায়ন এবং দেশে উৎপাদিত ওষুধের মান, নিরাপত্তা ও কার্যকারিতা নিশ্চিত করা। প্রকাশের তারিখ থেকেই নির্দেশনা মানতে হবে।'],
 s1_note='<strong>সূত্র সম্পর্কে:</strong> লেখাটি লেখকের কাছে পাঠানো বিজ্ঞপ্তির একটি কপির ওপর ভিত্তি করে। DGDA-র নিজস্ব ওয়েবসাইটে আমি এখনো এটি যাচাই করিনি। কাজে লাগানোর আগে DGDA বা আপনার regulatory affairs টিমের কাছ থেকে মূল কপি দেখে নিন।',
 s2_h='২. কোম্পানিকে কী করতে হবে?',
 s2_fig=True,
 s2_cap='বিজ্ঞপ্তিতে দুটি নির্দেশনা আছে:',
 tbl_cap='বিজ্ঞপ্তির দুটি নির্দেশনা',
 tbl_h=('ক্ষেত্র','বিজ্ঞপ্তিতে যা বলা হয়েছে'),
 tbl=[('নতুন molecule নিবন্ধন','নতুন molecule নিবন্ধনের প্রতিটি আবেদনের সঙ্গে পূর্ণ BE study প্রতিবেদন দিতে হবে। স্টাডিটি করতে হবে DGDA-অনুমোদিত CRO (contract research organisation) দিয়ে, WHO-এর মানদণ্ড অনুযায়ী।'),
      ('জেনেরিক ও ডোজ ফর্ম','সব multisource (জেনেরিক) পণ্যকে WHO TRS 1003 Annex 6 ও TRS 1052 Annex 7 নির্দেশিকা মানতে হবে; বিশেষভাবে উল্লেখ আছে immediate-release solid oral, modified-release oral, oral suspension, transdermal patch ও implant। বিজ্ঞপ্তিতে আরও বলা হয়েছে, অন্য সব ক্যাটাগরির ক্ষেত্রেও BE study আবশ্যক।')],
 s2_after='বিজ্ঞপ্তিতে WHO নথিগুলো নম্বর ধরে উল্লেখ আছে। কারিগরি শর্তের জন্য এই সারসংক্ষেপ নয়, ওই নির্দেশিকা ও DGDA-র নিজস্ব clinical trial guideline পড়ুন।',
 s3_h='৩. সহজ ভাষায়',
 s3=['<li><strong>একই উপাদান থাকলেই যথেষ্ট প্রমাণ নয়।</strong> দুটি ট্যাবলেটে একই active ingredient ও strength থাকতে পারে, তবু formulation আলাদা হলে ওষুধ ছাড়ার ও শোষণের ধরন আলাদা হতে পারে।</li>',
     '<li><strong>BE study এটাই পরীক্ষা করে।</strong> স্বেচ্ছাসেবকরা test ও reference পণ্য নেন, রক্তে ওষুধের মাত্রা মাপা হয়, তারপর ফল পরিসংখ্যানগতভাবে তুলনা করা হয়।</li>',
     '<li><strong>বিজ্ঞপ্তিটি এই প্রমাণ বাধ্যতামূলক করেছে</strong> নতুন molecule ও জেনেরিক পণ্যের জন্য; আগে এটি ছিল নিয়ন্ত্রকের কেস-বাই-কেস চাওয়ার ওপর নির্ভরশীল।</li>',
     '<li><strong>এটি মান ব্যবস্থার বিকল্প নয়।</strong> GMP, batch testing ও stability data আগের মতোই প্রযোজ্য।</li>'],
 s3_after='পেছনের বিজ্ঞান জানতে পড়ুন <a href="/blog/bioequivalence-studies-how-generic-medicines-compared-bangla/">বায়োইকুইভ্যালেন্স স্টাডি: জেনেরিক ওষুধ কীভাবে তুলনা করা হয়?</a>',
 s4_h='৪. বিজ্ঞপ্তিতে কী নেই?',
 s4_fig=True,
 s4_intro='এক পাতার বিজ্ঞপ্তি সব প্রশ্নের উত্তর দিতে পারে না। আমি যে কপিটি দেখেছি, তাতে নিচের বিষয়গুলো বলা নেই:',
 s4=['<li><strong>বিদ্যমান পণ্য।</strong> যেসব পণ্য ইতিমধ্যে নিবন্ধিত ও বাজারে আছে, তাদের জন্য কোনো transition period বা সময়সীমা উল্লেখ নেই।</li>',
     '<li><strong>অনুমোদিত CRO।</strong> DGDA-অনুমোদিত CRO বা clinical unit-এর কোনো তালিকা সংযুক্ত নেই। DGDA-র প্রকাশিত GCP নির্দেশিকায় অনুমোদনের পথ বর্ণিত আছে, কিন্তু বিজ্ঞপ্তিতে কোনো নাম নেই।</li>',
     '<li><strong>ছাড়।</strong> Biowaiver-এর কথা নেই। তবে বিজ্ঞপ্তিতে WHO TRS 1052 Annex 7 উল্লেখ আছে, যা BCS-ভিত্তিক biowaiver-এর WHO নির্দেশিকা; তাই কিছু পণ্যে waiver প্রাসঙ্গিক থাকতে পারে, কিন্তু DGDA তা বলেনি।</li>',
     '<li><strong>নতুন molecule-এর শব্দচয়ন।</strong> ওষুধ নিয়ন্ত্রণ কর্তৃপক্ষ “অনুমোদিত” অংশটি একাধিকভাবে পড়া যায়। কোন আবেদন এর আওতায় পড়ে, DGDA-কে জিজ্ঞেস করুন।</li>',
     '<li><strong>বাস্তবায়ন কীভাবে হবে:</strong> কোন ডোজ ফর্ম আগে, প্রতিবেদন কীভাবে মূল্যায়ন হবে এবং চলমান আবেদনের কী হবে।</li>'],
 s5_h='৫. সামনে কী হতে পারে?',
 s5_intro='নিচের কিছুই ঘোষিত নয়। এগুলো নজর রাখার মতো সম্ভাবনা; যেখানে আমি অনুমান করছি, সেখানে তা বলেছি।',
 s5=['<li><strong>DGDA-র স্পষ্টীকরণ।</strong> ওপরের খোলা প্রশ্নগুলো মেটাতে পরবর্তী পরিপত্র, FAQ বা শিল্প সংগঠনের সঙ্গে সভা স্বাভাবিক পথ হতে পারে। এটি হবে কি না বা কবে, জানা নেই।</li>',
     '<li><strong>CRO ও ল্যাবের অনুমোদন।</strong> স্টাডি যেহেতু DGDA-অনুমোদিত CRO-কে করতে হবে, অনুমোদিত তালিকা ও প্রতিটি CRO-র সক্ষমতার পরিধি খুব গুরুত্বপূর্ণ হবে।</li>',
     '<li><strong>কোম্পানির পরিকল্পনা (আমার অনুমান)।</strong> উৎপাদনকারীরা ডোজ ফর্ম, বিক্রির পরিমাণ ও রপ্তানি পরিকল্পনা ধরে পণ্যের অগ্রাধিকার ঠিক করতে পারে এবং নিবন্ধনের জন্য বেশি সময় ও খরচ ধরতে পারে।</li>',
     '<li><strong>দক্ষ জনবলের চাহিদা (আমার অনুমান)।</strong> Clinical pharmacokinetics, bioanalytical method ও validation, biostatistics, regulatory affairs, QA ও QC-তে কাজ বাড়ার সম্ভাবনা আছে।</li>',
     '<li><strong>সক্ষমতা।</strong> সব পণ্যের জন্য দেশে যথেষ্ট অনুমোদিত CRO ও bioanalytical সক্ষমতা আছে কি না, এটি খোলা প্রশ্ন। আমার কাছে যাচাই করা সংখ্যা নেই, তাই কোনো সংখ্যা উল্লেখ করছি না।</li>'],
 s6_h='৬. রোগী ও ফার্মাসিস্টদের জন্য এর অর্থ কী?',
 s6=['এটি একটি নিয়ন্ত্রক পদক্ষেপ। কোনো ওষুধ ফেরত নেওয়া হয়নি, আর এর অর্থ এই নয় যে এখন বাজারে থাকা ওষুধ অনিরাপদ বা অকার্যকর।',
     'এই বিজ্ঞপ্তির কারণে রোগীদের চিকিৎসকের দেওয়া ওষুধ বন্ধ বা বদলানো উচিত নয়। উদ্বেগ থাকলে চিকিৎসক বা ফার্মাসিস্টকে জিজ্ঞেস করুন। সময়ের সঙ্গে আরও BE প্রমাণ জেনেরিক পণ্যে আস্থা বাড়াতে পারে, তবে BE study মানের একটি অংশ, এককভাবে কোনো নিশ্চয়তা নয়।'],
 take_h='মূল কথা',
 take=['বিজ্ঞপ্তির তারিখ ২৯ নভেম্বর ২০২৬, প্রকাশের তারিখ থেকে কার্যকর।','নতুন molecule-এর আবেদনে DGDA-অনুমোদিত CRO-র পূর্ণ BE প্রতিবেদন লাগবে, WHO-এর মানদণ্ডে।','জেনেরিক (multisource) পণ্য WHO TRS 1003 Annex 6 ও TRS 1052 Annex 7 মানবে; অন্য ক্যাটাগরিতেও BE আবশ্যক।','বিদ্যমান পণ্যের সময়সীমা, অনুমোদিত CRO ও ছাড়ের কথা বলা নেই।','ফার্মেসিতে আজ কিছু বদলায়নি, আর BE স্টাডি GMP বা মান নিয়ন্ত্রণের বিকল্প নয়।'],
 faq=[('বিজ্ঞপ্তি কি সঙ্গে সঙ্গে কার্যকর?','বিজ্ঞপ্তিতে বলা আছে প্রকাশের তারিখ থেকে নির্দেশনা মানতে হবে। ইতিমধ্যে নিবন্ধিত পণ্যের জন্য আলাদা transition period বলা নেই।'),
      ('এতে কোন মানদণ্ডের কথা আছে?','WHO TRS 1003 Annex 6 ও WHO TRS 1052 Annex 7। কারিগরি শর্তের জন্য WHO নথিগুলো পড়ুন।'),
      ('প্রতিটি জেনেরিকের কি এখন BE study লাগবে?','বিজ্ঞপ্তিতে বলা আছে সব multisource (জেনেরিক) পণ্য ও অন্য ক্যাটাগরির জন্যও BE আবশ্যক। ছাড়ের কথা নেই, তাই সঠিক পরিধি DGDA-র কাছ থেকে নিশ্চিত করুন।'),
      ('এর মানে কি বর্তমান জেনেরিক ওষুধ অনিরাপদ?','না। বিজ্ঞপ্তিটি ভবিষ্যতের নিয়ন্ত্রক প্রমাণ নিয়ে; এতে কোনো ওষুধকে অনিরাপদ বলা হয়নি।'),
      ('BE কি GMP বা মান পরীক্ষার বিকল্প?','না। GMP, পণ্যের মান পরীক্ষা ও stability study আলাদা প্রয়োজন।'),
      ('আমি কি আমার ওষুধ বন্ধ বা বদলাব?','না। এই বিজ্ঞপ্তির কারণে চিকিৎসকের দেওয়া ওষুধ বদলাবেন না। প্রশ্ন থাকলে চিকিৎসক বা ফার্মাসিস্টের সঙ্গে কথা বলুন।')],
 refs=['<li id="ref-1"><strong>DGDA Bangladesh.</strong> Bioequivalence (BE) study সংক্রান্ত বিজ্ঞপ্তি, তারিখ ২৯ নভেম্বর ২০২৬। লেখকের কাছে পাঠানো কপি; মূল কপি DGDA থেকে যাচাই করা বাকি।</li>',
       '<li id="ref-2"><strong>DGDA Bangladesh.</strong> <em>Guidelines for Good Clinical Practice for Trials on Pharmaceutical Products</em>, Version 02, Annexure 3 (2023). <a href="https://dgda.gov.bd/sites/default/files/files/dgda.portal.gov.bd/policies/30420810_6a2d_445e_8424_958a1f66a710/2024-04-21-10-19-4da0799654c690c55b8512897ae90f8f.pdf" target="_blank" rel="noopener noreferrer">Official PDF</a>.</li>',
       '<li id="ref-3"><strong>WHO.</strong> <em>TRS 1052, Annex 7: BCS-based biowaivers</em> (2024). <a href="https://www.who.int/publications/m/item/trs1052-annex-7" target="_blank" rel="noopener noreferrer">WHO publication</a>.</li>',
       '<li id="ref-4"><strong>ICH.</strong> <em>M13A: Bioequivalence for Immediate-Release Solid Oral Dosage Forms</em> (2024). <a href="https://database.ich.org/sites/default/files/ICH_M13A_Step4_Guideline_2024_0723.pdf" target="_blank" rel="noopener noreferrer">Official guideline</a>.</li>'],
 refnote='বিজ্ঞপ্তির বিবরণ ৩০ নভেম্বর ২০২৬ তারিখে লেখকের কাছে পাঠানো কপি থেকে নেওয়া। মূল কপি ও DGDA-র পরবর্তী স্পষ্টীকরণ যাচাই করুন।',
 disc='<strong>শিক্ষামূলক বিজ্ঞপ্তি:</strong> এই লেখা সহজ ভাষার সারসংক্ষেপ; এটি আইনি বা নিয়ন্ত্রক পরামর্শ নয় এবং কোনো ওষুধ বদলানোর পরামর্শও নয়। মূল বিজ্ঞপ্তি দেখুন এবং আপনার regulatory affairs টিমের সঙ্গে কথা বলুন।',
 rel=[('/blog/bioequivalence-studies-how-generic-medicines-compared-bangla/','বায়োইকুইভ্যালেন্স স্টাডি: জেনেরিক ওষুধ কীভাবে তুলনা করা হয়?'),('/blog/bioavailability-explained-bangla/','Bioavailability'),('/blog/generic-name-vs-brand-name-bangla/','জেনেরিক নাম বনাম ব্র্যান্ড নাম'),('/blog/good-manufacturing-practices-gmp-pharmaceutical-quality-bangla/','Good Manufacturing Practices (GMP)')],
 rel_h='আরও পড়ুন', faq_h='প্রশ্নোত্তর', ref_h='তথ্যসূত্র ও আরও পড়া',
 lang_en='English', lang_bn='বাংলা', switch='প্রবন্ধের ভাষা',
 ogalt='বায়োইকুইভ্যালেন্স স্টাডি এখন বাধ্যতামূলক: BE সিলসহ DGDA বিজ্ঞপ্তির পাতা, নিচে test (T) ও reference (R) পণ্য নিয়ে একটি দাঁড়িপাল্লা।',
 locale='bn_BD', inl='bn-BD'),
}
NUM = {'en': 8, 'bn': 8}

def fig(c, name, alt, cap, lang, hero=False):
    sfx = '-bn' if lang == 'bn' else ''
    src = f'{IMG}dn-{name}{sfx}.webp{V}'
    if hero:
        return f'<figure class="hero-visual"><img src="{src}" alt="{esc(alt)}" width="1600" height="900" fetchpriority="high" decoding="async"><figcaption>{cap}</figcaption></figure>'
    return f'<figure class="be-figure"><img src="{src}" alt="{esc(alt)}" width="1600" height="900" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'

def body(lang):
    c = C[lang]; slug = SLUG if lang == 'en' else SLUG_BN
    url = f'{BASE}/blog/{slug}/'
    en_url, bn_url = f'{BASE}/blog/{SLUG}/', f'{BASE}/blog/{SLUG_BN}/'
    en_cls, bn_cls = ('class="active" aria-current="page" ', '') if lang == 'en' else ('', 'class="active" aria-current="page" ')
    h = f'<main id="main"><section class="page-head"><div class="wrap"><p class="eyebrow">{c["eyebrow"]}</p><h1>{c["h1"]}</h1><p>{c["sub"]}</p></div></section><section class="wrap"><article class="article-content">\n'
    h += f'<div class="lang-switch" aria-label="{c["switch"]}"><a {en_cls}href="{en_url}">English</a><a {bn_cls}href="{bn_url}">বাংলা</a></div>\n'
    if lang == 'en':
        h += f'<p class="byline-seo">By <a href="/about/">Sayedul Abrar</a> · Pharmacist · Published <time datetime="2026-11-30">30 November 2026</time> · {c["mins"]}</p>\n'
    else:
        h += f'<p class="byline-seo">লেখক: <a href="/about/">সায়েদুল আবরার</a> · ফার্মাসিস্ট · প্রকাশিত <time datetime="2026-11-30">৩০ নভেম্বর ২০২৬</time> · {c["mins"]}</p>\n'
    h += f'<p class="lead">{c["lead"]}</p>\n' + fig(c, 'cover', c['alt_cover'], c['cap_cover'], lang, True) + '\n'
    h += f'<div class="be-quick">{c["quick"]}</div>\n<nav class="article-toc" aria-label="{c["toc_t"]}"><h2>{c["toc_t"]}</h2><ol>\n'
    h += ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in c['toc']) + '\n</ol></nav>\n'
    h += f'<section id="what-happened"><h2>{c["s1_h"]}</h2>' + ''.join(f'<p>{p}</p>' for p in c['s1']) + f'<div class="be-note">{c["s1_note"]}</div></section>\n'
    h += f'<section id="what-it-requires"><h2>{c["s2_h"]}</h2><p>{c["s2_cap"]}</p>' + fig(c, 'says', c['alt_says'], c['cap_says'], lang)
    h += f'<table class="be-table"><caption>{c["tbl_cap"]}</caption><thead><tr><th scope="col">{c["tbl_h"][0]}</th><th scope="col">{c["tbl_h"][1]}</th></tr></thead><tbody>'
    h += ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in c['tbl']) + f'</tbody></table><p>{c["s2_after"]} <a href="#ref-2">[2]</a></p></section>\n'
    h += f'<section id="plain-words"><h2>{c["s3_h"]}</h2><ul>' + ''.join(c['s3']) + f'</ul><p>{c["s3_after"]}</p></section>\n'
    h += f'<section id="not-said"><h2>{c["s4_h"]}</h2><p>{c["s4_intro"]}</p>' + fig(c, 'next', c['alt_next'], c['cap_next'], lang) + '<ul>' + ''.join(c['s4']) + '</ul></section>\n'
    h += f'<section id="what-next"><h2>{c["s5_h"]}</h2><p>{c["s5_intro"]}</p><ul>' + ''.join(c['s5']) + '</ul></section>\n'
    h += f'<section id="patients"><h2>{c["s6_h"]}</h2>' + ''.join(f'<p>{p}</p>' for p in c['s6'])
    h += f'<div class="be-takeaways"><h3>{c["take_h"]}</h3><ul>' + ''.join(f'<li>{t}</li>' for t in c['take']) + '</ul></div></section>\n'
    h += f'<section id="faqs"><h2>{c["faq_h"]}</h2>' + ''.join(f'<div class="be-faq"><h3>{q}</h3><p>{a}</p></div>' for q, a in c['faq']) + '</section>\n'
    h += f'<section id="references"><h2>{c["ref_h"]}</h2><ol class="be-references">\n' + '\n'.join(c['refs']) + f'\n</ol><p class="review-note">{c["refnote"]}</p></section>\n'
    h += f'<aside class="be-disclaimer">{c["disc"]}</aside>\n'
    return h

def build(lang):
    c = C[lang]; t = TPL[lang].read_text()
    slug = SLUG if lang == 'en' else SLUG_BN
    url = f'{BASE}/blog/{slug}/'; en_url, bn_url = f'{BASE}/blog/{SLUG}/', f'{BASE}/blog/{SLUG_BN}/'
    soc = f'{BASE}{IMG}dn-social-{lang}.jpg{V}'
    def setm(pat, new):
        nonlocal t
        t, n = re.subn(pat, lambda m: new, t, count=1, flags=re.S)
        assert n == 1, pat
    setm(r'<title>.*?</title>', f'<title>{esc(c["title"])} | Sayedul Abrar</title>')
    setm(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(c["desc"])}">')
    setm(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="{esc(", ".join(c["kw"]))}">')
    setm(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(c["title"])}">')
    setm(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(c["desc"])}">')
    setm(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">')
    setm(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{soc}">')
    setm(r'<meta property="og:image:secure_url" content="[^"]*">', f'<meta property="og:image:secure_url" content="{soc}">')
    setm(r'<meta property="og:image:alt" content="[^"]*">', f'<meta property="og:image:alt" content="{esc(c["ogalt"])}">')
    setm(r'<meta property="article:published_time" content="[^"]*">', '<meta property="article:published_time" content="2026-11-30">')
    setm(r'<meta property="article:modified_time" content="[^"]*">', '<meta property="article:modified_time" content="2026-11-30">')
    setm(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{esc(c["title"])}">')
    setm(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{esc(c["desc"])}">')
    setm(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{soc}">')
    setm(r'<meta name="twitter:image:alt" content="[^"]*">', f'<meta name="twitter:image:alt" content="{esc(c["ogalt"])}">')
    setm(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">')
    setm(r'<link rel="alternate" hreflang="en" href="[^"]*">', f'<link rel="alternate" hreflang="en" href="{en_url}">')
    setm(r'<link rel="alternate" hreflang="bn" href="[^"]*">', f'<link rel="alternate" hreflang="bn" href="{bn_url}">')
    setm(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', f'<link rel="alternate" hreflang="x-default" href="{en_url}">')
    cred = lambda u: {"@type": "ImageObject", "contentUrl": u, "url": u, "creator": {"@type": "Person", "name": "Sayedul Abrar", "url": f"{BASE}/about/"}, "creditText": "Sayedul Abrar", "copyrightNotice": "© Sayedul Abrar, sayedulabrar.site", "acquireLicensePage": f"{BASE}/contact/", "license": f"{BASE}/sayedul-abrar-logo/#copyright"}
    sfx = '-bn' if lang == 'bn' else ''
    imgs = [cred(f'{BASE}{IMG}dn-social-{lang}.jpg')] + [cred(f'{BASE}{IMG}dn-{k}{sfx}.webp') for k in ('cover', 'says', 'next')]
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, flags=re.S)
    d = json.loads(ld[0])
    text = re.sub(r'<[^>]+>', ' ', body(lang)); wc = len(text.split())
    d.update({"mainEntityOfPage": {"@type": "WebPage", "@id": url}, "headline": c['title'], "description": c['desc'], "image": imgs,
              "datePublished": "2026-11-30", "dateModified": "2026-11-30", "inLanguage": c['inl'], "articleSection": c['tag'], "keywords": c['kw'], "wordCount": wc,
              "about": [{"@type": "Thing", "name": "Bioequivalence"}, {"@type": "Thing", "name": "Directorate General of Drug Administration (Bangladesh)"}, {"@type": "Thing", "name": "Generic medicines"}, {"@type": "Thing", "name": "Drug regulation"}],
              "thumbnailUrl": f"{BASE}{IMG}dn-card.webp",
              "citation": [{"@type": "CreativeWork", "name": "DGDA Bangladesh: Notice on bioequivalence (BE) study requirements, 29 November 2026 (copy shared with the author)."},
                           {"@type": "CreativeWork", "name": "DGDA Bangladesh: Guidelines for Good Clinical Practice for Trials on Pharmaceutical Products, Version 02, Annexure 3 (2023).", "url": "https://dgda.gov.bd/sites/default/files/files/dgda.portal.gov.bd/policies/30420810_6a2d_445e_8424_958a1f66a710/2024-04-21-10-19-4da0799654c690c55b8512897ae90f8f.pdf"},
                           {"@type": "CreativeWork", "name": "WHO Technical Report Series 1052, Annex 7: Biopharmaceutics Classification System-based biowaivers (2024).", "url": "https://www.who.int/publications/m/item/trs1052-annex-7"},
                           {"@type": "CreativeWork", "name": "ICH M13A: Bioequivalence for Immediate-Release Solid Oral Dosage Forms, Step 4 (2024).", "url": "https://database.ich.org/sites/default/files/ICH_M13A_Step4_Guideline_2024_0723.pdf"}]})
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home" if lang == 'en' else 'হোম', "item": f"{BASE}/"}, {"@type": "ListItem", "position": 2, "name": "Pharma Blog" if lang == 'en' else 'ফার্মা ব্লগ', "item": f"{BASE}/blog/"}, {"@type": "ListItem", "position": 3, "name": c['title'], "item": url}]}
    for old, new in zip(ld, (d, faq, bc)):
        t = t.replace(old, json.dumps(new, ensure_ascii=False, separators=(',', ':')), 1)
    i = t.index('<main id="main">'); j = t.index('<!--more-articles-->')
    rel = ''.join(f'<li><a href="{u}">{n}</a></li>' for u, n in c['rel'])
    author = re.search(r'<section class="author-card".*?</section>', t, flags=re.S).group(0)
    t = t[:i] + body(lang) + author + f'\n<div class="related-reading"><h2>{c["rel_h"]}</h2><ul>{rel}</ul></div>\n\n</article></section>' + t[j:]
    out = R / f'blog/{slug}/index.html'; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(t)
    print(lang, out, wc)
for l in ('en', 'bn'): build(l)
