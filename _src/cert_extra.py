#!/usr/bin/env python3
"""Appreciation certificates, training certificate and trophies. Safe to re-run."""
import re, sys
from PIL import Image, ImageFilter

D = 'assets/img/certificates'
ITEMS = {  # key: upload id, slug, title
 'cucas': ('e57f06ca','cucas-study-in-china-student-ambassador','Study in China Online Education Exhibition 2022'),
 'debate': ('4a58f315','debate-bangladesh-competition','Debate Bangladesh Debate Competition'),
 'job': ('b79223c7','futurenation-diu-job-utsob-2022-team-leader','Futurenation-DIU Job Utsob 2022'),
 'pub': ('ab48b38e','diu-scholarly-publication-2022','DIU Scholarly Publication Recognition 2022'),
 'brid': ('ee3d7b1f','briddhi-presentation-skill-opsonin-2025','Mastering Presentation Skill for Effective Brand Communication'),
 'nav': ('66443516','navana-strategic-marketing-brand-management-2024','Strategic Marketing and Brand Management Workshop'),
 'bshrm': ('3da06213','bshrm-unleash-your-true-potential-2022','Unleash Your True Potential'),
 'dricm': ('d0160e40','dricm-chemical-metrology-olympiad-2019','Chemical Metrology Olympiad 2019'),
 'tin': ('fbe8844f','pmd-iconic-award-2025-best-innovative-trophy','PMD Iconic Award 2025 Best Innovative trophy'),
 'tpr': ('7f8dc91e','pmd-iconic-award-2025-best-productive-trophy','PMD Iconic Award 2025 Best Productive trophy'),
}
name = lambda k, suf='': f'{D}/{ITEMS[k][1]}-sayedul-abrar{suf}.webp'

def images(src):
    for k, (uid, *_) in ITEMS.items():
        im = Image.open(f'{src}/{uid}-image.png').convert('RGB')
        if k == 'debate':  # hide a family member's name on the public copy
            box = (470, 410, 810, 458)
            im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(11)), box)
        for suf, edge in (('', 1600), ('-w600', 900)):
            x = im.copy(); x.thumbnail((edge, edge), Image.LANCZOS); x.save(name(k, suf), 'WEBP', quality=95, method=6)

def link(k, label='View certificate'):
    return (f'<a class="cert-link" href="/{name(k)}" data-cert="{ITEMS[k][2]}">'
            f'<img src="/{name(k,"-w600")}" alt="" width="72" height="52" loading="lazy"><span>{label}</span></a>')

def card(k, date, title, org, text, skills):
    chips = ''.join(f'<li>{s}</li>' for s in skills)
    return (f'<article class="cx-card"><a class="cert-link cx-frame" href="/{name(k)}" data-cert="{ITEMS[k][2]} certificate">'
            f'<img src="/{name(k,"-w600")}" alt="{title} certificate awarded to Sayedul Abrar" loading="lazy"></a>'
            f'<p class="cx-date">{date}</p><h3>{title}</h3><p class="cx-org">{org}</p><p>{text}</p><ul class="cx-skills" aria-label="Skills">{chips}</ul></article>')

SECTION = ('<section class="cx-wall" id="certificates-of-appreciation"><div class="wrap">'
 '<p class="cx-kicker">Leadership · Speaking · Research</p><h2>Certificates behind the journey</h2><div class="cx-grid">'
 + card('brid','20–21 December 2025','Mastering Presentation Skill for Effective Brand Communication','Opsonin Pharma Limited · conducted by Briddhi','Two-day training held in Barishal.',['Presentation skills','Brand communication'])
 + card('job','1–3 December 2022','Job Utsob 2022: Team Leader of Volunteers','Futurenation · Daffodil International University','Appreciation for leading volunteers at the job festival.',['Volunteer leadership','Event coordination'])
 + card('pub','2022','Scholarly Publication Recognition','Faculty of Graduate Studies · Daffodil International University','For publication in reputed indexed journals.',['Research','Scientific writing'])
 + card('cucas','21 June 2022','Student Ambassador: Study in China Exhibition','CUCAS · Admission.ac','Appreciation for service at the online education exhibition.',['Student ambassadorship','Education exhibitions'])
 + card('debate','Student years','Debate Competition','Debate Bangladesh','Certificate of participation, as a student of Tamirul Millat Kamil Madrasah.',['Debate','Public speaking'])
 + '</div></div></section>')

