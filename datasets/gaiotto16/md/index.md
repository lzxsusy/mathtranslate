# gaiotto16 资料卡索引

共 30 张：概念卡 30 张、例子卡 0 张、推导卡 0 张。

## 轨道 §1

**概念卡**

- [半 BPS 边界条件](concepts/half-bps-boundary-condition.md) —— 四维 $\mathcal N=4$ 规范理论中只保留一半超对称生成元的边界条件。本文把它们当作 S-对偶的载体：半 BPS Dirichlet 边界条件在二维一侧给出几何 Langlands 对偶中由 $G$ 局部系统标号的基本对象，其 S-对偶像 ${}^{\vee}D$ 则给出 Hecke 特征层。
- [S-对偶与四维 N=4 规范理论](concepts/s-duality-n4.md) —— 四维 $\mathcal N=4$ 规范理论的 S-对偶把规范群 $G$ 与 Langlands 对偶群 ${}^{\vee}G$ 互换、强弱耦合互换，并交换 Wilson 线与 't Hooft 线；本文以它为几何 Langlands 词典的物理来源，只处理其中可用拉氏量描述的半 BPS 边界条件。
- [S-对偶交换 Wilson 线与 't Hooft 线](concepts/s-duality-wilson-thooft.md) —— 4d $\mathcal N=4$ 规范理论的 S-对偶（$G\leftrightarrow\vee G$）交换 Wilson 线与 't Hooft 线；论文把这一点用作边界条件层面“角色交换”的出发点。在紧化到 $\Sigma\times C$ 后，两类线缺陷分别实现为对角 BBB 膜与 BAA 界面，于是 S-对偶成为两种膜构造之间的对应。边界条件的对应是 $D\leftrightarrow\vee D$：$D$ 是 Wilson 线的本征膜，$\vee D$ 是 't Hooft 线的本征膜。$U(1)$ 情形下磁/电荷 $d,q$ 只是“粗略地”互换。
- ['t Hooft 线](concepts/thooft-line.md) —— 论文中的 't Hooft 线是与 Wilson 线相对的磁侧半 BPS 线缺陷：S-对偶把它与 Wilson 线互换（p.2）。它在 2d 一侧不是张量积作用，而是通过 Hecke 对应作用（p.2）；在 $U(1)$ Hitchin 系统中它实现为 BAA 界面，识别两侧 Higgs 场 $\Phi,\Phi'$ 但在插入点对线丛作一次 Hecke 修改、从而平移次数（p.15）。因此它的本征膜是 $\vee D$，对应 Hecke 特征层。
- [Wilson 线](concepts/wilson-line.md) —— 在 4d $\mathcal N=4$ 规范理论放到 $\Sigma\times C$ 的框架里，Wilson 线是插在 $C$ 上一点、由沿 $\Sigma$ 方向取规范联络与标量场路径排序指数给出的半 BPS 线缺陷。论文用它解释 Dirichlet 边界条件为何是 Wilson 线的本征膜：Dirichlet 恰好固定了进入路径排序指数的边界场值。S-对偶把 Wilson 线与 't Hooft 线互换；在 $U(1)$ Hitchin 系统中，Wilson 线具体化为两个 Hitchin 模空间对角上的 BBB 膜，其 Chan-Paton 丛是线丛在插入点的限制。

## 轨道 §B.1

**概念卡**

- [Berry 联络](concepts/berry-connection.md) —— Berry 联络是基态丛上的联络，定义为 $(A_a)^j{}_i=\langle i|\partial_{u^a}|j\rangle$、$(\bar A_{\bar a})^j{}_i=\langle i|\bar\partial_{\bar u^a}|j\rangle$。在超对称量子力学里，形变参数沿 B-type 方向变化时基态构成全纯层、曲率为 $(1,1)$ 型；沿 A-type 方向则可把 Berry 联络复化为平坦联络。对 $\mathcal N=4$ SQM，BBB-type 形变给出超全纯 Berry 联络，BAA-type 形变则把 Berry 联络与 Higgs 场合起来，得到广义 Hitchin 方程的解——这是本文把膜与 Hitchin 几何接起来的技术枢纽。

## 轨道 §D.1

**概念卡**

- [Dirichlet 边界条件](concepts/dirichlet-boundary-condition.md) —— 论文中的半 BPS Dirichlet 边界条件把联络与 $SO(3)_C$ 的三个标量固定，而 $SO(3)_H$ 的三个标量取 Neumann；其边界整体对称性为 $G_H=G$。BAA 扭转下它固定丛 $E$ 为参考丛 $E_H$、让 $\Phi$ 自由，膜支撑在 $T^*\mathrm{Bun}(C,G)$ 上一点的纤维；BBB 扭转下它连 Higgs 场也固定，边界值须满足 Hitchin 方程并给出 $M_H$ 中的点 $p$，膜是 $p$ 处的 skyscraper sheaf。它对应的几何 Langlands 对象是局部系统，S-对偶像 $\vee D$ 对应 Hecke 特征层。

## 轨道 §1.1

**概念卡**

- [本征膜](concepts/eigenbrane.md) —— 本征膜（eigenbrane）指在边界线算符作用下只差一个本征值的半 BPS 边界条件。本文的例子是：Dirichlet 条件 $D$ 固定边界处的联络与标量场，从而是 Wilson 线的本征膜；S-对偶交换 Wilson 线与 't Hooft 线，于是 $\vee D$ 是 't Hooft 线的本征膜，也就是 Hecke 特征层。
- [Hecke 特征层](concepts/hecke-eigensheaf.md) —— Hecke 特征层是几何 Langlands 中「在 Hecke 函子作用下成为本征对象」的那一类层/D-模。本文不给数学定义，只用物理语言刻画它：'t Hooft 线经 Hecke 对应作用，而 S-对偶的 Dirichlet 边界条件 $\vee D$ 正是 't Hooft 线的本征膜，也就是 Hecke 特征层。
- [扭化紧化](concepts/twisted-compactification.md) —— 把四维 $\mathcal N=4$ 规范理论沿黎曼面 $C$ 扭化紧化，得到二维 $(4,4)$ 超对称系统：扭化用 $\mathrm{SO}(6)_R$ 的 $\mathrm{SO}(2)_V$ 因子，$\mathrm{SO}(4)_A$ 存活为二维 R-对称。把 $\mathrm{SO}(2)_V$ 嵌入半 BPS 边界条件保留的 $\mathrm{SO}(3)_H$ 或 $\mathrm{SO}(3)_C$，分别得到 BAA 或 BBB 膜。

## 轨道 §1.1.1

**概念卡**

- [Hitchin 方程](concepts/hitchin-equations.md) —— $C$ 上规范联络 $A$ 与 Higgs 场 $\Phi$ 的一对二维方程 $\bar\partial_A\Phi=0$、$F_A+[\Phi,\bar\Phi]=0$。其解模规范变换给出 Hitchin 模空间 $M_H(C,G)$，即扭化紧化后二维系统真空模空间的一个重要分支和 sigma 模型的靶空间。
- [Hitchin 模空间](concepts/hitchin-moduli-space.md) —— $M_H(C,G)$ 是 Hitchin 方程的解模规范变换所得的超凯勒模空间，带由扭量球 $\mathbb P^1$ 参数化的一族复结构。复结构 $I$（$\zeta=0$）下它是 Higgs 丛模空间，其他复结构下是复化平坦联络模空间 $\mathrm{Loc}(C,G)$；S-对偶对应 $M_H(C,G)$ 与 $M_H(C,{}^{\vee}G)$ 的 SYZ 镜像。

## 轨道 §1.1.2

**概念卡**

- [B-模型膜（BBB 膜）](concepts/b-model-brane.md) —— BBB 膜是在 Hitchin 模空间 $M_H(C,G)$ 的每一个复结构下都与 B-模型扭化相容的半 BPS 边界条件；原型由 $M_H$ 上的 Chan–PaTon 丛配一个超全纯联络给出，即曲率在每个复结构下都是 $(1,1)$ 型。它是几何 Langlands 中膜范畴一侧的基本对象：基本例子是 Dirichlet 条件 $D_\mu$，把边界场固定在 $M_H$ 的点 $\mu$。
- [BBB 膜](concepts/bbb-brane.md) —— 在 $M_H(C,G)$ 的每个复结构下都与 B 型扭化相容的边界条件。原型是 $M_H(C,G)$ 上带超全纯联络的 Chan–Paton 丛，更一般应为超全纯凝聚层复形；几何 Langlands 的基本 BBB 对象是 Dirichlet 边界条件 $D_\mu$：把边界场固定在 Hitchin 模空间的点 $\mu$，并由 $\mathrm{Loc}(C,G)$ 的点标号。
- [超全纯丛](concepts/hyperholomorphic-bundle.md) —— BBB 膜的原型：$M_H(C,G)$ 上的 Chan–Paton 丛，带超全纯联络——曲率在扭量球上每个复结构下都是 $(1,1)$ 型。更一般的 BBB 膜应由超全纯版的凝聚层复形描述；全文把与 $B$ 关联的 BBB 膜层记为 $V(C,G,B)$。

## 轨道 §1.1.3

**概念卡**

- [BAA 膜](concepts/baa-brane.md) —— 在复结构 $I$ 下与 B 型扭化相容、在正交复结构（$J,K$）下与 A 型扭化相容的边界条件。原型支撑在 Higgs 丛模空间内的复拉格朗日子流形上，带一个在 $I$ 下既平坦又全纯的 Chan–Paton 联络；S-对偶把它与 BBB 膜互换。
- [典范余各向同性膜](concepts/canonical-coisotropic-brane.md) —— Kapustin–Witten [1] 用来解释「把 BAA 膜量子化为 $\mathrm{Bun}(C,G)$ 上的（扭）D-模」的辅助对象。原文只引用这一概念，不重新定义它；本卡按原文语境说明它的作用与边界。
- [复拉格朗日子流形](concepts/complex-lagrangian.md) —— BAA 膜的几何支撑：Hitchin 模空间（在复结构 $I$ 下等同 Higgs 丛模空间）中的一个复拉格朗日子流形，带一个在 $I$ 下既平坦又全纯的 Chan–Paton 联络。全文把与四维边界条件 $B$ 关联的 BAA 膜经典描述记为 $L(C,G,B)$。

## 轨道 §1.1.4

**概念卡**

- [几何 Langlands 对应](concepts/geometric-langlands-correspondence.md) —— 几何 Langlands 对应说的是 $\mathrm{Bun}_G(C)$ 上的 D-模与 $\mathrm{Loc}_G(C)$ 上的层之间的对应，Hecke 函子作用在 D-模一侧、在层一侧成为本征条件。本文不证明它，而是用四维 $\mathcal N=4$ 规范理论的 S-对偶与二维镜像对称给出物理构造：BBB 膜给出层，BAA 膜经典范余各向同性膜量子化后给出 D-模，S-对偶把 Dirichlet 条件的像送到 Hecke 特征层，后者充当该对应的「核」。

## 轨道 §D.2

**概念卡**

- [Nahm 极点](concepts/nahm-pole.md) —— Nahm 极点是 Dirichlet 边界条件的一种奇异修改：把 $SO(3)_H$ 的三个标量在边界处的行为改成由 $su(2)\hookrightarrow\mathfrak g$ 的嵌入 $\rho$ 标记的奇异条件，边界整体对称性随之破缺为 $Z_\rho(G)$。BAA 扭转下 Higgs 场被限制在 Slodowy 切片 $S_\rho$ 上（$\Phi=t_++\Phi_-$，$[t_-,\Phi_-]=0$），丛取 $E_H\otimes t_0(K_C^{1/2})$；当 $\rho$ 是极大嵌入时，支撑退化为 Hitchin 纤维化的典范截面。极大 Nahm 极点的 S-对偶是纯 Neumann 边界条件。

## 轨道 §2.1

**概念卡**

- [Neumann 边界条件](concepts/neumann-boundary-condition.md) —— 论文中的 Neumann-like 半 BPS 边界条件指在边界上保留完整规范对称性的边界条件：4d 规范场可以与任意带 $G$ 整体对称的 3d $\mathcal N=4$ SQFT 耦合。六个标量中，$SO(3)_H$ 的三个取 Dirichlet（等于边界理论的矩映射算符），$SO(3)_C$ 的三个取 Neumann 并充当质量参数。纯 Neumann 的 BAA 像是 Hitchin 纤维化在参考一形式 $t$ 上的整条纤维 $L_t$，BBB 像则是整个 $M_H(C,G)$ 上的结构层；其 S-对偶是正则 Nahm 极点边界条件。

## 轨道 §2.2

**概念卡**

- [界面与畴壁](concepts/interface-domain-wall.md) —— 界面是余维 1 的缺陷：四维规范场定义在整个时空上，3d $\mathcal N=4$ SQFT 只在超曲面上与规范多重态的限制耦合，这就是论文的 matter interface。紧化到 $\Sigma\times C$ 后，单个边界条件给出一个 Hitchin 模空间中的膜，而界面给出两个模空间乘积中的膜，可解释为对应（correspondence）或函子。BAA 扭转下界面给出拉格朗日对应 $E=E'$、$\Phi=\Phi'+\mu(Z)$；BBB 扭转下则是把同一个超全纯层放在对角上再做张量积。D5/NS5 界面提供了另一类构造，S-对偶把 D5 与 NS5 互换。

## 轨道 §3

**概念卡**

- [U(1) 粒子–涡旋例子](concepts/u1-particle-vortex.md) —— 在 $G=U(1)$ 时 Hitchin 模空间分解为 $\Omega^1(C)\times\mathrm{Jac}(C)$，边界条件携带磁荷 $d$与电荷 $q$，S-对偶将二者“大致交换”（roughly exchanged）。磁荷把线丛次数从 0 移到 $d$，得到一族模空间 $M_d$ 与每个模空间中的膜 $B_d$；'t Hooft 线映为做 Hecke 修改的 BAA 界面，Wilson 线映为对角 BBB 膜。$U(1)_t\subset G_C$ 由 $*F$ 生成、$d$ 是其荷，$U(1)_b\subset G_H$ 的荷是 $q$。最简单例子是 U(1) 耦合单个电荷 1 超多重态，它是自镜像的。

## 轨道 §4.1

**概念卡**

- [谱曲线](concepts/spectral-curve.md) —— 谱曲线是 $T^*C$ 中由 $\det(y-\Phi)=0$ 给出的分支覆盖 $\Sigma$，它把 $C$ 上的 Higgs 丛 $(\Phi,E)$ 编码成「谱数据」：$\Sigma$ 连同线丛 $L$，使 $E$ 是 $L$ 沿投影的 pushforward。它把 Hitchin 模空间中的点翻译成 $T^*C$ 里的复曲线，是本文处理界面与 BAA 膜时最常用的几何词典。

## 轨道 §7

**概念卡**

- [三基本界面](concepts/tri-fundamental-interface.md) —— 三基本界面是三个四维 $\mathcal N=4$ 规范理论会合于同一个三维超曲面的三价界面；紧化到 $\Sigma\times C$ 后它是三个 Hitchin 模空间乘积中的膜，并可给出函子性的运算。对 $G=SU(2)$，边界超多重态 $Z$ 是 $E\otimes E'\otimes E''\otimes K_C^{1/2}$ 的截面，有 8 个分量 $Z_{\alpha\beta\gamma}$；三个矩映射把三个 Higgs 场写成 $Z$ 的双线性式（7.2），等价于矩阵形式（7.4），并推出三个 Higgs 场的特征多项式相同（7.5）。BBB 侧的 Dirac–Higgs 丛是 $\Phi\oplus\Phi'\oplus\Phi''$ 的 cokernel，在 $P=0$ 处秩从 8 降到 6。

## 轨道 §7.1

**概念卡**

- [SU(2)³ 三基本界面的显式分析](concepts/su2-cubed-interface.md) —— 本卡是 tri-fundamental 界面卡在 $G=SU(2)$ 时的显式版本：$Z$ 的 8 个分量可打包成两个 $2\times2$ 矩阵 $X,Y$，三个 Higgs 场写成 $\Phi=XY-\tfrac12\mathrm{Tr}(XY)$ 等（7.4），并满足同一特征多项式（7.5）与交织关系（7.6）。取三个 SU(2) 丛都为 $K_C^{1/2}\oplus K_C^{-1/2}$ 时，$Z$ 的 8 个分量取特别值（7.7），给出 $\Phi=\Phi'=\Phi''$ 的典范 Hitchin 截面（7.8）–（7.9），以及 $u^{(1)}=u^{(2)}=u^{(3)}$、$\theta^{(1)}+\theta^{(2)}+\theta^{(3)}=0$（7.10）。tri-transparent 情形则对应 $E=E'=E''$ 与 $\Phi+\Phi'+\Phi''=0$（7.11）–（7.12），其 BBB 界面应为三个 Hitchin 系统乘积中 tri-diagonal 的结构层。

## 轨道 §10.2

**概念卡**

- [opers（保留英文）](concepts/oper.md) —— oper 是几何 Langlands 一侧的标准数学对象：$C$ 上带完整旗结构的主丛联络，其模空间落在 Hitchin 纤维化的典范截面上，并与局部系统模空间中的半维拉格朗日子簇对应。本文正文并不使用 oper 这个词（工程术语表记为「本文未使用；仅作预备，保留英文」）；本卡只作预备说明，并指出原文中最接近的现象是极大 Nahm pole 的 BAA 膜支撑——「Hitchin 纤维化的典范截面」。

## 轨道 §B

**概念卡**

- [超对称量子力学（SQM）](concepts/supersymmetric-quantum-mechanics.md) —— 超对称量子力学（SQM）由超荷 $Q$ 与 $Q^\dagger$ 描述，满足 $Q^2=0$、$H=\{Q,Q^\dagger\}$；有能隙时，超对称基态等价于 $Q$-上同调。本文把 SQM 当作二维 sigma 模型的边界自由度：膜的局部数据就是有限维 SQM，基态随形变参数形成丛，从而给出 Berry 联络与各类膜。$\mathcal N=4$ 情形有四个 Hermite 超荷与一整族复超荷 $Q_\zeta=Q_1+\zeta Q_2$，是超全纯 Berry 联络与 BBB 膜范畴的技术基础。

## 轨道 §C

**概念卡**

- [BBB 膜范畴](concepts/bbb-brane-category.md) —— 附录 C 讨论 BBB 膜应当组成什么样的范畴，并给出一个期望答案：不是普通的相干层导出范畴，而是「超全纯完美复形」——开集 $U_i$ 上的一族 $\mathcal N=4$ SQM 数据 $(V_i,\delta_{\alpha,i})$，在交叠上具有相同的超对称基态。原文用的是「we expect」「some sort of」，这是物理构造与期望，不是已证定理。

## 轨道 §D

**概念卡**

- [规范群约化](concepts/gauge-group-reduction.md) —— 规范群约化指用 Dirichlet 型边界条件或界面把规范群 $G$ 压到子群 $G'$（或 Levi、或 $Z_\rho(G)$），与全文以 Neumann 型边界条件为主线的做法互补。BAA 扭化下，这类边界条件的膜支撑在 $T^*\mathrm{Bun}(C,G)$ 的纤维上（复拉格朗日子流形）；BBB 扭化下则是点上的 skyscraper sheaf。Nahm pole 情形把 Higgs 场逼进 Slodowy slice，极大嵌入时支撑退化为 Hitchin 纤维化的典范截面——原文用 S-对偶加沿纤维的 T-对偶来陈述这一点。

