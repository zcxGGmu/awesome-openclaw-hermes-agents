#!/usr/bin/env python
"""Validate that full migrated collections are present and manifest is current."""
from __future__ import annotations

import json
import sys
from pathlib import Path

META_FILE = ".upstream.json"


def count_files(path: Path) -> int:
    return sum(1 for item in path.rglob("*") if item.is_file() and item.name != META_FILE)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    manifest_path = root / "data" / "migration-manifest.json"
    if not manifest_path.exists():
        print("Missing data/migration-manifest.json", file=sys.stderr)
        return 1
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors = []
    for item in data.get("collections", []):
        local = root / item["local_path"]
        if not local.exists():
            errors.append(f"Missing collection: {item['local_path']}")
            continue
        if (local / ".git").exists():
            errors.append(f"Collection contains .git metadata: {item['local_path']}")
        if not (local / "README.md").exists():
            errors.append(f"Collection missing README.md: {item['local_path']}")
        if not (local / META_FILE).exists():
            errors.append(f"Collection missing {META_FILE}: {item['local_path']}")
        actual = count_files(local)
        expected = int(item["file_count"])
        if actual != expected:
            errors.append(f"File count mismatch for {item['local_path']}: manifest={expected}, actual={actual}")
    if len(data.get("collections", [])) != 4:
        errors.append(f"Expected 4 collections, found {len(data.get('collections', []))}")
    if errors:
        for err in errors:
            print("ERROR:", err, file=sys.stderr)
        return 1
    total = sum(int(item["file_count"]) for item in data["collections"])
    print(f"Migration OK: {len(data['collections'])} collections, {total} migrated files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
