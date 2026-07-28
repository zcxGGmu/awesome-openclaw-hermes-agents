# Contributing

Thanks for helping improve **Awesome OpenClaw + Hermes Agents**.

This repository is a semantic content library. Do not add new material by dumping another source repository into a top-level folder. Content should land under `content/` by purpose, with provenance recorded in `data/content-manifest.json` and `data/path-map.json`.

## What Belongs Here

Good additions are practical, traceable, and useful to Hermes/OpenClaw builders:

- real use cases with clear steps or reproducible workflows
- OpenClaw SOUL agents, configs, skills, and deployable templates
- Hermes skills, plugins, memory providers, integrations, and operational playbooks
- security, observability, deployment, and troubleshooting guides
- China-localized workflows and platform integrations where setup details matter

## Directory Rules

| Content | Destination |
|---|---|
| Ecosystem docs, source READMEs, assets, contribution/security notes | `content/00-ecosystem-guides/` |
| Real workflows and scenarios | `content/10-use-cases/` |
| SOUL agent templates | `content/20-agent-templates/` |
| Skills | `content/30-skills/` |
| Provider/model/runtime configs | `content/40-configs/` |
| Demos, quickstarts, verification docs, memory wiki, scripts | `content/50-demos-and-playbooks/` |

See [`docs/governance/taxonomy.md`](docs/governance/taxonomy.md) for the canonical taxonomy.

## Generated Files

These files are generated or partially generated. Do not hand-edit them without updating the generator and committing regenerated output:

- `CATALOG.md`
- `data/catalog.json`
- `docs/indexes/*.md`
- README statistics managed by `scripts/update_readme_stats.py`

## Maintenance Flow

```bash
python scripts/sync_content.py --sources-dir ../_awesome_sources
python scripts/build_catalog.py
python scripts/build_indexes.py
python scripts/update_readme_stats.py
python scripts/validate_content.py
python scripts/validate_catalog.py
python scripts/validate_markdown_links.py
python scripts/check_generated_fresh.py
python -m unittest discover -s tests -v
```

## Review Checklist

- [ ] The item is relevant to Hermes Agent, OpenClaw, personal agents, or adjacent agent workflows.
- [ ] The source and license are clear.
- [ ] The semantic destination follows the taxonomy.
- [ ] Local links resolve directly or are path-map resolvable.
- [ ] Generated files are fresh.
- [ ] CI passes.
