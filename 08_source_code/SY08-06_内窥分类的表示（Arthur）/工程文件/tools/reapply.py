# -*- coding: utf-8 -*-
"""Re-apply reviewer edits to c05a/c05b (pristine restore + notes re-insert)."""
import io, os, glob

D = os.path.join(os.path.dirname(__file__), '..', 'src', 'chapters')


def load(f):
    return io.open(os.path.join(D, f), 'r', encoding='utf-8', newline='').read()


def save(f, s):
    io.open(os.path.join(D, f), 'w', encoding='utf-8', newline='').write(s)


def insert_notes(text, pairs):
    """pairs: list of (anchor_substring, paragraph). Insert after anchor line, bottom-up."""
    lines = text.split('\n')
    found = []
    for anchor, para in pairs:
        hits = [i for i, l in enumerate(lines) if anchor in l]
        if len(hits) != 1:
            raise SystemExit('anchor %r matched %d lines' % (anchor, len(hits)))
        found.append((hits[0], para))
    for i, para in sorted(found, reverse=True):
        lines[i + 1:i + 1] = ['', para]
    return '\n'.join(lines)


# ---------------- c05a ----------------
s = load('c05a.tex')
subs = [
    ('是一个连通阿贝尔双扭子（connected abelian bitorsor）',
     '是一个连通阿贝尔双挠子（connected abelian bitorsor）'),
    ('还是一个阿贝尔扭子（abelian torsor）',
     '还是一个阿贝尔挠子（abelian torsor）'),
    ('为 $S_\\psi$ 的商 $\\mathcal{S}_\\psi$ 中包含椭圆元素',
     '为 $S_\\psi$ 的商 $\\overline{\\mathcal{S}}_\\psi$ 中包含椭圆元素'),
]
for a, b in subs:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)

noteA = (r'\noindent\textbf{校注：}这里的 $G^\vee$ 不是对偶群 $\widehat{G}$，而是与 $G$ 成对的另一分裂内窥资料：'
         r'当 $N$ 为偶数且 $\eta_\psi=1$ 时，$\eta_G$ 不能唯一确定单资料，$G$ 与 $G^\vee$ 的对偶群分别为 '
         r'$Sp(N,\mathbb{C})$ 与 $SO(N,\mathbb{C})$；两者共用一个 Siegel 极大 Levi 子群 $L$。')
noteB = (r'\noindent\textbf{校注：}$\Lambda$ 衡量 $G^\vee$ 的全局缠结关系失效的程度：两个转移映射 '
         r'$f\mapsto f^L$ 与 $f^\vee\mapsto f^{\vee,L}$ 的像相同（均为 $\widetilde{\mathcal{S}}^0(L)$），'
         r'所以 ${}^0\mathcal{S}^{G^\vee}_{\mathrm{disc},\psi}$ 与 $\mathcal{S}^{G^\vee}_{\mathrm{disc},\psi}$ '
         r'之差只能是 $\widetilde{\mathcal{S}}^0(L)$ 上线性形式的拉回；引理 5.1.4 证明该线性形式存在并给出'
         r'稳定重数公式的修正项，推论 5.1.5 则说明它来自 $G^\vee(\mathbb{A})$ 的酉特征标。')
noteC = (r'\noindent\textbf{校注：}由 $|\mathcal{S}_\psi| = 2^{r-1}$（$q$ 个 $O(2)$ 与 $r-q$ 个 $O(1)$ '
         r'因子的分支群取符号特征标的核）与 $|\widetilde{\mathrm{Out}}_N(G,\psi)| = 2^\varepsilon$，'
         r'上式给出 $\frac{1}{2}\,2^{-\varepsilon}\,2^{1-r}\,(1/2)^q = (1/2)^{q+r+\varepsilon}$。')
noteD = (r'\noindent\textbf{待考：}按 (5.2.6)，$f^*(\psi^*)$ 中的 $f^*$ 应属于 $\widetilde{\mathcal{H}}(G^*)$，'
         r'而此处印作 $\widetilde{\mathcal{S}}(G^*)$；查英文原书同处亦作 $\widetilde{\mathcal{S}}(G^*)$，'
         r'c05b 的类比公式取 $f^*\in\widetilde{\mathcal{H}}(G^*)$，未能定谳，暂存原文。')

s = insert_notes(s, [
    (r'它们在 $\mathcal{S}(L)$ 中有共同的像', noteA),
    (r'$\widetilde{\mathcal{S}}^0(L)$ 上的一个线性形式', noteB),
    (r'应为大写 $N$。', noteC),
    (r'与其预期值之差。', noteD),
])
save('c05a.tex', s)
print('c05a done')

# ---------------- c05b ----------------
t = load('c05b.tex')
a = '(5.4.16) 为零于是蕴涵'
assert t.count(a) == 1
t = t.replace(a, '(5.4.16) 为零，于是蕴涵')

cand = glob.glob(r'C:\Users\admin\AppData\Local\Temp\c05b.cur.tex') + glob.glob('/tmp/c05b.cur.tex')
cur = io.open(cand[0], 'r', encoding='utf-8', newline='').read()
notes = [l for l in cur.split('\n') if l.startswith(r'\noindent\textbf{校注：}')]
assert len(notes) == 3, len(notes)
n1, n2, n3 = notes
t = insert_notes(t, [
    (r'$\widetilde{\mathcal{F}}_{\mathrm{ell}}(G_+)$ 中。', n1),
    (r'hold only for proper subparameters', n2),
    (r'对我们而言真是万幸', n3),
])
save('c05b.tex', t)
print('c05b done')
