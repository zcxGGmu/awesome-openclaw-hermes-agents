#!/usr/bin/env python
"""Validate semantic content organization and migrated file completeness."""
from __future__ import annotations

import json
import sys
from pathlib import Path

REQUIRED_TOP_DIRS = [
    "content/00-ecosystem-guides",
    "content/10-use-cases",
    "content/20-agent-templates",
    "content/30-skills",
    "content/40-configs",
    "content/50-demos-and-playbooks",
]


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    manifest_path = root / "data" / "content-manifest.json"
    path_map_path = root / "data" / "path-map.json"
    if not manifest_path.exists():
        print("Missing data/content-manifest.json", file=sys.stderr)
        return 1
    if not path_map_path.exists():
        print("Missing data/path-map.json", file=sys.stderr)
        return 1
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    path_map = json.loads(path_map_path.read_text(encoding="utf-8"))
    errors = []
    for d in REQUIRED_TOP_DIRS:
        if not (root / d).is_dir():
            errors.append(f"Missing semantic directory: {d}")
    for item in manifest.get("files", []):
        target = root / item["content_path"]
        if not target.exists():
            errors.append(f"Manifest file missing from content/: {item['content_path']} (from {item['source']}:{item['source_path']})")
        mapped = path_map.get(item["source"], {}).get(item["source_path"])
        if mapped != item["content_path"]:
            errors.append(f"Path map mismatch for {item['source']}:{item['source_path']}")
        if ".git" in Path(item["content_path"]).parts:
            errors.append(f"VCS metadata leaked into content/: {item['content_path']}")
    source_total = sum(int(s["file_count"]) for s in manifest.get("sources", []))
    if source_total != len(manifest.get("files", [])):
        errors.append(f"Source file count total mismatch: sources={source_total}, files={len(manifest.get('files', []))}")
    if len(manifest.get("sources", [])) != 4:
        errors.append(f"Expected 4 sources, found {len(manifest.get('sources', []))}")
    if errors:
        for err in errors[:100]:
            print("ERROR:", err, file=sys.stderr)
        if len(errors) > 100:
            print(f"... {len(errors)-100} more errors", file=sys.stderr)
        return 1
    print(f"Content OK: {len(manifest['sources'])} sources, {len(manifest['files'])} semantically organized files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
