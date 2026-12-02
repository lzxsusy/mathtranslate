# -*- coding: utf-8 -*-
"""把六个「待考」按底本与文献判定后改写：改正文或改为校注/译注。二进制读写，保持 LF。"""
import io, sys, os

S = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'chapters')

def edit(fn, pairs):
    p = os.path.join(S, fn)
    data = open(p, 'rb').read().decode('utf-8')
    for old, new in pairs:
        if data.count(old) != 1:
            raise SystemExit('MATCH %d in %s: %r' % (data.count(old), fn, old[:60]))
        data = data.replace(old, new)
    open(p, 'wb').write(data.encode('utf-8'))
    print('ok', fn)

# 1) c00: “as such” 指 proofs → 正文改清楚，待考改译注
edit('c00.tex', [
 ('它们的证明（正式如此标出）紧随其陈述之后不久给出。',
  '它们的证明（书中正式标为“证明”）紧随陈述之后不久给出。'),
 ('\\noindent\\textbf{待考：}“which are formally labeled as such” 中的 “as such” 指代不明：可指这些证明在书中被正式标为“证明”，也可指这些定理被正式标为“定理”。此处暂保留原译，俟作者核定。',
  '\\noindent\\textbf{译注：}“which are formally labeled as such” 中的 “as such” 指上文的 proofs，即这些证明在书中正式以“证明”标出，以区别于全书多数定理“证明远在其后”的惯例；原译“正式如此标出”指代不明，今改。'),
])

# 2) c01a: 保留原译，把“待考”改为带判据的译注
edit('c01a.tex', [
 ('\\noindent\\textbf{待考：}英文同句作“which are all finite if F is local, and all infinite if F is global”。“它们”当指 (1.2.3) 中的三个集合：椭圆集与单集由离散数据 $(N_O,N_S,\\eta)$ 参数化，局部有限、整体无限并无疑义；但 $\\widetilde{\\mathcal{E}}(N)$ 还含非椭圆数据，其 $s$ 的共轭类可连续变化，局部域上是否仍有限，待核。',
  '\\noindent\\textbf{译注：}英文同句作“which are all finite if F is local, and all infinite if F is global”，就 (1.2.3) 而言。$\\mathcal{E}_{\\mathrm{ell}}(N)$ 由离散数据 $(N_O,N_S,\\eta)$ 参数化（见上文），局部有限、整体无限并无疑义；但 $\\widetilde{\\mathcal{E}}(N)$ 还含非椭圆数据，其半单元 $s$ 的共轭类在局部域上可连续变化，故该句若按一般的内窥数据定义理解，对 $\\widetilde{\\mathcal{E}}(N)$ 未必成立。译文照原书，读者引用时留意。'),
])

# 3) c03b: (3.5.6) 漏印波浪号 → 补上
edit('c03b.tex', [
 ('f_G(\\pi) = \\sum_{\\tau\\in T(G)} n(\\pi, \\tau) f_G(\\tau)',
  'f_G(\\pi) = \\sum_{\\tau\\in \\widetilde{T}(G)} n(\\pi, \\tau) f_G(\\tau)'),
 ('\\noindent\\textbf{待考：}(3.5.6) 的求和指标原文作 $T(G)$，但紧随其后的 $n(\\pi, \\tau)$ 只对 $\\tau \\in \\widetilde{T}(G)$ 定义，(3.5.3) 中的 $f_G(\\tau)$ 也先对 $\\tau \\in \\widetilde{T}(G)$ 给出；英文原文同样作 $T(G)$（第 156 页），是否漏印波浪号，抑或另有约定，俟考。',
  '\\noindent\\textbf{译注：}原书 (3.5.6) 的求和指标印作 $T(G)$。但 (3.5.3) 只对 $\\tau \\in \\widetilde{T}(G)$ 定义了 $f_G(\\tau)$，紧随其后的 $n(\\pi, \\tau)$ 也只在 $\\widetilde{T}(G)$ 上给出；$T(G)$ 是未加中心扩张的 $W_0^G$-轨道集，与 $\\widetilde{T}(G)$ 并不同一。故此处系原书漏印波浪号，译文补作 $\\widetilde{T}(G)$。'),
])

