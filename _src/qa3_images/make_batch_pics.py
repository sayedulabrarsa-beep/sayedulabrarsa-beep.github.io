#!/usr/bin/env python3
"""3 Dec batch: supplied art -> headline-banner pictures for 23 articles (EN+BN), then patches the article pages.
Sources: /home/claude/pics_all (sorted, 1-based index). Run from repo root:  python3 _src/qa3_images/make_batch_pics.py [render|pages|both]"""
import base64, json, os, pathlib, re, sys
from PIL import Image
R=pathlib.Path('.').resolve(); FD=R/'_src/stability_images/fonts/'; SRC=pathlib.Path('/home/claude/pics_all')
PICS=sorted(os.listdir(SRC)); TOK='pic4'
ART={'EBM':('blog','evidence-based-medicine-guide','blog/evidence-based-medicine'),'SRMA':('blog','systematic-review-vs-meta-analysis','blog/systematic-review-meta-analysis'),
'ENT':('blog','immediate-sustained-enteric-coated-medicines','blog/release-designs'),'DOS':('blog','different-types-of-medicine-dosage-forms','blog/dosage-forms'),
'GLU':('blog','glucosamine-alzheimers-nature-metabolism-study','blog/glucosamine'),'SQ':('blog','square-pharmaceuticals-company-profile-bangladesh','blog/square-profile'),
'CC':('blog','pharmaceutical-cold-chain-medicines-storage-transport','blog/cold-chain'),'PPI':('blog','ppi-acid-medicine-market-bangladesh','blog/ppi-market'),
'RO':('health-tips','winter-diarrhoea-in-children-rotavirus-what-to-do',None),'BR':('health-tips','bronchiolitis-wheezing-baby-winter-when-to-worry',None),
'GL':('health-tips','weight-loss-injections-semaglutide-tirzepatide-safety',None),'VI':('health-tips','do-you-need-vitamin-supplements-multivitamin',None),
'FK':('health-tips','how-to-spot-fake-medicine-bangladesh',None),'CO':('health-tips','cold-cough-do-antibiotics-work-cough-syrup-safety',None),
'FL':('health-tips','is-flu-a-winter-disease-in-bangladesh',None),'NI':('health-tips','nipah-virus-raw-date-palm-sap-khejur-rosh',None),
'ME':('health-tips','measles-symptoms-mr-vaccine-bangladesh',None),'OR':('health-tips','how-to-make-and-give-ors-correctly',None),
'BP':('health-tips','high-blood-pressure-in-simple-words',None),'FP':('health-tips','food-poisoning-what-to-do-at-home',None),
'DI':('health-tips','early-signs-of-diabetes',None),'AP':('health-tips','air-pollution-protect-your-lungs',None),'SK':('health-tips','winter-dry-skin-cracked-lips-scabies',None)}
# (article, existing filename, picture#, kind, title EN, title BN, pill EN, pill BN)
S=[
('RO','winter-diarrhoea-in-children-cover.webp',24,'cover','Winter Diarrhoea in Children','শিশুর শীতকালীন ডায়রিয়া','What to do and when to worry','কী করবেন, কখন চিন্তা'),
('RO','rotavirus-making-story.webp',20,'sec','Fluids first: ORS','প্রথমে তরল: ওআরএস','Small, frequent sips','অল্প অল্প করে, বারবার'),
('RO','rotavirus-feeding-story.webp',12,'sec','ORS: common mistakes','ওআরএস: সাধারণ ভুল','Mix exactly as the pack says','প্যাকেটের নিয়মে মেশান'),
('BR','bronchiolitis-wheezing-baby-cover.webp',27,'cover','Baby Breathing Fast?','শিশু দ্রুত শ্বাস নিচ্ছে?','Wheezing in winter: when to worry','শীতে শ্বাসের শব্দ: কখন চিন্তা'),
('BR','bronchiolitis-clinic-story.webp',85,'sec','See a doctor early','দ্রুত ডাক্তার দেখান','Fast or hard breathing, poor feeding','দ্রুত বা কষ্টের শ্বাস, দুধ কম খাওয়া'),
('BR','bronchiolitis-home-watch-story.webp',33,'sec','Watch at home','বাড়িতে নজর রাখুন','Breathing, feeding, energy','শ্বাস, খাওয়া, সক্রিয়তা'),
('GL','weight-loss-injections-cover.webp',47,'cover','Weight-Loss Injections','ওজন কমানোর ইনজেকশন','Know the basics before you start','শুরুর আগে মূল বিষয়গুলো জানুন'),
('GL','glp1-fake-boxes-story.webp',91,'sec','Check the pen and the pack','পেন ও প্যাক যাচাই করুন','Use only genuine, prescribed products','শুধু আসল, প্রেসক্রাইব করা পণ্য'),
('GL','glp1-habits-story.webp',21,'sec','Habits still matter','অভ্যাস এখনও গুরুত্বপূর্ণ','Food, activity, water, follow-up','খাবার, হাঁটাচলা, পানি, ফলো-আপ'),
('VI','vitamin-supplements-cover.webp',86,'cover','Multivitamin: Do You Need One?','মাল্টিভিটামিন কি দরকার?','Ask before you buy','কেনার আগে জিজ্ঞাসা করুন'),
('VI','vitamins-pregnancy-story.webp',50,'sec','Who may need a supplement','কার সাপ্লিমেন্ট লাগতে পারে','Doctor-guided, for some groups','কিছু গ্রুপের জন্য, ডাক্তারের পরামর্শে'),
('VI','vitamins-market-story.webp',40,'sec','More is not always better','বেশি মানেই ভালো নয়','Check doses and side effects','ডোজ ও পার্শ্বপ্রতিক্রিয়া দেখুন'),
('FK','how-to-spot-fake-medicine-cover.webp',49,'cover','Spot Fake Medicine','নকল ওষুধ চিনুন','Check the pack before you use it','ব্যবহারের আগে প্যাক দেখুন'),
('FK','fakemed-check-story.webp',41,'sec','Check the pack','প্যাক পরীক্ষা করুন','Label, batch, expiry, seal','লেবেল, ব্যাচ, মেয়াদ, সিল'),
('FK','fakemed-pharmacist-story.webp',66,'sec','Ask a pharmacist','ফার্মাসিস্টকে জিজ্ঞাসা করুন','Doubt? Do not use it, ask first','সন্দেহ হলে ব্যবহার না করে আগে জিজ্ঞাসা করুন'),
('CO','cold-cough-antibiotics-cover.webp',73,'cover','Cold and Cough','সর্দি-কাশি','Antibiotics do not treat viruses','অ্যান্টিবায়োটিক ভাইরাসে কাজ করে না'),
('CO','cold-pharmacist-story.webp',3,'sec','Cough syrup safety','কাশির সিরাপ: নিরাপদ ব্যবহার','Use as directed, especially in children','নির্দেশমতো ব্যবহার করুন, বিশেষ করে শিশুদের'),
('CO','cold-saline-drops-story.webp',35,'sec','Simple home care','সহজ ঘরোয়া যত্ন','Rest, fluids, warm drinks','বিশ্রাম, তরল, গরম পানীয়'),
('FL','flu-season-bangladesh-cover.webp',32,'cover','Is Flu a Winter Disease?','ফ্লু কি শুধু শীতের রোগ?','Flu in Bangladesh','বাংলাদেশে ফ্লু'),
('FL','flu-seasons-story.webp',75,'sec','Flu symptoms','ফ্লুর লক্ষণ','Fever, sore throat, cough, body aches','জ্বর, গলাব্যথা, কাশি, শরীরব্যথা'),
('FL','flu-risk-groups-story.webp',36,'sec','Higher-risk groups','ঝুঁকিপূর্ণ গ্রুপ','Children, older adults, pregnancy, chronic illness','শিশু, বয়স্ক, গর্ভবতী, দীর্ঘমেয়াদি রোগী'),
('NI','nipah-virus-khejur-rosh-cover.webp',60,'cover','Nipah Virus and Raw Date Sap','নিপাহ ভাইরাস ও কাঁচা খেজুরের রস','Why raw sap is risky','কাঁচা রস কেন ঝুঁকিপূর্ণ'),
('NI','nipah-bats-sap-story.webp',11,'sec','Bats, sap and virus','বাদুড়, রস ও ভাইরাস','How the risk can spread','ঝুঁকি কীভাবে ছড়াতে পারে'),
('NI','nipah-safe-food-story.webp',54,'sec','Stay safer','নিরাপদ থাকুন','Avoid raw sap, wash hands, eat cooked food','কাঁচা রস এড়ান, হাত ধুন, রান্না করা খাবার খান'),
('ME','measles-mr-vaccine-cover.webp',43,'cover','Measles','হাম','Symptoms and the MR vaccine','লক্ষণ ও এমআর টিকা'),
('ME','measles-symptoms-story.webp',7,'sec','How measles shows up','হাম যেভাবে বোঝা যায়','Fever, cough, red eyes, then rash','জ্বর, কাশি, লাল চোখ, তারপর র‍্যাশ'),
('ME','measles-mr-vaccine-story.webp',94,'sec','The MR vaccine protects','এমআর টিকা সুরক্ষা দেয়','Follow the national schedule','জাতীয় টিকাদান সূচি অনুসরণ করুন'),
('OR','how-to-make-ors-cover.webp',15,'cover','How to Make ORS','ওআরএস বানানোর নিয়ম','Clean hands, clean water, exact amount','পরিষ্কার হাত, পরিষ্কার পানি, সঠিক পরিমাণ'),
('OR','ors-steps-illustration.webp',14,'sec','ORS in simple steps','সহজ ধাপে ওআরএস','Wash, measure, mix, sip','ধুন, মাপুন, মেশান, অল্প অল্প খাওয়ান'),
('BP','high-blood-pressure-cover.webp',37,'cover','High Blood Pressure','উচ্চ রক্তচাপ','In simple words','সহজ ভাষায়'),
('BP','bp-habits-story.webp',16,'sec','Healthy habits help','ভালো অভ্যাস সাহায্য করে','Activity, less salt, sleep, calm','হাঁটাচলা, কম লবণ, ঘুম, প্রশান্তি'),
('FP','food-poisoning-cover.webp',25,'cover','Food Poisoning at Home','ঘরে ফুড পয়জনিং','Fluids and rest first','আগে তরল ও বিশ্রাম'),
('FP','food-poisoning-symptoms-illustration.webp',72,'sec','Stomach upset: what helps','পেট খারাপ: কী সাহায্য করে','Fluids, light food, rest','তরল, হালকা খাবার, বিশ্রাম'),
('DI','early-signs-of-diabetes-cover.webp',74,'cover','Early Signs of Diabetes','ডায়াবেটিসের প্রাথমিক লক্ষণ','When to get tested','কখন পরীক্ষা করাবেন'),
('DI','diabetes-early-signs-story.webp',76,'sec','Signs to notice','যেসব লক্ষণ খেয়াল করবেন','Thirst, frequent urination, tiredness, slow healing','তৃষ্ণা, ঘনঘন প্রস্রাব, ক্লান্তি, ঘা শুকাতে দেরি'),
('AP','air-pollution-protect-lungs-cover.webp',65,'cover','Dust and Air Pollution','ধুলা ও বায়ুদূষণ','Protect your lungs','ফুসফুস সুরক্ষা'),
('AP','mask-fit-story.webp',67,'sec','Choose and fit a mask','মাস্ক বেছে নিন, ঠিকভাবে পরুন','A snug fit matters','ঠিকমতো ফিট করা জরুরি'),
('AP','air-home-care-story.webp',51,'sec','Cleaner air at home','ঘরে পরিষ্কার বাতাস','Clean, ventilate wisely, use the cooker hood','পরিষ্কার রাখুন, বুঝে জানালা খুলুন, কুকার হুড ব্যবহার করুন'),
('SK','winter-dry-skin-scabies-cover.webp',57,'cover','Winter Dry Skin','শীতে শুষ্ক ত্বক','Dry skin, cracked lips, scabies','শুষ্ক ত্বক, ফাটা ঠোঁট, স্ক্যাবিস'),
('SK','dry-skin-care-story.webp',17,'sec','Gentle skin care','ত্বকের কোমল যত্ন','Moisturise; see a doctor if it persists','ময়েশ্চারাইজ করুন; না কমলে ডাক্তার দেখান'),
('SK','scabies-family-story.webp',61,'sec','Itchy at night? Think scabies','রাতে চুলকানি? স্ক্যাবিস হতে পারে','Treatment needs a doctor\'s advice','চিকিৎসা ডাক্তারের পরামর্শে'),
('ENT','release-designs-cover.webp',2,'cover','Release Designs of Medicines','ওষুধের রিলিজ ডিজাইন','Immediate, sustained, enteric-coated','ইমিডিয়েট, সাসটেইনড, এন্টেরিক-কোটেড'),
('ENT','release-designs-ir.webp',80,'sec','Immediate release','ইমিডিয়েট রিলিজ','Releases the drug soon after swallowing','গেলার পরপরই ওষুধ ছাড়ে'),
('ENT','release-designs-sr.webp',4,'sec','Sustained release','সাসটেইনড রিলিজ','Released slowly over a longer time','ধীরে ধীরে, দীর্ঘ সময় ধরে'),
('ENT','release-designs-ec.webp',52,'sec','Enteric-coated','এন্টেরিক-কোটেড','Designed to release in the intestine','অন্ত্রে ছাড়ার জন্য ডিজাইন করা'),
('ENT','release-designs-compare.webp',26,'sec','Compare the three','তিনটির তুলনা','Different release patterns over time','সময়ের সাথে ভিন্ন রিলিজ'),
('ENT','release-designs-crush.webp',48,'sec','Do not crush unless advised','পরামর্শ ছাড়া গুঁড়ো করবেন না','Crushing can change how a medicine releases','গুঁড়ো করলে রিলিজের ধরন বদলাতে পারে'),
('DOS','dosage-forms-cover.webp',56,'cover','Medicine Dosage Forms','ওষুধের ডোজ ফর্ম','Tablets, capsules, liquids and more','ট্যাবলেট, ক্যাপসুল, তরল ও আরও'),
('DOS','dosage-forms-solid.webp',45,'sec','Solid forms','কঠিন ফর্ম','Tablets and capsules','ট্যাবলেট ও ক্যাপসুল'),
('DOS','dosage-forms-liquid.webp',77,'sec','Liquid forms','তরল ফর্ম','Syrups, drops, dispersible tablets','সিরাপ, ড্রপ, ডিসপার্সিবল ট্যাবলেট'),
('DOS','dosage-forms-topical.webp',8,'sec','Topical and other forms','ত্বকে ব্যবহার ও অন্যান্য ফর্ম','Creams, patches, inhalers, suppositories','ক্রিম, প্যাচ, ইনহেলার, সাপোজিটরি'),
('GLU','glucosamine-and-alzheimers-nature-metabolism-study-cover.webp',59,'cover','Glucosamine and Alzheimer\'s','গ্লুকোসামিন ও আলঝেইমার্স','A study signal, not a verdict','গবেষণার ইঙ্গিত, রায় নয়'),
('GLU','glucosamine-why-this-matters-in-the-pharmacy.webp',90,'sec','Why it matters in the pharmacy','ফার্মেসিতে কেন গুরুত্বপূর্ণ','A commonly used supplement','বহুল ব্যবহৃত একটি সাপ্লিমেন্ট'),
('GLU','glucosamine-study-what-it-does-not-show.webp',58,'sec','What the study does not show','গবেষণা যা প্রমাণ করে না','Association is not proof of cause','সম্পর্ক মানেই কারণ নয়'),
('SQ','square-profile-cover.webp',22,'cover','Square Pharmaceuticals','স্কয়ার ফার্মাসিউটিক্যালস','Company profile and top products','কোম্পানি প্রোফাইল ও শীর্ষ পণ্য'),
('CC','cold-chain-cover.webp',88,'cover','Pharmaceutical Cold Chain','ফার্মাসিউটিক্যাল কোল্ড চেইন','Keeping medicines cool, end to end','ওষুধ ঠান্ডা রাখা, শুরু থেকে শেষ'),
('CC','cold-chain-what.webp',34,'sec','What is the cold chain?','কোল্ড চেইন কী?','Temperature control from factory to patient','কারখানা থেকে রোগী পর্যন্ত তাপমাত্রা নিয়ন্ত্রণ'),
('CC','cold-chain-which.webp',81,'sec','Which medicines need it?','কোন ওষুধে দরকার?','Vaccines, insulin and other cold-stored products','ভ্যাকসিন, ইনসুলিনসহ ঠান্ডায় রাখা পণ্য'),
('CC','cold-chain-why.webp',46,'sec','Why temperature matters','তাপমাত্রা কেন গুরুত্বপূর্ণ','Heat or freezing can damage some medicines','তাপ বা জমে যাওয়া কিছু ওষুধ নষ্ট করতে পারে'),
('CC','cold-chain-how.webp',89,'sec','How medicines travel','ওষুধ যেভাবে পরিবহন হয়','Insulated boxes, cool packs, cold rooms','ইনসুলেটেড বক্স, কুল প্যাক, কোল্ড রুম'),
('CC','cold-chain-excursion.webp',29,'sec','If the temperature goes wrong','তাপমাত্রা ঠিক না থাকলে','Isolate, record and check before use','আলাদা করুন, লিখে রাখুন, ব্যবহারের আগে যাচাই করুন'),
('PPI','acid-medicine-spending-1-in-8-taka-bangladesh-en.webp',95,'cover','1 in Every 8 Taka','প্রতি ৮ টাকায় ১ টাকা','Bangladesh\'s acid-reducing medicine market','বাংলাদেশের অ্যাসিড কমানোর ওষুধের বাজার'),
('PPI','gastric-medicine-everyday-life-bangladesh-dinner-en.webp',82,'sec','Acid trouble in daily life','দৈনন্দিন জীবনে অ্যাসিডের সমস্যা','Heartburn, food and habits','বুকজ্বালা, খাবার ও অভ্যাস'),
('PPI','responsible-ppi-use-doctor-advice-en.webp',38,'sec','Use PPIs responsibly','দায়িত্বশীলভাবে PPI ব্যবহার','Follow your doctor\'s advice','ডাক্তারের পরামর্শ মানুন'),
('EBM','ebm-cover.svg',6,'cover','Evidence-Based Medicine','এভিডেন্স-বেইজড মেডিসিন','Research, clinical expertise, patient values','গবেষণা, ক্লিনিক্যাল অভিজ্ঞতা, রোগীর মূল্যবোধ'),
('EBM','ebm-cycle.svg',9,'sec','The EBM cycle','ইবিএম চক্র','Ask, find, appraise, apply, review','প্রশ্ন, খোঁজ, যাচাই, প্রয়োগ, পর্যালোচনা'),
('EBM','ebm-decision.svg',30,'sec','Deciding together','একসাথে সিদ্ধান্ত','Best evidence, expertise and patient values','সেরা প্রমাণ, অভিজ্ঞতা ও রোগীর মূল্যবোধ'),
('SRMA','srma-cover.svg',93,'cover','Systematic Review vs Meta-Analysis','সিস্টেম্যাটিক রিভিউ বনাম মেটা-অ্যানালাইসিস','What is the difference?','পার্থক্য কী?'),
('SRMA','srma-process.svg',23,'sec','From question to synthesis','প্রশ্ন থেকে সংশ্লেষণ','Search, screen, assess, combine','খোঁজ, বাছাই, মূল্যায়ন, একত্র'),
('SRMA','srma-forest.svg',1,'sec','Reading a forest plot','ফরেস্ট প্লট পড়া','Each square is a study; the diamond is the pooled result','প্রতিটি বর্গ একটি গবেষণা; ডায়মন্ড হলো সম্মিলিত ফল'),
]
def U(n): return 'data:font/woff2;base64,'+base64.b64encode((FD/n).read_bytes()).decode()
CSS=f"""@font-face{{font-family:S;font-weight:800;src:url('{U('sora-latin-800-normal.woff2')}')}}
@font-face{{font-family:S;font-weight:700;src:url('{U('sora-latin-700-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;src:url('{U('noto-serif-bengali-bengali-800-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:700;src:url('{U('noto-serif-bengali-bengali-700-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;unicode-range:U+0000-00FF;src:url('{U('noto-serif-bengali-latin-700-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:700;unicode-range:U+0000-00FF;src:url('{U('noto-serif-bengali-latin-700-normal.woff2')}')}}
*{{margin:0;box-sizing:border-box}}body{{position:relative;overflow:hidden;font-family:S,B}}body.bn{{font-family:B,S}}
.bg{{position:absolute;inset:-6%;width:112%;height:112%;object-fit:cover;filter:blur(26px) saturate(1.15)}}
.ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(251,241,227,.94) 0,rgba(251,241,227,.86) 20%,rgba(251,241,227,.62) 100%)}}
.hd{{position:absolute;left:0;right:0;top:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.k{{display:flex;align-items:center;gap:.9em;color:#e98250;font-weight:700;letter-spacing:.3em;text-transform:uppercase;line-height:1.2}}.k:before,.k:after{{content:"";width:2.4em;height:2px;background:linear-gradient(90deg,transparent,#e98250)}}.k:after{{transform:scaleX(-1)}}.bn .k{{letter-spacing:.12em}}
.t{{color:#17434a;font-weight:800;line-height:1.18;white-space:nowrap;margin-top:.12em}}.bn .t{{line-height:1.3}}
.s{{color:#2c6670;font-weight:700;line-height:1.3;white-space:nowrap;position:relative;padding-top:.5em}}.s:before{{content:"";position:absolute;left:50%;top:0;width:3.2em;height:.2em;margin-left:-1.6em;border-radius:9px;background:linear-gradient(90deg,#ffd166,#e98250)}}
.pic{{position:absolute;object-fit:cover;border-radius:18px;border:5px solid #fff;box-shadow:0 14px 34px rgba(23,67,74,.32)}}"""
def data(p): return 'data:image/png;base64,'+base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def credit(im,lang,xr,yc,h):
    pl=Image.open(f'/tmp/pill_{lang}.png').convert('RGBA'); k=h/pl.height
    pl=pl.resize((max(1,int(pl.width*k)),max(1,int(pl.height*k))),Image.LANCZOS)
    im=im.convert('RGBA'); im.alpha_composite(pl,(int(xr-pl.width),int(yc-pl.height/2))); return im.convert('RGB')
