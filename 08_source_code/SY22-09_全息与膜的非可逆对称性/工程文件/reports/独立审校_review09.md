# SY22-09《全息与膜的非可逆对称性》独立只读审校报告

- **审校对象**：SY22-09《全息与膜的非可逆对称性》中文全译本最终成品，及 `源码/chunks/ch01.tex`–`ch16.tex`（对照 `工程文件/work/src_chunks/chNN_src.tex`、`arxiv_src/Non-InvsHolov2.tex`、`source/main.pdf` 页面图）。
- **审校角色**：独立只读审校 review09（未参与翻译）。
- **审校时间**：2026-12-22（Asia/Shanghai）。
- **审校范围**：全部 16 个译文块与 16 个源块逐句通读；最终成品全部 12 页页面图逐页目检；题名/摘要/引言、场论与式 (1)–(5)、全息与式 (6)–(10)、Option (i)/(ii)、远红外 SET、D-膜与 Myers/Hanany–Witten、式 (11)–(17)、图 1、表 (16)、原文脚注 2 条、蓝色译注 9 条、参考文献 41 条；附录 A (A1)–(A17)、B (B1)–(B8)、C (C1)–(C8)。机械复核覆盖 `tools_checkchunks.py -v`、`tools_matheq.py -v`、`translate_kit.py gate/check/contract --check`、`源码/main.log` 与 `build_final.stdout.txt` 独立复算。
- **审校基线（改前最终；本审校未改动任何成品/源码）**：`成品/SY22-09_全息与膜的非可逆对称性.pdf`，**12 页，461,133 字节，SHA-256 `81453A325244529C3AA598CEA02F4A453FC05BA31D6EA507A62D33F7BD274EA9`**；与 `源码/main.pdf` 字节相同（同一 SHA-256）。底本 `source/main.pdf` 为 arXiv:2208.07373v2，**10 页**（503,021 字节）。
- **写入边界**：唯一写入本报告；未修改 chunk/main/资料卡/登记/施工表，未运行 git，未重跑会写回 `源码/` 与 `成品/` 的 `tools_finalize.py`（改用只读复算 `main.log` 与 `build_final.stdout.txt` 等价核验）。

## 0. 总体结论

| 类别 | 数量 | 是否阻断 |
| --- | ---: | --- |
| 严重（必须改，影响数学/漏译/错误结论） | **0** | — |
| 一般（应修，语义/术语/版式/记录不一致） | **0** | — |
| 建议（可选，不阻断） | **6** | 否 |

**总体结论：签收。**

**必须改列表：无。** 以下 R09-01～R09-06 均为可选建议，不改变数学、条件、结论或文档可用性。

## 1. 严重（必须改，影响数学/漏译/错误结论）

**0 条。**

逐块通读与逐项对照未发现漏译、增译改变原意，或术语/指代/逻辑方向/条件/语气错误。数学本体与 `src_chunks` 逐字符一致（下述机械复核），公式上下标、系数、表格列位、图注与原文一致；无错误结论。

## 2. 一般（应修，语义/术语/版式/记录不一致）

**0 条。**

未发现必须修改的语义、术语、版式或记录不一致。关键风险点的核验见第 4 节；发现的少量可选改进列为第 3 节建议，不构成退修项。

## 3. 建议（可选，不阻断）

### R09-01　stacking 的译法与 dress 的「装束」可再区分

- **位置**：`源码/chunks/ch06.tex:9`（源 `ch06_src.tex:24`；成品 **p5** 首段）。
- **原文**：`The D-branes therefore precisely give rise to the minimal TQFT stacking.`
- **译文/现状**：「因此，D-膜恰好给出极小 TQFT 装束。」
- **问题与依据**：全篇 `dress/dressed/dressing` 统一译「装束」（ch01:56、ch02:17/18、ch06:9、ch07:11、ch09:36）；`stacking` 在 ch07:4 译「叠放」（stacking two D5-branes）、在 ch08:4 译「叠加」（τ is stacking with …）。ch06 末句的 `stacking` 译成「装束」语义虽可通，但混合了 stacking 与 dressing 两个英文用词，回查英文时略不便。此为用词统一建议，非误译。
- **建议**：可改作「极小 TQFT 叠加」，把「装束」留给 dress/dressing；若认为此处二者同义，也可保留现状。

