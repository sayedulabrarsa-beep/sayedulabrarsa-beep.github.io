"""Production source for the bilingual menstrual-health feature.
The editorial copy is maintained in the reviewable Markdown file under _src/drafts.
"""
from pathlib import Path
import re, html
ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "_src/drafts/health-tips/menstrual-health-reusable-products-hygiene-bangladesh.md"
SLUG = "menstrual-health-reusable-products-hygiene-bangladesh"
DATE = "2026-12-21"

def inline(s):
    s = html.escape(s.strip(), quote=False)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)
    return s

def parse_blocks(lines):
    out, para, items, list_kind = [], [], [], None
    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + " ".join(inline(x) for x in para) + "</p>")
            para = []
    def flush_list():
        nonlocal items, list_kind
        if items:
            tag = "ol" if list_kind == "ol" else "ul"
            out.append("<" + tag + ">" + "".join("<li>" + inline(x) + "</li>" for x in items) + "</" + tag + ">")
            items, list_kind = [], None
    for raw in lines:
        line = raw.strip()
        if not line:
            flush_para(); flush_list(); continue
        m = re.match(r'^\d+\.\s+(.*)$', line)
        b = re.match(r'^[-*]\s+(.*)$', line)
        if m or b:
            flush_para()
            kind = "ol" if m else "ul"
            if list_kind and list_kind != kind: flush_list()
            list_kind = kind
            items.append(m.group(1) if m else b.group(1))
        else:
            flush_list()
            if line.startswith("### "):
                flush_para(); out.append("<h3>" + inline(line[4:]) + "</h3>")
            else:
                para.append(line)
    flush_para(); flush_list()
    return "\n".join(out)

def section_content(lines):
    return parse_blocks(lines)

