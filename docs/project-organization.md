# Project Organization

This repository separates preserved upstream content from newly curated organization.

## Preserved Content

`collections/` contains complete migrated upstream repository trees. These files should stay as close to upstream as possible so attribution, licenses, paths and references remain understandable.

## New Organization Layer

The following files are maintained by this repository:

- `README.md` — top-level overview and navigation
- `collections/README.md` — local collection map
- `docs/reading-guide.md` — curated path through the merged content
- `SOURCES.md` — source attribution and license summary
- `CATALOG.md` — generated local-first catalog
- `data/catalog.json` — generated machine-readable catalog
- `data/migration-manifest.json` — generated migration manifest
- `scripts/*.py` — repeatable sync/build/validation workflow

## Update Rule

When upstream projects change, do not manually edit copied files under `collections/` unless intentionally maintaining a fork. Instead:

1. Pull the upstream clone in `../_awesome_sources`.
2. Run `python scripts/sync_collections.py --sources-dir ../_awesome_sources`.
3. Run `python scripts/build_catalog.py`.
4. Run both validation scripts.
5. Commit the refreshed migrated content and generated navigation together.
