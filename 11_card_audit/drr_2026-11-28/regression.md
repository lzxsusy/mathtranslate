# G4 回归报告

日期：2026-11-28 · 执行：L5 Regression Verifier（lead 代跑）· 被审版本：`896c7075` · 修复提交：本轮 HEAD（父提交 `47752d41`）

## 1. 机械门（全部通过）

| 检查 | 命令 | 结果 |
|---|---|---|
| GLC 卡结构 | `python datasets/glc/tools/lint_glc.py` | `cards=154 errors=0 warnings=0`，exit 0 |
| KW 卡结构 | `python datasets/kw06/tools/lint_cards.py --strict` | `cards=67 ids=67 dup=0`，`errors=0`，exit 0 |
| 主综述引用 | `python datasets/encyclopedia/pages/work/survey-v1/check_survey.py datasets/encyclopedia/pages/geometric-langlands.md` | 60 卡 / 95 引用 / 0 缺失；74 链接 / 0 死链；202 标记；`OK`，exit 0 |
| KW 导读引用 | `... check_survey.py datasets/encyclopedia/pages/kapustin-witten.md` | 9 卡 / 0 缺失；13 条目；18 链接 / 0 死链；`OK`，exit 0 |
| JSON 可解析 | 对 `git diff --name-only` 命中的 59 个 JSON 逐个 `json.loads` | 59/59 通过 |
| 空白/冲突标记 | `git diff --check` | exit 0（只有 CRLF 提示，无 whitespace error） |
| Markdown 重渲染 | `python datasets/kw06/tools/render_md.py` | 67 卡全部渲染；64 个 md 有预期变化（卡内容 + 公式块修复），3 个不变 |

## 2. 本轮修掉的引用/哈希

- `datasets/encyclopedia/pages/geometric-langlands.md` frontmatter：`glc/concept/vanishing-theorem` 的 `compiled_from` 哈希由 `4db8a3f1aa34c9eb` 更新为 `0ca8f845e327ee73`（C2 改卡后的真实 sha256 前 16 位）。
- KW 导读 9 条 `compiled_from` 哈希：对 `896c7075` 实测 **7/9 mismatch**（E3 成立）；工作树已对齐，本轮提交后 9/9 一致。
- `datasets/glc/verification.jsonl`：两张卡的 checks 与卡内 `verification` 同步（C4）。
- 主综述 60 条 `compiled_from`：更新后 0 不符。

## 3. 内容抽查（防回归）

- 主综述：L169/L246 不再出现「交换性保证同时对角化」；L175 明确「逐点 $E\mapsto\operatorname{Aut}_E$ 是谱→自守，整体 $L_G$ 是自守→谱」；L181/L250 用 $G(\mathbb A_F)$；L324 明确「摩天楼仍是拟凝聚层，差别在完美复形/有限向量丛分解」；L344 不再把 QCoh 版称「弱形式」；L402 用 $\operatorname{Gr}=LG/LG_+$；L541 改为左、右伴随差同一扭转而同构。
- KW 卡：`hecke-eigensheaf` 的点态式为 $H_x^V(\mathcal F)\cong V_E|_x\otimes\mathcal F$，族形式为 $H^V(\mathcal F)\cong V_E\boxtimes\mathcal F$；`d-module` 的 $K_M^{1/2}$ 改为典范线丛平方根；`eigenbranes` 三处降为「可能/不保证」；`electric-eigenbranes` 的 $E_q(R)|_x$ 改为纤维。
- KW 文档：`07_dmod.tex` 的局部系统=电特征膜，$\Psi=\infty$（$t=\pm\ii$）是 §5 特殊值；`06_hecke.tex` 用 $V_E$ 并给定义；一页纸区分电/磁特征膜；MAP 的 MIR 补两步、WIL/THT 分接电/磁。
- 讲义 type F：改为几何版 $(B,A,A)$，并注明 KW p.198 写 $(A,B,A)$、p.207 写 $(B,A,A)$ 的原文冲突；不再单方面宣称「外部读反」。
- E3/D13 复算：按被审 commit `896c7075` 重算，E3 为 7/9 mismatch、D13 的审计声明在 commit 中无对应修复；此前用工作树得出的「9/9 / 无回归」不成立，已改判并更新 `adjudication.md`/`disputes.md`/`REPORT.md`。
- 禁用串扫描：`H_x^V(F)\cong V\otimes F`、`H_x^V(\mathcal F)\cong V\otimes\mathcal F`、`交换性保证同时对角化`、`\Psi=\mathrm i\mathrm i` 在 KW 卡/渲染 md/讲义中均无命中。

## 4. 未跑/残余风险

- 未编译 LaTeX（本轮只改了三处句子/公式记号，未动宏包或结构）；`07_dmod.tex`、`06_hecke.tex` 的语法错误未被编译器验证。
- 未做人类逐卡认证；KW 卡仍为 `status: dev`，GLC 卡按原 SCHEMA 等级。
- `datasets/kw06/MAP.md` 的 diff 含改前既有 hunk（subgraph id、页 ref 等），本轮只对 F2/F3 相关 hunk 负责；已在补丁报告注明。
- E2（KW 的 $K$ 侧局部系统）与 Q1–Q6 仍是争议，见 `disputes.md`；不在本轮「已修」范围。
- 仓库工作树另有与本任务无关的改动；提交只 add 本报告第 5 节列出的路径。

## 5. 提交范围

- `datasets/encyclopedia/pages/geometric-langlands.md`
- `datasets/encyclopedia/pages/kapustin-witten.md`
- `datasets/encyclopedia/entries/geometry/geometric-langlands.json`
- `datasets/glc/cards/concepts/{categorical-langlands-conjecture,perverse-quotient-lemma,restricted-local-systems,vanishing-theorem}.json`
- `datasets/glc/verification.jsonl`
- `datasets/kw06/`（67 卡、md、MAP/README/SCHEMA/taxonomy/tools 的本轮与上一轮未提交审计修复）
- `05_seminar_witten/seminars/SEM-0604151/lecture_notes/sections/{06_hecke,07_dmod}.tex`
- `05_seminar_witten/seminars/SEM-0604151/deliverables/一页纸.md`
- `11_card_audit/drr_2026-11-28/`（本流水线的账本、裁定、争议、补丁与本报告）

合计：159 个文件（本轮提交，+3100/−1077），含 `11_card_audit/drr_2026-11-28/` 的账本/裁定/争议/回归/补丁。
