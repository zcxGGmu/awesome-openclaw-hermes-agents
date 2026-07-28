# Contributing

Thanks for helping improve **Awesome OpenClaw + Hermes Agents**.

## What Belongs Here

Good additions are practical, traceable and useful to Hermes/OpenClaw builders:

- real use cases with clear steps or reproducible workflows
- OpenClaw SOUL agents, configs, skills and deployable templates
- Hermes skills, plugins, memory providers, integrations and operational playbooks
- security, observability, deployment and troubleshooting guides
- China-localized workflows and platform integrations where the setup details matter

## Quality Bar

Before proposing a new item, check that it has:

- a stable URL and visible author/source
- clear license or usage terms when code/templates are reused
- enough detail for a reader to understand what it does
- explicit trust boundary for tools that access files, browsers, messaging apps, APIs or credentials
- no tracking-only, spam, duplicate, or badge-only links

## Generated Files

`CATALOG.md` and `data/catalog.json` are generated. Do **not** hand-edit them directly.

To refresh the catalog:

```bash
python scripts/build_catalog.py --sources-dir ../_awesome_sources
python scripts/validate_catalog.py
```

Then commit the generator changes together with the regenerated outputs.

## Preferred Contribution Flow

1. Add or improve the item in the relevant upstream project when possible.
2. Refresh the upstream clone under `../_awesome_sources`.
3. Run the build and validation scripts.
4. Open a PR with a concise summary and source links.

## Entry Review Checklist

- [ ] The item is relevant to Hermes Agent, OpenClaw, personal agents or adjacent agent workflows.
- [ ] The link resolves to a useful page, file, template or guide.
- [ ] The source and license are clear.
- [ ] The category is meaningful and not just promotional wording.
- [ ] `python scripts/validate_catalog.py` passes.
