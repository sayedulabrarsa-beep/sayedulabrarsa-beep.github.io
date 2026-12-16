"""Monthly content refresh, 1 Dec 2026: Glucosamine + Generic vs Brand (EN + BN)."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
def edit(p, pairs):
    f = R / p; t = f.read_text(encoding='utf-8')
    for a, b, n in pairs:
        c = t.count(a)
        assert c == n, (p, a[:60], c)
        t = t.replace(a, b)
    f.write_text(t, encoding='utf-8')
G = 'blog/glucosamine-alzheimers-nature-metabolism-study'
PMC = ' Free full text: <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC13303091/" target="_blank" rel="noopener">PubMed Central PMC13303091</a>.'
REF1 = '<a href="https://doi.org/10.1038/s42255-026-01538-4" target="_blank" rel="noopener">doi:10.1038/s42255-026-01538-4</a>.</li>'
REF7 = '<li>Abul MS, et al. Osteoarthritis management through medical reversal: glucosamine, Alzheimer\'s disease risk, and long-term outcomes after arthroscopic partial meniscectomy (editorial). <i>Knee Surg Sports Traumatol Arthrosc</i>. 2026. <a href="https://doi.org/10.1002/ksa.70578" target="_blank" rel="noopener">doi:10.1002/ksa.70578</a>.</li></ol>'
AI = '<a href="https://doi.org/10.1093/gerona/glad123" target="_blank" rel="noopener">doi:10.1093/gerona/glad123</a>.</li></ol>'
common = [
  ('content="2026-11-01"', 'content="2026-12-01"', None),
  ('"dateModified":"2026-11-01"', '"dateModified":"2026-12-01"', None),
  (REF1, REF1[:-5] + PMC + '</li>', 1),
  (AI, AI[:-5] + REF7, 1),
]
def fix(pairs):
    out = []
    for a, b, n in pairs: out.append((a, b, n if n is not None else -1))
    return out
def edit2(p, pairs):
    f = R / p; t = f.read_text(encoding='utf-8')
    for a, b, n in pairs:
        c = t.count(a)
        assert (c >= 1 if n == -1 else c == n), (p, a[:60], c)
        t = t.replace(a, b)
    f.write_text(t, encoding='utf-8')
EN_UPD = ('Their disagreement is a reason to avoid a definitive conclusion.</p>',
  'Their disagreement is a reason to avoid a definitive conclusion.</p><p><b>Update, 1 December 2026:</b> we searched PubMed again for newer research. We found no new human study that changes this picture. An August 2026 orthopaedic editorial cited the Nature Metabolism findings as a reason to look again at glucosamine use for osteoarthritis, while noting that their causal significance is still uncertain. The advice on this page is unchanged.</p>', 1)
edit2(G + '/index.html', fix(common) + [
  ('Published <time datetime="2026-11-01">1 November 2026</time></p>', 'Published <time datetime="2026-11-01">1 November 2026</time> · Updated <time datetime="2026-12-01">1 December 2026</time></p>', 1),
  ('Published &amp; reviewed: 1 November 2026 ·', 'Published &amp; reviewed: 1 November 2026 · Updated 1 December 2026 ·', -1) if False else ('Published & reviewed: 1 November 2026 ·', 'Published & reviewed: 1 November 2026 · Updated 1 December 2026 ·', 1),
  EN_UPD])
BN = (R / (G + '-bangla/index.html')).read_text(encoding='utf-8')
m = re.search(r'(<h2>বাস্তবতা যাচাই ৩:.*?)</section>', BN, re.S)
last_p = m.group(1).rsplit('</p>', 1)[0] + '</p>'
edit2(G + '-bangla/index.html', fix(common) + [
  ('প্রকাশিত ও পর্যালোচিত: ১ নভেম্বর ২০২৬ ·', 'প্রকাশিত ও পর্যালোচিত: ১ নভেম্বর ২০২৬ · হালনাগাদ: ১ ডিসেম্বর ২০২৬ ·', 1),
  (last_p, last_p + '<p><b>হালনাগাদ, ১ ডিসেম্বর ২০২৬:</b> আমরা নতুন গবেষণার জন্য আবার PubMed খুঁজে দেখেছি। এই চিত্র বদলে দেয় এমন নতুন কোনো মানব-গবেষণা পাওয়া যায়নি। ২০২৬ সালের আগস্টে প্রকাশিত একটি অর্থোপেডিক সম্পাদকীয় Nature Metabolism-এর ফলাফলকে অস্টিওআর্থ্রাইটিসে গ্লুকোসামিন ব্যবহার নতুন করে ভেবে দেখার কারণ হিসেবে উল্লেখ করেছে, তবে বলেছে যে এটি কারণ কি না তা এখনও অনিশ্চিত। এই পাতার পরামর্শ আগের মতোই আছে।</p>', 1)])
# Generic vs Brand
bad = 'https://www.who.int/teams/health-product-policy-and-standards/inn'
good = 'https://www.who.int/teams/health-product-and-policy-standards/inn'
for p in ['blog/generic-name-vs-brand-name/index.html', 'blog/generic-name-vs-brand-name-bangla/index.html']:
    edit2(p, [(bad + '"', good + '"', -1),
      ('content="2026-10-31"', 'content="2026-12-01"', -1),
      ('"dateModified":"2026-10-31"', '"dateModified":"2026-12-01"', -1),
      ('Updated <time datetime="2026-10-31">31 October 2026</time>', 'Updated <time datetime="2026-12-01">1 December 2026</time>', -1) if 'bangla' not in p else
      ('হালনাগাদ: <time datetime="2026-10-31">৩১ অক্টোবর ২০২৬</time>', 'হালনাগাদ: <time datetime="2026-12-01">১ ডিসেম্বর ২০২৬</time>', 1)])
# sitemap lastmod
sm = R / 'sitemap.xml'; t = sm.read_text(encoding='utf-8')
for s in ['generic-name-vs-brand-name', 'glucosamine-alzheimers-nature-metabolism-study']:
    for suf in ['', '-bangla']:
        t = re.sub(r'(<loc>https://sayedulabrar\.site/blog/%s%s/</loc>\s*<lastmod>)[^<]+' % (s, suf), r'\g<1>2026-12-01', t)
sm.write_text(t, encoding='utf-8')
print('ok')
