#!/usr/bin/env python3
"""Insert Abrar's 6 section pictures (dn-photo-*) into the DGDA BE notice article, EN + BN. Idempotent."""
import pathlib, re, html
R = pathlib.Path(__file__).resolve().parents[2]
V = "dn-20261201"
P = {  # section id -> [(key, alt_en, cap_en, alt_bn, cap_bn)]
 "what-happened": [("notice", "A balance holding two identical pill bottles beside a sealed notice on a clipboard, with the heading: BE studies are now required.",
   "The notice makes bioequivalence evidence part of registration.", "ক্লিপবোর্ডে সিলমোহর দেওয়া বিজ্ঞপ্তির পাশে দাঁড়িপাল্লায় দুটি একই রকম ওষুধের বোতল; শিরোনাম: বায়োইকুইভ্যালেন্স এখন বাধ্যতামূলক।",
   "বিজ্ঞপ্তিটি নিবন্ধনের জন্য বায়োইকুইভ্যালেন্সের প্রমাণ আবশ্যক করেছে।")],
 "what-it-requires": [("report", "A sealed approval folder on a lab bench with test tubes, a laptop showing two blood-level curves and a microscope; heading: a full BE report with registration.",
   "Direction 1: new molecules need a full BE report from a DGDA-approved CRO.", "ল্যাবের টেবিলে সিল করা অনুমোদনের ফোল্ডার, টেস্টটিউব, দুটি রক্ত-মাত্রার রেখা দেখানো ল্যাপটপ ও মাইক্রোস্কোপ; শিরোনাম: নিবন্ধনের সঙ্গে পূর্ণ BE রিপোর্ট।",
   "নির্দেশনা ১: নতুন মলিকিউলের জন্য ডিজিডিএ-অনুমোদিত CRO থেকে পূর্ণ BE রিপোর্ট লাগবে।"),
  ("forms", "A tablet blister, a capsule, a suspension bottle, a skin patch and an implant on pedestals; heading: which products come first.",
   "Direction 2: BE for generics, with oral solids, modified-release products, suspensions, patches and implants in focus.", "পেডেস্টালে ট্যাবলেটের ব্লিস্টার, ক্যাপসুল, সাসপেনশনের বোতল, স্কিন প্যাচ ও ইমপ্লান্ট; শিরোনাম: কোন পণ্যগুলো আগে।",
   "নির্দেশনা ২: জেনেরিকের জন্য BE; বিশেষ নজর মুখে খাওয়ার কঠিন ওষুধ, মডিফায়েড-রিলিজ, সাসপেনশন, প্যাচ ও ইমপ্লান্টে।")],
 "plain-words": [("same", "Two identical pill bottles joined by an equals sign in front of a screen showing two matching blood-level curves; heading: same medicine, same exposure.",
   "Matching blood-level curves are what a BE study looks for.", "পর্দায় দুটি প্রায় একই রক্ত-মাত্রার রেখার সামনে সমান চিহ্নে যুক্ত দুটি একই রকম ওষুধের বোতল; শিরোনাম: একই ওষুধ, রক্তে একই মাত্রা।",
   "BE study দেখে, দুটি ওষুধের রক্ত-মাত্রার রেখা মিলে কি না।")],
 "what-next": [("next", "A checklist on a clipboard with a magnifying glass, an hourglass and question marks; heading: questions to watch.",
   "Deadlines, the CRO list, exemptions and rollout are still to be announced.", "ম্যাগনিফাইং গ্লাসসহ ক্লিপবোর্ডে চেকলিস্ট, বালিঘড়ি ও প্রশ্নচিহ্ন; শিরোনাম: যে প্রশ্নগুলোর উত্তর বাকি।",
   "সময়সীমা, CRO তালিকা, ছাড় ও বাস্তবায়নের ধাপ এখনও ঘোষণা হয়নি।")],
 "patients": [("counter", "A pharmacist handing a medicine box to a customer across a pharmacy counter; heading: what it means for patients.",
   "For patients, the aim is generics with proof that they work like the reference medicine.", "ফার্মেসির কাউন্টারে ফার্মাসিস্ট একজন ক্রেতার হাতে ওষুধের বাক্স দিচ্ছেন; শিরোনাম: রোগীর জন্য এর অর্থ।",
   "রোগীর জন্য লক্ষ্য: রেফারেন্স ওষুধের মতো কাজ করার প্রমাণসহ জেনেরিক ওষুধ।")],
}
def fig(key, alt, cap, bn):
    src = f'/assets/img/blog/dgda-be-notice/dn-photo-{key}{"-bn" if bn else ""}.webp?v={V}'
    cr = "ছবি: সাইয়্যেদুল আবরার, sayedulabrar.site" if bn else "Picture: Sayedul Abrar, sayedulabrar.site"
    return (f'<figure class="be-figure dn-photo"><img src="{src}" alt="{html.escape(alt)}" width="1600" height="900" loading="lazy" decoding="async">'
            f'<figcaption>{cap} {cr}.</figcaption></figure>')
for bn, path in ((False, "blog/dgda-bioequivalence-notice-2026-explained/index.html"), (True, "blog/dgda-bioequivalence-notice-2026-explained-bangla/index.html")):
    p = R / path; s = p.read_text(encoding="utf-8")
    s = re.sub(r'<figure class="be-figure dn-photo">.*?</figure>', "", s, flags=re.S)
    for sid, items in P.items():
        a = s.index(f'<section id="{sid}">'); b = s.index("</section>", a)
        add = "".join(fig(k, ab if bn else ae, cb if bn else ce, bn) for k, ae, ce, ab, cb in items)
        s = s[:b] + add + s[b:]
    p.write_text(s, encoding="utf-8"); print(path, s.count("dn-photo-"))