### R09-02　3-循环纤维化一句的中文修饰关系可更清楚

- **位置**：`源码/chunks/ch11.tex:20`（源 `ch11_src.tex:84–85`；成品 **p8**）。
- **原文**：`The 3-form ω3 is dual to the non-trivial 3-cycle in T^{1,1}, which can be represented by the S^1_ψ fibration over S^2_1 at a generic point on S^2_2.`
- **译文/现状**：「3-形式 $\omega_3$ 与 $T^{1,1}$ 中的非平凡 3-循环对偶，该 3-循环可由 $S^2_2$ 上一般点处的 $S^1_\psi$ 在 $S^2_1$ 上的纤维化表示。」
- **问题与依据**：译文把 `at a generic point on S^2_2` 串入「$S^1_\psi$ 在 $S^2_1$ 上的纤维化」的主语链，字面易读成「$S^2_2$ 上一般点处的 $S^1_\psi$」，层次不够清楚；数学对象本身未变。
- **建议**：可改写为「该 3-循环可表示为：在 $S^2_2$ 的一般点处，$S^1_\psi$ 在 $S^2_1$ 上的纤维化」或等义更顺的表达。可选。

### R09-03　原文「S^5 上的 F_5 通量」疑为笔误，成品未加注

- **位置**：`源码/chunks/ch11.tex:4`（源 `ch11_src.tex:13–16`；成品 **p8** 第 1 段）。
- **原文**：`the F_5 flux on S^5 is no longer constant, see \eqref{eq:fluxKS}`
- **译文/现状**：「$S^5$ 上的 $F_5$ 通量不再是常数，见 (C5)。」
- **问题与依据**：译文逐字照源，不属误译。但同段开头为「近视界几何为 $AdS_5\times T^{1,1}$，由 $N$ 个单位的 $F_5$ 通量支撑」，而式 (C5) 给出的是 $\int_{S^3}F_3=M$、$\int_{S^2}B_2=\mathcal L(r)$、$\int_{T^{1,1}}F_5=\mathcal K(r)=N+M\mathcal L$；被 $M$ 张 D5-膜反作用改变的是 $T^{1,1}$ 上的 $F_5$ 通量。「$S^5$」在该几何中未出现，疑为原文沿用 $AdS_5\times S^5$ 的笔误。`疑点清单.tsv` 未列此项，成品无译注。
- **建议**：可在附录 A 该句加一条简短蓝色译注，或在工程勘误/记录中登记「原文 S^5 疑应为 T^{1,1}」；不必改公式，也不必阻断签收。可选。

### R09-04　式 (C6) 前度规的原文疑点已入疑点清单但成品无蓝色译注

- **位置**：`源码/chunks/ch16.tex:28`（源 `ch16_src.tex:29`；成品 **p12**，式 (C6) 前一段）。
- **原文**：`... the metric is $ds^2_{\mathbb R^3_{\{r,\theta,\gamma\}}}= \frac{1}{2r_0^2}(dr^2 +r^2 d\Omega_2)$.`
- **译文/现状**：「其度规为 $ds^2_{\mathbb{R}^3_{\{r,\theta,\gamma\}}}= \frac{1}{2r_0^2}(dr^2 +r^2 d\Omega_2)$。」
- **问题与依据**：译文与源公式一致，不属误译。按 $S^2$ 标准度规，$r^2d\Omega_2$ 处通常应为 $r^2d\Omega_2^2$（$d\Omega_2^2=d\theta^2+\sin^2\theta\,d\phi^2$）；系数 $1/(2r_0^2)$ 也不是单位半径球面的常见归一。`疑点清单.tsv` 的 y26 已记为原文疑似笔误，但成品没有像 y14/y15/y16 那样给出蓝色译注；读者从成品看不到此保留说明。
- **建议**：若希望「原文疑似笔误」在成品中留有可读记录，可在该段末补一条极短译注并注明照源；若按 y26 决定只在工程勘误中登记，也可维持现状。可选，不阻断。

