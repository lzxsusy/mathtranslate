# agent-b 核验笔记（2026-12-11，卡 6–10）

页码口径（先用页眉/页脚核对，再读正文）：

- `arXiv:1811.02468v6`（whittaker）：`p012.txt` 页眉 12、`p013.txt` 页眉 13 → **PDF 页 = 印刷页，偏移 0**（§1.2 范围）。
- `arXiv:0811.3264v1`（kp08）：`p014.txt` 页眉 13，`p001.txt` 页脚 `0` → **印刷页 = PDF 页 − 1**，卡自带 `page_note` 正确。
- `arXiv:1403.3981v3`（pchar）：`p006.txt` 页脚 6、`p017.txt` 页脚 17、`p030.txt` 页脚 30 → **偏移 0**（§3.4/§4.1 范围）。
- `arXiv:0905.2720`（ggl08）：`p008.txt` 页眉 8、`p009.txt` 页眉 9 → **偏移 0**。

---

## 6. whittaker/concept/prelim-shv-functor
verdict: issue
confidence: high
path: datasets/whittaker/cards/concepts/prelim-shv-functor.json
checks:
- [A/definition] ok — (1.3) 的函子方向与卡一致：`Shv:(Sch^aff_ft)^op → DGCat_cont`，态射 $S_1\xrightarrow f S_2$ 送 $f^!:\Shv(S_2)\to\Shv(S_1)$（PDF p.12，§1.2.1）。三种理论的系数域条件也对：$k$ 特征 0 时 $\Shv=\mathrm{D\!-\!mod}$、系数域 $e=k$；任意基域取 $\mathbb Q_\ell$ 可构造层 ind-完备化（$\ell$ 在 $k$ 中可逆）；基域 $\mathbb C$ 时系数域为任意特征 0 域（p.12 (i)(ii)(iii)）。
- [A/definition] ok — (1.4) 右 Kan 扩张到 $(\mathrm{PreStk}_{\mathrm{lft}})^{\mathrm{op}}$、以及任意态射都有 $f^!$，与 p.13 §1.2.2 逐句一致。ind-完备化只出现在 (ii)(iii)，与 `key_points[3]` 一致。
- [A/definition] ok — `key_points[1]` 把右 Kan 扩张说成「沿 $Sch^{aff}_{ft}\hookrightarrow Sch^{aff}$ 延拓」，只写了第一段（第二段沿 Yoneda 到 $\mathrm{PreStk}_{\mathrm{lft}}$ 未写）；右 Kan 扩张可复合，因此结论（延拓到预叠）本身不假，不判 issue，只在此记录。
- [B/sources] issue — `sources[1]`（右 Kan 扩张那句）的 `pages` 写成 [12]，但这句在 PDF/印刷 p.13；p.12 只到 (iii) 的结尾。
- [B/sources] issue — 两个 `anchor` 用的是英文底本行号却指到中译 `源码/chapters/01_prelim.tex`：:156 在该文件是 `\end{equation}`，:126 是 `\sssec{}  \label{sss:shvs}`。对应英文 `工程文件/work/src/01_prelim.tex` 才是 :126/:156。
- [C/internal] ok — `summary`/`definition.text`/`formulas`/`pitfalls` 记号统一（$f^!$、$\mathrm{PreStk}_{\mathrm{lft}}$、「右 Kan 扩张」）；4 个 `related` id 均存在；无 `verification` 字段可陈旧。
issues:
- severity: minor | aspect: sources | field: sources[1].pages
  card_says: `"pages": [12], "quote": "We apply to \\eqref{e:Shv} the procedure of right Kan extension`
  problem: 右 Kan 扩张 (1.4) 在 §1.2.2，位于 PDF/印刷 p.13；p.12 只含 (1.3) 与三种理论举例，翻到 p.13 才能找到这条引文。
  should_be: `"pages": [13]`（若想同时覆盖 (1.3)，写 [12, 13]）
  evidence: kind=txt, ref=/tmp/dvsrc/1811.02468/p013.txt 第 3 行（页眉 13）, quote="We apply to (1.3) the procedure of right Kan extension and obtain a functor"
  quote_grep: `grep -Fc "We apply to (1.3) the procedure of right Kan extension" /tmp/dvsrc/1811.02468/p013.txt` → 1（OK）；同一命令对 `p012.txt` → 0
