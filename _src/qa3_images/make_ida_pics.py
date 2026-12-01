#!/usr/bin/env python3
"""Iron deficiency vs anemia pictures (1 hero + 6 sections, EN+BN) from supplied art in /tmp/iron_src. Run from repo root."""
import base64, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
R=pathlib.Path('.').resolve(); OUT=R/'assets/img/blog/iron-deficiency'; FD=R/'_src/stability_images/fonts/'; SRC=pathlib.Path('/tmp/ida_src')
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
P={
'from-iron-to-hemoglobin-simple-idea-red-blood-cells':('9d9f3f0a',(1448,1086),(1,0,0),('From iron to hemoglobin','আয়রন থেকে হিমোগ্লোবিন'),44,60,[(290,815,440,'<b>1. Iron</b> from food','<b>১. আয়রন</b> খাবার থেকে'),(742,815,430,'<b>2. Hemoglobin</b> carries oxygen','<b>২. হিমোগ্লোবিন</b> অক্সিজেন বহন করে'),(1200,815,430,'<b>3. Red blood cells</b> deliver it','<b>৩. লোহিত রক্তকণিকা</b> পৌঁছে দেয়')]),
'iron-deficiency-vs-anemia-key-differences-ferritin-cbc':('2b49a286',(1448,1086),(1,0,0),('Iron deficiency vs anemia','আয়রনের ঘাটতি ও অ্যানিমিয়া'),44,60,[(350,885,460,'<b>Iron deficiency:</b> low iron stores (ferritin test)','<b>আয়রনের ঘাটতি:</b> শরীরে আয়রন কম (ফেরিটিন পরীক্ষা)'),(990,885,520,'<b>Anemia:</b> low hemoglobin or red blood cells (CBC test)','<b>অ্যানিমিয়া:</b> হিমোগ্লোবিন বা লোহিত রক্তকণিকা কম (CBC পরীক্ষা)')]),
'iron-deficiency-anemia-common-symptoms-fatigue-pale-skin':('24b6ac45',(1448,1086),(1,0,0),('Common symptoms','সাধারণ লক্ষণ'),44,62,[(420,960,600,'Tiredness · pale skin · breathlessness · dizziness','ক্লান্তি · ফ্যাকাশে ত্বক · শ্বাসকষ্ট · মাথা ঘোরা')]),
'iron-deficiency-anemia-common-causes-heavy-periods-bleeding-hookworm':('b8033052',(1448,1086),(0.82,130,190),('Common causes of low iron','আয়রন কমে যাওয়ার কারণ'),44,60,[(490,598,380,'Heavy periods','অতিরিক্ত মাসিক রক্তস্রাব'),(960,598,380,'Bleeding in the body','শরীরে রক্তক্ষরণ'),(490,928,380,'Hookworm (soil, bare feet)','হুকওয়ার্ম (মাটি, খালি পা)'),(960,928,380,'Low intake or poor absorption','কম খাওয়া বা শোষণে সমস্যা')]),
'how-iron-deficiency-anemia-is-diagnosed-cbc-ferritin-test':('555f5e13',(1448,1086),(0.9,72,109),('How it is diagnosed','কীভাবে নির্ণয় হয়'),44,62,[(400,950,640,'History → CBC → ferritin test → find the cause','ইতিহাস → CBC → ফেরিটিন পরীক্ষা → কারণ খোঁজা')]),
'iron-deficiency-anemia-when-to-see-a-doctor-urgent-signs':('e574d03e',(1448,1086),(1,0,0),('When to see a doctor','কখন ডাক্তার দেখাবেন'),44,62,[(420,940,700,'<b>Urgent:</b> chest pain, fainting, worsening breathlessness, black tarry stool','<b>জরুরি:</b> বুকে ব্যথা, অজ্ঞান হওয়া, বাড়তে থাকা শ্বাসকষ্ট, কালো আঠালো মল')]),
}
HERO=('9a5067c3',(1600,900),('Iron Deficiency vs Anemia','আয়রনের ঘাটতি ও অ্যানিমিয়া'),('What is the difference?','পার্থক্য কী?'))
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
        lab=[(480,832,700,sub,sub)]
        im=render(pg,lang,src,W,H,(1,0,0),title,34,68 if lang=='en' else 76,lab,None,fit='cover')
        im=pill(im,lang,W); save(im,OUT/f'iron-deficiency-vs-anemia-are-they-the-same-thumbnail-16x9{sfx}.webp')
        im.resize((750,422),Image.LANCZOS).save(OUT/f'iron-deficiency-vs-anemia-are-they-the-same-thumbnail-16x9{sfx}-w750.webp','WEBP',quality=86,method=6)
        # share image / card 1200x630
        lab2=[(235,560,380,sub,sub)]
        im=render(pg,lang,src,1200,630,(1,0,0),title,20,52 if lang=='en' else 54,lab2,None,fit='cover',dy=40)
        im=pill(im,lang,1200)
        save(im,R/f'assets/img/blog/iron-deficiency-vs-anemia-social{sfx}.jpg')
        save(im,OUT/f'iron-deficiency-vs-anemia-are-they-the-same-thumbnail-16x9-thumb{sfx}.webp')
        im.resize((750,394),Image.LANCZOS).save(OUT/f'iron-deficiency-vs-anemia-are-they-the-same-thumbnail-16x9-thumb{sfx}-w750.webp','WEBP',quality=86,method=6)
    b.close()
