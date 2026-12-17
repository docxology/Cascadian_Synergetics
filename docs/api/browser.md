# Browser hooks and persistence

[Storybook](../../src/storybook.html) installs `window.__oss`.
[Field Station](../../src/field-station.html) installs `window.__fs`.
These play-testing interfaces expose live scene state. Calls that move the
player, advance time, or finish tasks can change the current patrol.

| Entry point | Behavior |
| --- | --- |
| `step(seconds)` | Advances simulation in fixed steps and draws the resulting frame. |
| `teleport(x, z)` on Storybook | Moves the player, wrapping the horizontal coordinate and clamping depth to the playable band. |
| `teleport(x, z, yaw?)` on Field Station | Assigns horizontal position and optionally yaw. |
| `lattice()` | Reports the visible lattice, current node, marks, and tally. Field Station also reports the lattice position. |
| `ringVolume()`, `gaugeMarks()` | Read the displayed volume and return a copy of the gauge marks. |
| `selfTest()` | Reports passed and total geometry checks. Field Station also includes their names. |
| `finishTasks()` | Marks the cube, mast, and slug tasks complete and updates the scene. |
| `nodeScreen(index)` on Storybook | Returns projected coordinates and a quadray address, or `null` for an absent index. |
| `quadCheck(x, y, z)` on Field Station | Returns the quadray, its Cartesian reconstruction, and the non-negative and zero-component checks. |
| `ivmCheck()` on Field Station | Reports the degree at the centre and the distinct edge lengths computed from the lattice geometry. |
| `audioCheck(name, args, duration, times)` | Asynchronously measures an internal sound method in an offline Web Audio context. Returns RMS, peak, loudest time, strongest frequency, and time/frequency pairs, or an error object if the browser lacks offline audio. |

Both pages attempt to save and restore patrol state using browser-local
storage. Storage errors leave the current tab playable. When the artifact
host exposes `window.claude.hot`, the page can register a snapshot callback
with `snapshot(fn)` and defer start to `ready(fn)`. The standalone page
starts directly when the host callback is absent.

The [paper screenshot workflow](../development.md#paper-screenshots) exercises
the hooks in a seeded headless browser and records the two scene captures.
