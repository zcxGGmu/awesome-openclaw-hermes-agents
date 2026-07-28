# Awesome OpenClaw + Hermes Agents

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Catalog entries](https://img.shields.io/badge/catalog-1098_entries-blue)](CATALOG.md)
[![Agent templates](https://img.shields.io/badge/agent_templates-199-blueviolet)](CATALOG.md#agent-template)
[![Use cases](https://img.shields.io/badge/use_cases-101-green)](CATALOG.md#usecase)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> Curated use cases, agent templates, skills, plugins, workflows, and deployment guides for **Hermes Agent** and **OpenClaw**.

This repository is a normalized mega-index built from four complementary community projects. It keeps the original upstream projects credited, while adding a single searchable catalog, consistent categories, and a maintenance workflow for future refreshes.

## Start Here

| If you want to... | Start with | Why |
|---|---|---|
| Understand the ecosystem | [Source Map](#source-map) | Shows which upstream project is best for each need. |
| Find a ready-made OpenClaw role | [Agent Templates](CATALOG.md#agent-template) | 199 SOUL agent templates grouped by category. |
| Browse real-world automations | [Use Cases](CATALOG.md#usecase) | 101 practical Hermes/OpenClaw workflows. |
| Discover skills, plugins and tools | [Resources](CATALOG.md#resource) | Ecosystem links, tools, memory providers, integrations and guides. |
| Refresh the whole index | [Maintenance](#maintenance) | Repeatable script-based catalog build and validation. |

## What This Collects

- **Hermes Agent use cases** — automation, messaging bots, developer workflows, content pipelines, orchestration, memory, operations, security, finance and deployment patterns.
- **OpenClaw use cases** — Chinese-localized platform bots, content publishing, research monitoring, office workflows, personal assistants and multi-agent architecture examples.
- **OpenClaw agent templates** — reusable SOUL agents across business, development, marketing, finance, education, security, ecommerce, data, SaaS, real estate and more.
- **Hermes ecosystem resources** — official links, skills, plugins, memory providers, utilities, bridges, guides, playbooks, forks and derivatives.

## Catalog Snapshot

| Type | Count | Where |
|---|---:|---|
| Agent templates | 199 | [CATALOG.md#agent-template](CATALOG.md#agent-template) |
| Use cases | 101 | [CATALOG.md#usecase](CATALOG.md#usecase) |
| Skills | 19 | [CATALOG.md#skill](CATALOG.md#skill) |
| Configs | 11 | [CATALOG.md#config](CATALOG.md#config) |
| Demos | 8 | [CATALOG.md#demo](CATALOG.md#demo) |
| Ecosystem resources | 760 | [CATALOG.md#resource](CATALOG.md#resource) |
| **Total** | **1098** | [CATALOG.md](CATALOG.md) |

## Source Map

| Source | Best For | Language | Entries | License | Snapshot |
|---|---|---:|---:|---|---|
| [Awesome Hermes Agent Use Cases](https://github.com/aliaihub/awesome-hermes-usecases) | Hermes real-world use cases, runnable demos, deployment patterns, operations, security, research and training. | English | 72 | MIT | `8f5b79e5d161` |
| [Awesome OpenClaw Use Cases ZH](https://github.com/AlexAnys/awesome-openclaw-usecases-zh) | Chinese OpenClaw use cases, China-specific platforms, local productivity workflows and beginner-friendly guidance. | Chinese | 61 | MIT | `bf9a8beb7211` |
| [Awesome OpenClaw Agents](https://github.com/mergisi/awesome-openclaw-agents) | OpenClaw agent templates, SOUL files, skills, configs, quickstarts, use cases, MCP servers and integrations. | English | 513 | MIT | `05820c51125e` |
| [Awesome Hermes Agent](https://github.com/0xNyk/awesome-hermes-agent) | Hermes ecosystem resources, skills, plugins, memory providers, tools, integrations, guides and playbooks. | English | 452 | CC BY 4.0 | `27389ad544f9` |

See [SOURCES.md](SOURCES.md) for attribution details and upstream snapshot metadata.

## Repository Layout

```text
.
├── README.md                  # Human-friendly overview and navigation
├── CATALOG.md                 # Generated Markdown catalog
├── SOURCES.md                 # Upstream attribution and source snapshots
├── CONTRIBUTING.md            # Curation and contribution guidelines
├── data/catalog.json          # Machine-readable generated catalog
└── scripts/
    ├── build_catalog.py       # Rebuilds catalog from cloned upstream repos
    └── validate_catalog.py    # Validates generated catalog structure
```

## Maintenance

Clone or refresh the upstream projects next to this repository, then rebuild the catalog:

```bash
cd /k/ai-projs
mkdir -p _awesome_sources
cd _awesome_sources

git clone https://github.com/aliaihub/awesome-hermes-usecases.git || true
git clone https://github.com/AlexAnys/awesome-openclaw-usecases-zh.git || true
git clone https://github.com/mergisi/awesome-openclaw-agents.git || true
git clone https://github.com/0xNyk/awesome-hermes-agent.git || true

cd ../awesome-openclaw-hermes-agents
python scripts/build_catalog.py --sources-dir ../_awesome_sources
python scripts/validate_catalog.py
```

The generated catalog intentionally keeps upstream links pinned to the source commit captured during the build, so readers can trace every item back to the exact version that was indexed.

## Curation Principles

- Prefer **reproducible** items: use cases with steps, templates with SOUL/config files, or resources with clear installation guidance.
- Preserve **source attribution**: every generated entry includes its upstream source, file and snapshot commit in `data/catalog.json`.
- Keep **trust boundaries visible**: security-sensitive tools, plugins, automations and remote services should clearly identify what they can access.
- Avoid low-signal links: badges, table-of-contents anchors and duplicate tracking URLs are filtered by the generator.
- Make changes repeatable: update scripts or upstream source repos rather than hand-editing generated catalog sections.

## License & Attribution

This repository is an aggregation index. Original upstream projects retain their respective licenses. Newly added project scaffolding, scripts and documentation in this repository are released under the MIT License unless otherwise noted.

See [SOURCES.md](SOURCES.md) for full upstream attribution.
