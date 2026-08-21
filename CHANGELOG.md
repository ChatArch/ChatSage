# Changelog

## 2026-08-22 - 0.1.1

### Added

- Added top-level `chatsage --version`, `chatsage --tree`, and `chatsage --tree-brief`.
- Added registered-tree tests, bilingual CLI tree documentation, and installed console-script CI readbacks.

### Changed

- Made the public `chatsage` root name explicit and moved tree rendering to ChatStyle `add_tree_option()`.
- Required `chatstyle>=0.2.0,<0.3.0`, removed unused ChatEnv, and bounded Click and MkDocs dependencies.
- Removed the scaffold `hello` demo command so the CLI reports only implemented capabilities.
- Hardened the release workflow to publish only default-branch tags through OIDC.
