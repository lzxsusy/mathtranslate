#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 pchar 卡集的样板卡（附录 C 主定理）。"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
REPO = os.path.dirname(os.path.dirname(ROOT))
OUT = os.path.join(REPO, 'datasets', 'pchar', 'cards', 'concepts')

card = {
    "id": "pchar/concept/abelian-duality-dmod-qcoh",
    "type": "concept",
    "track": "I",
    "title": "阿贝尔对偶：D-模与拟凝聚层的等价",
    "aliases": ["Abelian duality", "阿贝尔对偶定理"],
    "summary": "设 $\\sA$ 是特征 $p$ 的概形 $S$ 上「好的」Beilinson 1-动机，则其上的 D-模有界导出范畴与其自然 Picard 叠 $\\sA^{\\natural}$ 上的拟凝聚层有界导出范畴典范等价：$D^b(\\mD\\text{-mod}(\\sA))\\simeq D^b(\\on{QCoh}(\\sA^\\natural))$。这一等价是 $p$-曲率同一性在叠层面的落地：带联络的乘性线丛由 $p$-曲率分层，$\\sA^\\natural$ 记录的就是这些层的模空间。",
    "question": "在正特征下，为什么 $\\sA$ 上的 D-模可以「变身」成另一个叠上的拟凝聚层？这个另一个叠具体是什么，等价由什么数据给出？",
    "definition": {
        "text": "设 $S$ 是特征 $p$ 的概形（$p\\mO_S=0$），$\\sA\\to S$ 是作为代数叠「好的」Beilinson 1-动机。令 $\\sA^\\natural:=\\sP ic^\\natural(\\sA)$ 为 $\\sA$ 上带联络的乘性可逆层构成的 Picard 叠，$\\psi_S:\\sA^\\natural\\to\\bbT^*_e\\sA'$ 为 $p$-曲率态射。则存在典范的范畴等价 $$D^b(\\mD\\on{-mod}(\\sA))\\simeq D^b(\\on{QCoh}(\\sA^\\natural)).$$ 等价由两部分拼成：一是引理 C.1.1 保证余切叠上的 gerbe $\\sD_{\\sA/S}$ 带交换群结构，二是命题 C.1.2 把 $\\sA^\\natural$ 与 $\\sD_{\\sA/S}$ 的乘性分裂 torsor $\\sT_{\\sD_{\\sA/S}}$ 等同起来。",
        "notation": "$S$：特征 $p$ 的概形；$\\sA$：$S$ 上的 Beilinson 1-动机；$\\sA'$：$\\sA$ 沿 Frobenius $Fr_S$ 的基变换；$\\bbT^*_e\\sA'$：余切丛沿单位截面的限制；$\\sA^\\natural=\\sP ic^\\natural(\\sA)$：带联络乘性可逆层的 Picard 叠；$\\sD_{\\sA/S}$：$\\sA$ 上的 gerbe 及其拉回到 $T^*(\\sA'/S)$ 的版本；$\\sT_\\sD$：gerbe $\\sD$ 的乘性分裂 torsor。"
    },
    "key_points": [
        "等价的两端分别是 $\\sA$ 上的 D-模与 $\\sA^\\natural$ 上的拟凝聚层：后者是不带 $p$-曲率约束的「所有层的模空间」，前者只保留带可积联络的对象。",
        "关键中间量是 $p$-曲率态射 $\\psi_S:\\sA^\\natural\\to\\bbT^*_e\\sA'$；gerbe $\\sD_{\\sA/S}$ 的交换群结构使它可以在 $\\sA^\\natural$ 上被「线性化」。",
        "命题 C.1.2 的 $(T^*(\\sA'/S))^\\vee$-等变同构 $\\sA^\\natural\\to\\sT_{\\sD_{\\sA/S}}$ 是证明的枢纽：它把「带联络的乘性线丛」翻译成「gerbe 的乘性分裂」。",
        "定理的证明只是把定理 A.4.2（扭 Fourier–Mukai）与命题 B.4.3（Azumaya 化）拼起来，本身不含新的几何构造。"
    ],
    "formulas": [
        "D^b(\\mD\\on{-mod}(\\sA))\\simeq D^b(\\on{QCoh}(\\sA^\\natural))",
        "\\psi_S:\\sA^\\natural\\ra \\bbT^*_e\\sA'",
        "\\sA^\\natural\\to \\sT_{\\sD_{\\sA/S}}"
    ],
    "theorems": [
        {
            "name": "定理 C.1.3（阿贝尔对偶）",
            "statement": "设 $\\sA$ 是一个好的 Beilinson 1-动机。则存在典范的范畴等价 $D^b(\\mD\\on{-mod}(\\sA))\\simeq D^b(\\on{QCoh}(\\sA^\\natural))$。",
            "proof": {
                "status": "cited",
                "steps": [
                    "由定理 A.4.2，$\\sA$ 上的 D-模等同于 $\\sA$ 上某个 gerbe 的扭层。",
                    "由命题 B.4.3，该 gerbe 的扭层在 Azumaya 化后等同于其分裂 torsor 上的拟凝聚层。",
                    "把两步复合即得。"
                ],
                "gap_note": ""
            },
            "source": "§C.1（p.55）"
        }
    ],
    "pitfalls": [
        "「好的 Beilinson 1-动机」是技术性假设（见附录 A），不是自动成立；阿贝尔概形与 Picard 叠等例子满足，但不能省略。",
        "特征零时这是 Laumon 的旧定理；正特征版本的新内容是 $p$-曲率与 Cartier 下降，不能把特征零证明直接搬过来。"
    ],
    "related": [
        "pchar/concept/abelian-duality-gerbe-group",
        "pchar/derivation/natural-picard-torsor"
    ],
    "sources": [
        {
            "book": "Chen–Zhu, Geometric Langlands in prime characteristic（arXiv:1403.3981v3）",
            "section": "§C.1",
            "pages": [55],
            "quote": "Let $\\sA$ be a good Beilinson's 1-motive. Then there is a canonical equivalence of categories $$D^b(\\mD\\on{-mod}(\\sA))\\simeq D^b(\\on{QCoh}(\\sA^\\natural)).$$",
            "anchor": "源码/chapters/08_appC.tex:68"
        }
    ],
    "rights": "rewritten",
    "status": "reviewed",
    "provenance_note": "底本 §C.1（p.55）；中文译文见 08_appC.tex:68。按「与底本逐句对齐、不做外部核验」的口径制作（source-only）；论文专用记号已统一展开为标准 LaTeX。"
}

os.makedirs(OUT, exist_ok=True)
p = os.path.join(OUT, 'abelian-duality-dmod-qcoh.json')
with open(p, 'w', encoding='utf-8') as f:
    json.dump(card, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('written', p)
