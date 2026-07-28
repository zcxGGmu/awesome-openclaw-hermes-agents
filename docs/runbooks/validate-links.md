# Validate Links Runbook

Run the default project-safe link check:

```bash
python scripts/validate_markdown_links.py
```

The validator reports:

- `direct-ok`: links that resolve directly in the semantic tree
- `moved-but-resolvable`: migrated upstream links resolvable via `data/path-map.json`
- `warnings`: unresolved links inside migrated source content
- `failures`: broken links in project-authored docs or generated files

For a strict cleanup pass:

```bash
python scripts/validate_markdown_links.py --strict-content
```
