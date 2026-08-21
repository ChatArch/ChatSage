# CLI Tree

ChatSage uses the shared `chatstyle.add_tree_option()` integration to generate command trees from the real registered Click command surface:

- `chatsage --tree` includes parameter signatures for interface review.
- `chatsage --tree-brief` preserves the same nodes and descriptions without parameter signatures.

The CLI is currently root-only and has no business-command parameters, so the full and brief views are identical. This page must not invent future commands.

## Full Command Tree

```text
chatsage
├── --help  # Show this message and exit.
├── --version  # Show the version and exit.
├── --tree  # Print the registered CLI tree and exit.
└── --tree-brief  # Print the registered CLI tree without parameter signatures and exit.
```

## Brief Command Tree

```text
chatsage
├── --help  # Show this message and exit.
├── --version  # Show the version and exit.
├── --tree  # Print the registered CLI tree and exit.
└── --tree-brief  # Print the registered CLI tree without parameter signatures and exit.
```

## Current Status

| Entry | Status | Notes |
| --- | --- | --- |
| `chatsage --help` | Implemented | Shows root command help. |
| `chatsage --version` | Implemented | Shows the installed package version. |
| `chatsage --tree` | Implemented | Shows the registered tree with parameter signatures. |
| `chatsage --tree-brief` | Implemented | Shows the same registered tree without parameter signatures. |
| `chatsage hello` | Removed | Template demo command; not retained as a public compatibility surface. |
| Sage business subcommands | Not implemented | Add them only after real capabilities exist. |

## Update Rule

When real commands are added, update the Click registration and tests first, then run `chatsage --tree` and `chatsage --tree-brief` to refresh README and this page.
