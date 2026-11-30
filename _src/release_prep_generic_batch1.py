#!/usr/bin/env python3
"""Release prep for the first generic-medicine batch (cetirizine, fexofenadine, montelukast, omeprazole).
DRY RUN by default. Run with --apply ONLY after the user approves: it adds the four calendar items as "scheduled"
(they then auto-release at 8 PM Dhaka) and adds "Read next" links from older, related articles. Re-runnable."""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
APPLY = "--apply" in sys.argv
ITEMS = [("2026-12-14", "cetirizine-uses-side-effects-how-to-take", "Cetirizine: Uses, How to Take It and Side Effects"),
         ("2026-12-16", "fexofenadine-uses-side-effects-how-to-take", "Fexofenadine: Uses, How to Take It and Side Effects"),
         ("2026-12-17", "montelukast-uses-side-effects-warning", "Montelukast: Uses, Side Effects and the Mood Warning"),
         ("2026-12-19", "omeprazole-uses-side-effects-how-to-take", "Omeprazole: Uses, How to Take It and Long-Term Risks")]
LINKS = {  # older page -> (EN lead, BN lead, [(new slug, EN text, BN text)])
 "when-to-take-ppi-before-meals": [("omeprazole-uses-side-effects-how-to-take", "Omeprazole: uses, side effects and long-term risks")],
 "heartburn-vs-acid-reflux-vs-gerd": [("omeprazole-uses-side-effects-how-to-take", "Omeprazole: what it treats and how to take it")],
 "generic-name-vs-brand-name": [("cetirizine-uses-side-effects-how-to-take", "Example: cetirizine, one generic name behind many brands"), ("omeprazole-uses-side-effects-how-to-take", "Example: omeprazole")],
 "prescription-vs-otc-medicines-bangladesh": [("fexofenadine-uses-side-effects-how-to-take", "Allergy medicine example: fexofenadine"), ("montelukast-uses-side-effects-warning", "Montelukast and its boxed warning")],
}
BN_TEXT = {"omeprazole-uses-side-effects-how-to-take": "ওমেপ্রাজল কিসের ওষুধ? খাওয়ার নিয়ম ও ঝুঁকি",
           "cetirizine-uses-side-effects-how-to-take": "উদাহরণ: সেটিরিজিন, এক জেনেরিক নামের অনেক ব্র্যান্ড",
           "fexofenadine-uses-side-effects-how-to-take": "অ্যালার্জির ওষুধের উদাহরণ: ফেক্সোফেনাডিন",
           "montelukast-uses-side-effects-warning": "মন্টেলুকাস্ট ও তার বক্সড সতর্কতা"}
cal = R / "_src/editorial_calendar.json"
c = json.loads(cal.read_text(encoding="utf-8"))
have = {i["slug"] for i in c["items"]}
for d, s, t in ITEMS:
    assert (R / "blog" / s / "index.html").exists() and (R / "blog" / (s + "-bangla") / "index.html").exists(), s
    print(("add" if s not in have else "have"), d, s)
    if APPLY and s not in have:
        c["items"].append({"date": d, "time": "20:00", "slug": s, "title": t, "status": "scheduled"})
if APPLY:
    c["items"].sort(key=lambda i: (i["date"], i["slug"]))
    cal.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for page, links in LINKS.items():
    for bn in (False, True):
        p = R / "blog" / (page + ("-bangla" if bn else "")) / "index.html"
        t = p.read_text(encoding="utf-8")
        if 'data-gm1="1"' in t:
            print("linked", p.parent.name); continue
        m = re.search(r'<h2[^>]*>\s*(?:<[^>]+>)*\s*(Frequently asked questions|FAQs?|সাধারণ প্রশ্ন|সাধারণ জিজ্ঞাসা|প্রায়ই জিজ্ঞ[^<]*)', t)
        m = m or re.search(r'<section[^>]*author-card', t) or re.search(r'<h2[^>]*>\s*(?:সাইয়্যেদুল আবরার|Sayedul Abrar)', t)
        assert m, p
        a = " · ".join(f'<a href="/blog/{s}{"-bangla" if bn else ""}/">{BN_TEXT[s] if bn else x}</a>' for s, x in links)
        block = f'<p class="read-next-ctx" data-gm1="1" style="padding:14px 18px;background:#edf6f3;border-left:4px solid #287c73;border-radius:12px;margin:22px 0"><strong>{"আরও জানুন:" if bn else "Read next:"}</strong> {a}</p>'
        print("link", p.parent.name)
        if APPLY:
            p.write_text(t[:m.start()] + block + t[m.start():], encoding="utf-8")
print("APPLIED" if APPLY else "dry run only (use --apply after approval)")
