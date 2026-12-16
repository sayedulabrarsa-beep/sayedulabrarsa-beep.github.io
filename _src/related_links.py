"""Shared helpers for bilingual related-article recommendations."""
from __future__ import annotations
import json
from pathlib import Path

VALID_STATUSES = {"approved", "needs_review"}

def load_relationships(path: Path) -> dict[str, list[str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != "1.0":
        raise ValueError("Unsupported related-article schema version")
    raw = data.get("relationships")
    if not isinstance(raw, dict):
        raise ValueError("relationships must be an object")
    result = {}
    for source, items in raw.items():
        if not isinstance(items, list):
            raise ValueError(f"Relationships for {source} must be a list")
        seen, approved = set(), []
        for item in items:
            if not isinstance(item, dict):
                raise ValueError(f"Invalid relationship record for {source}")
            target, status = item.get("slug"), item.get("status", "needs_review")
            if not isinstance(target, str) or not target:
                raise ValueError(f"Missing target slug for {source}")
            if status not in VALID_STATUSES:
                raise ValueError(f"Unsupported relationship status: {status}")
            if target == source:
                raise ValueError(f"Self-link in relationship data: {source}")
            if target in seen:
                raise ValueError(f"Duplicate relationship: {source} -> {target}")
            seen.add(target)
            if status == "approved":
                approved.append(target)
        result[source] = approved
    return result

def validate_relationship_targets(relationships: dict[str, list[str]], articles: list[dict]) -> None:
    known = {a.get("slug") for a in articles}
    for source, targets in relationships.items():
        if source not in known:
            raise ValueError(f"Unknown relationship source: {source}")
        for target in targets:
            if target not in known:
                raise ValueError(f"Unknown relationship target: {source} -> {target}")

def select_related_articles(articles: list[dict], source: dict, health_slugs: set[str],
                            relationships: dict[str, list[str]], lang: str, limit: int = 3) -> list[dict]:
    by_slug = {a["slug"]: a for a in articles}
    source_slug = source["slug"]
    source_is_health = source_slug in health_slugs
    if source_slug in relationships:
        candidates = [by_slug[s] for s in relationships[source_slug] if s in by_slug]
    else:
        candidates = [a for a in articles if a.get("slug") != source_slug
                      and ((a.get("slug") in health_slugs) == source_is_health)]
    url_key = "url_bn" if lang == "bn" else "url_en"
    result, seen = [], set()
    for item in candidates:
        slug = item.get("slug")
        if not slug or slug == source_slug or slug in seen:
            continue
        if ((slug in health_slugs) != source_is_health) or not item.get(url_key):
            continue
        if lang == "bn" and item.get("url_bn") == item.get("url_en"):
            continue
        seen.add(slug)
        result.append(item)
        if len(result) >= limit:
            break
    return result
