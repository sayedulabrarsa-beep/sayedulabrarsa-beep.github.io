#!/usr/bin/env python3
"""Monthly refresh, January 2027 (run once on a fresh main checkout).

Heartburn vs Acid Reflux vs GERD (EN + BN) and Drug Absorption (EN + BN):
- one or two new FAQs (visible text and FAQPage schema identical); answers only
  restate what each article already says and sources
- EN <title> shortened to under 70 characters (H1 and og:title unchanged)
- PubMed links added next to the two StatPearls references (Drug Absorption)
- dateModified / article:modified_time / visible "Updated" date, sitemap lastmod
"""
import json, re, sys
from pathlib import Path

DATE = "2027-01-01"
ROOT = Path(__file__).resolve().parents[1]

HB_EN = "health-tips/heartburn-vs-acid-reflux-vs-gerd/index.html"
HB_BN = "health-tips/heartburn-vs-acid-reflux-vs-gerd-bangla/index.html"
DA_EN = "blog/drug-absorption-how-medicine-enters-bloodstream/index.html"
DA_BN = "blog/drug-absorption-how-medicine-enters-bloodstream-bangla/index.html"

FAQS = {
    HB_EN: [(
        "Is it heartburn or a heart attack?",
        "You cannot always tell them apart by the feeling alone. Chest pain with sweating, "
        "shortness of breath, or pain spreading to the jaw or arm can be a sign of a heart problem, "
        "not reflux. Get emergency help at once instead of waiting to see if it is heartburn.")],
    HB_BN: [(
        "Acid reflux meaning in Bengali: অ্যাসিড রিফ্লাক্স মানে কী?",
        "অ্যাসিড রিফ্লাক্স মানে পাকস্থলীর ভেতরের জিনিস খাদ্যনালিতে (esophagus) উল্টো দিকে উঠে আসা। "
        "এতে বুক জ্বালাপোড়া (heartburn) বা মুখে টক স্বাদ হতে পারে। এটি বারবার হলে এবং কষ্টদায়ক উপসর্গ "
        "তৈরি করলে তাকে GERD বলা হয়।"), (
        "এটা বুক জ্বালাপোড়া, না হার্ট অ্যাটাক?",
        "শুধু অনুভূতি দেখে সবসময় পার্থক্য করা যায় না। বুকে ব্যথার সঙ্গে ঘাম, শ্বাসকষ্ট, বা চোয়াল বা হাতে "
        "ব্যথা ছড়িয়ে পড়লে তা হৃদ্‌রোগের লক্ষণ হতে পারে, রিফ্লাক্স নয়। অপেক্ষা না করে এখনই জরুরি চিকিৎসা নিন।")],
    DA_EN: [(
        "What factors affect drug absorption?",
        "The main factors are the dosage form, food, gut conditions such as vomiting or diarrhoea, "
        "the drug's own properties (solubility, particle size, stability), other medicines and the "
        "route of administration. The effect differs from one medicine to another.")],
    DA_BN: [(
        "Drug absorption meaning in Bengali: ড্রাগ অ্যাবজর্পশন মানে কী?",
        "Drug absorption (ড্রাগ অ্যাবজর্পশন) মানে ওষুধের শোষণ: ওষুধ যেখানে দেওয়া হয় (যেমন মুখে খাওয়া "
        "ট্যাবলেট) সেখান থেকে রক্তপ্রবাহে প্রবেশ করা। এটি pharmacokinetics-এর ADME (শোষণ, বণ্টন, বিপাক, "
        "নিষ্কাশন) ধাপগুলোর প্রথমটি।")],
}

TITLES = {
    HB_EN: ("Heartburn vs Acid Reflux vs GERD: What&#39;s the Difference? | Sayedul Abrar",
            "Heartburn vs Acid Reflux vs GERD: Key Differences | Sayedul Abrar"),
    DA_EN: ("Drug Absorption: How Does Medicine Enter the Bloodstream? | Sayedul Abrar",
            "Drug Absorption: How Medicine Enters the Bloodstream | Sayedul Abrar"),
}

PUBMED = [("NBK557405", "32491337"), ("NBK551679", "31869143")]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def sub1(t, old, new, path):
    if t.count(old) != 1:
        sys.exit(f"{path}: expected 1 match for {old[:60]!r}, found {t.count(old)}")
    return t.replace(old, new)


