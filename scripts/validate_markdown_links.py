#!/usr/bin/env python
"""Validate Markdown links with awareness of semantic content path moves.

Project-authored docs must not contain broken local links. Migrated upstream
content may still contain old relative links; if the old target can be resolved
through data/path-map.json, it is reported as moved-but-resolvable instead of a
failure.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def load_state(root: Path):
    manifest = json.loads((root / "data" / "content-manifest.json").read_text(encoding="utf-8"))
    path_map = json.loads((root / "data" / "path-map.json").read_text(encoding="utf-8"))
    content_to_meta = {item["content_path"]: item for item in manifest["files"]}
    source_prefixes = defaultdict(set)
    for item in manifest["files"]:
        parts = PurePosixPath(item["source_path"]).parts
        for i in range(1, len(parts)):
            source_prefixes[item["source"]].add("/".join(parts[:i]))
    return content_to_meta, path_map, source_prefixes


def iter_markdown_files(root: Path):
    for base in [root, root / "docs", root / "content"]:
        if not base.exists():
            continue
        if base == root:
            yield from sorted(root.glob("*.md"))
        else:
            yield from sorted(base.rglob("*.md"))


def strip_url(raw: str) -> str:
    url = raw.strip().strip("<>")
    if " " in url and not url.startswith("./"):
        # Markdown titles in links are not used in this repository; keep first token.
        url = url.split()[0]
    return unquote(url)


def is_skipped(url: str) -> bool:
    lowered = url.lower()
    return (
        not url
        or lowered.startswith(("http://", "https://", "mailto:", "tel:", "javascript:"))
        or lowered.startswith("data:")
    )


def resolve_original_target(source_path: str, target: str) -> str:
    base = PurePosixPath(source_path).parent
    return str((base / PurePosixPath(target.strip("./") or source_path)).as_posix()).lstrip("./")


def source_target_resolvable(source: str, source_path: str, target: str, path_map: dict, source_prefixes: dict) -> bool:
    original = resolve_original_target(source_path, target)
    if original in path_map.get(source, {}):
        return True
    stripped = original.rstrip("/")
    return stripped in source_prefixes.get(source, set())


def validate(root: Path, strict_content: bool = False) -> tuple[int, dict[str, int], list[str]]:
    content_to_meta, path_map, source_prefixes = load_state(root)
    failures: list[str] = []
    stats = {"checked": 0, "direct-ok": 0, "moved-but-resolvable": 0, "external-skipped": 0, "warnings": 0, "failures": 0}

    for md in iter_markdown_files(root):
        rel_md = md.relative_to(root).as_posix()
        in_code = False
        lines = md.read_text(encoding="utf-8", errors="ignore").splitlines()
        meta = content_to_meta.get(rel_md)
        for lineno, line in enumerate(lines, 1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_code = not in_code
                continue
            if in_code:
                continue
            for regex in (LINK_RE, IMAGE_RE):
                for match in regex.finditer(line):
                    raw = match.group(1)
                    url = strip_url(raw)
                    if is_skipped(url):
                        stats["external-skipped"] += 1
                        continue
                    path_part = url.split("#", 1)[0]
                    if not path_part:
                        continue
                    stats["checked"] += 1
                    direct_target = (md.parent / path_part).resolve()
                    if direct_target.exists():
                        stats["direct-ok"] += 1
                        continue
                    if meta and source_target_resolvable(meta["source"], meta["source_path"], path_part, path_map, source_prefixes):
                        stats["moved-but-resolvable"] += 1
                        continue
                    message = f"{rel_md}:{lineno}: missing local target `{url}`"
                    if meta and not strict_content:
                        stats["warnings"] += 1
                    else:
                        stats["failures"] += 1
                        failures.append(message)
    return (0 if not failures else 1), stats, failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict-content", action="store_true", help="Fail on unresolved links inside migrated content files too")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    code, stats, failures = validate(root, strict_content=args.strict_content)
    print(
        "Markdown links OK: "
        f"checked={stats['checked']} direct-ok={stats['direct-ok']} "
        f"moved-but-resolvable={stats['moved-but-resolvable']} "
        f"warnings={stats['warnings']} failures={stats['failures']}"
    )
    if failures:
        for failure in failures[:100]:
            print("ERROR:", failure, file=sys.stderr)
        if len(failures) > 100:
            print(f"... {len(failures)-100} more failures", file=sys.stderr)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
