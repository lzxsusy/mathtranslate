# STATUS —— SY02-57 量子几何朗兰兹对偶（Kapustin 2008）

更新时间：2026-12-17

版本：**v1.1**（据 arXiv e-print 源文件复校；初版 v1.0，2026-11-30）

## 一、总状态

| 项 | 状态 |
|---|---|
| 底本重新取得与核对 | ✅ arXiv:0811.3264v1 e-print（gzip 单文件 `mflat.tex`，1021 行，SHA-256 `cbdad098…84af8`）；arXiv PDF 18 页（SHA-256 `16bbf369…a1d10`）；只存本地，不入仓 |
| 全文翻译 | ✅ 完成（摘要、§1–§6.3、致谢、参考文献、作者信息）；v1.1 逐段对校，无整段/整句/原注/文献漏译；删 ch-a2 开头跨片重句 1 处 |
| 编译 | ✅ 清空中间产物后 XeLaTeX 连续三遍：**20 页**；0 error、0 Overfull hbox/vbox、0 Underfull hbox/vbox、0 Missing character、0 undefined、0 LaTeX/Package Warning |
| lint | ✅ 0 issues；扫描 tex 8、总行数 695；18 个 `\ysrc` 页锚，印刷页 0–17 无缺页、无重复、递增 |
| 脚注 | ✅ 连续 18 条 = 原注 5（`\on`，显示「原注：」）+ 译者注 13（`\tn`，显示「译者注：」）；无双前缀 |
| 资料卡 | ✅ `datasets/kp08/` 30 张（23 概念 + 7 推导），schema v1.0、内容 v1.1；`--strict` hard=0/warn=0/legacy=0 |
| quote/anchor 校验 | ✅ 35 sources，0 failures（用重新取得的 arXiv PDF 抽文复验） |
| index/MAP | ✅ `gen_index.py --check`、`gen_map.py --check` 均 OK（30 张） |
| 术语 | ✅ `工程文件/work/术语表.tsv` **61 条**（旧文档误计为 60）；已改 cocharacter/character 区分、lacing 取值、仿射丛记号 |
| 提交 | ✅ 已随 v1.1 提交推送 `origin/main`（只含本工程、kp08、SY02-57 投稿信息与 register 的 SY02-57 行） |

## 二、编译记录（v1.1 最终）

```
清除 main.aux/log/out/toc/pdf 后：
xelatex -interaction=nonstopmode -halt-on-error main.tex   ×3（退出码 0/0/0）
Output written on main.pdf (20 pages).
^!  0；Overfull \hbox 0；Overfull \vbox 0；Underfull \hbox 0；Underfull \vbox 0
Missing character 0；undefined 0；LaTeX Warning 0；Package Warning 0
```

- 引擎：MiKTeX-XeTeX 4.18（MiKTeX 26.5）。
- 版式：A4，ctexbook，`fontset=windows`；前置页 `\raggedbottom`；页边 `\ysrc` 小字为底本印刷页。
- 成品：`deliverable/SY02-57_量子几何朗兰兹对偶_译注本.pdf`，**20 页**，332843 字节，SHA-256 `4717d90b5e2f4126f0c7d43e68d2766693d86742311b309cfe757cdc6e92f82f`。
- PDF 页序：1 扉页；2 扉页背面；3 目录 i；4–5 导读 ii–iii；6–7 译者说明 iv–v；8 前置页末尾；9–20 正文/文献（自身页码 1–12，页边锚为底本印刷页 0–17）。
- v1.1 编译修订：删去未用的 `stmaryrd`/`bm`（旧版有 `U/stmry/b/n undefined` 字体警告，v1.0 报告漏记）；hyperref `bookmarks=false` 并入宏包选项，数学节标题用 `\texorpdfstring`；加 `\raggedbottom` 消除一条 Underfull \vbox。
- 工具说明：本次自动化终端直接调用 `cmd /c build.bat` 时 cmd 对 UTF-8 路径解析失败，未改 `build.bat`；实际以等价的三遍 `xelatex` 命令完成，数据取自最终 `main.log`。

## 三、lint 记录

`python 工程文件/lint.py` → `reports/lint.md`：

| 项 | 值 |
|---|---|
| 扫描 tex | 8 |
| 总行数 | 695 |
| 问题 | 0 |
| 页锚 | 18（印刷页 0–17） |
| 缺页 / 重复 / 顺序 | 无 / 无 / 递增 |

检查项：禁用句式（被…所、进行…的、对于…而言）、旧术语（相干层、模栈、派生范畴、圆环空间）、`\cite`、环境配平、`\ysrc` 页锚。另以脚本核对：主译文（去掉译者注后）方括号引用序列与底本 `\cite` 一致，参考文献 18 条。

## 四、译注结构