def add_schema_faq(t, items, path):
    m = re.search(r'(<script type="application/ld\+json">)(\{[^<]*"@type":\s*"FAQPage".*?)(</script>)', t, re.S)
    if not m:
        sys.exit(f"{path}: FAQPage schema not found")
    data = json.loads(m.group(2))
    names = {q["name"] for q in data["mainEntity"]}
    for q, a in items:
        if q in names:
            sys.exit(f"{path}: FAQ already present: {q}")
        data["mainEntity"].append({"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}})
    new = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return t[:m.start(2)] + new + t[m.end(2):]


def add_visible_faq(t, path, items):
    if path in (HB_EN, HB_BN):
        # insert after the last FAQ <details> (the one before the fact-check block)
        last = {HB_EN: "How do I know if I have acid reflux or GERD?</summary>",
                HB_BN: "আমার অ্যাসিড রিফ্লাক্স না GERD, কীভাবে বুঝব?</summary>"}[path]
        i = t.index(last)
        j = t.index("</details>", i) + len("</details>")
        html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items)
    else:
        last = {DA_EN: "Why does a medicine given into a vein work differently from a tablet?</h3>",
                DA_BN: "শিরায় দেওয়া ওষুধ আর ট্যাবলেট আলাদাভাবে কাজ করে কেন?</h3>"}[path]
        i = t.index(last)
        j = t.index("</p>", i) + len("</p>")
        html = "".join(f"\n<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in items)
    return t[:j] + html + t[j:]


def dates(t, path, old):
    t = t.replace(f'"dateModified":"{old}"', f'"dateModified":"{DATE}"')
    t = t.replace(f'"dateModified": "{old}"', f'"dateModified": "{DATE}"')
    t = re.sub(r'(property="article:modified_time" content=")[^"]*"', rf'\g<1>{DATE}"', t)
    return t


def main():
    for path, items in FAQS.items():
        p = ROOT / path
        t = p.read_text(encoding="utf-8")
        if path in TITLES:
            o, n = TITLES[path]
            t = sub1(t, f"<title>{o}</title>", f"<title>{n}</title>", path)
        t = add_schema_faq(t, items, path)
        t = add_visible_faq(t, path, items)
        if path == HB_EN:
            t = sub1(t, 'Updated <time datetime="2026-11-23">23 November 2026</time>',
                     'Updated <time datetime="2027-01-01">1 January 2027</time>', path)
            t = dates(t, path, "2026-11-23")
        elif path == HB_BN:
            t = sub1(t, 'হালনাগাদ: <time datetime="2026-11-23">২৩ নভেম্বর ২০২৬</time>',
                     'হালনাগাদ: <time datetime="2027-01-01">১ জানুয়ারি ২০২৭</time>', path)
            t = dates(t, path, "2026-11-23")
        else:
            if path == DA_EN:
                t = sub1(t, 'Published <time datetime="2026-11-13">13 November 2026</time></p>',
                         'Published <time datetime="2026-11-13">13 November 2026</time> · Updated '
                         '<time datetime="2027-01-01">1 January 2027</time></p>', path)
            else:
                t = sub1(t, 'প্রকাশিত <time datetime="2026-11-13">১৩ নভেম্বর ২০২৬</time></p>',
                         'প্রকাশিত <time datetime="2026-11-13">১৩ নভেম্বর ২০২৬</time> · হালনাগাদ '
                         '<time datetime="2027-01-01">১ জানুয়ারি ২০২৭</time></p>', path)
            t = dates(t, path, "2026-11-13")
            for nbk, pmid in PUBMED:
                anchor = re.search(rf'<a href="https://www\.ncbi\.nlm\.nih\.gov/books/{nbk}/"[^>]*>[^<]*</a>', t)
                if not anchor:
                    sys.exit(f"{path}: reference {nbk} not found")
                t = t[:anchor.end()] + (f' · <a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}/" '
                                        f'target="_blank" rel="noopener noreferrer">PubMed {pmid}</a>') + t[anchor.end():]
        p.write_text(t, encoding="utf-8")
        print("updated", path)

    sm = ROOT / "sitemap.xml"
    s = sm.read_text(encoding="utf-8")
    for path in FAQS:
        loc = "https://sayedulabrar.site/" + path[: -len("index.html")]
        s, n = re.subn(rf"(<loc>{re.escape(loc)}</loc>\s*<lastmod>)[^<]*(</lastmod>)", rf"\g<1>{DATE}\g<2>", s)
        print("sitemap lastmod", loc, n)
    sm.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    main()
