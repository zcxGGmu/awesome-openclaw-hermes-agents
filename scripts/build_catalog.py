#!/usr/bin/env python
"""Build a semantic catalog from content/ and data/path-map.json."""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

SOURCES = [
    {
        "key": "awesome-hermes-usecases",
        "name": "Awesome Hermes Agent Use Cases",
        "repo": "aliaihub/awesome-hermes-usecases",
        "url": "https://github.com/aliaihub/awesome-hermes-usecases",
        "language": "English",
        "license": "MIT",
        "scope": "Hermes real-world use cases, runnable demos, deployment patterns, operations, security, research and training.",
    },
    {
        "key": "awesome-openclaw-usecases-zh",
        "name": "Awesome OpenClaw Use Cases ZH",
        "repo": "AlexAnys/awesome-openclaw-usecases-zh",
        "url": "https://github.com/AlexAnys/awesome-openclaw-usecases-zh",
        "language": "Chinese",
        "license": "MIT",
        "scope": "Chinese OpenClaw use cases, China-specific platforms, local productivity workflows and beginner-friendly guidance.",
    },
    {
        "key": "awesome-openclaw-agents",
        "name": "Awesome OpenClaw Agents",
        "repo": "mergisi/awesome-openclaw-agents",
        "url": "https://github.com/mergisi/awesome-openclaw-agents",
        "language": "English",
        "license": "MIT",
        "scope": "OpenClaw agent templates, SOUL files, skills, configs, quickstarts, use cases, MCP servers and integrations.",
    },
    {
        "key": "awesome-hermes-agent",
        "name": "Awesome Hermes Agent",
        "repo": "0xNyk/awesome-hermes-agent",
        "url": "https://github.com/0xNyk/awesome-hermes-agent",
        "language": "English",
        "license": "CC BY 4.0",
        "scope": "Hermes ecosystem resources, skills, plugins, memory providers, tools, integrations, guides and playbooks.",
    },
]


BADGE_OR_DECORATIVE_HOSTS = {"awesome.re", "img.shields.io", "shields.io"}
NOISY_TITLES = {"awesome", "license", "stars", "prs welcome", "validate", "last update", "用例数量", "中文", "新手友好"}
RESOURCE_DOCS = {"README.md", "INDEX.md", "USE-CASES.md", "AGENTS.md", "CONCEPT-MAPPING.md", "AGENT-GUIDE.md", "TROUBLESHOOTING.md", "SECURITY.md"}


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


def upstream_blob_url(source: dict, commit: str, rel: str, anchor: str = "") -> str:
    rel = rel.strip("/") or "README.md"
    return f"{source['url']}/blob/{commit}/{rel}{anchor}"


def should_skip_link(title: str, url: str) -> bool:
    title_key = clean_ws(re.sub(r"[*_`]+", "", title)).lower()
    parsed = urlparse(url if is_http_url(url) else "https://local/" + url.lstrip("/"))
    if parsed.netloc in BADGE_OR_DECORATIVE_HOSTS:
        return True
    if title_key in NOISY_TITLES:
        return True
    if url.startswith("mailto:"):
        return True
    if title_key.startswith("!["):
        return True
    return False


def load_state(root: Path):
    manifest = json.loads((root / "data" / "content-manifest.json").read_text(encoding="utf-8"))
    path_map = json.loads((root / "data" / "path-map.json").read_text(encoding="utf-8"))
    source_meta = {s["key"]: s for s in SOURCES}
    for s in manifest["sources"]:
        merged = dict(source_meta.get(s["source"], {}))
        merged.update(s)
        source_meta[s["source"]] = merged
    file_entries = manifest["files"]
    source_path_to_content = defaultdict(dict)
    content_path_to_file = {}
    for item in file_entries:
        source_path_to_content[item["source"]][item["source_path"]] = item["content_path"]
        content_path_to_file[item["content_path"]] = item
    return manifest, path_map, source_meta, source_path_to_content, content_path_to_file


def resolve_link(raw_url: str, source_key: str, source_rel: str, source_meta: dict, path_map: dict) -> tuple[str, str | None]:
    url = raw_url.strip()
    source = source_meta[source_key]
    commit = source["commit"]
    if is_http_url(url):
        return strip_tracking(url), None
    if url.startswith("#"):
        local = path_map[source_key].get(source_rel)
        if local:
            return f"{local}{url}", upstream_blob_url(source, commit, source_rel, url)
        return upstream_blob_url(source, commit, source_rel, url), None
    anchor = ""
    if "#" in url:
        url, anchor = url.split("#", 1)
        anchor = "#" + anchor
    base_dir = PurePosixPath(source_rel).parent
    target = str((base_dir / PurePosixPath(url.strip("./") or source_rel)).as_posix()).lstrip("./")
    local = path_map.get(source_key, {}).get(target)
    if local:
        return f"{local}{anchor}", upstream_blob_url(source, commit, target, anchor)
    return upstream_blob_url(source, commit, target, anchor), None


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


