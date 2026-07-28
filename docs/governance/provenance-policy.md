# Provenance Policy

Every moved file must be traceable to its source repository, commit, original path, new path, license, and language.

## Required Metadata

- `data/content-manifest.json` records file-level provenance.
- `data/path-map.json` maps original source paths to semantic content paths.
- `SOURCES.md` provides human-readable source attribution.
- Generated indexes expose source names and semantic paths.

## Rule

Do not add migrated upstream content without updating the manifest through `scripts/sync_content.py`.
