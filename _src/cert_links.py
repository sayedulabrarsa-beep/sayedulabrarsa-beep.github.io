#!/usr/bin/env python3
"""Add 'View certificate' links where certificate names are already listed. Safe to re-run."""
import glob, html, os, re, subprocess, sys, tempfile
from PIL import Image

OUT = 'assets/img/certificates'
# upload id (first run only), file slug, certificate title, extra titles used on the site
C = [
 ('46f35f8e','generative-ai-for-marketing','Generative AI for Marketing',['Generative AI for Marketing Professional Certificate']),
 ('4fa992d6','bylcx-course-evaluation','Course Evaluation',['Course Evaluation, online course']),
 ('1d13695c','zendesk-customer-service','Zendesk Customer Service Professional Certificate',['Customer Service']),
 ('d0a9a6a4','career-essentials-project-management','Career Essentials in Project Management',['Career Essentials in Project Management by Microsoft and LinkedIn']),
 ('b9a394aa','master-microsoft-excel','Master Microsoft Excel',[]),
 ('f4dc54ee','project-management-schedules','Project Management Foundations: Schedules',[]),
 ('52badc12','high-performance-teams-pmi','Building High-Performance Teams',[]),
 ('d567727f','becoming-a-product-manager','Becoming a Product Manager: A Complete Guide',[]),
 ('5e55c73b','presentation-tips','Presentation Tips',[]),
 ('e995eb61','strategic-content-marketing','Strategic Content Marketing: Attract, Engage, and Retain',[]),
 ('308ab525','project-management-communication','Project Management Foundations: Communication',[]),
 ('0b96b9d3','project-management-foundations','Project Management Foundations',[]),
 ('2376ba0c','public-speaking-toastmasters','Public Speaking Skills',['Public Speaking Skills Professional Certificate','Public Speaking Skills Professional Certificate by Toastmasters International']),
 ('1423cd04','canva-essential-training','Canva Essential Training',[]),
 ('9cb694a1','master-microsoft-powerpoint','Master Microsoft PowerPoint',[]),
 ('80f147a5','sales-management-foundations','Sales Management Foundations',[]),
 ('5da84c1f','excel-essential-training','Excel Essential Training (Microsoft 365) (2025)',['Excel Essential Training, Microsoft 365']),
 ('607094d5','project-management-ethics','Project Management Foundations: Ethics',[]),
 ('35e188a4','high-performance-teams-nasba','Building High-Performance Teams (NASBA)',[]),
 ('c8cd9aeb','product-management-launching-your-product','Product Management: Launching Your Product',[]),
 ('86fa071c','biology-of-cancer','Introduction to the Biology of Cancer',[]),
 ('e46558f2','successful-presentation','Successful Presentation',[]),
 ('ddf6c41a','challenges-of-global-health','The Challenges of Global Health',[]),
 ('259f6b8b','learning-how-to-learn','Learning How to Learn',[]),
 ('23b482e4','drug-development-product-management-specialization','Drug Development Product Management Specialization',[]),
 ('5e357c54','covid-19-contact-tracing','COVID-19 Contact Tracing',[]),
 ('3db785b3','stanford-food-and-health','Stanford Introduction to Food and Health',[]),
 ('c339ab2a','the-marketing-plan','The Marketing Plan',[]),
 ('9ed10da1','introductory-human-physiology','Introductory Human Physiology',[]),
 ('1a5ea90d','drug-commercialization','Drug Commercialization',[]),
 ('36c21dca','marketing-strategy-specialization','Marketing Strategy Specialization',[]),
 ('a8a1069e','introduction-to-marketing','Introduction to Marketing',[]),
 ('5e8058a7','effective-problem-solving','Effective Problem-Solving and Decision-Making',[]),
 ('2700faaa','epidemiology','Epidemiology: The Basic Science of Public Health',[]),
 ('72ca0b9c','science-of-well-being','The Science of Well-Being',[]),
]
# courses that have only a specialization certificate
SPEC = {'drug discovery':'drug-development-product-management-specialization',
        'drug development':'drug-development-product-management-specialization',
        'market research and consumer behavior':'marketing-strategy-specialization',
        'positioning: what you need for a successful marketing strategy':'marketing-strategy-specialization',
        'marketing mix fundamentals':'marketing-strategy-specialization',
        'marketing strategy capstone project':'marketing-strategy-specialization'}