def once(s, anchor, new, mark, after=True):
    if mark in s: return s
    assert anchor in s, 'missing anchor: ' + anchor[:60]
    i = s.index(anchor) + (len(anchor) if after else 0)
    return s[:i] + new + s[i:]

def assets(s):
    if 'cert-view.css' not in s:
        s = s.replace('</head>','<link rel="stylesheet" href="/assets/cert-view.css?v=c3">\n</head>',1)
        s = s.replace('</body>','<script src="/assets/cert-view.js?v=c1" defer></script>\n</body>',1)
    return s.replace('cert-view.css?v=c1','cert-view.css?v=c3').replace('cert-view.css?v=c2','cert-view.css?v=c3')

def edit(p, fn):
    s = open(p, encoding='utf-8').read(); n = assets(fn(s))
    open(p,'w',encoding='utf-8').write(n); print(p, n.count('class="cert-link'))

def achievements(s):
    for word, k in (('Productive','tpr'), ('Innovative','tin')):
        if name(k) in s: continue
        trophy = (f'<a class="cert-link cx-trophy" href="/{name(k)}" data-cert="{ITEMS[k][2]}">'
                  f'<img src="/{name(k,"-w600")}" alt="PMD Iconic Award 2025 Best {word} 1st trophy of Sayedul Abrar" loading="lazy"></a>')
        arts = re.findall(r'<article class="award-feature">.*?</article>', s, flags=re.S)
        a = next(x for x in arts if f'<h3>Best {word}' in x)
        s = s.replace(a, re.sub(r'<div class="award-medallion[^"]*" aria-hidden="true">.*?</div>', lambda m: trophy, a, count=1, flags=re.S))
    s = once(s, 'Awarded for publication in reputed indexed journals.</p>', link('pub'), name('pub','-w600')+'" alt="" width')
    return once(s, '<section class="awards-closing">', SECTION, 'class="cx-wall"', after=False)

def community(s):
    s = once(s, 'Led three expos and organised many other education programmes.</p>', link('cucas'), name('cucas'))
    new = ('<article class="entry"><time>1–3 Dec 2022</time><div><h2>Futurenation-DIU Job Utsob 2022</h2><p class="org">Team Leader of Volunteers</p>'
           '<p>Led a volunteer team at the job festival held at Daffodil International University.</p>' + link('job') + '</div></article>\n'
           '<article class="entry"><time>Student</time><div><h2>Debate Bangladesh</h2><p class="org">Debate Competition participant · Tamirul Millat Kamil Madrasah</p>' + link('debate') + '</div></article>\n')
    return once(s, '<article class="entry"><time>2022 – 2023</time><div><div class="org-heading"><img width="900" height="848"', new, name('job'), after=False)

def publications(s):
    s = after_each(s, r'(Workshop conducted by TOSS, organised by Navana Pharma\.</p>)(</div>)', 'nav')
    s = after_each(s, r'(Training session organised by Bangladesh Society for Human Resources Management \(BSHRM\)\.</p>)(</div>)', 'bshrm')
    if name('dricm') not in s:
        i = s.index('<h3>Unleash Your True Potential</h3>'); i = s.rindex('<div class="card">', 0, i)
        s = s[:i] + '<div class="card"><h3>Chemical Metrology Olympiad 2019</h3><p>Participation, DRiCM, BCSIR, 17 May 2019.</p>' + link('dricm') + '</div>\n' + s[i:]
    s = once(s, 'Conducted by Briddhi, organised by Opsonin Pharma.', ' 20–21 December 2025, Barishal.</p>' + link('brid') + '<p hidden>', name('brid'))
    s = s.replace('<p hidden></p>', '')
    box = '<div class="cx-note"><p><strong>Scholarly Publication Recognition, 2022</strong> · Daffodil International University</p>' + link('pub') + '</div>\n'
    return once(s, '<section class="band" id="workshops">', box, name('pub'), after=False)

def after_each(s, pattern, k):
    return re.sub(pattern, lambda m: m[0] if name(k) in s else m[1] + link(k) + m[2], s, count=1, flags=re.S)

def education(s):
    s = after_each(s, r'(<b>Navana Pharmaceuticals PLC &amp; TOSS</b><ul>.*?</ul>)(</li>)', 'nav')
    s = after_each(s, r'(<b>BSHRM</b><span>Training: Unleash Your True Potential</span></a>)(</li>)', 'bshrm')
    return once(s, '<span>Mastering Presentation Skill for Effective Brand Communication</span></a>', link('brid'), name('brid'))

