# ChatSage 文档

ChatSage 是一个保持最小真实命令面的 ChatArch Python CLI package scaffold。

## CLI 树

运行 `chatsage --tree` 查看带参数签名的完整注册树，或运行 `chatsage --tree-brief` 查看省略签名的同一命令面。当前 CLI 是 root-only；详情见 [CLI 树](cli-tree.md)。

## 本地预览

```bash
pip install -e ".[docs]"
mkdocs serve
```
