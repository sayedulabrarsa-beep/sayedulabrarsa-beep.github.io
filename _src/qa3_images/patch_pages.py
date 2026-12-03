import os,re,json,pathlib
from PIL import Image
R=pathlib.Path('.').resolve()
def alts(te,tb,pe,pb): return (f"{te}: {pe}. Illustration by Sayedul Abrar, sayedulabrar.site", f"{tb}: {pb}। চিত্র: Sayedul Abrar, sayedulabrar.site")
def sub_name(t,old,new,tok):
    pat=re.compile(r'(/)'+re.escape(old)+r'(\?v=[^"\'\s<>)]*)?(?=["\'\s<>),\\])')
    return pat.sub(lambda m:'/'+new+'?v='+tok,t)
def set_alt(t,name,alt,size=None):
    def f(m):
        tag=m.group(0)
        if '/'+name not in tag: return tag
        tag=re.sub(r'alt="[^"]*"','alt="'+alt.replace('"','&quot;')+'"',tag)
        if size: tag=re.sub(r'width="\d+"','width="%d"'%size[0],tag); tag=re.sub(r'height="\d+"','height="%d"'%size[1],tag)
        return tag
    return re.sub(r'<img\b[^>]*>',f,t)
def run(S,ART,page,adir,bn,TOK):
    import importlib; mp=importlib.import_module('make_batch_pics'); related=mp.related
    texts={}; 
    for a in ART:
        for l in('en','bn'):
            p=page(a,l)
            if p.exists(): texts[(a,l)]=p.read_text()
    aj=json.load(open(R/'assets/articles.json')); lst=aj if isinstance(aj,list) else aj.get('articles',aj)
    for a,fn,pic,kind,te,tb,pe,pb in S:
        st,ext=os.path.splitext(fn); newen=st+'.webp' if ext=='.svg' else fn
        ae,ab=alts(te,tb,pe,pb)
        for l in('en','bn'):
            if (a,l) not in texts: continue
            t=texts[(a,l)]
            if l=='en': old,new,alt=fn,newen,ae
            else:
                old=bn(fn) if bn(fn) in t else fn; new=bn(newen); alt=ab
            size=(1600,900) if ext=='.svg' else None
            if kind=='cover' and ext=='.svg':
                sn=st.replace('-cover','')+'-social.jpg'; nn=sn if l=='en' else bn(sn)
                d=adir(a,fn).relative_to(R).as_posix()
                t=re.sub(r'((?:og|twitter):image"\s+content=")[^"]*'+re.escape(fn)+r'[^"]*"',lambda m:m.group(1)+'https://sayedulabrar.site/'+d+'/'+nn+'?v='+TOK+'"',t)
            t=sub_name(t,old,new,TOK)
            if '/'+new in t: t=sub_name(t,new,new,TOK)
            t=set_alt(t,new,alt,size)
            if kind=='cover':
                names=set()
                for f in related(a,fn if ext!='.svg' else fn):
                    names.add(f.name)
                    if f.name.replace('.webp','').replace('.jpg','')!='' : names.add(bn(f.name))
                for nm in names:
                    if (adir(a,fn)/nm).exists() or True: t=sub_name(t,nm,nm,TOK) if ('/'+nm) in t else t
                # hero variants (-w750/-thumb) alt
                base=os.path.splitext(new)[0]
                for m in re.finditer(r'<img\b[^>]*>',t):
                    tag=m.group(0)
                    if '/'+base in tag and 'logo' not in tag: t=t.replace(tag,re.sub(r'alt="[^"]*"','alt="'+alt.replace('"','&quot;')+'"',tag))
                for k in('og:image:alt','twitter:image:alt'):
                    t=re.sub(r'(property="'+k+r'"\s+content=")[^"]*"|(name="'+k+r'"\s+content=")[^"]*"',lambda m:(m.group(1) or m.group(2))+alt.replace('"','&quot;')+'"',t)
            texts[(a,l)]=t
        if kind=='cover' and ext=='.svg':
            d='/'+adir(a,fn).relative_to(R).as_posix()
            for x in lst:
                if x['slug']==ART[a][1]:
                    x['img']=d+'/'+st.replace('-cover','')+'-social.jpg'
                    if x.get('img_bn'): x['img_bn']=d+'/'+bn(st.replace('-cover','')+'-social.jpg')
    for (a,l),t in texts.items(): page(a,l).write_text(t)
    json.dump(aj,open(R/'assets/articles.json','w'),ensure_ascii=False,indent=1)
