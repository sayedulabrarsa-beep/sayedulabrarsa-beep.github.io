"""v5: cream text panel left + whole art feathered into cream on right (matches old covers / ADME card)."""
import sys; sys.argv=['x']
sys.path.insert(0,'_src/qa3_images')
import make_batch_pics as m
from PIL import Image
CSS5=m.CSS+"""
body{background:#f7f1e4}
.a{position:absolute;object-fit:cover;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 13%,#000 97%,transparent 100%),linear-gradient(180deg,transparent 0,#000 7%,#000 93%,transparent 100%);-webkit-mask-composite:source-in;mask-composite:intersect;mask-image:linear-gradient(90deg,transparent 0,#000 13%,#000 97%,transparent 100%),linear-gradient(180deg,transparent 0,#000 7%,#000 93%,transparent 100%)}
.tx{position:absolute;display:flex;flex-direction:column;justify-content:center}
.k5{color:#e98250;font-weight:800;letter-spacing:.2em;text-transform:uppercase;line-height:1.3}.bn .k5{letter-spacing:.06em}
.t5{color:#1f2d33;font-weight:800;line-height:1.08;margin-top:.35em;letter-spacing:-.01em}.bn .t5{line-height:1.25}
.t5 b{color:#e98250;font-weight:800}
.s5{color:#3b4a50;font-weight:700;line-height:1.4;margin-top:.7em}
.rule{width:3.2em;height:.28em;border-radius:9px;margin-top:.9em;background:linear-gradient(90deg,#e98250,#ffd166)}
.by{position:absolute;background:#17434a;color:#fff;font-weight:700;border-radius:99px;white-space:nowrap}
"""
def render5(pg,pic,W,H,lang,title,pill,kick):
    f=m.SRC/m.PICS[pic-1]; iw,ih=Image.open(f).size; ratio=iw/ih
    aw=W*0.665; ah=aw/ratio
    if ah>H*0.9: ah=H*0.9; aw=ah*ratio
    ax=W-aw-W*0.005; ay=(H-ah)/2
    words=title.split(); last=words[-1]; head=' '.join(words[:-1])
    th=(head+' ' if head else '')+f'<b>{last}</b>'
    tw=W*0.30; fs=W*0.056*(1.12 if lang=='bn' else 1)
    byt='By Sayedul Abrar · Pharmacist' if lang=='en' else 'সাইয়েদুল আবরার · ফার্মাসিস্ট'
    d=m.data(f)
    html=(f"<!doctype html><meta charset=utf-8><style>{CSS5}body{{width:{W}px;height:{H}px}}</style><body class={lang}>"
      f"<img class=a src=\"{d}\" style='left:{ax}px;top:{ay}px;width:{aw}px;height:{ah}px'>"
      f"<div class=tx id=tx style='left:{W*.05}px;top:{H*.08}px;width:{tw}px;height:{H*.66}px'>"
      f"<div class=k5 style='font-size:{W*.0135*(1.3 if lang=='bn' else 1)}px'>{kick}</div><div class=t5 id=t style='font-size:{fs}px'>{th}</div>"
      f"<div class=rule style='font-size:{W*.014}px'></div><div class=s5 style='font-size:{W*.0185*(1.15 if lang=='bn' else 1)}px'>{pill}</div></div>"
      f"<div class=by style='left:{W*.05}px;bottom:{H*.07}px;font-size:{W*.0165}px;padding:{W*.0085}px {W*.0185}px'>{byt}</div>")
    pg.set_viewport_size({'width':W,'height':H}); pg.set_content(html); pg.evaluate('document.fonts.ready')
    pg.evaluate("""(h)=>{const e=document.getElementById('t'),x=document.getElementById('tx');let f=parseFloat(e.style.fontSize);while((x.scrollHeight>x.clientHeight+2||e.scrollWidth>x.clientWidth+1||[...e.querySelectorAll('b')].some(b=>b.getBoundingClientRect().width>x.clientWidth+1))&&f>14){f-=2;e.style.fontSize=f+'px'}}""",H)
    pg.wait_for_timeout(200); pg.screenshot(path='/tmp/v5.png')
    im=Image.open('/tmp/v5.png').convert('RGB')
    h=H*0.04; return m.credit(im,lang,W-W*.02,H-H*.03-h/2,h)
KICK={'blog':('PHARMA BLOG','ফার্মা ব্লগ'),'health-tips':('HEALTH TIPS · IN SIMPLE WORDS','স্বাস্থ্য টিপস')}
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    want=[('EBM','ebm-cycle.svg'),('RO','winter-diarrhoea-in-children-cover.webp'),('ME',None),('GLU',None)]
    rows=[]
    for a,fn in want:
        r=[x for x in m.S if x[0]==a and (fn is None and x[3]=='cover' or x[1]==fn)][0]; rows.append(r)
    with sync_playwright() as p:
        pg=p.chromium.launch().new_page()
        for i,(a,fn,pic,k,te,tb,pe,pb) in enumerate(rows):
            for l in('en','bn'):
                kk=KICK[m.ART[a][0]]
                render5(pg,pic,1600,900,l,te if l=='en' else tb,pe if l=='en' else pb,kk[0] if l=='en' else kk[1]).save(f'/tmp/v5_{i}{l}.png')
    s=Image.new('RGB',(1600,1800))
    for i,n in enumerate(['v5_0en','v5_1en','v5_2bn','v5_3en']): s.paste(Image.open(f'/tmp/{n}.png').resize((800,450)),((i%2)*800,(i//2)*450))
    s.crop((0,0,1600,900)).save('/tmp/v5sheet.jpg',quality=88)
for i,n in enumerate(['v5_0bn','v5_1bn']): s.paste(Image.open(f'/tmp/{n}.png').resize((800,450)),((i%2)*800,900+(i//2)*450))
s.crop((0,0,1600,1350)).save('/tmp/v5sheet.jpg',quality=88)