### R09-05　若干宽公式的编号折到下一行（纯版式美观）

- **位置（成品页）**：**p9** 的 (A4)、(A7)、(A8)、(A9)、(A10)；**p10** 的 (A17)；**p11** 的 (B1)、(B3)；**p12** 的 (C7)。
- **现状**：这些宽公式的编号被排到公式下方、另起一行右对齐；公式本体及编号都在版心内，`main.log` 无 Overfull，编号连续可辨。其余编号式（如 (A5)、(A6)、(A16)、(B2)、(B4)–(B8)、(C1)–(C6)、(C8)）与公式同行。
- **问题与依据**：属视觉排版项，编号与对应公式行分离，核对时略不便；不存在裁切、错号或漏号。
- **建议**：若后续还有重排机会，可把相应宽式改成多行对齐或适度缩小显示字号，使编号回到同一行；不改内容也可直接签收。可选。

### R09-06　两条原文脚注在成品中既是黑色页脚脚注，又以文献 [36]/[38] 重复出现

- **位置**：`ch06.tex:4` 的原文脚注（成品 **p4** 黑色脚注 #6）对应 `refs.tex` 的 `\bibitem{Note1}`（成品 **p7** 的 [36]）；`ch07.tex:13` 的原文脚注（成品 **p5** 黑色脚注 #7）对应 `\bibitem{Note2}`（成品 **p7** 的 [38]）。
- **原文/现状**：源 TeX 用 `\footnote{...}`（一处在 "the Wess–Zumino term dominates" 后，一处在 "fusing two $U(1)_M$ theories" 后）。但底本 PDF 用 RevTeX 的脚注进文献排版：正文相应位置显示为 `[36]`、`[38]`，注释全文只排在参考文献 [36]、[38]（`orig_pages/page03.png`–`page05.png`；p3 的 "dominates [36]."、p4 的 "fusing two $U(1)_M$ theories, [38]"、p5 的文献 [36]/[38]）；页脚没有这两条脚注。成品既有黑色页脚脚注 #6/#7，又按原 `.bbl` 保留参考文献 [36]/[38]；`final_text.txt` 中 `[36]`、`[38]` 只在文献条目行出现，正文没有对应的 `\cite` 标记。结果这两段文字各出现两次，[36]/[38] 两条文献在正文中无引用点。
- **问题与依据**：这是来源排版（RevTeX `nofootinbib` 效果）与译本体例（保留 2 条页面脚注并照录 41 条 `.bbl` 文献）叠加造成的结构性重复，不是误译，也不影响数学。读者在成品 p4/p5 可读到两条黑色脚注，在 p7 又读到同一内容的 [36]/[38]。
- **建议**：若以底本版式为准，可取消两条黑色页脚脚注并在原位置改用 `\cite{Note1}`/`\cite{Note2}`，使正文恢复 [36]/[38] 标记；若验收口径要求同时保留「2 条原文脚注」与「41 条文献」，可维持现状，并在交接说明中记明此重复的由来。可选，不阻断。

## 4. 重点风险点与全篇核验记录（均不判为问题）

