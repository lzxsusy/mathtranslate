"""Build the p02 (BLK-017) glossary and check reused IDs against TERMS.tsv.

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
 ('de Rham','de Rham（不译）','本条目新增','三种层论设定之一；ASR 常作 Derham/Durham/Dharam'),
 ('Betti','Betti（不译）','本条目新增','复解析拓扑一侧；ASR Betty'),
 ('étale','étale（不译）','T2213','三种设定之一；ASR etal/atoll'),
 ('local system','局部系统','T1180',''),
 ('flat connection','平坦联络','T0684',''),
 ('geometric Langlands','几何 Langlands','T0790',''),
 ('Langlands dual group','Langlands 对偶群','T1107','记号 G∨；对偶记号 ASR 常丢失'),
 ('reductive group','约化群','T1639','本讲约定分裂且连通'),
 ('Borel subgroup','Borel 子群','T0189',''),
 ('fundamental group','基本群','T0739',''),
 ('moduli stack','模叠','T1266',''),
 ('classifying stack','分类叠','T0278','记 BG∨'),
 ('symmetric monoidal category','对称幺半范畴','T1946',''),
 ('symmetric monoidal functor','对称幺半函子','T1947',''),
 ('adjoint functor','伴随函子','T0054','左/右伴随按原文'),
 ('constructible sheaf','可构造层','T0388',''),
 ('weakly constructible sheaf','弱可构造层','本条目新增','允许余极限与无限秩局部系统'),
 ('perverse sheaf','反常层','T1452',''),
 ('singular support','奇异支撑','T1784',''),
 ('nilpotent singular support','幂零奇异支撑','T1332',''),
 ('nilpotent cone','幂零锥','T1328',''),
 ('global nilpotent cone','整体幂零锥','T0825','Bun_G 余切空间内的整体幂零锥'),
 ('holonomic D-module','完整 D-模','T0950','仓内现行译名“完整 D-模”；本讲原文 holonomic'),
 ('non-holonomic','非完整','本条目新增',''),
 ('D-module','D-模','T0454',''),
 ('quasi-coherent sheaves','拟凝聚层','T1564','QCoh'),
 ('ind-coherent sheaves','归纳凝聚层','T0997','IndCoh'),
 ('coherent sheaf','凝聚层','T0316',''),
 ('perfect complex','完美复形','T1436',''),
 ('t-structure','t-结构','T1974',''),
 ('Hecke functor','Hecke 函子','T0901',''),
 ('Hecke eigensheaf','Hecke 特征层','T0898',''),
 ('Ran space','Ran 空间','本条目新增','上标 Ran；本讲写作 Rep(G∨)^{Ran}'),
 ('skyscraper sheaf','摩天层','T1792',''),
 ('line bundle','线丛','T1145',''),
 ('vector bundle','向量丛','T2131',''),
 ('cohomology','上同调','T0327',''),
 ('tensor product','张量积','T2002',''),
 ('parabolic subgroup','抛物子群','T1414',''),
 ('Levi subgroup','Levi 子群','T1139','ASR levy/Levi'),
 ('parabolic induction','抛物诱导','T1411',''),
 ('flag variety','旗簇','T0679',''),
 ('Harder–Narasimhan stratification','Harder–Narasimhan 分层','T0874','ASR Harden-Harshman 等'),
 ('projective space','射影空间','T1523',''),
 ('divisor','除子','T0538','线丛写作 O(D)'),
 ('Hecke stack','Hecke 叠','T0907',''),
 ('local Hecke stack','局部 Hecke 叠','T1169',''),
 ('geometric Satake','几何 Satake','T0804',''),
 ('geometric Satake equivalence','几何 Satake 等价','T0805',''),
 ('derived Satake','导出 Satake','T0488',''),
 ('minuscule','极小','T1247','minuscule coweight 译极小余权'),
 ('coweight','余权','T0417',''),
 ('dominant coweight','支配余权','T0545',''),
 ('intersection cohomology','相交上同调','T1029',''),
 ('IC sheaf','IC 层','本条目新增','交叉上同调层；讲者口述 IC sheaf'),
 ('profinite completion','射有限完备化','T1516',''),
 ('unramified','非分歧','T2112',''),
 ('automorphic form','自守形式','T0143',''),
 ('Galois representation','Galois 表示','T0753',''),
 ('Galois group','Galois 群','T0752',''),
 ('global field','整体域','T0821',''),
 ('genus','亏格','T0779',''),
 ('Frobenius','Frobenius','T0718','特征 p 下谱侧加入 Frobenius'),
 ('formal scheme','形式概形','T0705',''),
 ('deformation theory','形变理论','T0472',''),
 ('lisse sheaf','lisse 层','T1159','仓内旧译“光滑层”；本讲取局部常值层义，与 local system 混用'),
 ('constant sheaf','常值层','T0385',''),
 ('highest weight','最高权','T0922',''),
 ('standard representation','标准表示','T1886','GL_N 的标准表示'),
 ('Noetherian','Noether 的','T1335','仓内译名；本讲指 Noether 环'),
 ('derived category','导出范畴','T0482',''),
 ('abelian category','Abel 范畴','T0026','仓内译名 Abel 范畴；本讲口述 abelian category'),
 ('left adjoint','左伴随','T1124',''),
 ('fully faithful functor','充满忠实函子','T0730','仓内译名；本讲语义即全忠实函子'),
 ('cokernel','余核','T0330',''),
 ('torsor','torsor','T2029',''),
 ('connection','联络','T0379',''),
 ('proper','紧合','T1527','仓内译名；即 proper'),
 ('perfect module','完美模','T1440',''),
 ('smooth','光滑','T1798','Serre 判据：A 正则 ⇔ Spec A 光滑'),
 ('Ind-completion','Ind 完备化','本条目新增','把小区范展开为大范畴；讲者口述 Ind'),
 ('IndCoh','IndCoh','本条目新增','Ind(Coh A) 的缩记；叠/受限情形另记上标 Nilp'),
 ('IndCoh_Nilp','IndCoh_Nilp','本条目新增','带幂零奇异支撑的归纳凝聚层范畴'),
 ('Coh_Nilp','Coh_Nilp','本条目新增','由谱 Eisenstein 级数生成的凝聚子范畴'),
 ('spectral Eisenstein series','谱 Eisenstein 级数','本条目新增','函子 F↦p_*q^*F 的像；Eisenstein 型对象谱侧对应'),
 ('Ind-affine','Ind-仿射','本条目新增','ASR end affine；讲者口述待回听'),
 ('formal moduli problem','形式模空间问题','本条目新增','限制 locus 连通分支本质上是形式模空间问题'),
 ('character stack','特征叠','本条目新增','Betti 谱侧的 LocSys_{G∨,Betti}'),
 ('derived algebraic geometry','导出代数几何','本条目新增','讲者提醒不能天真套用'),
 ('fundamental groupoid','基本群胚','本条目新增','X=P¹ 时替代基本群'),
 ('semisimplification','半单化','本条目新增','分支按半单局部系统的共轭类标记'),
 ('surface group','曲面群','本条目新增','代数闭域上曲线的 étale 基本群来自曲面群'),
 ('quasi-compact','拟紧','本条目新增','LocSys_{G∨,dR} 拟紧；Bun_G 不是'),
 ('regular ring','正则环','本条目新增','Serre 判据：A 正则 ⇔ Perf(A)→Coh(A) 等价'),
 ('finite Tor amplitude','有限 Tor 振幅','本条目新增','保证 p_*q^* 落在有界相干一侧'),
 ('twisted arrow category','扭曲箭头范畴','本条目新增','有限集的 twisted arrow category；指标范畴'),
 ('co-limit','余极限','本条目新增','ASR co-limit；即 colimit'),
 ('factorizable Satake','可因子化 Satake','本条目新增','问答中提及，本讲未展开'),
 ('integral','积分','本条目新增','讲者对加权算子的口语称谓，非测度论积分'),
 ('group algebra','群代数','本条目新增','弱可构造允许群代数作为无限秩局部系统'),
 ('minuscule coweight','极小余权','本条目新增','minuscule 仓内 T1247 作“极小”'),
 ('right t-exact','右 t-正合','本条目新增','右 t-正合对称幺半函子'),
 ('Kac–Moody localization','Kac–Moody 局部化','本条目新增','ASR Katz-Moody；de Rham 设定特有'),
 ('Whittaker objects','Whittaker 型对象','本条目新增','三类对象之一；ASR Whitaker'),
 ('Eisenstein series','Eisenstein 级数','本条目新增','Eisenstein 型对象；与谱 Eisenstein 级数函子相区分'),
]

def main():
    rows = list(csv.DictReader(open(paths.GLOSSARY,encoding='utf-8'),delimiter='\t'))
    existing = {r['术语ID']:r for r in rows}
    missing = [tid for en,zh,tid,note in T if tid != '本条目新增' and tid not in existing]
    if missing:
        raise SystemExit('unknown term IDs: %s' % missing)
    for en,zh,tid,note in T:
        if tid != '本条目新增':
            src = existing[tid]['外文']
            if src.strip().lower() != en.strip().lower():
                print('info: spelling differs %s -> %s %s' % (en,tid,src))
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
