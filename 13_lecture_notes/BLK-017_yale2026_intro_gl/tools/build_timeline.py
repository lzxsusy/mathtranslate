"""Build source/timeline.jsonl from raw block times and the thematic map.

Times are genuine video positions (seconds from the start of BV1CpQPByE9d p=2,
cid 37394317621). Intervals are contiguous for retrieval; gaps between ASR
utterances belong to the theme of the utterance that follows/precedes them.
"""
import json
import os
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import paths

# (first block id, kind, Chinese title, Chinese gist)
THEMES = [
 ('b001','intro','开场与课程设定：曲线、约化群与三种层论',
  '讲者说明六讲将概览近五年进展；随后固定光滑射影曲线 X/K、分裂连通的约化群 G 及其 Langlands 对偶 G∨、特征零系数域 E，并列出 de Rham（D-模）、Betti（弱可构造层）、étale（Q̄_ℓ 层）三种层论设定。'),
 ('b014','lecture','研究对象速览：Bun_G、Hecke 对称与三类对象',
  '构造 X 上 G-丛的模叠 Bun_G，研究其上的层；强调它带有 Hecke 对称性，范畴内有 Whittaker 型、Eisenstein 型与只属于 de Rham 世界的 Kac–Moody 局部化对象，几何 Langlands 要理解这些对象之间及其与 Hecke 对称的关系。'),
 ('b020','lecture','Langlands 哲学的动机与几何化的角色',
  '从自守形式与整体域 Galois 群到 G∨ 的表示之对应讲起，指出 Galois 群种类、对应含义、Arthur 重数公式等难点；几何化后，Bun_G 上的层类比非分歧自守函数，对偶侧由合适的基本群扮演 Galois 群的角色。'),
 ('b029','lecture','de Rham 版本：Arinkin–Gaitsgory 修正与 LocSys_{G∨,dR}',
  '最经典的 de Rham 几何 Langlands：D-mod(Bun_G) 等价于 LocSys_{G∨,dR} 上带幂零奇异支撑的归纳凝聚层。局部系统模叠为带联络的 G∨-丛，拟紧且避开 Harder–Narasimhan 分层中无联络的坏层；存在到拟凝聚侧的商函子，反映 Arthur 重数公式式修正。'),
 ('b037','lecture','Betti 版本：特征叠、导出结构与镜像对称图景',
  'Ben-Zvi–Nadler 的 Betti 几何 Langlands 把谱侧取为特征叠（并需在 X=P¹ 时谨慎处理导出结构与 π₂），几何侧取 Bun_G 上奇异支撑落入整体幂零锥的弱可构造层；允许无限秩、非完整等病态对象，并可用两四维理论的镜像对称作直观。'),
 ('b055','lecture','问答与过渡：GL_N 联络判据、较小范畴与商函子',
  '回答 GL_N 丛何时有平坦联络：约化到 Levi 后，约化丛的度数在 π₁(Levi) 中给出的类应为挠类（张量 Q 后为零）；随后出现一段听写破碎的插话，讲者重申三个例子都带有到拟凝聚层、离等价不远的商函子，并转向小对象版本。'),
 ('b060','lecture','étale 版本（AGK-RRV）：小对象、lisse 层与限制模空间',
  '讲者与合作者的 étale 几何 Langlands 取 holonomic/可构造小对象；弱可构造允许无限维纤维（如群代数），可构造只允许有限维纤维。定义限制模空间 LocSys_H^{restr} 为从 Rep(H) 到 lisse 层张量 A-模的右 t-正合对称幺半函子空间，其分支由半单局部系统共轭类标记；猜想 Shv_Nilp(Bun_G) ≃ IndCoh_Nilp(LocSys_{G∨}^{restr})。'),
 ('b084','lecture','三种设定的对象比较：正则奇异、形式分支与扩张方向',
  'étale 小对象是最常规的层（D-模下皆正则奇异），代价是谱侧模空间更病态；对 GL_N 分支由曲面群射有限完备化的半单化表示模共轭标记，分支内形式方向来自扩张 Ext¹ 及相应 H¹。每个分支是形式概形模 H；étale 世界没有真正的模空间，分支应看作形式完备化。'),
 ('b096','lecture','代数补课：Ind(Coh A)、Perf(A)、A-Mod 与 t-结构',
  '为解释 IndCoh_Nilp，讲者回顾：Ind 完备化把小区范展开为大范畴；对 Noetherian 环 A，Mod_A=Ind(Coh A)，而 D(A)=Ind(Perf A)。Perf A⊂Coh A⊂A-Mod；Serre 判据说 Perf A 包含到 Coh A 是等价当且仅当 A 正则（Spec A 光滑）。IndCoh 严格大于 A-Mod，差别只在无界导出范畴；商函子 c 有全忠实左伴随、唯一 t-结构且在 D⁺ 上等价。'),
 ('b114','lecture','谱 Eisenstein 级数与 IndCoh_Nilp 的生成描述',
  '对 G∨ 的抛物子群 P∨（Levi 商 M∨）画 LocSys_{P∨}→LocSys_{G∨}、LocSys_{M∨} 的图；定义谱 Eisenstein 级数函子 F↦p_*q^*F。由所有 Levi 上完美复形经抛物诱导所得对象生成 Coh_Nilp(LocSys_{G∨})；其 Ind 完备化 IndCoh_Nilp 中的对象具有幂零奇异支撑，可由 Arinkin–Gaitsgory 的长文查证，不能误以为得到全部凝聚层。'),
 ('b130','lecture','现状与未知：三种设定的已知范围、Hecke 特征层存在性',
  'de Rham、Betti 版本均已证；étale 版本特征零时近乎已知、特征 p 时只对限制 locus 的部分分支已知，GL_N 等情形可行。关键未知是：任给不可约 G∨-局部系统，一般不知 Hecke 特征层是否存在；显式构造众多但难证非零。讲者还指出特征 p 下加入 Frobenius 才能联系真正自守形式，涉及去范畴化。'),
 ('b142','lecture','Hecke 对称入门：GL_N 标准表示的 Hecke 对应与函子',
  '固定曲线上的点 x（数论中素数的类比）及 G∨ 的表示即得 Bun_G 上的 Hecke 自函子，思想源头是线丛写作 O(D) 的逐点简单修改。GL_N 标准表示对应点 x 处的 Hecke 修改空间：丛对 E⊂E′ 使 E′/E 为支撑 x 的长度 1 挠层，即 E′⊂E(x) 且 E′/E 是 E(x)/E 中的一条直线，纤维为 P^{n−1}；函子为拉回推前，把自守函数的求和替换为上同调。'),
 ('b157','lecture','整体与局部 Hecke 叠、几何 Satake 与 IC 层',
  '用两个 G-丛及在去掉 x 后的同构定义整体 Hecke 叠，它是 Ind-代数叠，可映到只记录修改类型的局部 Hecke 叠（形式圆盘上的 G-丛加穿孔圆盘同构）。几何 Satake 把 Rep(G∨) 的不可约对象 V_{λ∨} 送到局部 Hecke 叠上对应支配余权闭包的 IC 层；GL_N 标准表示为 minuscule，故点已闭，困难在边界分层。相应 Hecke 函子 T_{V,x} 由拉回、张量 Satake 层并推前给出。'),
 ('b170','lecture','问答：IC 层用哪种层论？导出 Satake 与非导出 Satake',
  '听众追问 IC 层所需的层论、导出 Satake 是否对所有层成立以及可因子化 Satake；讲者答：这个空间在各种层论下答案相同；当前只用非导出 Satake，在阿贝尔范畴层面是等价而导出范畴层面不是，导出 Satake 正是通过精细化来修补它；因子化 Satake 的讨论稍后。'),
 ('b175','lecture','移动的点与相容性：T_V^X、交换约束、n 元组',
  '几何 Satake 给出 Rep(G∨) 在固定点 x 的 Hecke 作用；令点移动得函子 T_V^X: Bun_G→Bun_G×X，沿恒等×嵌入拉回恢复 T_{V,x}。T_{V,x}∘T_{W,x}≅T_{V⊗W,x}；在不同点复合得 Bun_G×X² 上的函子，相差 X² 交换因子同构而可交换，限制到对角给出张量交换约束，离开对角则是显然同构；n 元组需相容性，最终用 Rep(G∨)^{Ran} 统一编码。'),
 ('b187','summary','终极对象 Rep(G∨)^{Ran}：扭曲箭头范畴上的余极限与真正的 Hecke 作用',
  '给定有限集 I、表示 I-元组 V 与 X^I 上的层 g，以通用 T_V 与拉回 g 张量再积分，得自函子 T_{V,g}；点状摩天层恢复有限点 Hecke 复合。有限集映射给出对角推前与表示张量两类相容关系。Rep(G∨)^{Ran} 定义为这些数据在有限集扭曲箭头范畴上的余极限，对 X^I 的指标协变、对映射指标反变；它对称幺半且在 Bun_G 层上真正作用，编码所有 Hecke 对称，并包含不来自有限 I 的对象如 Beilinson 谱投影算子。'),
]