1. **式 (4) 的「M odd」语境**：`ch02.tex:23–31`（成品 p2）保留「当 M 为奇数时，这些 TQFT 满足 $\mathcal A^{M,1}\otimes\mathcal A^{M,1}=\mathcal A^{M,2}\otimes\mathcal A^{M,2}$。由此得到 $PSU(M)$ 理论中三维缺陷的非可逆融合」及式 (4)。条件限定未被删、未被改成无条件；与源文 `For M odd the TQFTs obey … This results in …` 同序。`ch07.tex:10` 的「注意，这一论证对 M 的任意整数值都适用」也照译，未与式 (4) 的 M odd 语境混为一条定理。核验通过。
2. **Option (i)/(ii)**：`ch04.tex:27/31`（成品 p3–p4）译「方案 (i)/(ii)」，固定 $g_2^{\rm b}$ 为经典背景/对边界求和、群样融合/非可逆融合的对比均保留；`ch14.tex:36/40` 按源文 `The first case … The more interesting scenario …` 译「第一种情形/更有趣的情形」，与原文用词对应，未被误改成别的方案编号。核验通过。
3. **tachyon condensation 的猜想语气**：`ch07.tex:19–20`（成品 p5）作「人们也很容易猜想…」「从 D-Dbar 系统的快子凝聚 [39] 即可预期」「因此预期会产生非平凡的凝聚体」「这将在别处讨论，并将证明它对应于一个 D3-膜网格」。猜想/预期/未来工作语气保留；`This result in the condensation defect` 译「这给出凝聚缺陷」与源的直陈语气一致，未增写为已证结论。核验通过。
4. **$\mathcal A^{N,-1}$ 与 $\mathcal A^{M,2}$ 记号**：`ch05.tex:9`（成品 p4）保留源文的 $\mathcal A^{N,-1}$（上标 N），并在 `ch05.tex:4` 加译注说明与同段/式 (4) 的 $M$ 写法不一致；式 (4) 的 $\mathcal A^{M,2}$、式 (13) 后的 $U(1)_{2M}$ 等均照源，未擅改。核验通过。
5. **Gauss $\beta_1$ 符号张力**：`ch04.tex:9`（成品 p3）保留 $\mathcal G_{\beta_1}=\widetilde{\mathcal G}_{\beta_1}$；`ch04.tex:21` 译注准确列出附录按字面的 $\Pi_{\beta_1}=\widetilde\Pi_{\beta_1}$、$\widetilde{\mathcal G}_{\beta_1}=-d_4\widetilde\Pi_{\beta_1}$、$\mathcal G_{\beta_1}=d_4\Pi_{\beta_1}$，联立得 $\mathcal G_{\beta_1}=-\widetilde{\mathcal G}_{\beta_1}$。附录 A (A8)–(A10)（成品 p9）与式 (9) 均照源排印，未改符号。核验通过。
6. **A16/A17 系数与文字**：`ch14.tex:44–53`（成品 p10）的两式左端仍印 $e^{2\pi i\int_{M_4}(\overline g_2^{\rm b})^2}$，未擅补 $1/(2M)$；A17 末尾仍为 $-2\pi i\,2M\int_{M_3}(\frac M2 a\wedge da+a\wedge\overline g_2^{\rm b})$；紧随 A16 的「对 a,c 积分便可重现右边」照源。`ch14.tex:57` 译注说明与 p8 同段/p3 式 (10) 相位的 $1/(2M)$ 差异及「右端/左端」方向疑点。核验通过。
7. **B8 前的最后一项 $^3$**：`ch15.tex:61`（成品 p11）照录 $+\frac{1}{4!}F_1(da-B_2)^3$；`ch15.tex:62` 译注指出按二项展开次数配 $1/4!$ 通常应为 $(\cdots)^4$，疑为原书指数笔误，未擅改。式 (B8) 仍为 $I_4^{\rm D7}=2I_4^{\rm D5}$，与源一致。核验通过。
8. **式 (C6) 前的度规**：`ch16.tex:28`（成品 p12）的 $ds^2_{W_5}$、$r_s$、$R(r)$、$ds^2_{\mathbb R^3}=\frac1{2r_0^2}(dr^2+r^2d\Omega_2)$ 与源逐字符对应；$d\Omega_2$ 与系数疑点为原文自带，已在 y26 记录，见 R09-04 的可选建议。另 C1 的 $\sqrt{-\det g^\shortparallel}$ 与 C7 的 $\sqrt{g^\shortparallel}$、C1/C7 的 $g^\parallel$ 与 $g^\perp$ 均按源分别保留（y27）。核验通过。
9. **表 (16)**：成品 p6 目检 11 列顺序为 Brane, $x_0,x_1,x_2,x_3,r,z_1,z_2,w_1,w_2,w_3$；D3 的 X 位于 $x_0,r,z_1,z_2$，D5 的 X 位于 $x_0,x_1,x_2,w_1,w_2,w_3$，F1 的 X 位于 $x_0,x_3$，与源 TeX 及底本页面图逐格相符；无错列。核验通过。
10. **图 1 与题名页**：成品 p1 题名、英文原题、四作者与三单位、关键词、原题信息、摘要、引言开头、图 1（D3/D5→D5/D3+F1；H/$\mathcal N_3^{(1)}$→$\mathcal N_3^{(1)}$/H）及图注齐全；原 TikZ 几何/颜色/标签未改，仅译 caption，`\ref{fig:HW}` 引用正确。核验通过。
11. **摘要与展望语气**：摘要按 arXiv v2 原文四句全译（含「In turn」→「反过来」两处），无增删结论；展望中的 `tempting`/`conjecture` 译「很有吸引力」/「猜测」，未来工作与已完成结果区分清楚；致谢人名、ERC/NSF/Simons 编号、Simons 合作项目名、Lewiner Institute 等照源。核验通过。
12. **脚注/译注/文献计数与编号**：成品共 **11 条脚注**，编号连续：#1（p2）、#2–#3（p3）、#4–#6（p4）、#7（p5）、#8（p6）、#9（p8）、#10（p10）、#11（p11）。其中**蓝色译注 9 条**：#1、#2、#3、#4、#5、#8、#9、#10、#11，均带 `[依据：…]` 或 `[译者按…]` 来源标记，可读、无越界；**原文脚注 2 条**为黑色 #6（原文 p3 的截断说明；成品 p4）与 #7（原文 p4 的两 $U(1)_M$ 融合脚注；成品 p5），成品中正文标记与脚注一一对应。参考文献 **41 条**（[1]–[4] 在 p6，[5]–[41] 在 p7）连续完整，[36]/[38] 对应原 `.bbl` 的 Note1/Note2，末条 [41] Klebanov–Tseytlin 完整；无缺号重号。**另注**：源 PDF（RevTeX）把这两条 `\footnote` 排在参考文献 [36]/[38]，正文以 [36]/[38] 标记而非页脚脚注；成品同时保留页脚脚注与文献条目，见 R09-06。
13. **Gauss 术语一致性（可接受）**：源文本身交替使用 `Gauss law constraint(s)` 与 `Gauss constraint(s)`；译文 ch01/ch04/ch10/ch14 主要用「Gauss 定律约束」，ch13 用「Gauss 约束」，与源文交替大体对应。ch04:7、ch04:25 在源为 `Gauss constraints/constraint`（无 law）处译为「Gauss 定律约束」，属可接受的同义并称，未改变含义。两种中文说法在物理文献中均可接受；若追求逐词对应，可只作一致性统一（可选），不阻断。其余关键术语「非可逆对称性、对称性拓扑场论（SymTFT）、广义对称性、拓扑缺陷、装束（dress）、凝聚缺陷、正则动量、反常流入、Wilson 面、和乐、对称性增强拓扑相（SET）、Stückelberg 配对、快子凝聚、世界体积、翘曲因子」全篇一致；仅 R09-01 的 stacking 用词可再区分。
14. **编号公式连续**：成品中主文 **(1)–(17)**、附录 A **(A1)–(A17)**、附录 B **(B1)–(B8)**、附录 C **(C1)–(C8)** 全部出现且连续，无重号漏号；`.aux` 的标签页码与页面图一致（如 `eq_fusion`→p2、`Gauss`→p3、`good_operator`→p4、`D7D5`→p5、`eq:branesyst`→p6、`app_bulk`→p8、`app:D5brane`→p11、`app:Myers`→p12）。