- severity: minor | aspect: sources | field: sources[1].anchor
  card_says: `"anchor": "源码/chapters/01_prelim.tex:156"`
  problem: 该行号对应英文底本；在 `源码/chapters/01_prelim.tex` 里 :156 是 `\end{equation}`，右 Kan 扩张那句译文在 :153。`sources[0].anchor` 同病：:126 命中 `\sssec{}  \label{sss:shvs}`，正文在 :127。
  should_be: `"anchor": "源码/chapters/01_prelim.tex:153"`（或改指 `工程文件/work/src/01_prelim.tex:156`）
  evidence: kind=tex, ref=源码/chapters/01_prelim.tex:153, quote="对 \eqref{e:Shv} 作右 Kan 扩张，得到函子"
  quote_grep: `grep -Fn '对 \eqref{e:Shv} 作右 Kan 扩张，得到函子' 源码/chapters/01_prelim.tex` → 153（OK）；`awk 'NR==156{print}' 源码/chapters/01_prelim.tex` → `\end{equation}`
unverifiable_aspects: 无（三条理论的存在性不需要外部证据）。
notes: 页码口径见文件头。`key_points[0]`「统一的公理只有两条…」是卡的编辑性概括，§1.2 只列了三种理论并未陈述「最小公理」，不作为 issue 记录（解释性补充）。原始 PDF 的 (1.3)/(1.4) 与中译 `01_prelim.tex:126-156` 完全对应。
formalization_notes: 可先只形式化 (1.3)：圈/预叠上「函子 + 连续函子」的数据，其中「连续」与 DGCat_cont 的选取要显式；右 Kan 扩张建议作为假设（`KanExtension` 公理）而不是重新构造。

## 7. kp08/concept/line-operators-t-zero
verdict: issue
confidence: high
path: datasets/kp08/cards/concepts/line-operators-t-zero.json
checks:
- [A/theorem] ok — 结论与 §6.1 一致：t=0 时不存在 Wilson 型线算子（"This connection must be BRST-invariant up to a gauge transformation. At t = 0 there are no observables of this kind."，PDF p14=印刷 p13），'t Hooft 型也构造不出来（同上页）。
- [A/formula] ok — $F_{ij}=\epsilon_{ijk}\frac{\rho x^k}{2r^3}$（p.13）经 BPS 方程 $F_{ij}=\epsilon_{ijk}F_{4k}$ 得 $F_{4k}=\frac{\rho x^k}{2r^3}$，Minkowski 化 $F_{4k}\to-iF_{0k}$ 得 $F_{0k}=\frac{i\rho x^k}{2r^3}$：与卡的公式逐符号一致，系数 1/2 无漂移。
- [A/definition] issue — 定义里「存在的非局部算子是 [7] 的曲面算子，以及…束缚线算子」把 t=0 的非局部算子说成穷尽两类，但 §6.1 第一段就构造了第三类（descent 型：$\int_\gamma O^{(1)}$，取 $O=\operatorname{Tr}\sigma^2$ 得 $O^{(1)}=\operatorname{Tr}\psi\sigma$），它在 t=0 存在。
- [B/sources] issue — `sources[0].pages=[13]` 只覆盖 §6.1；卡里「曲面算子 / 束缚在曲面上的线算子」的断言出自 §6.2，在印刷 p.14（PDF p.15）。
- [B/sources] ok — `quote` 逐字（截断到 "gauge-invariant line"，原文续 "operator."）；`pdf_pages=[14]` 与 `page_note`（PDF=印刷+1，封面为 0）经 p001 页脚 "0"、p014 页眉 "13" 核实。
- [C/internal] ok — `summary`「既没有 Wilson 型…也没有 't Hooft 型」与 `theorems[0].statement` 一致；`pitfalls` 三条与 §6.2「there are no nontrivial 'bulk' line operators at t=0」也不冲突；4 个 `related` id 均存在。
issues:
- severity: major | aspect: definition | field: definition.text
  card_says: `在 t=0 的 GL-扭化理论中，二者都不存在；存在的非局部算子是 [7] 的曲面算子，以及由 β+iγ 的非可缩闭链给出的束缚线算子`
  problem: 对 t=0 存在的非局部算子作了穷尽列举，漏掉 §6.1 明确构造的 descent 型线算子 $\int_\gamma O^{(1)}$（$O=\operatorname{Tr}\sigma^2$，$O^{(1)}=\operatorname{Tr}\psi\sigma$，BRST 不变）。`summary` 的「剩下的非局部对象是…」重复了同一穷尽断言。
  should_be: 在列举前加「除 descent 型 $\int_\gamma O^{(1)}$ 之外」，或把句子改成「Wilson 型与 't Hooft 型都不存在；此外还有曲面算子…」
  evidence: kind=txt, ref=/tmp/dvsrc/0811.3264/p014.txt = 印刷 p.13 §6.1 第 1 段, quote="One kind of a line operator is built using the descent procedure"
  quote_grep: `grep -Fc "One kind of a line operator is built using the descent procedure" /tmp/dvsrc/0811.3264/p014.txt` → 1（OK）
