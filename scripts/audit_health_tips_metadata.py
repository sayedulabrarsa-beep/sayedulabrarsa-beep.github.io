#!/usr/bin/env python3
"""Audit canonical, hreflang, language and breadcrumb metadata for Health Tips pairs.

Read-only: scans the 35 configured English/Bangla pairs and prints a machine-readable
JSON report plus a concise summary. It never edits article files.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://sayedulabrar.site"

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = ""
        self.canonical = ""
        self.alternates = {}
        self.og_url = ""
        self.ld_blocks = []
        self._ld = False
        self._ld_buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "link":
            rel = (a.get("rel") or "").lower().split()
            if "canonical" in rel:
                self.canonical = a.get("href", "")
            if "alternate" in rel and a.get("hreflang"):
                self.alternates[a["hreflang"].lower()] = a.get("href", "")
        if tag == "meta" and a.get("property", "").lower() == "og:url":
            self.og_url = a.get("content", "")
        if tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._ld = True
            self._ld_buf = []

    def handle_data(self, data):
        if self._ld:
            self._ld_buf.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._ld:
            raw = "".join(self._ld_buf).strip()
            try:
                self.ld_blocks.append(json.loads(raw))
            except Exception:
                self.ld_blocks.append({"__invalid_json__": True})
            self._ld = False
            self._ld_buf = []

def walk_json(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk_json(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_json(child)

def inspect(path, lang, expected_url, peer_url, expected_lang):
    issues = []
    if not path.exists():
        return {"path": str(path.relative_to(ROOT)), "missing": True,
                "issues": ["PAGE_MISSING"]}
    parser = Page()
    try:
        parser.feed(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return {"path": str(path.relative_to(ROOT)), "issues": [f"HTML_PARSE:{exc}"]}
    if parser.canonical != expected_url:
        issues.append("CANONICAL_MISMATCH")
    if parser.lang.lower().split("-")[0] != lang:
        issues.append("HTML_LANG_MISMATCH")
    if parser.alternates.get("en") != (expected_url if lang == "en" else peer_url):
        issues.append("HREFLANG_EN_MISMATCH")
    if parser.alternates.get("bn") != (expected_url if lang == "bn" else peer_url):
        issues.append("HREFLANG_BN_MISMATCH")
    english_url = expected_url if lang == "en" else peer_url
    if parser.alternates.get("x-default") != english_url:
        issues.append("HREFLANG_XDEFAULT_MISMATCH")
    if parser.og_url != expected_url:
        issues.append("OG_URL_MISMATCH")
    if not parser.ld_blocks:
        issues.append("JSONLD_MISSING")
    if any(b.get("__invalid_json__") for b in parser.ld_blocks):
        issues.append("JSONLD_INVALID")
    nodes = [node for block in parser.ld_blocks for node in walk_json(block)]
    in_languages = {str(n.get("inLanguage", "")).lower() for n in nodes if n.get("@type") in ("BlogPosting", "Article", "MedicalWebPage")}
    if in_languages and not any(x == lang or x.startswith(lang + "-") for x in in_languages):
        issues.append("JSONLD_INLANGUAGE_MISMATCH")
    crumbs = [n for n in nodes if n.get("@type") == "BreadcrumbList"]
    if not crumbs:
        issues.append("BREADCRUMB_MISSING")
    else:
        crumb_items = []
        for crumb in crumbs:
            crumb_items.extend(crumb.get("itemListElement", []))
        categories = [str(item.get("name", "")).strip().lower() for item in crumb_items]
        if "health tips" not in categories:
            issues.append("BREADCRUMB_CATEGORY_NOT_HEALTH_TIPS")
        if not any(str(item.get("item", "")).rstrip("/") == (BASE + "/health-tips").rstrip("/") for crumb in crumbs for item in crumb.get("itemListElement", [])):
            issues.append("BREADCRUMB_HEALTH_TIPS_URL_MISMATCH")
        if not any(str(item.get("item", "")).rstrip("/") == expected_url.rstrip("/") for crumb in crumbs for item in crumb.get("itemListElement", [])):
            issues.append("BREADCRUMB_ARTICLE_URL_MISMATCH")
    return {"path": str(path.relative_to(ROOT)), "issues": issues}

def main():
    config = json.loads((ROOT / "_src/data/health_tips.json").read_text(encoding="utf-8"))
    slugs = config["slugs"]
    results = []
    for slug in slugs:
        en_url = f"{BASE}/health-tips/{slug}/"
        bn_url = f"{BASE}/health-tips/{slug}-bangla/"
        results.append({"slug": slug, "english": inspect(ROOT / "health-tips" / slug / "index.html", "en", en_url, bn_url, "bn"),
                        "bangla": inspect(ROOT / "health-tips" / (slug + "-bangla") / "index.html", "bn", bn_url, en_url, "en")})
    flattened = [page for pair in results for page in (pair["english"], pair["bangla"])]
    counts = {}
    for page in flattened:
        for issue in page.get("issues", []):
            counts[issue] = counts.get(issue, 0) + 1
    report = {"configured_pairs": len(slugs), "pages_checked": len(flattened),
              "pages_with_issues": sum(bool(p.get("issues")) for p in flattened),
              "issue_counts": dict(sorted(counts.items())), "pairs": results}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    print("\nAUDIT SUMMARY: {} pairs / {} pages / {} pages with issues".format(
        report["configured_pairs"], report["pages_checked"], report["pages_with_issues"]), file=sys.stderr)
    return 1 if "--strict" in sys.argv and report["pages_with_issues"] else 0

if __name__ == "__main__":
    raise SystemExit(main())
