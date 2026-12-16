"""9 Dec 2026: act on the last-7-days Search Console export.
1) Cold-chain page: add the two exact phrases people searched ("pharma cold chain management",
   "pharmaceutical cold storage") as FAQ entries (visible text + FAQPage schema identical). Uses only
   facts already stated on the page.
2) Contextual internal links (same language only, additive, idempotent) to the pages that earn
   impressions but have few inbound links: Bangla iron-tablet page, cold-chain page, DGDA notice."""
import re, json, html, os, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; os.chdir(R)
TODAY = '2026-12-09'

# ---------- 1) FAQ additions on the cold-chain page ----------
def add_faq(path, q, a):
    f = R / path; t = f.read_text(encoding='utf-8')
    if q in t: print('skip (already there)', q); return
    m = re.search(r'<h2 id="faq">[^<]*</h2>', t); assert m
    t = t[:m.end()] + f'<h3>{html.escape(q, quote=False)}</h3><p>{html.escape(a, quote=False)}</p>' + t[m.end():]
    def patch(mm):
        data = json.loads(mm.group(2)); done = [False]
        def walk(x):
            if isinstance(x, dict):
                if x.get('@type') == 'FAQPage':
                    x['mainEntity'].insert(0, {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}); done[0] = True
                for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(data)
        return mm.group(1) + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + mm.group(3) if done[0] else mm.group(0)
    t = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', patch, t, flags=re.S)
    t = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified":"{TODAY}"', t)
    t = re.sub(r'(article:modified_time" content=")[^"]*', r'\g<1>' + TODAY, t)
    f.write_text(t, encoding='utf-8')
    ok = all(json.loads(b) for b in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', t))
    print('faq added:', q, '| json-ld valid:', ok)

CC = 'blog/pharmaceutical-cold-chain-medicines-storage-transport/index.html'
add_faq(CC, 'What is pharmaceutical cold storage?',
 'Pharmaceutical cold storage means keeping a temperature-sensitive medicine within the range on its approved label. Some products are refrigerated at 2–8°C and some are frozen, but not every medicine needs cold storage. A refrigerator alone does not guarantee correct storage: equipment qualification, temperature mapping, calibrated monitoring, alarms and contingency plans are also needed.')
add_faq(CC, 'What is pharma cold chain management?',
 'Pharma cold chain management means planning, controlling and documenting the storage and transport of time- and temperature-sensitive medicines so they stay within the conditions set on the product label. It covers qualified storage equipment, calibrated temperature monitoring, trained staff, suitable packaging, records at every hand-off and a plan for what to do after a temperature excursion. WHO TRS 961, Annex 9 provides model guidance.')

# ---------- 2) internal links ----------
PAIRS = {  # target base slug -> source base slugs (topically related)
 "how-to-take-iron-tablets-properly": ["bioavailability-explained", "drug-interactions-explained", "do-you-need-vitamin-supplements-multivitamin", "immediate-sustained-enteric-coated-medicines"],
 "pharmaceutical-cold-chain-medicines-storage-transport": ["global-pharmaceutical-supply-chain", "measles-symptoms-mr-vaccine-bangladesh", "medicine-stability-testing-how-shelf-life-is-established", "expiry-date-vs-manufacturing-date-medicine", "how-to-spot-fake-medicine-bangladesh"],
 "dgda-bioequivalence-notice-2026-explained": ["generic-name-vs-brand-name", "bioavailability-explained", "biosimilars-explained", "pharmaceutical-marketing-strategy-bangladesh", "what-is-the-pharmaceutical-industry"],
}
def find(slug):
    for d in ("health-tips", "blog"):
        p = f"{d}/{slug}/index.html"
        if os.path.exists(p):
            s = open(p, encoding="utf8").read()
            if "ht-redirect" not in s and 'http-equiv="refresh"' not in s: return f"/{d}/{slug}/"
    return None
def label(url):
    s = open(url.strip("/") + "/index.html", encoding="utf8").read()
    t = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
    return re.sub(r"\s*\|\s*Sayedul Abrar\s*$", "", t).strip()
def desc(url):
    s = open(url.strip("/") + "/index.html", encoding="utf8").read()
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    d = html.unescape(m.group(1)) if m else ""
    d = re.split(r'(?<=[.।?])\s', d)[0]
    if len(d) > 95: d = d[:95].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return d
added = []; skipped = []
LIST_RE = re.compile(r'(<h2[^>]*>\s*(?:Related reading|আরও পড়ুন)\s*</h2>\s*<ul>)(.*?)(</ul>)', re.S)
CARD_RE = re.compile(r'(<section class="related">.*?<div class="related-track">)(.*?)(</div></section>)', re.S)
for tbase, srcs in PAIRS.items():
    for suf in ("", "-bangla"):
        t = find(tbase + suf)
        if not t: continue
        lab = label(t); dsc = desc(t)
        for sb in srcs:
            su = find(sb + suf)
            if not su or su == t: continue
            f = su.strip("/") + "/index.html"; s = open(f, encoding="utf8").read()
            if f'href="{t}"' in re.sub(r"<footer.*?</footer>|<header.*?</header>|<!--more-articles-->.*?<!--/more-articles-->", "", s, flags=re.S): continue
            m = LIST_RE.search(s)  # permanent lists only: the more-articles block is rebuilt by CI (article_index.py)
            if m:
                ins = f'<li><a href="{t}">{html.escape(lab, quote=False)}</a></li>'
            else:
                m = CARD_RE.search(s)
                if not m: skipped.append(su); continue
                ins = f'<a class="related-card" href="{t}"><strong>{html.escape(lab, quote=False)}</strong><span>{html.escape(dsc, quote=False)}</span></a>'
            s = s[:m.end(2)] + ins + s[m.end(2):]; open(f, "w", encoding="utf8").write(s); added.append((su, t))
print("links added:", len(added))
for a in added: print("  ", a[0], "->", a[1])
print("sources with no permanent related list (skipped):", sorted(set(skipped)))

# ---------- sitemap lastmod for the page whose content changed ----------
sm = R / 'sitemap.xml'; s = sm.read_text(encoding='utf-8')
s, n = re.subn(r'(<loc>https://sayedulabrar\.site/blog/pharmaceutical-cold-chain-medicines-storage-transport/</loc>\s*<lastmod>)[^<]+', r'\g<1>' + TODAY, s)
sm.write_text(s, encoding='utf-8'); print('sitemap lastmod updated:', n)

# ---------- 3) one in-body "Related reading" line where the source page has no related list ----------
IRON_S = {"en": "A practical example: tea, coffee, calcium and acid-lowering medicines may reduce how much iron the body absorbs.",
          "bn": "একটি বাস্তব উদাহরণ: চা, কফি, ক্যালসিয়াম ও অ্যাসিড কমানোর ওষুধ শরীরে আয়রনের শোষণ কমিয়ে দিতে পারে।"}
CC_SUPPLY = {"en": "It explains how temperature-sensitive medicines are kept within label conditions from manufacturer to patient.",
             "bn": "তাপমাত্রা-সংবেদনশীল ওষুধ উৎপাদক থেকে রোগী পর্যন্ত লেবেলে নির্ধারিত শর্তে কীভাবে রাখা হয়, তা এখানে ব্যাখ্যা করা হয়েছে।"}
CC_STAB = {"en": "It shows how the storage conditions set by stability data are protected during storage and transport.",
           "bn": "স্থিতিশীলতা পরীক্ষার ভিত্তিতে নির্ধারিত সংরক্ষণ শর্ত সংরক্ষণ ও পরিবহনের সময় কীভাবে রক্ষা করা হয়, তা এখানে দেখুন।"}
INLINE = [
 ("drug-interactions-explained", "how-to-take-iron-tablets-properly", IRON_S),
 ("global-pharmaceutical-supply-chain", "pharmaceutical-cold-chain-medicines-storage-transport", CC_SUPPLY),
 ("medicine-stability-testing-how-shelf-life-is-established", "pharmaceutical-cold-chain-medicines-storage-transport", CC_STAB),
]
REF_RE = re.compile(r'<h2[^>]*>\s*(?:References|তথ্যসূত্র)[^<]*</h2>')
n3 = 0
for sb, tb, sent in INLINE:
    for suf, lang in (("", "en"), ("-bangla", "bn")):
        su, t = find(sb + suf), find(tb + suf)
        if not su or not t: print("missing", sb + suf); continue
        f = su.strip("/") + "/index.html"; s = open(f, encoding="utf8").read()
        if f'href="{t}"' in re.sub(r"<!--more-articles-->.*?<!--/more-articles-->", "", s, flags=re.S): continue
        m = REF_RE.search(s)
        if not m: print("no references heading", f); continue
        pre = "Related reading:" if lang == "en" else "সম্পর্কিত লেখা:"
        p = f'<p>{pre} <a href="{t}">{html.escape(label(t), quote=False)}</a>{"." if lang == "en" else "।"} {html.escape(sent[lang], quote=False)}</p>'
        s = s[:m.start()] + p + s[m.start():]; open(f, "w", encoding="utf8").write(s); n3 += 1; print("inline link:", su, "->", t)
print("in-body links added:", n3)
