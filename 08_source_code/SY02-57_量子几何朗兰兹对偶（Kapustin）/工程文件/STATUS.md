# STATUS —— SY02-57 量子几何朗兰兹对偶（Kapustin 2008）

更新时间：2026-11-30

## 一、总状态

| 项 | 状态 |
|---|---|
| 全文翻译 | ✅ 完成（§1–§6.3 + 参考文献 + 作者信息） |
| 编译 | ✅ 三遍通过，20 页，0 Overfull，无 LaTeX Warning |
| lint | ✅ 0 issues，18 个 `\ysrc` 页锚，0–17 无缺页、无重复、递增 |
| 资料卡 | ✅ `datasets/kp08/` 30 张，`--strict` hard=0/warn=0/legacy=0 |
| quote/anchor 校验 | ✅ 35 sources，0 failures |
| index/MAP | ✅ 与卡片一致（30 张） |
| 提交 | ⏳ 待提交（见文末） |

## 二、编译记录

```
xelatex main.tex   ×3
Output written on main.pdf (20 pages).
Overfull \hbox: 0
LaTeX Warning: 0
```

- 引擎：MiKTeX-XeTeX 4.18（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/`）。
- 版式：A4，ctexbook，`fontset=windows`；页边 `\ysrc` 小字为印刷页。
- 成品：`deliverable/SY02-57_量子几何朗兰兹对偶_译注本.pdf`（20 页，约 321 KB）。

## 三、lint 记录

`python 工程文件/lint.py` → `reports/lint.md`：

| 项 | 值 |
|---|---|
| 扫描 tex | 8 |
| 总行数 | 691 |
| 问题 | 0 |
| 页锚 | 18（印刷页 0–17） |
| 缺页 / 重复 / 顺序 | 无 / 无 / 递增 |

检查项：禁用句式（被…所、进行…的、对于…而言）、旧术语（相干层、模栈、派生范畴、圆环空间）、`\cite`、环境配平、`\ysrc` 页锚。

## 四、译注结构

- 4 片：`ch-a1-01`（印0–4）、`ch-a2-01`（印5–9）、`ch-a3-01`（印10–13）、`ch-a4-01`（印14–17）。
- 公式编号 (1)–(8) 与底本一致；无编号定理，未自造编号。
- 脚注 18 条：原注 5 + 译者注 13。
- 术语统一见 `work/术语表.tsv`（60 条）。

## 五、未解决疑点（14 条）

完整清单见 `源码/front/translator.tex` 末节与 `datasets/kp08/NOTES.md` 第四节。要点：

1. 仿射丛 ↔ H¹(Ω¹) 的 Čech 翻译未逐项验。
2. K^{1/2} 修正的必然性只按标准事实引用。
3. K^{1/2}=L_0^{−h^∨} 未从典范丛直接计算。
4. d.c. 膜是 A-膜未逐项验证 (ω_I^{-1}F)²=−1。
5. 极大维数条件为何自补未证。
6. Re τ=n 时 ω_I 与 B 周期如何对齐未说明。
7. 高秩 U(r) d.c. 膜只有必要条件。
8. §6.1「无 Wilson 型」原文只有一句。
9. t↦t|τ|/τ 未回查 Kapustin–Witten 2006。
10. 分歧 c_1(L_ħ) 的全纯性是解读。
11. 「导出 Morita 等价」的精确含义未究。
12. n_g∈{1,2,3} 的来源未核。
13. Fock–Goncharov 关系作者自承 "we do not understand"。
14. §1 末扭化 D-模定义段跨页，页锚按整段就近放置。

## 六、待办

- [ ] 提交并推送 `atomgit master:main` 与 `origin master`（只提交本任务文件）。
- [ ] 下一轮可考虑：把 14 条疑点逐条做成外部核验（E1/E2），或把 ggl19 旧卡整体升级（需另行立项）。