# 4) c04a2: 原书就是 W′（撇号），不是上标 1
edit('c04a2.tex', [
 ('\\noindent\\textbf{待考：}原书此式及 (4.3.4) 的求和指标印作 $W^1_{\\psi,\\mathrm{reg}}$（右上标“1”指 $w \\neq 1$），译本全章统一作 $W\'_{\\psi,\\mathrm{reg}}$，索引亦随之作 $W\'_{\\psi,\\mathrm{reg}}$（第 190 页）。二者为同一对象，此处未改。',
  '\\noindent\\textbf{校注：}原书第 190 页的记号即 $W\'_{\\psi,\\mathrm{reg}}$（撇号，非上标“1”），其定义为去掉恒等元后的 $W_{\\psi,\\mathrm{reg}}$；这一记号的作用是排除 $M = G^0$ 的项，故当 $\\overline{S}_\\psi$ 有限时集合为空。'),
])

# 5) c05a: S 与 H 各司其职，不是笔误
edit('c05a.tex', [
 ('\\noindent\\textbf{待考：}按 (5.2.6)，$f^*(\\psi^*)$ 中的 $f^*$ 应属于 $\\widetilde{\\mathcal{H}}(G^*)$，而此处印作 $\\widetilde{\\mathcal{S}}(G^*)$；查英文原书同处亦作 $\\widetilde{\\mathcal{S}}(G^*)$，c05b 的类比公式取 $f^*\\in\\widetilde{\\mathcal{H}}(G^*)$，未能定谳，暂存原文。',
  '\\noindent\\textbf{校注：}此处 $f^*\\in\\widetilde{\\mathcal{S}}(G^*)$ 并非笔误。按 (2.1.2)，稳定线性形式可等同于 $\\widetilde{\\mathcal{S}}(G^*)$ 上的线性形式；$\\psi^*$-成分的稳定特征标只依赖 $f^*$ 在 $\\widetilde{\\mathcal{S}}(G^*)$ 中的像，故在其上取值。紧随其后的 $^0\\mathcal{S}^*_{\\mathrm{disc},\\psi^+}$ 含全部 $\\psi$-成分，方才定义在更大的 $\\widetilde{\\mathcal{H}}(G^*)$ 上。两个空间各司其职。'),
])

# 6) c07a: (7.2.9) 漏点 → 补点并注
edit('c07a.tex', [
 ('\\dot\\psi = \\dot\\psi_1 \\boxplus \\cdots \\boxplus \\dot\\psi_r, \\qquad \\psi_i \\in \\dot{\\widetilde{\\mathcal{F}}}_{\\mathrm{sim}}(N_i).',
  '\\dot\\psi = \\dot\\psi_1 \\boxplus \\cdots \\boxplus \\dot\\psi_r, \\qquad \\dot\\psi_i \\in \\dot{\\widetilde{\\mathcal{F}}}_{\\mathrm{sim}}(N_i).'),
 ('\\noindent\\textbf{待考：}(7.2.9) 的右端条件印作 $\\psi_i \\in \\dot{\\widetilde{\\mathcal{F}}}_{\\mathrm{sim}}(N_i)$：集合带点，而 $\\psi_i$ 无点；左端各成分则记作 $\\dot\\psi_i$（参 (7.2.8)）。对照 (5.3.1) 的对应写法，此处似应统一为 $\\dot\\psi_i$，姑仍其旧，待核底本。',
  '\\noindent\\textbf{译注：}原书 (7.2.9) 的成员条件印作 $\\psi_i$，而集合是带点的 $\\dot{\\widetilde{\\mathcal{F}}}_{\\mathrm{sim}}(N_i)$，左端各成分亦记作 $\\dot\\psi_i$（参 (7.2.8) 与 (5.3.1) 的同型写法）。显系原书漏点，译文补作 $\\dot\\psi_i$。'),
])
print('done')
