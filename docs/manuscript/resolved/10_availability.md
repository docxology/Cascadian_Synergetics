# Availability {#sec:availability}

The games, their source, this paper and its build are public.

| What | Where |
|:-----------------|:------------------------------------------|
| Both games, in a browser | <https://docxology.github.io/Cascadian_Synergetics/> |
| The field station, which needs WebGL | <https://docxology.github.io/Cascadian_Synergetics/field-station/> |
| The storybook | <https://docxology.github.io/Cascadian_Synergetics/storybook/> |
| Source code, tests, notes and this manuscript | <https://github.com/docxology/Cascadian_Synergetics> |
| Release 0.5.1 with its paper and source, on Zenodo | <https://doi.org/10.5281/zenodo.24511763> |
| The latest archived release | <https://doi.org/10.5281/zenodo.24508082> |
| QuadCraft | <https://github.com/docxology/QuadCraft> |
| QuadMath | <https://github.com/docxology/QuadMath> |
| QuadMath's software and manuscript, archived | <https://doi.org/10.5281/zenodo.16887791> |
| The rendering pipeline, docxology/template [@template2026] | <https://github.com/docxology/template> |

: Where to play, read and cite the work. {#tbl:availability}

To rebuild this paper, clone the repository beside a checkout of the template;
the manuscript's own `README.md` lists what the build needs. From the
repository's root, the first command renders the paper and the second runs the
local checks:

```bash
python3 scripts/build.py
node tests/check.mjs
```

The repository, its games and this paper are under the MIT licence; the copied
QuadCraft and QuadMath files keep their Apache licence, whose text travels with
them.
