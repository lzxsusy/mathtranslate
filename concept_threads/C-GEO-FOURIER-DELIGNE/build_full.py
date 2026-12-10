import json
from pathlib import Path
ev=json.load(open('_ev.json',encoding='utf-8'))['evidence']
tasks=[
 dict(task_id='T01',type='state_theorem',source_refs=['E1'],question='写出 Fourier–Deligne 变换 F_{V/S} 的定义、核与归一化，并说明 [r](r/2) 中两项各自的作用。',expected_points=['定义是 p^∨_!(p^*K⊗⟨-,-\⟩^*L_ψ)[r](r/2)','[r] 是移位，(r/2) 是 Tate 扭转','r=rank V→S；r/2 可半整数，系数域含 √q'],evidence_expectation='E1 给公式；E2 给归一化解释'),
 dict(task_id='T02',type='explain_mechanism',source_refs=['E1','E2'],question='为什么取 [r](r/2) 后 F_{V/S} 对反常 t-结构 t-正合？',expected_points=['p^∨_! 与 p^∨_* 经 Verdier 对偶只差移位/Tate 扭转','归一化恰好抵消这一差别','故 t-正合'],evidence_expectation='E2 的 transnote'),
 dict(task_id='T03',type='evaluate_argument',source_refs=['E2'],question='源文 transnote 说“t-正合函子把单对象送到单对象（可能带平移）”。这句话对吗？若不对，F 保持单反常层还需要什么？',expected_points=['不对：t-正合不保单对象；有反例（如某些消去函子）','F 是范畴等价（KL85/Juteau）加 t-正合，才保单对象','仅 t-正合可能把单对象送到扩张/非单对象'],evidence_expectation='E2 是待纠错句；需用标准范畴论修正'),
 dict(task_id='T04',type='explain_mechanism',source_refs=['E1','E3'],question='为什么 Aut\'_E 可以写成 F(j_!q^*L_E)？这里的 j、q 各是什么？',expected_points=["j:Coh'_1↪Coh_1^+ 是开嵌入","q:Coh'_1→Tor 是商映射","F 把紧化上的层送到对偶丛；Whittaker 配对使 Aut'_E 成为该 Fourier 变换"],evidence_expectation='E3 的公式与配对'),
 dict(task_id='T05',type='compare_statements',source_refs=['E1','E4'],question='单个 F_{V/S} 与 Fourier 塔 F_k 是什么关系？为什么不能只做一次 Fourier 变换？',expected_points=['F_k 是逐层迭代：F_1=q_1^*L_E，F_{k+1}=F(j_{k,!}F_k)|_{Coh\'_{k+1}}','每层底空间/对偶丛不同，不能一次完成','最终 F_n 限制到 Bun\'_n 给 Aut\'_E'],evidence_expectation='E4 的递归'),
 dict(task_id='T06',type='explain_mechanism',source_refs=['E5'],question='C_k 的两个条件是什么？归一化次数 ndeg 下界为什么是 nk(2g-2)？',expected_points=['Ext^1(Ω_X^{k-1},M_k)=0（向量丛条件）','ndeg(M_k^tf)>nk(2g-2)','保证 Serre 对偶扩张丛/消失定理可用'],evidence_expectation='E5'),
 dict(task_id='T07',type='cross_source_synthesis',source_refs=['E3','E5'],question='Fourier 描述与 Drinfeld 洁净延拓定理（ch05:53-70）如何配合？为什么先做 Fourier 再证洁净性？',expected_points=['F 把 Aut\'_E 变成 j_!q^*L_E 的 Fourier 变换','洁净性 j_!=j_* 使 F 作用在单反常层上','否则紧支撑推前不保反常性'],evidence_expectation='E3/E5 + 本章主线'),
 dict(task_id='T08',type='evaluate_argument',source_refs=['E1','E2'],question='判断：“F 对反常 t-结构 t-正合，所以它把单反常层送到单反常层。”错在哪里？',expected_points=['t-正合不保简单性；需等价性/更细的 t-正合+光滑性','即使保，也可能带平移；归一化要排除平移','F 的等价性见 KL85/Juteau'],evidence_expectation='E2 的弱句 + 标准修正'),
]
concept=dict(concept_id='C-GEO-FOURIER-DELIGNE',canonical_name_zh='Fourier–Deligne 变换与 Fourier 塔',canonical_name_en='Fourier–Deligne transform and the Fourier tower',definition_zh=r'Fourier–Deligne 变换 $\mathsf F_{V/S}$ 把秩 $r$ 向量丛 $V\to S$ 上的构造层送到对偶丛 $V^\vee$ 上，核为配对拉回的 Artin–Schreier 层，归一化 $[r](r/2)$ 使其对反常 $t$-结构 $t$-正合；GLC 用它把 $\Aut_E^{\prime}$ 写成洁净延拓的 Fourier 变换，并用 Fourier 塔逐层处理 $\GL_n$。',review_status='candidate',distinctions=[r'$\mathsf F_{V/S}$ 是单个向量丛上的变换；Fourier 塔 $F_k$ 是沿 $\Coh_k$ 的逐层迭代。',r'$t$-正合不等于保单对象；保单对象还需 $\mathsf F$ 是范畴等价（KL85/Juteau）并排除平移。',r'$[r](r/2)$ 的 $[r]$ 是移位、$(r/2)$ 是 Tate 扭转；二者一起抵消 $p^\vee_!$ 与 $p^\vee_*$ 的 Verdier 对偶差。',r'源文 transnote 说“t-正合函子把单对象送到单对象”过强；本 thread 把它标为待纠错句。'])
thread=dict(concept=concept,title='Fourier–Deligne 变换与 Fourier 塔',theorem=r"$\mathsf F_{V/S}(\cK)=p^\vee_!(p^*\cK\otimes\langle-,-\rangle^*\cL_\psi)[r](r/2)$ 对反常 $t$-结构 $t$-正合；在 GLC 中 $\Aut_E'\simeq\mathsf F(j_!q^*\cL_E)$，一般 $\GL_n$ 需用 Fourier 塔 $F_{k+1}=\mathsf F(j_{k,!}F_k)|_{\Coh_{k+1}'}$ 逐层构造。",evidence=ev,tasks=tasks,relations=[
 dict(**{'from_evidence':'E2','to_evidence':'E1','relation':'warning','note':'源文对归一化的解释；末句过强'}),
 dict(**{'from_evidence':'E3','to_evidence':'E1','relation':'application','note':'用 F 识别 Aut\'_E'}),
 dict(**{'from_evidence':'E4','to_evidence':'E1','relation':'construction','note':'迭代 F 得 Fourier 塔'}),
 dict(**{'from_evidence':'E5','to_evidence':'E4','relation':'condition','note':'C_k/ndeg 是塔成立的条件'})],caveats=[r'源文 E2 末句“t-正合函子把单对象送到单对象”是错的：t-正合不保简单性；F 保单反常层依赖它是范畴等价（KL85/Juteau）并排除平移。',r'$[r](r/2)$ 中 $r/2$ 可半整数，系数域需含 $\sqrt q$；$\Qell$ 满足。',r'“洁净延拓”$j_!=j_{!*}=j_*$ 是本章主线的关键假设；未证前不能把 $j_!q^*\cL_E$ 当单层。',r'Fourier 塔的中间开子叠 $C_k$ 必须比 $\Bun_k$ 大；只限制到 $\Bun_k$ 会漏掉挠余核缺陷层。'],quality=dict(status='candidate',source_checked=5,pdf_checked=False,human_reviewed=False,ai_reader='pending',b2_score=None,b2_hf=None),status='candidate')
Path('thread.json').write_text(json.dumps(thread,ensure_ascii=False,indent=1),encoding='utf-8')
with open('tasks.jsonl','w',encoding='utf-8') as f:
 for t in tasks: f.write(json.dumps(t,ensure_ascii=False)+'\n')
print('thread',len(ev),len(tasks))
