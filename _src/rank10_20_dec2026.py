"""1 Dec 2026: re-optimise pages ranking #10-20 in Search Console (last 28 days).
Adds the exact phrases people searched as FAQ entries (visible text + FAQPage schema kept identical)."""
import re, json, html, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
TODAY = '2026-12-01'

def add_faq(path, qa, visible_fn):
    f = R / path; t = f.read_text(encoding='utf-8')
    q, a = qa
    assert q not in t, path
    t = visible_fn(t, q, a)
    # FAQPage schema (also inside @graph)
    def patch(m):
        data = json.loads(m.group(2))
        done = [False]
        def walk(x):
            if isinstance(x, dict):
                if x.get('@type') == 'FAQPage':
                    x['mainEntity'].insert(0, {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}); done[0] = True
                for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(data)
        return m.group(1) + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + m.group(3) if done[0] else m.group(0)
    t, n = re.subn(r'(<script type="application/ld\+json">)(.*?)(</script>)', patch, t, flags=re.S)
    t = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified":"{TODAY}"', t)
    t = re.sub(r'(article:modified_time" content=")[^"]*', r'\g<1>' + TODAY, t)
    f.write_text(t, encoding='utf-8')
    json_ok = all(json.loads(b) for b in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', t))
    print('ok', path, 'faq_in_schema=', json.dumps(q, ensure_ascii=False)[1:30] in t, json_ok)

def h3_after_faq_h2(t, q, a):  # bioavailability, how-medicines-work
    m = re.search(r'<h2 id="faq">[^<]*</h2>', t); assert m
    return t[:m.end()] + f'<h3>{html.escape(q, quote=False)}</h3><p>{html.escape(a, quote=False)}</p>' + t[m.end():]
def details_first(t, q, a):  # pharmacovigilance
    m = re.search(r'<h2 id="faq">[^<]*</h2>', t); assert m
    return t[:m.end()] + f'<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>\n' + t[m.end():]
def faq_div_end(t, q, a):  # iron BN: <div class="faq"> ... </div>
    i = t.find('<div class="faq">'); j = t.find('</div>', i); assert i > 0
    return t[:j] + f'<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>\n' + t[j:]

add_faq('health-tips/how-to-take-iron-tablets-properly-bangla/index.html', (
 'সরকারি আয়রন (আইরন) ট্যাবলেট খাওয়ার নিয়ম কী?',
 'সরকারি স্বাস্থ্যকেন্দ্র বা স্বাস্থ্যকর্মীর দেওয়া আয়রন ট্যাবলেটেও একই সাধারণ নিয়ম খাটে। পেটে অস্বস্তি না হলে খালি পেটে, না হলে খাবারের সঙ্গে বা পরে খান। চা, কফি, ডিম ও দুগ্ধজাত খাবারের আগে বা পরে ২ ঘণ্টার ব্যবধান রাখুন। কত ডোজ ও কতদিন খাবেন তা প্যাকেট ও স্বাস্থ্যকর্মীর নির্দেশ অনুযায়ী মানুন, নিজে বাড়াবেন না।'), faq_div_end)
add_faq('blog/bioavailability-explained-bangla/index.html', (
 'Bioequivalent মানে কী? (Bioequivalent meaning in Bengali)',
 'Bioequivalent (বায়োইকুইভ্যালেন্ট) মানে দুটি ওষুধ প্রোডাক্ট, যেমন জেনেরিক ও রেফারেন্স, শরীরে একই গতিতে ও একই মাত্রায় সক্রিয় উপাদান পৌঁছায়। এটি AUC ও Cmax তুলনা করে দেখা হয়। সাধারণত গড়ের অনুপাতের ৯০% কনফিডেন্স ইন্টারভাল ৮০–১২৫% সীমার মধ্যে থাকতে হয়।'), h3_after_faq_h2)
add_faq('blog/how-do-medicines-work-in-the-body-bangla/index.html', (
 'Pharmacodynamics মানে কী? (Pharmacodynamics meaning in Bengali)',
 'Pharmacodynamics (ফার্মাকোডাইনামিক্স) মানে ওষুধ শরীরের ওপর কী প্রভাব ফেলে এবং কীভাবে ফেলে। এতে receptor, enzyme বা অন্য target-এর সঙ্গে ওষুধের ক্রিয়া এবং dose–response সম্পর্ক আসে। সহজ কথায়, ওষুধ শরীরের সঙ্গে কী করে তা pharmacodynamics, আর শরীর ওষুধের সঙ্গে কী করে তা pharmacokinetics।'), h3_after_faq_h2)
add_faq('blog/pharmacovigilance-medicine-safety-monitoring-bangla/index.html', (
 'Pharmacovigilance meaning in Bengali: ফার্মাকোভিজিল্যান্স মানে কী?',
 'ফার্মাকোভিজিল্যান্স মানে ওষুধের পার্শ্বপ্রতিক্রিয়া ও অন্যান্য ওষুধ-সংক্রান্ত সমস্যা শনাক্ত, মূল্যায়ন, বোঝা এবং প্রতিরোধ করার বিজ্ঞান ও কার্যক্রম। সহজ বাংলায় এটি ওষুধের নিরাপত্তা পর্যবেক্ষণ।'), details_first)

# Malifa price FAQ via the data file (house rule: no prices listed; point to the pack MRP)
p = R / '_src/data/brand_faqs.json'; d = json.loads(p.read_text(encoding='utf-8'))
d['malifa']['en'].append(["What is the price of Malifa 30 in Bangladesh?", "The maximum retail price (MRP) is printed on every pack. Online pharmacy prices can differ from the printed MRP and can change, so check the pack or ask your pharmacist. This page does not list prices."])
d['malifa']['bn'].append(["Malifa 30 এর দাম কত?", "প্রতিটি প্যাকে সর্বোচ্চ খুচরা মূল্য (MRP) ছাপা থাকে। অনলাইন ফার্মেসির দাম ছাপা MRP থেকে আলাদা হতে পারে এবং বদলাতে পারে, তাই প্যাক দেখুন বা ফার্মাসিস্টকে জিজ্ঞেস করুন। এই পাতায় দাম দেওয়া হয় না।"])
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# sitemap lastmod
sm = R / 'sitemap.xml'; s = sm.read_text(encoding='utf-8')
for u in ['health-tips/how-to-take-iron-tablets-properly-bangla', 'blog/bioavailability-explained-bangla', 'blog/how-do-medicines-work-in-the-body-bangla', 'blog/pharmacovigilance-medicine-safety-monitoring-bangla', 'brands/malifa']:
    s, n = re.subn(r'(<loc>https://sayedulabrar\.site/%s/</loc>\s*<lastmod>)[^<]+' % re.escape(u), r'\g<1>' + TODAY, s); print('sitemap', u, n)
sm.write_text(s, encoding='utf-8')
