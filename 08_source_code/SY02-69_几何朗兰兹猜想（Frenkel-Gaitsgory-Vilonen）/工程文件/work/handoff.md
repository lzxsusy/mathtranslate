# handoff — SY02-69（FGV，2001）第 1 夜 → 第 2 夜

> 日期：2026-11-30 夜（班次 23:06–04:00）｜ 状态：**进行中**（第 1 夜完成，第 2、3 夜续）

## 今天做到哪

- **分册一（p1–p20）已交付**：引言（0.1–0.4）、§1 Hecke 特征层（1.1–1.5）、§2 消失猜想（2.1–2.6）、
  §3 $\Aut_E$ 的构造（3.1–3.10）、§4 经 Whittaker 层构造 $\Aut_E$（4.1–4.14）。
- 源码：`源码/chunks/ch01.tex`（p001–005）、`ch02.tex`（p006–010）、`ch03.tex`（p011–015）、`ch04.tex`（p016–020），
  共 41,333 字符；`源码/main.tex` 含题名页、译者说明、目录，`\input` 四块 + `refs.tex`（32 条参考文献照 p52–p53 抄录）。
- 成品：`工程文件/成品/SY02-69_几何朗兰兹猜想（FGV）_中译注本_第一分册.pdf`（25 页）。
- 质量：`translate_kit.py gate` ✓、`check` ✓（黑名单 0、译注来源 0 缺失、引用闭合、无残留标记；
  定理类环境 13 / 原文 15 = 0.87）；xelatex 三遍 **0 error / 0 Overfull / 0 Missing character**，残留 2 处 Underfull（`refs.tex` 短行，可忽略）。
- 登记：`03_translations_meta/SY02-69/投稿信息.md`、`RELEASE_REGISTER.csv` 一行、`_meta/每日翻译计划.tsv`（status 进行中）、
  `_meta/几何Langlands讲座清点.tsv`（第 20 行，译中）；资料卡 `00-速览`、`01-结果清单` 已出。

## 明天从哪页开始

**p21（§5 Cleanness in Laumon's construction 开头）**，对应块 **ch05 = p021–p025**。

1. 先补契约卡（gate 会提醒缺 ch05–ch11）：
   `PYTHONIOENCODING=utf-8 python 04_playbook/tools/translate_kit.py contract "08_source_code/SY02-69_几何朗兰兹猜想（Frenkel-Gaitsgory-Vilonen）" --chunk ch05`
   然后按 `work/contracts/ch01.md` 的体例填写（「本块断言清单」「关键定义」「记号约定」「公式与图清单」「明确不做的」「下游接口」，末尾 `状态: 已审` + `审阅: 数译（DSH agent） <日期>`）。
2. 读原文 `工程文件/work/pages/p021.txt`–`p025.txt`；公式与交换图用 pymupdf 渲染 `work/source.pdf` 对应页核对
   （脚本片段见下）。
3. 写 `源码/chunks/ch05.tex`，在 `main.tex` 追加 `\input{chunks/ch05}`。
4. 编译三遍 + gate + check，按需扩写 `资料卡/02-论证地图.md` 与 `03-条款索引.md`。

## 剩余范围与分册规划

| 块 | 页 | 内容 | 夜 |
|---|---|---|---|
| ch05 | p021–025 | §5 洁净性（Laumon 构造中的洁净性） | 2 |
| ch06 | p026–030 | §6 $F_{E,n}$ 的下降 | 2 |
| ch07 | p031–033 | §7 $\Aut_E$ 的 Hecke 性质 | 2 |
| ch08 | p033–037 | §8 $S_E$ 的 Hecke–Laumon 性质 | 2（可顺延） |
| ch09 | p037–041 | §9 尖点性 | 3 |
| ch10 | p041–045 | §10 有限域上证明消失猜想 | 3 |
| ch11 | p045–050 | 附录 A Hecke 函子与 Whittaker 层（p45–52 共 8 页，本块含 p45–50） | 3 |
| — | p050–054 | 附录 A 结尾 + 参考文献总校 | 3 |

