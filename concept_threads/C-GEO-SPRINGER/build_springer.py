import json
from pathlib import Path

ROOT = Path(r"C:\Users\admin\Downloads\_audit\mathtranslate")
SRC = "08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters"
BOOK = "陈麟《Introduction to Geometric Langlands Theory》（2023 秋清华讲义，中文译注校订版）"
T = "C-GEO-SPRINGER"

evidence = [
 dict(evidence_id="E1", source_file=f"{SRC}/ch04.tex", source_lines="45-53", page_pdf="27",
      relation="definition", verification="source_checked",
      quote="它按长度分解：",
      role="定义长度 d 的挠层叠 Tor^d 及 Quot 图册；这是全 thread 的对象。"),
 dict(evidence_id="E2", source_file=f"{SRC}/ch04.tex", source_lines="71-76", page_pdf="28",
      relation="route", verification="source_checked",
      quote=r"令 $\widetilde{\Tor}^d$ 为长度 $d$ 挠层中完整旗的叠：",
      role="定义旗叠、π、o_d、s_d、r_d 与 Grothendieck–Springer 图；这是解消的几何骨架。"),
 dict(evidence_id="E3", source_file=f"{SRC}/ch04.tex", source_lines="76", page_pdf="28",
      relation="mechanism", verification="source_checked",
      quote=r"将这些标量自同构刚性化后，$\pi$ 成为通常的有序 $S_d$ 覆盖 $X^{d,\mathrm{rss}}\to X^{(d),\mathrm{rss}}$。",
      role="说明只在无重数轨迹上、且经刚性化后 π 才是 S_d 覆盖；不是全空间覆盖。"),
 dict(evidence_id="E4", source_file=f"{SRC}/ch04.tex", source_lines="82-84", page_pdf="28",
      relation="analogue", verification="source_checked",
      quote=r"\[\mathfrak c_d\xrightarrow{s}\mathfrak{gl}_d^{\mathrm{reg}}/\GL_d\longrightarrow\mathfrak c_d,\]",
      role="给出与 Grothendieck–Springer 图平行的图表：Kostant 截面 s、正则伴随商、特征多项式商。"),
 dict(evidence_id="E5", source_file=f"{SRC}/ch04.tex", source_lines="87-94", page_pdf="29",
      relation="route", verification="source_checked",
      quote=r"定义次数 $d$ 的 Springer–Laumon 层为",
      role="定义 Springer–Laumon 层 Spr_E^d = π_! o_d^*(E^{⊠d})[d]；说明 S_d 单值作用来自中间延拓，不是旗的字面置换。"),
 dict(evidence_id="E6", source_file=f"{SRC}/ch02.tex", source_lines="238-241", page_pdf="17",
      relation="analogue", verification="source_checked",
      quote=r"现在定义有序解消，也称 Springer 解消：",
      role="跨节证据：Mod_n^{-i} 的有序解消与 π_!IC 给出 Springer 层 Spr_i，机制与 Tor^d 的旗解消平行但对象不同。"),
]
tasks = [
 dict(task_id="T01", type="compare_statements", difficulty="easy",
      prompt="Tor^d 与 Mod_n^{-i} 都出现“有序解消/旗”，它们是不是同一个对象？给出各自的对象与区别。",
      status="candidate", verification="source_checked",
      source_refs=["E1","E6"],
      expected_points=[
        r"Tor^d 是 X 上长度 d 的挠 coherent 层叠（每个几何纤维为挠层）；Mod_n^{-i} 是 Bun_n 的紧化修改叠。",
        r"两者都有“完整旗”解消 \widetilde{\Tor}^d 与 \widetilde{\Mod}_n^{-i}，但底空间、纤维与支撑映射不同。",
        r"不能把两个旗叠等同；只能说它们共享 Springer/旗解消的机制。"]),
 dict(task_id="T02", type="state_theorem", difficulty="easy",
      prompt="写出 \widetilde{\Tor}^d、π、o_d、s_d、r_d，并说明 π 忘去什么。",
      status="candidate", verification="source_checked",
      source_refs=["E2"],
      expected_points=[
        r"\widetilde{\Tor}^d=\{0=M_0\subset\cdots\subset M_d=M\mid \length(M_i/M_{i-1})=1\}。",
        r"π 忘去旗，o_d 记录有序商 M_i/M_{i-1} 的支撑；s_d 是支撑映射，r_d 是对称化 X^d→X^{(d)}。",
        r"π 的纤维是旗的选取；在无重数支撑上它是标量自同构胚叠，不是覆盖。"]),
 dict(task_id="T03", type="explain_mechanism", difficulty="hard",
      prompt="为什么 π 在 \Tor^{d,rss} 上经刚性化才成为 S_d 覆盖？说明标量自同构胚叠与刚性化的作用。",
      status="candidate", verification="source_checked",
      source_refs=["E2","E3"],
      expected_points=[
        r"无重数支撑点 {x_1,...,x_d} 上，每个 x_i 处可乘一个标量而保持同构类，形成 \Gm^d-band 的胚叠。",
        r"刚性化沿这个 band 添标记，消掉多余自同构，剩下的是 S_d-torsor。",
        r"所以 π 只在 \Tor^{d,rss} 刚性化后是有序 S_d 覆盖；在非 rss 轨迹上纤维维数正，不是覆盖。"]),
 dict(task_id="T04", type="compare_statements", difficulty="hard",
      prompt="通常的 Springer 解消与 Grothendieck–Springer 图在这里分别指什么？为什么不能把 \mathfrak{gl}_d 换成幂零锥？",
      status="candidate", verification="source_checked",
      source_refs=["E4"],
      expected_points=[
        r"局部于一点，挠层就是幂零自同态，旗就是 Springer 旗；通常 Springer 解消的底是幂零锥 \cN。",
        r"整体 \Tor^d 的局部模型是 \mathfrak{gl}_d/\GL_d，不是 \cN/\GL_d；所以需要 Grothendieck–Springer 图。",
        r"图：\mathfrak c_d \xrightarrow{s}\mathfrak{gl}_d^{reg}/\GL_d\to\mathfrak c_d，且 \widetilde{\mathfrak{gl}}_d/\GL_d\to\mathfrak{gl}_d/\GL_d\to\mathfrak c_d，\mathfrak t_d\to\mathfrak c_d=\mathfrak t_d/W；s 是 Kostant 截面。",
        r"Kostant 截面给出特征多项式商的分裂；它不是把整个 \mathfrak{gl}_d 变成幂零锥。"]),
 dict(task_id="T05", type="explain_mechanism", difficulty="hard",
      prompt="定义 Springer–Laumon 层 Spr_E^d，并解释为什么它是反常层、S_d 单值作用从哪里来。",
      status="candidate", verification="source_checked",
      source_refs=["E5"],
      expected_points=[
        r"\Spr_E^d=\pi_! o_d^*(E^{\boxtimes d})[d]\in D_c^b(\Tor^d)。",
        r"它是从正则半单轨迹 \Tor^{d,rss} 作出的中间延拓，因此是反常层。",
        r"S_d 作用来自 rss 上刚性化后的有序覆盖的 monodromy，再经中间延拓；不是任意置换一条旗的字面作用。"]),
 dict(task_id="T06", type="evaluate_argument", difficulty="hard",
      prompt="有人断言“π:\widetilde{\Tor}^d→\Tor^d 是 S_d-覆盖”。这句话在什么意义下对、什么意义下错？",
      status="candidate", verification="source_checked",
      source_refs=["E2","E3"],
      expected_points=[
        r"错在全空间：π 在非 rss 轨迹上纤维正维，且有 \Gm^d-band 的胚叠结构，不是覆盖。",
        r"对在 \Tor^{d,rss} 上、且先刚性化掉 band 之后：π 才是有序 S_d 覆盖 X^{d,rss}→X^{(d),rss}。",
        r"因此必须同时说“rss 轨迹”和“刚性化”两个条件；缺一不可。"]),
 dict(task_id="T07", type="cross_source_synthesis", difficulty="hard",
      prompt="比较 ch04 的 Spr_E^d 与 ch02 的 Spr_i：它们的构造公式相同吗？对象和底空间有什么不同？",
      status="candidate", verification="source_checked",
      source_refs=["E5","E6"],
      expected_points=[
        r"公式同为 π_!IC（或 π_!o^*E[dim]）型的 Springer 构造；都从旗解消取 pushforward。",
        r"Spr_E^d 在 \Tor^d 上，系数是 E^{⊠d}，移位 [d]；Spr_i 在 \Mod_n^{-i} 上，系数是 IC，移位由维数 d_i=i(n-i) 归一。",
        r"两者是同一机制在不同底空间/不同系数下的实例，不能直接等同；需先说明底空间与系数。"]),
 dict(task_id="T08", type="evaluate_argument", difficulty="hard",
      prompt="判断：“Grothendieck–Springer 图说明 \mathfrak c_d 与 \mathfrak t_d/W 同构，所以 \mathfrak{gl}_d^{reg}/\GL_d→\mathfrak c_d 是 \mathfrak t_d/W-丛。”错在哪里？",
      status="candidate", verification="source_checked",
      source_refs=["E4"],
      expected_points=[
        r"\mathfrak c_d=\mathfrak t_d/W 是对的；但 \mathfrak{gl}_d^{reg}/\GL_d→\mathfrak c_d 不是 \mathfrak t_d/W-丛，而是带有 Kostant 截面的正则伴随商。",
        r"Kostant 截面 s:\mathfrak c_d→\mathfrak{gl}_d^{reg}/\GL_d 给出分裂；一般纤维是正则伴随轨道，不是群 \mathfrak t_d/W 的 torsor。",
        r"把“底同构”误读成“丛结构”是常见错误；图表只说明特征多项式商与 Kostant 截面的关系。"]),
]
relations = [
 dict(**{"from":"E1","to":"E2","type":"builds_on","note":"Tor^d 的旗叠"}),
 dict(**{"from":"E2","to":"E3","type":"explains","note":"刚性化后才是 S_d 覆盖"}),
 dict(**{"from":"E2","to":"E4","type":"analogue_of","note":"Grothendieck–Springer 平行图"}),
 dict(**{"from":"E2","to":"E5","type":"builds_on","note":"Spr_E^d 用 π 构造"}),
 dict(**{"from":"E6","to":"E2","type":"analogue_of","note":"Mod_n 的有序解消与 Tor^d 旗叠平行"}),
]
thread = dict(
 thread_id=T,
 title="Springer 解消与 Grothendieck–Springer 图（挠层叠版）",
 concept="Tor^d 的旗解消与 Grothendieck–Springer 图",
 status="candidate",
 definition=r"长度 d 的挠层叠 $\Tor^d$ 的完整旗叠 $\widetilde{\Tor}^d$，经忘旗映射 $\pi$ 给出解消；在无重数轨迹上经刚性化成为有序 $S_d$ 覆盖，并与 $\mathfrak{gl}_d$ 的 Grothendieck–Springer 图平行。",
 theorem=r"$\pi:\widetilde{\Tor}^d\to\Tor^d$ 在 $\Tor^{d,\mathrm{rss}}$ 上经刚性化后是有序 $S_d$ 覆盖；$\Spr_E^d=\pi_!o_d^*(E^{\boxtimes d})[d]$ 是反常层；局部于一点它退化为 Springer 解消，整体对应 $\mathfrak{gl}_d$ 的 Grothendieck–Springer 图。",
 distinctions=[
  r"$\Tor^d$ 是挠层叠；$\widetilde{\Tor}^d$ 是旗叠；$\Tor^{d,\mathrm{rss}}$ 是无重数轨迹。",
  r"$\pi$ 在非 rss 轨迹上不是覆盖；必须先刚性化掉 $\Gm^d$-band。",
  r"$\Tor^d$ 的局部模型是 $\mathfrak{gl}_d/\GL_d$，不是幂零锥；通常 Springer 解消只是局部幂零部分。",
  r"$\Spr_E^d$ 的 $S_d$ 作用来自刚性化覆盖的 monodromy/中间延拓，不是旗的字面置换。"],
 caveats=[
  r"本 thread 只处理挠层叠的旗解消；$\Mod_n^{-i}$ 的版本作为类比，不把两者等同。",
  r"$\pi$ 的“覆盖”结论只对 rss 轨迹、且经刚性化后成立。",
  r"Grothendieck–Springer 图的 Kostant 截面存在性依赖 $\mathfrak{gl}_d$ 的经典理论；本 thread 不证明它。",
  r"`page_status.pdf_checked=false`、`human_reviewed=false`；页码按源书 `\srcpage` 索引。"] ,
 evidence=evidence, tasks=tasks, relations=relations,
 quality=dict(status="candidate", source_checked=6, pdf_checked=False, human_reviewed=False,
              ai_reader="pending", b2_score=None, b2_hf=None),
 sources=[BOOK],
)
thread["concept"] = dict(
 concept_id=T,
 canonical_name_zh="挠层叠的 Springer 解消与 Grothendieck–Springer 图",
 canonical_name_en="Springer resolution for torsion stacks and the Grothendieck–Springer diagram",
 definition_zh=thread["definition"],
 review_status="candidate",
 distinctions=thread["distinctions"],
)
Path("thread.json").write_text(json.dumps(thread, ensure_ascii=False, indent=1), encoding="utf-8")
with open("tasks.jsonl","w",encoding="utf-8") as f:
 for t in tasks: f.write(json.dumps(t,ensure_ascii=False)+"\n")