- severity: minor | aspect: sources | field: sources[0].pages
  card_says: `"pages": [13]`
  problem: 卡中「[7] 的曲面算子」「由 β+iγ 的非可缩闭链给出的束缚线算子」出自 §6.2 Surface operators（印刷 p.14），不在 [13] 内。
  should_be: `"pages": [13, 14]`（并补 §6.2）
  evidence: kind=txt, ref=/tmp/dvsrc/0811.3264/p015.txt = 印刷 p.14 §6.2 首行, quote="6.2. Surface operators. Surface operators defined in [7] work equally"
  quote_grep: `grep -Fc "6.2. Surface operators. Surface operators defined in [7] work equally" /tmp/dvsrc/0811.3264/p015.txt` → 1（OK）
unverifiable_aspects: 无。
notes: 页码口径：PDF p.14 = 印刷 p.13（p001 页脚 "0"）；§6.2 在 PDF p.15 = 印刷 p.14。条件「奇点附近解变为阿贝尔的」原文有、卡只在 `notation` 里用 $\rho\in\mathfrak t$ 隐含，`proof.gap_note` 已自认 sketch，未单列 issue。术语「上特征格」= 原译注的 cocharacter lattice（中译 `ch-a3-01.tex` 译者注明确对应），不算术语错。
formalization_notes: 若要形式化，只能形式化「不存在满足 GNO 量子化的实电荷球对称标度不变奇异构形」这一命题（依赖 abelian/球对称/标度不变三条物理假设），'t Hooft 线算子本身没有形式化定义；建议把 GNO 条件写成 $\rho\in X_*(T)$ 的显式假设。

