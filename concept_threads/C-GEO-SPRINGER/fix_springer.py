import json
from pathlib import Path
p=Path('thread.json'); d=json.loads(p.read_text(encoding='utf-8'))
# evidence
E={e['evidence_id']:e for e in d['evidence']}
# remove old E6, rebuild list
new=[]
for e in d['evidence']:
 if e['evidence_id']=='E6': continue
 new.append(e)
E={e['evidence_id']:e for e in new}
E['E1'].update(source_lines='45-53', page_pdf='27', quote=r'\[\Tor(S):=\{M\in\Coh(X\times S)\mid M\text{ 在 }S\text{ 上平坦，每个几何纤维均为挠层}\}.\]',
              role='定义长度 d 的挠层叠 Tor(S) 与 Tor^d，以及 Quot 图册；这是全 thread 的对象。')
E['E2'].update(source_lines='71-81', page_pdf='28', quote=r'令 $\widetilde{\Tor}^d$ 为长度 $d$ 挠层中完整旗的叠：',
              role='定义旗叠、π、o_d、s_d、r_d 与 Grothendieck–Springer 图；并含 79 行关于标量自同构胚叠/刚性化的 transnote。')
E['E5'].update(quote=r'\[\operatorname{Spr}_E^d:=\pi_!o_d^*(E^{\boxtimes d})[d]\in D_c^b(\Tor^d).\]',
              role='定义 Springer–Laumon 层 Spr_E^d；S_d 作用来自 rss 覆盖的 Springer 单值，经中间延拓扩展，不是旗的字面置换。')
new.append(dict(evidence_id='E6a', source_file=E['E2']['source_file'].replace('ch04.tex','ch02.tex'), source_lines='222-241', page_pdf='17', relation='analogue', verification='source_checked',
 quote=r"""\[\operatorname{Mod}_n^{-i}:=\{(\mathcal V'\hookrightarrow\mathcal V)\mid\mathcal V/\mathcal V'\in\Tor^i\}.""",
 role='定义 Mod_n^{-i} 与有序解消 φ；为 T01 提供 ch02 侧的对象。'))
new.append(dict(evidence_id='E6b', source_file=E['E2']['source_file'].replace('ch04.tex','ch02.tex'), source_lines='243-256', page_pdf='18', relation='route', verification='source_checked',
 quote=r'\[\operatorname{Spr}_i:=\varphi_!\operatorname{IC}_{\widetilde{\operatorname{Mod}}_n^{-i}}\]',
 role='定义 Spr_i=φ_!IC，并给出中间延拓、S_i 作用与 d_i；为 T07 提供 ch02 侧的构造。'))
new.append(dict(evidence_id='E7', source_file=E['E2']['source_file'], source_lines='173-175', page_pdf='31', relation='special_case', verification='source_checked',
 quote=r'\[\Tor_x^d\simeq\cN_d/\GL_d,\]',
 role='局部模型：在 x 附近 Tor_x^d≃N_d/GL_d；通常 Springer 解消只出现在局部幂零层，整体是 GS 解消。'))
d['evidence']=new
# tasks
T={t['task_id']:t for t in d['tasks']}
T['T01']['source_refs']=['E1','E6a']
T['T02']['source_refs']=['E2']
T['T02']['expected_points'][2]=r"$s_d$ 在无重数支撑上把 $\Tor^{d,\mathrm{rss}}$ 展成标量自同构胚叠；不是 $\pi$ 本身。"
T['T03']['source_refs']=['E2','E3']
T['T03']['expected_points'][2]=r"因此 $\pi$ 的覆盖性只对 rss 轨迹且经刚性化后成立；不能把它推广到所有非 rss 点。"
T['T04']['source_refs']=['E4','E7']
T['T04']['expected_points'][0]=r"通常 Springer 解消的底是幂零锥 $\cN_d$；在 $x$ 附近 $\Tor_x^d\simeq\cN_d/\GL_d$，$\pi$ 限制到 $\Tor_x^d$ 上就是 Springer 解消。"
T['T04']['expected_points'][2]=r"图：$\mathfrak c_d \xrightarrow{s}\mathfrak{gl}_d^{\mathrm{reg}}/\GL_d\to\mathfrak c_d$，且 $\widetilde{\mathfrak{gl}}_d/\GL_d\to\mathfrak{gl}_d/\GL_d\to\mathfrak c_d$，$\mathfrak t_d\to\mathfrak c_d=\mathfrak t_d/W$；$s$ 是 Kostant 截面（标准存在性）。"
T['T04']['expected_points'][3]=r"Kostant 截面给出特征多项式商的分裂；它不是把整个 $\mathfrak{gl}_d$ 变成幂零锥。"
T['T05']['source_refs']=['E5']
T['T06']['source_refs']=['E2','E3']
T['T06']['expected_points'][0]=r"错在全空间：$\pi$ 在非 rss 上不是有限平坦覆盖；纤维性态逐层变化，不能一概说正维。"
T['T07']['source_refs']=['E5','E6a','E6b']
T['T07']['expected_points'][0]=r"同为旗解消上的 $\pi_!$ 构造，但系数不同：$\Spr_E^d$ 用 $E^{\boxtimes d}[d]$，$\Spr_i$ 用 $\operatorname{IC}$；不是同一公式。"
T['T07']['expected_points'][1]=r"$\Spr_E^d$ 在 $\Tor^d$ 上，$\Spr_i$ 在 $\Mod_n^{-i}$ 上；$d_i=i(n-i)$ 是符号直和项的归一，不是 $\Spr_i$ 的整体移位。"
T['T08']['source_refs']=['E4','E7']
T['T08']['expected_points'][1]=r"$\mathfrak{gl}_d^{\mathrm{reg}}\to\mathfrak c_d$ 的一般纤维才是正则伴随轨道；商叠 $\mathfrak{gl}_d^{\mathrm{reg}}/\GL_d\to\mathfrak c_d$ 的粗纤维是点、叠纤维是 $BZ(x)$（rss 处 $Z=T$）。"
T['T08']['expected_points'][2]=r"把“底同构”误读成“$\mathfrak t_d/W$-丛”是范畴错误：$\mathfrak t_d/W$ 不是群；正确说法是“有 Kostant 截面的正则伴随商”。"
for t in d['tasks']:
 t['status']='candidate'; t['verification']='source_checked'
