> **编号会漂移**：增补新定理会让后面的编号整体后移。以 label/标题为准；本表已对齐到
> 2026-12-19 17:15 的版本（精确 Laplace 变换 = Thm 3.9，精确极限律 = Cor 3.10，
> 撤回对数正态 = Rem 3.11，彗星天花板 = Prop 3.12 / Rem 3.13，总质量窗口 = Cor 3.5）。

# 命题台账（Claims Ledger）

本文件逐条登记 v1 论文 `paper/goldbach-notes.tex` 中每一个带编号的陈述的**确切状态**，
以及每个 Lean 定理的**编译状态**。规则：任何陈述只能落进下面五类之一，不允许含混表述。

| 标记 | 含义 |
|---|---|
| **PROVED** | 论文中给出完整证明，且证明只依赖初等事实 / Chebyshev / Bertrand / Euler 乘积收敛这类经典结论。 |
| **CITED** | 引用已发表定理（给出出处），本工作未重证。 |
| **HEURISTIC** | 来自 Hardy–Littlewood 猜想 (HL) 或其它未证假设的定量预测，**不是定理**。 |
| **NUMERICAL** | 本机自写程序实测，可复现，说明脚本与耗时；**不构成证明**。 |
| **OPEN** | 未知。 |

---

## 1. 一阶陈述与归约

| 编号 | 陈述 | 状态 |
|---|---|---|
| Def 1.1 | CBG：每个偶数 n ≥ 4 都是 p + q | **OPEN**（全篇目标；本文不声称任何证明） |
| Prop 1.2 | (i) CBG ⟺ 每个偶数有表示；(ii) TBG + {4,6} ⇒ CBG 方向不成立的反例说明 | **PROVED** |
| Remark 1.3 | GB3 等价于 TBG + 两个特例，而 TBG 是定理（Vinogradov / Helfgott） | **CITED** |
| Prop 1.4 | CBG ⟺ 三素数和中"含一个加数为 3"的那一片恰好覆盖所有偶数（受限三元表述） | **PROVED** |
| Remark 1.5 | 难点是"对约束的一致性"，不是存在性 | **PROVED**（对 1.4 的解读，非独立定理） |

## 2. Bertrand 链与素间隙链

| 编号 | 陈述 | 状态 |
|---|---|---|
| Def 2.1 | Bertrand 公设 B | **CITED**（Chebyshev 1850；Ramanujan/Erdős 初等证明） |
| Lemma 2.2 | $n-1$ 陷阱：假设 B，n ≥ 8 偶数，则 n 是两个素数之和，或 n−1 是三个素数之和 | **PROVED** |
| Thm 2.3 | 假设 B：n < 2^k ⇒ n 是至多 2k+4 个素数之和 | **PROVED** |
| Cor 2.4 | 假设 B：每个 n ≥ 2 是至多 2 log₂ n + 4 个素数之和 | **PROVED** |
| Remark 2.5 | Schnirelmann 有界加数个数 | **CITED** |
| Lemma 2.6 | 对奇素数 p、k ≥ 2、任意 n，局部因子 (k−2) 次平均恰好为 1 | **PROVED** |
| Thm 2.7 | k-加数奇异级数的奇素数部分对每个 k 的平均值**都等于 1**（与 k 无关） | **PROVED** |
| Remark 2.8 | 平均信息无法区分 k=2 与 k=3；区别在误差项 | **PROVED**（解读） |
| Thm 2.11 | **k 加数的精确 Laplace 变换**：$M_k(t)=\lim\frac1X\sum_n(\mathfrak{S}^{
m odd}_k(n))^t=\prod_{p>2}[(1-\frac1p)a_p^t+\frac1pb_p^t]$，故 $M_k(1)=1$ 对每个 $k$ 成立、$M_k(j)$ 给出**全部矩**；$\log$ 的极限律仍是 Bernoulli 卷积 | **PROVED** |
| Cor 2.12 | 涨落随 $k$ 几何式塌缩：$\log\mathfrak{S}^{
m odd}_k$ 的标准差 $0.355(k=2),\,0.194(k=3),\,0.086(k=4),\,0.045(k=5),\,0.022(k=6)$——二元是唯一有宽分布的成员 | **PROVED** + **NUMERICAL**（`scripts/moments.py`） |
| Thm 2.9 | **二分定理**：$k\ge3$ 时 $\prod_{p>2}(1-\frac1{(p-1)^{k-1}})\le\mathfrak{S}^{
m odd}_k(n)\le\prod_{p>2}(1+\frac1{(p-1)^{k-1}})$（有界；$k=3$ 为 $[0.6601618,\,1.1504808]$）；$k=2$ 时由 $2\prod_{p\le y}p\le X$ 的 $y(X)$ 给出 $\mathfrak{S}_2\sim3.5621448\log\log X$（无界） | **PROVED** |
| Thm 2.7 的证明 | 已修：原来的"独立局部因子乘积=平均乘积"是启发式。正确论证是乘性函数均值恒等式 $\frac1X\sum_n\prod_{p\mid n}c_p\to\prod_p(1+\frac{c_p-1}{p})$（因为 $c_p$ 在每个素数幂上取同值），再乘 $\prod a_p$ 得 $\prod_p[(1-\frac1p)a_p+\frac1pb_p]=1$。数值：$\prod a_p\cdot\prod(1+\frac{c_p-1}{p})=1.000000000$（$k=2,3,4,5$） | **PROVED**（含更正记录） |
| Thm 2.9 | 设间隙 ≤ C y^θ（BHP 可取 θ=0.525），则加数个数 ≤ 1.08 log₂log₂ n + O(1) | **PROVED** |
| Prop 2.10 | "素间隙不是障碍"：把间隙压到最优也到不了 2 个加数 | **PROVED** |
| Remark 2.11 | 贪心长度实测：n ≤ 10⁸ 时 ≤ 5，分布 {2: 11 522 909, 3: 62 246 012, 4: 26 228 543, 5: 2 533}，首个需 5 个的是 n = 1 357 325 | **NUMERICAL**（`scripts/goldbach_verify.c` mode `records`） |

## 3. 奇异级数