## 8. pchar/concept/abel-jacobi-map
verdict: issue
confidence: high
path: datasets/pchar/cards/concepts/abel-jacobi-map.json
checks:
- [A/definition] ok — $\operatorname{AJ}:\widetilde C\times X_\bullet(T)\to\operatorname{Bun}_T(\widetilde C/B)$，$(x,\check\lambda)\mapsto\mathscr O(\check\lambda x):=\mathscr O(x)\times^{\mathbb G_m,\check\lambda}T$，及 $\operatorname{AJ}^{\mathscr P}=\operatorname{Nm}^{\mathscr P}\circ\operatorname{AJ}$：与 PDF p.17 §3.4 逐句一致（$\widetilde C$ 在 $B^0$ 上光滑的前提也写了）。
- [A/theorem] ok — $W$-等变（对角作用/在 $\mathscr P$ 上平凡）、交换且乘性、$x\in\widetilde C_\alpha$ 时 $\operatorname{AJ}^{\mathscr P}(x,\check\alpha)=1$、$(\operatorname{AJ}^{\mathscr P})^\vee:\mathscr P^\vee\to\operatorname{Bun}^W_{\check T}(\widetilde C/B)$：均与 p.17 一致；单位元性质的机制 $\check\alpha+s_\alpha(\check\alpha)=0$ 与原文 $\bigotimes_w w\mathscr O(\check\alpha x)\simeq\bigotimes_{w\in W/s_\alpha}w\mathscr O(\check\alpha x+s_\alpha(\check\alpha)x)$ 的平凡化相容（p.17）。
- [A/definition] issue — `notation` 把 $X_*(T)$ 注成「余根格」，但原文 §2.1（p.6）定义 $X_\bullet(T)$ 为 $T$ 的**余特征群**（cocharacter group），余根格只是其中由余根张成的子格。
- [B/sources] ok — `quote` 与英文底本 `工程文件/work/src/02_dual1.tex:319` 逐字一致（$\rW$/$\tC$/$\xcoch(T)$/$\sP$ 的宏形式也一致）；`pages=[17]` 正确（p017.txt 页脚 17）；`section=§3.4` 正确；`anchor` 指到中译 `02_dual1.tex:225` 的 `% @card:` 标记行，正文从 :226/:233 起（该仓惯例，不判 issue）。
- [C/internal] ok — `summary`/`definition`/`key_points`/`formulas` 记号统一；`pitfalls` 第 1 条与中译 `02_dual1.tex:248` 的提醒（「并不意味着每个因子各自平凡」）一致；4 个 `related` id 均存在。`summary` 写终点为 $\operatorname{Bun}_T$（省掉 $(\widetilde C/B)$）属简写，与 `definition` 的 $\operatorname{Bun}_T(\widetilde C/B)$ 不矛盾。
issues:
- severity: minor | aspect: definition | field: definition.notation
  card_says: `$X_*(T)$：余根格`
  problem: 原文把 $X_\bullet(T)$ 定义为余特征群（cocharacter group），不是余根格（coroot lattice）；卡内后文又用 $\check\alpha$（余根）作为 $X_*(T)$ 的元素，术语层级被压平。中译本统一用「余特征群」（`01_hitchin.tex:10`）。
  should_be: `$X_*(T)$：余特征格（cocharacter lattice）`
  evidence: kind=txt, ref=/tmp/dvsrc/1403.3981/p006.txt 页脚 6，§2.1 Notations, quote="(resp. the cocharacter) group of T"
  quote_grep: `grep -Fc "(resp. the cocharacter) group of T" /tmp/dvsrc/1403.3981/p006.txt` → 1（OK）
unverifiable_aspects: 无。
notes: 页码口径：PDF p.6/17/30 的页脚分别为 6/17/30，偏移 0。`pages=[17]` 正确。注意原文 PDF 抽取把 $X^\bullet$ 与 $X_\bullet$ 都渲染成 "X•"，因此卡 8 用 $X_*(T)$、卡 9 用 $\mathbb X^\bullet$ 不能单凭 PDF 判定（见卡 9 notes）。
formalization_notes: AJ 的定义可直接形式化（$\mathscr O(x)\times^{\mathbb G_m,\check\lambda}T$ 是 $T$-torsor 的标准拉回）；单位元性质需要「$\bigotimes_{w\in W}w\mathscr O(\check\alpha x)$ 的 $W$-等变平凡化」这一显式数据，建议作为引理而不是结论。

