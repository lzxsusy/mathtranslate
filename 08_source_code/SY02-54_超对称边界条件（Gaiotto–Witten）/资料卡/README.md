# 资料卡（本工程）

本工程的系统资料卡**不放在这里**，而是放在仓库的机器可读卡集目录：

- 卡集：[`datasets/gw08/`](../../../datasets/gw08/)
- 规模：64 张（51 概念 + 13 推导），覆盖 §1–§4，每节 1–3 张推导卡
- 口径：印刷页 + `pdf_pages = pages + 1`、逐字英文 `quote`、指向本工程 `源码/chunks/ch-aN-MM.tex` 的 anchor；`rights = rewritten`、`status = dev`
- 与旧卡集的关系：`datasets/ggl21/` 是同一篇论文旧流水线的 13 张卡（9 概念 + 4 推导，无译文），本集是阶段 2 的系统卡，两者并存、互不覆盖

校验命令（仓库根目录）：

```bash
python tools/card_spec_check.py --set gw08 --strict
python datasets/gw08/tools/check_quotes.py
python datasets/gw08/tools/check_anchors.py
python datasets/gw08/tools/gen_index.py --check
python datasets/gw08/tools/gen_map.py --check
```

本目录之所以留空，是为了避免同一批 JSON 在仓库里出现两份副本；叙述体的导读、符号约定与译者说明见 `源码/front/` 与本工程 `README.md`。
