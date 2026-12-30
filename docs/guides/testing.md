# Testing — Cascadian_Synergetics

## Main test command

```bash
npm test
```

`npm test` runs the repository check script (`tests/check.mjs`); `npm run ci` exports HEAD to a temporary directory and runs the same gate on that clean tree. Python compliance checks use `python scripts/check_versioning.py`, `python scripts/render_manuscript.py --root . --validate-only`, and `python -m pytest --noconftest tests/test_repository_standard.py -q`.

## Additional repository gates

```bash
npm run ci
```

```bash
npm run build
```


## Repository-standard test

`tests/test_repository_standard.py` reads real tracked files and verifies the
required standard surfaces, manuscript section contract (no unresolved
placeholders), version consistency across manifests/citation/changelog, and
README/CI/docs presence. Run it with:

```bash
python -m pytest --noconftest tests/test_repository_standard.py -q
```

When GitHub Actions is enabled, the workflow's `compliance` job runs this
test alongside version and manuscript checks. Actions is disabled here.
Follow the [local verification guide](../verification.md).