def render(pg,pic,W,H,lang,title,pill,kick):
    f=SRC/PICS[pic-1]; iw,ih=Image.open(f).size; ratio=iw/ih
    band=H*0.17; mar=H*0.06; ph=H-band-mar; pw=ph*ratio
    if pw>W*0.95: pw=W*0.95; ph=pw/ratio
    x=(W-pw)/2; y=band+(H-band-mar-ph)/2
    ks=band*.14; ts=band*.33; ss=band*.165; d=data(f)
    html=(f"<!doctype html><meta charset=utf-8><style>{CSS}body{{width:{W}px;height:{H}px;background:#fbf1e3}}</style><body class={lang}>"
      f"<img class=bg src=\"{d}\"><div class=ov></div>"
      f"<div class=hd style='height:{band}px'><div class=k style='font-size:{ks}px'>{kick}</div><div class=t id=t style='font-size:{ts}px'>{title}</div><div class=s id=s style='font-size:{ss}px'>{pill}</div></div>"
      f"<img class=pic src=\"{d}\" style='left:{x}px;top:{y}px;width:{pw}px;height:{ph}px;border-width:{max(2,H*.0055)}px;border-radius:{H*.02}px'>")
    pg.set_viewport_size({'width':W,'height':H}); pg.set_content(html); pg.evaluate('document.fonts.ready')
    pg.evaluate("""(w)=>{for(const id of ['t','s']){const e=document.getElementById(id);let f=parseFloat(e.style.fontSize)||parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>w*0.9&&f>10){f-=1;e.style.fontSize=f+'px'}}}""",W)
    pg.wait_for_timeout(200)
    pg.screenshot(path='/tmp/bt.png'); im=Image.open('/tmp/bt.png').convert('RGB')
    h=mar*0.72; return credit(im,lang,x+pw,y+ph+mar*0.5 if y+ph+mar*0.5<H-h/2 else H-h/2-2,h)
