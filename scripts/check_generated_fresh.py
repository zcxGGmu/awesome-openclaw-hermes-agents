#!/usr/bin/env python
"""Ensure generated files are fresh relative to their source scripts/data."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

COMMANDS = [
    ["python", "scripts/build_catalog.py"],
    ["python", "scripts/build_indexes.py"],
    ["python", "scripts/update_readme_stats.py"],
]
GENERATED_PATHS = [
    "README.md",
    "CATALOG.md",
    "data/catalog.json",
    "docs/indexes",
]


def run(cmd: list[str], root: Path) -> None:
    result = subprocess.run(cmd, cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(result.stdout, end="")
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    for cmd in COMMANDS:
        run(cmd, root)
    diff = subprocess.run(["git", "diff", "--exit-code", "--", *GENERATED_PATHS], cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if diff.returncode != 0:
        print("Generated files are stale. Re-run generation scripts and commit the diff.", file=sys.stderr)
        print(diff.stdout)
        return diff.returncode
    print("Generated files fresh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
