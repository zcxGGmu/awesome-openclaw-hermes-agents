# Reading Guide

This guide follows the new semantic `content/` organization. Use it when you want to understand the collection as a productized knowledge base rather than as four separate upstream repositories.

## 1. Ecosystem Guides

Start here when you need context before choosing a concrete use case or agent role:

- [`content/00-ecosystem-guides/hermes-agent/`](../content/00-ecosystem-guides/hermes-agent/) — Hermes Agent ecosystem map, assets, trust-boundary notes, contribution/security material.
- [`content/00-ecosystem-guides/hermes-usecases/`](../content/00-ecosystem-guides/hermes-usecases/) — Hermes use-case collection overview, verification criteria, source project docs.
- [`content/00-ecosystem-guides/openclaw-agents/`](../content/00-ecosystem-guides/openclaw-agents/) — OpenClaw agent-template collection overview, troubleshooting, contribution docs.
- [`content/00-ecosystem-guides/openclaw-usecases-cn/`](../content/00-ecosystem-guides/openclaw-usecases-cn/) — 中文 OpenClaw 用例指南、概念映射、AGENTS/CLAUDE 文档。

## 2. Use Cases

Use these directories to pick a real workflow to implement:

- [`content/10-use-cases/hermes-agent/`](../content/10-use-cases/hermes-agent/) — Hermes automation, deployment, messaging, coding, observability, security, finance, research and media workflows.
- [`content/10-use-cases/openclaw-cn/`](../content/10-use-cases/openclaw-cn/) — OpenClaw 中文案例，包括飞书、钉钉、企微、微信公众号、小红书、A 股监控、中文办公自动化等。

## 3. Agent Templates

Use these when you need a reusable SOUL role or starting point:

- [`content/20-agent-templates/openclaw/`](../content/20-agent-templates/openclaw/) — OpenClaw agent templates grouped by domain: productivity, development, marketing, business, finance, education, healthcare, legal, HR, data, SaaS, ecommerce, security, automation and more.
- [`content/20-agent-templates/openclaw/agents.json`](../content/20-agent-templates/openclaw/agents.json) — machine-readable agent list retained from the source project.

## 4. Skills and Configs

Use these after choosing a use case or role:

- [`content/30-skills/openclaw/`](../content/30-skills/openclaw/) — Claude/Gemma skill examples and reusable workflow capabilities.
- [`content/40-configs/openclaw/`](../content/40-configs/openclaw/) — OpenClaw provider/model/runtime configs, including Ollama and hybrid advisor setups.

## 5. Demos and Playbooks

Use these for runnable examples and operational patterns:

- [`content/50-demos-and-playbooks/hermes-agent/`](../content/50-demos-and-playbooks/hermes-agent/) — Hermes demos, setup scripts, verification docs and research notes.
- [`content/50-demos-and-playbooks/openclaw/`](../content/50-demos-and-playbooks/openclaw/) — OpenClaw quickstart and memory-wiki templates.

## Fast Paths

| Scenario | Suggested Path |
|---|---|
| Build a Chinese platform automation demo | `10-use-cases/openclaw-cn` → `20-agent-templates/openclaw` → `40-configs/openclaw` |
| Build a Hermes deployment article | `10-use-cases/hermes-agent` → `50-demos-and-playbooks/hermes-agent` → `00-ecosystem-guides/hermes-agent` |
| Create a reusable OpenClaw agent | `20-agent-templates/openclaw` → `30-skills/openclaw` → `40-configs/openclaw` |
| Research the whole ecosystem | `00-ecosystem-guides` → `CATALOG.md` → source attribution in `SOURCES.md` |
