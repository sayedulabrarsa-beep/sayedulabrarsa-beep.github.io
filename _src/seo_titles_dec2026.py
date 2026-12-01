"""1 Dec 2026 monthly audit: shorten <title> tags over ~85 chars and meta descriptions over 165.
Only the <title> element changes for titles (H1 and og:title keep the full headline)."""
import pathlib, html
R = pathlib.Path(__file__).resolve().parents[1]
S = ' | Sayedul Abrar'
TITLES = {
 'pharmaceutical-cold-chain-medicines-storage-transport': 'Pharmaceutical Cold Chain: Storage &amp; Transport Guide',
 'pharmaceutical-cold-chain-medicines-storage-transport-bangla': 'ফার্মাসিউটিক্যাল কোল্ড চেইন: ওষুধ সংরক্ষণ ও পরিবহন',
 'clinical-trial-phases-explained': 'Clinical Trial Phases Explained: Phase 0 to Phase 4',
 'clinical-trial-phases-explained-bangla': 'ক্লিনিক্যাল ট্রায়ালের ধাপ: Phase 1 থেকে Phase 4 সহজ ভাষায়',
 'quality-assurance-vs-quality-control': 'Quality Assurance vs Quality Control (QA vs QC) in Pharma',
 'out-of-specification-oos-results-pharma-investigation': 'OOS Results in Pharma: How Failed Tests Are Investigated',
 'out-of-specification-oos-results-pharma-investigation-bangla': 'OOS ফলাফল: ওষুধের পরীক্ষায় ব্যর্থ হলে কীভাবে তদন্ত হয়',
 'heartburn-vs-acid-reflux-vs-gerd': 'Heartburn vs Acid Reflux vs GERD: What&#39;s the Difference?',
 'heartburn-vs-acid-reflux-vs-gerd-bangla': 'বুক জ্বালাপোড়া, অ্যাসিড রিফ্লাক্স ও GERD: পার্থক্য ও লক্ষণ',
 'different-types-of-medicine-dosage-forms': 'Medicine Dosage Forms: Tablets, Capsules, Liquids &amp; More',
 'good-manufacturing-practices-gmp-pharmaceutical-quality': 'Good Manufacturing Practices (GMP) in Pharma Explained',
 'good-manufacturing-practices-gmp-pharmaceutical-quality-bangla': 'GMP কী? ওষুধের গুণগত মান নিশ্চিত করার ভিত্তি',
 'biosimilars-explained': 'Biosimilars Explained: How They Compare to Biologics',
 'square-pharmaceuticals-company-profile-bangladesh': 'Square Pharmaceuticals PLC: Profile, Top Products &amp; Rank',
}
DESC = {
 'systematic-review-vs-meta-analysis': 'A systematic review finds and appraises evidence with a planned method; a meta-analysis pools compatible results. Learn when pooling helps and how to read it.',
 'systematic-review-vs-meta-analysis-bangla': 'সিস্টেম্যাটিক রিভিউ পরিকল্পিত পদ্ধতিতে গবেষণা খুঁজে মূল্যায়ন করে; মেটা-অ্যানালাইসিস উপযুক্ত ফল একত্র করে। কখন একত্র করা যায় ও কীভাবে বুঝবেন জানুন।',
 'early-signs-of-diabetes': 'Early signs of diabetes in simple words: thirst, frequent urination, tiredness, slow healing, who should get tested, which tests, and habits that lower risk.',
}
import re
for slug, t in TITLES.items():
    f = R / 'blog' / slug / 'index.html'; s = f.read_text(encoding='utf-8')
    s2, n = re.subn(r'<title>[^<]*</title>', '<title>' + t + S + '</title>', s, count=1)
    assert n == 1, slug; f.write_text(s2, encoding='utf-8')
    print(len(html.unescape(t + S)), slug)
for slug, d in DESC.items():
    assert len(d) <= 160, (slug, len(d))
    f = R / 'blog' / slug / 'index.html'; s = f.read_text(encoding='utf-8')
    old = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    n = s.count(old); s = s.replace(old, d); f.write_text(s, encoding='utf-8')
    print('desc', len(d), n, slug)
