# Versioning and releases — Cascadian_Synergetics

Development uses calendar dates in `YYYY.MM.DD` form. For the current
unreleased build, `2026.12.30`, keep `VERSION`, `pyproject.toml`, the private
`package.json`, `CITATION.cff`, `codemeta.json`, `.zenodo.json`, the first
planned heading in `CHANGELOG.md` and both manuscript version fields aligned.
Leave the development citation undated and omit release identifiers. Use
`release_status: "unreleased"` in the manuscript configuration.

## The release studied in the paper

The [archived citation](../releases/v0.5.1/CITATION.cff) is the exact file
from [tag v0.5.1](https://github.com/docxology/Cascadian_Synergetics/tree/v0.5.1).
It records the [published edition](https://doi.org/10.5281/zenodo.24511763)
of 2026-11-24. The cover shows the build date and the configuration identifies the current version.
`tools/facts.mjs` reads the historical version, version DOI and concept DOI
from that archive for the Discussion, availability table and links.
A new development date does not change the release under study.

## Check consistency

```bash
python scripts/check_versioning.py --root .
node tools/facts.mjs --check
```

## Release checklist

1. Update the development metadata together and keep one planned heading
   under `## Unreleased`. Run the [local gates](../verification.md).
2. Only for an authorized release, add the actual release date, release
   notes, assigned DOI and publication metadata. Change the planned heading
   to a dated release and archive the exact release citation separately.
3. To describe a new release in the paper, review the measurements, links
   and claims first. Set `STUDY_CITATION` to its archived citation, update
   the release-specific tests and refresh the resolved sections. Keep
   previous citations and publication records intact.
4. Rebuild and validate the [paper and stamp](../manuscript-build.md), then
   check a clean export. Open a pull request with validation evidence.
   Never move or delete tags or publish a release or DOI without approval.
