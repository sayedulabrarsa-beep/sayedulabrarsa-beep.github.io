#!/usr/bin/env python3
"""Iron-tablets article pictures (1 hero + 6 sections, EN+BN) from supplied art in /tmp/iron_src. Run from repo root."""
import base64, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
R=pathlib.Path('.').resolve(); OUT=R/'assets/img/blog/iron-tablets'; FD=R/'_src/stability_images/fonts/'; SRC=pathlib.Path('/tmp/iron_src')
def U(n): return 'data:font/woff2;base64,'+base64.b64encode((FD/n).read_bytes()).decode()
CSS=f"""@font-face{{font-family:S;font-weight:800;src:url('{U('sora-latin-800-normal.woff2')}')}}
@font-face{{font-family:S;font-weight:600;src:url('{U('sora-latin-600-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;src:url('{U('noto-serif-bengali-bengali-800-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:700;src:url('{U('noto-serif-bengali-bengali-700-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:800;unicode-range:U+0000-00FF;src:url('{U('noto-serif-bengali-latin-700-normal.woff2')}')}}
@font-face{{font-family:B;font-weight:700;unicode-range:U+0000-00FF;src:url('{U('noto-serif-bengali-latin-700-normal.woff2')}')}}
*{{margin:0;box-sizing:border-box}}body{{position:relative;overflow:hidden;font-family:S,B;color:#17434a;background:#fbf1e3}}body.bn{{font-family:B,S}}
.bgb{{position:absolute;inset:-60px;background-size:cover;background-position:center;filter:blur(40px)}}
.ph{{position:absolute}}
.t{{position:absolute;left:0;right:0;text-align:center;font-weight:800;line-height:1.15;padding:0 4%}}.bn .t{{line-height:1.3}}.t span{{display:inline-block;background:#17434a;color:#fff;border-radius:24px;padding:.22em .7em .26em;box-shadow:0 10px 26px rgba(23,67,74,.28);border-bottom:.09em solid #ffd166}}
.l{{position:absolute;transform:translate(-50%,-50%);background:#17434a;color:#fbf1e3;border-radius:999px;font-weight:700;text-align:center;line-height:1.3;box-shadow:0 6px 18px rgba(23,67,74,.22);white-space:normal}}
.l b{{color:#ffd166}}
.bar{{position:absolute;left:50%;transform:translateX(-50%);background:#e98250;border-radius:9px}}"""
# name, src, size, (scale,x,y), title(en,bn), title_y, title_px, labels[(cx,cy,maxw,en,bn)]
P={
'keep-iron-tablets-away-from-children-poisoning-warning':('8347ecf1',(1448,1086),(0.84,116,174),('Keep iron tablets away from children','আয়রন ট্যাবলেট শিশুদের নাগালের বাইরে রাখুন'),36,64,[(800,655,700,'Store high or locked, out of sight and reach','উঁচুতে বা তালা দিয়ে, চোখ ও নাগালের বাইরে রাখুন')]),
'iron-tablet-side-effects-and-missed-dose-what-to-do':('0ae41d96',(1448,1086),(1,0,0),('Side effects and missed doses','পার্শ্বপ্রতিক্রিয়া ও ডোজ বাদ পড়লে'),40,68,[(340,845,430,'Upset stomach? Ask about taking it with food','পেটে অস্বস্তি হলে খাবারের সঙ্গে খাওয়ার কথা জিজ্ঞেস করুন'),(1060,845,430,'Missed a dose? Never take two to catch up','ডোজ বাদ গেলে পূরণ করতে দুটি ট্যাবলেট নয়')]),
'iron-tablet-interactions-levothyroxine-levodopa-ppi-omeprazole':('d64d0b88',(1448,1086),(1,0,0),('Tell your doctor or pharmacist','ডাক্তার বা ফার্মাসিস্টকে জানান'),50,68,[(640,968,1000,'Levothyroxine · levodopa · acid-lowering medicines (PPIs)','লেভোথাইরক্সিন · লেভোডোপা · অ্যাসিড কমানোর ওষুধ (PPI)')]),
'what-helps-and-reduces-iron-absorption-vitamin-c-tea-coffee-dairy-calcium':('754f17f1',(1448,1086),(1,0,0),('What helps and what gets in the way','কী সাহায্য করে, কী বাধা দেয়'),50,68,[(270,800,400,'<b>Helps:</b> vitamin C','<b>সাহায্য করে:</b> ভিটামিন সি'),(1060,800,520,'<b>Can get in the way:</b> tea, coffee, milk, cheese','<b>বাধা দিতে পারে:</b> চা, কফি, দুধ, পনির'),(640,925,1000,'Leave a 2-hour gap from tea, coffee, eggs and dairy (NHS)','চা, কফি, ডিম ও দুগ্ধজাত খাবারের সঙ্গে ২ ঘণ্টার ব্যবধান রাখুন (NHS)')]),
'how-to-swallow-an-iron-tablet':('6a2bb4a2',(1448,1086),(1,0,0),('How to swallow an iron tablet','আয়রন ট্যাবলেট কীভাবে গিলবেন'),40,68,[(640,968,900,'Swallow whole with water · do not suck or chew','পানি দিয়ে আস্ত গিলুন · চুষবেন না, চিবাবেন না')]),
'when-to-take-iron-tablets-empty-stomach-or-with-food':('66dc187c',(1448,1086),(1,0,0),('When to take iron tablets','আয়রন ট্যাবলেট কখন খাবেন'),40,68,[(400,860,520,'<b>With food:</b> only if your stomach is upset','<b>খাবারের সঙ্গে:</b> শুধু পেটে অস্বস্তি হলে'),(1040,860,560,'<b>Best:</b> empty stomach, about 30 min before or 2 hours after a meal','<b>সবচেয়ে ভালো:</b> খালি পেটে, খাবারের প্রায় ৩০ মিনিট আগে বা ২ ঘণ্টা পরে')]),
}
HERO=('7b9723d2',(1600,900),('How to take iron tablets properly','আয়রন ট্যাবলেট কীভাবে খাবেন'),('Timing · food · medicine interactions','সময় · খাবার · ওষুধের মিথস্ক্রিয়া'))
def data(p): return 'data:image/png;base64,'+base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def pill(im,lang,W):
    pl=Image.open(f'/tmp/pill_{lang}.png').convert('RGBA'); s=W/1600*0.8
    pl=pl.resize((int(pl.width*s),int(pl.height*s)),Image.LANCZOS); m=int(19*W/1200) if W<1500 else 24
    im=im.convert('RGBA'); im.alpha_composite(pl,(im.width-pl.width-m,im.height-pl.height-m)); return im.convert('RGB')
