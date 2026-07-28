# Generated Files Policy

Generated files must be reproducible from scripts and committed together with generator changes.

## Generated Outputs

- `CATALOG.md`
- `data/catalog.json`
- `docs/indexes/*.md`
- README statistics managed by `scripts/update_readme_stats.py`

## Validation

Run:

```bash
python scripts/check_generated_fresh.py
```

CI runs the same check. If it fails, regenerate outputs and commit the resulting diff.