name = lambda s, suf='': f'{OUT}/{s}-certificate-sayedul-abrar{suf}.webp'

def images(src):
    for uid, slug, *_ in C:
        if os.path.exists(name(slug)): continue
        pdf = glob.glob(f'{src}/{uid}-*.pdf')[0]
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(['pdftoppm','-r','200','-png','-singlefile',pdf,f'{d}/p'], check=True)
            im = Image.open(f'{d}/p.png').convert('RGB')
            for suf, w in (('',1600),('-w900',900),('-w360',360)):
                x = im.copy(); x.thumbnail((w, w*2), Image.LANCZOS); x.save(name(slug,suf),'WEBP',quality=86,method=6)

T = {t.lower(): slug for _, slug, title, extra in C for t in [title, *extra]}

def find(raw):
    s = html.unescape(re.sub(r'<[^>]+>','',raw)).strip()
    if 'CPE' in s and 'High-Performance' in s: return 'high-performance-teams-nasba', False
    for k in (s, re.sub(r'\s*\([^()]*\)$','',s)):
        k = re.sub(r', (learning path|Professional Certificate)$','',k).lower()
        if k in T: return T[k], False
        if k in SPEC: return SPEC[k], True
    return None, False

def link(slug, spec=False):
    label = 'View specialization certificate' if spec else 'View certificate'
    title = next(t for _, s, t, _ in C if s == slug)
    return (f'<a class="cert-link" href="/{name(slug)}" data-cert="{html.escape(title)} certificate">'
            f'<img src="/{name(slug,"-w360")}" alt="" width="72" height="52" loading="lazy"><span>{label}</span></a>')

def assets(s):
    if 'cert-view.css' in s: return s
    s = s.replace('</head>','<link rel="stylesheet" href="/assets/cert-view.css?v=c1">\n</head>',1)
    return s.replace('</body>','<script src="/assets/cert-view.js?v=c1" defer></script>\n</body>',1)

def add(m, slug, spec, at):
    return m[:at] + link(slug, spec) + m[at:]

def education(s):
    def li(m):
        if 'cert-link' in m[0]: return m[0]
        slug, spec = find(m[1])
        return f'<li>{m[1]}<em>{m[2]}</em>{link(slug,spec)}</li>' if slug else m[0]
    return re.sub(r'<li>((?:(?!<li|<em).)*?)<em>((?:(?!</em>).)*?)</em></li>', li, s, flags=re.S)

def rows(s):
    def f(m):
        if 'cert-link' in m[0]: return m[0]
        slug, spec = find(re.search(r'<h3>(.*?)</h3>', m[0])[1])
        return add(m[0], slug, spec, m[0].rindex('</div></article>')) if slug else m[0]
    return re.sub(r'<article class="course-row".*?</article>', f, s, flags=re.S)

def cells(s):
    def f(m):
        if 'cert-link' in m[0]: return m[0]
        slug, spec = find(re.search(r'<h4>(.*?)</h4>', m[0])[1])
        return add(m[0], slug, spec, m[0].rindex('</div></li>')) if slug else m[0]
    return re.sub(r'<div class="hg-card"(?:(?!<div class="hg-card").)*?</div></li>', f, s, flags=re.S)

def publications(s):
    def f(m):
        if 'cert-link' in m[0]: return m[0]
        slug, spec = find(m[1])
        return m[0][:-6] + link(slug, spec) + '</div>' if slug else m[0]
    return re.sub(r'<div class="card">(?:(?!<div).)*?<h3>(.*?)</h3>\s*<p>(?:(?!<div).)*?</p></div>', f, s, flags=re.S)

if __name__ == '__main__':
    if len(sys.argv) > 1: images(sys.argv[1])
    pages = ['education/index.html','learning/index.html','publications/index.html', *glob.glob('learning/*/index.html')]
    for p in pages:
        old = open(p, encoding='utf-8').read(); new = publications(cells(rows(education(old) if p.startswith('education') else old)))
        if new != old:
            open(p,'w',encoding='utf-8').write(assets(new))
        print(p, new.count('class="cert-link"'))
