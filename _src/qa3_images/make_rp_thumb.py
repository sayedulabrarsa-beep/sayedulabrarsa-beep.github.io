#!/usr/bin/env python3
"""Recompose research-paper thumbnails: photo on the right, big title filling the left. Sources kept in /tmp/rpb. Run from repo root."""
import base64, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
R=pathlib.Path('.').resolve(); D=R/'assets/img/blog/read-medical-research'; B=pathlib.Path('/tmp/rpb'); FD=R/'_src/stability_images/fonts/'
def U(n): return 'data:font/woff2;base64,'+base64.b64encode((FD/n).read_bytes()).decode()
CSS=f"""@font-face{{font-family:S;font-weight:800;src:url('{U('sora-latin-800-normal.woff2')}')}}
@font-face{{font-family:S;font-weight:600;src:url('{U('sora-latin-600-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;src:url('{U('noto-serif-bengali-bengali-800-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:600;src:url('{U('noto-serif-bengali-bengali-600-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;unicode-range:U+0000-00FF;src:url('{U('noto-serif-bengali-latin-700-normal.woff2')}')}}
*{{margin:0;box-sizing:border-box}}body{{overflow:hidden;position:relative;font-family:S,B;color:#1d4a4f}}body.bn{{font-family:B,S}}
.k{{position:absolute;font-weight:800;letter-spacing:.1em;color:#C0452F}}.bn .k{{letter-spacing:.02em}}
.bar{{position:absolute;background:#E98250;border-radius:9px}}
h1{{position:absolute;font-weight:800;line-height:1.12}}.bn h1{{line-height:1.3}}
h1 i{{font-style:normal;color:#C0452F;background:linear-gradient(transparent 62%,#f6d9a8 62%)}}
.sub{{position:absolute;font-weight:600;color:#33565a}}"""
T={'en':('PHARMA BLOG · MEDICAL RESEARCH','How to read a <i>medical research paper</i>','A practical beginner’s guide'),
   'bn':('PHARMA BLOG · চিকিৎসা গবেষণা','মেডিকেল রিসার্চ পেপার <i>কীভাবে পড়বেন?</i>','নতুনদের জন্য ব্যবহারিক গাইড')}
def make(lang,src,W,H,out,crop_x):
    u=W/1200; im=Image.open(B/src).convert('RGB')
    bg=im.getpixel((int(8*u),int(H-8*u)))
    ph=im.crop((int(crop_x*u),0,W,H)); canvas=Image.new('RGB',(W,H),bg); canvas.paste(ph,(int(crop_x*u),0))
    # soft edge
    from PIL import ImageDraw
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    fw=int(70*u)
    for i in range(fw): d.line([(int(crop_x*u)+i,0),(int(crop_x*u)+i,H)],fill=int(255*i/fw))
    d.rectangle([int(crop_x*u)+fw,0,W,H],fill=255)
    solid=Image.new('RGB',(W,H),bg); base=Image.open(B/src).convert('RGB')
    canvas=Image.composite(base,solid,m); canvas.paste(Image.new('RGB',(int(crop_x*u),H),bg),(0,0)) if False else None
    # left area: flat bg; photo region starts at crop_x
    left=Image.new('RGB',(W,H),bg); left.paste(base.crop((int(crop_x*u),0,W,H)),(int(crop_x*u),0)); canvas=Image.composite(left,solid,m)
    canvas.save('/tmp/rp_bg.png')
    k,h,s=T[lang]; bn=lang=='bn'
    html=f"<!doctype html><meta charset=utf-8><style>{CSS}body{{width:{W}px;height:{H}px;background:url('data:image/png;base64,{base64.b64encode(open('/tmp/rp_bg.png','rb').read()).decode()}')}}</style><body class={lang}>"\
     f"<span class=k style='left:{50*u}px;top:{62*u}px;font-size:{(19 if not bn else 21)*u}px'>{k}</span><div class=bar style='left:{50*u}px;top:{100*u}px;width:{70*u}px;height:{6*u}px'></div>"\
     f"<h1 style='left:{50*u}px;top:{138*u}px;width:{440*u}px;font-size:{(56 if not bn else 52)*u}px'>{h}</h1>"\
     f"<p class=sub style='left:{52*u}px;top:{(385 if not bn else 420)*u}px;width:{420*u}px;font-size:{(26 if not bn else 25)*u}px'>{s}</p></body>"
    pg.set_viewport_size({'width':W,'height':H}); pg.set_content(html); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/rp_t.png')
    out_im=Image.open('/tmp/rp_t.png').convert('RGB')
    if str(out).endswith('.jpg'): out_im.save(out,'JPEG',quality=90,optimize=True)
    else: out_im.save(out,'WEBP',quality=90,method=6)
    return out_im
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for lang,sfx in (('en',''),('bn','-bn')):
        s=make(lang,f'rp-social-{lang}.jpg',1200,630,D/f'rp-social-{lang}.jpg',480 if lang=='en' else 525)
        make(lang,f'rp-cover{sfx}.webp',1600,900,D/f'rp-cover{sfx}.webp',480 if lang=='en' else 525)
        if lang=='en':
            s.save(D/'rp-card.webp','WEBP',quality=88,method=6); s.resize((750,394),Image.LANCZOS).save(D/'rp-card-w750.webp','WEBP',quality=86,method=6); s.resize((750,394),Image.LANCZOS).save(D/'rp-social-en-w750.webp','WEBP',quality=86,method=6)
    b.close()
