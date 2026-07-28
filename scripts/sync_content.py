#!/usr/bin/env python
"""Synchronize upstream repositories into a semantic content/ structure.

Unlike a raw migration, this organizes files by how readers use the project:

- content/00-ecosystem-guides/
- content/10-use-cases/
- content/20-agent-templates/
- content/30-skills/
- content/40-configs/
- content/50-demos-and-playbooks/

Usage:
    python scripts/sync_content.py --sources-dir ../_awesome_sources
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

SOURCES = [
    {
        "key": "awesome-hermes-usecases",
        "name": "Awesome Hermes Agent Use Cases",
        "repo": "aliaihub/awesome-hermes-usecases",
        "url": "https://github.com/aliaihub/awesome-hermes-usecases",
        "local": "awesome-hermes-usecases",
        "language": "English",
        "license": "MIT",
        "scope": "Hermes real-world use cases, runnable demos, deployment patterns, operations, security, research and training.",
    },
    {
        "key": "awesome-openclaw-usecases-zh",
        "name": "Awesome OpenClaw Use Cases ZH",
        "repo": "AlexAnys/awesome-openclaw-usecases-zh",
        "url": "https://github.com/AlexAnys/awesome-openclaw-usecases-zh",
        "local": "awesome-openclaw-usecases-zh",
        "language": "Chinese",
        "license": "MIT",
        "scope": "Chinese OpenClaw use cases, China-specific platforms, local productivity workflows and beginner-friendly guidance.",
    },
    {
        "key": "awesome-openclaw-agents",
        "name": "Awesome OpenClaw Agents",
        "repo": "mergisi/awesome-openclaw-agents",
        "url": "https://github.com/mergisi/awesome-openclaw-agents",
        "local": "awesome-openclaw-agents",
        "language": "English",
        "license": "MIT",
        "scope": "OpenClaw agent templates, SOUL files, skills, configs, quickstarts, use cases, MCP servers and integrations.",
    },
    {
        "key": "awesome-hermes-agent",
        "name": "Awesome Hermes Agent",
        "repo": "0xNyk/awesome-hermes-agent",
        "url": "https://github.com/0xNyk/awesome-hermes-agent",
        "local": "awesome-hermes-agent",
        "language": "English",
        "license": "CC BY 4.0",
        "scope": "Hermes ecosystem resources, skills, plugins, memory providers, tools, integrations, guides and playbooks.",
    },
]


RUNTIME_EXCLUDES = {".git", "__pycache__", ".pytest_cache", ".mypy_cache"}
CONTENT_ROOT = "content"


def ignored_file(path: Path) -> bool:
    return any(part in RUNTIME_EXCLUDES for part in path.parts) or path.name.endswith((".pyc", ".pyo"))


def git_commit(path: Path) -> str:
    return subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()


def semantic_target(source_key: str, rel: str) -> str:
    """Map an upstream-relative path into the project semantic hierarchy."""
    p = PurePosixPath(rel)
    parts = p.parts

    if source_key == "awesome-hermes-usecases":
        if parts and parts[0] == "usecases":
            return str(PurePosixPath(CONTENT_ROOT, "10-use-cases", "hermes-agent", *parts[1:]))
        if parts and parts[0] == "demos":
            return str(PurePosixPath(CONTENT_ROOT, "50-demos-and-playbooks", "hermes-agent", "demos", *parts[1:]))
        if parts and parts[0] in {"docs", "scripts", "research"}:
            return str(PurePosixPath(CONTENT_ROOT, "50-demos-and-playbooks", "hermes-agent", *parts))
        return str(PurePosixPath(CONTENT_ROOT, "00-ecosystem-guides", "hermes-usecases", *parts))

    if source_key == "awesome-openclaw-usecases-zh":
        if parts and parts[0] == "usecases":
            return str(PurePosixPath(CONTENT_ROOT, "10-use-cases", "openclaw-cn", *parts[1:]))
        return str(PurePosixPath(CONTENT_ROOT, "00-ecosystem-guides", "openclaw-usecases-cn", *parts))

    if source_key == "awesome-openclaw-agents":
        if parts and parts[0] == "agents":
            return str(PurePosixPath(CONTENT_ROOT, "20-agent-templates", "openclaw", *parts[1:]))
        if rel == "agents.json":
            return str(PurePosixPath(CONTENT_ROOT, "20-agent-templates", "openclaw", "agents.json"))
        if parts and parts[0] == "skills":
            return str(PurePosixPath(CONTENT_ROOT, "30-skills", "openclaw", *parts[1:]))
        if parts and parts[0] == "configs":
            return str(PurePosixPath(CONTENT_ROOT, "40-configs", "openclaw", *parts[1:]))
        if parts and parts[0] in {"quickstart", "memory-wiki"}:
            return str(PurePosixPath(CONTENT_ROOT, "50-demos-and-playbooks", "openclaw", *parts))
        return str(PurePosixPath(CONTENT_ROOT, "00-ecosystem-guides", "openclaw-agents", *parts))

    if source_key == "awesome-hermes-agent":
        return str(PurePosixPath(CONTENT_ROOT, "00-ecosystem-guides", "hermes-agent", *parts))

    raise KeyError(source_key)


def file_stats(entries: list[dict]) -> tuple[int, int, list[tuple[str, int]], list[str]]:
    ext_counts = Counter()
    samples = []
    total_bytes = 0
    for item in entries:
        ext = Path(item["source_path"]).suffix.lower() or "[no-ext]"
        ext_counts[ext] += 1
        total_bytes += item["bytes"]
        if len(samples) < 25:
            samples.append(item["content_path"])
    return len(entries), total_bytes, ext_counts.most_common(12), samples


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sources-dir", default="../_awesome_sources")
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    sources_dir = (root / args.sources_dir).resolve()
    content_dir = root / CONTENT_ROOT
    if content_dir.exists():
        shutil.rmtree(content_dir)
    content_dir.mkdir(parents=True)

    path_map: dict[str, dict[str, str]] = defaultdict(dict)
    all_entries: list[dict] = []
    source_manifest = []

    for source in SOURCES:
        src_root = sources_dir / source["local"]
        if not src_root.exists():
            raise FileNotFoundError(f"Missing source clone: {src_root}")
        commit = git_commit(src_root)
        source_entries = []
        for src_file in sorted(src_root.rglob("*")):
            if not src_file.is_file() or ignored_file(src_file.relative_to(src_root)):
                continue
            rel = src_file.relative_to(src_root).as_posix()
            target_rel = semantic_target(source["key"], rel)
            target = root / target_rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, target)
            size = src_file.stat().st_size
            entry = {
                "source": source["key"],
                "source_name": source["name"],
                "source_repo": source["repo"],
                "source_url": source["url"],
                "commit": commit,
                "license": source["license"],
                "language": source["language"],
                "source_path": rel,
                "content_path": target_rel,
                "bytes": size,
            }
            path_map[source["key"]][rel] = target_rel
            source_entries.append(entry)
            all_entries.append(entry)
        file_count, total_bytes, top_extensions, sample_files = file_stats(source_entries)
        source_manifest.append({
            "source": source["key"],
            "name": source["name"],
            "repo": source["repo"],
            "url": source["url"],
            "commit": commit,
            "license": source["license"],
            "language": source["language"],
            "scope": source["scope"],
            "file_count": file_count,
            "total_bytes": total_bytes,
            "top_extensions": top_extensions,
            "sample_files": sample_files,
        })
        print(f"{source['key']}: {file_count} files -> semantic content/, commit {commit[:12]}")

    # Small metadata file for humans browsing the semantic tree.
    (content_dir / "README.md").write_text("""# Content Library\n\nThis directory is organized by how users browse and reuse Hermes/OpenClaw material, not by original upstream repository. Source provenance is recorded in `../data/content-manifest.json` and `../data/path-map.json`.\n\n| Directory | Purpose |\n|---|---|\n| `00-ecosystem-guides/` | Project overviews, official/community resource maps, original contribution/security docs and assets. |\n| `10-use-cases/` | Hermes and OpenClaw real-world use cases. |\n| `20-agent-templates/` | OpenClaw SOUL agent templates and agent catalog data. |\n| `30-skills/` | Reusable skills and skill examples. |\n| `40-configs/` | Provider/model/runtime configuration examples. |\n| `50-demos-and-playbooks/` | Runnable demos, quickstarts, memory wiki templates, verification docs and operational playbooks. |\n""", encoding="utf-8")

    data_dir = root / "data"
    data_dir.mkdir(exist_ok=True)
    (data_dir / "path-map.json").write_text(json.dumps(path_map, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (data_dir / "content-manifest.json").write_text(json.dumps({"schema_version": 1, "sources": source_manifest, "files": all_entries}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Keep the old manifest filename as a compatibility alias, but with semantic paths.
    (data_dir / "migration-manifest.json").write_text(json.dumps({"schema_version": 2, "organization": "semantic-content", "sources": source_manifest, "files": all_entries}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"content manifest written: {data_dir / 'content-manifest.json'}")


if __name__ == "__main__":
    main()
