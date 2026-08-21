<div align="center">
    <a href="https://pypi.python.org/pypi/ChatSage">
        <img src="https://img.shields.io/pypi/v/ChatSage.svg" alt="PyPI version" />
    </a>
    <a href="https://github.com/ChatArch/ChatSage/actions/workflows/ci.yml">
        <img src="https://github.com/ChatArch/ChatSage/actions/workflows/ci.yml/badge.svg" alt="Tests" />
    </a>
    <a href="https://arch.gh.wzhecnu.cn/ChatSage/">
        <img src="https://img.shields.io/badge/docs-mkdocs-blue.svg" alt="Documentation" />
    </a>
</div>

<div align="center">

[English](README.en.md) | [简体中文](README.md)
</div>

# ChatSage

ChatSage is a ChatArch Python CLI package scaffold. Its public CLI is intentionally root-only until real Sage capabilities are implemented and registered.

## Quick Start

```bash
pip install ChatSage
chatsage --help
chatsage --version
chatsage --tree
chatsage --tree-brief
```

## Current CLI Tree

The full and brief trees are identical while there are no business-command parameters:

```text
chatsage
├── --help  # Show this message and exit.
├── --version  # Show the version and exit.
├── --tree  # Print the registered CLI tree and exit.
└── --tree-brief  # Print the registered CLI tree without parameter signatures and exit.
```

## CLI Contract

- The root is explicitly named `chatsage` and exposes `--version`, `--tree`, and `--tree-brief`.
- `chatstyle>=0.2.0,<0.3.0` renders both trees from the registered Click surface; there is no package-local renderer.
- The scaffold `hello` demo command was removed and is not retained as a public compatibility surface.
- The package currently has no env/profile/config behavior, so it does not depend on ChatEnv. Future configuration must use a typed provider and ChatEnv-managed storage paths.

## Layout

- `src/`: package source code
- `tests/code-tests/`: code tests and migrated historical tests
- `tests/cli-tests/`: real CLI tests, doc-first
- `tests/mock-cli-tests/`: mock/fake CLI tests, doc-first
- `docs/`: long-lived project docs built by mkdocs

## Development Notes

See `DEVELOP.md`, `AGENTS.md`, and the [CLI tree documentation](docs/cli-tree.en.md) before expanding the scaffold.
