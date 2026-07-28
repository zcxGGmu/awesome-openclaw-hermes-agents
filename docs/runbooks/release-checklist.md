# Release Checklist

Before announcing or tagging a major refresh:

- [ ] Run `python scripts/validate_content.py`.
- [ ] Run `python scripts/validate_catalog.py`.
- [ ] Run `python scripts/validate_markdown_links.py`.
- [ ] Run `python scripts/check_generated_fresh.py`.
- [ ] Run `python -m unittest discover -s tests -v`.
- [ ] Confirm README statistics match `data/catalog.json`.
- [ ] Confirm `SOURCES.md` lists every upstream repository and license.
- [ ] Confirm GitHub Actions are green after push.
