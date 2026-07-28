#!/usr/bin/env python
"""Build split human-readable indexes from data/catalog.json and data/content-manifest.json."""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

TYPE_FILES = {
    "usecase": ("use-cases.md", "Use Cases"),
    "agent-template": ("agent-templates.md", "Agent Templates"),
    "skill": ("skills.md", "Skills"),
    "config": ("configs.md", "Configs"),
    "demo": ("demos.md", "Demos"),
    "playbook": ("playbooks.md", "Playbooks"),
    "resource": ("resources.md", "Ecosystem Resources"),
}

TASKS = [
    ("Build a Chinese platform automation demo", [
        "content/10-use-cases/openclaw-cn/",
        "content/20-agent-templates/openclaw/",
        "content/40-configs/openclaw/",
    ]),
    ("Build a Hermes deployment or workflow article", [
        "content/10-use-cases/hermes-agent/",
        "content/50-demos-and-playbooks/hermes-agent/",
        "content/00-ecosystem-guides/hermes-agent/",
    ]),
    ("Create a reusable OpenClaw SOUL agent", [
        "content/20-agent-templates/openclaw/",
        "content/30-skills/openclaw/",
        "content/40-configs/openclaw/",
    ]),
    ("Research the full Hermes/OpenClaw ecosystem", [
        "content/00-ecosystem-guides/",
        "CATALOG.md",
        "SOURCES.md",
    ]),
    ("Operate, verify, or demo workflows", [
        "content/50-demos-and-playbooks/",
        "docs/runbooks/rebuild-catalog.md",
        "docs/runbooks/validate-links.md",
    ]),
]


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def rel_link(path: str, from_dir: str = "docs/indexes") -> str:
    # Markdown file is under docs/indexes, so repository-root paths need ../../.
    if path.startswith("http://") or path.startswith("https://"):
        return path
    return "../../" + path.rstrip("/") + ("/" if path.endswith("/") else "")


def md_table_row(values: list[str]) -> str:
    return "| " + " | ".join(v.replace("\n", " ") for v in values) + " |"


def entry_table(entries: list[dict]) -> list[str]:
    lines = [
        "| Title | Category | Source | Path |",
        "|---|---|---|---|",
    ]
    for e in sorted(entries, key=lambda x: (x.get("category", ""), x.get("title", ""))):
        lines.append(md_table_row([
            f"[{e['title']}]({rel_link(e['url'])})",
            e.get("category", ""),
            e.get("source", ""),
            f"`{e['url']}`",
        ]))
    return lines


