# c01 报告

- 单元：V2-C01-INTRO / S01 / S02 / S03 / S04 / S05 / S06 / S07 / S08 / S09 / S10（11/11）
- 页数：44–107（64 页）
- 编译：0 error，PDF 57 页（`check_chapter2.py ch01 --tag c01 --units INTRO,01,…,10`，两遍 pass 均 exit=0，缺字=0）
- 目检：编译 PDF p1（INTRO）/ p10（S01）/ p15（S02）/ p18（S03）/ p22（S04）/ p29（S05）/ p35（S06）/ p38（S07）/ p43（S08）/ p52（S09）/ p55（S10），每单元至少一页；另与原书 p44 / p54 / p77 / p82 逐图对照
- 术语新词：4 条（见 `term-proposals-c01.md`）
- errata：10 条（`errata-c01.tsv`；其中 5 条已在正文加译者注 footnote，5 条纯英文拼写错不影响中译）
- nLab 卡：新建 2 张（`square-zero-extension`、`deformation-theory`，均 `check --strict` 0 error 0 todo）；另有 `cotangent-complex` 卡为第一卷 ch02 所建，本次只核对未改动
- 缺口：2 条（G-023 `Pro(QCoh(S)^-)_{laft}`、G-024 `admissible deformation theory`）
- partial / 未完成：无

## 覆盖与自检

- 编号段落 169/169、`\subrun` 小节 47/47、公式编号 48/48 全部落地（脚本比对 `build/txt/ch01-all.txt` 与 11 个 `.tex`）。
- 定理/命题/引理/定义/注记环境 101 个；源文本中另出现的 8 个跨卷引用（Theorem 1.5.3、Prop 1.7.6、Prop 1.8.3、Prop 3.6.10、Cor 5.3.5、Thm 7.3.4、Thm 7.4.1、Thm 7.4.3）经核为 [Lu2]/第一卷的引用，未误建环境。
- 交换图全部用 tikzcd 重排；文字层中的箭头乱码（ÐÐÐ）与图乱码一律以 150 dpi 渲图核对后录入，未凭猜测。

## 边界与说明

- INTRO 文件覆盖到 p51 顶部（0.2.11「预栈的平方零扩张」一段续文），故 `% source: vol2 p.44-51`；S01 从 p51 的 §1 标题起（`p.51-56`）。相邻单元的首尾页有重叠，见 `progress-c01.tsv` 的页范围。
- 记号：原书平方零扩张记号作 `SqZ`，preamble 的 `\Sq` 展开为 `\mathrm{Sq}`，故本章统一在文件头 `\providecommand{\SqZ}{\mathrm{SqZ}}`（与第八章译稿一致），并把 §5/§6 中早先写的 `\Sq` 全部改为 `\SqZ`。
- 本章还新增了以下局部宏（均写在各自文件首行的 `\providecommand`，未改 `preamble.tex`）：`\Sptr`、`\PreStkdef`、`\PreStklaftdef`、`\PreStklft`、`\SqZ`、`\sI`。
- 术语统一：全域 `幂零嵌入` 已按冻结表统一为 `幂零浸入`（含 `伪幂零浸入`），涉及 §5、§7、§8、§9、§10 共 40 处。

## errata 摘要

正文加注的 5 条：p44 §0.1.1(b) `^{cl}S_1→^{cl}S_2` 应为 `^{cl}S_1→^{cl}S'_1`；p55 命题 1.4.2 证明中「$X$ 是仿射的」应为「$X'_2$ 是仿射的」；p77 图 (5.1) 左下 `(\Sch)_{X/}\big/ X` 多出 `/X`；p82 命题 5.5.3 中未定义的 `X'_0` 应为 `X^0_0`（存疑）；p104 §10.2.4 的 `S=S'\times_{\cX}\cX` 应为 `S=S'\times_{\cX'}\cX`。
未加注的 5 条为纯英文拼写（defomation / sscheme / fogetful / contractibilty / auxilliary），中译不受影响，仅登记。