| 编号 | 陈述 | 状态 |
|---|---|---|
| Prop 3.1 | (i) $C_f=\prod_{p>2}\bigl(1+\tfrac1{p(p-2)}\bigr)$ 收敛，$\mathfrak{S}(n)=2\Pi_2 f(n)$；(ii) 均值；(iii) 方差；(iv) 最小值 $2\Pi_2$，当且仅当 3∤n 取到 | **PROVED**（Euler 乘积收敛 + 部分求和） |
| Cor 3.2 | $\Pi_2 C_f = 1$ 逐素数互逆 ⇒ 偶数上 $\mathfrak{S}$ 的均值**恰好是 2** | **PROVED** |
| Remark 3.3 | $C_f \approx 1.514780$，$D_f \approx 2.639\,846$，sd = 0.775837（实测 0.77580） | **NUMERICAL** |
| Thm 3.4 | $A(X)=\sum_{4\le n\le X,2\mid n} r(n) \asymp X^2/\log^2 X$（仅序，常数不给） | **PROVED**（只用 Chebyshev） |
| Remark 3.5 | 无序 $A(X)\log^2X/X^2$ = 0.3612, 0.3362, 0.3191, 0.3073（X=10⁴…10⁷）趋于模型常数 1/4；有序总量 0.766…0.597（X=10²…10⁸）趋于 1/2 | **NUMERICAL** + **HEURISTIC**（常数 1/4、1/2 来自 (HL)，未证） |
| Thm 3.4′ | **平均侧严格渐近（CITED）**：$\sum_{n\le x}G(n)=\frac{x^2}{2}-2\sum_{|\Im\rho|\le x}\frac{x^{\rho+1}}{\rho(\rho+1)}+O(x^{(2+4B)/3}(\log x)^2)$（Granville 2007；Bhowmik–Halupczok–Matsumoto–Suzuki (1.5)/Thm 2），$J(n)=\mathfrak S(n)n$；Granville 等价：$\sum(G-J)\ll x^{3/2+o(1)}\iff$ RH。⇒ 平均侧相对精度 $x^{-1/2+o(1)}$，与 Prop 5.7 的逐点需求 $O(1/x)$ 相距**恰好 $x^{1/2}$** | **CITED**（+ 本工作实测 $A\log^2X/X^2\to1/2$ 吻合） |
| Prop 3.6 | 二阶矩：$\mathbb{E}[\mathfrak{S}^2] = 4\Pi_2^2 D_f$，$\mathrm{sd}=0.7758$ | **PROVED** |
| Remark 3.7 | 彗星图两支 = p=3 局部因子的两个值 | **PROVED**（由 3.1(iv)） |
| Thm 3.9 | **精确 Laplace 变换**：$\lim_X\frac2X\sum_{2\mid n\le X}\mathfrak{S}(n)^t=(2\Pi_2)^t\prod_{p>2}\bigl(1+\frac{(p-1)^t-(p-2)^t}{p(p-2)^t}\bigr)$ 对任意实数 $t$ 成立；$M(1)=2$（即 Cor 3.2）、$M(2)=4.601923$、$M(3)=12.065891$ | **PROVED**（与 Prop 3.1(i) 同一套 $1*g$ 论证） |
| Cor 3.10 | 精确极限律：$\log\frac{\mathfrak{S}(n)}{2\Pi_2}\Rightarrow\sum_pY_p$，$Y_p$ 独立、以概率 $1/p$ 取 $\ell_p=\log\frac{p-1}{p-2}$；累积量 $\kappa_1=0.3484251$、$\kappa_2=0.1261995$、$\kappa_3=0.0276328$、$\kappa_4=-0.0170104$。因为 $\sum\ell_p^2/p<\infty$，方差有界 ⇒ **不存在高斯极限** | **PROVED** |
| Remark 3.11 | **撤回"对数正态"标签**：方差收敛到常数，故 CLT 不适用；极限律是无穷 Bernoulli 卷积，$p=3$ 处概率 $1/3$ 的因子 2 正是彗星的两支。判别性检验：同均值同方差的对数正态给 $\mathbb{E}[\mathfrak{S}^2]=4.538034$、$\mathbb{E}[\mathfrak{S}^3]=11.681893$，精确值为 $4.601923$、$12.065891$；实测（偶数 $n\le2\cdot10^6$）$\mathbb{E}[f]=1.514775$、$\mathbb{E}[f^2]=2.639801$、$\mathbb{E}[f^3]=5.241965$，与精确值一致到 $6\cdot10^{-5}$ | **PROVED**（撤回 + 判别）；数值部分 **NUMERICAL**（`scripts/moments.py`） |
| Prop 3.1a | **拱项（奇异积分）精确渐近展开**：$\int_0^1\frac{du}{(\ln nu)(\ln n(1-u))}=\frac{n}{\ln^2n}\sum_{j\ge0}(-1)^jS_j\ln^{-j}n$，$S_j=\int_0^1(\ln u+\ln(1-u))^jdu$；$S_0=1,\,S_1=-2,\,S_2=8-\pi^2/3=4.7101318663,\,S_3=-48+2\pi^2+12\zeta(3)=-13.8361083599,\,S_4=384-16\pi^2-96\zeta(3)-\frac35\pi^4=52.2434122588$；$S_j=O(j!)$ ⇒ 渐近级数（最优截断 $j\approx\ln n$）。证明：$S_j=\frac{d^j}{dt^j}B(1+t,1+t)\big|_{t=0}$，配合 $\log f(t,t)=\sum_{k\ge2}(-1)^k\zeta(k)2t^k(1-2^{k-1})/k-\ln(1+2t)$ | **PROVED**（`scripts/arch_model.py`：精确闭式 + 高精度数值互验） |
| Remark 3.1b | **撤回旧的“超额 = $2/\ln n$（微积分）+ $0.35/\ln n$（算术）”分解**。用精确奇异级数求和 $M_J(X)$ 对比精确计数 $A(X)$，比值（$X=10^4..10^9$，$J$ 为拱项阶数）：$J=0$: 1.275,1.222,1.180,1.150,1.128,1.112；$J=1$: 1.035,1.033,1.025,1.019,1.015,1.011；$J=2$: 0.983,0.999,1.002,1.002,1.001,1.001；$J=3$: 0.967,0.991,0.997,0.999,0.999,0.999。逐点 $r(10^k)$（$k=6..9$）同样收敛。⇒ 超额整条是拱项级数，旧的 $0.35$ 恰是 $S_2=8-\pi^2/3$ 项；$10^9$ 上模型准到 $\le0.2\%$，**没有**可测的 $1/\ln n$ 算术次级项（$|c|\lesssim0.03$） | **PROVED**（拱项）+ **NUMERICAL**（`scripts/goldbach_verify.c` 的 `sums`/`sumr`/`rn` 模式，`scripts/arch_model.py`，数据 `scripts/data/`）；旧说法**已撤回** |
| Prop 3.12 | 彗星"天花板"位置：$n\mapsto D(n)=\prod_{p\mid n,p>2}\frac{p-1}{p-2}$ 在偶数 $n\le10^7$ 上的最大值取在 $n=9\,699\,690$（$D=4.380749$），模型给出的顶射线高度 $\Pi_2D=2.8920$ | **PROVED**（乘性 + 穷举验证，`scripts/comet_ray.py`） |
| Remark 3.13 | 实测顶射线 $r(n)\ln^2n/n=3.3134$，取在同一个 $n$ 上，即模型高度的 $1.146$ 倍——与 §3.3 的平均超额 $1.156$ 同源同量 | **NUMERICAL** + **PROVED**（一致性解读） |
| §3.2 表 | $r(n)/$模型 均值 1.2877, 1.2324, 1.1882, 1.1560（X=10⁴…10⁷）；$(均值-1)\ln X \approx 2.5$–$2.7$ | **NUMERICAL**；该“超额”现由 Prop 3.1a 完全解释为拱项级数（Remark 3.1b），原先“算术 $0.35$”的读法**已撤回** |

