#!/usr/bin/env python3
"""Index the DGDA BE notice article: blog list card, sitemap, articles.json, links from the older BE article. Run from repo root."""
import re, json, pathlib
R = pathlib.Path('.')
S, SB = 'dgda-bioequivalence-notice-2026-explained', 'dgda-bioequivalence-notice-2026-explained-bangla'
IMG = '/assets/img/blog/dgda-be-notice/'; V = '?v=dn-20261130'
TEN = 'DGDA Bioequivalence Notice 2026: What It Says and What Comes Next'
TBN = 'DGDA-র নতুন বিজ্ঞপ্তি: বায়োইকুইভ্যালেন্স স্টাডি এখন বাধ্যতামূলক—কী বলা হয়েছে, সামনে কী?'
DEN = 'DGDA’s 29 Nov 2026 notice makes BE study reports mandatory for new molecules and generic products. What it requires, what it leaves open and what may come next.'
DBN = '২৯ নভেম্বর ২০২৬-এর DGDA বিজ্ঞপ্তিতে নতুন molecule ও জেনেরিক পণ্যে BE study report বাধ্যতামূলক। কী বলা হয়েছে, কী বাকি, সামনে কী হতে পারে।'
ALT = 'Bioequivalence studies are now mandatory: a DGDA notice sheet with a BE stamp above a balance holding a test (T) and a reference (R) product.'
# blog list card (first card)
p = R / 'blog/index.html'; s = p.read_text()
if S not in s:
    card = (f'<article class="pb-feature-card" data-topics="regulation research clinical science bioequivalence generic medicines bangla" data-search="{TEN} DGDA bioequivalence BE study notice mandatory generic new molecule CRO WHO TRS 1003 TRS 1052 {TBN}" data-bn-title="{TBN}" data-bn-img="{IMG}dn-social-bn.jpg{V}">'
            f'<a href="/blog/{S}/" class="pb-card-image"><img src="{IMG}dn-card-w750.webp{V}" alt="{ALT}" width="750" height="394" loading="lazy" decoding="async"><span class="pb-image-label">NEW · REGULATORY NEWS</span></a>'
            f'<div class="pb-card-copy"><p class="pb-card-meta">REGULATORY NEWS <span>·</span> 6 MIN READ</p><h3><a href="/blog/{S}/">{TEN}</a></h3><p>{DEN}</p><p class="pb-bangla" lang="bn">{DBN}</p>'
            f'<a class="pb-read-link" href="/blog/{S}/">Read in English ↗</a><a class="pb-bangla-link" href="/blog/{SB}/">বাংলায় পড়ুন ↗</a></div></article>')
    k = s.index('<article class="pb-feature-card"'); s = s[:k] + card + s[k:]; p.write_text(s)
# sitemap
p = R / 'sitemap.xml'; s = p.read_text()
if S not in s:
    def ent(slug, lang, t):
        sfx = '-bn' if lang == 'bn' else ''
        return (f'  <url><loc>https://sayedulabrar.site/blog/{slug}/</loc><lastmod>2026-11-30</lastmod>'
                f'<image:image><image:loc>https://sayedulabrar.site{IMG}dn-social-{lang}.jpg</image:loc><image:title>{t}</image:title></image:image>'
                f'<image:image><image:loc>https://sayedulabrar.site{IMG}dn-cover{sfx}.webp</image:loc><image:title>{t}</image:title></image:image>'
                f'<image:image><image:loc>https://sayedulabrar.site{IMG}dn-says{sfx}.webp</image:loc><image:title>{t}</image:title></image:image>'
                f'<image:image><image:loc>https://sayedulabrar.site{IMG}dn-next{sfx}.webp</image:loc><image:title>{t}</image:title></image:image></url>\n')
    k = s.index('  <url><loc>https://sayedulabrar.site/blog/bioequivalence-studies-how-generic-medicines-compared/')
    s = s[:k] + ent(S, 'en', 'DGDA bioequivalence notice 2026') + ent(SB, 'bn', 'DGDA বায়োইকুইভ্যালেন্স বিজ্ঞপ্তি ২০২৬') + s[k:]; p.write_text(s)
# articles.json (list, newest first) and _src dict
entry = {"slug": S, "date": "2026-11-30", "tag_en": "Regulatory News", "tag_bn": "নিয়ন্ত্রক সংবাদ", "title_en": TEN, "title_bn": TBN, "desc_en": DEN, "desc_bn": DBN,
         "url_en": f"/blog/{S}/", "url_bn": f"/blog/{SB}/", "img": IMG + "dn-card.webp", "img_bn": ""}
p = R / 'assets/articles.json'; s = p.read_text()
if S not in s:
    a = json.loads(s)
    ent_txt = json.dumps(entry, ensure_ascii=False, indent=2)
    ent_txt = '\n'.join('  ' + l for l in ent_txt.splitlines())
    k = s.index('{', s.index('['))
    s = s[:k] + ent_txt.lstrip() + ',\n  ' + s[k:]; json.loads(s); p.write_text(s)
p = R / '_src/data/articles.json'; s = p.read_text()
if S not in s:
    d = {k: entry[k] for k in ('tag_en', 'tag_bn', 'title_en', 'title_bn', 'desc_en', 'desc_bn')}; d['img'] = entry['img']
    txt = '"%s": %s,\n  ' % (S, json.dumps(d, ensure_ascii=False, indent=4).replace('\n', '\n  '))
    k = s.index('"', s.index('{')); s = s[:k] + txt + s[k:]; json.loads(s); p.write_text(s)
# links from the older BE article
for lang, slug in (('en', 'bioequivalence-studies-how-generic-medicines-compared'), ('bn', 'bioequivalence-studies-how-generic-medicines-compared-bangla')):
    p = R / f'blog/{slug}/index.html'; s = p.read_text()
    if S in s: continue
    if lang == 'en': note = f'<div class="be-note"><strong>Update, 30 November 2026:</strong> DGDA has issued a notice making BE studies mandatory for new molecules and generic products. Read <a href="/blog/{S}/">what the notice says and what may come next</a>.</div>'
    else: note = f'<div class="be-note"><strong>আপডেট, ৩০ নভেম্বর ২০২৬:</strong> DGDA একটি বিজ্ঞপ্তিতে নতুন molecule ও জেনেরিক পণ্যে BE study বাধ্যতামূলক করেছে। পড়ুন <a href="/blog/{SB}/">বিজ্ঞপ্তিতে কী আছে ও সামনে কী হতে পারে</a>।</div>'
    k = s.index('<section id="bangladesh-dgda">'); e = s.index('</h2>', k) + 5
    s = s[:e] + note + s[e:]; p.write_text(s)
print('ok')