def render(pg,lang,src,W,H,place,title,ty,tp,labels,out,hero=None,fit=None,dy=0):
    s,x,y=place; im=Image.open(SRC/f'{src}-image.png'); iw,ih=im.size
    if fit=='cover':  # photo cover-fit into W,H
        k=max(W/iw,H/ih); pw,ph_=iw*k,ih*k; px,py=(W-pw)/2,(H-ph_)/2+dy
    else:
        pw,ph_=W*s,H*s; px,py=x,y
    ph_css=f"left:{px}px;top:{py}px;width:{pw}px;height:{ph_}px"
    mask="" if s==1 and not fit else "-webkit-mask-image:linear-gradient(90deg,transparent,#000 40px,#000 calc(100% - 40px),transparent),linear-gradient(0deg,transparent,#000 40px);-webkit-mask-composite:source-in;mask-composite:intersect;"
    lab=''.join(f"<div class=l style='left:{cx}px;top:{cy}px;width:max-content;max-width:{mw}px;font-size:{27 if lang=='en' else 28}px;padding:12px 26px'>{e if lang=='en' else b}</div>" for cx,cy,mw,e,b in labels)
    bar=f"<div class=bar style='top:{ty+tp*(2.2 if False else 1.25)+0}px;display:none'></div>"
    html=f"<!doctype html><meta charset=utf-8><style>{CSS}body{{width:{W}px;height:{H}px;background:rgb{im.convert('RGB').getpixel((6,6))}}}</style><body class={lang}><img class=ph src=\"{data(SRC/f'{src}-image.png')}\" style=\"{ph_css};{mask}\">"\
         f"<div class=t style='top:{ty}px;font-size:{tp}px'><span>{title}</span></div>{lab}</body>"
    pg.set_viewport_size({'width':W,'height':H}); pg.set_content(html); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/iron_t.png'); return Image.open('/tmp/iron_t.png').convert('RGB')
def save(im,path,q=88):
    if str(path).endswith('.jpg'): im.save(path,'JPEG',quality=90,optimize=True)
    else: im.save(path,'WEBP',quality=q,method=6)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for lang in ('en','bn'):
        sfx='' if lang=='en' else '-bn'
        for name,(src,(W,H),place,(te,tb),ty,tp,labels) in P.items():
            im=render(pg,lang,src,W,H,place,te if lang=='en' else tb,ty,tp,labels,None)
            im=pill(im,lang,W); save(im,OUT/f'{name}{sfx}.webp')
        src,(W,H),(te,tb),(se,sb)=HERO
        title=te if lang=='en' else tb; sub=se if lang=='en' else sb
        lab=[(560,758,1000,sub,sub)]
        im=render(pg,lang,src,W,H,(1,0,0),title,34,68 if lang=='en' else 76,lab,None,fit='cover')
        im=pill(im,lang,W); save(im,OUT/f'how-to-take-iron-tablets-properly-timing-food-interactions-thumbnail-16x9{sfx}.webp')
        im.resize((750,422),Image.LANCZOS).save(OUT/f'how-to-take-iron-tablets-properly-timing-food-interactions-thumbnail-16x9{sfx}-w750.webp','WEBP',quality=86,method=6)
        # share image / card 1200x630
        lab2=[(420,500,800,sub,sub)]
        im=render(pg,lang,src,1200,630,(1,0,0),title,20,52 if lang=='en' else 54,lab2,None,fit='cover',dy=40)
        im=pill(im,lang,1200)
        save(im,R/f'assets/img/blog/how-to-take-iron-tablets-properly-social{sfx}.jpg')
        save(im,OUT/f'how-to-take-iron-tablets-properly-timing-food-interactions-thumbnail-16x9-thumb{sfx}.webp')
        im.resize((750,394),Image.LANCZOS).save(OUT/f'how-to-take-iron-tablets-properly-timing-food-interactions-thumbnail-16x9-thumb{sfx}-w750.webp','WEBP',quality=86,method=6)
    b.close()
