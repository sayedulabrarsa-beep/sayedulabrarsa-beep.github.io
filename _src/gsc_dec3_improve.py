"""3 Dec 2026: Search Console-driven improvements. Idempotent, additive.
1) New FAQ entries (visible + FAQPage JSON-LD) using the wording people actually search.
2) A few FAQ question rewrites to match searched phrasing.
3) Redirect stubs under /blog/ get the target page's title + description.
"""
import re, json, html, os, glob, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
TODAY = "2026-12-03"

ADD = {
 "health-tips/expiry-date-vs-manufacturing-date-medicine-bangla": ("ওষুধের প্যাকে মেয়াদ কোথায় থাকে?", [
  ("ওষুধের মেয়াদ কিভাবে বুঝবো?", "প্যাকে EXP বা Expiry Date লেখা তারিখটি দেখুন; সেটিই মেয়াদ শেষের তারিখ। শুধু মাস ও বছর (যেমন 07/2027) ছাপা থাকলে সেই মাসের শেষ দিন পর্যন্ত ওষুধ ব্যবহার করা যায়। MFG হলো উৎপাদনের তারিখ, শেষ ব্যবহারের তারিখ নয়। তারিখ পড়া না গেলে ফার্মাসিস্টকে দেখান।"),
  ("এক্সপায়ারি ডেট কী? EXP এর অর্থ কী?", "এক্সপায়ারি ডেট (EXP) মানে মেয়াদ শেষের তারিখ, যাকে মেয়াদ উত্তীর্ণের তারিখও বলা হয়। নির্দেশ অনুযায়ী সংরক্ষণ করলে এই তারিখ পর্যন্ত ওষুধের শক্তি ও গুণমান নির্ধারিত মানে থাকার কথা। এই তারিখের পর ওষুধ ব্যবহার করবেন না।"),
 ]),
 "health-tips/how-to-take-iron-tablets-properly-bangla": ("মল কালচে হচ্ছে কেন?", [
  ("আয়রন ট্যাবলেট কখন খেতে হয়: সকালে না রাতে?", "দিনের যে সময়েই খান, নিয়মটি একই। NHS বলছে ফেরাস সালফেট খালি পেটে সবচেয়ে ভালো কাজ করে, অর্থাৎ খাবারের ৩০ মিনিট আগে বা ২ ঘণ্টা পরে। পেটে অস্বস্তি হলে খাবারের সঙ্গে বা পরে খেতে পারেন। নিজের ওষুধের লিফলেট ও চিকিৎসকের নির্দেশ মানুন।"),
  ("আয়রন ট্যাবলেট দিনে কয়বার খেতে হয়?", "কতবার ও কত মাত্রায় খাবেন তা চিকিৎসকের প্রেসক্রিপশন বা প্যাকের লিফলেটে লেখা থাকে এবং রোগীভেদে আলাদা হয়। নিজে মাত্রা বাড়াবেন বা কমাবেন না। ডোজ বাদ পড়লে পরের ডোজ দ্বিগুণ করবেন না।"),
 ]),
 "health-tips/how-to-take-iron-tablets-properly": ("Why are my stools dark?", [
  ("How long after taking iron can I eat?", "The NHS describes taking many ferrous sulfate tablets on an empty stomach, about 30 minutes before food or 2 hours after a meal, so waiting around 30 minutes fits that guidance. If iron upsets your stomach, you can take it with or after food. If your leaflet or prescriber gives a different gap, follow that."),
  ("Can I take an iron tablet at night after dinner?", "You can, but dinner may reduce absorption. The NHS says ferrous sulfate works best on an empty stomach, about 2 hours after a meal, and tea, coffee, eggs and dairy should be kept 2 hours apart from it. A little less absorption is better than stopping, so ask your pharmacist which timing suits you."),
  ("Can I take iron tablets with milk or orange juice?", "Milk and other dairy can reduce iron absorption, so keep a 2-hour gap. The NHS says a doctor or pharmacist may suggest orange juice or a vitamin C supplement with the tablet, because vitamin C may help absorption. Ask first if you have hereditary haemochromatosis."),
 ]),
 "blog/quality-assurance-vs-quality-control-bangla": ("QA কি QC-এর চেয়ে বেশি গুরুত্বপূর্ণ?", [
  ("কোয়ালিটি অ্যাসুরেন্স ও কোয়ালিটি কন্ট্রোলের মধ্যে পার্থক্য কী? (QA vs QC)", "কোয়ালিটি অ্যাসিউরেন্স (অ্যাসুরেন্স, QA) এমন পরিকল্পিত ব্যবস্থা ও প্রক্রিয়া তৈরি করে, যাতে মানের সমস্যা আগেই প্রতিরোধ করা যায়। কোয়ালিটি কন্ট্রোল (QC) নমুনা সংগ্রহ করে নির্ধারিত specification অনুযায়ী পরীক্ষা করে। দুটি আলাদা, কিন্তু একসঙ্গে কাজ করে।"),
 ]),
 "blog/good-manufacturing-practices-gmp-pharmaceutical-quality-bangla": ("GMP কি শুধু Quality Control বা মান পরীক্ষা?", [
  ("GMP এর পূর্ণরূপ কী?", "GMP-এর পূর্ণরূপ Good Manufacturing Practice, বাংলায় গুড ম্যানুফ্যাকচারিং প্র্যাকটিস। ওষুধ যেন ধারাবাহিকভাবে মান অনুযায়ী তৈরি ও নিয়ন্ত্রিত হয়, সেজন্য এটি উৎপাদনের মানদণ্ড ও অনুশীলন নির্ধারণ করে।"),
 ]),
 "blog/drug-half-life-explained-bangla": ("সহজ ভাষায় ওষুধের হাফ-লাইফ কী?", [
  ("ওষুধের অর্ধজীবন (হাফ-লাইফ) মানে কী?", "অর্ধজীবন বা হাফ-লাইফ হলো শরীরে ওষুধের পরিমাণ বা রক্তে ঘনত্ব অর্ধেকে নামতে যে সময় লাগে। সাধারণত ৪–৫ হাফ-লাইফ পরে ওষুধ প্রায় সম্পূর্ণ শরীর থেকে বেরিয়ে যায়। এটি ওষুধভেদে ও ব্যক্তিভেদে আলাদা হতে পারে।"),
 ]),
 "blog/pharmaceutical-cold-chain-medicines-storage-transport": ("What does DGDA guidance say in Bangladesh?", [
  ("What is the cold chain for medicines?", "The pharmaceutical cold chain is a controlled, monitored and documented journey for medicines that are sensitive to time and temperature. It links the manufacturer, warehouse, transport provider, distributor, pharmacy or hospital and patient. The product label sets the required conditions."),
  ("What is temperature-controlled transport for pharmaceuticals?", "It means moving temperature-sensitive medicines within the conditions set by the manufacturer, using suitable packaging, trained staff and reliable temperature records at every hand-off. WHO TRS 961, Annex 9 provides model guidance for storing and transporting these products."),
  ("Why is the cold chain important for medicines?", "A medicine can leave a manufacturing site within specification, yet face heat, freezing, delays or a power failure before it reaches a patient. A controlled cold chain helps protect quality at every hand-off, not just inside a refrigerator."),
 ]),
 "blog/bioavailability-explained-bangla": ("x", []),
}
# (path, old question substring, new full question)
RENAME = [
 ("health-tips/expiry-date-vs-manufacturing-date-medicine-bangla","ওষুধের প্যাকে মেয়াদ কোথায় থাকে?","ওষুধের ডেট (মেয়াদ) প্যাকের কোথায় লেখা থাকে?"),
 ("health-tips/expiry-date-vs-manufacturing-date-medicine-bangla","একটা ঔষধের মেয়াদ কতদিন থাকে?","ঔষধ বা ট্যাবলেটের মেয়াদ কতদিন থাকে?"),
 ("health-tips/how-to-take-iron-tablets-properly-bangla","আয়রন ট্যাবলেট খাওয়ার সবচেয়ে ভালো সময় কখন?","আয়রন (আইরন) ট্যাবলেট খাওয়ার নিয়ম ও সবচেয়ে ভালো সময় কখন?"),
 ("blog/bioavailability-explained-bangla","সহজ ভাষায় বায়োঅ্যাভেইলেবিলিটি কী?","বায়োঅ্যাভেইলেবিলিটি (Bioavailability) কী? বাংলায় অর্থ"),
]