def parse_language(text, language):
    marker = "# English edition" if language == "en" else "# বাংলা সংস্করণ"
    start = text.index(marker) + len(marker)
    chunk = text[start:]
    other = "# বাংলা সংস্করণ" if language == "en" else None
    if other and other in chunk: chunk = chunk.split(other, 1)[0]
    lines = chunk.strip().splitlines()
    # Discard the edition title, retain intro paragraphs.
    while lines and (not lines[0].strip() or lines[0].startswith("# ")): lines.pop(0)
    faq_i = next(i for i,x in enumerate(lines) if x.startswith("## Frequently asked questions") or x.startswith("## সাধারণ প্রশ্নোত্তর"))
    ref_i = next(i for i,x in enumerate(lines) if x.startswith("## References") or x.startswith("## তথ্যসূত্র"))
    pre = lines[:faq_i]
    ref_lines = lines[ref_i+1:]
    # Intro paragraphs end at the first H2.
    h2 = next(i for i,x in enumerate(pre) if x.startswith("## "))
    intro = parse_blocks(pre[:h2])
    intro_paras = re.findall(r"<p>(.*?)</p>", intro, re.S)
    quick = " ".join(intro_paras)
    story = (
        ("A practical example", [
            "A student who prefers reusable cloth pads may have clean water and soap but no private place to dry them. A respectful health worker explains the washing and complete-drying steps, discusses other suitable products, and supports the person's choice without pressure."
        ]) if language == "en" else
        ("একটি ব্যবহারিক উদাহরণ", [
            "একজন শিক্ষার্থী পুনর্ব্যবহারযোগ্য কাপড়ের প্যাড পছন্দ করেন, কিন্তু তাঁর কাছে পানি ও সাবান থাকলেও ব্যক্তিগতভাবে শুকানোর জায়গা নেই। একজন স্বাস্থ্যকর্মী তাঁকে ধোয়া ও সম্পূর্ণ শুকানোর নিয়ম বোঝান, অন্য উপযুক্ত পণ্যের কথাও বলেন এবং কোনো চাপ না দিয়ে তাঁর পছন্দকে সম্মান করেন।"
        ])
    )
    sections = []
    current = None; buf = []
    for line in pre[h2:]:
        if line.startswith("## "):
            if current is not None: sections.append((current, section_content(buf)))
            current = line[3:].strip(); buf = []
        else: buf.append(line)
    if current is not None: sections.append((current, section_content(buf)))
    # Parse FAQ heading and answers.
    faq_lines = lines[faq_i+1:ref_i]
    faq=[]; q=None; answer=[]
    for line in faq_lines:
        if line.startswith("### "):
            if q is not None: faq.append((inline(q), inline(" ".join(x.strip() for x in answer if x.strip()))))
            q=line[4:].strip(); answer=[]
        elif line.strip(): answer.append(line.strip())
    if q is not None: faq.append((inline(q), inline(" ".join(answer))))
    # References are numbered Markdown links.
    refs=[]
    for line in ref_lines:
        m=re.match(r'^\d+\.\s+(.*)$',line.strip())
        if m: refs.append(inline(m.group(1)))
    if language == "en":
        doctor_intro="Seek medical advice for any of these concerns:"
        doctor=["Very heavy or prolonged bleeding","Severe or worsening period pain","Bleeding between periods or an unexpected change in menstrual pattern","Persistent itching, burning, unusual discharge or odour, or fever","Fainting, sudden severe pain or heavy bleeding with dizziness needs urgent assessment"]
        takeaways=[
            "Choose a product that suits your body, circumstances and preference.",
            "Change menstrual products when wet, soaked or uncomfortable.",
            "Wash reusable cloth pads thoroughly and dry them completely before storage.",
            "Wash the external vulva gently; do not douche or clean inside the vagina.",
            "Seek care for severe, unusual or persistent symptoms."
        ]
        return dict(title="Menstrual Health in Bangladesh: Safe Reusable Products, Hygiene and What New Research Shows",
          h1="Menstrual Health in Bangladesh: Safe Products, Hygiene and Informed Choice",
          short="Menstrual Health in Bangladesh: Safe Products and Hygiene",
          card="What Bangladesh's latest research says about reusable menstrual products, washing, drying and informed choice.",
          desc="A practical guide to menstrual health in Bangladesh: reusable cloth pad hygiene, washing and drying, product choice, warning symptoms and findings from a 2026 icddr,b trial.",
          kw="menstrual health Bangladesh, reusable cloth pads, menstrual hygiene, Sultana Pad study, icddrb menstrual health trial, period hygiene, menstrual products, Sayedul Abrar",
          tag="MENSTRUAL HEALTH",
          lead="Menstrual health needs more than a product. Learn how to choose menstrual materials, use reusable cloth pads more hygienically, and understand what recent Bangladesh research does—and does not—show.",
          cover_title='Menstrual health: <span class="a">safe choices</span>, better support',
          cover_sub="Reusable products, practical hygiene and Bangladesh research.",
          img_points=["Choose a suitable product","Change when wet or soaked","Wash with clean water and soap","Dry completely before reuse","Store clean and dry"],
          quick=quick, story=story, sections=sections, doctor_intro=doctor_intro, doctor=doctor,
          takeaways=takeaways, faq=faq, refs=refs)
    doctor_intro="যেসব উপসর্গে স্বাস্থ্যকর্মীর পরামর্শ নেওয়া উচিত:"
    doctor=["অতিরিক্ত বা দীর্ঘস্থায়ী রক্তপাত","তীব্র বা ক্রমশ বাড়তে থাকা মাসিকের ব্যথা","দুই মাসিকের মাঝখানে রক্তপাত বা মাসিকের ধরনে অপ্রত্যাশিত পরিবর্তন","দীর্ঘস্থায়ী চুলকানি, জ্বালাপোড়া, অস্বাভাবিক স্রাব বা দুর্গন্ধ কিংবা জ্বর","অজ্ঞান হওয়া, হঠাৎ তীব্র ব্যথা বা মাথা ঘোরাসহ অতিরিক্ত রক্তপাত হলে জরুরি মূল্যায়ন দরকার"]
    takeaways=["নিজের শরীর, পরিস্থিতি ও পছন্দ অনুযায়ী পণ্য বেছে নিন।","ভিজে গেলে, রক্তে পূর্ণ হলে বা অস্বস্তি হলে পণ্য বদলান।","পুনর্ব্যবহারযোগ্য কাপড় ভালোভাবে ধুয়ে সম্পূর্ণ শুকিয়ে সংরক্ষণ করুন।","বাইরের যৌনাঙ্গ আলতোভাবে পরিষ্কার করুন; যোনির ভেতর ধোয়া বা ডুশ ব্যবহার করবেন না।","তীব্র, অস্বাভাবিক বা দীর্ঘস্থায়ী উপসর্গ হলে স্বাস্থ্যসেবা নিন।"]
    return dict(title="বাংলাদেশে মাসিক স্বাস্থ্য: নিরাপদ পণ্য, পরিচ্ছন্নতা ও সচেতন পছন্দ",
      h1="মাসিক স্বাস্থ্য: নিরাপদ পণ্য ব্যবহার ও পরিচ্ছন্নতার নিয়ম",
      short="বাংলাদেশে মাসিক স্বাস্থ্য: নিরাপদ পণ্য ও পরিচ্ছন্নতা",
      card="পুনর্ব্যবহারযোগ্য পণ্য, ধোয়া-শুকানো এবং সচেতন পছন্দ নিয়ে বাংলাদেশের সাম্প্রতিক গবেষণা কী বলছে জানুন।",
      desc="বাংলাদেশে মাসিক স্বাস্থ্য নিয়ে ব্যবহারিক নির্দেশনা: পুনর্ব্যবহারযোগ্য কাপড়ের প্যাডের পরিচ্ছন্নতা, ধোয়া-শুকানো, পণ্য বেছে নেওয়া, সতর্কতামূলক উপসর্গ এবং ২০২৬ সালের icddr,b গবেষণার ফল।",
      kw="মাসিক স্বাস্থ্য বাংলাদেশ, পুনর্ব্যবহারযোগ্য কাপড়ের প্যাড, মাসিকের পরিচ্ছন্নতা, Sultana Pad গবেষণা, icddrb menstrual health trial, মাসিক পণ্য, সাইয়্যেদুল আবরার",
      tag="মাসিক স্বাস্থ্য",
      lead="মাসিক স্বাস্থ্য নিশ্চিত করতে শুধু একটি পণ্য যথেষ্ট নয়। উপযুক্ত পণ্য বেছে নেওয়া, পুনর্ব্যবহারযোগ্য কাপড়ের প্যাড পরিচ্ছন্নভাবে ব্যবহার এবং বাংলাদেশের সাম্প্রতিক গবেষণার ফল ও সীমাবদ্ধতা জানুন।",
      cover_title='মাসিক স্বাস্থ্য: <span class="a">নিরাপদ পছন্দ</span>, সচেতন যত্ন',
      cover_sub="পুনর্ব্যবহারযোগ্য পণ্য, পরিচ্ছন্নতা ও বাংলাদেশের গবেষণা।",
      img_points=["উপযুক্ত পণ্য বেছে নিন","ভিজে গেলে বদলান","সাবান-পানি দিয়ে ধুয়ে নিন","সম্পূর্ণ শুকিয়ে নিন","পরিষ্কার ও শুকনো রাখুন"],
      quick=quick, story=story, sections=sections, doctor_intro=doctor_intro, doctor=doctor,
      takeaways=takeaways, faq=faq, refs=refs)

