# ch10 术语提案

本章术语绝大部分已由 `TERMINOLOGY.md` 冻结（(∞,2)-范畴、普通 (∞,2)-范畴、完备 Segal 空间、双 Segal 空间、双范畴、可逆双范畴、逆时针可逆、可逆角、松弛、左/右松弛函子、左/右松弛自然变换、1-/2-全忠实、1-/2-全子范畴、Gray 积、replete…）。下列 5 条为表中尚无、或本章用法需要补充说明者，供 lead 归并；另附 1 条记号说明。

## 1. 双单纯空间 / 双单纯集（bi-simplicial space / bisimplicial set）

- 出处：§2.6 标题「$(\infty,2)$-categories via bi-simplicial spaces」、2.6.1「$\Spc^{\Delta^{\op}\times\Delta^{\op}}$」，全章反复使用 `\Sq^{\sim}_{\bullet,\bullet}`、`\Sq`。
- 提案：**双单纯空间**（对象是 `Spc^{Δ^op×Δ^op}` 的对象）、**双单纯集**（`Δ^op×Δ^op → Set`）。
- 理由：表中已有「双 Segal 空间」，「双」一律对应 bi-/double-，保持一致；`bi-simplicial` 与 `bisimplicial` 原文两种拼写都出现，译文统一作「双单纯」。
- 备注：`\Sq^{\sim}_{\bullet,\bullet}`、`\Sq_{\bullet,\bullet}`、`\Sq^{\mathrm{Pair}}_{\bullet,\bullet}` 一律保留直立英文 `\mathrm{Sq}`，不译。

## 2. 同义反复函子（tautological functor）

- 出处：§2.6.4 定理 2.6.5「the tautological functor $[m,n]^{\sim}\to([m,n]^{\sim})^{\mathrm{ordn}}$」；1.3.3「the tautological functor $\Delta\to 1\text{-}\Cat$」。
- 提案：**同义反复函子**。
- 理由：与 ch09 已提案的「恒同映射（tautological map）」同源（`tautological`），但此处主体是函子，故保留「同义反复」这一数学界较通行的译法，并与「恒同映射」在表中并列注明二者同出 tautological，避免读者误认为两个不同的概念。

## 3. 本质像（essential image）

- 出处：导言 0.1.1「describe its essential image」、1.3.4「Its essential image is …」、§5 标题「The essential image of the functor $\Sq_{\bullet,\bullet}$」、6.2.5。
- 提案：**本质像**。
- 理由：§5 整节以此为主题，且要与「像（image）」「全子范畴」区分；「本质像」是 `essential image` 的通用译名，建议入表。

## 4. 逐单形地（simplex-wise）

- 出处：§2.6.1「apply the functor $\Seq_\bullet$ simplex-wise」、§4.1.1「simplex-wise」。
- 提案：**逐单形地**（副词），名词形式作「逐单形的」。
- 理由：$(\Seq_\bullet)^{\Delta^{\op}}$ 的构造是"对每个单形分别作用"，译作"逐单形"最省字且不歧义；备选"按单形逐个地"过长。

## 5. 单纯范畴（simplicial category）

- 出处：§3.1.2「$\cS^{\sharp}$」（余笛卡尔纤维化总空间）、§6.3.3「a map of simplicial categories」。
- 提案：**单纯范畴**（`\mathrm{sSet}`-富化范畴）。
- 理由：本章把 (∞,2)-范畴直接定义为单纯范畴 `Seq_●(S)`，需要与「单纯空间」「单纯集」并列成一组；表中尚无此条，建议补入。

## 6. 记号说明（非术语）：角标 ⌜ 与 ⌟

- 原文 (5.1) 之后用「$(E_{1,1})^{\ulcorner}$」「$(E_{1,1})^{\lrcorner}$」区分「右竖直边与下水平边退化」与「左竖直边与上水平边退化」的两类方块。PDF 文本层把两者都映射成 `Γ`（U+0393），实际是 `\ulcorner` 与 `\lrcorner` 两个角标，本章按 `\ulcorner` / `\lrcorner` 排版，请勿在后续章节沿用文本层的 `Γ`。