## 4. RH / GRH 会给什么

| 编号 | 陈述 | 状态 |
|---|---|---|
| Thm 4.1 | GRH ⇒ 例外集 $E(X)\ll_\varepsilon X^{1/2+\varepsilon}$（Goldston: $X^{1/2}\log X$） | **CITED** |
| Prop 4.2 | $E(X)\ll X^\theta$（θ<1）不排除例外集无穷 ⇒ GRH 不推出 CBG | **PROVED**（初等反例构造） |
| Thm 4.3 | GRH ⇒ 两素数 + ≤ 7 个 2 的幂；无条件 ≤ 8 | **CITED**（Linnik；Pintz–Ruzsa、Heath-Brown–Puchta） |
| Prop 5.1 | **上界筛**：存在绝对常数 $C$ 使 $r(n)\le C\,\mathfrak{S}(n)\,n/\log^2 n\,(1+O(\log\log n/\log n))$ | **CITED**（Selberg 线性筛，Halberstam–Richert / Iwaniec；论文只给证明梗概，常数不显式） |
| Remark 5.2 | 缺的是**下界**而不是主项：无条件 $r(n)\ge c\,\mathfrak{S}(n)n/\log^2 n$ 对正比例偶数成立已是重大定理；奇偶障碍使筛法连 $r(n)\ge1$ 都拿不到 | **PROVED**（由 5.1 与 Wall 1 推出的解读） |
| Thm 5.6 | **Huang–Li 条件定理**（CITED, arXiv:2005.03811 v2 Thm 1 / Cor 2）：若 $EH(N^{\theta}(\log N)^{2A+8})$ 与 $EH_\mu(N^{1-\theta})$ 同时成立，则 $\tilde r(N)\ge\mathfrak{S}(N)(1-\mathcal{A}(N))N+O(N(\log N)^{-A})$，$\mathcal{A}(N)=\prod_{p\nmid N,p>2}(1-\frac1{p(p-1)})$；且 $\tilde r(N)\sim\mathfrak{S}(N)N\iff F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)$。BV 给 $\theta=1/2$ ⇒ 缺的是 $EH_\mu$ 在水平 $>\frac12$ | **CITED** |
| Remark 5.7 | **容错度**（本文算，方向已更正）：因 $p\mid N$ 时从乘积中去掉因子 $(1-\frac1{p(p-1)})<1$，故 $\mathcal{A}(N)\ge P=\prod_{p>2}(1-\frac1{p(p-1)})=0.7479116$，即该路线**最多**保住主项的 $1-P=25.21\%$（$N=2^a$ 取等），损失 $\ge74.79\%$；高度合数 $N=9\,699\,690$ 时 $\mathcal{A}=0.989473$（只剩 $1.05\%$）。正性仍在（$\mathcal{A}<1$），裕度随 $\mathfrak S(N)$ 增厚而变薄 | **PROVED**（乘积单调性）+ **NUMERICAL** |
| Remark 5.8 | **缺失输入的直接测量**：$F(N)$ 精确到 $N=10^9$（$F=-145939.689$），$|F|/N=1.46\cdot10^{-4}$，$|F|/\sqrt N\in[0.07,4.62]$，与随机符号模型 $\sqrt{\ln N}=4.55$ 吻合 ⇒ **"真理性"不是障碍**，缺的是无条件的平方根抵消（与 A9 同一堵墙的两个面） | **NUMERICAL**（`scripts/parity_corr.c`，数据 `scripts/data/parity_corr_1e9.csv`） |
| Remark 5.5 | **撤回旧充分条件**：$\sup_{\mathfrak m}|S|\ll n^{1/2}(\ln n)^{-3/2}$ 永不成立（次弧含 $q\in(Q,n^{1/2}]$ 的有理点，$|S(a/q)|\asymp n/q\ge n^{1/2}$；实测 $n=10^8$ 时 $|S(a/126)|=8.3\cdot10^{6}$ 而所需 $126.5$）⇒ 该蕴含空真；正确形状是等分布 $\sum_{q\le n^{1/2}}\max_a|\psi(n;q,a)-n/\varphi(q)|\ll n(\ln n)^{-A}$；缺口是**范围缺口** $((\ln n)^A$ vs $n^{1/2})$ 而非对数因子 | **PROVED**（否证）+ **NUMERICAL**（A12，`scripts/` 内联计算） |
| Prop 5.7 | **聚合盲性元定理**：只用 (i) $r\ge0$、(ii) 聚合精度 $\varepsilon$、(iii) 逐点上界 $1+\eta$ 的论证，只能推出 $m(n_0)>\frac{\eta+\varepsilon}{1+\eta}M(X)$ 那些点的正性；本问题需 $\varepsilon\lesssim1/H$（整窗口 $2/X$），而 $\eta=\Theta(1)$ ⇒ 原理性差 $X$ 倍 | **PROVED**（初等） |
| Prop 5.8 | **中段预算**：在 $Q=n^{1/2}$ 处，需求 $S_1\ll n(\ln n)^{-A}$；平凡 $n^{3/2}$、大筛 $n^{3/2}(\ln n)^{1/2}$（**无幂节省**）、BDH（CITED）$n^{5/4}\log^{C/2}n$（差 $n^{1/4}$）、BV 只在 $n^{1/2}(\ln n)^{-B}$ 内成立；因 Goldbach 未解 ⇒ 未扭转单和不是正确对象，真对象是 $d_1d_2\mid n$ 上的扭转量（$EH_\mu$） | **PROVED**（预算表 + 大筛推论）+ **CITED**（BDH, BV） |
| Thm 5.9 | **Tao 2016 (CITED)**：两点**对数平均** Chowla/Elliott 猜想成立（位移 $h$ 取对数平均后 $\Lambda(n)\mu(n+h)$ 型相关为 $o$）。⇒ 反 parity 输入在"对位移平均"意义下已知，逐点未知；缺的正是"对数平均 ⇒ 逐点"，与"几乎所有偶数 ⇒ 所有偶数"是同一差距 | **CITED**（Forum Math. Pi 4 (2016)） |
| Thm 6.4 | **RH 条件下的短区间定理**（机制 PROVED，引用公式 CITED）：设 $H\ge x^{1/3}(\ln x)^3$，则每个区间 $(x,x+H]$ 含 Goldbach 数。证明：对 Granville 显式公式（Thm 3.2）作窗口相减，零点项 $\ll Hx^{1/2}(\ln x)^2$，截断误差 $\ll x^{4/3}(\ln x)^2$，两者都 $\ll xH$；再扣掉加数为素数平方幂的部分（总权重 $\ll x^{1/2}H\ln x$）。**一般刻度**：截断误差 $y^{1+\theta}\Rightarrow H\ge x^{\theta+o(1)}$；故 $H=(\ln x)^C$ 需 $\theta=0$（强于 RH） | **PROVED**（给定本工作区 RH 认定 + Thm 3.2 的 CITED 公式）；并入 A17。**⚠ 已被下面的 Thm 6.4′ 取代（阈值 $x^{1/3}(\ln x)^3\to C(\ln x)^3$），"强于 RH"那句已撤回** |
| Prop 6.5 | **窗口内不可能相消**：$x\ge2$，$2\le H\le x/2$，$\rho=\frac12+i\gamma$，$\frac{|\gamma|H}{x}\le\frac1{10}$ ⇒ $\sum_{x<n\le x+H}n^{\rho}=Hx^{1/2}e^{i\gamma\ln x}\bigl(1+O(\frac{(1+|\gamma|)H}{x})\bigr)$。即低零点在窗口内相位只走 $\gamma H/x$，**满额**贡献 $Hx^{1/2}/|\rho|$ | **PROVED** + **NUMERICAL**（$|S|/(Hx^{1/2})=1.000001\sim1.000250$，`scripts/window_zeros.py`）；并入 A18 |
| Prop 6.6 | **误差分解：可削部分 vs 冻结部分**：零点项是显式和、可逐项作差（窗口内缩到 $Hx^{1/2}(\ln x)^2$）；冻结余项只有界，故 $|R(x+H)-R(x)|\le2\max|R|$（相减零收益）。于是阈值完全由冻结余项决定：误差 $x^{1+\theta}(\ln x)^A$ ⇒ 阈值 $x^{\theta}(\ln x)^A$。代入 LZ 的 $x(\ln x)^3$ 得 $C(\ln x)^3$；BSP 的无条件 $\Omega(x\log\log x)$ ⇒ 天花板在 $\log\log x$ 与 $\log^3x$ 之间，到不了 $O(1)$ | **PROVED**；并入 A18/A19 |
| Cor 6.7 | 零点项对**一切** $H\ge1$ 都 $\le xH/\ln x$，从来不是约束 ⇒ "$\sum_{|\gamma|\le T}x^\rho/\rho$ 的成对抵消"路线**关闭**；剩余唯一杠杆是把冻结余项 $x(\ln x)^3$ 改进（Goldston–Suriajaya：等价于"素数在短区间的方差"型量） | **PROVED**（推论）；并入 A18/A19、STAGE1 §6.4 / 开放问题 3 |
| Prop 6.9 | **parity 相关的平均是无条件真的**：$S(X)=\sum_{N\le X}F(N)=\sum_{m<X}\mu(m)\psi(X-m)=o(X^2)$（用 $M(x)=o(x)$、分部求和、$\psi$ 的误差）。⇒ Huang–Li 的等价里"平均"那一半已无条件成立，缺的只是逐点 $F(N)=o(N)$；即缺口 = "平均 ⇒ 逐点"，与 Tao 的"对数平均 ⇒ 逐点"同一道缝 | **PROVED** + **NUMERICAL**（`scripts/parity_cum.c`，$|S|/X^2$ 每十倍降 $6.3$ 倍，$X\le10^7$）；A22 |
| Thm 6.4″（条件改进） | **RH + Montgomery 型配对相关 ⟹ 每个 $H\ge C(\ln x)^2$ 的区间含 Goldbach 数**。依据：GS (30) 给 $E(N)\ll N(\ln N)^2$，代入窗口相减。⇒ 配对相关这一档输入值一个 $\log$（$\log^3\to\log^2$）；BSP 的 $\Omega(N\log\log N)$ 仍挡 $O(1)$ | **PROVED**（机制）+ **CITED**（GS Thm 5/(30)、Montgomery 猜想）；A21 |
| Prop 6.14 (Obs.) | **常数缺口**：Huang–Li Thm 1.1 的 $\mathcal A(N)=\prod_{p\nmid N,p>2}(1-\frac1{p(p-1)})$ 与 Prop 6.11 的 $c(N)$ 逐项相同（其 $S_2=-\mathfrak S F+O(N\ln^{-A})$）⇒ CBG ⇔ $\inf\{c:|F(N)|\le cN\}=0$，已证 $c\le0.74792$，实测 $|F|/E=9.05\cdot10^{-5}$ @ $10^6$ | **CITED**(HL) + **NUMERICAL**（`scripts/parity_split.py`）；A29 |
| Prop 6.11′ | **BV 版逐点界**（误差显式）：$E(N)=\sum_{n<N}\Lambda(n)\mu^2(N-n)=c(N)N+O(N^{3/4}(\ln N)^{1+B/2})$，$c(N)=\prod_{p\nmid N}(1-\frac1{p(p-1)})$，对**一切** $N$（不要求偶数）。证明：$\mu^2=\sum_{d^2\mid\cdot}\mu(d)$ + Bombieri–Vinogradov（模到 $N^{1/2}$）+ 尾 $|\psi|\le (N/d^2+1)\ln N$ | **PROVED**（输入 BV）；取代 S-W 版；CORE.md 命题 4 |
| Prop 6.17 | $\sum_{h\ge1}C(h;Y-h)=\frac12(M(Y)^2-\sum_{m\le Y}\mu^2(m))=-\frac{3}{\pi^2}Y+o(Y)$（精确；$Y=1000$ 数值 $-302.0$ 一致）⇒ $\sum F^2$ 非对角部分的负漂移（实测 $\sum F^2/\sum D=0.815$） | **PROVED** + NUMERICAL；A34 |
| Prop 6.18 | $\sum_{N\le X}F(N)^{2k}=\sum_{n_1,\dots,n_{2k}}(\prod\Lambda(n_i))C_{2k}(n_2-n_1,\dots;X-n_1)$（$2k$ 点 $\mu$ 相关）⇒ 实测高斯性 = Chowla 全阶的数值体现 | **PROVED**（恒等式）；A35 |
| Prop 6.19 | GRH 下（$\Lambda=\mu*\ln$ 展开 + 类求和 $\ll y^{1/2}\ln^2$）：$|F(N)|\ll N(\ln N)^2$ —— **不如**无条件的 $0.74792N$；⇒ 这条路 GRH 不解决 | **PROVED**（给定 GRH）；CORE.md 命题 7 |
| Prop 6.16 | **λ-双线性拆分的收敛型**：$F(N)=\sum_{d\le N^{1/2-\delta}}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)+O(N^{1/2+2\delta}\ln N)$。内层是 λ 加权、模 $d^2$ 的素数计数；展开 $\Lambda$ 后小 $e$ 段要 λ-AP 一致分布（Matomäki–Radziwiłł 型），大 $e$ 段要 $(λ,μ)$-二元相关 | **PROVED**（初等）+ **NUMERICAL**（$T_1$ 随机量级 √(N ln N)，$|T_1|/|F|=47$ @ $10^6$；小/大 $e$ 段 $-660/+216$ @ $10^5$）；A30/A31 |
| Prop 6.15 | $\lambda$-双线性分解：$F(N)=\sum_{d\le\sqrt N}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)$（$\mu=\lambda\mu^2$ + $\mu^2=\sum_{d^2\mid\cdot}\mu(d)$；$N=300$ 数值验证）。需 $\lambda$ 扭曲的等差素数计数 ⇒ parity 输入 | **PROVED** |
| Obs. EHμ (A28) | **Huang–Li 的 $EH_\mu$ 精确形状** $\sum_{q\le N^{\theta'}}\max_{y<N}\max_{(a,q)=1}\big|\sum_{n\le y,n\equiv a(q)}\Lambda(n)\mu(N-n)-\frac1{\varphi(q)}F_y(N)\big|\ll N(\ln N)^{-A}$ —— 即"$F$ 的类等分布"。随机模型：LHS $\approx2N^{1/2+\theta'/2}\sqrt{\ln N}$ ⇒ 与 $\theta'<1$ 相容；联合 $\theta+\theta'>1$ + BV($\theta\le1/2$) 需 $\theta'>1/2$ | **CITED**（arXiv:2005.03811v2）+ **NUMERICAL**（`scripts/eh_mu_check.py`：逐 $q$ 偏差 $\approx1$–$2\times\sqrt{V/\varphi}$，无超随机迹象）；A28 |
| Prop 6.13 | **圆周法下的"唯一门"**：$F(N)=\int_{\mathfrak m}S_\Lambda S_\mu e(-N\alpha)d\alpha+o(N)$（主弧 $o(N)$ 由 S-W），故 CBG ⇔ $\mathcal I_{\mathfrak m}(N)=o(N)$。$L^2$ 成本：只需 $\|S_\mu\|_{L^2(\mathfrak m)}=o(\sqrt{N/\ln N})$（而 $\|S_\mu\|_2^2=\frac6{\pi^2}N$）；这是 $L^2$ 局部化，沿用 Prop 6.10 ⇒ 等价于 Chowla 弱形式，无入口。弧宽需乘 1/4 以保证形成划分；数值警示 $N=2^{14}$ 时主弧/minor 都 $\approx10^{-2}N$ ⇒ 这是弱陈述；其余输入（CS/Vinogradov/Davenport）全 $>N$ | **PROVED (SKETCH)**，输入 S-W；A26；配 `paper/ROUTES.md` |
| Prop 6.12 | **$F$ 的 Dirichlet 级数是 Barnes 卷积**：$\Phi(s)=\sum_N F(N)N^{-s}=\frac{1}{2\pi i}\int_{(c)}\frac{\Gamma(z)\Gamma(s-z)}{\Gamma(s)}(-\frac{\zeta'}{\zeta}(z))\frac{dz}{\zeta(s-z)}$，$1<c<\Re s-1$（Beta 积分）。挪过 $z=1$ 的主项 $\frac1{s-1}\frac1{\zeta(s-1)}$ ↔ 序列 $N\mu(N)$；数值 $S(X)$ 与 $T(X)=\sum_{N\le X}N\mu(N)$ 同阶（$X=10^6$：$-1.41\cdot10^7$ vs $2.26\cdot10^8$）⇒ 只是尺度解释。死点：光滑权（Prop 5.7）、零点对的二元结构、现有圆周法输入弱于平凡界 | **PROVED**（恒等式）+ **NUMERICAL**（`scripts/barnes_check.py`）；A25 |
| Prop 6.11 | **第一条无条件逐点上界**：$|F(N)|\le\sum_{n<N}\Lambda(n)\mu^2(N-n)=c(N)N(1+o(1))$，$c(N)=\prod_{p\ge3,\,p\nmid N}(1-\frac1{p(p-1)})\le1$（$c(2^a)=0.74791$，$c(10^k)=0.78728$）。证明用 $\mu^2=\sum_{d^2\mid\cdot}\mu(d)$ + Siegel–Walfisz + 尾项估计。真值 $2\sqrt N$ ⇒ 剩下要的是 $\sum_{p<N}\ln p\,\mu(N-p)=o(N)$ 的符号相消（parity 本身），无中间台阶 | **PROVED**（+ S-W **CITED**）+ **NUMERICAL**（`scripts/phi_bound.py`，$E(N)/N$ 与 $c(N)$ 吻合，平均 $6/\pi^2$）；A24 |
| Prop 6.10 | **$F$ 的二阶矩 = 全平移 Chowla 和**：$\sum_{N\le X}F(N)^2=\sum_{n_1,n_2}\Lambda(n_1)\Lambda(n_2)C(n_1-n_2;X-n_1)$，$C(h;Y)=\sum_{m\le Y}\mu(m)\mu(m+h)$。⇒ $L^2$/大筛路线**预设有全平移 Chowla**，逻辑顺序上不可能替代它。死点：对角 $\sum D\asymp X^2\ln X$，实测 $\sum F^2/\sum D=0.827$（非对角 Chowla 部分同阶）；即便拿到正确阶，CS 只给平均 $\ll X^{1/2}(\ln X)^{1/2}$，离逐点 $o(N)$ 差 $X^{1/2}$ 倍 | **PROVED**（恒等式）+ **NUMERICAL**（`scripts/parity_fft.py`，$N\le4\cdot10^6$）；**L² 路线写死**；A23 |
| Prop 6.7 | **机制不可能性（PROVED，输入 CITED）**：只用"求和误差 $\bigl|\sum_{n\le y}(G-J)\bigr|\le E(y)$"的论证给出窗口 $H\gg E(x)/x$；要 $H=O(1)$ 需 $E(x)\ll x$。而 BSP 2010 无条件给 $\sum_{n\le y}(G-J)=\Omega(y\log\log y)$ ⇒ **这类论证永远到不了 $O(1)$，极限 $H\gg\log\log x$**。与 Prop 5.7（聚合盲性）互补，且有无条件下界支撑。初稿以 $y^2/2$ 为比较对象的版本空真（$\sum J(n)-y^2/2$ 已是 $y^{1+o(1)}$ 级），已改 | **PROVED**（+ BSP $\Omega$ CITED）；A20 |
| Thm 3.2 的更强误差（CITED） | Fujii 1991：$O(x^{4/3}(\ln x)^{4/3})$；Bhowmik–Schlage-Puchta 2010：$O(x(\ln x)^5)$ **且无条件** $\Omega(x\log\log x)$；**Languasco–Zaccagnini 2012：$O(x(\ln x)^3)$**（达成 Egami–Matsumoto 猜想）。零点项本身仍是 $\asymp x^{3/2}$，故推论 3.3 不变；变小的是**扣除零点项之后**的余项 | **CITED**；A19 |
| Thm 6.4′（修正，2026-12-20） | **RH 下每个 $H\ge C(\ln x)^3$ 的区间 $(x,x+H]$ 都含 Goldbach 数**（$C$ 绝对）。证明：LZ 的显式公式窗口相减，零点项 $\ll Hx^{1/2}(\ln x)^2\le xH/\ln x$（对一切 $H\ge1$），冻结项 $\ll x(\ln x)^3$；再扣掉素数幂加数。**撤回**旧版"$H=(\ln x)^C$ 需要强于 RH"的说法——那是把 Fujii 的 $x^{4/3}$ 当最优误差 | **PROVED**（给定工作区 RH 认定 + CITED 公式）；A19 取代 A17 的阈值  ；**2026-12-26 补**：RH 下最优已知阈值是 $C(\ln x)^2$（Kátai；Montgomery–Vaughan，见 Languasco 1998 引言），本文的 $(\ln x)^3$ 只来自 LZ-2012 的余项 |
| Prop 4.5 | Ramaré–Saouter 型归约：有限二元验证 + 区间 [n−N, n−4] 内有素数 ⇒ 三元 | **PROVED**（并已形式化，见 `Goldbach/Assembly.lean`） |

## 5. Lean 形式化状态

全部 11 个模块**尚未编译过**（本机从来没有 Lean 工具链；正在等邻居 v2 装好共享的
`leanprover/lean4:v4.37.1`）。因此下表一律标 **UNCOMPILED**：源码写好了、静态检查过，
但没有任何内核确认。**在 `lake build` 成功之前，不允许在任何对外文字里写"已形式化"。**

| Lean 定理 | 对应论文/数学内容 | 状态 |
|---|---|---|
| `isPrime_iff`、`isPrime_two/three/five/seven` | 素性判定正确性 | UNCOMPILED |
| `isGoldbach_iff_ordered`、`isGoldbach_iff_half` | 有序/无序/半区间三种计数互相等价 | UNCOMPILED |
| `isGoldbach_iff_constrained_ternary`、`conjecture_iff_two_mul` | Prop 1.4 的受限三元等价 | UNCOMPILED |
| `conjecture_imp_ternary`、`conjecture_imp_atMostThree` | CBG ⇒ TBG 及加数个数推论 | UNCOMPILED |
| `exists_min_counterexample` | 最小反例存在性（强归纳） | UNCOMPILED |
| `existsFrom_spec/_complete/_iff`、`isPrimeBool_spec`、`hasProperDivisor_spec` | 试用除法与区间搜索的正确性 | UNCOMPILED |
| `checkFuel_spec`、`goldbach_of_check`、`goldbach_of_check_with_bound`、`finite_part_of_check` | 有限验证器 ⇒ 有限范围内 CBG | UNCOMPILED |
| `hasPrimeIn_spec`、`bertrandFuel_spec`、`bertrand_of_check`、`bertrandRange_200/1e4` | Bertrand 的区间检查 | UNCOMPILED |
| `even_step`、`two_pow_eq`、`decomp_of_bertrand`、`sum_of_primes_log` | Thm 2.3 / Cor 2.4 | UNCOMPILED |
| `ternary_of_binary_finite_and_intervals` | Prop 4.5 归约 | UNCOMPILED |
| `IsP2`、`ChenTheorem`、`NoP2Only`、`conjecture_of_large_and_finite`、`goldbach_of_chen_and_noP2`、`conjecture_of_chen_noP2_finite` | Chen 型条件陈述的装配（**说明为什么"陈景润 + 排除 P₂-only"就够**，不是新证明） | UNCOMPILED |
| `checkRange_2000`、`goldbach_below_2000(_small_prime)`、`checkRange_1e5`、`goldbach_below_1e5(_small_prime)` | `by decide` 内核验证：4 ≤ n ≤ 2000 与 4 ≤ n ≤ 10⁵ 全部是两素数之和 | UNCOMPILED |

## 6. 数值证据（可复现，全部本机自写，非引用）

| 内容 | 结果 | 脚本 / 耗时 |
|---|---|---|
| 二元 Goldbach 全量验证 | 所有偶数 n ≤ 10¹⁰（4 999 999 999 个）无反例 | `scripts/goldbach_verify.c` `verify 10000000000`，327 s |
| 最小加数最大值 | 1877，在 n = 7 473 202 036 | 同上 |
| Bertrand | 到 5×10⁹ 成立，max gap = 354 @ 4 302 407 359（与已知记录一致，用作正确性交叉检验） | 同上 |
| 分段筛独立实现 | N = 2×10⁹ 时与全筛完全一致（`verified_even=999999999`，`max_minimal_prime=1861 @ 1 847 133 842`） | `scripts/goldbach_seg.c` |
| 独立算法（numpy 平移素数集） | 到 2×10⁸ 无反例 | `scripts/verify_numpy.py` |
| 贪心长度分布 | 见 Remark 2.11 | `scripts/goldbach_verify.c` mode `records` |

> 数值证据的作用边界：它检验模型与实现，**不能**替代证明；本文任何地方都不把数值结果
> 当作定理的替代品。

## 7. 2026-12-19 17:0x 的重要更正（必须保留）

早期版本把 `log 𝔖(n)` 的极限分布称为"渐近对数正态"。**这是错的**，原因写在论文
Remark 3.11：Erdős–Wintner 只保证收敛到**某个**分布，而这里方差收敛到常数
`κ₂ = 0.1262`（不增长），正是中心极限定理**不成立**的情形；极限律是显式的无穷
Bernoulli 卷积，且在 `p = 3` 处以概率 1/3 乘 2——这就是彗星图两支的来源，高斯分布
不可能产生这种结构。判别性数值：同均值同方差的对数正态给出 `E[𝔖²] = 4.538034`，
精确律给出 `4.601923`（实测 `4.6019`），差 1.4%。

教训（写给后来的接手者）：**引用一个极限定理时，要先核对它的结论是哪一种收敛、
方差是收敛还是发散**。这类错误通过了此前所有自查，因为它"看起来"有经典定理支撑。

## 8. 未结线索（open threads，接手者优先看这里）

1. **（已结）三素数的归一化**：`𝔖₃(n) = 2∏_{p>2}α_p(n)`（`p=2` 局部密度恰为 2）是对的常数；
   剩下的是与二元同源的次级项，实测 `R₃/模型 = 1 + c₃/ln n`，`c₃ ≈ 5.8–6.8`（`10⁴≤n≤10⁷`），
   而二元是 `c₂ ≈ 2.6`。**形状**被三位数验证：`n=999999` 与 `n=1000001` 的计数比实测 1.5826、
   局部因子预测 1.5802。见 §2.2 与 `scripts/ternary_check.py`。
   剩下的细节（`ln⁻²n` 系数）仍未定，不作为任何定理的依赖。
2. **（原线索，保留）三素数的 `ln⁻² n` 系数**：`∏_{p>2}α_p(n)` 的**形状**是对的：`n=99999`（3 整除）与
   `n=100001`（3 不整除）的实测比值 1.49，`α` 的预测 1.50。但整体常数差一个因子：
   实测 `R₃(n)/(A₃(n)·n²/(2ln³n)) ≈ 3.09–3.11`（`n ≈ 10⁵`），随 `n` 从 3.45 缓慢下降，
   说明缺的可能是 `(1+O(1/ln n))` 次级项而不是 `p=2` 因子（`p=2` 只给出 2）。
   **在推导清楚之前，论文里不出现任何"三元模型预言 X"的句子**；`Remark 2.7` 已显式声明
   对 `k≥3` 的绝对归一化不作断言。复现：`scripts/ternary_check.py 100003`。
2. **Lean 全库未编译**（唯一大门）：`lake build` 一次都没跑过。见 `docs/FRONTIER.md` 顶部的
   状态纪律与本文 §5。
3. **`Thm 3.4` 的常数**：只证了 `≍`；模型预测 `A(X) ~ X²/(4ln²X)`（无序），实测
   `A(X)ln²X/X² = 0.3612, 0.3362, 0.3191, 0.3073`（`X=10⁴…10⁷`）缓慢趋近 0.25，
   §3.3 的 `2.6/ln X` 型次级项没有理论解释——**这是本题"平均情形"的真正难点**，不要把它
   误当成已解决。
4. **`r(n)−𝔖(n)n/(2ln²n)` 的分布**：目前只有 `Prop 5.3` 的 `L²` 上界
   `Σ_{2|n≤X}R(n)² ≪ X³/log⁴X`，没有任何关于误差项分布的定理；经验上是"强相关、非 Poisson"，
   这句话只作为现象记录。

| Cor 3.5 | **显式窗口**（用 PNT）：$\frac18\le\liminf A(X)\log^2X/X^2\le\limsup\le1$；模型常数 $\frac14$ 严格落在窗口内部，实测从上方趋近 | **PROVED**（+ PNT **CITED**） |

## 9. 2026-12-19 19:50 —— 又一处自我更正（§3.3 第 2 条）

旧文说"`r(n)` 相对模型的散布是**同均值 Poisson 变量的许多倍标准差**，所以表示数在素数上强相关"。
**实测推翻了这个说法**：把观测标准差除以 Poisson 参照 `1/√model`，得到
`0.62, 0.73, 1.02, 1.65`（`X = 10^4…10^7`）——在这个范围内就是 **Poisson 量级**，略高于 Poisson
且缓慢上升；而且散布衰减比 `1/ln X` 更快（`s.d.·ln X` 从 0.87 掉到 0.25）。
真正主导模型偏差的是**系统性因子** `1 + 2.6/ln X`，不是随机涨落。

教训：**"看起来像强相关"不能当结论**——先算出一个可比的参照量（这里是 `1/√model`），
再说话。这条与 §7 的对数正态更正同源：都是"用了一个不成立的直觉标签"。

---

## 10. 2026-12-27（第七轮）—— LWW 2026：二点 HL–Chowla 的一个无条件实例；Quasi-RH ⟹ CBG

| 条目 | 内容 | 状态 |
|---|---|---|
| Thm LWW-1 | Lü–Wang–Wu, arXiv:2610.20242v2：$\sum_{p\le x}\mu(p+2)=o(\pi(x))$ ⟺ $\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$（无条件） | **CITED**（他人定理；已读陈述） |
| Remark LWW-3 | 同一方法在 Dirichlet $L$ 的 **Quasi-RH** 下可把位移推广到一切 $h_1\asymp x$（原文：细节留读者） | **CITED（注记，无证明）** |
| Cor. Quasi-RH ⟹ CBG | 取 $x=N$、$h_1=-N$：$\sum_{n\le N}\Lambda(n)\mu(n-N)=F(N)=o(N)$ ⇒ CBG | **PROVED**（条件：Quasi-RH + Remark 3） |
| Prop LWW-6.1 | $\sum_{p\le x}\mu^2(p+h)\log p=A_h x+O_B(x\log^{-B})$，$A_h=\prod_{p\nmid h}(1-\frac1{p(p-1)})$ | **CITED**；与我们的 $c(N)$ 同一常数 |
| 命题 6.17 (NOTES) | 上述对照与条件链的解读；`paper/LWW_AUDIT.md` 骨架核对 | **PROVED**（解读）/ **CITED** |

---

## 11. 2026-12-31（第十四轮补 / 纸笔轮）—— 对称化恒等式、加权 BV 的证明、一致两点 Chowla 归约

| 条目 | 内容 | 状态 |
|---|---|---|
| 命题 6.21 (NOTES) | ~~$F(N)=\sum\mu(n)\ln n\,\mu(N-n)$；$2F(N)=\sum\mu(n)\mu(N-n)\ln(n(N-n))$~~ | **RETRACTED（2026-12-31，符号错；$N=200$ 数值反例）** |
| 推论 6.21′ (NOTES) | ~~CBG ⟺ $C(N)=o(N/\ln N)$~~ | **RETRACTED** |
| 恒等式（保留） | $(\mu*\Lambda)(n)=-\mu(n)\ln n$ | **PROVED** |
| `CONDITIONAL.md` §9 加权 BV | $\sum_{q\le Q}\tau(q)\max_y|S_q(y)|\ll_A NL^{-A}$，$Q=N^{1/2}L^{-B}$ | **PROVED**（经典 BV for $\mu$ + $\tau(q)\ll_\epsilon q^\epsilon$ 吸收；原 CITED-STANDARD） |
| `CONDITIONAL.md` §2.1 引理 2 证明 | Perron 分母修正为 $\frac{H^s}{s}$；补留数项讨论 | **PROVED**（原稿分母有误，2026-12-31 修正） |
| `CONDITIONAL.md` §3 常数 | $T_w(N)\ge\frac N4(\ln2+1)\approx0.423N$（旧稿写 0.85N，因子 2 错） | **PROVED**（已修） |
| `CONDITIONAL.md` §11 定理 3 | 一致两点 Chowla (C) ⟹ (B) ⟹ CBG（CS over $d$ + 换元） | **PROVED**（条件性）；(C) 在 $X=N$、斜率 1 处含 $C(N)$ 的界（原稿称"自指⟺CBG"，6.21 撤回后不再声称） |
| `CONDITIONAL.md` §7 Vaughan 恒等式 | 第三项应为 $\sum_{k>V}$（旧稿 $k\le V$）；$n\le V$ 有边界项 | **PROVED**（2026-12-31 修正；$U=5,V=7,N=300$ 数值核对；$F-T_1+T_2-T_3=\ln10$ = 边界项） |
| `CONDITIONAL.md` §7 假设 (B) 的范围 | $D,K\ge1$（旧稿 $D,K\ge N^{\delta}$ 与 $T_2$ 小块不符） | **已放宽**（条件性；定理 2 结论不变） |
| A42 (ATTACKS) | 用 (Q$_\Theta$) 经特征正交换 AP 和：点态界 $N^\Theta$ 被 BV 完压 | 死点记录 |
| A43 (ATTACKS) | (C) 归约的收尾与自指 | 死点记录 |

---

## 12. 2027-01-01（第十六/十七轮）—— 手稿、§4 的 $T$、数据持久化

| 条目 | 内容 | 状态 |
|---|---|---|
| `paper/MANUSCRIPT.md` | 自足手稿（§1 恒等式、§2 无条件界、§3 条件链、§4 数值、§5 死点、§6 文献） | 汇总（无新定理） |
| `LWW_AUDIT` §11 | §4.4 的 $T=\begin{pmatrix}1&0\\frac12&-\frac12\end{pmatrix}$, $\det T=-\frac12$；$h=-N$ 需 $\det=-1/N$（非整） | **PROVED**（读后记录） |
| `LWW_S4_PLAN.md` | §4 复算清单（依赖表 + 步骤 + 退路） | 计划 |
| 数据持久化 | `scripts/data/bilinear_rerun_2026-12-31_2027-01-01.txt`：$N=10^6,3\cdot10^6,5\cdot10^6,10^7,2\cdot10^7,4\cdot10^7$ 的 $\max|S|/N$ 重跑值（全部与 §8 一致） | **NUMERICAL**（已落盘） |
| A45 | 符号型/Pierce 展开线只给非极值性（$Ne^{-C(\log\log N)^6}$） | 死点记录 |

---

## 13. 2027-01-01（第十九/二十轮）—— 假设 (H1)/(H2) 与观察 O4

| 条目 | 内容 | 状态 |
|---|---|---|
| (H1) | $|S_q(N)|\ll_\epsilon N^\epsilon\sqrt{N/q}$；⟹ (B) 对 $DK\le N^{1-\delta}$ | **假设**（观察支持：O1d） |
| (H2) | $\sum_{q\le Q}|S_q(N)|^2\ll N(\ln Q)(\ln N)^{O(1)}$（平均版，弱于 (H1)）；⟹ (B) 对 $DK\le N^{1-\delta}$（CS） | **假设**（观察 O4） |
| 顶层块 | $DK\asymp N$ 时 $S_q=\mu(N-q)$、$c_q=-\mu(q)\ln q$ ⇒ 该块同义反复 = 原题 | 观察/记录 |
| A47 | (H2) 对角/非对角：对角 $D(Q)$、非对角 $\approx-1.6N$（负，同阶）⇒ 对角不主导 | 死点记录（已更正） |
| A48 | MRT 型两点相关在 AP 模 $q\le N^{o(1)}$；需要 $N^{1/2}$：缺口 $N^{1/2-o(1)}$ | 死点记录 |
| O4 | $T(N)=\sum_{q\le N}|S_q|^2\approx0.324\,N\ln N$；$T/N$ = 3.95, 4.01, 4.16, 4.47（$N=10^5$–$10^6$） | **NUMERICAL**（持久化） |

---

## 14. 2027-01-01（第二十一/二十二轮，一小时的 (B) 攻击）

| 条目 | 内容 | 状态 |
|---|---|---|
| O6 / DISTANCE §6 | (H2) 强于 GRH；CBG 不含单 $S_q$ 控制；条件链强弱排序（B 最弱） | 登记 |
| O6 | Hooley 1975: $\sum_{q\le Q}\sum_a|M(x;q,a)|^2=\frac6{\pi^2}xQ+O(x^2L^{-A})$；数值核对 $0.945$ | **CITED + NUMERICAL** |
| O8 | Grimmelt–Teräväinen 2022 Thm 1.3：$\mu$ 的 level $3/5$ 对 triply well-factorable 权（$a$ 固定） | **CITED** |
| O9 | 残类 $|a|\asymp x$ 均匀性：BFI 只固定 $a$；$\Lambda$ 版最好 $153/256$（Lichtman）；障碍 $2/3$ | **CITED** |
| A49/A50 | (H2) 非对角 = 四参数平均两点型；固定型 Chowla 逐项可用但 $\sum_{k,l}=N^2/Q$ 发散 | 死点记录 |
| A51 | GT 3/5 套 (B) 的条件：$c_q$ triply well-factorable（$\Lambda=\mu\ln$ 或可）、$a=N$、$d^->P$ —— 待核，不当作已得 | 待核 |
| 数据 | $T(N)$ 到 $7\cdot10^6$；h1 到 $1.5\cdot10^7$；$\lambda$ 对照 | **NUMERICAL** |
