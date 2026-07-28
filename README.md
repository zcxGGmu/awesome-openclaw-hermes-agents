# Awesome OpenClaw + Hermes Agents

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Semantic content](https://img.shields.io/badge/semantic_content-615_files-blue)](content/)
[![Catalog entries](https://img.shields.io/badge/catalog-1172_entries-blueviolet)](CATALOG.md)
[![Use cases](https://img.shields.io/badge/use_cases-101-green)](CATALOG.md#usecase)
[![Agent templates](https://img.shields.io/badge/agent_templates-199-orange)](CATALOG.md#agent-template)

> A semantically organized mega-collection for Hermes Agent and OpenClaw: use cases, agent templates, skills, configs, demos, playbooks, ecosystem guides, and source-attributed resources.

This repository is organized by **how builders use the material**, not by the original upstream repository names. The upstream files are preserved, but they are redistributed into a curated `content/` library with clear directory names and generated navigation.

## New Organization

```text
content/
├── 00-ecosystem-guides/        # Ecosystem maps, original docs, assets, security/contribution notes
├── 10-use-cases/               # Hermes and OpenClaw real-world use cases
├── 20-agent-templates/         # OpenClaw SOUL agent templates by domain
├── 30-skills/                  # Reusable skill examples
├── 40-configs/                 # Provider/model/runtime configuration examples
└── 50-demos-and-playbooks/     # Runnable demos, quickstarts, memory wiki, verification docs, scripts
```

## Start Here

| Goal | Best Entry |
|---|---|
| Understand the reorganized directory structure | [`content/README.md`](content/README.md) |
| Browse real-world workflows | [`content/10-use-cases/`](content/10-use-cases/) |
| Find reusable OpenClaw roles | [`content/20-agent-templates/openclaw/`](content/20-agent-templates/openclaw/) |
| Adapt skills or configs | [`content/30-skills/`](content/30-skills/) and [`content/40-configs/`](content/40-configs/) |
| Follow a curated reading path | [`docs/reading-guide.md`](docs/reading-guide.md) |
| Search normalized items | [`CATALOG.md`](CATALOG.md) |
| Audit provenance and licenses | [`SOURCES.md`](SOURCES.md) |

## Content Snapshot

| Type | Count | Where |
|---|---:|---|
| Use cases | 101 | [CATALOG.md#usecase](CATALOG.md#usecase) |
| Agent templates | 199 | [CATALOG.md#agent-template](CATALOG.md#agent-template) |
| Skills | 19 | [CATALOG.md#skill](CATALOG.md#skill) |
| Configs | 11 | [CATALOG.md#config](CATALOG.md#config) |
| Demos | 8 | [CATALOG.md#demo](CATALOG.md#demo) |
| Playbooks | 19 | [CATALOG.md#playbook](CATALOG.md#playbook) |
| Ecosystem resources | 815 | [CATALOG.md#resource](CATALOG.md#resource) |
| **Total catalog entries** | **1172** | [CATALOG.md](CATALOG.md) |

## Source Coverage

| Source | Scope | Files Reorganized | Catalog Entries | License | Snapshot |
|---|---|---:|---:|---|---|
| [Awesome Hermes Agent Use Cases](https://github.com/aliaihub/awesome-hermes-usecases) | Hermes real-world use cases, runnable demos, deployment patterns, operations, security, research and training. | 100 | 80 | MIT | `8f5b79e5d161` |
| [Awesome OpenClaw Use Cases ZH](https://github.com/AlexAnys/awesome-openclaw-usecases-zh) | Chinese OpenClaw use cases, China-specific platforms, local productivity workflows and beginner-friendly guidance. | 60 | 62 | MIT | `bf9a8beb7211` |
| [Awesome OpenClaw Agents](https://github.com/mergisi/awesome-openclaw-agents) | OpenClaw agent templates, SOUL files, skills, configs, quickstarts, use cases, MCP servers and integrations. | 433 | 576 | MIT | `05820c51125e` |
| [Awesome Hermes Agent](https://github.com/0xNyk/awesome-hermes-agent) | Hermes ecosystem resources, skills, plugins, memory providers, tools, integrations, guides and playbooks. | 22 | 454 | CC BY 4.0 | `27389ad544f9` |

## Repository Layout

```text
.
├── content/                    # Semantically reorganized library
├── docs/                       # Curated reading and organization guides
├── data/
│   ├── catalog.json             # Generated searchable catalog
│   ├── content-manifest.json    # Every migrated file and destination path
│   ├── path-map.json            # Original upstream path → semantic content path
│   └── migration-manifest.json  # Compatibility manifest alias
├── scripts/
│   ├── sync_content.py          # Rebuilds content/ from upstream clones
│   ├── build_catalog.py         # Builds CATALOG.md and data/catalog.json
│   ├── validate_content.py      # Verifies semantic content completeness
│   └── validate_catalog.py      # Verifies generated catalog links/structure
├── CATALOG.md
├── SOURCES.md
└── README.md
```

## Maintenance

Refresh upstream clones, rebuild the semantic library, then validate:

```bash
cd /k/ai-projs/_awesome_sources
for repo in awesome-hermes-usecases awesome-openclaw-usecases-zh awesome-openclaw-agents awesome-hermes-agent; do
  git -C "$repo" pull --ff-only
done

cd /k/ai-projs/awesome-openclaw-hermes-agents
python scripts/sync_content.py --sources-dir ../_awesome_sources
python scripts/build_catalog.py
python scripts/validate_content.py
python scripts/validate_catalog.py
```

## Attribution & License

The project reorganizes upstream content into a new structure while preserving source metadata. Original upstream files retain their upstream licenses. Newly added organization docs, scripts, manifests, and generated navigation are MIT licensed unless otherwise noted. See [`SOURCES.md`](SOURCES.md).
