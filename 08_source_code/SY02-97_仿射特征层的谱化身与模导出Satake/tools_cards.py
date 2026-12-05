# -*- coding: utf-8 -*-
"""生成 资料卡/01-概念.tsv 与 资料卡/02-命题.tsv（制表符分隔，避免手写 \t 出错）。"""
import io, os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, '资料卡')

CONCEPTS = [
    ('C01', '奇异支撑', 'singular support',
     '对光滑概形 $Z$ 上的凝聚 D-模 $M$，其奇异支撑 $\\mu(M)$ 是 $T^{*-1}Z$ 中的锥形闭子集；对锥形闭子集 $\\Lambda$ 有中间小的子范畴 $\\DCoh_\\Lambda(Z)$。本文用它给「带指定支撑条件的层」定量。',
     'A §1.1 p 2', '全卷统一作「奇异支撑」，不写「奇点支撑」'),
    ('C02', '传统对', 'traditional pair',
     '光滑导出叠 $X$ 与锥形闭子集 $\\Lambda\\subset T^*X$ 组成的一对 $(X,\\Lambda)$，层论都在这一对上进行；$\\Lambda$ 的推拉沿对应关系传播。',
     'A §2.1 p 10', '原文 traditional pair；按 DI-08 译「映射对」，首次出现加译注说明来历'),
    ('C03', '卷积范畴', 'convolution category',
     '对 $X\\to Y$，$\\DCoh(X\\times_YX)$ 在 $\\Perf(Y)$-模意义下以积分变换为乘法，其中心与迹是本文的计算对象。',
     'A §1.2 p 3、§3.1 p 18', ''),
    ('C04', '范畴中心（Drinfeld 中心）', 'categorical center / Drinfeld center',
     '$Z(\\A)=\\Hom_{\\A^{op}\\otimes\\A}(\\A,\\A)$，带自然 $E_2$-幺半结构与泛中心映射 $Z(\\A)\\to\\A$。',
     'A §1.1 p 2（L194）', '三个同义名：范畴中心、Drinfeld 中心、范畴 Hochschild 上同调'),
    ('C05', '范畴的迹', 'categorical trace',
     '$\\Tr(\\A)=\\A\\otimes_{\\A^{op}\\otimes\\A}\\A$，带自然 $S^1$-作用与泛迹映射 $\\A\\to\\Tr(\\A)$；几何上对应环路空间的旋转。',
     'A §1.1 p 2（L200）', '同义名：范畴 Hochschild 同调'),
    ('C06', '积分变换', 'integral transform',
     '以核 $K\\in\\DCoh(X\\times_YX)$ 给出函子 $\\Perf(Y)$-线性自函子；同伴论文 BNP1 证明它是等价（representability）。',
     'A §1.2 p 3–4', ''),
    ('C07', '全化 / 增广单纯图', 'totalization / augmented simplicial diagram',
     '对增广单纯图 $[n]\\mapsto X_n$，$\\Tot\\{\\QC_{\\Lambda_\\bullet}(X_\\bullet),f^!_\\bullet\\}$ 把各层沿 $f^!$ 拼成 $X_{-1}$ 上的对象；下降定理即「增广给出等价」。',
     'A §1.3 p 5、§2.4 p 17', ''),
    ('C08', '下降理论', 'descent theory',
     '带奇点支撑的凝聚层沿恰当但非光滑的映射下降：面映射光滑 + Beck–Chevalley 方块严格笛卡儿 + $f^!$ 保守，则增广的 $\\Tot$ 与原范畴等价。',
     'A §1.3 p 5、§2.4 p 17', '本文两项关键技术之一'),
    ('C09', '全局 Steinberg 叠', 'global Steinberg stack',
     '$\\St_G=B/B\\times_{G/G}B/B$（$B/B=BB$、$G/G=BG$ 的环路空间）；仿射 Hecke 范畴是 $\\DCoh(\\St_G)$。',
     'A §1.4 p 7（定义 1.4.1）', ''),
    ('C10', '仿射 Hecke 范畴', 'affine Hecke category',
     '小而稳定的幺半范畴 $\\H^{\\affine}_G=\\DCoh(\\St_G)$；带单幂零部分时记 $\\H^{\\affine,u}_G$。',
     'A §1.4 p 7、§4.1 p 26', ''),
    ('C11', '交换叠', 'commuting stack',
     '$\\Loc_G(T)\\simeq L^2(BG)\\simeq\\{(g_1,g_2)\\in G\\times G\\mid g_1g_2g_1^{-1}g_2^{-1}=1\\}/G$，二环面上 $G$-局部系统的模叠；带非平凡导出结构，必须当导出叠处理。',
     'A §1.4 p 7（注 1.4.4）', '不写「交换栈」'),
    ('C12', '全局幂零锥', 'global nilpotent cone',
     '$\\N\\subset T^{*-1}_{\\Loc_G(T)}$：复合 $T^{*-1}_{\\Loc_G(T)}\\xrightarrow{\\mu}\\gg^*/G\\xrightarrow{\\chi}\\hh^*/W$ 之零点的闭锥形子集；中心/迹的定理以「支撑落在 $\\N$ 中」为条件。',
     'A §1.4 p 8、§4.3–4.4 p 27', ''),
    ('C13', 'Kostant 截面', 'Kostant section',
     '正则幂零轨道的横截片，同时是伴随商 $\\gg\\to\\gg/\\GB$ 的截面：$\\SC\\to\\gg/\\GB$ 是同构（定理 3.2.2）。整系数版为 $\\SC_\\RG\\to\\gg_\\RG/\\GB_\\RG$。',
     'B §3.1 p 35–37、§4.3 p 49；定理 3.2.2 p 37', ''),
    ('C14', '万有中心化子', 'universal centralizer',
     '$\\IB=\\gg\\times_{\\gg\\times\\gg}(\\GB\\times\\gg)$，其纤维是中心化子；限制到正则点得 $\\IB_\\reg$，限制到 $\\SC$ 得 $\\IB_\\SC$（光滑交换）。整系数版 $\\IB^\\RG$。',
     'B §3.3 p 39、§4.4 p 52', ''),
    ('C15', '正则元', 'regular element',
     '$x\\in\\gg$ 正则指 $\\dim\\GB_x=\\rank\\GB$；正则幂零元的轨道在 $\\gg$ 中稠密，这是 $\\gg_\\reg$ 上的群概形能做光滑性分析的原因。',
     'B §2.1 p 32–33', ''),
    ('C16', 'Grothendieck 消解', 'Grothendieck resolution',
     '$\\tg=\\gg\\times_{\\gg/\\GB}\\gg\\to\\gg/\\GB$，在正则点处是 $W$-丛；$\\tg/W\\simeq\\gg/\\GB$。整系数版 $\\tg_\\RG$。',
     'B §1 p 30、§3.5 p 44、§4.5 p 53', ''),
    ('C17', 'very good 素数', 'very good prime',
     '对 $\\GB$ very good 的素数 $\\ell$：$\\ell$ 是 good 的，且 $X_*(\\TB)/\\ZM\\check\\Phi$ 无 $\\ell$-挠；本文「整系数」取 $\\RG=\\ZM$ 反演所有非 very good 素数。',
     'B §2.2 p 33、§4.1 p 48、§5.5 p 61', ''),
    ('C18', '整系数环 $\\RG$', 'integral coefficients $\\RG$',
     '$\\RG=\\ZM[1/\\ell:\\ell\\text{ 非 very good}]$；几何点指特征在 $\\RG$ 中可逆的代数闭域 $\\FM$。',
     'B §4.1 p 48、§1.5 p 31', ''),
    ('C19', 'parity 层', 'parity sheaves',
     'Juteau–Mautner–Williamson 的 parity 复形：$\\Parity_{\\GDO}(\\Gr,\\FM)$ 为加性范畴，其有界链复形记 $\\Dmix:=\\Kb\\Parity$（「mixed modular」导出范畴）。',
     'B §5.1 p 55、§5.5 p 61', ''),
    ('C20', 'mixed modular 导出 Satake 等价', 'mixed modular derived Satake equivalence',
     '幺半三角等价 $\\Phi:\\Dmix_{\\GDO}(\\Gr,\\FM)\\simto\\Db\\Coh^{\\GB\\times\\Gm}(\\gg)$，把 parity 且 perverse 的对象送到 $\\Satake(\\FC)\\otimes\\OC_\\gg$（定理 5.5.1）。',
     'B §5.5 p 61（定理 5.5.1）、§5.6 p 61–66', 'modular = 模（正特征），非「模形式」'),
]

