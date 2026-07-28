#!/usr/bin/env python
"""Synchronize full upstream repositories into collections/.

This performs the content migration step: it copies complete source trees from
local upstream clones, excluding only VCS/runtime metadata such as .git and
__pycache__. It also writes source attribution metadata and a manifest.

Usage:
    python scripts/sync_collections.py --sources-dir ../_awesome_sources
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from collections import Counter
from pathlib import Path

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
META_FILE = ".upstream.json"


def ignore(_dir: str, names: list[str]) -> set[str]:
    ignored = set()
    for name in names:
        if name in RUNTIME_EXCLUDES or name.endswith((".pyc", ".pyo")):
            ignored.add(name)
    return ignored


def git_commit(path: Path) -> str:
    return subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()


def file_stats(path: Path) -> tuple[int, int, list[tuple[str, int]], list[str]]:
    count = 0
    total_bytes = 0
    ext_counts = Counter()
    samples = []
    for item in sorted(path.rglob("*")):
        if not item.is_file() or item.name == META_FILE:
            continue
        rel = item.relative_to(path).as_posix()
        count += 1
        total_bytes += item.stat().st_size
        ext_counts[item.suffix.lower() or "[no-ext]"] += 1
        if len(samples) < 25:
            samples.append(rel)
    return count, total_bytes, ext_counts.most_common(12), samples


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sources-dir", default="../_awesome_sources")
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    sources_dir = (root / args.sources_dir).resolve()
    collections_dir = root / "collections"
    collections_dir.mkdir(exist_ok=True)
    manifest = []

    for source in SOURCES:
        src = sources_dir / source["local"]
        dst = collections_dir / source["local"]
        if not src.exists():
            raise FileNotFoundError(f"Missing source clone: {src}")
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst, ignore=ignore)
        commit = git_commit(src)
        meta = {
            "source": source["key"],
            "name": source["name"],
            "repo": source["repo"],
            "url": source["url"],
            "commit": commit,
            "license": source["license"],
            "language": source["language"],
        }
        (dst / META_FILE).write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        file_count, total_bytes, top_extensions, sample_files = file_stats(dst)
        item = dict(meta)
        item.update({
            "local_path": f"collections/{source['local']}",
            "file_count": file_count,
            "total_bytes": total_bytes,
            "top_extensions": top_extensions,
            "sample_files": sample_files,
        })
        manifest.append(item)
        print(f"{source['local']}: {file_count} files, {total_bytes} bytes, commit {commit[:12]}")

    data_dir = root / "data"
    data_dir.mkdir(exist_ok=True)
    (data_dir / "migration-manifest.json").write_text(json.dumps({"collections": manifest}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"manifest written: {data_dir / 'migration-manifest.json'}")


if __name__ == "__main__":
    main()
