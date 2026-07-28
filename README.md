# Awesome OpenClaw + Hermes Agents

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Migrated files](https://img.shields.io/badge/migrated_files-615-blue)](collections/)
[![Catalog entries](https://img.shields.io/badge/catalog-1098_entries-blueviolet)](CATALOG.md)
[![Use cases](https://img.shields.io/badge/use_cases-101-green)](CATALOG.md#usecase)
[![Agent templates](https://img.shields.io/badge/agent_templates-199-orange)](CATALOG.md#agent-template)

> A fully migrated and reorganized collection of Hermes Agent and OpenClaw use cases, agent templates, skills, plugins, workflows, configs, guides, and ecosystem resources.

This repository is **not just a link index**. It imports the complete contents of four upstream awesome repositories into `collections/`, preserves source attribution and licenses, then adds a curated navigation layer on top.

## What Changed

- **Complete migration** — four upstream repositories are copied into [`collections/`](collections/) with README, LICENSE, docs, assets, demos, use cases, agents, skills, configs and supporting files preserved.
- **Reorganized entry points** — the root README, [`collections/README.md`](collections/README.md), [`docs/reading-guide.md`](docs/reading-guide.md), and [`CATALOG.md`](CATALOG.md) provide a cleaner way to browse the merged content.
- **Traceable provenance** — every collection includes `.upstream.json`, and [`data/migration-manifest.json`](data/migration-manifest.json) records upstream repo, commit, license, file counts and local path.
- **Generated local catalog** — [`CATALOG.md`](CATALOG.md) and [`data/catalog.json`](data/catalog.json) point primarily to files inside this repository, not just upstream URLs.
- **Repeatable maintenance** — scripts can re-sync upstream clones, rebuild the catalog and validate migration completeness.

## Start Here

| Goal | Best Entry |
|---|---|
| Browse the merged local content by source | [`collections/`](collections/) |
| Read a curated path through the whole ecosystem | [`docs/reading-guide.md`](docs/reading-guide.md) |
| Search normalized items by type/category | [`CATALOG.md`](CATALOG.md) |
| Inspect source attribution and licenses | [`SOURCES.md`](SOURCES.md) |
| Re-sync upstream repositories | [`scripts/sync_collections.py`](scripts/sync_collections.py) |

## Migrated Collections

| Local Collection | Scope | Files Migrated | Catalog Entries | Language | License | Snapshot |
|---|---|---:|---:|---|---|---|
| [Awesome Hermes Agent Use Cases](collections/awesome-hermes-usecases/) | Hermes real-world use cases, runnable demos, deployment patterns, operations, security, research and training. | 100 | 72 | English | MIT | `8f5b79e5d161` |
| [Awesome OpenClaw Use Cases ZH](collections/awesome-openclaw-usecases-zh/) | Chinese OpenClaw use cases, China-specific platforms, local productivity workflows and beginner-friendly guidance. | 60 | 61 | Chinese | MIT | `bf9a8beb7211` |
| [Awesome OpenClaw Agents](collections/awesome-openclaw-agents/) | OpenClaw agent templates, SOUL files, skills, configs, quickstarts, use cases, MCP servers and integrations. | 433 | 513 | English | MIT | `05820c51125e` |
| [Awesome Hermes Agent](collections/awesome-hermes-agent/) | Hermes ecosystem resources, skills, plugins, memory providers, tools, integrations, guides and playbooks. | 22 | 452 | English | CC BY 4.0 | `27389ad544f9` |

## Reorganized Navigation

| Section | Contents |
|---|---|
| [`collections/awesome-hermes-usecases`](collections/awesome-hermes-usecases/) | Hermes real-world use cases, runnable demos, deployment patterns, operations/security/finance examples and research notes. |
| [`collections/awesome-openclaw-usecases-zh`](collections/awesome-openclaw-usecases-zh/) | 中文 OpenClaw 案例、国内平台机器人、内容发布、数据研究、办公自动化和新手指南。 |
| [`collections/awesome-openclaw-agents`](collections/awesome-openclaw-agents/) | OpenClaw SOUL agent templates, skills, configs, quickstarts, MCP/integration notes and use cases. |
| [`collections/awesome-hermes-agent`](collections/awesome-hermes-agent/) | Hermes Agent ecosystem resources, skills/plugins, memory providers, tools, integrations, guides and playbooks. |

## Catalog Snapshot

| Type | Count | Local Catalog |
|---|---:|---|
| Agent templates | 199 | [CATALOG.md#agent-template](CATALOG.md#agent-template) |
| Use cases | 101 | [CATALOG.md#usecase](CATALOG.md#usecase) |
| Skills | 19 | [CATALOG.md#skill](CATALOG.md#skill) |
| Configs | 11 | [CATALOG.md#config](CATALOG.md#config) |
| Demos | 8 | [CATALOG.md#demo](CATALOG.md#demo) |
| Ecosystem resources | 760 | [CATALOG.md#resource](CATALOG.md#resource) |
| **Total catalog entries** | **1098** | [CATALOG.md](CATALOG.md) |

## Repository Layout

```text
.
├── collections/               # Complete migrated upstream repository contents
├── docs/                      # Newly curated navigation and reading guides
├── data/
│   ├── catalog.json            # Generated local-first catalog
│   └── migration-manifest.json # Full migration manifest and provenance
├── scripts/
│   ├── sync_collections.py     # Copy upstream clones into collections/
│   ├── build_catalog.py        # Build local-first catalog from collections/
│   ├── validate_migration.py   # Verify migrated content is present
│   └── validate_catalog.py     # Verify generated catalog links/structure
├── CATALOG.md                  # Generated local navigation catalog
├── SOURCES.md                  # Upstream attribution and license notes
└── README.md
```

## Maintenance

Refresh upstream clones outside this repo, then re-sync and rebuild:

```bash
cd /k/ai-projs/_awesome_sources
for repo in awesome-hermes-usecases awesome-openclaw-usecases-zh awesome-openclaw-agents awesome-hermes-agent; do
  git -C "$repo" pull --ff-only
done

cd /k/ai-projs/awesome-openclaw-hermes-agents
python scripts/sync_collections.py --sources-dir ../_awesome_sources
python scripts/build_catalog.py
python scripts/validate_migration.py
python scripts/validate_catalog.py
```

## Attribution & License

This repository aggregates and reorganizes upstream content. Original files remain under their local collection directories and retain their original licenses. Newly added scaffolding, scripts and documentation in this repository are MIT licensed unless otherwise noted. See [`SOURCES.md`](SOURCES.md) for full attribution.
