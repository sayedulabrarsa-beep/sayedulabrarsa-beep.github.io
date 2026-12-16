#!/usr/bin/env python3
"""Contextual in-text links (30 Nov 2026) to pages that Search Console shows with many impressions,
from the closest related articles. Adds one short 'Read next' paragraph before the FAQ heading. Re-runnable."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
B = lambda s: f"/blog/{s}/"
LINKS = {
 "iron-deficiency-vs-anemia-bangla": ("পরের ধাপ:", [("how-to-take-iron-tablets-properly-bangla", "আয়রন ট্যাবলেট খাওয়ার নিয়ম: কখন খেতে হয়, খাবারের আগে না পরে")]),
 "iron-deficiency-vs-anemia": ("Read next:", [("how-to-take-iron-tablets-properly", "When to take iron tablets: before or after food")]),
 "drug-vs-medicine-bangla": ("আরও জানুন:", [("active-pharmaceutical-ingredient-api-from-raw-material-to-medicine-bangla", "API এর পূর্ণরূপ কী? ওষুধের সক্রিয় উপাদান"), ("expiry-date-vs-manufacturing-date-medicine-bangla", "ওষুধের মেয়াদ শেষ হওয়ার তারিখ কীভাবে পড়বেন")]),
 "drug-vs-medicine": ("Read next:", [("active-pharmaceutical-ingredient-api-from-raw-material-to-medicine", "What is an API (active pharmaceutical ingredient)?"), ("expiry-date-vs-manufacturing-date-medicine", "How to read the expiry date on medicine")]),
 "good-manufacturing-practices-gmp-pharmaceutical-quality-bangla": ("আরও জানুন:", [("quality-assurance-vs-quality-control-bangla", "QA ও QC-এর পার্থক্য বাংলায়"), ("active-pharmaceutical-ingredient-api-from-raw-material-to-medicine-bangla", "API কী ও কীভাবে তৈরি হয়")]),
 "good-manufacturing-practices-gmp-pharmaceutical-quality": ("Read next:", [("quality-assurance-vs-quality-control", "Quality Assurance vs Quality Control"), ("active-pharmaceutical-ingredient-api-from-raw-material-to-medicine", "How an API is made")]),
 "generic-name-vs-brand-name-bangla": ("আরও জানুন:", [("active-pharmaceutical-ingredient-api-from-raw-material-to-medicine-bangla", "জেনেরিক নামের পেছনের সক্রিয় উপাদান: API কী?")]),
 "generic-name-vs-brand-name": ("Read next:", [("active-pharmaceutical-ingredient-api-from-raw-material-to-medicine", "The active ingredient behind a generic name: what is an API?")]),
}
for page, (lead, links) in LINKS.items():
    p = R / "blog" / page / "index.html"; t = p.read_text(encoding="utf-8")
    if 'class="read-next-ctx"' in t:
        continue
    m = re.search(r'<h2[^>]*>\s*(?:<[^>]+>)*\s*(Frequently asked questions|FAQs?|সাধারণ প্রশ্ন|সাধারণ জিজ্ঞাসা|প্রায়ই জিজ্ঞাসিত)', t) or re.search(r'<(?:section|div)[^>]*class="[^"]*author[^"]*"', t) or re.search(r'<h2[^>]*>\s*(Sayedul Abrar|সাইয়্যেদুল আবরার)', t)
    assert m, page
    a = " · ".join(f'<a href="{B(s)}">{x}</a>' for s, x in links)
    block = f'<p class="read-next-ctx" style="padding:14px 18px;background:#edf6f3;border-left:4px solid #287c73;border-radius:12px;margin:22px 0"><strong>{lead}</strong> {a}</p>'
    t = t[:m.start()] + block + t[m.start():]
    p.write_text(t, encoding="utf-8"); print("ok", page)
