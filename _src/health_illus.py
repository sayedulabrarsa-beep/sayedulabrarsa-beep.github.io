"""In-article illustrations for Health Tips pages (added 30 Nov 2026, pictures supplied by Abrar).

Each entry: section index it follows (0-based, same index in English and Bangla), file name
(in /assets/img/health/<slug>/, one picture for both languages: it has no text), width, height,
English alt, Bangla alt, English caption, Bangla caption,
optional poster (older entries only; new ones use still pictures, nothing plays by itself): if present, <file>.mp4 is a short silent looping video (GIF-like) and <poster>.webp its first picture.
Read by _src/health_articles.py, so the pictures survive every rebuild.
"""
ILLUS = {'air-pollution-protect-your-lungs': [(0,
                                       'air-haze-mask-story',
                                       1600,
                                       900,
                                       'Illustration of a young man on a hazy Dhaka street, pressing the '
                                       'nose strip of a white respirator mask, with buses and a rickshaw in '
                                       'the dusty background.',
                                       'ধোঁয়াশাভরা ঢাকার রাস্তায় এক তরুণ সাদা রেসপিরেটর মাস্কের নাকের '
                                       'স্ট্রিপ চেপে বসাচ্ছেন; পেছনে ধুলার মধ্যে বাস ও রিকশা।',
                                       'In the dry season dust and smoke stay close to the ground. Outdoors, '
                                       'a well-fitted mask helps.',
                                       'শুকনো মৌসুমে ধুলা ও ধোঁয়া মাটির কাছাকাছি আটকে থাকে। বাইরে ভালোভাবে '
                                       'বসানো মাস্ক সাহায্য করে।'),
                                      (2,
                                       'mask-fit-story',
                                       1600,
                                       900,
                                       'Illustration of a woman pressing the metal nose strip of a white '
                                       'N95-type mask, with three small circles showing both straps behind '
                                       'the head, the nose strip pinched, and a tight seal at the cheeks.',
                                       'এক নারী সাদা N95 ধরনের মাস্কের নাকের ধাতব স্ট্রিপ চেপে বসাচ্ছেন; '
                                       'তিনটি ছোট গোল ঘরে মাথার পেছনে দুই ফিতা, চাপা নাকের স্ট্রিপ আর গালে '
                                       'শক্ত করে বসানো দেখানো হয়েছে।',
                                       'Both straps behind the head, pinch the nose strip, and check there '
                                       'are no gaps at the cheeks.',
                                       'দুই ফিতাই মাথার পেছনে দিন, নাকের স্ট্রিপ চেপে দিন, আর দেখুন গালের '
                                       'পাশে কোনো ফাঁক নেই।'),
                                      (3,
                                       'air-home-care-story',
                                       1600,
                                       900,
                                       'Illustration of a family indoors on a hazy day with windows closed: '
                                       'the mother wet-mops the floor, a boy plays with blocks, and the '
                                       'grandfather uses his inhaler.',
                                       'ধোঁয়াশার দিনে জানালা বন্ধ করে ঘরে থাকা পরিবার: মা ভেজা মপ দিয়ে '
                                       'মেঝে মুছছেন, ছেলে ব্লক দিয়ে খেলছে, আর দাদা ইনহেলার নিচ্ছেন।',
                                       'On bad-air days keep windows closed, wet-mop instead of sweeping, '
                                       'and let children play indoors. People with asthma or COPD keep their '
                                       'inhaler close.',
                                       'খারাপ বাতাসের দিনে জানালা বন্ধ রাখুন, ঝাড়ু না দিয়ে ভেজা মপ দিন, আর '
                                       'শিশুদের ঘরে খেলতে দিন। হাঁপানি বা সিওপিডি থাকলে ইনহেলার কাছে '
                                       'রাখুন।')],
 'bronchiolitis-wheezing-baby-winter-when-to-worry': [(2,
                                                       'bronchiolitis-clinic-story',
                                                       1600,
                                                       900,
                                                       'Illustration of parents holding their baby while a '
                                                       'doctor listens to the baby’s chest with a '
                                                       'stethoscope.',
                                                       'বাবা-মা শিশুকে ধরে আছেন, আর ডাক্তার স্টেথোস্কোপ '
                                                       'দিয়ে শিশুর বুক পরীক্ষা করছেন।',
                                                       'A doctor can listen to the chest and check how the '
                                                       'baby is breathing and feeding.',
                                                       'ডাক্তার বুক পরীক্ষা করে দেখতে পারেন শিশু কেমন শ্বাস '
                                                       'নিচ্ছে ও খাচ্ছে।'),
                                                      (3,
                                                       'bronchiolitis-home-watch-story',
                                                       1600,
                                                       900,
                                                       'Illustration of a mother gently watching her baby’s '
                                                       'breathing while the baby lies on a bed under a light '
                                                       'blanket.',
                                                       'হালকা কম্বলে বিছানায় শুয়ে থাকা শিশুর শ্বাসপ্রশ্বাস '
                                                       'মা আলতো করে লক্ষ করছেন।',
                                                       'At home, watch the breathing and feeding, and keep '
                                                       'the baby comfortable.',
                                                       'বাড়িতে শ্বাস ও খাওয়ার দিকে নজর রাখুন এবং শিশুকে '
                                                       'আরামে রাখুন।')],
 'child-cold-or-pneumonia-danger-signs': [(1,
                                           'pneumonia-breath-count-story',
                                           1600,
                                           900,
                                           'Four-panel illustration: a tired boy breathing with his mouth '
                                           'open while his mother checks on him, the mother holding a clock '
                                           'to time his breaths, the mother holding him close, and the '
                                           'family reaching a clinic where a doctor welcomes them.',
                                           'চার ঘরের ছবি: হা করে শ্বাস নেওয়া ক্লান্ত শিশুকে দেখছেন মা, ঘড়ি '
                                           'ধরে শ্বাস গুনছেন মা, শিশুকে কোলে জড়িয়ে ধরছেন এবং ক্লিনিকে '
                                           'ডাক্তার তাদের স্বাগত জানাচ্ছেন।',
                                           'Count the breaths for one full minute by the clock while the '
                                           'child is calm. If breathing is fast, take the child to a doctor.',
                                           'শিশু শান্ত থাকা অবস্থায় ঘড়ি দেখে পুরো এক মিনিট শ্বাস গুনুন। '
                                           'শ্বাস দ্রুত হলে শিশুকে ডাক্তারের কাছে নিন।'),
                                          (2,
                                           'chest-indrawing-illustration',
                                           1600,
                                           900,
                                           'Illustration comparing a healthy, smiling child with a sick '
                                           'child whose lower chest pulls in under the ribs while breathing '
                                           'in (chest indrawing).',
                                           'তুলনার ছবি: বাঁ পাশে সুস্থ হাসিখুশি শিশু, ডান পাশে অসুস্থ শিশু '
                                           'যার শ্বাস নেওয়ার সময় পাঁজরের নিচে বুক দেবে যাচ্ছে।',
                                           'Left: normal. Right: the lower chest pulls in when the child '
                                           'breathes in. This is a danger sign: see a doctor quickly.',
                                           'বাঁয়ে স্বাভাবিক। ডানে শ্বাস নেওয়ার সময় বুকের নিচের অংশ দেবে '
                                           'যাচ্ছে। এটি বিপদচিহ্ন: দ্রুত ডাক্তার দেখান।'),
                                          (3,
                                           'pneumonia-hospital-story',
                                           1600,
                                           900,
                                           'Four-panel illustration: a mother comforting her breathless son '
                                           'on the sofa, checking the clock, holding him close, and carrying '
                                           'him towards a clinic where a doctor waits.',
                                           'চার ঘরের ছবি: সোফায় শ্বাসকষ্টে থাকা ছেলেকে সান্ত্বনা দিচ্ছেন '
                                           'মা, ঘড়ি দেখছেন, কোলে জড়িয়ে ধরছেন এবং ডাক্তারের অপেক্ষায় থাকা '
                                           'ক্লিনিকের দিকে নিয়ে যাচ্ছেন।',
                                           'Hard breathing with the skin pulling in at the neck or chest is '
                                           'a danger sign. Go to a doctor or hospital now.',
                                           'শ্বাস নিতে কষ্ট আর গলা বা বুকের চামড়া দেবে যাওয়া বিপদচিহ্ন। '
                                           'এখনই ডাক্তার বা হাসপাতালে যান।')],
 'cold-cough-do-antibiotics-work-cough-syrup-safety': [(1,
                                                        'cold-pharmacist-story',
                                                        1600,
                                                        900,
                                                        'Illustration of a pharmacist holding a small nasal '
                                                        'drops bottle while advising a man wrapped in a '
                                                        'shawl, with a glass of water and tissues on the '
                                                        'counter.',
                                                        'ফার্মাসিস্ট ছোট নাকের ড্রপের বোতল হাতে শালে মোড়া '
                                                        'এক পুরুষকে পরামর্শ দিচ্ছেন; কাউন্টারে পানির গ্লাস ও '
                                                        'টিস্যু।',
                                                        'A pharmacist can suggest safe comfort measures '
                                                        'instead of an antibiotic.',
                                                        'অ্যান্টিবায়োটিকের বদলে ফার্মাসিস্ট আরামের নিরাপদ '
                                                        'উপায় বলে দিতে পারেন।'),
                                                       (2,
                                                        'cold-saline-drops-story',
                                                        1600,
                                                        900,
                                                        'Illustration of a mother giving saline nasal drops '
                                                        'to her son, wrapped in a blanket, while his father '
                                                        'comforts him.',
                                                        'কম্বলে মোড়া ছেলেকে মা নাকে স্যালাইন ড্রপ দিচ্ছেন, '
                                                        'বাবা তাকে আশ্বস্ত করছেন।',
                                                        'Saline drops can ease a blocked nose, especially in '
                                                        'small children.',
                                                        'স্যালাইন ড্রপ বন্ধ নাকে আরাম দিতে পারে, বিশেষ করে '
                                                        'ছোট শিশুদের।')],
 'dengue-danger-signs-when-to-go-to-hospital': [(1,
                                                 'dengue-symptoms-story',
                                                 1600,
                                                 900,
                                                 'Four-panel illustration: a mosquito bite, a boy with fever '
                                                 'and a cool cloth on his forehead as his mother comforts '
                                                 'him, a rash on his arm, and a boy vomiting into a bowl '
                                                 'before the family heads to hospital.',
                                                 'চার ঘরের ছবি: মশার কামড়, জ্বরে কপালে ঠান্ডা কাপড় নিয়ে '
                                                 'শুয়ে থাকা ছেলে ও পাশে মা, হাতে র\u200d্যাশ, বমি করছে শিশু '
                                                 'এবং শেষে হাসপাতালের পথে পরিবার।',
                                                 'Fever, rash and vomiting after a mosquito bite can be '
                                                 'dengue. Do not wait: see a doctor.',
                                                 'মশার কামড়ের পর জ্বর, র\u200d্যাশ ও বমি ডেঙ্গুর লক্ষণ হতে '
                                                 'পারে। অপেক্ষা না করে ডাক্তার দেখান।'),
                                                (2,
                                                 'dengue-danger-signs-story',
                                                 1600,
                                                 900,
                                                 'Four-panel illustration: a mosquito bite and a boy with '
                                                 'fever, then a rash, belly pain and a nosebleed, then '
                                                 'parents taking the tired boy to an ambulance, and a doctor '
                                                 'checking him in a hospital bed on a drip.',
                                                 'চার ঘরের ছবি: মশার কামড় ও জ্বরে শিশু, তারপর র\u200d্যাশ, '
                                                 'পেটব্যথা ও নাক দিয়ে রক্ত, এরপর অ্যাম্বুলেন্সের কাছে '
                                                 'ক্লান্ত শিশুকে নিয়ে বাবা-মা এবং হাসপাতালে স্যালাইনসহ '
                                                 'বিছানায় ডাক্তার দেখছেন।',
                                                 'Belly pain, bleeding and weakness are danger signs. Go to '
                                                 'hospital now, where fluids and close watching can be '
                                                 'given.',
                                                 'পেটব্যথা, রক্তপাত ও দুর্বলতা বিপদচিহ্ন। এখনই হাসপাতালে '
                                                 'যান, সেখানে স্যালাইন ও নিবিড় পর্যবেক্ষণ দেওয়া যায়।'),
                                                (5,
                                                 'aedes-prevention-story',
                                                 1600,
                                                 900,
                                                 'Four-panel illustration: stagnant water in a pot, tyre and '
                                                 'tray that Aedes mosquitoes breed in, a father emptying a '
                                                 'clay pot, a father covering a water drum, and a father and '
                                                 'son turning pots upside down on a rooftop.',
                                                 'চার ঘরের ছবি: টব, টায়ার ও ট্রেতে জমে থাকা পানি যেখানে '
                                                 'এডিস মশা জন্মায়, মাটির পাত্র খালি করছেন বাবা, পানির ড্রাম '
                                                 'ঢাকছেন বাবা এবং ছাদে বাবা-ছেলে মিলে পাত্র উল্টে রাখছেন।',
                                                 'Empty, scrub, cover or turn over anything that holds '
                                                 'water, at least once a week.',
                                                 'পানি জমতে পারে এমন সবকিছু খালি করুন, ঘষে ধুয়ে ফেলুন, ঢেকে '
                                                 'দিন বা উল্টে রাখুন, অন্তত সপ্তাহে একবার।')],
 'do-you-need-vitamin-supplements-multivitamin': [(1,
                                                   'vitamins-pregnancy-story',
                                                   1600,
                                                   900,
                                                   'Illustration of a pregnant woman and her husband at a '
                                                   'clinic while a doctor holds a plain supplement bottle '
                                                   'and explains.',
                                                   'ক্লিনিকে এক অন্তঃসত্ত্বা নারী ও তাঁর স্বামী; ডাক্তার '
                                                   'একটি সাদামাটা সাপ্লিমেন্টের বোতল ধরে বোঝাচ্ছেন।',
                                                   'Some people, such as pregnant women, may be advised '
                                                   'supplements by a doctor.',
                                                   'কিছু মানুষকে, যেমন গর্ভবতী নারীকে, ডাক্তার সাপ্লিমেন্টের '
                                                   'পরামর্শ দিতে পারেন।'),
                                                  (4,
                                                   'vitamins-market-story',
                                                   1600,
                                                   900,
                                                   'Illustration of a couple choosing fresh vegetables and '
                                                   'fruit at a Bangladeshi market.',
                                                   'বাজারে তাজা সবজি ও ফল বেছে নিচ্ছেন এক দম্পতি।',
                                                   'Food first: a varied plate of vegetables, fruit, dal, '
                                                   'fish and eggs.',
                                                   'আগে খাবার: সবজি, ফল, ডাল, মাছ ও ডিমের বৈচিত্র্যময় '
                                                   'থালা।')],
 'early-signs-of-diabetes': [(1,
                              'diabetes-early-signs-story',
                              1600,
                              900,
                              'Three-panel illustration: a thirsty man drinking water, the same man walking '
                              'to the toilet at night, and the man feeling tired at his desk.',
                              'তিন ঘরের ছবি: তৃষ্ণার্ত এক পুরুষ পানি খাচ্ছেন, রাতে টয়লেটে যাচ্ছেন, আর '
                              'ডেস্কে বসে ক্লান্ত বোধ করছেন।',
                              'Strong thirst, passing urine often at night, and tiredness can be early '
                              'signs. A simple blood test gives the answer.',
                              'খুব পিপাসা, রাতে বারবার প্রস্রাব আর ক্লান্তি প্রাথমিক লক্ষণ হতে পারে। একটি '
                              'সহজ রক্ত পরীক্ষায় উত্তর মেলে।'),
                             (4,
                              'diabetes-healthy-habits-story',
                              1600,
                              900,
                              'Illustration of a family walking together in a park, next to a table with a '
                              'plate of rice, fish, vegetables and salad, a bowl of dal and fruit.',
                              'পার্কে একসঙ্গে হাঁটছে একটি পরিবার; পাশে টেবিলে ভাত, মাছ, সবজি ও সালাদের থালা, '
                              'ডালের বাটি আর ফল।',
                              'Walk together most days, eat a smaller rice portion and fill half the plate '
                              'with vegetables.',
                              'বেশির ভাগ দিন একসঙ্গে হাঁটুন, ভাত একটু কম খান আর থালার অর্ধেক সবজি দিয়ে '
                              'ভরুন।')],
 'food-poisoning-what-to-do-at-home': [(1,
                                        'food-poisoning-symptoms-illustration',
                                        1600,
                                        900,
                                        'Illustration of a woman on a sofa holding her stomach in pain and '
                                        'thinking about the toilet, showing stomach cramps and loose stools.',
                                        'ছবি: সোফায় বসে পেট চেপে ধরা এক নারী, পেটে মোচড় আর বারবার টয়লেটে '
                                        'যাওয়ার কথা ভাবছেন।',
                                        'Stomach cramps and loose stools are common signs of food poisoning.',
                                        'পেটে মোচড় আর পাতলা পায়খানা ফুড পয়জনিংয়ের সাধারণ লক্ষণ।'),
                                       (2,
                                        'food-poisoning-care-animation',
                                        1280,
                                        720,
                                        'Short looping animation: a woman with stomach pain resting on a '
                                        'sofa, then light food (soft rice, banana and a light soup), then '
                                        'hands washed with soap under a tap.',
                                        'ছোট চলমান ভিডিও: পেটব্যথায় সোফায় বিশ্রাম নেওয়া এক নারী, তারপর '
                                        'হালকা খাবার (নরম ভাত, কলা, পাতলা স্যুপ), তারপর কলের পানিতে সাবান '
                                        'দিয়ে হাত ধোয়া।',
                                        'Rest, eat light food when you feel ready, and wash hands with soap '
                                        'after the toilet and before cooking or eating.',
                                        'বিশ্রাম নিন, খেতে পারলে হালকা খাবার খান, আর টয়লেটের পর এবং রান্না '
                                        'বা খাওয়ার আগে সাবান দিয়ে হাত ধুন।',
                                        'food-poisoning-care-animation-poster')],
 'high-blood-pressure-in-simple-words': [(3,
                                          'bp-habits-story',
                                          1600,
                                          900,
                                          'Illustration of a smiling older man walking briskly in a park in '
                                          'the morning, beside a plate of rice, fish and vegetables with '
                                          'fruit, and a small picture of a blood pressure cuff with a heart.',
                                          'সকালে পার্কে দ্রুত হাঁটছেন হাসিখুশি এক বয়স্ক মানুষ; পাশে ভাত, '
                                          'মাছ, সবজি ও ফলের থালা এবং রক্তচাপ মাপার কাফ ও হৃৎপিণ্ডের ছোট ছবি।',
                                          'Less salt, more vegetables and fruit, and a brisk walk most days '
                                          'help keep blood pressure down.',
                                          'কম লবণ, বেশি সবজি ও ফল, আর বেশির ভাগ দিন দ্রুত হাঁটা রক্তচাপ কম '
                                          'রাখতে সাহায্য করে।')],
 'how-to-make-and-give-ors-correctly': [(1,
                                         'ors-making-animation',
                                         1280,
                                         720,
                                         'Short looping animation: a mother washes hands with soap, pours '
                                         'measured clean water into a jug, empties one whole ORS packet, '
                                         'stirs, and covers the jug while her son watches.',
                                         'ছোট চলমান ভিডিও: মা সাবান দিয়ে হাত ধুচ্ছেন, জগে মাপা বিশুদ্ধ পানি '
                                         'ঢালছেন, পুরো এক প্যাকেট ওরস্যালাইন দিচ্ছেন, নাড়ছেন ও জগ ঢেকে '
                                         'রাখছেন; পাশে ছেলে দেখছে।',
                                         'Watch the five steps: wash hands, measure water, whole packet, '
                                         'stir, cover.',
                                         'পাঁচটি ধাপ দেখুন: হাত ধোয়া, পানি মাপা, পুরো প্যাকেট, নাড়া, ঢেকে '
                                         'রাখা।',
                                         'ors-making-animation-poster'),
                                        (2,
                                         'ors-steps-illustration',
                                         1600,
                                         900,
                                         'Illustration of a mother making ORS: washing hands with soap, '
                                         'pouring clean water into a measuring jug, emptying one whole '
                                         'packet, stirring, and covering the jug.',
                                         'ওরস্যালাইন বানানোর ছবি: সাবান দিয়ে হাত ধোয়া, মাপের জগে বিশুদ্ধ '
                                         'পানি নেওয়া, পুরো এক প্যাকেট ঢালা, নাড়া এবং জগ ঢেকে রাখা।',
                                         'Wash hands, measure the water, add the whole packet, stir, cover. '
                                         'Use a measured jug or bottle, not a guessed glass.',
                                         'হাত ধুন, পানি মাপুন, পুরো প্যাকেট দিন, নাড়ুন, ঢেকে রাখুন। '
                                         'আন্দাজের গ্লাস নয়, মাপা জগ বা বোতল ব্যবহার করুন।'),
                                        (3,
                                         'ors-giving-animation',
                                         1280,
                                         720,
                                         'Short looping animation: a tired child with diarrhoea, the mother '
                                         'giving ORS slowly with a spoon, the child taking small sips, and '
                                         'finally both smiling with a thumbs up.',
                                         'ছোট চলমান ভিডিও: ডায়রিয়ায় দুর্বল শিশু, মা চামচে ধীরে ধীরে '
                                         'ওরস্যালাইন খাওয়াচ্ছেন, শিশু অল্প অল্প চুমুক দিচ্ছে, শেষে দুজনেই '
                                         'হাসছে।',
                                         'Small sips, often and slowly, with a spoon or cup. Keep feeding as '
                                         'usual.',
                                         'চামচ বা কাপে অল্প অল্প করে, বারবার, ধীরে দিন। স্বাভাবিক খাবারও '
                                         'চালিয়ে যান।',
                                         'ors-giving-animation-poster')],
 'how-to-spot-fake-medicine-bangladesh': [(2,
                                           'fakemed-check-story',
                                           1600,
                                           900,
                                           'Illustration of a man comparing a medicine box and a strip of '
                                           'tablets while a pharmacist points to them.',
                                           'একজন পুরুষ ওষুধের বাক্স ও ট্যাবলেটের স্ট্রিপ মিলিয়ে দেখছেন, '
                                           'ফার্মাসিস্ট সেদিকে দেখাচ্ছেন।',
                                           'Compare the box and the strip: batch number and dates should '
                                           'match.',
                                           'বাক্স ও স্ট্রিপ মিলিয়ে দেখুন: ব্যাচ নম্বর ও তারিখ এক হওয়া '
                                           'উচিত।'),
                                          (4,
                                           'fakemed-pharmacist-story',
                                           1600,
                                           900,
                                           'Illustration of a pharmacist explaining a medicine box to a '
                                           'customer across a pharmacy counter.',
                                           'ফার্মেসির কাউন্টারে ফার্মাসিস্ট একজন ক্রেতাকে ওষুধের বাক্স '
                                           'বুঝিয়ে দিচ্ছেন।',
                                           'If in doubt, keep the pack and ask a pharmacist or doctor.',
                                           'সন্দেহ হলে প্যাক রেখে দিন এবং ফার্মাসিস্ট বা ডাক্তারকে জিজ্ঞেস '
                                           'করুন।')],
 'is-flu-a-winter-disease-in-bangladesh': [(1,
                                            'flu-seasons-story',
                                            1600,
                                            900,
                                            'Split illustration: a rainy monsoon street with umbrellas and a '
                                            'rickshaw on one side, and a calm foggy winter morning with a '
                                            'man in a shawl holding a cup on the other.',
                                            'দুই ভাগের ছবি: একদিকে ছাতা ও রিকশাসহ বর্ষার বৃষ্টিভেজা রাস্তা, '
                                            'অন্যদিকে শালে মোড়া এক পুরুষ কুয়াশাঘেরা শীতের সকালে কাপ হাতে '
                                            'বসে আছেন।',
                                            'In Bangladesh, flu activity is highest in the monsoon months, '
                                            'not in winter.',
                                            'বাংলাদেশে ফ্লু বেশি হয় বর্ষার মাসগুলোয়, শীতে নয়।'),
                                           (3,
                                            'flu-risk-groups-story',
                                            1600,
                                            900,
                                            'Illustration of an older man, a child, a young man and a '
                                            'pregnant woman at a clinic listening to a doctor.',
                                            'ক্লিনিকে এক বয়স্ক পুরুষ, একটি শিশু, এক তরুণ ও এক অন্তঃসত্ত্বা '
                                            'নারী ডাক্তারের কথা শুনছেন।',
                                            'Older adults, young children and pregnant women are at higher '
                                            'risk. Ask your doctor about vaccination.',
                                            'বয়স্ক, ছোট শিশু ও গর্ভবতী নারীর ঝুঁকি বেশি। টিকা নিয়ে '
                                            'ডাক্তারকে জিজ্ঞেস করুন।')],
 'measles-symptoms-mr-vaccine-bangladesh': [(1,
                                             'measles-symptoms-story',
                                             1600,
                                             900,
                                             'Illustration of a mother placing a damp cloth on the forehead '
                                             'of her son, who lies in bed with fever, red watery eyes and a '
                                             'red rash on his face.',
                                             'জ্বরে বিছানায় শুয়ে থাকা ছেলের কপালে ভেজা কাপড় দিচ্ছেন মা; '
                                             'ছেলের চোখ লাল ও পানি পড়ছে, মুখে লাল র\u200d্যাশ।',
                                             'Fever, red watery eyes, then a red rash that starts on the '
                                             'face and behind the ears: these are the typical signs of '
                                             'measles.',
                                             'জ্বর, লাল ও পানি-পড়া চোখ, তারপর মুখ ও কানের পেছন থেকে শুরু '
                                             'হওয়া লাল র\u200d্যাশ: এগুলো হামের সাধারণ লক্ষণ।'),
                                            (3,
                                             'measles-care-story',
                                             1600,
                                             900,
                                             'Illustration of a mother giving water to her son with a '
                                             'measles rash in bed, with soup and soft fruit on a tray, while '
                                             'his little sister stays in another room.',
                                             'হামে আক্রান্ত ছেলেকে বিছানায় পানি খাওয়াচ্ছেন মা, ট্রেতে '
                                             'স্যুপ ও নরম ফল; ছোট বোন অন্য ঘরে আছে।',
                                             'Give plenty of fluids and normal food, and keep the sick child '
                                             'apart from babies, pregnant women and unvaccinated people.',
                                             'বেশি করে তরল ও স্বাভাবিক খাবার দিন, আর অসুস্থ শিশুকে শিশু, '
                                             'গর্ভবতী নারী ও টিকা না নেওয়া মানুষ থেকে আলাদা রাখুন।'),
                                            (4,
                                             'measles-mr-vaccine-story',
                                             1600,
                                             900,
                                             'Illustration of a mother holding her smiling toddler at a '
                                             "health centre while a health worker looks at the child's "
                                             'vaccination card.',
                                             'স্বাস্থ্যকেন্দ্রে হাসিখুশি শিশুকে কোলে নিয়ে বসা মা, আর '
                                             'স্বাস্থ্যকর্মী শিশুর টিকার কার্ড দেখছেন।',
                                             'Take the EPI card to the nearest EPI centre or community '
                                             'clinic and ask whether both MR doses are done. The vaccine is '
                                             'free.',
                                             'ইপিআই কার্ড নিয়ে কাছের ইপিআই কেন্দ্র বা কমিউনিটি ক্লিনিকে '
                                             'যান, এমআর টিকার দুই ডোজ হয়েছে কি না জিজ্ঞেস করুন। টিকা '
                                             'বিনামূল্যে।')],
 'nipah-virus-raw-date-palm-sap-khejur-rosh': [(1,
                                                'nipah-bats-sap-story',
                                                1600,
                                                900,
                                                'Night illustration of fruit bats on a date palm tree, one '
                                                'drinking from the clay pot of sap tied to the trunk while '
                                                'sap drips down.',
                                                'রাতের ছবি: খেজুর গাছে বাদুড়, একটি বাদুড় গাছে বাঁধা মাটির '
                                                'হাঁড়ি থেকে রস খাচ্ছে আর রস চুইয়ে পড়ছে।',
                                                'At night, fruit bats lick the sap in the pots and can leave '
                                                'the virus in it through saliva or urine. That is why raw '
                                                'sap is risky.',
                                                'রাতে বাদুড় হাঁড়ির রস চাটে, আর লালা বা প্রস্রাবের মাধ্যমে '
                                                'রসে ভাইরাস রেখে যেতে পারে। তাই কাঁচা রস ঝুঁকিপূর্ণ।'),
                                               (4,
                                                'nipah-safe-food-story',
                                                1600,
                                                900,
                                                'Illustration of a winter morning at a village home: the '
                                                'father refuses a clay jug of raw sap, the mother serves '
                                                'warm cooked food to a smiling boy, and a girl washes her '
                                                'hands with soap at a tube well.',
                                                'গ্রামের বাড়িতে শীতের সকালের ছবি: বাবা কাঁচা রসের জগ সরিয়ে '
                                                'দিচ্ছেন, মা হাসিখুশি ছেলেকে গরম রান্না করা খাবার দিচ্ছেন, '
                                                'আর মেয়ে টিউবওয়েলে সাবান দিয়ে হাত ধুচ্ছে।',
                                                'Say no to raw sap, eat home-cooked food, and wash hands '
                                                'with soap. Boiled sap, gur and patali are safe.',
                                                'কাঁচা রস নয়, রান্না করা খাবার খান আর সাবান দিয়ে হাত ধুন। '
                                                'ভালোভাবে ফোটানো রস, গুড় ও পাটালি নিরাপদ।')],
 'weight-loss-injections-semaglutide-tirzepatide-safety': [(4,
                                                            'glp1-fake-boxes-story',
                                                            1600,
                                                            900,
                                                            'Illustration of a man holding two plain boxes '
                                                            'at a pharmacy counter while a pharmacist raises '
                                                            'a finger to advise caution.',
                                                            'ফার্মেসির কাউন্টারে একজন পুরুষ দুটি সাদামাটা '
                                                            'বাক্স ধরে আছেন, আর ফার্মাসিস্ট আঙুল তুলে সতর্ক '
                                                            'করছেন।',
                                                            'Buy only from a licensed pharmacy, and ask the '
                                                            'pharmacist if a product looks different.',
                                                            'শুধু লাইসেন্সপ্রাপ্ত ফার্মেসি থেকে কিনুন, আর '
                                                            'পণ্য অন্যরকম লাগলে ফার্মাসিস্টকে জিজ্ঞেস করুন।'),
                                                           (5,
                                                            'glp1-habits-story',
                                                            1600,
                                                            900,
                                                            'Illustration of a couple walking in a park, '
                                                            'with a doctor’s visit and a balanced '
                                                            'Bangladeshi meal of dal, rice, vegetables and '
                                                            'fish shown beside them.',
                                                            'পার্কে হাঁটছেন এক দম্পতি; পাশে ডাক্তারের '
                                                            'পরামর্শ আর ডাল, ভাত, সবজি ও মাছের সুষম খাবারের '
                                                            'ছবি।',
                                                            'Food, movement and regular check-ups matter '
                                                            'more than any single medicine.',
                                                            'খাবার, চলাফেরা ও নিয়মিত চেকআপ যেকোনো একটি '
                                                            'ওষুধের চেয়ে বেশি গুরুত্বপূর্ণ।')],
 'winter-diarrhoea-in-children-rotavirus-what-to-do': [(1,
                                                        'rotavirus-making-story',
                                                        1600,
                                                        900,
                                                        'Illustration in three steps: a mother washes her '
                                                        'hands with soap at a tube well, pours clean water '
                                                        'into a measuring jug, and empties one packet into '
                                                        'the jug while stirring with a spoon.',
                                                        'তিন ধাপের ছবি: মা টিউবওয়েলের পাশে সাবান দিয়ে হাত '
                                                        'ধুচ্ছেন, মাপার জগে পরিষ্কার পানি ঢালছেন, আর জগে '
                                                        'একটি প্যাকেট খালি করে চামচ দিয়ে নাড়ছেন।',
                                                        'Wash your hands, measure clean water, add the whole '
                                                        'packet and stir.',
                                                        'হাত ধুয়ে নিন, মেপে পরিষ্কার পানি নিন, পুরো প্যাকেট '
                                                        'ঢেলে নাড়ুন।'),
                                                       (2,
                                                        'rotavirus-feeding-story',
                                                        1600,
                                                        900,
                                                        'Illustration of a mother feeding her toddler soft '
                                                        'rice with a spoon, with a glass of water and bowls '
                                                        'of rice and banana on the table.',
                                                        'মা শিশুকে চামচে নরম ভাত খাওয়াচ্ছেন; টেবিলে পানির '
                                                        'গ্লাস এবং ভাত ও কলার বাটি।',
                                                        'Keep feeding small, soft meals while the child has '
                                                        'diarrhoea.',
                                                        'ডায়রিয়া চলাকালেও অল্প অল্প নরম খাবার খাওয়াতে '
                                                        'থাকুন।')],
 'winter-dry-skin-cracked-lips-scabies': [(2,
                                           'dry-skin-care-story',
                                           1600,
                                           900,
                                           'Three-panel illustration: a woman after a bath applying plain '
                                           'moisturiser to her face, a man putting on lip balm, and a hand '
                                           'rubbing cream into a cracked heel.',
                                           'তিন ঘরের ছবি: গোসলের পর এক নারী মুখে সাধারণ ময়েশ্চারাইজার '
                                           'লাগাচ্ছেন, এক পুরুষ ঠোঁটে লিপ বাম দিচ্ছেন, আর ফাটা গোড়ালিতে '
                                           'ক্রিম ঘষা হচ্ছে।',
                                           'Moisturise within three minutes of bathing, use a plain lip balm '
                                           'several times a day, and cream your heels at night.',
                                           'গোসলের তিন মিনিটের মধ্যে ময়েশ্চারাইজার লাগান, দিনে কয়েকবার '
                                           'সাধারণ লিপ বাম দিন, আর রাতে গোড়ালিতে ক্রিম লাগান।'),
                                          (3,
                                           'scabies-family-story',
                                           1600,
                                           900,
                                           "Illustration of a family with an itchy boy at a doctor's table; "
                                           'bubbles show a prescribed cream being applied to the arm and '
                                           'bedding and clothes being washed.',
                                           'চুলকানিতে ভোগা ছেলেকে নিয়ে ডাক্তারের টেবিলে একটি পরিবার; গোল '
                                           'ঘরে হাতে প্রেসক্রিপশনের ক্রিম লাগানো এবং বিছানার চাদর ও কাপড় '
                                           'ধোয়া দেখানো হয়েছে।',
                                           'Scabies spreads in the family. Everyone at home is treated at '
                                           'the same time as the doctor advises, and bedding and clothes are '
                                           'washed.',
                                           'খোসপাঁচড়া পরিবারে ছড়ায়। ডাক্তারের পরামর্শে বাড়ির সবার '
                                           'একসঙ্গে চিকিৎসা হয়, আর বিছানার চাদর ও কাপড় ধুয়ে ফেলা হয়।')]}


