# -*- coding: utf-8 -*-
"""按 7 份独立语义 QA 报告的 G 项（及少量明确的 A 项）回改译文。只做精确字符串替换并断言命中次数。
用法: python apply_qa_fixes.py [--apply]
"""
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CH = os.path.join(ROOT, '源码', 'chunks')
APPLY = '--apply' in sys.argv

# (chunk, old, new, expected_count)
R = [
# ---- qa01-07 ----
('ch01', '本领域论文的一个小样本是', '本领域的部分代表性论文见', 1),                       # G-01
('ch01', '瞬子模空间上的 spin 丛', '瞬子模空间上的旋量丛（spinor bundle）', 1),            # A-03
('ch02', '由此得到的表达式极其精细。', '由此得到的表达式极其微妙（极易出问题）。', 1),      # G-02
('ch03', '关于 Nekrasov 配分的非平凡恒等式', '关于 Nekrasov 配分函数的非平凡恒等式', 1),    # A-05
('ch05', '覆盖变换', '覆叠变换', None),                                                     # A-09
('ch06', '使得 $\\tilde A$-圈环绕', '使得 $\\tilde A$-闭链环绕', 1),                       # G-03
('ch06', '而 $\\tilde B$-圈环绕', '而 $\\tilde B$-闭链环绕', 1),
('ch06', '沿 A-圈积分 $\\lambda$', '沿 $A$-闭链积分 $\\lambda$', 1),
('ch07', '覆盖变换', '覆叠变换', None),                                                     # A-09
('ch07', '覆盖中不同的圈对应', '覆盖中不同的闭链对应', 1),                                   # G-04
('ch07', '把覆盖上的圈按', '把覆盖上的闭链按', 1),
('ch07', '对偶框架', '对偶标架', None),                                                     # G-05
('ch07', '在适当的腔中', '在适当的腔室中', 1),                                              # A-14 统一 chamber=腔室
# ---- qa08-14 ----
('ch11', '一个紧形变', '一个由紧算子给出的形变（compact deformation）', 1),                # G-01
('ch11', '定义为靶空间闭路空间上的函数', '定义为靶空间的环路空间上的函数', 1),              # G-04
('ch11', '一个 spin 丛', '一个旋量丛', 1),                                                  # G-05
('ch12', '\\text{(supersymmetric completion)}', '\\text{（超对称完备化）}', 1),            # G-02
('ch13', '通用联络', '万有联络', None),                                                    # G-03
('ch13', '通用主 $G$-丛', '万有主 $G$-丛', None),
('ch14', '低能有效拉氏量化简为', '低能有效拉氏量可化简为', 1),                              # A-07
# ---- qa15-21 ----
('ch16', '紧区域', '紧致区域', None),                                                       # G-02（同时覆盖 非紧区域→非紧致区域）
('ch16', '区域 $\\CD$ 非紧，', '区域 $\\CD$ 非紧致，', 1),
('ch18', '在腔 $0< \\epsilon < \\frac{1}{5}$ 中', '在腔室 $0< \\epsilon < \\frac{1}{5}$ 中', 1),  # G-01
('ch21', '$L^2$ 指标', '$L^2$-指标', 1),                                                   # G-03
('ch21', '普遍形式', '普适形式', None),                                                     # qa22 G-02
('ch21', '普遍耦合', '普适耦合', None),
# ---- qa22-28 ----
('ch22', '微扰 BPS 方程', '扰动 BPS 方程', 1),                                              # G-01
('ch25', '处的局域化取值，', '处的取值，', 1),                                              # G-03
('ch27', '全配分函数', '完整配分函数', None),                                               # G-04
('ch48', '全配分函数', '完整配分函数', None),                                               # G-04 孤例统一
('ch25', '开启辅助场的一个非 BPS 零模是有用的', '引入辅助场的一个非 BPS 零模是有用的', 1),  # A-01
('ch28', '开启非 BPS 模', '引入非 BPS 模', 1),
# A-02（ch23 gauged 改规范对称性）为可选可读性建议，经试改牵动分页未采纳，ch23/ch40 保留「被规范化」。
('ch27', '我们采用对应词典', '我们采用对应关系', 1),                                 # A-03
# ---- qa29-35 ----
('ch29', '我们可以用预势表示式 \\eqref{integrand in a} 中的第二行，', '我们可以用预势来表示式 \\eqref{integrand in a} 中的第二行，', 1),  # G-01
('ch31', '“奇异对偶”（strange duality）', '“奇异对偶”（Strange duality）', 1),            # G-02
('ch32', 'Strange 对偶：', '奇异对偶（Strange duality）：', 1),
('ch34', '$\\vartheta_j(\\tau,z)$ 是 $z$ 的奇函数，这发生在 $j=1$ 时；它也是 $z$ 的偶函数，这发生在 $j=2,3,4$ 时。',
         '当 $j=1$ 时，$\\vartheta_j(\\tau,z)$ 是 $z$ 的奇函数；当 $j=2,3,4$ 时，它是 $z$ 的偶函数。', 1),  # G-05
('ch34', '它们与记号 $\\theta_{ij}$ 通过下式相联系，该记号用于 \\cite{Nakajima:2003uh, Gottsche:2006bm}',
         '它们与 \\cite{Nakajima:2003uh, Gottsche:2006bm} 中所用的记号 $\\theta_{ij}$ 有如下关系：', 1),  # G-06
# ---- qa36-42 ----
('ch38', '注意 $q$-展开中 $v$（\\ref{vsmallR}）的指数属于 $-1/8 \\mod 1/4$。', '注意 $v$（\\ref{vsmallR}）的 $q$-展开中 $q$ 的幂次属于 $-1/8 \\mod 1/4$。', 1),  # G-01
('ch38', '，这与式（\\ref{eq:Phi-zero-CP2n}）方括号内的函数相反。', '；式（\\ref{eq:Phi-zero-CP2n}）方括号内的函数则不是这种情形。', 1),  # G-02
('ch38', '尽管恰是这类函数也出现在', '不过，恰恰是这类函数也出现在', 1),                     # G-03
('ch38', '，这些生成函数对 $n$ 遍历，且', '；这些生成函数以 $n$ 为求和指标，且', 1),         # G-04
# ---- qa43-49 ----
('ch45', '如果我们引入算子 $\\mathcal{P}_{\\ell}$，它翻转第 $\\ell$ 个分量的符号，而该分量位于 \n$\\mathfrak{p}$ 中，并且由于 $\\text{Re}(\\epsilon_1^{(\\ell)}) \\text{Re}(\\epsilon_2^{(\\ell+1)}) <0$ 且 $a=0$ 处为一阶极点，可得',
         '若引入算子 $\\mathcal{P}_{\\ell}$，它翻转 $\\mathfrak{p}$ 的第 $\\ell$ 个分量的符号，则由 $\\text{Re}(\\epsilon_1^{(\\ell)}) \\text{Re}(\\epsilon_2^{(\\ell+1)}) <0$ 且 $a=0$ 处的极点为一阶极点可知，', 1),  # G-01
('ch46', '因此，我们可以从每个等价类中选取一个代表元 $\\{\\mathfrak{p}\\}$，\n其中 $[\\{\\mathfrak{p}\\}]$ 是 $g$ 函数中的等价类；',
         '因此，我们可以从 $g$ 函数中的每个等价类 $[\\{\\mathfrak{p}\\}]$ 中选取一个代表元 $\\{\\mathfrak{p}\\}$；', 1),  # G-03
('ch46', '对于给定的三元组 $(\\ell,m,n)$，存在唯一的三元组 $(\\ell\', m\', n\')$（其中 $\\ell\'=1,\\cdots,\\chi$），',
         '对于给定的三元组 $(\\ell,m,n)$ 以及每个 $\\ell\'=1,\\cdots,\\chi$，都存在唯一的三元组 $(\\ell\', m\', n\')$，', 1),  # G-02
('ch46', '    \\item $\\{\\bar{\\mathfrak{p}}^{[\\ell]}\\}$ 与下面这个量处在同一个\n    等价类中，而这个量就是原来的\n    $\\{\\mathfrak{p}\\}$，\n    因此它是 $\\boldsymbol{k}$ 的一个代表元',
         '    \\item $\\{\\bar{\\mathfrak{p}}^{[\\ell]}\\}$ 与原来的 $\\{\\mathfrak{p}\\}$ 处在同一个等价类中，因此它是 $\\boldsymbol{k}$ 的一个代表元', 1),  # G-04
('ch48', '由 $\\bar{\\mathcal{Q}} \\mathcal{V}$ 在 (\\ref{eq:Stwisted-nI=0}) 的 $\\Omega$-背景下给出',
         '在 $\\Omega$-背景下由 (\\ref{eq:Stwisted-nI=0}) 中的 $\\bar{\\mathcal{Q}} \\mathcal{V}$ 给出', 1),  # G-05
]

fail = False
cache = {}
for cid, old, new, exp in R:
    if cid not in cache:
        p = os.path.join(CH, cid + '.tex')
        cache[cid] = open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    s = cache[cid]
    c = s.count(old)
    if c == 0 or (exp is not None and c != exp):
        print('FAIL', cid, 'count', c, 'expected', exp, '|', old[:90].replace('\n', '\\n'))
        fail = True
        continue
    cache[cid] = s.replace(old, new)
    print('OK', cid, 'x%d' % c, '|', old[:55].replace('\n', '\\n'), '->', new[:55].replace('\n', '\\n'))
if fail:
    print('NOTHING WRITTEN'); sys.exit(1)
if APPLY:
    for cid, s in cache.items():
        p = os.path.join(CH, cid + '.tex')
        open(p, 'w', encoding='utf-8', newline='').write(s)
    print('APPLIED', len(cache), 'files')
else:
    print('DRY OK')
