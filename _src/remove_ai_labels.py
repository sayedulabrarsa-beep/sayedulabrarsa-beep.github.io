#!/usr/bin/env python3
"""Remove 'AI-generated ...' disclosure wording from captions, alt text, JSON-LD, sitemap/feeds and generator sources.
Owner request 2026-12-02. Keeps creator credit (Sayedul Abrar · sayedulabrar.site). Idempotent; text-only (does not touch image pixels)."""
import re,glob,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
EXT=('.html','.py','.xml','.txt','.json')
def cap(m): return m.group(1).upper()
RULES=[
 (re.compile(r'\s*\(AI-generated photo-style image\)'),''),
 (re.compile(r'\s*AI-generated photo-style illustration\.?'),''),
 (re.compile(r'AI-generated photo-style image:\s*([a-z])'),cap),
 (re.compile(r'AI-generated photo-style image:\s*'),''),
 (re.compile(r'\s*·\s*AI-generated illustration(?:, text added by the author)?'),''),
 (re.compile(r'AI-generated photo; no real product shown\.'),'No real product shown.'),
 (re.compile(r'AI-তৈরি ফটো-ধাঁচের ছবি:\s*'),''),
 (re.compile(r'\s*\(AI-তৈরি ফটো-ধাঁচের ছবি\)'),''),
 (re.compile(r'\s*AI-তৈরি ছবি-ধাঁচের চিত্র।?'),''),
 (re.compile(r'\s*·\s*AI-তৈরি প্রতীকী ছবি'),''),
 (re.compile(r'AI-generated photo, not a real product\.'),'Not a real product.'),
]
changed=0; per=0
for f in glob.glob('**/*',recursive=True):
    if not os.path.isfile(f) or f.startswith(('.git/','node_modules/')) or not f.endswith(EXT): continue
    if f=='_src/remove_ai_labels.py': continue
    try: t=open(f,encoding='utf8').read()
    except Exception: continue
    n=t
    for rx,rep in RULES: n=rx.sub(rep,n)
    if n!=t:
        open(f,'w',encoding='utf8').write(n); changed+=1
print('files changed:',changed)
