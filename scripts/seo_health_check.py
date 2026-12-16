#!/usr/bin/env python3
"""Read-only technical SEO smoke audit for SayedulAbrar.site (stdlib only)."""
import concurrent.futures, json, urllib.error, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

BASE="https://sayedulabrar.site"; SITEMAP=BASE+"/sitemap.xml"; UA="SayedulAbrar-SEOHealthCheck/1.0 (+https://sayedulabrar.site/)"; MAX_PAGES=150
class Parser(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True); self.title=[]; self.in_title=False; self.h1=[]; self.in_h1=False; self.h1buf=[]
  self.desc=""; self.robots=""; self.canonical=""; self.lang=""; self.images=0; self.noalt=0; self.jsonld=0; self.badjson=0; self.ld=False; self.ldbuf=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=="html": self.lang=a.get("lang","")
  if t=="title": self.in_title=True
  if t=="h1": self.in_h1=True; self.h1buf=[]
  if t=="meta":
   n=(a.get("name") or "").lower()
   if n=="description": self.desc=a.get("content","").strip()
   if n=="robots": self.robots=a.get("content","").lower()
  if t=="link" and "canonical" in (a.get("rel") or "").lower().split(): self.canonical=a.get("href","")
  if t=="img":
   self.images+=1
   if not a.get("alt","").strip(): self.noalt+=1
  if t=="script" and (a.get("type") or "").lower()=="application/ld+json": self.ld=True; self.ldbuf=[]
 def handle_endtag(self,t):
  if t=="title": self.in_title=False
  if t=="h1" and self.in_h1: self.h1.append("".join(self.h1buf).strip()); self.in_h1=False
  if t=="script" and self.ld:
   self.jsonld+=1
   try: json.loads("".join(self.ldbuf))
   except Exception: self.badjson+=1
   self.ld=False
 def handle_data(self,d):
  if self.in_title: self.title.append(d)
  if self.in_h1: self.h1buf.append(d)
  if self.ld: self.ldbuf.append(d)
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":UA})
 try:
  with urllib.request.urlopen(req,timeout=20) as r: return r.status,r.geturl(),r.headers.get("Content-Type",""),r.read(2500000).decode("utf-8","replace"),None
 except urllib.error.HTTPError as e: return e.code,e.geturl(),e.headers.get("Content-Type",""),"",str(e)
 except Exception as e: return None,url,"","",str(e)
def audit(url):
 status,final,ctype,html,error=get(url); row={"url":url,"status":status,"final_url":final,"issues":[]}
 def issue(sev,code,detail): row["issues"].append({"severity":sev,"code":code,"detail":detail})
 if error: row["error"]=error
 if status!=200: issue("critical","HTTP_STATUS",f"Returned {status}"); return row
 if "html" not in ctype.lower(): issue("warning","NOT_HTML",ctype); return row
 p=Parser()
 try: p.feed(html)
 except Exception as e: issue("warning","HTML_PARSE",str(e))
 title=" ".join("".join(p.title).split()); h1=[x for x in p.h1 if x]
 row.update(title=title,meta_description=p.desc,h1_count=len(h1),canonical=p.canonical,html_lang=p.lang,images=p.images,images_missing_alt=p.noalt,jsonld_blocks=p.jsonld,jsonld_invalid=p.badjson)
 if not title: issue("critical","TITLE_MISSING","No title element")
 elif len(title)>60: issue("notice","TITLE_LONG",f"{len(title)} characters")
 if not p.desc: issue("warning","META_DESCRIPTION_MISSING","No meta description")
 elif len(p.desc)>170: issue("notice","META_DESCRIPTION_LONG",f"{len(p.desc)} characters")
 if not h1: issue("warning","H1_MISSING","No H1")
 elif len(h1)>1: issue("notice","MULTIPLE_H1",f"{len(h1)} H1 elements")
 if not p.canonical: issue("warning","CANONICAL_MISSING","No canonical link")
 elif urllib.parse.urljoin(url,p.canonical).rstrip("/")!=url.rstrip("/"): issue("warning","CANONICAL_DIFFERS",urllib.parse.urljoin(url,p.canonical))
 if not p.lang: issue("notice","HTML_LANG_MISSING","No html lang attribute")
 if "noindex" in p.robots: issue("warning","ROBOTS_NOINDEX","noindex directive present")
 if p.noalt: issue("warning","IMAGE_ALT_MISSING",f"{p.noalt}/{p.images} images missing alt")
 if p.badjson: issue("warning","JSONLD_INVALID",f"{p.badjson}/{p.jsonld} JSON-LD blocks invalid JSON")
 return row
def main():
 out=Path("seo-audit-output"); out.mkdir(exist_ok=True); stamp=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
 status,_,_,xml,error=get(SITEMAP)
 if status!=200: raise SystemExit(f"Sitemap unavailable: HTTP {status} {error or ''}")
 raw_urls=[(e.text or "").strip() for e in ET.fromstring(xml).findall(".//{*}loc")]
    asset_ext={".jpg",".jpeg",".png",".gif",".webp",".svg",".ico",".pdf",".xml",".json",".css",".js",".woff",".woff2",".ttf",".mp4",".webm"}
    urls=list(dict.fromkeys(u for u in raw_urls if u.startswith(BASE) and not Path(urllib.parse.urlparse(u).path).suffix.lower() in asset_ext))
 priority=[BASE+"/",BASE+"/about/",BASE+"/blog/",BASE+"/health-tips/"]; ordered=[u for u in priority if u in urls]+[u for u in urls if u not in priority]; selected=ordered[:MAX_PAGES]
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex: rows=list(ex.map(audit,selected))
 counts={s:sum(1 for r in rows for i in r["issues"] if i["severity"]==s) for s in ("critical","warning","notice")}
 report={"site":BASE,"generated_at_utc":stamp,"sitemap_url_count":len(urls),"pages_audited":len(rows),"sample_limit":MAX_PAGES,"severity_counts":counts,"pages":rows}
 (out/f"seo-audit-{stamp}.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 lines=["# SayedulAbrar.site — Technical SEO smoke audit","",f"- Generated UTC: {stamp}",f"- Sitemap URLs: {len(urls)}",f"- Pages audited: {len(rows)}",f"- Critical: {counts['critical']}",f"- Warnings: {counts['warning']}",f"- Notices: {counts['notice']}","","> Bounded smoke check only; not a full crawler, Google indexation report, field Core Web Vitals assessment or medical review.","","## Findings"]
 for r in rows:
  for i in r["issues"]: lines.append(f"- **{i['severity'].upper()} {i['code']}** — {r['url']}: {i['detail']}")
 if not any(r["issues"] for r in rows): lines.append("No basic HTML issues detected in this sample.")
 (out/f"seo-audit-{stamp}.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
 print("\n".join(lines[:35])); print(f"Reports saved in {out}/")
if __name__=="__main__": main()