## 9. pchar/remark/mult-relation-omega
verdict: pass
confidence: high
path: datasets/pchar/cards/remarks/mult-relation-omega.json
checks:
- [A/formula] ok — 陈述与 PDF p.30 Remark 4.1.2 逐句一致：$\tilde e:\widetilde C\to T^*C\otimes\mathfrak t$（见 §2.4）、配对诱导 $\nu:\widetilde C\times\mathbb X\to(T^*C\otimes\mathfrak t)\times\mathbb X\to T^*C$、$\nu^*\omega_C\in\Gamma(\widetilde C,\Omega_{\widetilde C}\otimes\mathfrak t)^W$、$\theta_{\widetilde C}=\nu^*\omega_C$；$W$ 在 $\widetilde C\times\mathbb X$ 上对角作用也写了。
- [A/theorem] ok — `why` 引的 §4.2.4 作用恒等式在 p.32 确有：Remark 4.2.4 说 "Remark 4.1.2 together with Corollary 4.2.2 implies that $a^*\theta_m=\check\nu^*(\omega_C)\boxtimes\theta_m$"，与卡的归因一致；推论 4.2.2（$\theta_\kappa$ 乘性）也在 p.31。
- [B/sources] ok — `quote` 与英文底本 `工程文件/work/src/04_mult.tex:61-62` 逐字一致（原文续 "Let $\tilde e:\dots$"）；`pages=[30]` 正确（p030.txt 页脚 30）；`section=§4.1`、编号 Remark 4.1.2 均可定位；`anchor` :46 命中中译的 `\begin{remark}\label{relation with omega}`。
- [C/internal] ok — `pitfalls` 关于「原书写未定义的 `\remark{}`、中译按 remark 环境排印、编号 4.1.2」与中译 `04_mult.tex:54-57` 的 `annote` 完全一致；`formulas` 只有一条且与 `statement` 一致；3 个 `related` id 均存在。
issues: []
unverifiable_aspects: `why` 里「$G=\mathrm{GL}_n$ 时即 BB 定理 4.12 的变体」：sources 只覆盖 p.30，本地 `/tmp/dvsrc` 与 `08_source_code` 内找不到可定位的「BB 定理 4.12」，无法核实，不判 issue。
notes: 页码口径：p030.txt 页脚 30，偏移 0。符号 $\mathbb X^\bullet$ vs $\mathbb X_\bullet$：PDF 抽取两者都成 "X•"，但「自然的 $W$-等变配对」按求值配对 $\mathbb X^\bullet\times\mathfrak t\to k$ 才无需选不变型，且中译 `04_mult.tex:47` 用 `\xch`（$=\mathbb X^\bullet$），故卡的 $\mathbb X^\bullet$ 有据，不判 issue。
formalization_notes: $\theta_{\widetilde C}=\nu^*\omega_C$ 可写成「典范 1-形式的拉回」等式，需先形式化 cameral 曲线 $\widetilde C\to B$、$\tilde e$ 与 $\nu$；$(\ ,\ )$ 吃掉群论部分的说法属解释，不进形式陈述。