# relations
d['relations']=[
 {'from_evidence':'E1','to_evidence':'E2','relation':'route','note':'Tor^d 的旗叠'},
 {'from_evidence':'E2','to_evidence':'E3','relation':'mechanism','note':'刚性化后才是 S_d 覆盖'},
 {'from_evidence':'E2','to_evidence':'E4','relation':'analogue','note':'Grothendieck–Springer 平行图'},
 {'from_evidence':'E2','to_evidence':'E5','relation':'route','note':'Spr_E^d 用 π 构造'},
 {'from_evidence':'E6a','to_evidence':'E2','relation':'analogue','note':'Mod_n 的有序解消与 Tor^d 旗叠平行'},
 {'from_evidence':'E6a','to_evidence':'E6b','relation':'route','note':'由 Mod_n 到 Spr_i'},
 {'from_evidence':'E6b','to_evidence':'E5','relation':'analogue','note':'两种 Springer 层构造'},
]
d['concept']['distinctions']=[
 r"$\Tor^d$ 是挠层叠；$\widetilde{\Tor}^d$ 是旗叠；$\Tor^{d,\mathrm{rss}}$ 是无重数轨迹。",
 r"$\pi$ 在非 rss 上不能假定是覆盖；覆盖性只对 rss 轨迹且经刚性化后成立。",
 r"$\Tor_x^d\simeq\cN_d/\GL_d$ 是局部模型；整体 $\Tor^d$ 的 étale 局部模型是 $\mathfrak{gl}_d/\GL_d$，需 GS 图。",
 r"$\Spr_E^d$ 的 $S_d$ 作用来自刚性化覆盖的 Springer 单值，经中间延拓扩展，不是旗的字面置换。",
 r"$X$ 需为光滑射影连通曲线；$\Tor^d\simeq[\Quot/\GL_d]$ 还需 $X$ 真且 $H^0(X,\cO_X)=k$。",
]
d['concept']['definition_zh']=r"长度 $d$ 的挠层叠 $\Tor^d$ 的完整旗叠 $\widetilde{\Tor}^d$，经忘旗映射 $\pi$ 给出解消；在无重数轨迹上经刚性化成为有序 $S_d$ 覆盖，并与 $\mathfrak{gl}_d$ 的 Grothendieck–Springer 图平行。"
d['caveats']=[
 r"本 thread 只处理挠层叠的旗解消；$\Mod_n^{-i}$ 的版本作为类比，不把两者等同。",
 r"$\pi$ 的“覆盖”结论只对 rss 轨迹、且经刚性化后成立；非 rss 纤维性态需逐层核。",
 r"Kostant 截面存在性用经典定理；源文只给图，不证明。",
 r"$X$ 为光滑射影连通曲线；Quot 商需 $X$ 真且 $H^0(X,\cO_X)=k$。",
 r"`page_status.pdf_checked=false`、`human_reviewed=false`；页码按源书 `\srcpage` 索引。",
]
d['quality']['source_checked']=7
d['quality']['ai_reader']='pending'
d['quality']['b2_score']=None; d['quality']['b2_hf']=None
p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
with open('tasks.jsonl','w',encoding='utf-8') as f:
 for t in d['tasks']: f.write(json.dumps(t,ensure_ascii=False)+'\n')
print('json fixed', len(d['evidence']), len(d['tasks']))
