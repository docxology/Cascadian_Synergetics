# Working on Cascadian Synergetics

## The two sources are the product

`src/storybook.html` and `src/field-station.html` are published to Claude artifacts as they are. Keep each one a single file:

- No `<!doctype>`, `<html>`, `<head>` or `<body>`: the artifact host adds them. Start with `<title>`, then metas, font links and one `<style>`.
- External scripts come only from `https://cdnjs.cloudflare.com/`, pinned to an exact version (Three.js r128). Stylesheets only from Google Fonts. Everything else is inline.
- No `alert`, `confirm` or `prompt`; the host never shows them.
- Wrap every `localStorage` read and write in `try`/`catch`.

After any edit, run `node tools/build.mjs` and `node tests/check.mjs`, and commit `src/` together with the rebuilt `storybook/` and `field-station/`.

## Imported code

- `vendor/` holds byte-for-byte copies of QuadCraft and QuadMath files, pinned by commit and Git blob id in `vendor/vendor.lock.json`. Never edit them. Refresh them only with `node tools/vendor.mjs --update`, then regenerate the fixture (`python3 -I tools/quadmath_fixtures.py`) and rebuild.
- Both sources carry `vendor/quadcraft/quadray.js`, `vendor/quadcraft/synergetics.js`, `lib/tetravolume.js` and `lib/grove-geometry.js` between `/* ==== splice … ==== */` markers, inside the game's script. `tools/build.mjs` writes those blocks; change the files, never the blocks. Geometry both games draw belongs in `lib/grove-geometry.js`, so the two can never disagree.
- `lib/tetravolume.js` is a port of QuadMath. Its exact path takes integers only (BigInt), and it must reproduce `tests/fixtures/quadmath.json` exactly. Call anything computed from floating-point positions approximate, never exact.
- The spliced code shares the game's scope. A new game-level name must not collide with `Quadray`, `ROOT2`, `S3`, `SYNERGETICS`, `angleBetweenQuadrays`, `verifyRoundTrip`, `verifyGeometricIdentities`, `quadrayComponents`, `bareissDeterminant`, `aceMatrix`, `aceTetravolume`, `aceTetravolumeExact` or `IVM_NEIGHBOR_MOVES`, `jitterbug`, `jitterVolume`, `ivmLattice`, `latticeAddress` or `veSolid`. A collision is a parse error, which `tests/check.mjs` catches.
- Keep the conventions straight: the lattice and its addresses use QuadCraft's frame (one lattice edge is two units), the compass uses its own unit rays with one pointing up, and QuadMath's embedding is QuadCraft's times √2 with b and c exchanged. `docs/imports.md` has the bridges; the checks hold them.

## Verification

Keep the clean-commit gate runnable locally. `npm run ci` invokes `node tools/ci.mjs` on an export of HEAD. With `git config core.hooksPath .githooks`, the pre-push hook checks each pushed ref tip. The [CI workflow](.github/workflows/ci.yml) defines the same gate plus helper and compliance checks when GitHub Actions is enabled. Actions is disabled here. Run the checks locally and keep the evidence with the proposed change. Keep external action references pinned to reviewed full commit IDs. See [verification](docs/verification.md) for commands and prerequisites.

## The manuscript

`docs/manuscript/` is a paper about this repository, rendered through docxology/template by `python3 scripts/build.py` (see the [pinned build guide](docs/manuscript-build.md)). Its rules are in `docs/manuscript/AGENTS.md`; the two that bite most often:

- No number is typed in it. Every number is a `{{TOKEN}}` computed in `tools/facts.mjs` (`node tools/facts.mjs --tokens` lists them), and `node tools/facts.mjs --check` names the file and line of any typed one.
- The tracked PDF and `output/pdf/Cascadian_Synergetics_combined.json` must come from the current sources. Changing the manuscript, the figure script, the screenshots in `docs/images/`, or any code a token or figure is computed from, means rendering again and committing the PDF with the change. Local CI cannot render (it has no TeX), so it compares digests instead and fails on a stale PDF.

## Rules the grove keeps

