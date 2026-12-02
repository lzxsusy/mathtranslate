# 五篇 GLC 校队窗口 · 开工包（2026-12-02 中午）

一人一篇，五个窗口并行；只做**语义审校**，不改正文。每个窗口按本文和 `04_playbook/38_译文语义审校规程_2026-12.md` 执行。

## 0. 先读什么

1. `04_playbook/38_译文语义审校规程_2026-12.md`（分级、四层检查、验收门槛）。
2. 本目录下自己的 `SY02-7x.md`。
3. `analysis/citation_audit_2026-12-02.md`（五篇外部引用/文献表核对结果）。
4. `_meta/译文审校台账.tsv` 的现有 8 条，避免重复报。

## 1. 硬规则

- **不改 `.tex`、不改术语表、不改资料卡**；只写自己的 `analysis/audit_windows/<工程>_<窗口>.tsv` 和 `report.md`。
- 每条问题必须给：原文英文原句（去 LaTeX 后）、译文原句、位置（`工程/源码/chunks/chNN.tex:行` 或 PDF 页）、级别、证据、建议改法。
- 没有原文依据的判断标 `C` 或 `hold`，不许把“读起来别扭”写成 `A`。
- 原文疑似笔误不擅自改；写进 `source_errata` 列，保留原文。
- 同一个问题只报一次；跨节重复的术语问题在 report 里汇总，TSV 只记首次。
- 每节先做机器预检：`python tools/gl_audit.py` / 行内公式与 `\begin` 配平；预检不过先停，报给协调者。

## 2. 审校单位与节奏

以**节**为单位：一节一节读，读完一节立刻写 TSV，再读下一节。禁止“先通读全篇再回忆着写”。

每个窗口先做**校准节**：选一篇自己最熟的小节，按逐段对照做 20–30 段；把结果交给协调者对照已知问题，确认尺度后再批量。校准节约 30 分钟。

## 3. TSV 格式（UTF-8，Tab 分隔，第一行表头）

```text
project	section	location	severity	source_quote	translation_quote	issue	fix	source_errata	status	auditor	date
```

- `severity`：`A` 数学/逻辑错误；`B` 术语/指代/句法导致歧义；`C` 文字/标点/可读性；`hold` 需要协调者裁决。
- `status`：`open`（只报）/`fixed`（协调者改后回填）。
- `fix`：可直接替换的中文句子；不要写“建议优化”。
- `source_errata`：原文笔误写这里；没有写 `-`。

## 4. 级别口径

- **A**：改变了数学内容。例：对象→态射、量词/方向反了、条件漏了、公式上下标错、把“不”漏掉、把“唯一”写成“存在”。
- **B**：数学内容不变但读者会误解。例：术语不统一、代词指错、两个映射说成“复合”、修饰语挂错、把“形式”译成“正式”。
- **C**：不影响数学的语句问题。例：错别字、标点、语序、重复。
- 只报能指出原文对应句的问题；纯风格偏好不报。

## 5. 外部引用专项

五篇的 `\cite` 键已核：没有未定义引用，也没有漏引；`SY02-80` 用 `coeffs.bbl`，其余四篇的文献表在末章 `thebibliography`。

每个窗口仍需做两件事：

1. 抽 5 条正文引用，回到原文 `original.tex` 对应位置，确认译文没有把“定理 X 的证明见 [N]”改成“定理 X 见 [N]”这类引用语义变化。
2. 检查引用前后的话：`\cite` 是否被译成“文献 [N] 证明了…”而原文只是“参见”。发现即 B。
3. 文献表条目本身不要求翻译；不要改 `\bibitem`。

## 6. 今日分工

| 窗口 | 工程 | 今日范围 | 备注 |
|---|---|---|---|
| W1 | SY02-76 GLC II | ch05–ch10 | ch01–ch04 已审，别重做；重点看长节 ch05/ch06 |
| W2 | SY02-77 GLC III | ch01–ch06 | 先校准 ch01；25 节，今天只做前 6 节 |
| W3 | SY02-78 GLC IV | 全部 9 节 | 74 页，今天应收口 |
| W4 | SY02-79 GLC V | 全部 10 节 | 71 页，今天应收口；ch02 曾有试译审校，但未入台账 |
| W5 | SY02-80 FR | 全部 12 节 | 54 页，今天应收口；引用最多（67 个键） |

## 7. 收工回报（每个窗口）

```text
工程：
审了哪些节 / 共多少段：
A 条数（列 3 条最重）：
B 条数（列 3 条最重）：
C 条数：
hold / 原文笔误：
引用专项：抽了哪 5 条，有没有语义变化
未完成节 & 下一步：
```

协调者汇总后统一改 `.tex`、跑编译、更新 `_meta/译文审校台账.tsv`，再提交。窗口不要自己 commit。

## 8. 五个窗口的启动话术（直接复制）

**W1**
> 先读 `analysis/audit_windows/README.md` 和 `analysis/audit_windows/SY02-76.md`，按里面范围审 SY02-76 的 ch05–ch10；只写 `SY02-76_W1.tsv` 和 `SY02-76_W1_report.md`，不改 `.tex`。

**W2**
> 先读 `analysis/audit_windows/README.md` 和 `analysis/audit_windows/SY02-77.md`，按里面范围审 SY02-77 的 ch01–ch06；只写 `SY02-77_W2.tsv` 和 `SY02-77_W2_report.md`，不改 `.tex`。

**W3**
> 先读 `analysis/audit_windows/README.md` 和 `analysis/audit_windows/SY02-78.md`，审 SY02-78 全部 9 节；只写 `SY02-78_W3.tsv` 和 `SY02-78_W3_report.md`，不改 `.tex`。

**W4**
> 先读 `analysis/audit_windows/README.md` 和 `analysis/audit_windows/SY02-79.md`，审 SY02-79 全部 10 节；只写 `SY02-79_W4.tsv` 和 `SY02-79_W4_report.md`，不改 `.tex`。

**W5**
> 先读 `analysis/audit_windows/README.md` 和 `analysis/audit_windows/SY02-80.md`，审 SY02-80 全部 12 节；只写 `SY02-80_W5.tsv` 和 `SY02-80_W5_report.md`，不改 `.tex`。
