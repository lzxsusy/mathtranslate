# -*- coding: utf-8 -*-
import re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
terms=[
("Langlands program","Langlands 纲领"),
("local Langlands correspondence","局部 Langlands 对应"),
("reciprocity","互反"),
("automorphic side","自守侧"),
("spectral side","谱侧"),
("p-adic field","$p$ 进域"),
("function field","函数域"),
("perfectoid space","完美胚空间"),
("diamond","diamond（不译）"),
("small v-stack","小 $v$-叠"),
("Bun_G","$\\Bun_G$（$G$-丛模叠）"),
("Fargues–Fontaine curve","Fargues–Fontaine 曲线"),
("smooth representation","光滑表示"),
("admissible","容许"),
("supercuspidal representation","超尖表示"),
("compact open subgroup","紧开子群"),
("parabolic induction","抛物诱导"),
("Levi subgroup","Levi 子群"),
("Frobenius reciprocity","Frobenius 互反律"),
("derived category","导出范畴"),
("compactly generated","紧生成的"),
("Langlands parameter","Langlands 参数（$L$-参数）"),
("L-group","$L$-群"),
("Langlands dual group","Langlands 对偶群"),
("root datum","根数据"),
("cocharacter","余特征"),
("Weil group","Weil 群"),
("Weil–Deligne group","Weil–Deligne 群"),
("monodromy operator","单值化算子"),
("semi-simple","半单"),
("generic","一般的（generic）"),
("Whittaker datum","Whittaker 数据"),
("L-packet","$L$-包"),
("tempered","缓增的"),
("inner form","内形式"),
("quasi-split","拟分裂"),
("extended pure inner form","扩张纯内形式"),
("extended pure inner twist","扩张纯内扭转"),
("pure inner form","纯内形式"),
("Kottwitz set","Kottwitz 集"),
("basic element","基本元素"),
("isocrystal with G-structure","带 $G$-结构的等结晶"),
("Newton map","Newton 映射"),
("Kottwitz map","Kottwitz 映射"),
("Newton stratum","Newton 层"),
("Harder–Narasimhan filtration","Harder–Narasimhan 滤过"),
("semi-stable","半稳定"),
("adic space","adic 空间"),
("sous-perfectoid","亚完美胚"),
("Witt vectors","Witt 向量"),
("untilting","untilt"),
("Cartier divisor","Cartier 除子"),
("mirror curve","镜像曲线"),
("Hecke stack","Hecke 叠"),
("local Hecke stack","局部 Hecke 叠"),
("geometric Satake equivalence","几何 Satake 等价"),
("Satake sheaf","Satake 层"),
("Hecke operator","Hecke 算子"),
("excursion operator","漫游算子"),
("excursion datum","漫游数据"),
("spectral action","谱作用"),
("categorical local Langlands conjecture","范畴局部 Langlands 猜想"),
("spectral Bernstein center","谱 Bernstein 中心"),
("geometric Bernstein center","几何 Bernstein 中心"),
("condensed mathematics","凝聚数学"),
("solid modules","固模"),
("Banach–Colmez space","Banach–Colmez 空间"),
("Igusa stack","Igusa 叠"),
("Shimura variety","Shimura 簇"),
("torsion vanishing","挠消没"),
("Eichler–Shimura relations","Eichler–Shimura 关系"),
("compact induction","紧诱导"),
("tame inertia","驯惯性"),
("wild inertia","野惯性"),
("rigid inner twist","刚性内扭转"),
("slope","斜率"),
("Dieudonné–Manin classification","Dieudonné–Manin 分类"),
("flag variety","旗簇"),
("Hecke algebra","Hecke 代数"),
("second adjointness","第二伴随性"),
("Hodge type","Hodge 型"),
("PEL type","PEL 型"),
("Deligne–Lusztig theory","Deligne–Lusztig 理论"),
]
pages=[]
for p in range(1,54):
    pages.append(open('工程文件/pages/p%02d.txt'%p,encoding='utf-8',errors='replace').read())
def norm(s): return re.sub(r'\s+',' ',s)
pn=[norm(x) for x in pages]
rows=[]
for en,zh in terms:
    key=en.replace("–","–")
    found=None
    for i,t in enumerate(pn):
        if key.lower() in t.lower():
            found=i+1; break
    rows.append((en,zh,found))
with open('工程文件/glossary.tsv','w',encoding='utf-8',newline='\n') as f:
    f.write('英文\t中文\t首见底本页\n')
    for en,zh,pg in rows:
        f.write('%s\t%s\t%s\n'%(en,zh, ('1239–%02d'%pg) if pg else '—'))
print('terms',len(rows))
for r in rows:
    if r[2] is None: print('NOT FOUND',r[0])
