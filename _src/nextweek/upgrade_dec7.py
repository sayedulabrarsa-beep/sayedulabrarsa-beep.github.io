#!/usr/bin/env python3
"""Weekly task 5 Dec 2026: SEO upgrade for the 7-12 Dec calendar articles.

Usage: python3 _src/nextweek/upgrade_dec7.py <interactions|sideeffects|label>
Edits the EN + BN pages in place (run once on a fresh main checkout):
BreadcrumbList schema, <title> and description length, Bangla H2 headings,
series / related links, byline date, dateModified. Article text is unchanged.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://sayedulabrar.site"
TODAY = "2026-12-05"

CFG = {
    "interactions": {
        "section": ("Pharma Blog", "/blog/"),
        "en": {
            "path": "blog/drug-interactions-explained",
            "title": "Drug Interactions: Why One Medicine Affects Another | Sayedul Abrar",
            "desc": "How medicines interact with other medicines, food, alcohol, supplements and health conditions, why it happens, and simple steps to lower the risk.",
            "crumb": "Drug Interactions: Why Can One Medicine Affect Another?",
            "before_next": '<p class="series-nav"><strong>Previous in series:</strong> <a href="/blog/routes-of-drug-administration/">Routes of Drug Administration</a></p> <p class="series-nav"><strong>Related reading:</strong> <a href="/blog/drug-metabolism-how-the-body-processes-medicines/">Drug Metabolism: How Does the Body Process Medicines?</a> · <a href="/health-tips/why-complete-antibiotic-course-antibiotic-resistance/">Why You Must Complete an Antibiotic Course</a></p> ',
            "next_marker": '<p class="series-nav"><strong>Next in series:</strong>',
        },
        "bn": {
            "path": "blog/drug-interactions-explained-bangla",
            "title": "ওষুধের মিথস্ক্রিয়া (Drug Interaction) কী? | Sayedul Abrar",
            "desc": "ওষুধের মিথস্ক্রিয়া (drug interaction) কী, ওষুধ, খাবার, অ্যালকোহল, সাপ্লিমেন্ট ও রোগ কীভাবে একে অপরকে প্রভাবিত করে এবং ঝুঁকি কমানোর সহজ উপায়।",
            "crumb": "ওষুধের মিথস্ক্রিয়া (Drug Interaction) কী?",
            "h2": {
                "1. Drug interaction কী?": "১. ওষুধের মিথস্ক্রিয়া (drug interaction) কী?",
                "2. Interaction-এর দুটি প্রধান প্রক্রিয়া": "২. মিথস্ক্রিয়ার দুটি প্রধান প্রক্রিয়া",
                "3. Interaction-এর সাধারণ ধরন": "৩. মিথস্ক্রিয়ার সাধারণ ধরন",
                "4. সব drug interaction কি বিপজ্জনক?": "৪. সব মিথস্ক্রিয়া কি বিপজ্জনক?",
                "5. ঝুঁকি কীভাবে কমাবেন?": "৫. ঝুঁকি কীভাবে কমাবেন?",
                "6. বাস্তব উদাহরণ: সম্পূর্ণ medicine list কেন জরুরি?": "৬. বাস্তব উদাহরণ: সব ওষুধের পূর্ণ তালিকা কেন জরুরি?",
            },
            "before_next": '<p class="series-nav"><strong>আগের লেখা:</strong> <a href="/blog/routes-of-drug-administration-bangla/">ওষুধ প্রয়োগের বিভিন্ন Route</a></p> <p class="series-nav"><strong>সম্পর্কিত লেখা:</strong> <a href="/blog/drug-metabolism-how-the-body-processes-medicines-bangla/">Drug Metabolism: শরীর কীভাবে ওষুধ প্রক্রিয়া করে?</a> · <a href="/health-tips/why-complete-antibiotic-course-antibiotic-resistance-bangla/">অ্যান্টিবায়োটিকের কোর্স কেন শেষ করবেন</a></p> ',
            "next_marker": '<p class="series-nav"><strong>পরবর্তী লেখা:</strong>',
        },
    },
    "sideeffects": {
        "section": ("Pharma Blog", "/blog/"),
        "en": {
            "path": "blog/side-effects-vs-adverse-drug-reactions",
            "title": "Side Effect vs Adverse Drug Reaction: The Difference | Sayedul Abrar",
            "desc": "Side effects vs adverse drug reactions (ADRs) vs adverse events: the difference, warning signs that need urgent care, and how to report in Bangladesh.",
            "crumb": "Side Effects vs Adverse Drug Reactions: What Is the Difference?",
        },
        "bn": {
            "path": "blog/side-effects-vs-adverse-drug-reactions-bangla",
            "title": "পার্শ্বপ্রতিক্রিয়া বনাম Adverse Drug Reaction (ADR): পার্থক্য কী? | Sayedul Abrar",
            "desc": "ওষুধের পার্শ্বপ্রতিক্রিয়া (side effect), প্রতিকূল ওষুধ প্রতিক্রিয়া (ADR) ও adverse event-এর পার্থক্য, জরুরি লক্ষণ এবং বাংলাদেশে রিপোর্ট করার উপায়।",
            "crumb": "পার্শ্বপ্রতিক্রিয়া বনাম Adverse Drug Reaction: পার্থক্য কী?",
            "h2": {
                "১. Side effect কী?": "১. পার্শ্বপ্রতিক্রিয়া (side effect) কী?",
                "২. Adverse drug reaction (ADR) কী?": "২. প্রতিকূল ওষুধ প্রতিক্রিয়া (ADR) কী?",
                "৩. Adverse event (AE) ও ADR-এর পার্থক্য": "৩. প্রতিকূল ঘটনা (AE) ও ADR-এর পার্থক্য",
                "৪. সব adverse reaction কি allergy?": "৪. সব প্রতিকূল প্রতিক্রিয়া কি অ্যালার্জি?",
                "৫. Serious ও severe কি একই অর্থে ব্যবহৃত হয়?": "৫. ‘গুরুতর’ (serious) ও ‘তীব্র’ (severe) কি একই?",
                "৮. বাংলাদেশে suspected reaction কীভাবে রিপোর্ট করবেন?": "৮. বাংলাদেশে সন্দেহজনক প্রতিক্রিয়া কীভাবে রিপোর্ট করবেন?",
            },
        },
    },
    "label": {
        "section": ("Health Tips", "/health-tips/"),
        "en": {
            "path": "health-tips/how-to-read-a-medicine-label",
            "title": "How to Read a Medicine Label: Strength, Dose and Expiry | Sayedul Abrar",
            "crumb": "How to Read a Medicine Label",
            "byline": ("15 November 2026", "12 December 2026"),
            "after_related": ' <p class="series-nav"><strong>See also:</strong> <a href="/health-tips/generic-name-vs-brand-name/">Generic Name vs Brand Name</a> · <a href="/health-tips/expiry-date-vs-manufacturing-date-medicine/">Expiry Date vs Manufacturing Date</a></p> <p class="series-nav"><strong>Previous in series:</strong> <a href="/blog/side-effects-vs-adverse-drug-reactions/">Side Effects vs Adverse Drug Reactions</a> · <strong>Start the series:</strong> <a href="/blog/how-medicines-work-in-the-body-series/">How Medicines Work in the Body</a></p>',
        },
        "bn": {
            "path": "health-tips/how-to-read-a-medicine-label-bangla",
            "title": "ওষুধের লেবেল পড়ার নিয়ম: Strength, Dose ও Expiry | Sayedul Abrar",
            "desc": "ওষুধের লেবেল পড়ার নিয়ম: জেনেরিক নাম, শক্তি (strength), ডোজ, সতর্কতা, মেয়াদ (EXP), ব্যাচ নম্বর ও সংরক্ষণের নির্দেশনা সহজ ভাষায়।",
            "crumb": "ওষুধের লেবেল কীভাবে পড়বেন",
            "byline": ("15 November 2026", "১২ ডিসেম্বর ২০২৬"),
            "h2": {
                "১. কোন label বা তথ্যপত্র পড়ছেন তা বুঝুন": "১. কোন লেবেল বা তথ্যপত্র পড়ছেন তা বুঝুন",
                "২. Brand name ও generic name যাচাই করুন": "২. ব্র্যান্ড নাম ও জেনেরিক নাম যাচাই করুন",
                "৩. Strength, dosage form ও dose-এর পার্থক্য বুঝুন": "৩. শক্তি (strength), ডোজের ধরন ও ডোজের পার্থক্য বুঝুন",
                "৬. MFG, EXP ও batch number দেখুন": "৬. উৎপাদনের তারিখ (MFG), মেয়াদ (EXP) ও ব্যাচ নম্বর দেখুন",
                "৮. ওষুধের label যাচাইয়ের সহজ checklist": "৮. ওষুধের লেবেল যাচাইয়ের সহজ চেকলিস্ট",
            },
            "after_related": ' <p class="series-nav"><strong>আরও পড়ুন:</strong> <a href="/health-tips/generic-name-vs-brand-name-bangla/">Generic Name ও Brand Name</a> · <a href="/health-tips/expiry-date-vs-manufacturing-date-medicine-bangla/">Expiry Date ও Manufacturing Date</a></p> <p class="series-nav"><strong>আগের লেখা:</strong> <a href="/blog/side-effects-vs-adverse-drug-reactions-bangla/">পার্শ্বপ্রতিক্রিয়া বনাম Adverse Drug Reaction</a> · <strong>সিরিজের শুরু:</strong> <a href="/blog/how-medicines-work-in-the-body-series-bangla/">How Medicines Work in the Body</a></p>',
        },
    },
}


def jesc(t):
    return json.dumps(t, ensure_ascii=False)[1:-1]


def upgrade(key, lang):
    c = CFG[key][lang]
    sec_name, sec_url = CFG[key]["section"]
    f = ROOT / c["path"] / "index.html"
    s = f.read_text(encoding="utf-8")
    log = []
    url = f"{SITE}/{c['path']}/"
    if "BreadcrumbList" not in s:
        bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": sec_name, "item": SITE + sec_url},
            {"@type": "ListItem", "position": 3, "name": c["crumb"], "item": url}]}
        s = s.replace("</head>", '<script type="application/ld+json">' + json.dumps(bc, ensure_ascii=False, separators=(",", ":")) + "</script></head>", 1)
        log.append("breadcrumb")
    if c.get("title"):
        s, n = re.subn(r"<title>.*?</title>", "<title>" + c["title"] + "</title>", s, count=1, flags=re.S)
        log.append(f"title {len(c['title'])}")
    if c.get("desc"):
        assert len(c["desc"]) <= 160, (key, lang, len(c["desc"]))
        old = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
        n = s.count(f'content="{old}"')
        s = s.replace(f'content="{old}"', f'content="{c["desc"]}"')
        # BlogPosting description only (visible lede and image texts unchanged)
        i = s.find('"@type":"BlogPosting"')
        j = s.find('"description":"' + jesc(old) + '"', i)
        if i >= 0 and j >= 0:
            s = s[:j] + '"description":"' + jesc(c["desc"]) + '"' + s[j + len(jesc(old)) + 16:]
            n += 1
        log.append(f"desc {len(old)}->{len(c['desc'])} x{n}")
    heads = re.findall(r"<h2[^>]*>(.*?)</h2>", s, re.S)
    for a, b in c.get("h2", {}).items():
        num = a.split(" ")[0]
        cand = [h for h in heads if h.split(" ")[0] == num]
        assert len(cand) == 1, (key, lang, a, cand)
        n = s.count(cand[0])
        s = s.replace(cand[0], b)
        log.append(f"h2 x{n}")
    if c.get("before_next") and c["before_next"] not in s:
        assert c["next_marker"] in s
        s = s.replace(c["next_marker"], c["before_next"] + c["next_marker"], 1)
        log.append("prev+related")
    if c.get("after_related") and c["after_related"] not in s:
        m = re.search(r'<p class="series-nav"><strong>(Related reading|সম্পর্কিত লেখা):</strong>.*?</p>', s, re.S)
        s = s[:m.end()] + c["after_related"] + s[m.end():]
        log.append("see-also+prev+hub")
    if c.get("byline"):
        a, b = c["byline"]
        if a in s:
            s = s.replace(a, b)
            log.append("byline")
    s, n = re.subn(r'"dateModified":"[^"]*"', f'"dateModified":"{TODAY}"', s)
    s = re.sub(r'(<meta property="article:modified_time" content=")[^"]*', r"\g<1>" + TODAY + "T10:00:00+06:00", s)
    log.append(f"dateModified x{n}")
    f.write_text(s, encoding="utf-8")
    print(key, lang, ", ".join(log))


if __name__ == "__main__":
    for k in sys.argv[1:]:
        upgrade(k, "en")
        upgrade(k, "bn")