PROPS = [
    ('P01', '定理（中心）',
     '对 $X\\to Y$，卷积范畴的中心 $\\Center(\\DCoh(X\\times_YX))\\simeq\\DCoh_{\\proper/Y}(LY)$；拟凝聚版 $\\Center(\\QC(X\\times_YX))\\simeq\\QC(LY)$。',
     'A 定理 3.4.x p 24；拟凝聚版 §3.2 p 18', '已译（a06/a07）'),
    ('P02', '定理（迹）',
     '$\\Tr(\\DCoh(X\\times_YX))\\simeq\\DCoh_{\\Lambda_{X/Y}}(LY)$，且与 $H^1$（即 $S^1$-旋转）相容。',
     'A 定理 1.2.11 p 3；正文 §3.3 p 19', '已译（a06）'),
    ('P03', '定理（下降）',
     '增广单纯图若面映射光滑、Beck–Chevalley 方块严格笛卡儿、$f^!$ 保守，则 $\\QC_{\\Lambda_{-1}}(X_{-1})\\simeq\\Tot\\{\\QC_{\\Lambda_\\bullet}(X_\\bullet),f^!_\\bullet\\}$；紧生成时凝聚版成立（两推论）。',
     'A 定理 1.3.3 p 5、§2.4 p 17', '已译（a05）'),
    ('P04', '定理（仿射 Hecke 范畴的中心）',
     '$\\Center(\\H^{\\affine,u}_G)$ 等同于交换叠 $\\Loc_G(T)^u$ 上带指定支撑条件的凝聚层，与 $G\\times\\GG_m$-等变版本同时成立。',
     'A §1.5 p 8–9、§4.3 p 27', '已译（a02/a08）'),
    ('P05', '定理（仿射 Hecke 范畴的迹）',
     '存在典范的 $S^1$-等变同构 $\\Tr(\\DCoh(B/B\\times_{G/G}B/B))\\simeq\\DCoh_\\N(\\Loc_G(T))$。',
     'A §4.4 p 27', '已译（a09）'),
    ('P06', '定理（Kostant 定理）',
     '若 (C1)(C2) 成立，则 $\\SC\\to\\Upsilon/\\UB\\to\\gg/\\GB$ 都是同构——$\\SC$ 既是正则幂零轨道的横截片，又是伴随商的整体截面。',
     'B 定理 3.2.2 p 37', '已译（b03）'),
    ('P07', '推论（$\\IB_\\reg$ 光滑）',
     '若 (C3) 成立，则群概形 $\\IB_\\reg$ 在 $\\gg_\\reg$ 上光滑。',
     'B 推论 3.3.x p 39–40', '已译（b04）'),
    ('P08', '定理（Lie 代数的余切丛描述）',
     '若 (C4) 成立，则存在交换 Lie 代数的典范同构 $\\JM\\cong\\TM^*(\\tg/W)$、$\\IM_\\reg\\cong\\gg_\\reg\\times_{\\tg/W}\\TM^*(\\tg/W)$、$\\IM_\\SC\\cong\\TM^*(\\SC)$。',
     'B 定理 3.4.x p 42–43', '已译（b04）'),
    ('P09', '定理（整系数 Kostant 定理）',
     '$\\SC_\\RG\\to\\Upsilon_\\RG/\\UB_\\RG\\to\\gg_\\RG/\\GB_\\RG$ 都是 $\\RG$-概形的同构。',
     'B 定理 4.3.x p 49–51', '已译（b06）'),
    ('P10', '命题（整系数 $\\IB_\\SC^\\RG$ 光滑交换）',
     '$\\IB_\\SC^\\RG$ 在 $\\SC_\\RG$ 上光滑，且交换。',
     'B 命题 4.4.x p 52', '已译（b07）'),
    ('P11', '定理（整系数 Lie 代数的余切丛描述）',
     '存在交换 Lie 代数的典范同构 $\\IM_\\SC^\\RG\\simto\\TM^*(\\SC_\\RG)\\simeq\\TM^*(\\tg_\\RG/W)$。',
     'B 定理 4.5.x p 53', '已译（b07）'),
    ('P12', '定理（mixed modular 导出 Satake 等价）',
     '若 $\\GD$ 拟单单连通、$\\ell$ 对 $\\GD$ very good，则存在幺半三角等价 $\\Phi:\\Dmix_{\\GDO}(\\Gr,\\FM)\\simto\\Db\\Coh^{\\GB\\times\\Gm}(\\gg)$，满足 $\\Phi\\circ\\langle1\\rangle\\cong\\langle1\\rangle[1]\\circ\\Phi$ 且 $\\Phi(\\FC)\\cong\\Satake(\\FC)\\otimes\\OC_\\gg$。',
     'B 定理 5.5.1 p 61；证明 §5.6 p 61–66', '已译（b08/b09）'),
]


def w(path, rows, header):
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(header) + '\n')
        for r in rows:
            f.write('\t'.join(r) + '\n')


def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    w(os.path.join(OUT, '01-概念.tsv'), CONCEPTS,
      ['id', '术语', '英文', '定义', '原文位置', '备注'])
    w(os.path.join(OUT, '02-命题.tsv'), PROPS,
      ['id', '类型', '陈述', '原文位置', '状态/备注'])
    print('01-概念 %d 条，02-命题 %d 条' % (len(CONCEPTS), len(PROPS)))


if __name__ == '__main__':
    main()