OLY = ('<li class="hg-cell"><div class="hg-card hg-card--uni" style="--len:30px;--d:2.40s;--r:0.6deg;--k:0.8"><i class="hg-peg" aria-hidden="true"></i>'
       '<h4>DRiCM, BCSIR</h4><ul class="hg-courses"><li><span>Chemical Metrology Olympiad 2019 (certificate of participation)</span><em>17 May 2019</em></li></ul>')

def learning(s):
    s = after_each(s, r'(Strategic Marketing and Brand Management Workshop \(certificate of participation\)</span><em>[^<]*</em></li></ul>)(</div></li>)', 'nav')
    s = after_each(s, r'(<span>Unleash Your True Potential, training session</span><em>)(</em>)', 'bshrm') if False else s
    s = s.replace('<span>Unleash Your True Potential, training session</span><em></em>', '<span>Unleash Your True Potential, training session</span><em>26 Aug 2022</em>')
    s = after_each(s, r'(Unleash Your True Potential, training session</span><em>[^<]*</em></li></ul>)(</div></li>)', 'bshrm')
    if name('dricm') not in s:
        i = s.index('<h4>Bangladesh Society for Human Resources Management'); i = s.rindex('<li class="hg-cell">', 0, i)
        s = s[:i] + OLY + link('dricm') + '</div></li>' + s[i:]
    return once(s, '(conducted by Briddhi, organised by Opsonin Pharma)</span>', link('brid'), name('brid'))

SKILLS = ['Presentation skills','Brand communication','Volunteer leadership','Event coordination','Student ambassadorship','Debate','Scientific writing']

def about(s):
    s = once(s, 'I helped with education expos and student events.</p>', link('cucas'), name('cucas'))
    if 'cx-more-skills' in s: return s
    i = s.index('04 / WHAT I BRING'); j = s.index('</section>', i); k = s.rindex('</div>', i, j)
    box = ('<div class="cx-more-skills"><p>Skills shown by my certificates · <a href="/achievements/#certificates-of-appreciation">see them</a></p><ul class="cx-skills">'
           + ''.join(f'<li>{x}</li>' for x in SKILLS) + '</ul></div>')
    s = s[:k] + box + s[k:]
    return re.sub(r'("knowsAbout":\[[^\]]*)\]', lambda m: m.group(1) + ''.join(f',"{x}"' for x in SKILLS) + ']', s, count=1)

P = '/assets/img/training/strategic-ai-pharma-marketing-'
def shot(slug, alt, cap, cls=''):
    return (f'<figure class="cx-shot{cls}"><a class="cert-link cx-photo" href="{P}{slug}-sayedul-abrar.webp" data-cert="{cap}">'
            f'<img src="{P}{slug}-sayedul-abrar-w800.webp" srcset="{P}{slug}-sayedul-abrar-w800.webp 1200w, {P}{slug}-sayedul-abrar.webp 2576w" sizes="(max-width:760px) 92vw, 560px" alt="{alt}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>')

PHOTOS = ('<section class="cx-wall cx-moments" id="strategic-ai-training"><div class="wrap"><p class="cx-kicker">Recent course · 8–9 December 2026 · Dhaka</p>'
  '<h2>Strategic AI for Pharma Marketing Professionals: the training in pictures</h2><p>Organised by Opsonin Pharma Limited and facilitated by myAi.</p><div class="cx-shots">'
  + shot('certificate-handover', 'Sayedul Abrar receiving his certificate of participation at the Strategic AI for Pharma Marketing Professionals training', 'Certificate handover', ' cx-wide')
  + shot('strategy-simulation-speaking', 'Sayedul Abrar speaking with a microphone during a strategy simulation at the training', 'Presenting in the strategy simulation')
  + shot('team-group-photo', 'Group photo of participants and facilitators of the Strategic AI for Pharma Marketing Professionals training', 'The whole group')
  + '</div></div></section>\n')

def photos(s):
    return once(s, '<section class="hg hg--x" id="learningParts"', PHOTOS, 'id="strategic-ai-training"', after=False)

if __name__ == '__main__':
    if len(sys.argv) > 1: images(sys.argv[1])
    for p, fn in (('achievements',achievements),('community',community),('publications',publications),
                  ('education',education),('learning',lambda s: photos(learning(s))),('about',about)):
        edit(p + '/index.html', fn)