def esc(t): return html.escape(t, quote=False)

def ld_blocks(s):
    return list(re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S))

def update_ld(s, add=None, ren=None):
    for m in ld_blocks(s):
        try: d = json.loads(m.group(1))
        except Exception: continue
        items = d if isinstance(d, list) else [d]
        changed = False
        for x in items:
            if x.get("@type") == "FAQPage":
                names = [q["name"] for q in x["mainEntity"]]
                for old, new in (ren or []):
                    for q in x["mainEntity"]:
                        if old in q["name"] and new != q["name"]:
                            q["name"] = new; changed = True
                for q, a in (add or []):
                    if q not in names:
                        x["mainEntity"].append({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}}); changed = True
            if x.get("@type") in ("Article","BlogPosting") and x.get("dateModified") != TODAY and changed is not None:
                pass
        if changed:
            for x in items:
                if x.get("@type") in ("Article","BlogPosting"): x["dateModified"] = TODAY
            new = json.dumps(d, ensure_ascii=False, separators=(",",":"))
            s = s[:m.start(1)] + new + s[m.end(1):]
            return s, True   # offsets shift; one FAQPage block per page
    return s, False

def insert_visible(s, anchor, qa_list):
    # find anchor in visible HTML (after the last ld+json block)
    start = ld_blocks(s)[-1].end() if ld_blocks(s) else 0
    cand = [html.escape(anchor, quote=False), anchor, html.escape(anchor, quote=True)]
    pos = -1
    for c in cand:
        pos = s.find(c, start)
        if pos != -1: break
    if pos == -1: return s, False, "anchor not found"
    # details style?
    ds = s.rfind("<details", 0, pos)
    de_prev = s.rfind("</details>", 0, pos)
    if ds != -1 and ds > de_prev:
        end = s.find("</details>", pos) + len("</details>")
        tag = re.match(r"<details[^>]*>", s[ds:]).group(0)
        sm = re.search(r"<summary[^>]*>", s[ds:pos]); smtag = sm.group(0) if sm else "<summary>"
        ptag = re.search(r"<p[^>]*>", s[pos:end]); ptag = ptag.group(0) if ptag else "<p>"
        add = "".join(f"{tag}{smtag}{esc(q)}</summary>{ptag}{esc(a)}</p></details>" for q, a in qa_list)
        return s[:end] + add + s[end:], True, "details"
    # h3 style
    h3s = s.rfind("<h3", 0, pos)
    if h3s != -1 and pos - h3s < 400:
        tag = re.match(r"<h3[^>]*>", s[h3s:]).group(0)
        pe = s.find("</p>", pos) + 4
        ptag = re.search(r"<p[^>]*>", s[pos:pe]); ptag = ptag.group(0) if ptag else "<p>"
        add = "".join(f"{tag}{esc(q)}</h3>{ptag}{esc(a)}</p>" for q, a in qa_list)
        return s[:pe] + add + s[pe:], True, "h3"
    return s, False, "unknown markup"

