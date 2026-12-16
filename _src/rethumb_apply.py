#!/usr/bin/env python3
"""Point every card/thumbnail reference at assets/img/thumbs/<slug>-{en,bn}.jpg"""
import json, os, re, pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
arts = json.load(open(R / "assets/articles.json"))
SLUGS = [p.stem[:-3] for p in (R / "assets/img/thumbs").glob("*-en.jpg")]
EXTRA = {  # old social/og files that also carry the weak look
 "mpox-symptoms-transmission-prevention-bangladesh": ["assets/img/health/mpox-awareness/mpox-cover-og.jpg"],
 "dengue-danger-signs-when-to-go-to-hospital": ["assets/img/health/dengue-danger-signs-when-to-go-to-hospital/dengue-danger-signs-when-to-go-to-hospital-social.jpg"],
 "child-cold-or-pneumonia-danger-signs": ["assets/img/health/child-cold-or-pneumonia-danger-signs/child-cold-or-pneumonia-danger-signs-social.jpg"],
}
EXTRA_BN = {
 "dengue-danger-signs-when-to-go-to-hospital": ["assets/img/health/dengue-danger-signs-when-to-go-to-hospital/dengue-danger-signs-when-to-go-to-hospital-social-bn.jpg"],
 "child-cold-or-pneumonia-danger-signs": ["assets/img/health/child-cold-or-pneumonia-danger-signs/child-cold-or-pneumonia-danger-signs-social-bn.jpg"],
}
files = [p for p in R.rglob("*") if p.suffix in (".html", ".json", ".xml", ".txt") and not any(x in p.parts for x in (".git", "_src", "thumbs"))]
texts = {p: p.read_text(encoding="utf-8", errors="ignore") for p in files}
n = 0
for a in arts:
    s = a["slug"]
    if s not in SLUGS: continue
    old = a["img"].split("?")[0].lstrip("/")
    olds_en = [old] + EXTRA.get(s, []); olds_bn = EXTRA_BN.get(s, [])
    new_en, new_bn = f"assets/img/thumbs/{s}-en.jpg", f"assets/img/thumbs/{s}-bn.jpg"
    for p, t in texts.items():
        isbn = p.parent.name.endswith("-bangla")
        o = t
        for old_path in olds_en + (olds_bn if True else []):
            tgt = new_bn if (isbn or old_path in olds_bn) else new_en
            if old_path == old and p.name == "articles.json": continue  # handled below
            t = t.replace(old_path, tgt)
        if t != o: texts[p] = t; n += 1
    a["img"] = "/" + new_en; a["img_bn"] = "/" + new_bn
for p, t in texts.items():
    p.write_text(t, encoding="utf-8")
json.dump(arts, open(R / "assets/articles.json", "w"), ensure_ascii=False, indent=1)
# feed enclosures: correct type + length for thumbs
fx = R / "blog/feed.xml"; t = fx.read_text()
def fix(m):
    path = R / m.group(1); return f'<enclosure url="https://sayedulabrar.site/{m.group(1)}{m.group(2) or ''}" type="image/jpeg" length="{path.stat().st_size}"/>' if path.exists() else m.group(0)
t = re.sub(r'<enclosure url="https://sayedulabrar\.site/(assets/img/thumbs/[^"?]+)(\?[^"]*)?" type="[^"]*" length="\d+"/>', fix, t); fx.write_text(t)
print("files changed", n)
