# API index — Cascadian Synergetics

Cascadian Synergetics ships two standalone browser games and Node tooling; it
has no application server, HTTP API, or published npm package.

| Interface | Document | Source |
| --- | --- | --- |
| Game test hooks, persistence, artifact host | [browser.md](browser.md) | `src/field-station.html`, `src/storybook.html` |
| Shared geometry functions and checked CommonJS exports | [geometry.md](geometry.md) | shared geometry blocks, `vendor/`, `tools/` |
| Build, validation, and manuscript commands | [tooling.md](tooling.md) | `tools/build.mjs`, `tools/ci.mjs`, `tools/facts.mjs`, `scripts/` |
| Repository overview and game map | [../README.md](../README.md) | `README.md`, `package.json` |

Local checks run with `npm test`; `npm run ci` verifies an exported tree.
