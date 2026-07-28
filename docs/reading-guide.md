# Reading Guide

This guide is the reorganized path through the merged Hermes/OpenClaw collection. The original upstream directory structures are preserved in `collections/`; this page tells you where to start depending on what you want to build.

## 1. Ecosystem Orientation

Start with:

- [`collections/awesome-hermes-agent/README.md`](../collections/awesome-hermes-agent/README.md) — Hermes Agent ecosystem map: official resources, skills/plugins, memory providers, tools, integrations and playbooks.
- [`collections/awesome-openclaw-agents/README.md`](../collections/awesome-openclaw-agents/README.md) — OpenClaw agent template ecosystem and quickstart.

Use this layer when you need to understand capabilities before choosing a concrete template or use case.

## 2. Real-World Use Cases

Use cases are split into English Hermes examples and Chinese OpenClaw-localized examples:

- [`collections/awesome-hermes-usecases/usecases/`](../collections/awesome-hermes-usecases/usecases/) — automation, messaging, coding workflows, deployment patterns, content pipelines, observability, security, finance and research.
- [`collections/awesome-openclaw-usecases-zh/usecases/`](../collections/awesome-openclaw-usecases-zh/usecases/) — 飞书/钉钉/微信/小红书/B站/A 股监控/中文办公自动化等本地化案例。

If you are building a demo or article, start here.

## 3. Reusable Agent Templates

The largest runnable/template layer is:

- [`collections/awesome-openclaw-agents/agents/`](../collections/awesome-openclaw-agents/agents/) — SOUL agent templates grouped by domain.
- [`collections/awesome-openclaw-agents/agents.json`](../collections/awesome-openclaw-agents/agents.json) — machine-readable agent list from the source project.

Good entry categories include productivity, development, marketing/content, business, finance, education, healthcare, legal, HR, data, SaaS, security and automation.

## 4. Skills, Configs and Demos

Implementation building blocks live here:

- [`collections/awesome-openclaw-agents/skills/`](../collections/awesome-openclaw-agents/skills/) — reusable skill examples.
- [`collections/awesome-openclaw-agents/configs/`](../collections/awesome-openclaw-agents/configs/) — model/provider and OpenClaw configuration examples.
- [`collections/awesome-hermes-usecases/demos/`](../collections/awesome-hermes-usecases/demos/) — runnable Hermes demos and setup scripts.

Use this layer after selecting the use case or agent role.

## 5. Operations, Trust and Maintenance

Before deploying any agent, review:

- security-sensitive use cases in [`CATALOG.md#use-cases`](../CATALOG.md#usecase)
- deployment/config examples in [`CATALOG.md#configs`](../CATALOG.md#config)
- source attribution and licenses in [`SOURCES.md`](../SOURCES.md)
- validation scripts under [`scripts/`](../scripts/)

## 6. Fast Paths

| Scenario | Suggested Path |
|---|---|
| Build a Chinese platform automation demo | OpenClaw 中文 use cases → matching OpenClaw agent template → configs/skills |
| Build a Hermes deployment article | Hermes use cases → Hermes Agent ecosystem resources → deployment playbooks |
| Create a reusable SOUL agent | OpenClaw agents → choose domain template → adapt skills/configs |
| Research the whole ecosystem | Awesome Hermes Agent → CATALOG.md → source-specific collections |
