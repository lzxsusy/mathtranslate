"""Build source/timeline.jsonl from raw block times and the thematic map.

Times are genuine video positions (seconds from the start of BV1CpQPByE9d p=1).
Intervals are contiguous for retrieval; gaps between ASR utterances belong to
the theme of the utterance that follows/precedes them.
"""
import json
import os
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import paths

# (first block id, kind, Chinese title, Chinese gist)
THEMES = [
 ('b001','intro','回顾：三种世界与 Hecke 对称',
  '复述 de Rham、Betti、étale 三种实现；在每个点贴一个表示得到 Hecke 函子，互异点的算子可交换，重合时表示张量积；还可用 X^n 上的可构造层加权并积分，得到 Rep(G^∨)^{Ran} 的作用。'),
 ('b008','lecture','谱作用的局部—整体图像与 LocSpec',
  '引入对称幺半函子 LocSpec（记为 ASR 音形，记号待核）到 LocSys_{G^∨} 上的拟凝聚层；点 x 给出取值映射 LocSys(X)→LocSys(x)≅BG^∨，对表示 V 得到评估向量丛 EV,x。'),
 ('b019','lecture','谱作用的构造：评估丛、权重层与张量积分',
  'de Rham 用 X_dR→BG^∨ 的拉回；Betti/étale 用 Tannakian 对称幺半函子。取表示组 V 与 X^I 上的层，把评估丛张量、与权重层配对并沿 X^I 取上同调，得到 QCoh(LocSys) 的作用。'),
 ('b033','lecture','谱问题：Hecke 作用是否经 QCoh(LocSys) 分解？',
  '问 Rep(G^∨)^{Ran} 在 Bun_G 层上的作用是否穿过 QCoh(LocSys_{G^∨})；直觉是把 Hecke 算子同时对角化，本征值应由局部系统给出。LocSpec 是商函子且在 de Rham/Betti 有全忠实伴随；de Rham 的 Drinfeld–Gaitsgory 定理给肯定答案。'),
 ('b047','lecture','Betti/étale：幂零奇异支撑的最大子范畴与小特征边界',
  'Shv_Nilp(Bun_G) 在 Rep(G^∨)^{Ran} 下稳定，是谱作用分解成立的最大子范畴，也可用 LocSpec 核的零化子来定义；Nadler–Yun 证明一方向，讲者说明另一方向。随后回答小特征下幂零锥是否为 Lagrangian 的提问，提到 Faltings 的小素数讨论。'),
 ('b058','lecture','de Rham：D-mod_Nilp、基域扩张与遗忘',
  'de Rham 的最大子范畴由幂零奇异支撑的 D-模给出，并受限于带幂零奇异支撑的局部系统；讲者讨论把基域 k 张量扩张到更大的 k′（甚至超越扩张），将 D-模视为 k′-向量空间上的对象；遗忘函子不保持 holonomic，和 b-function 的机制有关。'),
 ('b067','lecture','P_σ：由扩域上的局部系统生成 D-mod_Nilp',
  'QCoh(LocSys) 由域值点上的摩天楼层生成。对 σ∈LocSys(k′) 令 P_σ 为该摩天楼层的 Hecke 作用；这些 P_σ 的像生成 D-mod_Nilp，并落入 Hecke eigensheaf。σ 忘到 k 上可能不再 holonomic；这些对象不紧，不能据此得紧生成。'),
 ('b074','lecture','Betti 的幂零支撑与三种猜想的等价原则',
  'Betti 侧允许系数域扩张 E′ 上的局部系统，从而出现弱可构造但未必可构造的层；讲者强调在特征零下 de Rham、Betti 与受限版本三种几何 Langlands 猜想的难度大体相同，可经中间版本互相转换；étale 的受限版本包含在 Betti 版本之内。'),
 ('b087','lecture','Whitaker 系数：从模形式首 Fourier 系数到 Bun_N 上的积分',
  '定义 coef: D-mod(Bun_G)→Vect，类比 f=Σa_n q^n 取首 Fourier 系数 a_1=∫f(τ)e^{-2πiτ}dτ。几何上用 Borel B 的幂幺根基 N、扭 T-丛的 Bun_{N,ω}、ρ^∨ 与 ω 半权扭曲、Dynkin 图各简单根给的 ψ_i 及和 ψ；de Rham 的指数 D-模是 (O_{A^1},d−dt)，Betti/étale 用 G_m 商与 Kirillov 模型。'),
 ('b109','lecture','Whittaker 正规化与 G_m 的 Fourier 对偶玩具例',
  'Whitaker normalization：coef 对应谱侧整体截面，给 Hecke eigensheaf 一个类似 a_1=1 的归一化，消除张量线丛的歧义；论及 Aut(QCoh) 及对偶对的平凡自同构。G_m 情形是范畴化 Fourier 变换：取平凡局部系统处纤维对应谱侧整体截面；再谈 Poincaré/Whittaker sheaf。'),
 ('b123','lecture','Poincaré/Whittaker sheaf、伴随与显式计算之难',
  'de Rham 中用对偶运算与指数 D-模显式定义 Poincaré（Whittaker）sheaf，使它上表示 coef；Betti 把大 Poincaré sheaf 放在 Shv_Nilp 的嵌入里，取左伴随得到对应 O 的对象；étale 则用右伴随。讲者坦言后者的结果即使对 GL_2/SL_2 也难直接计算，是“怎么做”的抱怨而非严格命题。'),
 ('b134','lecture','粗 Langlands 函子 LG_coarse：自对偶与配对',
  '用 QCoh(Y) 自对偶构造函子 LG_coarse: D-mod(Bun_G)→QCoh(LocSys_{G^∨})：内积 (F,G)↦RΓ(Y,F⊗G)，余单位由 Δ_*O_Y 给出（有限集上的点积类比）。等价地给双函子 QCoh(LocSys)⊗D-mod(Bun_G)→Vect；选择先作谱作用、再取第一 Whittaker 系数。'),
 ('b141','lecture','精细提升：LG 到 IndCoh_Nilp 的唯一刻画',
  'LG_coarse 是由谱作用与第一 Whittaker 系数唯一刻画的 QCoh-线性函子。存在唯一提升 LG:D-mod(Bun_G)→IndCoh_Nilp(LocSys)，把紧对象送到有界下方对象；讨论 D^+、紧对象生成、Bun_G 的紧生成性（Drinfeld–Gaitsgory）及“大范畴/小范畴”表述。讲者说存在性仍需对 Whittaker 系数作真正上同调估计。'),
 ('b156','lecture','Whitaker 重建、Kazhdan–Lusztig 类比与 p-adic 视角',
  '由紧生成性，给 LG 等价于给其在紧对象上的限制；存在性还可加强到有界导出范畴。讲者强调从所有 Whittaker 系数可重建整个函子，比经典 Whittaker 模型信息更多，并联系 Kazhdan–Lusztig 对仿射 Hecke 代数的表示与 Bezrukavnikov 的几何化；对 p-adic 群学者点出这个机制的意义。'),
 ('b169','summary','收尾：三种 Langlands 函子猜想为等价',
  '在 étale 与 Betti 设定同样得到 Langlands 函子；几何 Langlands 猜想这些函子（在各自适当范畴间）是等价。讲者提前约十分钟结束，约定下次继续。'),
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