## 10. ggl08/deriv/abelian-duality-from-selfdual-gerbe
verdict: issue
confidence: high
path: datasets/ggl08/cards/derivations/abelian-duality-from-selfdual-gerbe.json
checks:
- [A/formula] issue — `steps[0]` 的符号账错：按卡自己写下的 $\star H=\star F\wedge dy-F\wedge dx$（这是四维 $\star_4^2=+1$ 即欧氏 $M_4$ 的结果），把 $T^2$ 定向反过来只会让 $\star$ 整体变号，得 $\star H=F\wedge dx-\star F\wedge dy$，仍不等于 $H$；不可能「此时 $\star H=H$ 自动成立」。ansatz 自对偶的真正条件是四维星算子 $\star_4^2=-1$（$M_4$ 取 Lorentz 号差，正是原文 p.7「Lorentz signature −+++++」的要求），此时 $\star H=F\wedge dx+\star F\wedge dy=H$，且不需要改 $T^2$ 定向。
- [A/formula] ok — `steps[1]` $dH=0\Rightarrow dF=d\star F=0$（$F$ 不依赖 $x,y$，p.8 (3.3)）；`steps[2]` 系数 $1/(4e^2)$、$\theta/(8\pi^2)$ 与 p.8 (3.4) 一致；`steps[4]` $\tau=\theta/2\pi+4\pi i/e^2$ 与 (3.5) 一致；`steps[5]` $(x,y)\to(y,-x)$ 交换 $F$ 与 $\star F$ 与 p.9 一致。
- [A/theorem] ok — 定理/结论的层级正确：卡把「四维 $U(1)$ 对偶来自六维 $T^2$ 的模对称、经典作用量里被 ansatz 隐藏」写成结果，与 p.9 的表述一致；`gaps` 自认「长波极限」不是严格推导（p.7-8 原文也只是红外论证），诚实。
- [B/sources] ok — 三条 A 源引文均逐字命中：p.8 "where F is a two-form on M4" 与 "The coupling parameter"，p.9 "would exchange F and ⋆F"；`pages` 的 $[8,8]/[9,9]$ 区间写法与 p.8/p.9 页眉一致（偏移 0）。
- [B/sources] unverifiable — `sources[3]`（C = Gukov–Witten hep-th/0612073 p.13/17，供 E1 的 $i\theta$ 订正用）本地不存在：`/tmp/dvsrc` 无该 PDF，全盘 `find` 也无 `0612073`，无法核 `quote`。
- [C/internal] ok — `gaps[1]`、`pitfalls[0]` 与 `steps[0]` 说法一致（同一处符号问题的三处复述，故只报一条 issue）；`corrections[E1]` 与 `steps[3]` 一致，且「p.4 明说 $\tau\to\tau+1$ 来自瞬子数取整」在 p.4 属实（"as a reflection of the fact that the instanton number of a classical gauge field is integer-valued"）；3 个 `related` id 均存在。
issues:
- severity: major | aspect: formula | field: steps[0].text
  card_says: `可见自对偶要求 $T^2$ 取相反的定向（$dy\\wedge dx$），此时 $\\star H=H$ 自动成立`
  problem: 翻转 $T^2$ 定向 = 翻转六维定向，$\star\mapsto-\star$（与维数、号差无关）。所以由卡写下的 $\star H=\star F\wedge dy-F\wedge dx$ 只能得到 $\star H=F\wedge dx-\star F\wedge dy$，既非 $H$ 也非 $-H$；「选对定向即自对偶」不成立。真正使 ansatz 自对偶的是 $M_4$ 取 Lorentz 号差时 $\star_4^2=-1$：$\star(F\wedge dx)=\star F\wedge dy$、$\star(\star F\wedge dy)=F\wedge dx$，直接得 $\star H=H$；$T^2$ 定向与此无关。数值复核见 notes。
  should_be: 「按标准定向（$vol_4\wedge dx\wedge dy$）与 $M_4$ 的 Lorentz 号差，$\star_4^2=-1$，故 $\star(F\wedge dx)=\star F\wedge dy$、$\star(\star F\wedge dy)=F\wedge dx$，ansatz 自动自对偶；若 $M_4$ 取欧氏号差则 $\star H=\star F\wedge dy-F\wedge dx\neq H$，此 ansatz 与 $H=\star H$ 不相容（除非 $F=0$），翻转 $T^2$ 定向无法补救。」
  evidence: kind=txt, ref=/tmp/dvsrc/local/ggl08/p007.txt = 印刷 p.7 第 1 段, quote="selfdual, obeying H = ⋆H, where ⋆ is the Hodge star operator"
  quote_grep: `grep -Fc "selfdual, obeying H = ⋆H, where ⋆ is the Hodge star operator" /tmp/dvsrc/local/ggl08/p007.txt` → 1（OK）；ansatz 见 `p008.txt`（(3.2)）：`grep -Fc "where F is a two-form on M4" /tmp/dvsrc/local/ggl08/p008.txt` → 1（OK）
unverifiable_aspects: `sources[3]`（Gukov–Witten hep-th/0612073 p.13 的 $e^{i\theta d}$、p.17 (2.26)）本地与 `/tmp/dvsrc` 均无，`corrections[E1]` 的外部依据无法核；E1 只看内部（p.4 瞬子数取整 + (3.5) 的 $4\pi i/e^2$）是自洽的。
notes: 页码口径：ggl08 PDF 页 = 印刷页（p.8/p.9 页眉）。第 1 步的数值复核（本地 Python，$g=(1,1,1,1)$ 与 $(-1,1,1,1)$ 两种 $M_4$ 号差，6 维取 $g_4\oplus\mathrm{diag}(1,1)$）：$M_4$ Lorentz 时 $\star H=H$（相等），翻转 $T^2$ 定向得 $\star H=-H$；$M_4$ 欧氏时 $\star H=\star F\wedge dy-F\wedge dx$（与卡写的一致）且 $\neq H$。即卡的公式与卡的结论分别对应两种号差，互相矛盾。`gaps[1]` 里「若按 $dx\wedge dy$ 则得到反自对偶，物理上等价」也不对：欧氏情形既不自对偶也不反自对偶。
formalization_notes: 第 1 步不能按卡的形式化（符号方向错，且 $T^2$ 定向不是自由度）；应先固定 6 维号差与 $M_4$ 号差，再陈述 $\star_6 H=H$。第 2、5、6 步（$dH=0\Rightarrow$ Maxwell、$\tau$ 的读出、$(x,y)\to(y,-x)$ 交换 $F/\star F$）可直接作为形式化目标。
