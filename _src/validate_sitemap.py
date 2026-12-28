#!/usr/bin/env python3
"""Validate sitemap structure and Health Tips legacy-URL exclusions.

Uses only Python's standard library. Run from any working directory:
    python3 _src/validate_sitemap.py
"""
from __future__ import annotations

import json
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
SITEMAP = ROOT / "sitemap.xml"
HEALTH_TIPS = ROOT / "_src" / "data" / "health_tips.json"
SITE_HOST = "sayedulabrar.site"
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def main() -> int:
    errors: list[str] = []
    if not SITEMAP.is_file():
        fail("sitemap.xml is missing")
        return 1
    if not HEALTH_TIPS.is_file():
        fail("_src/data/health_tips.json is missing")
        return 1

    try:
        root = ET.parse(SITEMAP).getroot()
    except ET.ParseError as exc:
        fail(f"sitemap.xml is not well-formed XML: {exc}")
        return 1

    if root.tag != "{http://www.sitemaps.org/schemas/sitemap/0.9}urlset":
        errors.append("root element must be a Sitemap protocol urlset")

    try:
        data = json.loads(HEALTH_TIPS.read_text(encoding="utf-8"))
        slugs = data["slugs"]
        if not isinstance(slugs, list) or not all(isinstance(s, str) and s for s in slugs):
            raise ValueError("'slugs' must be a list of non-empty strings")
    except (json.JSONDecodeError, OSError, KeyError, TypeError, ValueError) as exc:
        fail(f"cannot read Health Tips slug inventory: {exc}")
        return 1

    entries = root.findall("sm:url", NS)
    if not entries:
        errors.append("sitemap contains no <url> entries")

    seen: set[str] = set()
    legacy = {f"/blog/{slug}/" for slug in slugs}
    legacy.update(f"/blog/{slug}-bangla/" for slug in slugs)
    image_count = 0

    for index, entry in enumerate(entries, start=1):
        locs = entry.findall("sm:loc", NS)
        lastmods = entry.findall("sm:lastmod", NS)
        if len(locs) != 1 or not (locs[0].text or "").strip():
            errors.append(f"url entry {index}: expected exactly one non-empty <loc>")
            continue
        if len(lastmods) != 1 or not (lastmods[0].text or "").strip():
            errors.append(f"url entry {index}: expected exactly one non-empty <lastmod>")
        else:
            value = (lastmods[0].text or "").strip()
            try:
                date.fromisoformat(value)
                if len(value) != 10:
                    raise ValueError("date must use YYYY-MM-DD")
            except ValueError:
                errors.append(f"url entry {index}: invalid lastmod date {value!r}")

        loc = (locs[0].text or "").strip()
        if loc in seen:
            errors.append(f"url entry {index}: duplicate URL {loc}")
        seen.add(loc)

        parsed = urlparse(loc)
        if parsed.scheme != "https" or parsed.netloc.lower() != SITE_HOST:
            errors.append(f"url entry {index}: URL must use https://{SITE_HOST}: {loc}")
        if parsed.query or parsed.fragment:
            errors.append(f"url entry {index}: canonical sitemap URL must not contain query or fragment: {loc}")
        if parsed.path in legacy:
            errors.append(f"url entry {index}: migrated Health Tips compatibility URL must not be in sitemap: {loc}")

        for image_loc in entry.findall(".//{http://www.google.com/schemas/sitemap-image/1.1}loc"):
            image_count += 1
            image_url = (image_loc.text or "").strip()
            image_parsed = urlparse(image_url)
            if image_parsed.scheme != "https" or not image_parsed.netloc:
                errors.append(f"url entry {index}: invalid image URL {image_url!r}")

    if errors:
        for item in errors:
            fail(item)
        print(f"FAILED: {len(errors)} issue(s) across {len(entries)} sitemap URL entries.")
        return 1

    print(
        f"PASS: {len(entries)} sitemap URLs; unique HTTPS canonical URLs; "
        f"all lastmod dates valid; no migrated Health Tips legacy URLs; "
        f"{image_count} image entries checked."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