def hms(t):
    t = int(round(t)); h,r = divmod(t,3600); m,s = divmod(r,60)
    return '%02d:%02d:%02d' % (h,m,s)

def main():
    blocks = json.load(open(os.path.join(paths.WORK,'work','blocks_raw.json'),encoding='utf-8'))
    starts = {b['id']:b['t_start'] for b in blocks}
    assert [starts[x[0]] for x in THEMES] == sorted(starts[x[0]] for x in THEMES)
    rows = []
    for i,(bid,kind,title,gist) in enumerate(THEMES):
        t0 = 0.0 if i == 0 else starts[bid]
        t1 = float(paths.SECONDS) if i == len(THEMES)-1 else starts[THEMES[i+1][0]]
        rows.append({'seq':i+1,'t0':round(t0,2),'t1':round(t1,2),'t0_str':hms(t0),'t1_str':hms(t1),
                     'kind':kind,'title':title,'gist':gist,'cite':'t='+hms(t0)})
    os.makedirs(paths.SOURCE, exist_ok=True)
    out = os.path.join(paths.SOURCE,'timeline.jsonl')
    with open(out,'w',encoding='utf-8',newline='\n') as f:
        for r in rows:
            f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print('wrote %d timeline themes -> %s' % (len(rows), out))
    for r in rows:
        print('  %02d %s--%s %s' % (r['seq'],r['t0_str'],r['t1_str'],r['title']))

if __name__ == '__main__':
    main()
