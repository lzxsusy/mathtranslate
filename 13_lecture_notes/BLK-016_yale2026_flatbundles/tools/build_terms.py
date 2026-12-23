"""Build the p01 glossary and check all reused IDs against TERMS.tsv.

Four true-TAB columns: English term / Chinese rendering / repository term ID or
'本条目新增' / short note. New terms are registered only inside this entry;
the shared normalization table is deliberately not edited by this job.
"""
import csv
import os
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import paths

# (English, Chinese, ID or NEW, note)
T = [
 ('de Rham','de Rham（不译）','本条目新增','三种实现之一；ASR 常误作 Doram/Durham/Dharam'),
 ('Betti','Betti（不译）','本条目新增','拓扑（复解析）局部系统一侧'),
 ('étale','étale（不译）','T2213','有限域上的平展拓扑一侧；ASR etal'),
 ('local system','局部系统','T1180',''),
 ('flat connection','平坦联络','T0684','与局部系统同源；本讲反复用局部系统'),
 ('flat bundle','平坦丛','本条目新增','B 站分 P 题名作“平直丛”；本讲从局部系统出发'),
 ('geometric Langlands','几何 Langlands','T0790',''),
 ('Langlands dual group','Langlands 对偶群','T1107','记号 G^∨'),
 ('reductive group','约化群','T1639',''),
 ('Borel subgroup','Borel 子群','T0189','本讲记 B'),
 ('unipotent radical','幂幺根','T2090','B 的幂幺根基 N'),
 ('maximal torus','极大环面','T1233','T=B/N'),
 ('simple root','单根','T1778',''),
 ('coroot','余根','T0400',''),
 ('cocharacter','余特征','T0303','ρ^∨: G_m→T^∨ 由正余根之和给出'),
 ('Dynkin diagram','Dynkin 图','T2347','ASR Dinkin diagram'),
 ('fundamental group','基本群','T0739',''),
 ('moduli stack','模叠','T1266',''),
 ('classifying stack','分类叠','T0278','ASR “BG check”'),
 ('symmetric monoidal category','对称幺半范畴','T1946','Rep(G^∨)^{Ran} 的结构'),
 ('symmetric monoidal functor','对称幺半函子','T1947','LocSpec 的对称幺半性'),
 ('Tannakian category','Tannakian 范畴','T1987',''),
 ('fiber functor','纤维函子','T0660',''),
 ('adjoint functor','伴随函子','T0054','左/右伴随按原文'),
 ('constructible sheaf','可构造层','T0388',''),
 ('weakly constructible sheaf','弱可构造层','本条目新增','扩域后局部系统忘到原系数域可能出现'),
 ('perverse sheaf','反常层','T1452','Riemann–Hilbert 对应的有限性条件'),
 ('singular support','奇异支撑','T1784',''),
 ('nilpotent singular support','幂零奇异支撑','T1332',''),
 ('nilpotent cone','幂零锥','T1328',''),
 ('Lagrangian','拉格朗日子簇（原文 Lagrangian）','T1098','仓内 T1098 作“Lagrange 的”；本讲指子簇'),
 ('holonomic D-module','完整 D-模','T0950','仓内译名“完整 D-模”；本讲原文 holonomic'),
 ('non-holonomic','非完整','本条目新增','遗忘函子可能把完整对象送到非完整对象'),
 ('D-module','D-模','T0454',''),
 ('Weyl algebra','Weyl 代数','T2171','D-模的代数侧；ASR vial algebra'),
 ('quasi-coherent','拟凝聚','T1563','QCoh'),
 ('quasi-coherent sheaves','拟凝聚层','T1564','QCoh'),
 ('ind-coherent sheaves','归纳凝聚层','T0997','IndCoh'),
 ('coherent sheaf','凝聚层','T0316',''),
 ('compact object','紧对象','T0338',''),
 ('compactly generated','紧生成','T0343',''),
 ('perfect complex','完美复形','T1436',''),
 ('t-structure','t-结构','T1974',''),
 ('eventually coconnective','终将余连通的','本条目新增','D^+ 一侧的口语解释；原文 event. coconnective'),
 ('Fourier transform','Fourier 变换','T0707','G_m 玩具例中是范畴化 Fourier 变换'),
 ('Fourier coefficient','Fourier 系数','本条目新增','模形式首 Fourier 系数 a_1 的几何类比'),
 ('modular form','模形式','T1260',''),
 ('upper half-plane','上半平面','本条目新增','经典模形式取值的复上半平面；几何侧对应 Bun_G'),
 ('Whittaker category','Whittaker 范畴','T2177',''),
 ('Whittaker model','Whittaker 模型','T2179',''),
 ('Whittaker sheaf','Whittaker 层','T2180','Poincaré sheaf 的别名之一'),
 ('Whittaker coefficient','Whittaker 系数','本条目新增','本讲核心函子 coef'),
 ('Whitaker normalization','Whittaker 正规化','本条目新增','原文拼作 Whitaker；即 Whittaker'),
 ('Hecke operator','Hecke 算子','T0903',''),
 ('Hecke functor','Hecke 函子','T0901',''),
 ('Hecke eigensheaf','Hecke 特征层','T0898','ASR Hecke-Agenshie'),
 ('Hecke eigenform','Hecke 本征形式','本条目新增','经典模形式中的归一化 a_1=1'),
 ('Ran space','Ran 空间','本条目新增','上标 Ran；ASR 常作 run'),
 ('evaluation bundle','评估丛','本条目新增','V 在 x 处取值给出的向量丛 EV,x'),
 ('spectral action','谱作用','本条目新增','QCoh(LocSys)（或 Rep^{Ran}）在 Bun_G 层上的作用'),
 ('Poincaré sheaf','Poincaré 层','本条目新增','de Rham 中可由对偶运算与指数 D-模显式给出'),
 ('Kirillov model','Kirillov 模型','本条目新增','Whitaker 系数的 Betti/étale 描述'),
 ('exponential D-module','指数 D-模','本条目新增','(O_{A^1}, d−dt)，方程为 f′=f'),
 ('affine line','仿射直线','本条目新增','A^1=G_a'),
 ('skyscraper sheaf','摩天层','T1792',''),
 ('skyscraper at a field-valued point','域值点处的摩天层','本条目新增','以 k′ 点支撑的层；ASR skyscraper sheave'),
 ('Serre duality','Serre 对偶','T1759',''),
 ('global sections','整体截面','T0827',''),
 ('line bundle','线丛','T1145',''),
 ('vector bundle','向量丛','T2131',''),
 ('cohomology','上同调','T0327',''),
 ('tensor product','张量积','T2002',''),
]

def main():
    rows = list(csv.DictReader(open(paths.GLOSSARY,encoding='utf-8'),delimiter='\t'))
    existing = {r['术语ID']:r for r in rows}
    for en,zh,tid,note in T:
        if tid != '本条目新增':
            if tid not in existing:
                raise SystemExit('unknown term ID %s (%s)' % (tid,en))
            src = existing[tid]['外文']
            if src.strip().lower() != en.strip().lower() and en not in ('Lagrangian','holonomic D-module','quasi-coherent','whitaker normalization'):
                # three historical aliases above are explicitly flagged in the note
                print('WARN spelling differs: %s -> %s %s' % (en,tid,src))
        elif tid == '本条目新增':
            pass
    os.makedirs(paths.SOURCE,exist_ok=True)
    out=os.path.join(paths.SOURCE,'terms.tsv')
    with open(out,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['英文术语','中文','仓内术语号/本条目新增','短注'])
        for en,zh,tid,note in T:
            w.writerow([en,zh,tid,note or '仓内现行译名；本讲沿用'])
    print('wrote %d terms (%d reused IDs, %d new entry-local)' % (len(T),sum(r[2]!='本条目新增' for r in T),sum(r[2]=='本条目新增' for r in T)))

if __name__=='__main__':
    main()
