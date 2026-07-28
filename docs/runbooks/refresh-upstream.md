# Refresh Upstream Runbook

Use this when upstream source repositories need to be refreshed.

```bash
cd /k/ai-projs/_awesome_sources
for repo in awesome-hermes-usecases awesome-openclaw-usecases-zh awesome-openclaw-agents awesome-hermes-agent; do
  git -C "$repo" pull --ff-only
done

cd /k/ai-projs/awesome-openclaw-hermes-agents
python scripts/sync_content.py --sources-dir ../_awesome_sources
python scripts/build_catalog.py
python scripts/build_indexes.py
python scripts/update_readme_stats.py
python scripts/validate_content.py
python scripts/validate_catalog.py
python scripts/validate_markdown_links.py
python scripts/check_generated_fresh.py
```

Commit source moves, manifest updates, generated indexes, and README stat changes together.
