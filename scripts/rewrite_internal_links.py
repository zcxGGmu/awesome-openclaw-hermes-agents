#!/usr/bin/env python
"""Rewrite moved local links in migrated content using data/path-map.json.

Default mode is dry-run. Use --write to modify files.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from validate_markdown_links import LINK_RE, IMAGE_RE, is_skipped, load_state, resolve_original_target, strip_url


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    content_to_meta, path_map, _source_prefixes = load_state(root)
    changes = []
    for rel, meta in content_to_meta.items():
        md = root / rel
        if md.suffix.lower() != ".md":
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        new_text = text
        for regex in (LINK_RE, IMAGE_RE):
            for match in list(regex.finditer(text)):
                raw = match.group(1)
                url = strip_url(raw)
                if is_skipped(url) or not url.split("#", 1)[0]:
                    continue
                path_part, *anchor = url.split("#", 1)
                if (md.parent / path_part).exists():
                    continue
                original = resolve_original_target(meta["source_path"], path_part)
                moved = path_map.get(meta["source"], {}).get(original)
                if not moved:
                    continue
                target = Path(root / moved)
                rel_target = target.relative_to(md.parent).as_posix()
                if anchor:
                    rel_target += "#" + anchor[0]
                new_text = new_text.replace(f"]({raw})", f"]({rel_target})")
                changes.append((rel, raw, rel_target))
        if args.write and new_text != text:
            md.write_text(new_text, encoding="utf-8")
    for rel, old, new in changes[:200]:
        print(f"{rel}: {old} -> {new}")
    if len(changes) > 200:
        print(f"... {len(changes)-200} more changes")
    print(f"Link rewrite {'applied' if args.write else 'dry-run'}: {len(changes)} replacements")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
