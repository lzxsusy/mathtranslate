# HANDOFF · SY02-154 正特征下的几何 Langlands 对应：从特征零出发

## 状态

- 2026-12-14：翻译、编译、资料卡五件套、验收入库完成（lead 验收）。
- 成品：`成品/SY02-154_正特征下的几何Langlands对应：从特征零出发.pdf`（84 页，21724 汉字，926,662 字节，sha256 前 16 位 `18bc6959b6dfd081`）。
- 源码：`源码/main.tex` + `chunks/ch01–ch10.tex` + `refs.tex`。
- 资料卡：`资料卡/` 五件套（01 共 20 条、02 共 25 条）。

## 如何构建

```
cd 源码
xelatex main.tex   # 三遍
```

## 验收实测

- xelatex 三遍：0 error / 0 Overfull / 0 Underfull / 0 Missing character；成品 84 页。
- `translate_kit.py gate`：通过（通读笔记录、疑点未解=0、术语/定义已登记、契约已审、通读早于落笔）。
- `translate_kit.py check`：全部通过（黑名单 0、译注来源缺失 0、引用闭合、无残留）。
- 数学片段对照：10/10（或 9/9）块 missing=0；`verify_chunk.py` 逐块 OK。
- `check_delivery.py`：通过（BRIEF/HANDOFF/成品/五件套/meta/版权齐）。

## 已知/遗留

- 疑点清单仍有 2（SY02-154）/3（SY02-155）条「待核」术语，已在译注中保留英文并括注、记入 `资料卡/04-术语文献勘误.md`；未解=0。
- 未建 `datasets/sy02154` / `sy02155` JSON 卡集（按本批范围只交付工程内五件套；如需发布集，后续按 23 号规范补 JSON 卡并跑 `card_spec_check --strict`）。
- 仓库全量 `make_stats.py --check` / `check_manifest` / `check_compliance.py` 有既有未提交改动或无关缺失文件影响，本工程验收以单工程 gate/check/check_delivery 为准；提交时只 add 本任务路径。
