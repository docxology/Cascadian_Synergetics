# Getting started — Cascadian_Synergetics

Node.js >= 20 (see `package.json`). No npm dependencies need to be installed for the local checks; `npm test` runs `tests/check.mjs`.

## Repository layout

- `docs/` — documentation, guides, manuscript, API notes, release notes
- `tests/` — test suite
- `.github/workflows/` — continuous integration
- stack manifest: `pyproject.toml`, `package.json`

## First checks

```bash
npm test
python scripts/check_versioning.py --root .
python scripts/render_manuscript.py --root . --validate-only
```

See [../verification.md](../verification.md) for what each command proves and
[../repository-standard.md](../repository-standard.md) for the standard.