def add_file_entry(entries: list[dict], root: Path, item: dict, typ: str, category: str, source_meta: dict) -> None:
    path = root / item["content_path"]
    title, summary = first_heading_and_summary(path)
    source = source_meta[item["source"]]
    entries.append({
        "type": typ,
        "title": title,
        "url": item["content_path"],
        "upstream_url": upstream_blob_url(source, source["commit"], item["source_path"]),
        "source": item["source"],
        "source_name": source["name"],
        "category": category,
        "language": source["language"],
        "description": summary,
        "source_file": item["source_path"],
        "content_file": item["content_path"],
        "source_line": 1,
    })


def structured_entries(root: Path, manifest: dict, source_meta: dict, path_map: dict) -> list[dict]:
    entries: list[dict] = []
    for item in manifest["files"]:
        src = item["source"]
        rel = item["source_path"]
        content = item["content_path"]
        if not rel.lower().endswith(".md") or rel.lower().endswith("verification.md"):
            continue
        if src in {"awesome-hermes-usecases", "awesome-openclaw-usecases-zh"} and rel.startswith("usecases/"):
            category = "hermes-agent" if src == "awesome-hermes-usecases" else "openclaw-cn"
            add_file_entry(entries, root, item, "usecase", category, source_meta)
        elif src == "awesome-openclaw-agents" and rel.startswith("skills/"):
            parts = PurePosixPath(rel).parts
            category = parts[1] if len(parts) > 1 else "skills"
            add_file_entry(entries, root, item, "skill", category, source_meta)
        elif src == "awesome-openclaw-agents" and rel.startswith("configs/"):
            parts = PurePosixPath(rel).parts
            category = parts[1] if len(parts) > 1 else "configs"
            add_file_entry(entries, root, item, "config", category, source_meta)
        elif src == "awesome-hermes-usecases" and rel.startswith("demos/"):
            parts = PurePosixPath(rel).parts
            category = parts[1] if len(parts) > 1 else "demos"
            add_file_entry(entries, root, item, "demo", category, source_meta)
        elif (src == "awesome-openclaw-agents" and (rel.startswith("quickstart/") or rel.startswith("memory-wiki/"))) or (src == "awesome-hermes-usecases" and (rel.startswith("docs/") or rel.startswith("research/"))):
            parts = PurePosixPath(rel).parts
            category = parts[0] if parts else "playbook"
            add_file_entry(entries, root, item, "playbook", category, source_meta)

    agent_catalog = root / "content" / "20-agent-templates" / "openclaw" / "agents.json"
    if agent_catalog.exists():
        data = json.loads(agent_catalog.read_text(encoding="utf-8"))
        source = source_meta["awesome-openclaw-agents"]
        for agent in data.get("agents", []):
            rel = agent.get("path", "")
            if not rel:
                continue
            url = path_map["awesome-openclaw-agents"].get(rel)
            if not url:
                continue
            title = clean_ws(agent.get("name") or agent.get("id") or rel)
            desc = clean_ws(agent.get("role") or "OpenClaw SOUL agent template.")[:240]
            parts = PurePosixPath(rel).parts
            category = agent.get("category") or (parts[1] if len(parts) > 1 else "agents")
            entries.append({
                "type": "agent-template",
                "title": title,
                "url": url,
                "upstream_url": upstream_blob_url(source, source["commit"], rel),
                "source": "awesome-openclaw-agents",
                "source_name": source["name"],
                "category": category,
                "language": source["language"],
                "description": desc,
                "source_file": "agents.json",
                "content_file": "content/20-agent-templates/openclaw/agents.json",
                "source_line": 1,
            })
    return entries


