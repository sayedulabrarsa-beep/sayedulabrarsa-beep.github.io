#!/usr/bin/env python3
"""Replace teaser 'quick' blocks with 40-50 word direct answers (answer-first, for AI/search snippets).
Text is drawn only from each page's own key takeaways. Idempotent. Bumps dateModified."""
import re
TODAY='2026-12-02'
A={
'drug-distribution-how-medicines-reach-their-target':(
 'Drug distribution is the reversible movement of a medicine from the blood into body fluids and tissues. Blood flow, tissue barriers such as the blood–brain barrier, protein binding and the medicine’s own properties decide how much reaches each organ, and how quickly.',
 'ওষুধের বণ্টন হলো রক্তপ্রবাহ থেকে শরীরের তরল ও টিস্যুতে ওষুধের বিপরীতমুখী (reversible) চলাচল। রক্তপ্রবাহ, blood–brain barrier-এর মতো টিস্যুর বাধা, protein binding এবং ওষুধের নিজস্ব বৈশিষ্ট্য ঠিক করে কোন অঙ্গে কতটা এবং কত দ্রুত ওষুধ পৌঁছাবে।'),
'drug-excretion-how-medicines-leave-the-body':(
 'Drug excretion is how the body removes a medicine or its breakdown products (metabolites). The kidneys do this for many medicines by filtering blood into urine, while bile and faeces are other routes. Because kidney function affects how long a drug stays in the body, doses may need adjusting.',
 'ওষুধের নিঃসরণ হলো শরীর থেকে ওষুধ বা তার metabolite বের হয়ে যাওয়া। অনেক ওষুধের ক্ষেত্রে কিডনি রক্ত ছেঁকে প্রস্রাবের মাধ্যমে এটি করে; পিত্ত ও মলও অন্য পথ। কিডনির কার্যক্ষমতা ওষুধ শরীরে কতক্ষণ থাকবে তা প্রভাবিত করে, তাই ডোজ বদলাতে হতে পারে।'),
'drug-metabolism-how-the-body-processes-medicines':(
 'Drug metabolism is the chemical change of a medicine by the body, mainly in the liver. Enzymes such as CYPs can switch a medicine off, activate a prodrug or form active metabolites. Age, genes, illness, food and other medicines can change this, which is one reason medicines interact.',
 'ওষুধের বিপাক হলো শরীরের মাধ্যমে ওষুধের রাসায়নিক পরিবর্তন, প্রধানত যকৃতে। CYP-এর মতো enzyme ওষুধকে নিষ্ক্রিয় করতে, prodrug-কে সক্রিয় করতে বা active metabolite তৈরি করতে পারে। বয়স, জিন, অসুখ, খাবার ও অন্য ওষুধ এটি বদলাতে পারে; এ কারণেই drug interaction হয়।'),
'different-types-of-medicine-dosage-forms':(
 'A dosage form is the physical form a medicine is supplied in, such as a tablet, capsule, oral liquid, cream, inhaler or injection. Different forms suit different routes, release patterns and stability needs. Read the label, measure liquids accurately and ask a pharmacist before altering a tablet or capsule.',
 'Dosage form হলো ওষুধ যে আকারে সরবরাহ করা হয়, যেমন ট্যাবলেট, ক্যাপসুল, তরল, ক্রিম, ইনহেলার বা ইনজেকশন। প্রতিটি form নির্দিষ্ট route, release pattern ও স্থিতিশীলতার প্রয়োজনে তৈরি। লেবেল পড়ুন, liquid সঠিকভাবে মাপুন এবং tablet বা capsule পরিবর্তনের আগে pharmacist-এর পরামর্শ নিন।'),
}
import html
for slug,(en,bn) in A.items():
    for suffix,txt in (('',en),('-bangla',bn)):
        p=f'blog/{slug}{suffix}/index.html'
        h=open(p,encoding='utf8').read()
        m=re.search(r'(<div class="quick"><strong>[^<]*</strong>)(.*?)(</div>)',h,re.S)
        assert m,p
        new=h[:m.start(2)]+' '+html.escape(txt,quote=False)+h[m.end(2):]
        new=re.sub(r'("dateModified":\s*")[^"]+(")',r'\g<1>'+TODAY+r'\2',new)
        if new!=h: open(p,'w',encoding='utf8').write(new); print('updated',p,len(txt.split()),'words')
