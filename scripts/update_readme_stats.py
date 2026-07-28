#!/usr/bin/env python
"""Refresh README statistics from generated manifest and catalog data."""
from __future__ import annotations

import json
import re
from pathlib import Path


def replace(pattern: str, repl: str, text: str) -> str:
    new, count = re.subn(pattern, repl, text)
    if count == 0:
        raise RuntimeError(f"README stats pattern not found: {pattern}")
    return new


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    readme_path = root / "README.md"
    catalog = json.loads((root / "data" / "catalog.json").read_text(encoding="utf-8"))
    manifest = json.loads((root / "data" / "content-manifest.json").read_text(encoding="utf-8"))
    by_type = catalog["counts"]["by_type"]
    by_source = catalog["counts"]["by_source"]
    total = catalog["counts"]["total"]
    files = len(manifest["files"])
    readme = readme_path.read_text(encoding="utf-8")

    replacements = [
        (r"semantic_content-\d+_files", f"semantic_content-{files}_files"),
        (r"catalog-\d+_entries", f"catalog-{total}_entries"),
        (r"agent_templates-\d+", f"agent_templates-{by_type.get('agent-template', 0)}"),
        (r"use_cases-\d+", f"use_cases-{by_type.get('usecase', 0)}"),
        (r"\| \*\*The big searchable list\*\* \| \[`CATALOG\.md`\]\(CATALOG\.md\) \| \d+ generated entries with local paths\. \|", f"| **The big searchable list** | [`CATALOG.md`](CATALOG.md) | {total} generated entries with local paths. |"),
        (r"\| 🧭 \| \*\*Ecosystem Guides\*\* \| \d+ resources \|", f"| 🧭 | **Ecosystem Guides** | {by_type.get('resource', 0)} resources |"),
        (r"\| ⚡ \| \*\*Use Cases\*\* \| \d+ workflows \|", f"| ⚡ | **Use Cases** | {by_type.get('usecase', 0)} workflows |"),
        (r"\| 🤖 \| \*\*Agent Templates\*\* \| \d+ templates \|", f"| 🤖 | **Agent Templates** | {by_type.get('agent-template', 0)} templates |"),
        (r"\| 🧩 \| \*\*Skills\*\* \| \d+ entries \|", f"| 🧩 | **Skills** | {by_type.get('skill', 0)} entries |"),
        (r"\| 🛠️ \| \*\*Configs\*\* \| \d+ examples \|", f"| 🛠️ | **Configs** | {by_type.get('config', 0)} examples |"),
        (r"\| 🚀 \| \*\*Demos & Playbooks\*\* \| \d+ items \|", f"| 🚀 | **Demos & Playbooks** | {by_type.get('demo', 0) + by_type.get('playbook', 0)} items |"),
        (r"\| 🔎 \| \*\*Traceability\*\* \| \d+ files \|", f"| 🔎 | **Traceability** | {files} files |"),
    ]
    for pattern, repl in replacements:
        readme = replace(pattern, repl, readme)

    # Rewrite source coverage rows deterministically.
    for source in manifest["sources"]:
        row_pattern = r"\| \[" + re.escape(source["name"]) + r"\]\(" + re.escape(source["url"]) + r"\) \| \d+ \| \d+ \| `[^`]+` \| [^|]+ \|"
        row = f"| [{source['name']}]({source['url']}) | {source['file_count']} | {by_source.get(source['source'], 0)} | `{source['commit'][:12]}` | {source['license']} |"
        readme = replace(row_pattern, row, readme)

    readme_path.write_text(readme, encoding="utf-8")
    print("README stats OK")


if __name__ == "__main__":
    main()
