# Local commands

Run these commands from the repository root. The local Node gate requires
Node 20 or later and uses the committed fixtures.

| Command | Inputs and effects |
| --- | --- |
| `node tools/build.mjs [--check]` | Uses shared code and vendored sources to regenerate the spliced and standalone pages. `--check` reports stale files without writing them. |
| `node tests/check.mjs` | Checks the working copy's page syntax, geometry, vendored fixtures, screenshot records, and manuscript source stamp. |
| `node tools/ci.mjs [--rev SHA] [--receipt-dir DIR]` | Tests a clean export of the selected commit, defaulting to `HEAD`. Receipts are named by commit and must be outside the checkout. It checks the locked vendor origins when both upstream clones are available. |
| `node tools/vendor.mjs [--upstream]` | Checks tracked vendor files; `--upstream` also checks their Git objects in local upstream clones. Follow [the import update workflow](../imports.md#updating-the-imports) for writes. |
| `node tools/facts.mjs --tokens` or `--series` | Prints JSON for token hydration or figure generation. `--check` validates the sources and the archived PDF stamp. |
| `python3 scripts/build.py --template-root PATH` | Runs the figure producer, hydrates the manuscript, registers the validation evidence, renders the PDF, checks the render and writes its stamp. Use a disposable checkout and the pinned Template described in [the manuscript build guide](../manuscript-build.md). |
| `node scripts/capture_screenshots.mjs --set paper` | Replaces the two manuscript frames and capture record in `docs/images/`. This producer needs Chrome or Chromium and network access for browser assets. |

The manuscript build uses the already tracked captures. The capture producer
runs separately when a game change affects a pictured scene. Verify the
fresh PDF with Template Stage 04 as shown in the [pinned build guide](../manuscript-build.md).