TEXT = DRAFT.read_text(encoding="utf-8")
EN = parse_language(TEXT, "en")
BN = parse_language(TEXT, "bn")
ARTICLES = [{
 "slug":SLUG, "date":DATE, "mins":9, "pal":"teal", "pal2":"sage", "icon":"drop",
 "about":"Menstrual health", "related":["how-to-make-and-give-ors-correctly","how-to-read-a-medicine-label","iron-deficiency-vs-anemia","early-signs-of-diabetes"],
 "img":{
  "cover":{"file":"menstrual-health-bangladesh-cover","v":1,"full":False,"alt":"A respectful, text-free flat illustration of a Bangladeshi adult woman in modest clothing beside clean reusable menstrual cloth pads, soap, water and a private drying area.","cap":"Menstrual health includes informed product choice, washing, complete drying and privacy.","alt_bn":"শালীন পোশাকে বাংলাদেশের এক প্রাপ্তবয়স্ক নারী; পাশে পরিষ্কার পুনর্ব্যবহারযোগ্য মাসিকের কাপড়, সাবান, পানি ও ব্যক্তিগতভাবে শুকানোর ব্যবস্থা—লেখাবিহীন পরিচ্ছন্ন চিত্র।","cap_bn":"মাসিক স্বাস্থ্য মানে সচেতন পণ্য নির্বাচন, ধোয়া, সম্পূর্ণ শুকানো ও গোপনীয়তা।","photo":"menstrual-health-cover.webp","pw":58},
  "takeaways":{"file":"menstrual-health-bangladesh-key-takeaways","v":1,"alt":"A text-free illustration of clean reusable menstrual cloth pads, soap, water, a drying line and a clean storage pouch.","cap":"Core hygiene steps for reusable menstrual products.","alt_bn":"পরিষ্কার পুনর্ব্যবহারযোগ্য মাসিকের কাপড়, সাবান, পানি, শুকানোর দড়ি ও পরিষ্কার সংরক্ষণ ব্যাগের লেখাবিহীন চিত্র।","cap_bn":"পুনর্ব্যবহারযোগ্য মাসিক পণ্যের পরিচ্ছন্নতার মূল ধাপ।"}
 },
 "en":EN,"bn":BN
}]
