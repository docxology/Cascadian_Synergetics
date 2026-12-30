# Manuscript status

- **State:** the development build is unreleased. The paper describes the
  archived software at v0.5.1 and retains its measured values and frames.
  See the [release citation](../releases/v0.5.1/CITATION.cff) and
  [versioning guide](../guides/versioning-and-releases.md).
- **Numbers:** every number is a token computed by `tools/facts.mjs`; the one
  sourced fact (the month of the Cascadia earthquake, January 1700; the day is
  deliberately not stated) is bound to its citation.
- **Structure:** ten numbered sections, from the background (synergetics,
  quadrays, lattices, the jitterbug, play and learning, reproducible documents)
  to an availability table of plain links for playing, reading and citing.
- **Formalisms:** eight definitions and nine propositions, numbered by the
  template's formalism filter, and thirteen labelled display equations,
  numbered by pandoc-crossref; the gate refuses an unlabelled equation, an
  undeclared reference, or a label prefix the template's validator would take
  for a citation key.
- **Figures:** seven drawn from the games' code (cover, the build schema, the
  quadrays and neighbour moves, the fixture's denominators, the cube, the
  jitterbug's gauge with its shapes, the A modules) and two frames of the games,
  2160 by 1350 pixels, captured by `scripts/capture_screenshots.mjs` through the
  games' test hooks and held by the local checks to `docs/images/screenshots.json`.
- **Bibliography:** every DOI resolved through doi.org when the entry was
  written; the gallery entry has no DOI and records its access date.
- **Versioning:** the cover shows the build date and the configuration identifies the development version. The
  Discussion and availability table use the citation of the release under
  study. A development version carries no DOI or release date.
- **Archive:** release 0.5.1 is on Zenodo as doi:10.5281/zenodo.24511763, 0.5.0 as
  doi:10.5281/zenodo.24511112 and 0.4.0 as doi:10.5281/zenodo.24508085; the concept
  doi:10.5281/zenodo.24508082 identifies the series.
  Each archived PDF is the one attached to that version's GitHub release.
- **Not covered:** behaviour visible only in a browser (drawing, sound,
  controls) is checked by hand through the games' test hooks, not by the local
  checks.
