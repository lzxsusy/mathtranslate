# BRIEF —— SY02-54 超对称边界条件（Gaiotto–Witten）

## 项目身份

| 项 | 内容 |
|---|---|
| 工程编号 | SY02-54 |
| 底本 | D. Gaiotto, E. Witten, *Supersymmetric Boundary Conditions in $N=4$ Super Yang–Mills Theory* |
| 出处 | arXiv:0804.2902v2 [hep-th], 2008-07-16, 89 pp.; *J. Stat. Phys.* **135** (2009) 789 |
| 译文语言 | 简体中文 |
| 排版 | XeLaTeX（ctexbook），`\ysrc` 印刷页锚 |
| 覆盖 | 印刷页 3–88（§1–§4 + 参考文献），184 个编号公式，12 幅图 |
| 配套卡集 | `datasets/gw08/`（64 张：51 概念 + 13 推导） |
| 状态 | 全译 + 编译通过 + 卡集 strict 全绿（见 STATUS.md） |

## 原文性质

2008 年 Gaiotto 与 Witten 合作的单篇长文（89 页）。它不是综述，而是一篇系统构造性的研究论文：

- **对象**：四维 $\NN=4$ 超杨–米尔斯理论中保持一半超对称（半 BPS）的边界条件与域壁。
- **主结果**：(1) 半 BPS 边界条件的三元组分类 $(\rho,H,B)$；(2) Dirichlet 型边界条件的真空模空间 = Nahm 方程解的模空间，用超凯勒商、共轭轨道/Slodowy 切片、膜图三种方式算出同一维数；(3) S-对偶把 $G$ 的 Neumann 条件送到主嵌入修正的 Dirichlet 条件，而后者模空间为单点；(4) 放弃洛伦兹不变性后，边界条件由自对偶三形式 $q$ 参数化，与几何 Langlands 的典范余各向同性膜相关。
- **风格**：物理动机 + 显式构造 + 大量膜图；公式密集，Γ 矩阵指标多；对猜想与预期措辞谨慎（we expect / it is natural to guess）。

## 主旨与逻辑链

一条主线：**边界条件 = 规范群约化 + Nahm 极点 + 边界自由度**。

```
十维 N=1 SYM
  → 四维 N=4（A_μ, X~, Y~；16 超荷 = V8⊗V2）        §2 开头
  → 半 BPS 条件：超流法向分量 = 0，固定 ε0             (2.9)
  → (γ,u) 族，a 参数表；NS5 型 / D5 型 / θ 角          (2.13)–(2.18)
  → 破缺规范对称：对合 τ，X~ 反射、Y~ 不变              §2.2
  → 无穷维规范群 Ĝ，矩映射，有限作用量条件              §2.3
  → D5 膜 ⇒ Nahm 方程 (2.40)；极点 ⇒ ρ                §2.4
  → 组合 (ρ,H,B)；膜构造；域壁（折叠）                  §2.5–§2.6
  → Nahm 模空间 M = W///Ĝ；复形式 = 共轭轨道            §3.1–§3.2
  → Slodowy 切片 ∩ 轨道闭包；正则幂零 ⇒ 单点            §3.3
  → 膜图参数计数，与 §3.3 一致                          §3.4–§3.5
  → 一般 (ρ,H,B) 的模空间；含 Y~∞                       §3.6–§3.7
  → S-对偶：Neumann ↔ 主嵌入 Dirichlet                  §3.8
  → 无洛伦兹不变：自对偶三形式 q；零子空间表述           §4
```

第二个贯穿点：**单点 ⇔ 对偶成立**。主嵌入使模空间退化，才使 S-对偶两边匹配；§3.8 与 §4.3 都回到这一点。

## 本版做了什么

1. **全文翻译**：89 页逐段译出，9 个分片，页锚逐页对齐；公式编号照原文；12 幅膜图以占位框 + 中译图题处理，正文对图的讨论完整译出。
2. **术语冻结**：`work/glossary.tsv` 136 条，A/B/I 三级来源；与 SY02-61、SY02-37、ggl21 对齐。
3. **译注体系**：底本笔误保留原文加脚注；解释性译注只允许「有出处」或「上下文推断」两类。
4. **资料卡集**：新建 `datasets/gw08/`，64 张卡，逐卡逐字英文 quote + 印刷页/pdf_pages + chunk 行号锚；`card_spec_check --strict` hard=0 / legacy=0 / warn=0。
5. **查重与互链**：确认 `03_translations_meta/` 与 `08_source_code/` 无既有译本；`datasets/ggl21/` 的 13 张旧卡保持原样，两边 README 互链。

## 目录结构

```
SY02-54_超对称边界条件（Gaiotto–Witten）/
├── README.md                     # 30 秒入口、查重结论、分片表
├── 源码/
│   ├── main.tex                  # 扉页 + 目录 + front + 9 片
│   ├── preamble.tex
│   ├── front/{preface,guide,translator}.tex
│   └── chunks/ch-a2-01.tex … ch-a4-09.tex
├── 工程文件/
│   ├── BRIEF.md  STATUS.md  build.bat
│   ├── work/{glossary.tsv, 通读笔记.md, 疑点清单.tsv,
│   │         STYLE_GUIDE.md, WORKER_BRIEF.md}
│   └── reports/
└── deliverable/                  # 成品 PDF
```

## 章节页范围

| 节 | 印刷页 | 分片 |
|---|---|---|
| §1 引言 | 3–4 | ch-a2-01 |
| §2 半 BPS 边界条件 | 5–30 | ch-a2-01 / 02 / 03 |
| §3 Nahm 方程解的模空间 | 30–72 | ch-a3-04 / 05 / 06 / 07 |
| §4 无洛伦兹不变性的超对称 | 72–85 | ch-a4-08 / 09 |
| 参考文献 | 86–88 | ch-a4-09 |

## 编译

```bat
cd 源码
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

要求：0 error、0 undefined reference、0 overfull box、0 missing character。

## 交付勾选

- [x] 全文 89 页译出，9 片齐全，页锚逐页
- [x] 术语表冻结、疑点清单未解 = 0
- [x] 编译三遍通过，0 error / 0 overfull / 0 missing character
- [x] `datasets/gw08/` 64 张卡，strict 全绿
- [x] 与 `datasets/ggl21/` README 互链
- [x] 仓库 `datasets/README.md` 登记
- [x] 提交并推 atomgit / origin