- **No right angles.** Trunks lean and taper, the UI uses circles, soft blobs and 120-degree hex chips, and the viewport edge dissolves into mist. The only squares belong to the incursions, which are the thing being resolved.
- **Show, don't tell.** No screen explains the theme. Rangers talk about boots, coffee, elk and slugs; the radio carries deadpan bulletins. Nothing in the text names right angles, tension, timelessness or tetrahedron arithmetic; the world shows them. The action button names the action ("Raise lanterns", "Kneel"), not the idea.
- **True geometry.** Any synergetic quantity the games show must hold. `tests/check.mjs` checks the quadray conversion, the jitterbug, the cube decomposition, the lattice addresses, the tally and the Ring's dial against the functions the field station runs, with the imported code as spliced; extend it when you add geometry.
- **No fail state.** The patrol cannot be lost. Tasks wait; the beat loops.
- **Comfort.** Respect `prefers-reduced-motion`: no head bob, glitch flicker, tremor shake or forced camera moves.
- **A stable grove.** The seeded `R()` builds the layout. Anything that moves or comes and goes (animals, birds, flakes, timers) uses `rand()`, so adding a wonder never shifts the trees, pins or cubes generated after it. To clear ground for something new, mark trees (as `t.cut` does for the road) and scale ferns to nothing, never skip a seeded draw.

## Testing in a browser

Serve the folder (`python3 -m http.server 8000`) and use the test hooks from the console:

- Storybook: `window.__oss.step(seconds)`, `teleport(x, z)`, `finishTasks()`, `act()`, `tap(x, y)`, `lattice()`, `nodeScreen(i)`, `ringVolume()`, `gaugeMarks()`, `selfTest()`, `quake()`, `quakeState()`, `autowalk(on)`, `mail()`, `visitor(show)`, `albino()`, `modules()`, `newt()`, `foxfire()` and `audioCheck(name, args, seconds, times)`. Its lattice edge, `LAT_EDGE`, is chosen so a whole number of lattice periods closes around the 480 m loop; keep it that way if `LOOP` changes.
- Field station: `window.__fs.step(seconds)`, `teleport(x, z, yaw)`, `face(x, z)`, `lookAt(x, y, z)`, `act()`, `finishTasks()`, `info()` for draw calls and triangles, `ivmCheck()`, `quadCheck(x, y, z)`, `countFrames(ms)`, `visitor()`, `lattice()` (opacity, gazed node, marks, count, past counts), `nodeWorld(i)`, `ringVolume()`, `gaugeMarks()`, `selfTest()`, `vista()`, `sundown()`, `quake()` and `quakeState()`, `elk()`, `murrelets(callIn)`, `spectre()`, `foxfire()`, `modules()`, `newt()`, `autowalk(on)`, `mail()`, `car(callIn)`, `roadside()` (stumps, cleared trees, anything solid left on the asphalt), and `audioCheck(name, args, seconds, times)`.

To check the sounds without hearing them, run `await __fs.audioCheck(...)` on the title screen, before Begin: it renders one `AU` method into an `OfflineAudioContext` and returns its RMS, peak and strongest frequency at the times you ask for. The tremor's rumble should sit below 100 Hz, a singing mast should show its three notes in turn, the bugle should rise to its top note and fall back, the murrelet call should sit near 2.3 to 3.1 kHz.

To try the tally: `step(9)` to let the lattice appear, then for four nodes `lookAt(...nodeWorld(i))`, `step(0.05)`, `act()`, and read `lattice()` after a few more seconds of `step`.

A hidden tab stops `requestAnimationFrame`, so drive time with `step()` and read state rather than trusting a screenshot of a hidden page.

## Where the layout lives

- Storybook: the beat is a <!-- n:sbLoop -->480<!-- /n --> m loop (`LOOP`); places are listed in `ZONES`; objectives in `CUBES`, `MASTS`, `SLUGS`, `INSIG`.
- Field station: the Ring sits at the origin and the beat circles it at `BEAT_R` (48 m); places are constants near the top (`HQ`, `LOOKOUT`, `POOL`, `LAMP`, `CREEK`, `TETPOOL`, `ALBINO`). The wonders are `IVM` (the stillness lattice), `TALLY_OBJ` and `updTally` (marks and counting), `VE`, `GAUGE_MARKS` and `GAUGE_FULL` (the Ring and its dial), the instrument rail in the HQ block, `VISTA` and `SUNDOWN` (the mountain and the red sun from Lookout Rise), `startQuake` and `updQuake` (the tremor and the singing masts), `ELK` and `updElk` (the herd in the lookout clearing), `MURRELETS`, `ASH` with `veSolid`, `MAILBOX` with `openMail` and `updMail`, and `ROAD`, `ROAD_CURVE`, `roadDist`, `DINER_OBJ`, `DOT`, `CAR` with `updRoadside` (Highway 101 and the diner), `SPECTRE` (the Brocken spectre), `FOXFIRE`, `MODULES` and `NEWT`.
