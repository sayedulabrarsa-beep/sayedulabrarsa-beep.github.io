#!/usr/bin/env python3
"""Add the canonical English and Bangla Health Tips URLs to sitemap.xml."""
from pathlib import Path
import re
ROOT=Path.cwd()
SITE="https://sayedulabrar.site"
SLUG="menstrual-health-reusable-products-hygiene-bangladesh"
DATE="2026-12-21"
path=ROOT/"sitemap.xml"
xml=path.read_text(encoding="utf-8")
added=0
for page in (SLUG,SLUG+"-bangla"):
    url=f"{SITE}/health-tips/{page}/"
    if f"<loc>{url}</loc>" in xml:
        continue
    html=(ROOT/"health-tips"/page/"index.html").read_text(encoding="utf-8")
    canonical=re.search(r'<link rel="canonical" href="([^"]+)"',html)
    if not canonical or canonical.group(1)!=url:
        raise SystemExit(f"Canonical URL mismatch for {page}")
    block=f"<url><loc>{url}</loc><lastmod>{DATE}</lastmod></url>"
    xml=xml.replace("</urlset>",block+"\n</urlset>")
    added+=1
path.write_text(xml,encoding="utf-8")
print(f"menstrual sitemap: added {added} canonical page URLs")
