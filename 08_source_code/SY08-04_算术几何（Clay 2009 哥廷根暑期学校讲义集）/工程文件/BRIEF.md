# SY08-04 算术几何 · BRIEF

> 状态：**v0.1 已入库**（2026-11-28）。源码完整可编译；校对为抽检级，未逐句对读原书。
> 底本：*Arithmetic Geometry*，Clay Mathematics Proceedings, Vol. 8（AMS / Clay Mathematics Institute, 2009）。

## 1. 底本

| 项 | 内容 |
|---|---|
| 书名 | Arithmetic Geometry |
| 编者 | Henri Darmon, David A. Ellwood, Brendan Hassett, Yuri Tschinkel |
| 出处 | 2006 年 7 月 17 日–8 月 11 日，德国哥廷根，Clay Mathematics Institute Summer School |
| 出版 | American Mathematical Society / Clay Mathematics Institute，Clay Mathematics Proceedings 第 8 卷，2009 年 |
| 结构 | 卷首 Elkies《Rational curves on a K3 surface》＋ 19 篇讲义，按「曲线 / 曲面 / 高维簇」三编 |
| 缺页 | 译者所据原书 PDF 缺 Elkies 文书页 1–2，中译本只译书页 3–4（译者说明已声明） |

本工程**没有**底本 PDF、扫描页与 OCR 全文（L4，不入库）。

## 2. 中译本

| 项 | 内容 |
|---|---|
| 成品 | `成品/算术几何_中文译注本.pdf`（547 页，5.57 MB；**随仓发布**，见 §6） |
| 源码 | `源码/`：`main.tex`、`cover.jpg`（原书封面图）、`chapters/` 22 个 `.tex`、`figs/` 26 张 PNG |
| 体量 | 汉字 230,143 字；源 25,753 行 |
| 结构 | 第 1–7 章为「曲线」，第 8–11 章为「曲面」，第 12–19 章为「高维簇」；另有序、译者说明、关于封面 |
| 编号 | 全稿统一编号：定理 220 / 定义 115 / 命题 86 / 引理 70 / 推论 42 / 注 65 / 例 64 / 习题 25 / 猜想 40；证明 150；公式 176；图 37；表 12；译注 131；交换图 49；文献表 20 |
| 版本 | 译者交付 2026-11 版；本工程为首次入库（未改正文，仅改动见 §4） |

## 3. 编译

```powershell
# 需要 MiKTeX（或 TeX Live）带 xelatex + latexmk
cd "08_source_code\SY08-04_算术几何（Clay 2009 哥廷根暑期学校讲义集）\源码"
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=_build main.tex
# 成品在 源码\_build\main.pdf
```

- 本机实测：MiKTeX 26.5，`elegantbook.cls` v4.7（2026/05/01），XeLaTeX，三遍，约 3–4 分钟。
- 编译结果：**0 error、0 missing character**；1 处 Overfull（113.811pt，封面页 `\output`，无害）；26 处 Underfull；模型字体警告（KaiTi 无斜体、FangSong 无粗体）自动回退为正体，视觉可接受。
- 字体开关：`main.tex` 顶部 `\newif\ifagwinfonts`（默认 `true`＝Windows 字体：Noto Serif SC / KaiTi / Noto Sans SC）。Linux/macOS 请改 `\agwinfontsfalse`，回落到原作者用的 Noto Serif CJK SC / AR PL KaitiM GB。
- 原包 `chapters/parts/` 为分片（与 `chXX.tex` 内容重复约一倍），**未入库**；入库的 `chXX.tex` 是编译所用组装稿。

## 4. 入库时做过的改动（仅 2 处，均在正文之外）

1. `main.tex`：加入 `\ifagwinfonts` 字体开关；原始字体名在本机不存在，不改无法编译。
2. 封面：原交付的 elegantbook 模板封面（深蓝底 + 书名 + 「中文译本」，含模板水印）整体替换为**原书封面图** `cover.jpg` —— 从 Clay 研究所官网公开的本书全文 PDF（`cmip08c.pdf`）第 1 页抽出，正是卷首 Elkies 文所论之 K3 曲面图；裁为 A4 比例 1050×1484 以适配 `\cover` 的全页宽排版。

正文一字未改。校对发现的问题一律**只记录不改**（见 `工程文件/校对记录/校对报告_2026-11-28.md`），留给译者定夺。

## 5. 校对状态

- 已做：整书编译、版式目检（封面/扉页/目录/正文/定理盒）、记号一致性统计、译注抽样、`\mathrm` 滥用统计、跨章术语抽查。
- 未做：**未与英文原书逐句对读**（仓内无底本 PDF，且不引入）；公式正确性只做了内部自洽与常识判断。
- 已知问题（详见校对报告）：`\mathrm{B}` 类直立变量 718 处（集中在第 13 章 656、第 18 章 59）；第 18 章 `\mathbf Z` 41 处与 `\mathbb Z` 161 处混用；「关于封面」一章无图可指；`\Spec` 与 `\operatorname{Spec}` 混用。
- 结论：译文质量**高于一般机翻，达到可公开的译注本水平**；上述问题属排版/记号层面，不影响读通。

## 6. 权利与合规

| 项 | 判定 |
|---|---|
| 底本类型 | 图书（在版，AMS/CMI 2009） |
| 源码级别 | L2 公开·受限（可撤下） |
| 成品级别 | 随仓公开（`RELEASE_REGISTER.csv` 已登记「成品在仓＝是」；`.gitignore` 已加逐工程白名单） |
| 成品在仓 | 是（`成品/算术几何_中文译注本.pdf`，5.57 MB） |
| 原文级别 | L4 禁入（原书 PDF/扫描件不入库） |

⚠️ **合规说明（两处偏离 §4，均经主人 2026-11-28 当面决定）**：

1. **源码整书入库**：`COMPLIANCE.md` §4 对「图书译文 LaTeX 源码」写的是「新工程默认只放样章（≤30%），全书需书面授权」。本次与 SY08-01《双有理几何》同例，整书源码入库。
2. **成品随仓**：§4 默认「图书译文成品 PDF 不发布」。本底本虽为 2009 年 AMS/CMI 出版物，但 Clay 研究所官网长期 Free Access 提供全书 PDF（`cmip08c.pdf`，570 页），主人据此判定可按公开发行处理、成品随仓。**若日后收到权利人通知，或 CMI 撤下公开版，则回退为「不发布、台账记申请获取」**（只需删成品 PDF 与白名单行、改台账，源码不动）。

## 7. 待办

- [ ] 与英文原书逐句对读（需借阅纸质书或授权电子版，不入库）
- [ ] 统一 `\mathrm{X}` 直立变量 → 斜体（建议单独一轮，改后重编译核对公式）
- [ ] 第 18 章 `\mathbf Z` / `\mathbb Z` 统一
- [x] 「关于封面」补图 —— 已用原书封面图（该章所论之图即此书封面），译者原说明成立
- [ ] 补 `资料卡/` 五件套（00 速览 / 01 结果清单 / 02 论证地图 / 03 条款索引 / 04 术语文献勘误）
- [ ] 术语表（中英对照，供数译术语库）