## 附录 A：实际执行的命令（均只读；`-B`/`PYTHONDONTWRITEBYTECODE=1` 防写字节码）

工作目录：`D:\数译发布\gitee_shuyi\08_source_code\SY22-09_全息与膜的非可逆对称性`

```powershell
$env:PYTHONDONTWRITEBYTECODE = '1'
Set-Location -LiteralPath 'D:\数译发布\gitee_shuyi\08_source_code\SY22-09_全息与膜的非可逆对称性'

python -B '工程文件\work\tools_checkchunks.py' -v
python -B '工程文件\work\tools_matheq.py' -v

$tk = 'D:\数译发布\gitee_shuyi\04_playbook\tools\translate_kit.py'
python -B $tk gate 'D:\数译发布\gitee_shuyi\08_source_code\SY22-09_全息与膜的非可逆对称性'
python -B $tk check 'D:\数译发布\gitee_shuyi\08_source_code\SY22-09_全息与膜的非可逆对称性'   # 不带 --out，未写报告文件
python -B $tk contract 'D:\数译发布\gitee_shuyi\08_source_code\SY22-09_全息与膜的非可逆对称性' --check

Get-FileHash -Algorithm SHA256 -LiteralPath '成品\SY22-09_全息与膜的非可逆对称性.pdf'
Get-FileHash -Algorithm SHA256 -LiteralPath '源码\main.pdf'
pdfinfo '成品\SY22-09_全息与膜的非可逆对称性.pdf'
pdfinfo 'source\main.pdf'
```

