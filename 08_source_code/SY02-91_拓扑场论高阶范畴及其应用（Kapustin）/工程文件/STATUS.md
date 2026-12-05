# STATUS —— SY02-91 拓扑场论、高阶范畴及其应用（Kapustin 2010）

更新时间：2026-12-05

## 一、总状态

| 项 | 状态 |
|---|---|
| 底本通读 | ✅ 22 页逐页读完，`work/通读笔记.md`（三句话主旨 / 论证地图 / 体裁与引用 / 阅读顺序） |
| 疑点清单 | ✅ 26 条（概念、术语、记号、跳步、笔误、歧义六类），**未解 0**，全部「已解」 |
| 术语表 | ✅ 95 条，先冻结后动笔 |
| 全文翻译 | ✅ §1–§5 + 致谢 + 参考文献 [1]–[39] + 作者地址 |
| 图 | ✅ 图 1–9 全部 TikZ 重画 |
| 编译 | ✅ 三遍通过，**23 页**，0 error / 0 Overfull / 0 缺字 / 0 undefined |
| lint | ✅ **0 issues**，22 个 `\ysrc` 页锚，1–22 无缺页、无重复、递增 |
| 资料卡 | ✅ `datasets/kap10/` 34 张（概念 27 + 推导 7），`--strict` hard=0 / warn=0 |
| quote/anchor 校验 | ✅ `check_quotes.py`：34 条引文，0 失败 |
| index/MAP | ✅ 与卡片一致（34 张） |
| 成品 | ✅ `deliverable/SY02-91_拓扑场论高阶范畴及其应用_译注本.pdf` |
| git / 台账 | ⛔ 未提交、未改 `RELEASE_REGISTER.csv`（按任务约定由主控处理） |

## 二、编译记录

```
xelatex main.tex   ×3（删 aux/toc/out 后重跑）
Output written on main.pdf (23 pages).
^! 计数: 0
Overfull \hbox: 0
Missing character: 0
undefined: 0
Underfull \vbox: 2（badness 10000，短页留白）
```

- 引擎：MiKTeX-XeTeX（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe`）。
- 版式：A4，ctexbook，`fontset=windows`；页边 `\ysrc` 小字为底本印刷页（= PDF 页）。
- 页码分布：1 扉页、2 空白、3 目录、4–5 导读、6–8 译者说明、9–23 正文。
- 详表见 `reports/编译报告.md`。

## 三、lint 记录

`python 工程文件/lint.py` → `reports/lint.md`：

| 项 | 值 |
|---|---|
| 扫描 tex | 10 |
| 总行数 | 880 |
| 问题 | 0 |
| 页锚 | 22（印刷页 1–22） |
| 缺页 / 重复 / 顺序 | 无 / 无 / 递增 |
| 原注 `\yz` | 10 |
| 译者注 `\tn` | 7 |

检查项：禁用句式三条（被…所、进行…的、对于…而言）、旧术语映射（相干层→凝聚层、派生范畴→导出范畴、模栈→模叠、配价→配边）、
`\cite` 禁用、环境配平、页锚覆盖、前言区不得出现页锚。

## 四、资料卡（`datasets/kap10/`）

- 34 张：概念 27（§1 2 / §2.1 3 / §2.2 4 / §2.3 3 / §3.1 5 / §3.2 2 / §4.1 2 / §4.2 3 / §5 3），推导 7。
- 每张卡：`sources.pages` 为印刷页 1–22，`quote` 逐字英文（单行、可在底本中逐字命中），
  `anchor` 指向本译本 `源码/chunks/ch-0N.tex:L起-L止` 且落在该页 `\ysrc` 页界内。
- `track` 用论文节号（`§1`…`§5`），不是旧集的 A/B/C。
- 与旧集 `datasets/ggl20` 的口径差异（页码基准、track、quote/anchor 规范）写在 `datasets/kap10/NOTES.md`，
  两集 README 互链；**ggl20 未被改写或删除**。

## 五、遗留待核项

1. **卡集 `status` 全部为 `dev`**：按规范需人类复核后才可升 `checked`；`quote` 已机械核验逐字命中，
   但 `summary`/`key_points` 的表述仍需人工看一遍（尤其 §3.2 矩阵分解与 Maurer–Cartan 那几张）。
2. **底本笔误已按作者显然意图翻译并在译注中说明**（记入 `WORK/疑点清单.tsv` Q-09/Q-14/Q-20 等）：
   `two application`、`writiing`、引号不配对、`is supposed to assigns`、`that that`、`Kaluza-Klien`、
   `bordims`、`holomoprhic`、`Dar-boux`、`Schouten-Nijenjuis`、`.i.e.`，以及原注 5 引「方程 (5)」按上下文应为 (3)。
   若后续拿到作者修订版，需回头核对。
3. **图 9 的两件「水管接头」**为示意性重画（底本是手绘风格三维图），拓扑结构对，但线条未逐像素复刻。
4. **`datasets/ggl20`** 属第三方 GGL 合集旧卡，本次只在 README 末尾加了一节指向 `kap10` 的说明，未改卡。
5. **台账与提交**：按任务约定不改 `RELEASE_REGISTER.csv`、不 git 提交，留给主控统一处理；
   `版权与署名.md` 已按模板手写（该工程尚未登记台账，登记后可用 `tools/stamp_copyright.py` 重新生成）。

## 六、目录清点

```
源码/main.tex、preamble.tex、front/{preface,translator}.tex、chunks/ch-01…ch-06.tex（10 个 tex）
工程文件/{BRIEF.md, STATUS.md, build.bat, lint.py, work/×4, reports/×2}
deliverable/SY02-91_拓扑场论高阶范畴及其应用_译注本.pdf
datasets/kap10/{README.md, SCHEMA.md, MAP.md, NOTES.md, terms.tsv, index.jsonl,
                cards/concepts/×27, cards/derivations/×7, tools/×3}
```
