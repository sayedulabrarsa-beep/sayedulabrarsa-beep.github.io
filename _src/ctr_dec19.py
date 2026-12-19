"""One-off CTR metadata pass, 19 Dec 2026. Edits only <title>, meta/og/twitter titles+descriptions and matching JSON-LD strings.
Run once on a fresh main checkout. Body text, dates and URLs are untouched."""
import re,html,sys
P=[
 ("health-tips/expiry-date-vs-manufacturing-date-medicine",
  "Expiry Date vs Manufacturing Date: How to Read EXP & MFG","Expiry vs Manufacturing Date: How to Read EXP & MFG",
  "Confused by EXP and MFG on medicine? Learn what the expiry date means, how to read 07/2027, check batch numbers and store medicines safely.",
  "EXP is the last date the maker guarantees a medicine's strength and safety; MFG is when it was made. A pack showing 07/2027 is good to the end of July 2027."),
 ("health-tips/expiry-date-vs-manufacturing-date-medicine-bangla",
  "ওষুধের মেয়াদ শেষ হওয়ার তারিখ (EXP) ও উৎপাদনের তারিখ (MFG): পার্থক্য কী?","ওষুধের মেয়াদ শেষ হওয়ার তারিখ (EXP): কীভাবে পড়বেন?",
  "ওষুধের EXP ও MFG-এর পার্থক্য জানুন, 07/2027 লেখা থাকলে শেষ দিন কোনটি বুঝুন, ব্যাচ নম্বর ও খোলার পরের ব্যবহারসীমাও দেখুন—বাংলাদেশের DGDA নির্দেশনাসহ।",
  "EXP হলো মেয়াদ শেষের তারিখ, MFG হলো তৈরির তারিখ। প্যাকে ০৭/২০২৭ লেখা থাকলে ওই মাসের শেষ দিন পর্যন্ত ব্যবহারযোগ্য। ব্যাচ নম্বর ও DGDA নির্দেশনাসহ।"),
 ("blog/drug-half-life-explained",None,None,
  "Drug half-life explained: what it means, the 4–5 half-lives rule, steady state and what changes it. A simple pharmacist's guide.",
  "Half-life is the time for a medicine's blood level to fall by half. Learn the 4–5 half-lives rule, steady state and what changes it. A pharmacist's guide."),
 ("health-tips/drug-vs-medicine-bangla",None,None,
  "ড্রাগ ও মেডিসিনের পার্থক্য কী? সহজ উদাহরণ, তুলনামূলক ছক, WHO-এর সংজ্ঞা ও বাংলাদেশের আইনের আলোকে ফার্মাসিস্টের ব্যাখ্যা পড়ুন।",
  "ড্রাগ ও মেডিসিনের পার্থক্য কী? ড্রাগ সাধারণত শরীরে প্রভাব ফেলা পদার্থ, মেডিসিন চিকিৎসার জন্য প্রস্তুত পণ্য। উদাহরণ ও ছকসহ ফার্মাসিস্টের ব্যাখ্যা।"),
 ("blog/pharmaceutical-cold-chain-medicines-storage-transport",None,None,
  "Understand the pharmaceutical cold chain, product-specific storage ranges, temperature monitoring, transport controls and what to do after a temperature excursion.",
  "The pharmaceutical cold chain keeps medicines within set temperatures from factory to patient. Storage ranges, monitoring, transport and temperature excursions."),
]
for path,ot,nt,od,nd in P:
    for lang in ([""] ):
        f=path+"/index.html"; s=open(f,encoding="utf8").read(); globals()["n"]=0
        def sub_tags(s,old,new,pat):
            global n
            def r(m):
                global n
                blk=m.group(0)
                for v in {old,html.escape(old,quote=False),html.escape(old,quote=True)}:
                    if v in blk: blk=blk.replace(v,html.escape(new,quote=True) if "content=" in blk else html.escape(new,quote=False)); n+=1; break
                return blk
            return re.sub(pat,r,s,flags=re.S)
        for old,new in ((ot,nt),(od,nd)):
            if not old: continue
            s=sub_tags(s,old,new,r'<title>.*?</title>|<meta (?:name|property)="(?:description|og:title|og:description|twitter:title|twitter:description)" content="[^"]*"\s*/?>')
        open(f,"w",encoding="utf8").write(s)
        d=html.unescape(re.search(r'<meta name="description" content="(.*?)"',s,re.S).group(1))
        t=html.unescape(re.search(r'<title>(.*?)</title>',s,re.S).group(1))
        print(path,"replacements:",n,"| title",len(t),"| desc",len(d))
