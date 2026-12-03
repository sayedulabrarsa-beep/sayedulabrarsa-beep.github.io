#!/usr/bin/env python3
"""Keep /about/ ProfilePage dateModified and sitemap lastmod aligned with Git history."""
import re, json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent.parent
B = "https://sayedulabrar.site"

def last(path):
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", str(path)],
        cwd=R, capture_output=True, text=True
    ).stdout.strip()
    return out or None

# Update the ProfilePage's dateModified from the last committed About-page change.
about_path = R / "about/index.html"
s = about_path.read_text(encoding="utf-8")
about_date = last("about/index.html") or "2026-11-30"
scripts = list(re.finditer(r'<script type="application/ld\\+json">(.*?)</script>', s, re.S))
profile_found = False
for m in reversed(scripts):
    try:
        data = json.loads(m.group(1))
    except json.JSONDecodeError:
        continue
    if data.get("@type") == "ProfilePage":
        data["dateModified"] = about_date + "T00:00:00+06:00"
        replacement = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
        s = s[:m.start()] + replacement + s[m.end():]
        profile_found = True
        break

if not profile_found:
    person = next(
        json.loads(x) for x in re.findall(r'<script type="application/ld\\+json">(.*?)</script>', s, re.S)
        if json.loads(x).get("@type") == "Person"
    )
    prof = {
        "@context": "https://schema.org",
        "@type": "ProfilePage",
        "@id": B + "/about/#profile",
        "url": B + "/about/",
        "name": "About Sayedul Abrar, pharmacist",
        "inLanguage": "en",
        "dateModified": about_date + "T00:00:00+06:00",
        "mainEntity": {"@id": person["@id"]}
    }
    s = s.replace("</head>", '<script type="application/ld+json">' + json.dumps(prof, ensure_ascii=False) + "</script></head>", 1)

about_path.write_text(s, encoding="utf-8")

# Keep sitemap lastmod values aligned with the latest committed page content.
sm = R / "sitemap.xml"
x = sm.read_text(encoding="utf-8")
n = 0

def fix(m):
    global n
    loc, old = m.group(1), m.group(2)
    rel = loc.replace(B, "").strip("/")
    f = R / (rel + "/index.html" if rel else "index.html")
    if not f.exists():
        f = R / rel
    d = last(f.relative_to(R)) if f.exists() and f.is_file() else None
    if d and d != old:
        n += 1
        return m.group(0).replace(old, d)
    return m.group(0)

x = re.sub(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", fix, x)
sm.write_text(x, encoding="utf-8")
print("ProfilePage dateModified refreshed; sitemap lastmod updated:", n)