第 2 夜建议做到 p41（§5–§9），第 3 夜做 §10 与附录 A，然后并成全书 v1.0（届时 `main.tex` 去掉「第一分册」字样、目录重排、成品改名 `SY02-69_geometryLanglands_FGV_中译注本.pdf`）。

## 未解决的疑点

**无「未解」项**（`work/疑点清单.tsv` Q01–Q10 全部「已定」）。留待第 2 夜留意的三处：

1. p14 (4.3) 第一行原文印 $v_1\wedge\cdots\wedge v_q$，与 $\Phi^k_{p,q}\subset\Lambda^pM\otimes\Lambda^qM$ 不合，疑为 $v_p$；译文照排并加译注，若后续版本改排需同步。
2. p15 4.2 的两个栈 $\overline{\Bun}^{F_T}_N$ 与 $\Bun^{F_T}_N$ 只靠 [FGV] 小节号区分，已加译注；第 2 夜用到 4.2 时请回 [FGV] §2.2 核对。
3. 原文 p005 末把命题 1.5 写作 "Theorem 1.5"（p006 的命题 1.5 证明处亦如此），已按命题排印并加译注说明。

## 下一个 agent 的第一条命令

```bash
cd "C:/Users/admin/Desktop/数译发布/gitee_shuyi"
PYTHONIOENCODING=utf-8 python 04_playbook/tools/translate_kit.py contract "08_source_code/SY02-69_几何朗兰兹猜想（Frenkel-Gaitsgory-Vilonen）" --chunk ch05
```

渲染原文页核公式（在第 2 夜的临时目录里跑）：

```bash
PYTHONIOENCODING=utf-8 python -c "import fitz; d=fitz.open(r'08_source_code/SY02-69_几何朗兰兹猜想（Frenkel-Gaitsgory-Vilonen）/工程文件/work/source.pdf'); [d[n-1].get_pixmap(dpi=150).save(r'C:/Users/admin/AppData/Local/Temp/fgvp-%02d.png'%n) for n in range(21,26)]"
```

编译与质检：

```bash
cd "08_source_code/SY02-69_几何朗兰兹猜想（Frenkel-Gaitsgory-Vilonen）/源码"
xelatex -interaction=nonstopmode -output-directory=../工程文件/build main.tex   # 跑三遍
cd ../../../ && PYTHONIOENCODING=utf-8 python 04_playbook/tools/translate_kit.py gate "08_source_code/SY02-69_几何朗兰兹猜想（Frenkel-Gaitsgory-Vilonen）"
PYTHONIOENCODING=utf-8 python 04_playbook/tools/translate_kit.py check "08_source_code/SY02-69_几何朗兰兹猜想（Frenkel-Gaitsgory-Vilonen）"
```

## 编译坑（第 1 夜踩过，务必先看）

1. tikz-cd 箭头**不能指向空单元**，否则 `! Package pgf Error: No shape named tikz@f@N-2-M is known`。
   要么把目标单元填上内容（`& & C_1`），要么改成 `\arrow[d]`/`\arrow[dl]` 指向已有单元。
2. 一个 `align` 里不能有两个 `\tag`（Multiple \tag），改成两个 `equation`。
3. `\[...\]` 不能嵌在 `equation` 里（Bad math environment delimiter）；替换整个公式块，不要局部插。
4. `\eqref` 必须有 `\label`，否则 check 判悬空；本工程一律用字面「(3.3)」。
5. 宏 `\mub` = `\overline{\mu}`；`\cite[2]{FGKV}` 的可选参数是**注记**，多键引用必须写 `\cite{FGV,BG}`（写成 `\cite[FGV,BG]` 会把中文当键，报 Citation `中' undefined）。
6. 控制台 GBK：跑 Python 一律前缀 `PYTHONIOENCODING=utf-8`。
