import json
from pathlib import Path
B=r'源码/chapters/ch05.tex'
ev=[]
ev.append(dict(evidence_id='E1',source_file=B,source_lines='27-30',page_pdf=33,relation='definition',verification='source_checked (2026-12-09)',quote=r'''\section{向量丛的 Fourier 变换}\label{sec:5.2}
设 $V\to S$ 为秩 $r$ 向量丛，$V^\vee\to S$ 为其对偶，$\langle-,-\rangle:V\times_S V^\vee\to\A^1$ 为配对。Fourier–Deligne 变换\cite{KL85}为
\[\mathsf F_{V/S}(\cK):=p_!^\vee(p^*\cK\otimes\langle-,-\rangle^*\cL_\psi)[r](r/2),\qquad\cK\in D_c^b(V).\]
采用这一归一化，它对于反常 $t$-结构是 $t$-正合的，并保持单反常层的不可约性。''',role='定义 F_{V/S}、归一化 [r](r/2) 与 t-正合性；全 thread 的对象。'))
ev.append(dict(evidence_id='E2',source_file=B,source_lines='31-33',page_pdf=33,relation='warning',verification='source_checked (2026-12-09)',quote=r'''\begin{transnote}{含糊点拨}
归一化 $[r](r/2)$ 的作用是把对偶的两支拉平：$p^\vee_!$ 与 $p^\vee_*$ 经 Verdier 对偶只差一个移位和扭转，取 $[r](r/2)$ 后 $\mathsf F_{V/S}$ 对反常 $t$-结构 $t$-正合。$r/2$ 可以是半整数，故系数域须含 $\sqrt q$，$\Qell$ 满足这一点。「保持单反常层的不可约性」不是算出来的，而是 $t$-正合加光滑性的形式后果：$t$-正合函子把单对象送到单对象（可能带平移）。
\end{transnote}''',role='源文对归一化的解释；末句“t-正合函子把单对象送到单对象”过强，是本 thread 的待纠错点。'))
ev.append(dict(evidence_id='E3',source_file=B,source_lines='47-52',page_pdf=34,relation='application',verification='source_checked (2026-12-09)',quote=r'''Whittaker 映射 $\square\to\Bun_N\to\Ga$ 恰好是配对
\[\Hom(\cO_X,L)\times\Ext^1(L,\Omega_X)\longrightarrow\Ext^1(\cO_X,\Omega_X)\simeq k.\]
因此，在 $\Coh_1$ 的这个开子叠上，
\[\Aut'_E\simeq\mathsf F(j_!q^*\cL_E),\qquad j:\\Coh'_1\hookrightarrow\Coh_1^+.\]''',role="把 Aut'_E 识别为洁净延拓的 Fourier 变换；这是 Fourier 工具用于 GLC 的入口。"))
ev.append(dict(evidence_id='E4',source_file=B,source_lines='75-82',page_pdf=34,relation='construction',verification='source_checked (2026-12-09)',quote=r'''对一般 $n$，希望迭代上述 Fourier 变换。令 $\Coh_k$ 为秩 $k$ 凝聚层的叠。定义
\[\Coh_k^+:=\{(M_k,s:\Omega_X^{k-1}\to M_k)\},\qquad\Coh'_k\subset\Coh_k^+\]
为 $s$ 在一般点单射的开轨迹。若 $s$ 在一般点单射，则 $\operatorname{coker}(s)$ 的秩为 $k-1$，所以 $\Coh'_k$ 映到 $\Coh_{k-1}$。递归从沿商映射 $q_1:\Coh'_1\to\Tor$ 的拉回开始：
\[F_1:=q_1^*\cL_E,\]
并朴素地置
\[F_{k+1}:=\mathsf F(j_{k,!}F_k)|_{\Coh'_{k+1}},\qquad j_k:\Coh'_k\hookrightarrow\Coh_k^+.\]''',role='Fourier 塔的递归构造；说明为什么单个 F 不够、要逐层迭代。'))
ev.append(dict(evidence_id='E5',source_file=B,source_lines='87-99',page_pdf=35,relation='condition',verification='source_checked (2026-12-09)',quote=r'''这一构造把 $C_k$ 的最终定义推迟了。这里使用的两个条件如下。设 $M_k\in C_k$，以 $M_k^{\mathrm{tf}}$ 表示它的无挠商。
首先，向量丛条件为
\[\Ext^1(\Omega_X^{k-1},M_k)\simeq\Ext^1(\Omega_X^{k-1},M_k^{\mathrm{tf}})=0.\]
其次，归一化次数必须足够大：
\[\ndeg(M_k^{\mathrm{tf}}):=\deg(M_k^{\mathrm{tf}})-\deg(\cO_X\oplus\Omega_X\oplus\cdots\oplus\Omega_X^{k-1})>nk(2g-2).\]''',role='C_k 的两个条件与归一化次数；说明 Fourier 塔在什么开子叠上成立。'))
json.dump({'evidence':ev},open('_ev.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('evidence',len(ev))
