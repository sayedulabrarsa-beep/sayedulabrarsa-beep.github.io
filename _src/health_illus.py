"""In-article illustrations for Health Tips pages (added 30 Nov 2026, pictures supplied by Abrar).

Each entry: section index it follows (0-based, same index in English and Bangla), file name
(in /assets/img/health/<slug>/, one picture for both languages: it has no text), width, height,
English alt, Bangla alt, English caption, Bangla caption,
optional poster (older entries only; new ones use still pictures, nothing plays by itself): if present, <file>.mp4 is a short silent looping video (GIF-like) and <poster>.webp its first picture.
Read by _src/health_articles.py, so the pictures survive every rebuild.
"""
ILLUS = {'child-cold-or-pneumonia-danger-signs': [(1,
                                           'pneumonia-breath-count-story',
                                           1600,
                                           900,
                                           'Four-panel illustration: a tired boy breathing with his mouth open while his mother checks on him, the mother holding a '
                                           'clock to time his breaths, the mother holding him close, and the family reaching a clinic where a doctor welcomes them.',
                                           'চার ঘরের ছবি: হা করে শ্বাস নেওয়া ক্লান্ত শিশুকে দেখছেন মা, ঘড়ি ধরে শ্বাস গুনছেন মা, শিশুকে কোলে জড়িয়ে ধরছেন এবং ক্লিনিকে '
                                           'ডাক্তার তাদের স্বাগত জানাচ্ছেন।',
                                           'Count the breaths for one full minute by the clock while the child is calm. If breathing is fast, take the child to a '
                                           'doctor.',
                                           'শিশু শান্ত থাকা অবস্থায় ঘড়ি দেখে পুরো এক মিনিট শ্বাস গুনুন। শ্বাস দ্রুত হলে শিশুকে ডাক্তারের কাছে নিন।'),
                                          (2,
                                           'chest-indrawing-illustration',
                                           1600,
                                           900,
                                           'Illustration comparing a healthy, smiling child with a sick child whose lower chest pulls in under the ribs while breathing '
                                           'in (chest indrawing).',
                                           'তুলনার ছবি: বাঁ পাশে সুস্থ হাসিখুশি শিশু, ডান পাশে অসুস্থ শিশু যার শ্বাস নেওয়ার সময় পাঁজরের নিচে বুক দেবে যাচ্ছে।',
                                           'Left: normal. Right: the lower chest pulls in when the child breathes in. This is a danger sign: see a doctor quickly.',
                                           'বাঁয়ে স্বাভাবিক। ডানে শ্বাস নেওয়ার সময় বুকের নিচের অংশ দেবে যাচ্ছে। এটি বিপদচিহ্ন: দ্রুত ডাক্তার দেখান।'),
                                          (3,
                                           'pneumonia-hospital-story',
                                           1600,
                                           900,
                                           'Four-panel illustration: a mother comforting her breathless son on the sofa, checking the clock, holding him close, and '
                                           'carrying him towards a clinic where a doctor waits.',
                                           'চার ঘরের ছবি: সোফায় শ্বাসকষ্টে থাকা ছেলেকে সান্ত্বনা দিচ্ছেন মা, ঘড়ি দেখছেন, কোলে জড়িয়ে ধরছেন এবং ডাক্তারের অপেক্ষায় '
                                           'থাকা ক্লিনিকের দিকে নিয়ে যাচ্ছেন।',
                                           'Hard breathing with the skin pulling in at the neck or chest is a danger sign. Go to a doctor or hospital now.',
                                           'শ্বাস নিতে কষ্ট আর গলা বা বুকের চামড়া দেবে যাওয়া বিপদচিহ্ন। এখনই ডাক্তার বা হাসপাতালে যান।')],
 'dengue-danger-signs-when-to-go-to-hospital': [(1,
                                                 'dengue-symptoms-story',
                                                 1600,
                                                 900,
                                                 'Four-panel illustration: a mosquito bite, a boy with fever and a cool cloth on his forehead as his mother comforts '
                                                 'him, a rash on his arm, and a boy vomiting into a bowl before the family heads to hospital.',
                                                 'চার ঘরের ছবি: মশার কামড়, জ্বরে কপালে ঠান্ডা কাপড় নিয়ে শুয়ে থাকা ছেলে ও পাশে মা, হাতে র\u200d্যাশ, বমি করছে শিশু '
                                                 'এবং শেষে হাসপাতালের পথে পরিবার।',
                                                 'Fever, rash and vomiting after a mosquito bite can be dengue. Do not wait: see a doctor.',
                                                 'মশার কামড়ের পর জ্বর, র\u200d্যাশ ও বমি ডেঙ্গুর লক্ষণ হতে পারে। অপেক্ষা না করে ডাক্তার দেখান।'),
                                                (2,
                                                 'dengue-danger-signs-story',
                                                 1600,
                                                 900,
                                                 'Four-panel illustration: a mosquito bite and a boy with fever, then a rash, belly pain and a nosebleed, then parents '
                                                 'taking the tired boy to an ambulance, and a doctor checking him in a hospital bed on a drip.',
                                                 'চার ঘরের ছবি: মশার কামড় ও জ্বরে শিশু, তারপর র\u200d্যাশ, পেটব্যথা ও নাক দিয়ে রক্ত, এরপর অ্যাম্বুলেন্সের কাছে ক্লান্ত '
                                                 'শিশুকে নিয়ে বাবা-মা এবং হাসপাতালে স্যালাইনসহ বিছানায় ডাক্তার দেখছেন।',
                                                 'Belly pain, bleeding and weakness are danger signs. Go to hospital now, where fluids and close watching can be given.',
                                                 'পেটব্যথা, রক্তপাত ও দুর্বলতা বিপদচিহ্ন। এখনই হাসপাতালে যান, সেখানে স্যালাইন ও নিবিড় পর্যবেক্ষণ দেওয়া যায়।'),
                                                (5,
                                                 'aedes-prevention-story',
                                                 1600,
                                                 900,
                                                 'Four-panel illustration: stagnant water in a pot, tyre and tray that Aedes mosquitoes breed in, a father emptying a '
                                                 'clay pot, a father covering a water drum, and a father and son turning pots upside down on a rooftop.',
                                                 'চার ঘরের ছবি: টব, টায়ার ও ট্রেতে জমে থাকা পানি যেখানে এডিস মশা জন্মায়, মাটির পাত্র খালি করছেন বাবা, পানির ড্রাম '
                                                 'ঢাকছেন বাবা এবং ছাদে বাবা-ছেলে মিলে পাত্র উল্টে রাখছেন।',
                                                 'Empty, scrub, cover or turn over anything that holds water, at least once a week.',
                                                 'পানি জমতে পারে এমন সবকিছু খালি করুন, ঘষে ধুয়ে ফেলুন, ঢেকে দিন বা উল্টে রাখুন, অন্তত সপ্তাহে একবার।')],
 'food-poisoning-what-to-do-at-home': [(1,
                                        'food-poisoning-symptoms-illustration',
                                        1600,
                                        900,
                                        'Illustration of a woman on a sofa holding her stomach in pain and thinking about the toilet, showing stomach cramps and loose '
                                        'stools.',
                                        'ছবি: সোফায় বসে পেট চেপে ধরা এক নারী, পেটে মোচড় আর বারবার টয়লেটে যাওয়ার কথা ভাবছেন।',
                                        'Stomach cramps and loose stools are common signs of food poisoning.',
                                        'পেটে মোচড় আর পাতলা পায়খানা ফুড পয়জনিংয়ের সাধারণ লক্ষণ।'),
                                       (2,
                                        'food-poisoning-care-animation',
                                        1280,
                                        720,
                                        'Short looping animation: a woman with stomach pain resting on a sofa, then light food (soft rice, banana and a light soup), '
                                        'then hands washed with soap under a tap.',
                                        'ছোট চলমান ভিডিও: পেটব্যথায় সোফায় বিশ্রাম নেওয়া এক নারী, তারপর হালকা খাবার (নরম ভাত, কলা, পাতলা স্যুপ), তারপর কলের পানিতে '
                                        'সাবান দিয়ে হাত ধোয়া।',
                                        'Rest, eat light food when you feel ready, and wash hands with soap after the toilet and before cooking or eating.',
                                        'বিশ্রাম নিন, খেতে পারলে হালকা খাবার খান, আর টয়লেটের পর এবং রান্না বা খাওয়ার আগে সাবান দিয়ে হাত ধুন।',
                                        'food-poisoning-care-animation-poster')],
 'how-to-make-and-give-ors-correctly': [(1,
                                         'ors-making-animation',
                                         1280,
                                         720,
                                         'Short looping animation: a mother washes hands with soap, pours measured clean water into a jug, empties one whole ORS packet, '
                                         'stirs, and covers the jug while her son watches.',
                                         'ছোট চলমান ভিডিও: মা সাবান দিয়ে হাত ধুচ্ছেন, জগে মাপা বিশুদ্ধ পানি ঢালছেন, পুরো এক প্যাকেট ওরস্যালাইন দিচ্ছেন, নাড়ছেন ও জগ '
                                         'ঢেকে রাখছেন; পাশে ছেলে দেখছে।',
                                         'Watch the five steps: wash hands, measure water, whole packet, stir, cover.',
                                         'পাঁচটি ধাপ দেখুন: হাত ধোয়া, পানি মাপা, পুরো প্যাকেট, নাড়া, ঢেকে রাখা।',
                                         'ors-making-animation-poster'),
                                        (2,
                                         'ors-steps-illustration',
                                         1600,
                                         900,
                                         'Illustration of a mother making ORS: washing hands with soap, pouring clean water into a measuring jug, emptying one whole '
                                         'packet, stirring, and covering the jug.',
                                         'ওরস্যালাইন বানানোর ছবি: সাবান দিয়ে হাত ধোয়া, মাপের জগে বিশুদ্ধ পানি নেওয়া, পুরো এক প্যাকেট ঢালা, নাড়া এবং জগ ঢেকে রাখা।',
                                         'Wash hands, measure the water, add the whole packet, stir, cover. Use a measured jug or bottle, not a guessed glass.',
                                         'হাত ধুন, পানি মাপুন, পুরো প্যাকেট দিন, নাড়ুন, ঢেকে রাখুন। আন্দাজের গ্লাস নয়, মাপা জগ বা বোতল ব্যবহার করুন।'),
                                        (3,
                                         'ors-giving-animation',
                                         1280,
                                         720,
                                         'Short looping animation: a tired child with diarrhoea, the mother giving ORS slowly with a spoon, the child taking small sips, '
                                         'and finally both smiling with a thumbs up.',
                                         'ছোট চলমান ভিডিও: ডায়রিয়ায় দুর্বল শিশু, মা চামচে ধীরে ধীরে ওরস্যালাইন খাওয়াচ্ছেন, শিশু অল্প অল্প চুমুক দিচ্ছে, শেষে দুজনেই '
                                         'হাসছে।',
                                         'Small sips, often and slowly, with a spoon or cup. Keep feeding as usual.',
                                         'চামচ বা কাপে অল্প অল্প করে, বারবার, ধীরে দিন। স্বাভাবিক খাবারও চালিয়ে যান।',
                                         'ors-giving-animation-poster')]}