另以只读 Python 正则/文本脚本完成（未落盘改文件）：

- 对 `源码/main.log`、`build_final.stdout.txt` 独立统计 error/Overfull/Underfull/Missing/undefined 与警告条数；
- 将 `arxiv_src/Non-InvsHolov2.tex` 原文行 574–1768 去注释、旧宏 `\be/\ba/\ea/\ee/\nn` 规范化、折叠空白后，与 16 个 `工程文件/work/src_chunks/chNN_src.tex` 的连接做序列比对；
- 用 `final_text.txt`、`main.aux` 与页面图核对公式号、文献号和脚注号。

**未执行** `工程文件/work/tools_finalize.py`：该脚本会运行 xelatex 并向 `源码/` 写 `main.pdf/main.aux/main.log`、向 `成品/` 拷贝 PDF，超出只读授权；已改用对其输出 `build_final.stdout.txt` 与最终 `源码/main.log` 的独立只读复算（计数见附录 B）。

## 附录 B：关键计数、日志证据与页面映射

### B.1 机械检查（终态）

| 检查 | 结果 |
| --- | --- |
| `tools_checkchunks.py -v` | **16/16 PASS**；合计 **汉字 7,247、译注 9、失败项 0**（exit 0）。逐块：ch01 915/1、ch02 397/0、ch03 347/1、ch04 478/1、ch05 372/1、ch06 402/1、ch07 436/0、ch08 321/0、ch09 354/1、ch10 387/0、ch11 634/1、ch12 343/0、ch13 261/0、ch14 705/1、ch15 294/1、ch16 601/0。 |
| `tools_matheq.py -v` | **16/16 PASS**；逐块行间公式体合计 **51**、行内数学合计 **546**、失败 **0**（exit 0）。 |
| `translate_kit.py gate .` | 通过（exit 0）：「通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔」。 |
| `translate_kit.py check .` | 通过（exit 0）：16 个 chunk、36,224 字符；环境数 0/0；译注 9 条、缺来源标记 **0**；路线注 0 条、缺页码 0 条；黑名单 0、悬空引用 0、中文间半角标点 0、残留标记 0；术语表 138 条，未在译文中出现 21 条（仅提示）；译注密度 1.0 条/千字（正常）。 |
| `translate_kit.py contract . --check` | **16/16 块全部契约已填已审**（exit 0）。 |
| `源码/main.log` 独立复算 | `errors(^!)=0`、`Overfull \hbox=0`、`Overfull \vbox=0`、`Underfull \hbox=0`、`Underfull \vbox=0`、`Missing character=0`、`Reference … undefined=0`、`Citation … undefined=0`、`LaTeX Warning=0`、`Package … Warning=2`。`Output written on main.pdf (12 pages).`（2026-12-22 20:16:08） |
| `build_final.stdout.txt` | `pass 1/2/3 exit 0`；`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0`；`bytes: 461133`；`pages: 12`；`sha256: 81453a325244529c3aa598cea02f4a453fc05ba31d6ea507a62d33f7bd274ea9`。与本次独立计算的最终 PDF 哈希一致。 |