def build_type_indexes(index_dir: Path, catalog: dict) -> None:
    entries_by_type = defaultdict(list)
    for e in catalog["entries"]:
        entries_by_type[e["type"]].append(e)

    for typ, (filename, title) in TYPE_FILES.items():
        entries = entries_by_type.get(typ, [])
        lines = [
            f"# {title}",
            "",
            f"Generated from `data/catalog.json`. Total entries: **{len(entries)}**.",
            "",
        ]
        grouped = defaultdict(list)
        for e in entries:
            grouped[e.get("category", "uncategorized")].append(e)
        for category, items in sorted(grouped.items(), key=lambda kv: kv[0].lower()):
            lines.extend([f"## {category}", ""])
            lines.extend(entry_table(items))
            lines.append("")
        (index_dir / filename).write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def build_by_source(index_dir: Path, catalog: dict, manifest: dict) -> None:
    source_counts = Counter(e["source"] for e in catalog["entries"])
    files_by_source = defaultdict(list)
    for f in manifest["files"]:
        files_by_source[f["source"]].append(f)

    lines = [
        "# By Source",
        "",
        "Find where each upstream repository now lives inside the semantic `content/` library.",
        "",
        "| Source | Files | Catalog Entries | Snapshot | License | Primary Locations |",
        "|---|---:|---:|---|---|---|",
    ]
    for source in manifest["sources"]:
        files = files_by_source[source["source"]]
        prefixes = sorted({"/".join(Path(f["content_path"]).parts[:3]) for f in files})
        locations = "<br>".join(f"[`{p}/`]({rel_link(p + '/')})" for p in prefixes)
        lines.append(md_table_row([
            f"[{source['repo']}]({source['url']})",
            str(source["file_count"]),
            str(source_counts[source["source"]]),
            f"`{source['commit'][:12]}`",
            source["license"],
            locations,
        ]))

    lines.append("")
    for source in manifest["sources"]:
        files = files_by_source[source["source"]]
        lines.extend([
            f"## {source['repo']}",
            "",
            f"- Upstream: {source['url']}",
            f"- Snapshot: `{source['commit']}`",
            f"- License: {source['license']}",
            f"- Files reorganized: {source['file_count']}",
            f"- Catalog entries: {source_counts[source['source']]}",
            "",
            "### Key locations",
            "",
        ])
        prefixes = sorted({"/".join(Path(f["content_path"]).parts[:3]) for f in files})
        for p in prefixes:
            lines.append(f"- [`{p}/`]({rel_link(p + '/')})")
        lines.extend(["", "### Representative files", ""])
        important = [f for f in files if Path(f["source_path"]).name in {"README.md", "LICENSE", "SECURITY.md", "AGENTS.md", "agents.json"}]
        for f in important[:20]:
            lines.append(f"- `{f['source_path']}` → [`{f['content_path']}`]({rel_link(f['content_path'])})")
        lines.append("")
    (index_dir / "by-source.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def build_by_content_type(index_dir: Path, catalog: dict) -> None:
    counts = catalog["counts"]["by_type"]
    lines = [
        "# By Content Type",
        "",
        "| Type | Entries | Index |",
        "|---|---:|---|",
    ]
    for typ, (filename, title) in TYPE_FILES.items():
        lines.append(md_table_row([title, str(counts.get(typ, 0)), f"[{filename}]({filename})"]))
    (index_dir / "by-content-type.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def build_by_agent_domain(index_dir: Path, catalog: dict) -> None:
    agents = [e for e in catalog["entries"] if e["type"] == "agent-template"]
    grouped = defaultdict(list)
    for e in agents:
        grouped[e.get("category", "uncategorized")].append(e)
    lines = ["# By Agent Domain", "", f"Total agent templates: **{len(agents)}**.", ""]
    for category, items in sorted(grouped.items(), key=lambda kv: kv[0].lower()):
        lines.extend([f"## {category}", ""])
        lines.extend(entry_table(items))
        lines.append("")
    (index_dir / "by-agent-domain.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def build_by_task(index_dir: Path) -> None:
    lines = [
        "# By Task",
        "",
        "Start from what you want to accomplish, then follow the path into the semantic content library.",
        "",
        "| Task | Recommended path |",
        "|---|---|",
    ]
    for task, paths in TASKS:
        path_text = " → ".join(f"[`{p}`]({rel_link(p)})" for p in paths)
        lines.append(md_table_row([task, path_text]))
    (index_dir / "by-task.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def build_index_readme(index_dir: Path, catalog: dict) -> None:
    lines = [
        "# Indexes",
        "",
        "Generated navigation indexes for the semantic content library.",
        "",
        "| View | Purpose |",
        "|---|---|",
        "| [By Source](by-source.md) | Find where an upstream repository's content lives now. |",
        "| [By Task](by-task.md) | Start from a builder goal. |",
        "| [By Content Type](by-content-type.md) | Browse use cases, templates, skills, configs, demos, playbooks, and resources. |",
        "| [By Agent Domain](by-agent-domain.md) | Browse OpenClaw templates by domain. |",
        "| [Use Cases](use-cases.md) | Real Hermes/OpenClaw workflows. |",
        "| [Agent Templates](agent-templates.md) | SOUL templates. |",
        "| [Skills](skills.md) | Reusable skill examples. |",
        "| [Configs](configs.md) | Runtime/model/provider configs. |",
        "| [Demos](demos.md) | Runnable demos. |",
        "| [Playbooks](playbooks.md) | Operational and verification playbooks. |",
        "| [Resources](resources.md) | Ecosystem links and guide resources. |",
        "",
        f"Total catalog entries: **{catalog['counts']['total']}**.",
    ]
    (index_dir / "README.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    catalog = read_json(root / "data" / "catalog.json")
    manifest = read_json(root / "data" / "content-manifest.json")
    index_dir = root / "docs" / "indexes"
    index_dir.mkdir(parents=True, exist_ok=True)
    build_index_readme(index_dir, catalog)
    build_by_source(index_dir, catalog, manifest)
    build_by_content_type(index_dir, catalog)
    build_by_agent_domain(index_dir, catalog)
    build_by_task(index_dir)
    build_type_indexes(index_dir, catalog)
    print(f"Indexes OK: wrote {len(list(index_dir.glob('*.md')))} files to {index_dir.relative_to(root).as_posix()}")


if __name__ == "__main__":
    main()
