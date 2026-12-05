# STATUS —— SY02-93 Nahm 与 Bogomolny 方程及几何 Langlands（Witten 2009）

更新时间：2026-12-05

## 一、总状态

| 项 | 状态 |
|---|---|
| 底本通读 | ✅ 37 页逐页读完（文字层 + 170 dpi 页面图逐页核对公式与图），`work/通读笔记.md`（三句话主旨 / 论证地图 / 体裁与引用 / 阅读顺序） |
| 疑点清单 | ✅ 35 条（概念 12、术语 2、记号 8、跳步 5、笔误 6、歧义 2），**未解 0**，全部「已解」 |
| 术语表 | ✅ 164 条，先冻结后动笔 |
| 全文翻译 | ✅ 摘要 + §1（1.1–1.5）+ §2（2.1–2.12）+ §3（3.1、3.1.1、3.2、3.3、3.3.1、3.4、3.5）+ 致谢 + 参考文献 [1]–[26] + 作者地址 |
| 图 | ✅ 图 1–6 全部 TikZ 重画（ch-02 1 幅、ch-03 1 幅、ch-04 1 幅、ch-05 3 幅） |
| 编译 | ✅ 三遍通过，**38 页**，0 error / 0 Overfull / 0 缺字 / 0 undefined |
| lint | ✅ **0 issues**，37 个 `\ysrc` 页锚，1–37 无缺页、无重复、递增 |
| 资料卡 | ✅ `datasets/wit09/` 36 张（概念 27 + 推导 9），`--strict` hard=0 / warn=0 |
| quote/anchor 校验 | ✅ `check_quotes.py`：38 条引文，0 失败 |
| index/MAP | ✅ 与卡片一致（36 张） |
| 成品 | ✅ `deliverable/SY02-93_Nahm与Bogomolny方程及几何Langlands_译注本.pdf` |
| git / 台账 | ⛔ 未提交、未改 `RELEASE_REGISTER.csv`（按任务约定由主控处理） |

## 二、编译记录

```
xelatex main.tex   ×3（删 aux/toc/out 后重跑）
Output written on main.pdf (38 pages).
^! 计数: 0
Overfull \hbox: 0
Missing character: 0
undefined: 0
```

- 引擎：MiKTeX-XeTeX（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe`）。
- 版式：A4，ctexbook，`fontset=windows`；页边 `\ysrc` 小字为底本印刷页（= PDF 页）。
- 页码分布：1 扉页、2 扉页背面、3 目录、4–6 导读、7–10 译者说明、11–38 正文。
- 底本 37 页 → 成品正文 28 页：中文比英文紧凑，多个印刷页可落在同一成品页（映射表见 `README.md` 第五节，由 PDF 命名目的地机械导出）。
- 详表见 `reports/编译报告.md`。

## 三、lint 记录

`python 工程文件/lint.py` → `reports/lint.md`：

| 项 | 值 |
|---|---|
| 扫描 tex | 11 |
| 总行数 | 1269 |
| 问题 | 0 |
| 页锚 | 37（印刷页 1–37） |
| 缺页 / 重复 / 顺序 | 无 / 无 / 递增 |
| 原注 `\yz` | 10 |
| 译者注 `\tn` | 6 |

检查项：禁用句式三条（被…所、进行…的、对于…而言）、旧术语映射（相干层→凝聚层、派生范畴→导出范畴、模栈→模叠、圆环空间→环路空间、配价→配边）、`\cite` 禁用、环境配平、页锚覆盖、前言区不得出现页锚。
修过一处：`front/translator.tex` 第三节原本把禁用译法的对照表原样列出，被 lint 判为「旧术语」，改为不逐一罗列后归零。

## 四、资料卡（`datasets/wit09/`）

- 36 张：概念 27（§1 6 / §2.1 1 / §2.2 1 / §2.3 1 / §2.4 1 / §2.5 1 / §2.6 2 / §2.7 1 / §2.8 2 / §2.9 2 / §2.10 1 / §2.11 1 / §2.12 1 / §3.1 1 / §3.2 1 / §3.3 1 / §3.3.1 1 / §3.4 1 / §3.5 1），推导 9。
- 每张卡：`sources.pages` 为印刷页 1–37，`pdf_pages = pages`，`quote` 逐字英文（单行、可在底本中逐字命中），`anchor` 指向本译本 `源码/chunks/ch-0N.tex:L起-L止` 且落在该页 `\ysrc` 页界内（页界可跨文件，校验器按 chunk 顺序建全局页界表）。
- `track` 用论文节号（`§1`…`§3.5`），共 19 个，不是旧集的字母轨。
- 与旧集 `datasets/ggl09` 的口径差异（页码基准、track、quote/anchor 规范、记号）写在 `datasets/wit09/NOTES.md`，`datasets/wit09/README.md` 指向 ggl09；**ggl09 未被改写或删除，一个字节未动**。

## 五、遗留待核项

1. **卡集 `status` 全部为 `dev`**：按规范需人类复核后才可升 `checked`；`quote` 已机械核验逐字命中，但 `summary`/`key_points` 的表述仍需人工看一遍，尤其 §3.3（$Q^2=V$ 与 $\Z_2$ 分级）与 §3.4（Kronheimer 唯一性）那几张。
2. **两条译者注的解释仍需人核**（详见 `datasets/wit09/NOTES.md` 第 4 节）：Q-12（$\sigma^\vee$ 鬼数为 2 与 $\Spin(2)$ 生成元系数 2 是否同源）、Q-20（Coulomb 定律按三维理解是否符合作者本意）。
3. **底本笔误一律按作者显然意图翻译并登记**（`work/疑点清单.tsv` Q-03/Q-04/Q-18/Q-19/Q-22/Q-23/Q-24/Q-27/Q-34）：$H^{2i}(\MM)$ 与 $H^{2d_i}(\MM)$ 自相矛盾、`phenonomenon`、式 (2.15) 左端漏 $\vee$、`can arises`、`Wlson`、`has a obvious`、`this is no`、`super-Yang Mills`、参考文献 [2] 的 `arXiv:0802:0999`。若后续拿到作者修订版，需回头核对。
4. **图 6 为示意性重画**：底本是手绘风格的三组线（左组 2→1、中组 1、右组 3→1 的融合），结构对，但线条未逐像素复刻。
5. **成品页 38 没有页锚**属正常：它只承载底本印刷页 37 的参考文献尾部与作者地址。
6. **台账与提交**：按任务约定不改 `RELEASE_REGISTER.csv`、不 git 提交，留给主控统一处理；`版权与署名.md` 已按模板手写。

## 六、目录清点

```
源码/main.tex、preamble.tex、front/{preface,translator}.tex、chunks/ch-01…ch-07.tex（11 个 tex）
工程文件/{BRIEF.md, STATUS.md, build.bat, lint.py, work/×3, reports/×2}
deliverable/SY02-93_Nahm与Bogomolny方程及几何Langlands_译注本.pdf
README.md、版权与署名.md
datasets/wit09/{README.md, SCHEMA.md, MAP.md, NOTES.md, terms.tsv, index.jsonl,
                cards/concepts/×27, cards/derivations/×9, tools/×7}
```