**非阻断警告（`main.log` 原文，完整行）**：

```text
Package pgf Warning: Snakes have been superseded by decorations. Please use the
 decoration libraries instead of the snakes library on input line 14.

Package amsmath Warning: Foreign command \over;
(amsmath)                \frac or \genfrac should be used instead
(amsmath)                 on input line 8.
```

说明：第一条来自底本 preamble 中 TikZ `snakes` 库的兼容性提示；第二条来自 `chunks/ch02.tex` 第 8 行（式 (1) 中源文 `\over` 写法）的 amsmath 提示。两条均不改变排版内容，不属于错误/溢出/缺字/未定义引用。`fontspec Info` 的 CJK script 提示为 `Info` 级，不计入上述两条 Warning。

### B.2 源块保真独立比对

将 `arxiv_src/Non-InvsHolov2.tex` 行 574–1768（正文 Introduction 至附录 C 末尾；不含参考文献与导言）去注释、规范化旧式公式宏并折叠空白后，与 16 个 `src_chunks/chNN_src.tex` 的连接比较：原文 54,146 字符、src_chunks 54,136 字符、相似度 **0.999908**；唯一非相等段为删去正文外的 `\appendix `（10 字符，`main.tex` 另行 `\appendix`），未见任何正文或数学差异。结合 `tools_checkchunks.py`、`tools_matheq.py` 与成品页面图，确认译文块对照的源块没有漏段/改式。

### B.3 数量与编号复算（最终成品）

- 页数/大小/哈希：**12 页 / 461,133 字节 / SHA-256 `81453A325244529C3AA598CEA02F4A453FC05BA31D6EA507A62D33F7BD274EA9`**；`pdfinfo`：A4（595.28 × 841.89 pt）、PDF 1.7、Title「全息与膜的非可逆对称性」；`源码/main.pdf` 与成品字节相同。底本 `source/main.pdf`：10 页、503,021 字节。
- 最终渲染：`工程文件/work/pages_png/p01.png`–`p12.png` 共 12 张，均 1241×1754，时间 20:16:11–12（晚于最终 PDF 的 20:16:08）；全部 12 页逐页目检。
- 编号公式：主文 (1)–(17) = 17，附录 A (A1)–(A17) = 17，B (B1)–(B8) = 8，C (C1)–(C8) = 8，**共 50 个编号公式**，连续无缺。`final_text.txt` 提取的 `(n)`/`(A n)`/`(B n)`/`(C n)` token 与 `.aux` 的 `newlabel` 页码及页面图三方相符。
- 脚注：原文脚注 **2**（黑色 #6、#7）＋译注 **9**（蓝色 #1、#2、#3、#4、#5、#8、#9、#10、#11）＝ **11** 条，正文标记连续；9 条译注全部含 `[依据：…]` 或 `[译者按…]` 来源标记。
- 参考文献：`refs.tex` 41 个 `\bibitem`，与原文 `.bbl` 的 41 个条目键一致；成品 p6 的 [1]–[4]、p7 的 [5]–[41] 连续完整；[36]、[38] 是原 `.bbl` 的 Note1/Note2（原脚注式条目），未误删。[41] 末条完整。注：原 PDF 将这两个 `\footnote` 排成文献 [36]/[38] 并在正文引用；成品另保留黑色页脚脚注，形成 R09-06 所述的结构性重复。
- 图/表：图 1 共 1 幅（p1，原 TikZ 保留）；表 (16) 为 11 列、3 行数据（D3/D5/F1），X 位置已逐格复核。