def save(im,path):
    path=str(path)
    if path.endswith('.jpg'): im.save(path,'JPEG',quality=90,optimize=True)
    else: im.save(path,'WEBP',quality=88,method=6)
def bn(n):
    s,e=os.path.splitext(n)
    return (s[:-3]+'-bn'+e) if s.endswith('-en') else s+'-bn'+e
def page(a,lang):
    d,slug,_=ART[a]; return R/d/(slug+('-bangla' if lang=='bn' else ''))/'index.html'
def adir(a,fname):
    d,slug,bd=ART[a]
    if bd: return R/'assets/img'/bd.split('/',1)[1] if False else R/'assets'/'img'/bd
    return R/'assets/img/health'/slug
def related(a,fname):
    """existing files rendered with the cover: variants of the cover stem + og/twitter + articles.json images"""
    D=adir(a,fname); st=os.path.splitext(fname)[0]; out=set(); sts=[st]+([st[:-3]+'-bn'] if st.endswith('-en') else [])
    for f in os.listdir(D):
        if any(f.startswith(x) for x in sts) and f.lower().endswith(('.webp','.jpg','.png')): out.add(D/f)
    for lang in ('en','bn'):
        p=page(a,lang)
        if p.exists():
            h=p.read_text()
            for m in re.findall(r'(?:og:image|twitter:image)"\s+content="([^"]+)"',h): out.add(R/m.split('?')[0].lstrip('/'))
    j=json.load(open(R/'assets/articles.json')); j=j if isinstance(j,list) else j.get('articles',j)
    for x in j:
        if x['slug']==ART[a][1]:
            for k in ('img','img_bn'):
                if x.get(k): out.add(R/x[k].split('?')[0].lstrip('/'))
    return [o for o in out if o.exists() and o.suffix.lower() in('.webp','.jpg','.png')]