def resource_entries(root: Path, manifest: dict, source_meta: dict, path_map: dict) -> list[dict]:
    entries: list[dict] = []
    for item in manifest["files"]:
        rel_name = PurePosixPath(item["source_path"]).name
        if rel_name not in RESOURCE_DOCS or not item["source_path"].lower().endswith(".md"):
            continue
        source_key = item["source"]
        md_path = root / item["content_path"]
        text = md_path.read_text(encoding="utf-8", errors="ignore")
        headings: list[tuple[int, str]] = []
        for lineno, line in enumerate(text.splitlines(), 1):
            heading_match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
            if heading_match:
                level = len(heading_match.group(1))
                heading_raw = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading_match.group(2))
                title = clean_ws(re.sub(r"[#`*_]+", "", heading_raw))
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
                url, upstream_url = resolve_link(raw_url, source_key, item["source_path"], source_meta, path_map)
                cleaned = re.sub(r"!?\[[^\]]+\]\([^)]+\)", "", line)
                cleaned = re.sub(r"^[\s>*\-+|]+", "", cleaned)
                desc = clean_ws(cleaned.strip(" -–—|"))
                if desc == title:
                    desc = ""
                source = source_meta[source_key]
                entry = {
                    "type": "resource",
                    "title": title,
                    "url": url,
                    "source": source_key,
                    "source_name": source["name"],
                    "category": category,
                    "language": source["language"],
                    "description": desc[:240],
                    "source_file": item["source_path"],
                    "content_file": item["content_path"],
                    "source_line": lineno,
                }
                if upstream_url:
                    entry["upstream_url"] = upstream_url
                entries.append(entry)
    return entries


def normalize_key(entry: dict) -> str:
    url = strip_tracking(entry.get("upstream_url") or entry["url"])
    parsed = urlparse(url)
    return urlunparse(parsed._replace(fragment="")).rstrip("/").lower()


def dedupe(entries: list[dict]) -> list[dict]:
    priority = {"agent-template": 0, "usecase": 1, "skill": 1, "config": 2, "demo": 2, "playbook": 2, "resource": 9}
    by_key = {}
    order = []
    for entry in entries:
        key = normalize_key(entry)
        current = by_key.get(key)
        if current is None:
            by_key[key] = entry
            order.append(key)
            continue
        if priority.get(entry["type"], 5) < priority.get(current["type"], 5):
            if not entry.get("description") and current.get("description"):
                entry["description"] = current["description"]
            by_key[key] = entry
    result = []
    for key in order:
        entry = by_key[key]
        entry["id"] = f"{entry['source']}:{len(result)+1:04d}"
        result.append(entry)
    return result


def write_catalog_md(entries: list[dict], source_meta: dict, out_path: Path) -> None:
    counts = Counter(e["type"] for e in entries)
    source_counts = Counter(e["source"] for e in entries)
    lines = [
        "# Catalog",
        "",
        "Generated catalog for the semantic `content/` library. Links point to reorganized local files whenever possible.",
        "",
        "## Summary",
        "",
        f"- Total entries: **{len(entries)}**",
    ]
    for typ, count in sorted(counts.items()):
        lines.append(f"- {typ}: **{count}**")
    lines.extend(["", "## Source Coverage", "", "| Source | Entries | Snapshot | License |", "|---|---:|---|---|"])
    for source in SOURCES:
        meta = source_meta[source["key"]]
        lines.append(f"| [{meta['name']}]({meta['url']}) | {source_counts[meta['source']]} | `{meta['commit'][:12]}` | {meta['license']} |")
    lines.append("")

    type_order = ["usecase", "agent-template", "skill", "config", "demo", "playbook", "resource"]
    type_labels = {
        "usecase": "Use Cases",
        "agent-template": "Agent Templates",
        "skill": "Skills",
        "config": "Configs",
        "demo": "Demos",
        "playbook": "Playbooks",
        "resource": "Ecosystem Resources",
    }
    by_type = defaultdict(list)
    for e in entries:
        by_type[e["type"]].append(e)
    for typ in type_order:
        if typ not in by_type:
            continue
        lines.append(f"<a id=\"{typ}\"></a>")
        lines.append(f"\n## {type_labels.get(typ, typ.title())}")
        lines.append("")
        groups = defaultdict(list)
        for e in sorted(by_type[typ], key=lambda x: (x["category"].lower(), x["source"], x["title"].lower())):
            groups[(e["category"], e["source_name"])].append(e)
        for (category, source_name), items in sorted(groups.items(), key=lambda kv: (kv[0][0].lower(), kv[0][1])):
            lines.append(f"### {category} — {source_name}")
            lines.append("")
            for e in items:
                desc_text = clean_ws(e.get("description", ""))
                desc = f" — {desc_text}" if desc_text else ""
                lines.append(f"- [{e['title']}]({e['url']}){desc}")
            lines.append("")
    out_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    manifest, path_map, source_meta, _source_path_to_content, _content_path_to_file = load_state(root)
    entries = dedupe(structured_entries(root, manifest, source_meta, path_map) + resource_entries(root, manifest, source_meta, path_map))
    payload = {
        "schema_version": 3,
        "generated_by": "scripts/build_catalog.py",
        "organization": "semantic-content",
        "sources": [source_meta[s["key"]] for s in SOURCES],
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
