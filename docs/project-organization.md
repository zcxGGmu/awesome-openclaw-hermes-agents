# Project Organization

The repository uses a semantic library layout rather than upstream-repository folders.

## Why This Structure

The goal is to make the collection useful as a single GitHub project. Readers should not need to know which upstream repo an item came from before finding it. Therefore files are grouped by purpose:

- ecosystem orientation
- real-world use cases
- agent templates
- skills
- configs
- demos and operational playbooks

## Directory Contract

| Directory | Contract |
|---|---|
| `content/00-ecosystem-guides/` | Overviews, source project docs, assets, contribution/security docs, conceptual maps. |
| `content/10-use-cases/` | Standalone real-world workflows and implementation scenarios. |
| `content/20-agent-templates/` | Reusable OpenClaw SOUL templates and machine-readable agent lists. |
| `content/30-skills/` | Reusable skills and workflow building blocks. |
| `content/40-configs/` | Model/provider/runtime configuration examples. |
| `content/50-demos-and-playbooks/` | Runnable demos, quickstarts, verification docs, memory templates, scripts and operational notes. |

## Provenance Model

The semantic structure is generated from upstream clones. Provenance is not stored by keeping source repo folders; it is stored explicitly:

- `data/path-map.json` — original upstream path to semantic path
- `data/content-manifest.json` — file-level source metadata
- `SOURCES.md` — human-readable attribution
- `CATALOG.md` — browseable generated index

## Update Rule

Do not manually repopulate `content/` by copying source repositories. Use the repeatable workflow:

```bash
python scripts/sync_content.py --sources-dir ../_awesome_sources
python scripts/build_catalog.py
python scripts/validate_content.py
python scripts/validate_catalog.py
```

Manual edits should target the root navigation/docs/scripts unless intentionally curating a moved content file.
