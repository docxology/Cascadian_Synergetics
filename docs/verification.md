# Verification — Cascadian_Synergetics

These commands run from a clean checkout and prove the repository-standard and
repository-specific surfaces without network access (install the stack
dependencies first as described in the README or `docs/guides/getting-started.md`).

## Commands and what they prove

```bash
npm test
python scripts/check_versioning.py --root .
python scripts/render_manuscript.py --root . --validate-only
# API docs are curated in docs/api/index.md
python -m pytest --noconftest tests/test_repository_standard.py -q
```

| Surface | Verified by |
| --- | --- |
| Repository tests | `npm test` |
| npm run ci | Additional repository gate (see `docs/guides/testing.md`) |
| npm run build | Additional repository gate (see `docs/guides/testing.md`) |
| Versioning | `python scripts/check_versioning.py --root .` — version matches `pyproject.toml`, `CITATION.cff`, `CHANGELOG.md`, manuscript `paper.version`, and package/workspace manifests where present |
| Manuscript sources | `python scripts/render_manuscript.py --root . --validate-only` — listed sections exist, are non-empty, and contain no unresolved `{{token}}`/`<<TOKEN>>` placeholders |
| Rendered manuscript check (optional offline render) | `python scripts/render_manuscript.py --root . --formats md,html` then `python scripts/render_manuscript.py --root . --check` — outputs match `output/manuscript/render_manifest.json` digests |
| API docs | `docs/api/README.md` and `docs/api/index.md` describe the interfaces and link real sources |
| Repository-standard tests | `python -m pytest --noconftest tests/test_repository_standard.py -q` — required files, docs layout, README surfaces, manuscript contract, version alignment, and CI workflow presence |
| External compliance audit | `python scripts/check_compliance.py --root <repo>` from `docxology/template_docxology_public` — all required checks of the docxology public-repository standard |

`npm test` runs the repository check script (`tests/check.mjs`); `npm run ci` exports HEAD to a temporary directory and runs the same gate on that clean tree. Python compliance checks use `python scripts/check_versioning.py`, `python scripts/render_manuscript.py --root . --validate-only`, and `python -m pytest --noconftest tests/test_repository_standard.py -q`.

CI runs the commands above in `.github/workflows/`.

## Expected results

Version 0.5.1 is declared in `package.json`, `CITATION.cff`, `docs/manuscript/config.yaml`, and `CHANGELOG.md`; `pyproject.toml` supplies the standard manifest and mirrors `package.json`. The manuscript validator reports all checks passing;
the repository-standard tests pass; the repository's own test suite passes as
recorded in its CI or local run. Do not hand-edit generated artifacts such as
`docs/api/index.md` or `output/manuscript/render_manifest.json`.

## Helper coverage gate

```bash
npm run test:unit
```

Runs the layered Node helper tests for `tools/build.mjs`, `tools/vendor.mjs`, and `tools/facts.mjs` with built-in test coverage and enforces the configured line, branch, and function floors. `npm test` remains the separate full artifact integration gate.
