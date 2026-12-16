#!/usr/bin/env python3
"""Add FAQPage JSON-LD to pages that already show a visible FAQ (<details><summary>Q</summary><p>A</p></details>)
but have no FAQPage markup. Text is copied from the visible FAQ, so markup always matches the page. Idempotent."""
import re,json,html
PAGES=['blog/glucosamine-alzheimers-nature-metabolism-study','blog/glucosamine-alzheimers-nature-metabolism-study-bangla',
'blog/square-pharmaceuticals-company-profile-bangladesh','health-tips/drug-vs-medicine-bangla',
'health-tips/heartburn-vs-acid-reflux-vs-gerd','health-tips/heartburn-vs-acid-reflux-vs-gerd-bangla','health-tips/iron-deficiency-vs-anemia-bangla']
def txt(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
for p in PAGES:
    f=p+'/index.html'; h=open(f,encoding='utf8').read()
    if '"FAQPage"' in h: print('skip',p); continue
    m=re.search(r'<h2[^>]*>\s*(?:Frequently asked questions|সাধারণ প্রশ্ন(?: ও উত্তর|ের উত্তর)?(?: \(FAQ\))?)\s*</h2>',h)
    assert m,p
    rest=h[m.end():]
    end=re.search(r'<h2[^>]*>',rest); sec=rest[:end.start()] if end else rest
    pairs=[(txt(a),txt(b)) for a,b in re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>',sec,re.S)]
    pairs=[(q,a) for q,a in pairs if q and a]
    assert len(pairs)>=3,(p,len(pairs))
    lang='bn' if 'bangla' in p else 'en'
    ld={"@context":"https://schema.org","@type":"FAQPage","inLanguage":lang,
        "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in pairs]}
    tag='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False,separators=(',',':'))+'</script>'
    i=h.rfind('</script>',0,h.find('</head>')); 
    assert i>0,p
    h=h[:i+9]+tag+h[i+9:]
    open(f,'w',encoding='utf8').write(h); print('added',p,len(pairs),'Q&A')
