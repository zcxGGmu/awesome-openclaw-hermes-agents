# Rebuild Catalog Runbook

Use this after changing catalog logic, taxonomy rules, or semantic content paths.

```bash
python scripts/build_catalog.py
python scripts/build_indexes.py
python scripts/update_readme_stats.py
python scripts/validate_catalog.py
python scripts/check_generated_fresh.py
```

Expected result:

```text
Catalog OK
Generated files fresh
```
