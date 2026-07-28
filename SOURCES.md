# Sources & Attribution

This repository fully migrates and reorganizes content from the following upstream projects. Each local collection has a `.upstream.json` file with provenance metadata.

| Upstream Project | Local Copy | Scope | Migrated Files | Catalog Entries | License | Commit |
|---|---|---|---:|---:|---|---|
| [Awesome Hermes Agent Use Cases](https://github.com/aliaihub/awesome-hermes-usecases) | [collections/awesome-hermes-usecases](collections/awesome-hermes-usecases/) | Hermes real-world use cases, runnable demos, deployment patterns, operations, security, research and training. | 100 | 72 | MIT | `8f5b79e5d1614eee8c87d93a9d28737ab75cc088` |
| [Awesome OpenClaw Use Cases ZH](https://github.com/AlexAnys/awesome-openclaw-usecases-zh) | [collections/awesome-openclaw-usecases-zh](collections/awesome-openclaw-usecases-zh/) | Chinese OpenClaw use cases, China-specific platforms, local productivity workflows and beginner-friendly guidance. | 60 | 61 | MIT | `bf9a8beb7211669a6b92f93b20c10d9eccfae845` |
| [Awesome OpenClaw Agents](https://github.com/mergisi/awesome-openclaw-agents) | [collections/awesome-openclaw-agents](collections/awesome-openclaw-agents/) | OpenClaw agent templates, SOUL files, skills, configs, quickstarts, use cases, MCP servers and integrations. | 433 | 513 | MIT | `05820c51125e86a979432e21651d34dc9b14621f` |
| [Awesome Hermes Agent](https://github.com/0xNyk/awesome-hermes-agent) | [collections/awesome-hermes-agent](collections/awesome-hermes-agent/) | Hermes ecosystem resources, skills, plugins, memory providers, tools, integrations, guides and playbooks. | 22 | 452 | CC BY 4.0 | `27389ad544f923ee67b455457c214c679f26ad8a` |

## License Notes

- Upstream files retain their original licenses and attribution.
- This repository avoids rewriting upstream files in place; new organization and navigation live at the root, `docs/`, `data/`, and `scripts/`.
- Generated catalog entries link to migrated local files when the target exists in `collections/`; external ecosystem links remain external.
- Check the upstream project license before reusing long-form content, templates, screenshots, assets or generated files outside this aggregation.

## Migration Method

- Source clones are expected under `../_awesome_sources`.
- `scripts/sync_collections.py` copies complete repository trees into `collections/`, excluding only VCS/runtime metadata such as `.git` and `__pycache__`.
- `scripts/build_catalog.py` builds the local-first catalog from the migrated collections.
- `scripts/validate_migration.py` and `scripts/validate_catalog.py` verify the result before commit.
