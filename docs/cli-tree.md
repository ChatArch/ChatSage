# CLI 树

ChatSage 使用共享的 `chatstyle.add_tree_option()` 从真实注册的 Click command surface 生成命令树：

- `chatsage --tree` 显示参数签名，适合接口审查。
- `chatsage --tree-brief` 保留同一组节点和说明，但省略参数签名。

当前 CLI 是 root-only，没有业务命令参数，因此完整和简洁视图相同。这个页面不能手写未来命令。

## 完整命令树

```text
chatsage
├── --help  # Show this message and exit.
├── --version  # Show the version and exit.
├── --tree  # Print the registered CLI tree and exit.
└── --tree-brief  # Print the registered CLI tree without parameter signatures and exit.
```

## 简洁命令树

```text
chatsage
├── --help  # Show this message and exit.
├── --version  # Show the version and exit.
├── --tree  # Print the registered CLI tree and exit.
└── --tree-brief  # Print the registered CLI tree without parameter signatures and exit.
```

## 当前状态

| 入口 | 状态 | 说明 |
| --- | --- | --- |
| `chatsage --help` | 已实现 | 显示根命令帮助。 |
| `chatsage --version` | 已实现 | 显示已安装包版本。 |
| `chatsage --tree` | 已实现 | 显示包含参数签名的真实注册树。 |
| `chatsage --tree-brief` | 已实现 | 显示省略参数签名的同一注册树。 |
| `chatsage hello` | 已移除 | 模板 demo 命令，不作为公开兼容面保留。 |
| Sage 业务子命令 | 尚未实现 | 只有真实能力实现后才加入 CLI。 |

## 更新规则

新增真实命令时，先更新 Click 注册面和测试，再运行 `chatsage --tree` 与 `chatsage --tree-brief` 回填 README 与本页。
