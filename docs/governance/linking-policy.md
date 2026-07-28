# Linking Policy

## Rules

- Local semantic paths under `content/` are preferred when the target exists in this repository.
- External ecosystem URLs remain external.
- Moved upstream relative links should be resolved through `data/path-map.json`.
- Generated indexes must not introduce broken project-local links.
- Source Markdown files may retain unresolved upstream-local links as warnings, but project-authored docs must be clean.

## Tooling

Run:

```bash
python scripts/validate_markdown_links.py
```

Use strict mode when preparing a larger cleanup:

```bash
python scripts/validate_markdown_links.py --strict-content
```

Preview automatic moved-link rewrites:

```bash
python scripts/rewrite_internal_links.py
python scripts/rewrite_internal_links.py --write
```
