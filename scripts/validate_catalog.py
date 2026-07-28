#!/usr/bin/env python
"""Validate generated catalog structure without making network requests."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

REQUIRED_ENTRY_FIELDS = {"id", "type", "title", "url", "source", "source_name", "category", "language"}


def is_external(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def local_target_exists(root: Path, url: str) -> bool:
    path = url.split("#", 1)[0]
    if not path:
        return True
    return (root / path).exists()


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    catalog_path = root / "data" / "catalog.json"
    if not catalog_path.exists():
        print("Missing data/catalog.json", file=sys.stderr)
        return 1
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    if not entries:
        print("Catalog has no entries", file=sys.stderr)
        return 1
    errors = []
    ids = Counter()
    urls = Counter()
    for i, entry in enumerate(entries, 1):
        missing = REQUIRED_ENTRY_FIELDS - set(entry)
        if missing:
            errors.append(f"Entry {i} missing fields: {sorted(missing)}")
        ids[entry.get("id", "")] += 1
        url = entry.get("url", "")
        urls[url.rstrip("/").lower()] += 1
        if is_external(url):
            pass
        elif url.startswith("collections/"):
            if not local_target_exists(root, url):
                errors.append(f"Entry {entry.get('id', i)} points to missing local target: {url}")
        else:
            errors.append(f"Entry {entry.get('id', i)} has invalid URL/path: {url}")
        if len(entry.get("title", "")) < 2:
            errors.append(f"Entry {entry.get('id', i)} has a too-short title")
    dup_ids = [k for k, v in ids.items() if v > 1]
    if dup_ids:
        errors.append(f"Duplicate ids: {dup_ids[:10]}")
    dup_urls = [k for k, v in urls.items() if v > 1]
    if dup_urls:
        errors.append(f"Duplicate URLs: {len(dup_urls)}")
    if errors:
        for err in errors[:80]:
            print("ERROR:", err, file=sys.stderr)
        if len(errors) > 80:
            print(f"... {len(errors)-80} more errors", file=sys.stderr)
        return 1
    print(f"Catalog OK: {len(entries)} entries, {len(data.get('sources', []))} sources")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
