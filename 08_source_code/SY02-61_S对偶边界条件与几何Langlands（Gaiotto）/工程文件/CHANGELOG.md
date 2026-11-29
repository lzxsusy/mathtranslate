# CHANGELOG

## 2026-11-29 v1.0

- 建项：Gaiotto, *S-duality of boundary conditions and the Geometric Langlands program*，arXiv:1609.09030v2 [hep-th]，57 页；正文原书页 1–54。
- 完成 7 个 chunk 的中译注：`源码/chunks/ch01.tex`–`ch07.tex`；`源码/main.tex` 汇总，`源码/preamble.tex` 提供宏与环境。
- 全篇编译 47 页：0 error、0 Missing character、0 multiply defined；3 处 Underfull（main.tex 33–34、ch01 156–157、ch07 122–123）。
- 字体修正：`fontset=fandol` 在本机不嵌入中文字体，PDF 中文空白；改为 `fontset=windows` 后 `SimSun`/`SimHei` 正常嵌入。
- 附录编号修正：`\ctexset` 的 section/subsection/subsubsection 改用 `\thesection` 与 `\thesubsection`，附录小节正确显示 A.1、B.1、B.3.1。
- 去重：ch05 尾部与 ch06 开头重复的 B.15–B.19 只保留 ch06 版本。
- 资料卡：`datasets/gaiotto16/` 共 30 张 `concept` 卡；`card_spec_check --strict` 为 `cards=30 hard_cards=0 warn_cards=0`；`index.jsonl`、`verification.jsonl`、`md/` 已生成。
- 工程文档：`BRIEF.md`、`STYLE_GUIDE.md`、`资料卡/` 五件套、`03_translations_meta/SY02-61/投稿信息.md`、`RELEASE_REGISTER.csv` 登记。
- 状态：v1.0 待上传。
