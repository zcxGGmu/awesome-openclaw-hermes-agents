#!/usr/bin/env python
"""Build a local-first catalog from the migrated collections.

The repository contains complete copies of the upstream projects under
`collections/`. This script creates a generated navigation layer over those
local copies while keeping upstream attribution in metadata.

Usage:
    python scripts/build_catalog.py
    python scripts/build_catalog.py --sources-dir collections
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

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


BADGE_OR_DECORATIVE_HOSTS = {"awesome.re", "img.shields.io", "shields.io"}
NOISY_TITLES = {"awesome", "license", "stars", "prs welcome", "validate", "last update", "用例数量", "中文", "新手友好"}
README_FILES = ["README.md", "INDEX.md", "USE-CASES.md", "AGENTS.md", "CONCEPT-MAPPING.md"]


def repo_commit(path: Path) -> str:
    meta_path = path / ".upstream.json"
    if meta_path.exists():
        try:
            return json.loads(meta_path.read_text(encoding="utf-8"))["commit"]
        except Exception:
            pass
    try:
        return subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    except Exception:
        return "UNKNOWN"


def clean_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def strip_tracking(url: str) -> str:
    try:
        parsed = urlparse(url)
        query = [(k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True) if not k.lower().startswith("utm_")]
        return urlunparse(parsed._replace(query=urlencode(query, doseq=True)))
    except Exception:
        return url


def is_http_url(url: str) -> bool:
    return url.startswith("http://") or url.startswith("https://")


def should_skip_link(title: str, url: str) -> bool:
    title_key = clean_ws(re.sub(r"[*_`]+", "", title)).lower()
    parsed = urlparse(url if is_http_url(url) else "https://local/" + url.lstrip("/"))
    if parsed.netloc in BADGE_OR_DECORATIVE_HOSTS:
        return True
    if title_key in NOISY_TITLES:
        return True
    if url.startswith("#") or url.startswith("mailto:"):
        return True
    if title_key.startswith("!["):
        return True
    return False


def local_url(source: dict, rel: str, anchor: str = "") -> str:
    rel = rel.strip("/") or "README.md"
    return f"collections/{source['local']}/{rel}{anchor}"


def upstream_blob_url(source: dict, commit: str, rel: str, anchor: str = "") -> str:
    rel = rel.strip("/") or "README.md"
    return f"{source['url']}/blob/{commit}/{rel}{anchor}"


def resolve_url(raw_url: str, source_path: Path, source: dict, commit: str, md_rel: str) -> tuple[str, str | None]:
    """Return (catalog_url, upstream_url).

    External links stay external. Links to files that exist inside a migrated
    collection are redirected to collections/. If an upstream README contains a
    relative link that is not present in the migrated tree, keep the upstream
    GitHub URL instead of creating a broken local link.
    """
    url = raw_url.strip()
    if is_http_url(url):
        return strip_tracking(url), None
    if url.startswith("#"):
        return local_url(source, md_rel, url), upstream_blob_url(source, commit, md_rel, url)
    anchor = ""
    if "#" in url:
        url, anchor = url.split("#", 1)
        anchor = "#" + anchor
    base_dir = PurePosixPath(md_rel).parent
    path = PurePosixPath(url.strip("./") or md_rel)
    rel = str((base_dir / path).as_posix()).lstrip("./")
    if (source_path / rel).exists():
        return local_url(source, rel, anchor), upstream_blob_url(source, commit, rel, anchor)
    return upstream_blob_url(source, commit, rel, anchor), None


def link_entries_from_markdown(source_path: Path, md_path: Path, source: dict, commit: str) -> list[dict]:
    entries = []
    headings: list[tuple[int, str]] = []
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    md_rel = md_path.relative_to(source_path).as_posix()
    for lineno, line in enumerate(text.splitlines(), 1):
        heading_match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if heading_match:
            level = len(heading_match.group(1))
            title = clean_ws(re.sub(r"[#`*_]+", "", heading_match.group(2)))
            headings = [(lvl, h) for lvl, h in headings if lvl < level]
            headings.append((level, title))
            continue
        if "](" not in line:
            continue
        category = " > ".join(h for lvl, h in headings[1:]) or "General"
        for match in re.finditer(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", line):
            title, raw_url = clean_ws(match.group(1)), match.group(2).strip()
            if should_skip_link(title, raw_url):
                continue
            url, upstream_url = resolve_url(raw_url, source_path, source, commit, md_rel)
            cleaned = re.sub(r"!?\[[^\]]+\]\([^)]+\)", "", line)
            cleaned = re.sub(r"^[\s>*\-+|]+", "", cleaned)
            desc = clean_ws(cleaned.strip(" -–—|"))
            if desc == title:
                desc = ""
            entry = {
                "type": "resource",
                "title": title,
                "url": url,
                "source": source["key"],
                "source_name": source["name"],
                "category": category,
                "language": source["language"],
                "description": desc[:240],
                "source_file": md_rel,
                "source_line": lineno,
            }
            if upstream_url:
                entry["upstream_url"] = upstream_url
            entries.append(entry)
    return entries


def first_heading_and_summary(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    title = path.stem.replace("-", " ").title()
    summary = ""
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("#"):
            title = clean_ws(re.sub(r"^#+\s*", "", s))
            continue
        if not summary and not s.startswith(("-", "|", "`", "!")):
            summary = clean_ws(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s))[:240]
            break
    return title, summary


def file_entries(source_path: Path, source: dict, commit: str) -> list[dict]:
    entries = []
    for rel_root, typ in [("usecases", "usecase"), ("skills", "skill"), ("configs", "config"), ("demos", "demo")]:
        root = source_path / rel_root
        if not root.exists():
            continue
        for path in sorted(root.rglob("*.md")):
            rel = path.relative_to(source_path).as_posix()
            if path.name.lower().endswith("verification.md"):
                continue
            title, summary = first_heading_and_summary(path)
            parts = Path(rel).parts
            category = parts[1] if len(parts) > 2 else rel_root
            entries.append({
                "type": typ,
                "title": title,
                "url": local_url(source, rel),
                "upstream_url": upstream_blob_url(source, commit, rel),
                "source": source["key"],
                "source_name": source["name"],
                "category": category,
                "language": source["language"],
                "description": summary,
                "source_file": rel,
                "source_line": 1,
            })
    return entries


def agents_json_entries(source_path: Path, source: dict, commit: str) -> list[dict]:
    path = source_path / "agents.json"
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = []
    for agent in data.get("agents", []):
        rel = agent.get("path", "")
        if not rel:
            continue
        title = agent.get("name") or agent.get("id") or rel
        desc = agent.get("role") or "OpenClaw SOUL agent template."
        parts = Path(rel).parts
        category = agent.get("category") or (parts[1] if len(parts) > 1 else "agents")
        entries.append({
            "type": "agent-template",
            "title": clean_ws(title),
            "url": local_url(source, rel),
            "upstream_url": upstream_blob_url(source, commit, rel),
            "source": source["key"],
            "source_name": source["name"],
            "category": category,
            "language": source["language"],
            "description": clean_ws(desc)[:240],
            "source_file": "agents.json",
            "source_line": 1,
        })
    return entries


def normalize_key(entry: dict) -> str:
    url = strip_tracking(entry.get("upstream_url") or entry["url"])
    parsed = urlparse(url)
    return urlunparse(parsed._replace(fragment="")).rstrip("/").lower()


def collect(sources_dir: Path) -> tuple[list[dict], list[dict]]:
    entries = []
    source_meta = []
    for source in SOURCES:
        source_path = sources_dir / source["local"]
        if not source_path.exists():
            raise FileNotFoundError(f"Missing migrated collection: {source_path}")
        commit = repo_commit(source_path)
        meta = dict(source)
        meta["commit"] = commit
        meta["local_path"] = f"collections/{source['local']}"
        source_meta.append(meta)
        for rel in README_FILES:
            md = source_path / rel
            if md.exists():
                entries.extend(link_entries_from_markdown(source_path, md, source, commit))
        entries.extend(file_entries(source_path, source, commit))
        entries.extend(agents_json_entries(source_path, source, commit))

    type_priority = {"agent-template": 0, "usecase": 1, "skill": 1, "config": 2, "demo": 2, "resource": 9}
    by_key = {}
    order = []
    for entry in entries:
        key = normalize_key(entry)
        current = by_key.get(key)
        if current is None:
            by_key[key] = entry
            order.append(key)
            continue
        if type_priority.get(entry["type"], 5) < type_priority.get(current["type"], 5):
            if not entry.get("description") and current.get("description"):
                entry["description"] = current["description"]
            by_key[key] = entry
    deduped = []
    for key in order:
        entry = by_key[key]
        entry["id"] = f"{entry['source']}:{len(deduped)+1:04d}"
        deduped.append(entry)
    return deduped, source_meta


def write_catalog_md(entries: list[dict], source_meta: list[dict], out_path: Path) -> None:
    counts = Counter(e["type"] for e in entries)
    source_counts = Counter(e["source"] for e in entries)
    lines = [
        "# Catalog",
        "",
        "Generated local navigation catalog for the migrated Hermes/OpenClaw collections in this repository.",
        "",
        "## Summary",
        "",
        f"- Total entries: **{len(entries)}**",
    ]
    for typ, count in sorted(counts.items()):
        lines.append(f"- {typ}: **{count}**")
    lines.extend(["", "## Source Coverage", "", "| Source | Local Copy | Entries | Upstream Snapshot | License |", "|---|---|---:|---|---|"])
    for meta in source_meta:
        short = meta["commit"][:12]
        lines.append(f"| [{meta['name']}]({meta['url']}) | [{meta['local_path']}]({meta['local_path']}/) | {source_counts[meta['key']]} | `{short}` | {meta['license']} |")
    lines.append("")

    type_order = ["usecase", "agent-template", "skill", "config", "demo", "resource"]
    type_labels = {"usecase": "Use Cases", "agent-template": "Agent Templates", "skill": "Skills", "config": "Configs", "demo": "Demos", "resource": "Ecosystem Resources"}
    by_type = defaultdict(list)
    for e in entries:
        by_type[e["type"]].append(e)

    for typ in type_order:
        if typ not in by_type:
            continue
        heading = type_labels.get(typ, typ.replace("-", " ").title())
        lines.append(f"<a id=\"{typ}\"></a>")
        lines.append(f"\n## {heading}")
        lines.append("")
        groups = defaultdict(list)
        for e in sorted(by_type[typ], key=lambda x: (x["source"], x["category"].lower(), x["title"].lower())):
            groups[(e["source_name"], e["category"])].append(e)
        for (source_name, category), items in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1].lower())):
            lines.append(f"### {source_name} — {category}")
            lines.append("")
            for e in items:
                desc_text = clean_ws(e.get("description", ""))
                desc = f" — {desc_text}" if desc_text else ""
                lines.append(f"- [{e['title']}]({e['url']}){desc}")
            lines.append("")
    out_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sources-dir", default="collections", help="Directory containing migrated upstream project copies")
    parser.add_argument("--root", default=".", help="Target repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    sources_dir = (root / args.sources_dir).resolve()
    entries, source_meta = collect(sources_dir)
    payload = {
        "schema_version": 2,
        "generated_by": "scripts/build_catalog.py",
        "link_mode": "local-first",
        "sources": source_meta,
        "counts": {
            "total": len(entries),
            "by_type": dict(Counter(e["type"] for e in entries)),
            "by_source": dict(Counter(e["source"] for e in entries)),
        },
        "entries": entries,
    }
    data_dir = root / "data"
    data_dir.mkdir(exist_ok=True)
    (data_dir / "catalog.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_catalog_md(entries, source_meta, root / "CATALOG.md")
    print(json.dumps(payload["counts"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
