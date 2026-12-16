"""Run after build_k.py careers: career wording instead of the pharmacology/medical defaults, calendar item and blog card."""
import json, re, html, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
S = "pharmacy-careers-in-bangladesh-b-pharm"
for lang, slug in (("en", S), ("bn", S + "-bangla")):
    p = R / "blog" / slug / "index.html"; t = p.read_text(encoding="utf-8")
    note = ('<div class="disclaimer"><strong>তথ্য যাচাই করুন:</strong> এই লেখা সাধারণ ক্যারিয়ার নির্দেশনা। নিয়ম, যোগ্যতা ও নিয়োগ বদলাতে পারে; আবেদনের আগে সংশ্লিষ্ট সরকারি প্রতিষ্ঠান থেকে নিশ্চিত হন।</div>' if lang == "bn" else
            '<div class="disclaimer"><strong>Please verify:</strong> This is general career guidance. Rules, eligibility and recruitment change, so confirm with the official body before you apply.</div>')
    t, n = re.subn(r'<div class="disclaimer">.*?</div>', lambda m: note, t, count=1, flags=re.S); assert n == 1
    t = t.replace('"articleSection":"Pharmacology"', '"articleSection":"Pharmacy careers"')
    p.write_text(t, encoding="utf-8")
cal = R / "_src/editorial_calendar.json"; raw = cal.read_text(encoding="utf-8")
if S not in raw:
    c = json.loads(raw); c["items"].append({"date": "2026-12-10", "time": "20:00", "slug": S, "title": "Pharmacy Careers in Bangladesh", "status": "scheduled"})
    c["items"].sort(key=lambda i: i["date"])
    cal.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
bi = R / "blog/index.html"; b = bi.read_text(encoding="utf-8")
href = f"/blog/{S}/"
if f'<a href="{href}" class="pb-card-image">' not in b:
    en = "Pharmacy Careers in Bangladesh: Where a B.Pharm Can Go"
    bn = "বাংলাদেশে ফার্মেসি ক্যারিয়ার: B.Pharm-এর পর কোথায় যাবেন"
    d = "Careers after B.Pharm in Bangladesh: pharmacist registration, industry, hospital, regulatory, research and further study."
    card = (f'<article class="pb-feature-card" data-topics="pharmacy careers industry bangla" data-search="{html.escape(en + " " + bn + " " + d, quote=True)}">'
            f'<a href="{href}" class="pb-card-image"><img src="/assets/img/blog/pharmacy-careers/pharmacy-careers-social-en.jpg" alt="Pharmacy careers in Bangladesh for B.Pharm graduates" loading="lazy"><span class="pb-image-label">NEW · PHARMACY CAREERS</span></a>'
            f'<div class="pb-card-copy"><p class="pb-card-meta">PHARMACY CAREERS <span>·</span> 4 MIN READ</p><h3><a href="{href}">{en}</a></h3><p>{d}</p><p class="pb-bangla" lang="bn">{bn}</p>'
            f'<a class="pb-read-link" href="{href}">Read in English ↗</a><a class="pb-bangla-link" href="/blog/{S}-bangla/">বাংলায় পড়ুন ↗</a></div></article>')
    o = '<div class="pb-featured-grid">'; assert o in b
    bi.write_text(b.replace(o, o + card, 1), encoding="utf-8")
