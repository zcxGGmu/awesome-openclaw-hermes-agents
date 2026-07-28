# Sources & Attribution

This project reorganizes four upstream repositories into a semantic `content/` library. It is not a raw source mirror: original files are redistributed by purpose, and every move is recorded in `data/path-map.json` and `data/content-manifest.json`.

| Upstream Project | Scope | Files Reorganized | Catalog Entries | License | Commit |
|---|---|---:|---:|---|---|
| [Awesome Hermes Agent Use Cases](https://github.com/aliaihub/awesome-hermes-usecases) | Hermes real-world use cases, runnable demos, deployment patterns, operations, security, research and training. | 100 | 80 | MIT | `8f5b79e5d1614eee8c87d93a9d28737ab75cc088` |
| [Awesome OpenClaw Use Cases ZH](https://github.com/AlexAnys/awesome-openclaw-usecases-zh) | Chinese OpenClaw use cases, China-specific platforms, local productivity workflows and beginner-friendly guidance. | 60 | 62 | MIT | `bf9a8beb7211669a6b92f93b20c10d9eccfae845` |
| [Awesome OpenClaw Agents](https://github.com/mergisi/awesome-openclaw-agents) | OpenClaw agent templates, SOUL files, skills, configs, quickstarts, use cases, MCP servers and integrations. | 433 | 576 | MIT | `05820c51125e86a979432e21651d34dc9b14621f` |
| [Awesome Hermes Agent](https://github.com/0xNyk/awesome-hermes-agent) | Hermes ecosystem resources, skills, plugins, memory providers, tools, integrations, guides and playbooks. | 22 | 454 | CC BY 4.0 | `27389ad544f923ee67b455457c214c679f26ad8a` |

## Path Mapping

- `data/path-map.json` maps each original upstream path to its new semantic `content/` path.
- `data/content-manifest.json` records source repo, commit, license, original path, new path, and file size for every migrated file.
- `CATALOG.md` links to semantic local paths whenever a referenced file exists in this repository.

## License Notes

- Upstream files retain their original licenses.
- Do not assume assets, templates, screenshots, or long-form content can be reused outside this aggregation without checking the upstream license.
- Newly added root docs, generated manifests, and scripts in this repository are MIT licensed unless otherwise noted.
