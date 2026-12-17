# Shared geometry

The page build splices pinned QuadCraft code, the local
[tetravolume implementation](../../lib/tetravolume.js), and
[grove geometry](../../lib/grove-geometry.js) into both games. The
[imports guide](../imports.md#three-conventions-two-bridges) explains the
coordinate frames used by QuadCraft, QuadMath, and the compass.

The CommonJS exports of `lib/tetravolume.js` used in local verification are:

| Export | Contract |
| --- | --- |
| `bareissDeterminant(matrix)` | Exact determinant of a square integer matrix as a `BigInt`. It throws for a non-square matrix. |
| `aceMatrix(p0, p1, p2, p3)` | Builds the determinant matrix from four quadrays. Points may be arrays or objects with `a`, `b`, `c`, and `d` fields. |
| `aceTetravolumeExact(p0, p1, p2, p3)` | Accepts integer quadrays and returns a reduced pair `[numerator, denominator]` of `BigInt` values. |
| `IVM_NEIGHBOR_MOVES` | Sorted, distinct quadray neighbour moves for the lattice convention. |

The spliced script also supplies an approximate floating-point
`aceTetravolume` to the browser. The shared grove helpers use that function
and QuadCraft's `Quadray` in the spliced script scope.

| Grove helper | Contract |
| --- | --- |
| `jitterbug(ratio, edge)` | Returns the triangle and square faces as `{ tris, squares }`. |
| `jitterVolume(shape, edge)` | Sums the floating-point tetrahedral volumes in the jitterbug's face decomposition. |
| `ivmLattice(radius, edge)` | Returns Cartesian `nodes`, paired-endpoint `edges`, and spacing `s`. |
| `latticeAddress(x, y, z, edge)` | Returns a whole QuadCraft address after rescaling, or `null` if the components do not round within tolerance. |
| `veSolid(edge)` | Returns a flat triangle-position array for the vector equilibrium. |
| `aModules(corners)` | Returns the tetrahedral A-module pieces from four corner vectors. |

See the [geometry guide](../synergetics.md) for how the patrols use these
calculations and the [native checks](../../tests/check.mjs) for the fixture
and bridge assertions.
