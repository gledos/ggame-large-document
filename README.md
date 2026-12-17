# ggame-large-document（已合并）

2026年12月17日起，本分站的内容已合并进主站 [游戏和谐 Wiki](https://ggame.gledos.science/)（仓库 [gledos/ggame](https://github.com/gledos/ggame)）：

| 分站旧地址 | 主站新地址 |
|---|---|
| `gld.gledos.science/APP侵害用户权益专项整治行动/…` | `ggame.gledos.science/punish/APP侵害用户权益专项整治行动/…` |
| `gld.gledos.science/游戏审批结果/…` | `ggame.gledos.science/allowlist/游戏审批结果/…` |

本仓库现在只用来让旧链接继续可用：`make_redirects.py` 按 `moved.txt` 给每个旧页面生成跳转页（保留 `#锚点`），
其他旧地址由 `404.html` 按前缀猜测新地址。推送到 `main` 后，GitHub Actions 会把跳转页发布到 `gh-pages` 分支。

合并前的 Markdown 原文仍在 git 历史里。以后请直接在主站仓库编辑这些页面。