# candidates from cards
cards_dir=ROOT/"datasets/glc/cards/concepts"
cands=[]
for cid in ["springer-resolution","springer-sheaf","grothendieck-springer-parabolic-restriction"]:
 p=cards_dir/(cid+".json")
 if p.exists():
  d=json.loads(p.read_text(encoding="utf-8"))
  cands.append(dict(card_id=cid,title=d.get("title"),source_refs=[s.get("anchor") for s in d.get("sources",[])]))
with open("candidates.jsonl","w",encoding="utf-8") as f:
 for c in cands: f.write(json.dumps(c,ensure_ascii=False)+"\n")
# MD
def cell(x): return str(x).replace("|","\\|").replace("\n"," ")
ev_rows=[f"| {e['evidence_id']} | `{Path(e['source_file']).name}:{e['source_lines']}` | {e['page_pdf']} | {e['relation']} | {cell(e['role'])} |" for e in evidence]
t_rows=[f"| {t['task_id']} | {t['type']} | {','.join(t['source_refs'])} | {cell(t['prompt'])} |" for t in tasks]
md = r"""# __TITLE__

> thread: `__T__` · 状态: candidate · 源: 陈麟 GLC 讲义 ch04/ch02

## 1. 一句话
__DEF__

## 2. 核心陈述
__THM__

## 3. 定义与对象
- $\Tor^d$：$X$ 上长度 $d$ 的挠 coherent 层叠；$\Tor^d\simeq[\Quot^{\circ,d}_{\cO_X^{\oplus d}}/\GL_d]$。
- $\widetilde{\Tor}^d$：完整旗 $0=M_0\subset\cdots\subset M_d=M$，$\length(M_i/M_{i-1})=1$。
- $\pi:\widetilde{\Tor}^d\to\Tor^d$ 忘旗；$o_d$ 记录有序商支撑；$s_d$ 支撑映射；$r_d:X^d\to X^{(d)}$ 对称化。
- 局部模型：$X=\A^1$ 时 $\Tor^d\simeq\mathfrak{gl}_d/\GL_d$；一点处的挠层是幂零自同态，旗是 Springer 旗。

## 4. 机制
1. 旗叠给出解消；$\pi$ 的纤维是旗的选取。
2. 在无重数轨迹上每个支撑带 $\Gm$ 自同构，形成 $\Gm^d$-band 的胚叠。
3. 刚性化消掉 band 后，$\pi$ 成为有序 $S_d$ 覆盖 $X^{d,\mathrm{rss}}\to X^{(d),\mathrm{rss}}$。
4. $\Spr_E^d=\pi_!o_d^*(E^{\boxtimes d})[d]$ 是反常层；$S_d$ 作用经中间延拓，不是旗的字面置换。

## 5. 差异与边界
- $\Tor^d$ vs $\Mod_n^{-i}$：同为旗解消机制，但底空间/对象不同，不能等同。
- $\pi$ 只在 rss 上、且刚性化后是覆盖；非 rss 纤维正维。
- 通常 Springer 解消底是幂零锥；$\Tor^d$ 的局部模型是 $\mathfrak{gl}_d/\GL_d$，需 Grothendieck–Springer 图。
- Kostant 截面 $s:\mathfrak c_d\to\mathfrak{gl}_d^{\mathrm{reg}}/\GL_d$ 是分裂，不是 $\mathfrak t_d/W$-丛。

## 6. 证据表
| 证据 | 源 | 页 | 关系 | 作用 |
|---|---|---|---|---|
__EVROWS__

## 7. 任务
| 任务 | 类型 | 证据 | 要求 |
|---|---|---|---|
__TROWS__

## 8. 质量与缺口
- 状态：candidate；B0/B2 pending。
- `pdf_checked=false`、`human_reviewed=false`；全部 quote 已 source-checked。
- 待核：Kostant 截面存在性、$\pi$ 在非 rss 的纤维、$\Spr_E^d$ 的 $S_d$ 作用归一化。

## 9. 变更记录
- 初版：6 证据 / 8 任务；source lines + page 按 `\srcpage`。
"""
md = md.replace('__TITLE__', thread['title']).replace('__T__', T).replace('__DEF__', thread['definition']).replace('__THM__', thread['theorem'])
md = md.replace('__EVROWS__', '\n'.join(ev_rows)).replace('__TROWS__', '\n'.join(t_rows))
Path('THREAD.md').write_text(md, encoding='utf-8')
print('built', T, len(evidence), 'evidence', len(tasks), 'tasks')
