# Verification — Cascadian_Synergetics

These commands run from a clean checkout and prove the repository-standard and
repository-specific surfaces without network access (install the stack
dependencies first as described in the README or `docs/guides/getting-started.md`).

## Commands and what they prove

```bash
npm run build
npm test
npm run test:unit
npm run ci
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
| Versioning | `python scripts/check_versioning.py --root .` — CalVer agrees with the citation, manifests, changelog, and both manuscript version fields |
| Manuscript sources | `python scripts/render_manuscript.py --root . --validate-only` — listed sections exist, are non-empty, and contain no unresolved `{{token}}`/`<<TOKEN>>` placeholders |
| Rendered manuscript check (optional offline render) | `python scripts/render_manuscript.py --root . --formats md,html` then `python scripts/render_manuscript.py --root . --check` — outputs match `output/manuscript/render_manifest.json` digests |
| API docs | `docs/api/README.md` and `docs/api/index.md` describe the interfaces and link real sources |
| Repository-standard tests | `python -m pytest --noconftest tests/test_repository_standard.py -q` — required files, docs layout, README surfaces, manuscript contract, version alignment, and CI workflow presence |
| External compliance audit | `python scripts/check_compliance.py --root <repo>` from `docxology/template_docxology_public` — all required checks of the docxology public-repository standard |

`npm test` runs the repository check script (`tests/check.mjs`); `npm run ci` exports HEAD to a temporary directory and runs the same gate on that clean tree. Python compliance checks use `python scripts/check_versioning.py`, `python scripts/render_manuscript.py --root . --validate-only`, and `python -m pytest --noconftest tests/test_repository_standard.py -q`.

The [CI workflow](../.github/workflows/ci.yml) defines jobs for pushes to
`main`, pull requests and manual runs. GitHub Actions is disabled for this
repository. Run the commands above locally and verify the exact commit with
`npm run ci`. A successful working-copy test alone does not certify a commit.

When enabled, the test job selects Node 22 via the pinned setup action and
runs `npm test`, `npm run test:unit` and `npm run ci`. The compliance job uses
Python 3.12, pytest and PyYAML for version, manuscript and repository-standard
checks. The local Node commands support Node 22 or newer.

## Expected results

All commands should succeed, and the build should leave the tracked pages
unchanged. The version check compares the development manifests. The
[archived citation](releases/v0.5.1/CITATION.cff) stays bound to the released
software described in the paper. Use the [pinned build guide](manuscript-build.md)
to regenerate and validate the PDF and source stamp.

## Helper coverage gate

```bash
npm run test:unit
```

Runs the layered Node helper tests for `tools/build.mjs`, `tools/vendor.mjs`, and `tools/facts.mjs` with built-in test coverage and enforces the configured line, branch, and function floors. `npm test` remains the separate full artifact integration gate.