def rename_visible(s, old, new):
    start = ld_blocks(s)[-1].end() if ld_blocks(s) else 0
    for o in (html.escape(old, quote=False), old):
        i = s.find(o, start)
        if i != -1:
            return s[:i] + esc(new) + s[i+len(o):], True
    return s, False

report = []
for page, (anchor, qa) in ADD.items():
    f = f"{page}/index.html"
    s = open(f, encoding="utf8").read(); o = s
    ren = [(a, b) for p, a, b in RENAME if p == page]
    # visible renames first
    for old, new in ren:
        s, ok = rename_visible(s, old, new)
    # additions that are new
    existing = set()
    for m in ld_blocks(s):
        try: d = json.loads(m.group(1))
        except Exception: continue
        for x in (d if isinstance(d, list) else [d]):
            if x.get("@type") == "FAQPage": existing |= {q["name"] for q in x["mainEntity"]}
    new_qa = [(q, a) for q, a in qa if q not in existing]
    anchor_txt = anchor
    for old, new in ren:
        if old == anchor: anchor_txt = new
    mode = "-"
    if new_qa:
        if anchor == "black": anchor_txt = None
        if anchor_txt is None:
            report.append((page, "skip: choose anchor")); continue
        s, ok, mode = insert_visible(s, anchor_txt, new_qa)
        if not ok: report.append((page, "FAIL " + mode)); continue
    s, ok = update_ld(s, add=new_qa, ren=ren)
    if s != o:
        open(f, "w", encoding="utf8").write(s)
    report.append((page, f"{mode}; +{len(new_qa)} faq; ld={ok}"))

# --- redirect stubs
n = 0
for f in glob.glob("blog/*/index.html"):
    s = open(f, encoding="utf8").read()
    if "ht-redirect" not in s or '<meta name="description"' in s: continue
    m = re.search(r'rel="canonical" href="https://sayedulabrar.site(/[^"]+)"', s)
    if not m: continue
    tf = m.group(1).strip("/") + "/index.html"
    if not os.path.exists(tf): continue
    t = open(tf, encoding="utf8").read()
    tt = re.search(r"<title>(.*?)</title>", t, re.S); td = re.search(r'<meta name="description" content="(.*?)"', t)
    if not (tt and td): continue
    s = re.sub(r"<title>.*?</title>", f"<title>{tt.group(1)}</title><meta name=\"description\" content=\"{td.group(1)}\">", s, count=1, flags=re.S)
    open(f, "w", encoding="utf8").write(s); n += 1
report.append(("stubs updated", n))
# --- English pages must not carry Bangla FAQ questions in their FAQPage schema (visible FAQ is English only)
for page in ["health-tips/how-to-take-iron-tablets-properly","health-tips/iron-deficiency-vs-anemia"]:
    f=f"{page}/index.html"; s=open(f,encoding="utf8").read()
    for m in ld_blocks(s):
        try: d=json.loads(m.group(1))
        except Exception: continue
        if isinstance(d,dict) and d.get("@type")=="FAQPage":
            keep=[q for q in d["mainEntity"] if not re.search("[\u0980-\u09ff]",q["name"])]
            if len(keep)!=len(d["mainEntity"]):
                d["mainEntity"]=keep; d.setdefault("inLanguage","en")
                s=s[:m.start(1)]+json.dumps(d,ensure_ascii=False,separators=(",",":"))+s[m.end(1):]
                open(f,"w",encoding="utf8").write(s); report.append((page,"removed Bangla Qs from EN FAQ schema",len(keep)))
            break
for r in report: print(r)