### B.4 成品页面结构（目检+aux/final_text 对读）

| 成品页 | 内容 |
| ---: | --- |
| 1 | 题名、英文原题、作者与单位、关键词/原题信息、摘要、引言开头、图 1 及图注 |
| 2 | 引言末段；场论；式 (1)–(5)；蓝色译注 #1 |
| 3 | 从全息构造对称性；式 (6)–(8)；对称性生成元；式 (9)；译注 #2、#3 |
| 4 | 方案 (i)/(ii)；式 (10)；远红外 $PSU(M)$；式 (11)；D-膜作为对称性生成元；式 (12) 前；译注 #4、#5；原文脚注 #6 |
| 5 | D-膜末段；非可逆融合与 Myers 效应；式 (13)；tachyon 猜想段；'t Hooft 线与 Hanany–Witten；式 (14)、(15)；原文脚注 #7 |
| 6 | 表 (16)；式 (17)；展望；致谢；说明；参考文献 [1]–[4]；译注 #8 |
| 7 | 参考文献 [5]–[41]（末条 [41] 完整） |
| 8 | 附录 A 开头；反常流入与一致截断；式 (A1)–(A3)；译注 #9 |
| 9 | $c_0$ 对偶化；式 (A4)–(A6)；正则动量与 Gauss 约束；式 (A7)–(A10) |
| 10 | 由 Gauss 定律约束构造对称性生成元；式 (A11)–(A17)；译注 #10 |
| 11 | 附录 B：D5-膜作用量与约化；式 (B1)–(B8)；译注 #11 |
| 12 | 附录 C：Myers 效应回顾及其在 $S^3$ 上 D5-膜的应用；式 (C1)–(C8) |

目检未发现公式越出版心、裁切、乱码、错号、孤立标题或几乎空页；p7 为参考文献整页，p8 直接接附录 A，无孤立空白页。可见的非阻断版式项仅 R09-05 的宽式编号折行。

### B.5 实际覆盖的页与体裁

- **p1**：题名/摘要/引言/图 1（摘要与引言开头）。
- **p2–3**：场论式 (1)–(5)、全息式 (6)–(8)、Gauss 与式 (9)（理论正文/公式密集页）。
- **p3–4**：对称性生成元、Option (i)/(ii)、式 (10)；远红外 SET、式 (11)；D-膜式 (12)。
- **p4–5**：D5 探针与 WZ、Myers 融合式 (13)、tachyon 猜想段、't Hooft 线式 (14)–(15)。
- **p5–6**：Hanany–Witten 图景、表 (16)、式 (17)、展望/致谢/说明、参考文献开头。
- **p6–7**：参考文献 [1]–[41] 全段（结尾完整）。
- **p8–10**：附录 A (A1)–(A17)（含宽公式页、脚注、跨页公式编号）。
- **p11**：附录 B (B1)–(B8)。
- **p12**：附录 C (C1)–(C8)。

以上正文与附录页均已与 `arxiv_src/Non-InvsHolov2.tex` 对应段落（并经 `source/main.pdf` 原页图核对关键公式/表列/脚注）对读；最终成品页图全部目检完毕。
