# 工程简报 · SY02-158 朗兰兹纲领 III：周期、L-函数与相对迹公式

- 认领：2026-12-15，用户指定底本（微信收到的 AMS PSPM 112.3 书稿）。
- 工程号：SY02-158（SY02-157 已占用，取下一个空号）。
- 数据集合：`datasets/sy02-158/`，卡 id 前缀 `sy02-158/`。
- 规模：455 PDF 页；8 篇独立讲义，印刷页 3–441；印刷页 = PDF 页 − 13。
- 产出：8 篇各一轨，共 **109 张 JSON 资料卡**（97 concept + 12 derivation），
  全部 `status=dev`、`rights=rewritten`；逐卡 quote 对 PDF 页文本层机械校验 0 error；`card_spec_check --strict` hard=0 warn=0。
- 工作方式：lead 抽页/建脚手架/定 schema/终验；8 个写卡子代理并行（a1、a4、a6 为 max，其余 high）；
  复核阶段再派 2 个复核子代理（max）逐篇回原文页抽检并修正；lead 完成交叉链接、最终验收与 push。
- 原文 PDF 与逐页抽取文本按 L4 不入库；详见 `工程文件/work/验收报告.md`。

- 2026-12-15 01:30–02:30 追加中文翻译源码工程：`源码/main.tex` + `preamble.tex` + `front/translator.tex` + 21 个 `chunks/ch-aN-MM.tex`（八篇全篇，按节边界切块，共 436 个逐页印刷页锚，覆盖印刷页 3–441）。由 21 个分块译者（high）并行翻译，lead 统一处理 preamble/编译错误；xelatex 三遍编译 0 error / 0 undefined / 0 missing char（初版本地 396 页）。按用户要求只提交 `.tex` 源码，不提交编译 PDF。
- 2026-12-21 交付前独立复核返修：修复 12 个译文分块的接缝重复、整段漏译、符号/下标错误及 19 处句中强制分段；修复并同步 7 张资料卡（含 2026-12-15、2026-12-21 日审台账所列 2 项）。重编译本地 394 页，0 error / 0 undefined / 0 missing char；109 卡逐字引文、strict 规范、索引、页码地图与叙述体一致性全通过。原文 PDF 与抽取文本仍未入库，详见验收报告 §9。
