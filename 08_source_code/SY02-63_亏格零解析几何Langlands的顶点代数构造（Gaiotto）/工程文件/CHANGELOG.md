# 变更记录 —— SY02-63

## 2026-11-30 v1.0（首次交付）

### 底本与准备

- 底本：arXiv:2110.02255v2 [hep-th]，33 页；`prep` 六块（ch01 p001–006 … ch06 p031–033），全书约 31,075 tok。
- 文本层修复：上下标压平（`Vsl2,3`→$V_{\mathfrak{sl}_2,3}$、`sl(2)−2`→$\mathfrak{sl}(2)_{-2}$、`CP2n−1`→$\mathbb{CP}^{2n-1}$、`Z+βγ 0`→$Z^{+\beta\gamma}_0$、`eλtAλ`→$e^{\lambda^t A\lambda}$、`detβγ`→$\det_{\beta\gamma}$）、公式跨行重排、控制字符括号复原、Lamé 重音复原。

### 译文

- `源码/chunks/ch01.tex`–`ch06.tex` 六块，43,240 字符；96 条编号公式、5 条脚注、10 条参考文献。
- 三条译注：§2.6 原文两处“(2.43)”编号疑似笔误；§3.3 (3.20) 右端漏写 `=0`；§5.1 (5.7) 左端下标原文作 4、应随 $n$ 变化。
- 排版：§4 与 §5.1 标题用 `\texorpdfstring` 消除 hyperref 书签警告；(3.24) 用 `\resizebox` 防溢出。

### 质检

- `xelatex` 三遍：0 error、0 Overfull、0 Missing character、0 undefined；27 页；2 处 Underfull（`ch04.tex:34--36` badness 1622、`ch05.tex:109--110` badness 4713，长公式行距伸缩，接受）。
- `translate_kit.py gate`：通过。
- `translate_kit.py check`：6 chunk / 43,240 字符；黑名单 0；译注来源缺失 0；引用闭合；无残留标记；术语表 66 条（16 条未出现在译文，属预留术语）。

### 交付

- 成品：`工程文件/成品/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）_中译注本.pdf`（27 页，491,002 B）。
- 投稿信息：`03_translations_meta/SY02-63/投稿信息.md`。
- RELEASE_REGISTER 行、`_meta/每日翻译计划.tsv`、`_meta/几何Langlands讲座清点.tsv`、站点与统计。
- 资料卡：待补（下一步）。

### 资料卡（2026-11-30）

- 新建 `datasets/gaiotto21/`：`cards/concepts/` 30 张 concept 卡（A 批 §1–§2.2、B 批 §2.2–§3.1、C 批 §3.2–§5.1），`index.jsonl`、`verification.jsonl`、`md/` 全部生成。
- `tools/cardlib.py` 自动锚定 `工程文件/work/pages/pNNN.txt` 并核对逐字引文；页码口径“印刷页 = PDF 页 − 1”。
- `python tools/card_spec_check.py --set gaiotto21 --strict` → `cards=30 hard=0 warn=0`。
- 工程内 `资料卡/`：`00-速览`、`01-结果清单`、`02-论证地图`、`03-条款索引`、`04-术语文献勘误`、`05-原文勘误详注`。
- 投稿信息“资料卡”条目、BRIEF 同步更新。
