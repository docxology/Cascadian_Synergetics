# Abstract {#sec:abstract .unnumbered}

Buckminster Fuller's synergetics measures space in tetrahedra, and its geometry
usually reaches a reader as text, diagrams and tables of volumes
[@fuller1975; @edmondson1987]. Cascadian Synergetics puts that geometry into
two browser games set in a fog-bound Cascadian redwood grove, a first-person
field station built on three.js [@threejs] and an illustrated storybook patrol
drawn on a flat canvas, and holds what a player sees to the code that draws
it. Neither game explains anything. Both run QuadCraft's quadray coordinates
byte for byte [@quadcraft] and a JavaScript port of QuadMath's exact
tetravolume [@quadmath], held to QuadMath's own answers on 245
tetrahedra.

Three results follow from that code, each stated formally and each tested. Any
four nodes of the isotropic vector matrix span a whole number of tetravolumes,
and the lattice ensures it, not integer coordinates: 73 of
120 tetrahedra with arbitrary integer quadrays come out
fractional. The jitterbug's volume runs from 20 at the vector
equilibrium through $5\sqrt{2}\,\varphi^{2} \approx 18.512$ at the
icosahedron to 4 at the octahedron, yet on leaving the vector
equilibrium the convex hull of its vertices first swells to 20.44.
Fuller's A modules divide the regular tetrahedron into 24
pieces of exactly $\tfrac{1}{24}$, 12 of each hand.

The build inserts values computed from the games' code and the cited date of
the Cascadia earthquake. It draws the diagrams from the code and includes
frames captured through the games' test hooks. The repository's local checks
verify the computed values, imported files, captured frames and the PDF's
source stamp.

- Play both games: <https://docxology.github.io/Cascadian_Synergetics/>
- The field station: <https://docxology.github.io/Cascadian_Synergetics/field-station/>
- The storybook: <https://docxology.github.io/Cascadian_Synergetics/storybook/>
- Source code, tests and this paper: <https://github.com/docxology/Cascadian_Synergetics>
- QuadCraft, imported: <https://github.com/docxology/QuadCraft>
- QuadMath, imported: <https://github.com/docxology/QuadMath>
- Archived on Zenodo: <https://doi.org/10.5281/zenodo.24508082>
