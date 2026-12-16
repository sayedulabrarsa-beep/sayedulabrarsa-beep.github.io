"""3 Dec 2026: add relevant internal links to weakly linked articles (additive, idempotent).
Links are added to the source page's existing related-reading list, same language only."""
import re, os, html
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
PAIRS={ # target base slug -> source base slugs
 "square-pharmaceuticals-company-profile-bangladesh":["pharmaceutical-marketing-strategy-bangladesh","what-is-the-pharmaceutical-industry","ppi-acid-medicine-market-bangladesh"],
 "paracetamol-safety-and-proper-use":["how-to-read-a-medicine-label","cold-cough-do-antibiotics-work-cough-syrup-safety","drug-vs-medicine","side-effects-vs-adverse-drug-reactions"],
 "pharmaceutical-regulatory-inspections-what-inspectors-check":["good-manufacturing-practices-gmp-pharmaceutical-quality","quality-assurance-vs-quality-control","out-of-specification-oos-results-pharma-investigation","dgda-bioequivalence-notice-2026-explained"],
 "pharmacogenetics-how-genes-affect-medicine-response":["drug-metabolism-how-the-body-processes-medicines","side-effects-vs-adverse-drug-reactions","bioavailability-explained"],
 "ppi-acid-medicine-market-bangladesh":["when-to-take-ppi-before-meals","heartburn-vs-acid-reflux-vs-gerd","what-is-the-pharmaceutical-industry"],
 "side-effects-vs-adverse-drug-reactions":["pharmacovigilance-medicine-safety-monitoring","drug-vs-medicine","cetirizine-uses-side-effects-how-to-take","paracetamol-safety-and-proper-use"],
 "do-you-need-vitamin-supplements-multivitamin":["iron-deficiency-vs-anemia","how-to-take-iron-tablets-properly","how-to-read-a-medicine-label"],
 "fexofenadine-uses-side-effects-how-to-take":["cetirizine-uses-side-effects-how-to-take","montelukast-uses-side-effects-warning","how-to-read-a-medicine-label"],
 "how-to-read-a-medicine-label":["expiry-date-vs-manufacturing-date-medicine","generic-name-vs-brand-name","how-to-spot-fake-medicine-bangladesh","drug-vs-medicine"],
 "pharmaceutical-cold-chain-medicines-storage-transport":["expiry-date-vs-manufacturing-date-medicine","good-manufacturing-practices-gmp-pharmaceutical-quality","pharmaceutical-regulatory-inspections-what-inspectors-check","how-to-read-a-medicine-label"],
}
def find(slug):
    for d in ("health-tips","blog"):
        if os.path.exists(f"{d}/{slug}/index.html"):
            s=open(f"{d}/{slug}/index.html",encoding="utf8").read()
            if "ht-redirect" not in s: return f"/{d}/{slug}/"
    return None
def label(url):
    s=open(url.strip("/")+"/index.html",encoding="utf8").read()
    t=re.search(r"<title>(.*?)</title>",s,re.S).group(1)
    return re.sub(r"\s*\|\s*Sayedul Abrar\s*$","",t).strip()
added=0; skipped=[]
for tbase,srcs in PAIRS.items():
    for suf in ("","-bangla"):
        t=find(tbase+suf)
        if not t: continue
        lab=label(t)
        for sb in srcs:
            su=find(sb+suf)
            if not su or su==t: continue
            f=su.strip("/")+"/index.html"; s=open(f,encoding="utf8").read()
            if f'href="{t}"' in re.sub(r"<footer.*?</footer>|<header.*?</header>","",s,flags=re.S): continue
            m=re.search(r'(<section class="article-related">.*?<ul>)(.*?)(</ul>)',s,re.S) or re.search(r'(<nav class="more-articles"[^>]*>.*?<ul>)(.*?)(</ul>)',s,re.S)
            if not m: skipped.append(su); continue
            li=f'<li><a href="{t}">{html.escape(lab,quote=False)}</a></li>'
            s=s[:m.end(2)]+li+s[m.end(2):]; open(f,"w",encoding="utf8").write(s); added+=1
print("links added:",added); print("sources without a related list:",sorted(set(skipped)))
