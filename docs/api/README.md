# Interfaces

Cascadian Synergetics ships two browser pages. It has no application server,
HTTP API, or published npm package. The Node programs work with the checkout
and its local build artifacts.

- [Browser hooks and persistence](browser.md) documents the two games' test
  surfaces and the optional artifact host integration.
- [Shared geometry](geometry.md) describes the internal functions used by the
  games and the checked CommonJS exports.
- [Local commands](tooling.md) describes the build, validation, and manuscript
  interfaces.

For end-to-end verification, follow [Develop and verify](../development.md)
and [Build the paper](../manuscript-build.md).