SIZE={}
ONLY=sys.argv[2].split(',') if len(sys.argv)>2 else None
def do_render():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page()
        for a,fn,pic,kind,te,tb,pe,pb in S:
            if ONLY and a not in ONLY: continue
            D=adir(a,fn); D.mkdir(parents=True,exist_ok=True); st,ext=os.path.splitext(fn)
            if ext=='.svg': fn=st+'.webp'
            targets={}  # path -> lang
            targets[D/fn]='en'; targets[D/bn(fn)]='bn'
            if kind=='cover':
                if ext=='.svg':
                    sn=st.replace('-cover','')+'-social.jpg'; targets[D/sn]='en'; targets[D/bn(sn)]='bn'
                else:
                    for f in related(a,fn):
                        targets[f]='bn' if '-bn' in f.name else 'en'
                    bp=page(a,'bn').read_text() if page(a,'bn').exists() else ''
                    for f in list(targets):
                        if targets[f]=='en' and f.name in bp and bn(f.name) not in bp and not (f.parent/bn(f.name)).exists():
                            targets[f.parent/bn(f.name)]='bn'; SIZE[f.parent/bn(f.name)]=Image.open(f).size
            for f,lang in targets.items():
                if f in SIZE: W,H=SIZE[f]
                elif f.exists(): W,H=Image.open(f).size
                else: W,H=1600,900
                if ext=='.svg': W,H=(1200,630) if f.suffix=='.jpg' else (1600,900)
                kk={'blog':('PHARMA BLOG','ফার্মা ব্লগ'),'health-tips':('HEALTH TIPS','স্বাস্থ্য টিপস')}[ART[a][0]]
                im=render(pg,pic,W,H,lang,te if lang=='en' else tb,pe if lang=='en' else pb,kk[0] if lang=='en' else kk[1])
                save(im,f)
            print(a,fn,len(targets),flush=True)
        b.close()
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'render'
    if m in('render','both'): do_render()
    if m in('pages','both'):
        import patch_pages; patch_pages.run(S,ART,page,adir,bn,TOK)