# Explainer pictures added 7 Dec 2026 (supplied by Abrar; no text inside, labels live in alt/captions).
_NEW = {
 'food-poisoning-what-to-do-at-home': [
  (0,'food-causes-explainer',1600,900,
   'Illustration of a boy holding his stomach, with circles showing flies on uncovered fried snacks, germs, and hand washing with soap.',
   'ছবি: পেট চেপে ধরা একটি ছেলে; পাশের গোল ঘরে ঢাকা ছাড়া ভাজাপোড়ায় মাছি, জীবাণু আর সাবানে হাত ধোয়া।',
   'Food poisoning usually comes from germs in food that was not clean, cooked or covered.',
   'খাবার পরিষ্কার না থাকলে, ভালো করে রান্না না হলে বা ঢাকা না থাকলে তাতে জীবাণু থেকে ফুড পয়জনিং হয়।'),
  (3,'food-home-care-explainer',1600,900,
   'Three-step picture: at home, a sleeping boy with ORS, a glass of fluid, khichuri and bananas; then a crossed-out pill strip, capsules and syrup bottle; then a hospital with an ambulance.',
   'তিন ধাপের ছবি: বাড়িতে ঘুমন্ত ছেলের পাশে ওআরএস, পানীয়, খিচুড়ি ও কলা; তারপর কাটা চিহ্ন দেওয়া ওষুধের পাতা, ক্যাপসুল ও সিরাপ; তারপর অ্যাম্বুলেন্সসহ হাসপাতাল।',
   'Rest and fluids at home, no anti-diarrhoea medicine or antibiotics on your own, and hospital if danger signs appear.',
   'বাড়িতে বিশ্রাম ও তরল, নিজে থেকে ডায়রিয়া থামানো ওষুধ বা অ্যান্টিবায়োটিক নয়, আর বিপদচিহ্ন দেখা দিলে হাসপাতাল।'),
  (4,'food-five-keys-explainer',1600,900,
   'Five pictures in a row: washing hands with soap, raw chicken and vegetables on separate boards, a steaming pot cooked through, cooked food stored cold in a fridge, and safe water with fresh vegetables.',
   'পাঁচটি ছবি পরপর: সাবানে হাত ধোয়া, আলাদা বোর্ডে কাঁচা মুরগি ও সবজি, ভালো করে সেদ্ধ হওয়া ধোঁয়া ওঠা হাঁড়ি, ফ্রিজে ঠান্ডা রাখা রান্না করা খাবার এবং নিরাপদ পানি ও তাজা সবজি।',
   'WHO’s five keys to safer food, in pictures.',
   'নিরাপদ খাবারের জন্য ডব্লিউএইচও-র পাঁচ চাবি, ছবিতে।'),
 ],
 'cold-cough-do-antibiotics-work-cough-syrup-safety': [
  (0,'cold-virus-vs-bacteria-explainer',1600,900,
   'Left, a virus causes a cough and cold, and an antibiotic is crossed out. Right, a bacterium causes some infections, where an antibiotic may be used when a doctor prescribes it.',
   'বাঁয়ে ভাইরাস থেকে সর্দি-কাশি, অ্যান্টিবায়োটিকে কাটা চিহ্ন। ডানে ব্যাকটেরিয়া থেকে কিছু সংক্রমণ, যেখানে ডাক্তার লিখে দিলে অ্যান্টিবায়োটিক লাগতে পারে।',
   'A cold is caused by a virus, so an antibiotic does not help. Antibiotics are for some bacterial infections, and only when a doctor prescribes them.',
   'সর্দি হয় ভাইরাসে, তাই অ্যান্টিবায়োটিক কাজ করে না। অ্যান্টিবায়োটিক কিছু ব্যাকটেরিয়ার সংক্রমণের জন্য, আর শুধু ডাক্তার লিখে দিলে।'),
 ],
 'child-cold-or-pneumonia-danger-signs': [
  (0,'child-cold-breathing-easy-explainer',1600,900,
   'A boy breathing calmly with his lungs shown glowing and airflow arrows, and a small picture of the airway beside him.',
   'শান্তভাবে শ্বাস নেওয়া একটি ছেলে; ফুসফুস আলোকিত আর বাতাসের তীর চিহ্ন, পাশে শ্বাসনালীর ছোট ছবি।',
   'In a simple cold the child still breathes easily. Breathing is what tells you whether it is more than a cold.',
   'সাধারণ সর্দিতে শিশু স্বচ্ছন্দে শ্বাস নেয়। শ্বাসের অবস্থা দেখেই বোঝা যায় এটা সর্দির চেয়ে বেশি কিছু কি না।'),
  (1,'child-count-breaths-explainer',1600,900,
   'A mother with her hand on her calm child’s chest and an hourglass for one minute; slow smooth breathing marked with a tick and fast breathing marked with a warning sign.',
   'শান্ত শিশুর বুকে হাত রাখা মা এবং এক মিনিটের বালিঘড়ি; ধীর সমান শ্বাসে টিক চিহ্ন, দ্রুত শ্বাসে সতর্কতার চিহ্ন।',
   'Count the breaths for one full minute while the child is calm. Fast breathing is a warning sign.',
   'শিশু শান্ত থাকলে পুরো এক মিনিট শ্বাস গুনুন। দ্রুত শ্বাস বিপদের লক্ষণ।'),
  (2,'child-chest-indrawing-explainer',1600,900,
   'Two pictures of a child’s chest: normal breathing with the lower chest moving out, and chest indrawing with the lower chest pulling in, next to a hospital.',
   'শিশুর বুকের দুটি ছবি: স্বাভাবিক শ্বাসে নিচের বুক বাইরে আসছে, আর বুক দেবে যাওয়ায় নিচের বুক ভেতরে ঢুকছে, পাশে হাসপাতাল।',
   'Chest indrawing, when the lower chest pulls in with each breath, means a doctor the same day.',
   'প্রতিবার শ্বাসে নিচের বুক ভেতরে ঢুকে গেলে তাকে বুক দেবে যাওয়া বলে; সেদিনই ডাক্তার দেখান।'),
  (4,'child-cold-home-care-explainer',1600,900,
   'A mother touching her coughing son’s forehead as he sits wrapped in a blanket, with circles showing a glass of water, warm soup and rest.',
   'কম্বলে মোড়া কাশতে থাকা ছেলের কপালে হাত রাখা মা; পাশের গোল ঘরে পানির গ্লাস, গরম স্যুপ আর বিশ্রাম।',
   'At home: keep feeding, give fluids and let the child rest.',
   'বাড়িতে: খাওয়ানো চালিয়ে যান, তরল দিন আর শিশুকে বিশ্রাম নিতে দিন।'),
 ],
 'dengue-danger-signs-when-to-go-to-hospital': [
  (0,'dengue-course-explainer',1600,900,
   'A graph-like picture of dengue: fever rising, a red warning zone when the fever falls with belly pain, sleepiness and fast breathing, then recovery.',
   'ডেঙ্গুর গতির ছবি: জ্বর বাড়ছে, জ্বর কমার সময় লাল সতর্কতা অংশে পেটে ব্যথা, ঘুমঘুম ভাব ও দ্রুত শ্বাস, তারপর সেরে ওঠা।',
   'Watch closely when the fever goes down. That is when danger signs often appear.',
   'জ্বর কমার সময় রোগীকে ভালো করে লক্ষ করুন। তখনই প্রায়ই বিপদচিহ্ন দেখা দেয়।'),
  (2,'dengue-danger-safe-explainer',1600,900,
   'Left, six danger signs that need hospital: belly pain, repeated vomiting, bleeding, fast breathing, weakness or dizziness, and cold clammy hands. Right, safe care: fluids, rest, and one tablet marked safe while two other medicines are crossed out.',
   'বাঁয়ে হাসপাতালে যাওয়ার ছয় বিপদচিহ্ন: পেটে ব্যথা, বারবার বমি, রক্তপাত, দ্রুত শ্বাস, দুর্বলতা বা মাথা ঘোরা এবং ঠান্ডা ঘামে ভেজা হাত। ডানে নিরাপদ যত্ন: তরল, বিশ্রাম, আর একটি ওষুধে টিক চিহ্ন, অন্য দুটিতে কাটা চিহ্ন।',
   'Danger signs mean hospital now. At home, use fluids, rest and paracetamol only. Avoid aspirin and ibuprofen.',
   'বিপদচিহ্ন দেখলে এখনই হাসপাতাল। বাড়িতে তরল, বিশ্রাম আর শুধু প্যারাসিটামল। অ্যাসপিরিন ও আইবুপ্রোফেন নয়।'),
  (3,'dengue-rest-recover-explainer',1600,900,
   'A teenager resting in bed and sipping water, with a thermometer, a glass of juice, a bowl of soup and a folded towel on the table.',
   'বিছানায় বিশ্রামে থাকা এক কিশোর পানি খাচ্ছে; টেবিলে থার্মোমিটার, জুসের গ্লাস, স্যুপের বাটি ও ভাঁজ করা তোয়ালে।',
   'Rest and plenty of fluids are the basics at home, if the doctor says it is safe to stay at home.',
   'ডাক্তার বাড়িতে থাকা নিরাপদ বললে, বিশ্রাম আর প্রচুর তরলই বাড়ির যত্নের ভিত্তি।'),
  (5,'dengue-breeding-explainer',1600,900,
   'Four places where water collects and mosquitoes breed: a plant tray, an old tyre, a bucket and an air-conditioner drip tray, each shown again emptied or covered with a tick.',
   'পানি জমে মশা জন্মানোর চার জায়গা: ফুলের টবের প্লেট, পুরোনো টায়ার, বালতি ও এসির পানির ট্রে; প্রতিটি আবার খালি বা ঢাকা অবস্থায় টিক চিহ্নসহ।',
   'Empty or cover standing water every week.',
   'প্রতি সপ্তাহে জমে থাকা পানি ফেলে দিন বা ঢেকে রাখুন।'),
 ],
 'child-fever-and-rash-measles-or-dengue-when-to-worry': [
  (1,'fever-rash-compare-explainer',1600,900,
   'Measles on the left and dengue on the right, compared by spread, early signs, rash and risky phase using pictures.',
   'বাঁয়ে হাম আর ডানে ডেঙ্গু, ছড়ানো, প্রথম লক্ষণ, র‍্যাশ আর ঝুঁকির ধাপ ছবিতে পাশাপাশি।',
   'Measles and dengue at a glance. The pictures show typical patterns only, and many children do not fit them.',
   'হাম ও ডেঙ্গু এক নজরে। ছবিতে শুধু সাধারণ ধরন দেখানো হয়েছে, অনেক শিশুর ক্ষেত্রে এমন নাও হতে পারে।'),
  (2,'fever-rash-glass-explainer',1600,900,
   'Pressing a clear glass on a rash: if the spots fade, that is one sign; spots that stay visible through the glass need urgent care.',
   'র‍্যাশের ওপর স্বচ্ছ গ্লাস চেপে ধরা: দাগ মিলিয়ে গেলে সেটা একটা ইঙ্গিত; কাচের ভেতর দিয়েও দাগ স্পষ্ট থাকলে জরুরি চিকিৎসা দরকার।',
   'The glass test. A rash that does not fade under a glass is an emergency. A rash that fades does not rule out illness, so a very sleepy child or one struggling to breathe still needs a doctor.',
   'গ্লাস পরীক্ষা। গ্লাসের নিচে দাগ না মিলালে সেটা জরুরি অবস্থা। দাগ মিলিয়ে গেলেও অসুখ নেই বলা যায় না; খুব ঘুমঘুম বা শ্বাসকষ্টের শিশুকে তবু ডাক্তার দেখাতে হবে।'),
 ],
}
for _k, _v in _NEW.items():
    ILLUS.setdefault(_k, []).extend(_v)