- 4 片：`ch-a1-01`（底本印0–4）、`ch-a2-01`（印5–9）、`ch-a3-01`（印10–13）、`ch-a4-01`（印14–17）。v1.1 行内修订，各片物理行数保持 81/131/96/93，kp08 anchor 不漂移。
- 公式编号 (1)–(8) 与底本一致；无编号定理，未自造编号。
- 脚注 18 条：原注 5 + 译者注 13；`\on`、`\tn` 只各加一次前缀。原注译自底本 `\footnote` 5 处。
- 参考文献 18 条；底本 [17] 重复作者已规范为一位，其余照录。
- 术语统一见 `work/术语表.tsv`（61 条数据行）。

## 五、v1.1 复校的主要修订

完整逐条表、位置与验证见 `校对记录_v1.1.md`。摘要：

1. 删 `ch-a2-01.tex` 开头与上一片末段重复的整句（以注释占位，保行号）。
2. 5 条原注改 `\on`、13 条译者注删内容里重复的“译者注：”；旧版实际渲染为“译者注：原注（译者补注）/原注：…”及 13 处“译者注：译者注：…”。
3. 改正 $n_g$：$A,D,E$ 单边型为 1；$B,C,F_4$ 为 2；$G_2$ 为 3（旧注误把 D、E 归 2）。
4. “上特征格”全部改“余特征标格”；区分 character lattice 特征标格。
5. “极大维数”改注：支撑整个 $\MH(G,C)$ 的最大维数（实维数等于目标的实维数），不是实维数取半；同步改 kp08。
6. §5 恢复底本 $\partial$-闭/$\partial$-联络（不是 $\bar\partial$）；仿射丛恢复无衬线 $\mathsf A$ 与联络 $A$ 区分；原注 3 恢复 $\Mflat(G,C)$；原注 4 删擅补。
7. $\LG$ 极大环面 ${}^L T$、对偶 Cartan ${}^L\mathfrak t$ 不再与扭化参数 `\Lt` 混用。
8. 改写 $K^{1/2}$、oper、抛物结构、Wilson “up to gauge transformation”、$\Re\tau=n$ 等译者注；删“补算了典范丛次数”“补了 t=i 对照”等无实据之言。
9. 导读/说明补 $\theta=0$（$\Re\tau=0$）条件；提交日改 2008-11-20；疑点索引由 13 条补齐为 14 条。
10. 同步修订 `datasets/kp08` 13 张卡、索引、MAP、README、NOTES（余特征标格、超凯勒、$\partial$、极大维数、$K^{1/2}$ 理据、Wilson/下降算子区分等）。

## 六、未解决疑点（14 条，与译者说明 §五、kp08 NOTES 对齐）

完整表述见 `源码/front/translator.tex` §五与 `datasets/kp08/NOTES.md` 第四节。要点：

1. 仿射丛与 $H^1(\Omega^1)$ 的 Čech 翻译未逐项验。
2. $K^{1/2}$ 修正的必然性：原文只给反代数同构/离散对称理据并假定无高阶修正，未独立证明。
3. $K_{\Bun_G}^{1/2}\cong L_0^{-\hv}$ 未从典范丛直接计算。
4. d.c. 膜是 A-膜的条件（如 $(\OmI^{-1}F)^2=-1$）只援引标准事实，未逐项验算。
5. [10] 极大维数定理未重证；d.c. 膜支撑整个 $\MH(G,C)$ 故达到极大维数（不是“取半维”）。
6. $\Re\tau=n\in\Z$ 时边界代数同构与曲率类的 $n$ 倍关系未逐项验算周期对齐。
7. 高秩 $U(r)$ d.c. 膜只有必要条件，无充分构造。
8. §6.1「无 Wilson 型」原文只有一句结论；本版不补证、不臆造机制。
9. $t\mapsto t|\tau|/\tau$ 未回查 Kapustin–Witten 2006 原文推导。
10. §6.3 中 $c_1(L_\hbar)$ 全纯函数是原文 “as expected” 的预期，不是已证定理。
11. 导出 Morita 等价的精确含义与双模存在性原文只是预期。
12. $n_g$ 取值由 Dynkin 图分类得出；互反律两方向一致的证明本文未给。
13. Fock–Goncharov 关系作者自承 "we do not understand"；译文保留。
14. §1 末扭化 D-模定义段跨页，页锚按整段就近放置（见校对记录/ NOTES）。

## 七、资料卡验证（v1.1）

- `python tools/card_spec_check.py --set kp08 --strict` → `cards=30 hard_cards=0 warn_cards=0 strict=True`。
- `python datasets/kp08/tools/check_quotes.py --pdf-text <arXiv PDF 抽文> --verbose` → `checked 35 sources, failures=0`。
- `python datasets/kp08/tools/gen_index.py --check`、`gen_map.py --check` → OK，30 张。
- 修订 13 张卡及生成物；卡数、schema、quote/pages/anchor 未变；全部仍 `status: dev`，未做 E1/E2 外部逐条核验。

## 八、上传

v1.1 已 commit 并 push 到 `origin/main`。底本 e-print、解包 `mflat.tex`、arXiv PDF 只在本地对校，未入仓。未修改 Witten SY05-25、无关工程或 `site/` 的既有未提交改动。
