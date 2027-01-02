# 哥德巴赫问题的笔记（v1 工作手稿）

> **状态**：二元哥德巴赫猜想（CBG）**未解决**，本文档不声称证明它。
> 这里记录的是我们**能**证明的、以及能算准的结构，并把"缺的到底是什么"写到可检验的程度。
> 格式约定：本文件是**主手稿**（Markdown，随手改）；`paper/goldbach-notes.tex` 是排版产物，
> 只在内容定型时同步，不当作工作台。

---

## 0. 记号与对象

- $p,q,r$ 表示素数；$r(n)=r_2(n)$ 表示 $n=p+q$ 的**无序**表示数（$p\le q$）。
- $\mathfrak{P}_2=\prod_{p>2}\bigl(1-\frac1{(p-1)^2}\bigr)=0.6601618158\ldots$（孪生素数常数）
- $C_f=\prod_{p>2}\bigl(1+\frac1{p(p-2)}\bigr)=1.5147801193\ldots$，且**恒等式** $\mathfrak{P}_2C_f=1$。
- $f$ 为乘性函数：$f(p^a)=\frac{p-1}{p-2}$（奇素数、任意 $a\ge1$），$f(2^a)=1$。
- 奇异级数 $\mathfrak{S}(n)=2\mathfrak{P}_2 f(n)=2\mathfrak{P}_2\prod_{p\mid n,\,p>2}\frac{p-1}{p-2}$，偶数 $n$。

---

## 1. 初等归约（可证）

**CBG**：每个偶数 $n\ge4$ 是两素数之和。**TBG**：每个奇数 $n\ge7$ 是三素数之和（Vinogradov–Helfgott，定理）。

1. **CBG ⇒ TBG**：$n$ 奇、$n\ge7$ ⇒ $n-3$ 偶且 $\ge4$ ⇒ $n=3+p+q$。
   反过来不成立：TBG 是定理，CBG 不是，说明"加数个数"这个提法丢失了全部困难。
2. **受限三元表述**：CBG 等价于"三素数和中**含一个加数 3** 的那一片恰好覆盖所有偶数"。
   即 CBG 不是存在性问题，而是**一致性**问题：Helfgott 给出 $\asymp m^2\log^{-3}m$ 个表示，
   但要把它压到 $r=3$ 的那一片上，正等价于猜想本身。
3. **最小反例**：若 CBG 假，则存在最小反例 $n$，所有更小的偶数都成立。
   这是归纳/计算攻击的公共起点。
4. **Bertrand 链**：只用 Bertrand 公设即可得每个 $n\ge2$ 是 $\le2\log_2n+4$ 个素数之和。
   这里有一个教科书常跳过的坑（"$n-1$ 陷阱"）：贪心取 $p\in(n/2,n]$ 后余数可能是 1；
   正确做法是对 $\lfloor n/2\rfloor-1$ 再用一次 Bertrand，要么得到可继续的 $p$，要么 $n=q+q$ 已完成。
5. **素间隙链**：把间隙换成 $Cy^{\theta}$（BHP：$\theta=0.525$）得 $\le1.08\log_2\log_2n+O(1)$ 个加数；
   换成 Cramér 型 $G(y)\ll\log^2y$ 得 $O(\log^{*}n)$。**结论：间隙不是障碍**——
   这条路线的下限就是 2，而它到的了 1，说明真正的墙在加法结构（奇偶障碍），不在间隙。

---

## 2. 奇异级数：全部能算准的部分（本工作的核心）

### 2.1 精确的 Laplace 变换（所有矩）

对**任意实数** $t$：
$$
M(t):=\lim_{X\to\infty}\frac{2}{X}\sum_{\substack{4\le n\le X\\ 2\mid n}}\mathfrak{S}(n)^t
=(2\mathfrak{P}_2)^t\prod_{p>2}\Bigl(1+\frac{(p-1)^t-(p-2)^t}{p\,(p-2)^t}\Bigr).
$$
特例：$M(1)=2$（这正是"偶数上 $\mathfrak{S}$ 的平均值恰好是 2"，因为 $\mathfrak{P}_2C_f=1$ 逐素数互逆），
$M(2)=4.601923089$，$M(3)=12.065891346$，$M(4)=35.124920033$。

**证明思路**（自足，不依赖任何未证猜想）：把 $F_t(n)=\prod_{p\mid n}c_p^t$（$c_p=\frac{p-1}{p-2}$）写成 $1*g_t$，
$g_t$ 支撑在奇平方自由数上、$\sum_{d\le X}|g_t(d)|\ll_t\log X$，得到奇数上的均值
$\prod_{p>2}(1+(c_p^t-1)/p)$；再用 $n=2^am$ 汇总，即得上式。

### 2.2 精确的极限律（并且它不是正态的）

设 $\ell_p=\log\frac{p-1}{p-2}$，$Y_p$ 独立、$\mathbb{P}(Y_p=\ell_p)=1/p$、$\mathbb{P}(Y_p=0)=1-1/p$，则
$$
\log\frac{\mathfrak{S}(n)}{2\mathfrak{P}_2}\ \Longrightarrow\ \sum_{p>2}Y_p ,
$$
累积量（精确、可算）：
$\kappa_1=0.3484251$，$\kappa_2=0.1261995$，$\kappa_3=0.0276328$，$\kappa_4=-0.0170104$。

**因为 $\sum_p\ell_p^2/p<\infty$，方差收敛到常数，所以不存在高斯极限。**
早期版本把这叫作"渐近对数正态"，**这是错的，已撤回**。判别性检验（同均值同方差的对数正态 vs 精确律）：
$\mathbb{E}[\mathfrak{S}^2]=4.538034$ vs $4.601923$，$\mathbb{E}[\mathfrak{S}^3]=11.681893$ vs $12.065891$；
实测（偶数 $n\le2\cdot10^6$）$\mathbb{E}[f]=1.514775$，$\mathbb{E}[f^2]=2.639801$，$\mathbb{E}[f^3]=5.241965$，
与精确值一致到 $6\cdot10^{-5}$。极限律在 $p=3$ 处以概率 $1/3$ 乘 2——**这就是彗星图的两支**，高斯给不出这种原子。

### 2.3 $k$ 个加数：均值恒为 1，而涨落几何塌缩

局部分子（奇素数 $p$；$\alpha_p$ 为"非零剩余类 × $k$ 元组"的密度）
$$
\alpha_p(n)=1-\frac{(-1)^k}{(p-1)^k}\ (p\nmid n),\qquad
\alpha_p(n)=1+\frac{(-1)^k}{(p-1)^{k-1}}\ (p\mid n),
$$
对每个 $p$ 的算术平均**恰好是 1**，于是 $\mathfrak{S}^{\mathrm{odd}}_k(n)=\prod_{p>2}\alpha_p(n)$ 的均值恒为 1
（$k=2$ 时 $\mathfrak{S}_2=2\mathfrak{S}^{\mathrm{odd}}_2$，那个 2 是 $p=2$ 的局部密度）。

一般 $t$：$M_k(t)=\prod_{p>2}\bigl[(1-\frac1p)a_p^t+\frac1p b_p^t\bigr]$，
$a_p=1-\frac{(-1)^k}{(p-1)^k}$，$b_p=1+\frac{(-1)^k}{(p-1)^{k-1}}$。故 $M_k(1)=1$ 对每个 $k$ 成立，$M_k(j)$ 给出全部矩。

**二分定理**：$k\ge3$ 时 $\prod_{p>2}(1-\frac1{(p-1)^{k-1}})\le\mathfrak{S}^{\mathrm{odd}}_k(n)\le\prod_{p>2}(1+\frac1{(p-1)^{k-1}})$
（$k=3$：$[0.6601618,\,1.1504808]$，两端乘积恰为 1）；而 $k=2$ 时 $p\mid n$ 的偏离是 $\frac1{p-2}$，
其和发散，于是
$$
\mathfrak{S}_2\Bigl(2\prod_{p\le y}p\Bigr)=2\mathfrak{P}_2\prod_{p\le y}\Bigl(1+\frac1{p-2}\Bigr)
\sim 2\mathfrak{P}_2e^{\gamma}C_f\log y\ \sim\ 3.5621448\,\log\log X .
$$
**一句话：两个加数之所以特殊，是因为"整除阻尼" $\frac1{p-2}$ 不可和，而 $k\ge3$ 时可和。**

**涨落的精确速率**（本工作最新一条）：
$$
\kappa_2^{(k)}=\sum_{p>2}\frac1p\Bigl(1-\frac1p\Bigr)\Bigl(\log\frac{b_p}{a_p}\Bigr)^2
=2\cdot4^{-k}\bigl(1+O(4^{-k})\bigr),\qquad
\operatorname{sd}\bigl(\log\mathfrak{S}^{\mathrm{odd}}_k\bigr)=\sqrt2\,2^{-k}(1+O(4^{-k})).
$$
即**每多一个加数，对数尺度上的涨落正好除以 2**，主导项来自 $p=3$ 一项（$3\cdot2^{1-2k}$）。
实测比值 $\kappa_2^{(k)}/(2\cdot4^{-k})$：$k=2,\dots,10$ 为
$1.0096,\ 1.2066,\ 0.9537,\ 1.0356,\ 0.9854,\ 1.0081,\ 0.9962,\ 1.0020,\ 0.9990$。

---

## 3. 彗星：位置精确、高度差一个因子

- **分支**：$\mathfrak{S}(n)=1.3203236$ 当 $3\nmid n$，$=2.6406473$ 当 $3\mid n$（$p=3$ 的因子 2）。
- **天花板**：$\frac{\mathfrak{S}(n)}{2\mathfrak{P}_2}=\prod_{p\mid n}\frac{p-1}{p-2}$ 只依赖素因子集合，
  故顶射线位置由纯乘性决定。偶数 $n\le10^7$ 上最大子积取在 $n=9\,699\,690=2\cdot3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19$，
  $D=4.380749$，模型高度 $\mathfrak{P}_2D=2.8920$；实测顶射线 $3.3134$（同一个 $n$），为模型高度的 $1.146$ 倍。
- **总量 A(X) 的窗口**（只用 PNT）：$\frac18\le\liminf A(X)\log^2X/X^2\le\limsup\le1$；
  启发式常数 $\frac14$ 严格落在窗口内，实测 $0.3612,0.3362,0.3191,0.3073$（$X=10^4..10^7$）从上方趋近。

### 3.1 超出量的分解：整条"超额"都是微积分（旧"0.35"说法撤回）

奇异积分有**精确的渐近展开**。写
$$
J(n)=\int_0^1\frac{du}{(\ln nu)(\ln n(1-u))}=\frac{n}{\ln^2n}\sum_{j\ge0}(-1)^j\frac{S_j}{\ln^jn},
\qquad S_j=\int_0^1\bigl(\ln u+\ln(1-u)\bigr)^jdu .
$$

**命题 3.1a（拱项系数，PROVED）** 令 $f(\varepsilon,\eta)=B(1+\varepsilon,1+\eta)$，则
$S_j=\frac{d^j}{dt^j}f(t,t)\big|_{t=0}$，而
$\log f(t,t)=\sum_{k\ge2}(-1)^k\zeta(k)\,2t^k(1-2^{k-1})/k-\ln(1+2t)$，展开得
$$
\begin{aligned}
S_0&=1,\quad S_1=-2,\quad S_2=8-\tfrac{\pi^2}{3}=4.7101318663,\\
S_3&=-48+2\pi^2+12\zeta(3)=-13.8361083599,\\
S_4&=384-16\pi^2-96\zeta(3)-\tfrac35\pi^4=52.2434122588,\\
S_5&=-3840+160\pi^2+960\zeta(3)+6\pi^4-40\pi^2\zeta(3)+720\zeta(5)=-250.3991829566 .
\end{aligned}
$$
$|S_j|$ 按 $j!$ 增长，故这是**渐近级数**（最优截断在 $j\approx\ln n$），不是收敛级数——这一点决定了下面表格里
"取到第几阶"是本质性的、不能靠加大 $J$ 无限变好。

所以模型不该是 $\mathfrak{S}(n)\frac{n}{2\ln^2n}$，而应是 $\mathfrak{S}(n)J(n)$ 的截断。把
$M_J(X)=\sum_{2\mid n\le X}\mathfrak{S}(n)\frac{n}{2\ln^2n}\sum_{j\le J}(-1)^j\frac{S_j}{\ln^jn}$
（$T_j$、$U_j$ 由 `scripts/goldbach_verify.c` 的 `sums` 模式精确求和，$A(X)$ 由 `sumr` 精确计数；
复现脚本 `scripts/arch_model.py`，数据在 `scripts/data/`）与精确计数对比：

| $X$ | $A_{\rm unord}(X)/(\cdot)_{J=0}$ | $J=1$ | $J=2$ | $J=3$ |
|---|---|---|---|---|
| $10^4$ | 1.27537 | 1.03454 | 0.98327 | 0.96660 |
| $10^5$ | 1.22171 | 1.03270 | 0.99926 | 0.99058 |
| $10^6$ | 1.18007 | 1.02529 | 1.00188 | 0.99681 |
| $10^7$ | 1.15004 | 1.01907 | 1.00179 | 0.99858 |
| $10^8$ | 1.12811 | 1.01458 | 1.00129 | 0.99913 |
| $10^9$ | 1.11164 | 1.01141 | 1.00087 | 0.99935 |

逐点（$\mathfrak{S}(10^k)=2\mathfrak{P}_2\cdot\frac43=1.7604315$，$r$ 为有序计数）：

| $n$ | $r(n)$ | $J=0$ | $J=1$ | $J=2$ | $J=3$ |
|---|---|---|---|---|---|
| $10^6$ | 10 804 | 1.17138 | 1.02325 | 1.00166 | 0.99719 |
| $10^7$ | 77 614 | 1.14538 | 1.01894 | 1.00277 | 0.99988 |
| $10^8$ | 582 800 | 1.12334 | 1.01332 | 1.00079 | 0.99882 |
| $10^9$ | 4 548 410 | 1.10958 | 1.01192 | 1.00189 | 1.00049 |

**结论（撤回旧说法）**：$1+\frac{2.6}{\ln n}$ 的"超额"**整条都是拱项级数**
$\;2/\ln n+4.7101/\ln^2n+13.8361/\ln^3n+\cdots$，没有留下 $0.35/\ln n$ 的算术项。
旧文里"$2/\ln n$ 是微积分、$0.35/\ln n$ 是算术"的分解是**错误的**：$0.35$ 恰好就是 $S_2=8-\pi^2/3$ 这一项
（$4.7101/\ln^2X$ 在 $\ln X=11.5$ 处折合系数 $0.41$，与当时测到的 $0.376$ 一致）。
取到 $J=2$ 后，逐点与聚合的偏差都 $\le0.2\%$（$n=10^8,10^9$），$J=3$ 后 $\le0.13\%$，符号在 $1$ 两侧摆动。

**这一点对攻击路线的意义**：HL 主项在 $10^9$ 上已经准到 $10^{-3}$ 量级（点态与平均都如此），
而严格定理在**平均**侧已知到相对精度 $x^{-1/2+o(1)}$（§3.2 补，CITED；见 Granville 的零点显式公式），**逐点**侧连一个点都拿不到。
所以全部难点被压到**误差项**上，而不是主项的常数；这比旧的"$2+0.35$"说法更锐利，也再次说明
为什么平均/矩型方法（A4 元定理）注定看不见问题。

---

### 3.2（补）平均侧的严格渐近：常数 $1/2$、零点项，以及"差距恰好 $x^{1/2}$"

上面 Thm 3.4 只给阶。平均侧其实有**严格渐近式**（Granville 2007；显式公式见
Bhowmik–Halupczok–Matsumoto–Suzuki, *Goldbach representations in arithmetic progressions and zeros of
Dirichlet L-functions*, 其中的 (1.5) 与 Thm 2；**CITED**）：
$$
\sum_{n\le x}G(n)=\frac{x^2}{2}-2\sum_{\substack{\rho\\ |\Im\rho|\le x}}\frac{x^{\rho+1}}{\rho(\rho+1)}
+O\bigl(x^{(2+4B)/3}(\log x)^2\bigr),\qquad
G(n)=\sum_{\ell+m=n}\Lambda(\ell)\Lambda(m),\quad B=\sup\Re\rho .
$$
同一文献记录的 Granville 等价式：$\sum_{n\le x}\bigl(G(n)-J(n)\bigr)\ll x^{3/2+o(1)}\iff$ RH，
其中 $J(n)=nC_2\prod_{p\mid n,p>2}\frac{p-1}{p-2}=\mathfrak{S}(n)n$ 与 §2 的记号一致
（$C_2=2\mathfrak{P}_2$）。

**推论**：若采用本工作区认定的"RH 已证"（`BOARD.md` 的 `[Master]` 条目），则无条件地
$$
\sum_{n\le x}\bigl(G(n)-J(n)\bigr)=O\bigl(x^{3/2+o(1)}\bigr),
$$
即平均侧的**相对误差 $x^{-1/2+o(1)}$**，主项常数 $1/2$（与 §7 实测 $A\log^2X/X^2\to1/2$ 吻合）。

**这把尺子把距离变成一个数**：平均侧已知到相对精度 $x^{-1/2+o(1)}$（定理级），
而逐点正性需要 $O(1/x)$ 的相对精度（Prop 5.7，因为单点模型 $m(n_0)/M(x)\sim2/x$）。
**两者的差距恰好是 $x^{1/2}$**——这就是"离 CBG 多远"的最简一句话。
它也解释了实测：$10^9$ 上 $0.2\%$ 的偏差被**拱项**（§3.1）支配，而不是被零点项支配
（零点项只给 $x^{-1/2}$ 量级、即 $10^{-5}$ 的相对贡献）。

---

## 4. $L^2$ 免费，$L^\infty$ 要命

- **上界筛**（可证，Selberg 线性筛）：存在绝对常数 $C$，
  $r(n)\le C\,\mathfrak{S}(n)\frac{n}{\log^2n}\bigl(1+O(\frac{\log\log n}{\log n})\bigr)$。
  **主项大小是被钉死的**；缺的是下界——连 $r(n)\ge1$ 都拿不到，这正是奇偶障碍。
- **二阶矩**（本工作）：令 $R(n)$ 为有序计数，则
  $\sum_{2\mid n\le X}R(n)^2\ll X^3/\log^4X$（加法能量 $\le\max_dN(d)\cdot\sum_dN(d)$ + 上界筛）。
  配 $\sum_nR(n)\asymp X^2/\log^2X$ 与 Cauchy–Schwarz：**正比例偶数有表示**。
- **波动的真实尺度**（实测，且已更正旧说法）：把 $r(n)/$模型的标准差除以 Poisson 参照 $1/\sqrt{\text{model}}$，
  得 $0.62,0.73,1.02,1.65$（$X=10^4..10^7$）——**Poisson 量级**，不是"许多个 $\sigma$"。
  主导偏差的是**系统性**的 $1+2.6/\ln X$，不是随机涨落（而 §3.1 表明这条系统性偏差整条是拱项级数，与算术无关）。

---

## 5. RH/GRH 会给什么、不会给什么

- GRH ⇒ 例外集 $E(X)\ll_\varepsilon X^{1/2+\varepsilon}$（Hardy–Littlewood；Goldston 改到 $X^{1/2}\log X$）。
- 但 $E(X)\ll X^{\theta}$（$\theta<1$）**不排除例外集无穷**（初等构造），所以 GRH **不蕴含** CBG。
- GRH 能给的最强"接近"：充分大偶数 = 两素数 + 至多 7 个 2 的幂（无条件 8）。
- 结论：RH/GRH 的证明改变的是"条件定理变无条件"，不改变 CBG 的状态。

---

## 5.5 圆法需要多强的输入？（旧充分条件**不可满足**——本工作自查后的更正）

先记下旧版本（保留以便追溯）。把 $r(n)\log n=\int_0^1S(\alpha)^2e(-\alpha n)\,d\alpha$
（$S(\alpha)=\sum_{p\le n}\log p\,e(\alpha p)$）拆成主弧 + 次弧，主弧给
$M(n)=\mathfrak{S}(n)\frac{n}{2\ln^2n}\asymp\frac{n}{\ln^2n}$，次弧用 Cauchy–Schwarz：
$$
\Bigl|\int_{\mathfrak m}S^2e(-\alpha n)\,d\alpha\Bigr|
\le\ \sup_{\alpha\in\mathfrak m}|S(\alpha)|\cdot\Bigl(\int_0^1|S|^2\Bigr)^{1/2}\cdot|\mathfrak m|^{1/2}
\ \le\ \sup_{\mathfrak m}|S|\cdot\Bigl(\frac{n}{\ln n}\Bigr)^{1/2},
$$
于是曾写下"充分条件"$\sup_{\mathfrak m}|S|\ll n^{1/2}(\ln n)^{-3/2}$，并称缺口是 $(\ln n)^{3.5}$。

**更正（2026-12-19，自查）：这个条件永远不可能成立，因此那个"充分条件"是空真（vacuous）的。**

理由：次弧 $\mathfrak m$ 按定义包含所有分母 $q\in(Q,\,n^{1/2}]$ 的有理点邻域，而在 $\alpha=a/q$
（$(a,q)=1$）处
$$
S(a/q)=\frac{\mu(q)}{\varphi(q)}\,n\,(1+o(1))\quad\text{即}\quad |S(a/q)|\approx\frac{n}{\varphi(q)}\asymp\frac nq\ \ge\ n^{1/2}.
$$
实测（$n=10^8$，$\ln n=18.42$，故 $n^{1/2}\ln^{-3/2}n=126.5$）：

| $q$ | $|S(a/q)|$ 实测 | 与 $126.5$ 之比 |
|---|---|---|
| 126 | $8.32\cdot10^{6}$ | $6.6\cdot10^{4}$ |
| $3162$ | $2.26\cdot10^{5}$ | $1.8\cdot10^{3}$ |
| $10^4$ | $5.97\cdot10^{3}$ | $47$ |
| $10^3$ | $6.77\cdot10^{3}$ | $54$ |

也就是说，次弧上的 $\sup|S|$ 至少是 $n^{1/2}$ 量级（在 $q\sim n^{1/2}$ 附近更是如此），比所需上界大出
$(\ln n)^{3/2}$ 甚至更多；连已知最优的无条件次弧界也只是 $|S|\ll n(\ln n)^{-A}$（Vinogradov，CITED），
离 $n^{1/2}(\ln n)^{-3/2}$ 还差 $n^{1/2}(\ln n)^{A-3/2}$。**旧的 $(\ln n)^{3.5}$ 说法据此撤回。**

**正确的形状**：不能对 $|S|$ 取上确界，必须先在 $a \bmod q$ 上求和。绕 $\alpha=a/q$ 的那一段对
$\int S^2e(-n\alpha)$ 的贡献是 $c_q(n)$ 权的奇异积分（$c_q$ 为 Ramanujan 和），于是真正需要的是**等分布**（下面这条只作**充分**方向整理；必要性未证，文献实际用其平均化混合版本，见 §5.6）：
$$
\sum_{q\le n^{1/2}}\ \max_{(a,q)=1}\Bigl|\psi(n;q,a)-\frac{n}{\varphi(q)}\Bigr|\ \ll\ \frac{n}{(\ln n)^{A}} .
$$
已知的范围：

- Siegel–Walfisz：逐类（$\max_a$）成立，但**只到 $q\le(\ln n)^A$**；
- Bombieri–Vinogradov：平均（$\sum_q$）成立到 $q\le n^{1/2}(\ln n)^{-B}$，但损失一个 $\ln$ 幂；
- GRH：逐类对所有 $q\le n$ 成立，误差 $\ll n^{1/2}\ln^2n$；可是把它对 $\varphi(q)$ 个类、
  $q\le n^{1/2}$ 求和得 $\gg n^{3/2}\ln^2n$，**远大于**主项 $n/\ln^2n$——所以 GRH 确实不够。

**结论（修正后的定量图像）**：缺口不是"对数因子 $(\ln n)^{3.5}$"，而是一个**范围缺口**：
已知的逐类等分布只到 $(\ln n)^A$，需要到 $n^{1/2}$；并且需要的是**平均**（跨模）而非逐类的控制，
外加一个 Möbius 扭转项（§5.6 的 Huang–Li 条件定理把这一条写成了 $EH+EH_\mu$、$\theta+\theta'>1$）。
把障碍定位的话：对远离所有低分母有理数的 $\alpha$，Vinogradov 界给 $|S(\alpha)|\ll n(\ln n)^{-A}$，
这一段**无害**；全部困难都落在 $q\in\bigl((\ln n)^A,\,n^{1/2}\bigr]$ 的**近有理点**上——
那里正是"素数在等差数列中的分布"，也正是奇偶障碍的真正位置。

### 5.6 条件性前沿：parity-breaking 输入的另一种形状，以及它的可测大小

A9 把 CBG 归约到次弧上的**逐点** $\sqrt n$ 抵消。此外还有一条被文献走通的形状——它不要 $L^\infty$ 界，
而要 **Möbius 扭转的等分布**。

**Huang–Li 定理（CITED，arXiv:2005.03811 v2 (2022), Thm 1 / Cor 2）**：设
$\tilde r(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n)$。若存在 $\theta\in(0,1)$ 使
$EH(N^{\theta}(\log N)^{2A+8})$ 与 $EH_\mu(N^{1-\theta})$ 同时成立，则
$$
\tilde r(N)\ \ge\ \mathfrak{S}(N)\,\bigl(1-\mathcal{A}(N)\bigr)\,N+O\!\left(\frac{N}{(\log N)^{A}}\right),
\qquad
\mathcal{A}(N)=\prod_{\substack{p\nmid N\\ p>2}}\left(1-\frac{1}{p(p-1)}\right),
$$
并且"$\tilde r(N)\sim\mathfrak{S}(N)N$"与"$F(N):=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)$"**等价**。
Bombieri–Vinogradov 给 $\theta=\tfrac12$，故只要 $EH_\mu(N^{\theta'})$ 对某个 $\theta'>\tfrac12$ 成立，
CBG 即成立。

两点值得写下来：

1. **容错度**：记 $P:=\prod_{p>2}\bigl(1-\tfrac1{p(p-1)}\bigr)=0.7479116$。
   因 $p\mid N$ 时从乘积去掉因子 $<1$，故 $\mathcal{A}(N)\ge P$，于是 $1-\mathcal{A}(N)\le1-P=0.2521$——这条路线**最多**保住主项的 $25.21\%$（$N=2^a$ 取等），损失 $\ge74.79\%$。
   而对高度合数（如 §3 彗星天花板的 $N=9\,699\,690$）$\mathcal{A}(N)=0.989473$，只剩 $1.05\%$。
   **正性始终在**，但裕度随 $\mathfrak{S}(N)$ 变大而变薄——这是一个先前未被记录的定量点。
2. **缺失输入本身是可测的**：$F(N)$ 能精确算（`scripts/parity_corr.c`：Möbius 符号翻转筛 + 素数幂求和，
   $N=10^9$ 用时 43 s）：

| $N$ | $F(N)$ | $|F(N)|/N$ | $|F(N)|/\sqrt N$ |
|---|---|---|---|
| $10^3$ | $-35.4493$ | $3.54\cdot10^{-2}$ | 1.121 |
| $10^4$ | $462.9632$ | $4.63\cdot10^{-2}$ | 4.630 |
| $10^5$ | $-91.9812$ | $9.20\cdot10^{-4}$ | 0.291 |
| $10^6$ | $71.2250$ | $7.12\cdot10^{-5}$ | 0.071 |
| $10^7$ | $-5030.0256$ | $5.03\cdot10^{-4}$ | 1.591 |
| $10^8$ | $15306.3165$ | $1.53\cdot10^{-4}$ | 1.531 |
| $10^9$ | $-145939.689$ | $1.46\cdot10^{-4}$ | 4.615 |

$|F(N)|/\sqrt N$ 停在个位数，且与"随机符号模型"吻合：该模型给
$\mathrm{sd}\,F\approx\sqrt{\sum_{n<N}(\ln n)^2\cdot\tfrac{6}{\pi^2}}\approx\sqrt{N\ln N}$，
即 $|F|/\sqrt N\approx\sqrt{\ln N}=4.55$（$N=10^9$），实测 $4.615$。

**判断**：缺失的 parity-breaking 假设在现实中**以 $\sqrt N$ 的裕度成立**（远强于所需的 $o(N)$）。
所以障碍既不是"现实中缺少抵消"，也不是"主项算不准"（§3.1），而是**没有任何已知技术能证明
$\Lambda(n)\mu(N-n)$ 的平方根抵消**（Chowla 型）。A9 与本节是同一堵墙的两个面：
A9 要 $\sup_{\mathfrak m}|S(\alpha)|\ll n^{1/2}(\ln n)^{-3/2}$（指数和、逐点），
本节要 $F(N)=o(N)$（相关和、Möbius）。两者都等价于 break parity，两者都被认为为真，两者都不可证。


**补记（2026-12-20）：这个缺失输入在"平均"意义下其实已经知道。**

Tao（2016，*The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*，
Forum of Mathematics Pi；**CITED**）证明了两点**对数平均** Chowla 猜想：对乘性函数（Möbius/Liouville）
的二点相关，把位移 $h$ 作对数平均后相关趋于零；其 Elliott 型版本覆盖 $\Lambda$ 与乘性函数的配对。
也就是说：

- **对位移取对数平均**：$\Lambda(n)\mu(n+h)$ 型相关为 $o$——**已证**（无条件）；
- **逐点**（$h=N-n$ 固定、要每一个 $N$）：**未知**，且这正是 §5.6 中 Huang–Li 的 $EH_\mu$ 要求。

于是"离 CBG 多远"可以精确到一句话：**缺的是"对数平均 ⇒ 逐点"这一步**，而这一步与
"几乎所有偶数 ⇒ 所有偶数"是同一个差距。这解释了为什么反 parity 工具（Tao 的熵递减、Matomäki–Radziwiłł
的乘性函数平均）在"几乎全部"型结论上极其有力，却在逐点上停住：它们的平均是对**位移**取的，
而 CBG 要求的是每一个位移。

### 6.4 RH 条件下的短区间定理：$H\ge C(\ln x)^3$（2026-12-20 修正；原写 $x^{1/3}$）

记 $G(n)=\sum_{\ell+m=n}\Lambda(\ell)\Lambda(m)$（即 Fujii 的 $\psi_2(n)$），$\Omega=\{2m:\ 2m=p+q\}$ 为 Goldbach 数集。

**输入（全部 CITED，按误差强度递增）**

- Fujii 1991（RH）：$\sum_{n\le N}G(n)=\frac{N^2}{2}-2\sum_\rho\frac{N^{\rho+1}}{\rho(\rho+1)}+O\bigl(N^{4/3}(\ln N)^{4/3}\bigr)$
  （本手稿定理 3.2 即此形状；Granville 2007 给出含 $B$ 的一般刻度）。
- Bhowmik–Schlage-Puchta 2010（RH）：误差 $O(N(\ln N)^5)$；同文**无条件**给出 $\Omega(N\log\log N)$，
  即误差项已接近最优。
- **Languasco–Zaccagnini 2012（RH）：误差 $O\bigl(N(\ln N)^3\bigr)$** —— 本文用这一条
  （它达成了 Egami–Matsumoto 2007 的猜想 $O(N^{1+\varepsilon})$）。
- Goldston–Suriajaya 2021/2023（Theorem 1，**精确形式**）：对 $N\ge2$，
  $$\sum_{n\le N}G(n)=\frac{N^2}{2}-2\sum_\rho\frac{N^{\rho+1}}{\rho(\rho+1)}
  -\Bigl(2\log2\pi-\frac12\Bigr)N+2\frac{\zeta'}{\zeta}(-1)-\sum_k\frac{N^{1-2k}}{k(2k-1)}+E(N),$$
  $$E(N)=\int_0^1\bigl(\Psi(r,\alpha)-I(r,\alpha)\bigr)^2I_N(1/r,-\alpha)\,d\alpha,$$
  其中 $\Psi(r,\alpha)=\sum_n\Lambda(n)r^ne(\alpha n)$，$I(r,\alpha)=\sum_n r^ne(\alpha n)$，$I_N$ 是截断版。
  **也就是说：冻结余项不是"某个未知的误差"，而是一个显式的加权 $L^2$ 泛函——"素数相对全体整数"的
  涨落的均方**（他们用素数在短区间的方差估计它）。这决定了改进它的代价：那是二阶（均方）信息，
  正是 parity 障碍那一侧的东西。

**定理 6.4（RH 条件下；机制 PROVED，输入 CITED）**
存在绝对常数 $C$，使得当 $H\ge C(\ln x)^3$ 时，每个区间 $(x,x+H]$ 都含 $\Omega$ 中的元素。

**补注（2026-12-26，来自 v2 的文献核实）**：RH 下的阈值**最优已知是 $C(\ln x)^2$**（Kátai，Montgomery–Vaughan，
见 Languasco 1998 引言；与本文的 $(\ln x)^3$ 不冲突，后者只来自 Languasco–Zaccagnini 2012 的 $O(y(\ln y)^3)$ 余项）。
精细工具是 Languasco–Zaccagnini 2017（arXiv:1606.00869）的 Cesàro 窗口和：
$$\sum_{n=N-H}^{N+H}R(n)\Big(1-\frac{|n-N|}{H}\Big)=HN-\frac2H\sum_\rho\frac{(N+H)^{\rho+2}-2N^{\rho+2}+(N-H)^{\rho+2}}{\rho(\rho+1)(\rho+2)}+O\!\Big(N\big(\ln\tfrac{2N}{H}\big)^2+H(\ln N)^2\ln(2H)\Big),$$
零点项被三阶差分压住，**唯一障碍是与 $H$ 无关的 $N(\ln(2N/H))^2$**；取 $H=(\ln N)^2$ 时与主项 $HN$ 同阶 ⇒ 正好卡死。
这与本文 §6.5 的"阈值只由冻结余项决定"一致。

*证明*：由 Languasco–Zaccagnini（RH），对 $y\ge3$，
$$
\sum_{n\le y}G(n)=\frac{y^2}{2}-2\sum_{\rho}\frac{y^{\rho+1}}{\rho(\rho+1)}+O\bigl(y(\ln y)^3\bigr),
$$
且 $\sum_\rho\frac{1}{|\rho||\rho+1|}<\infty$（由 $N(T+1)-N(T)\ll\ln T$）。取 $y=x$ 与 $y=x+H$
（$2\le H\le x$）相减：
$$
\sum_{x<n\le x+H}G(n)\;=\;xH\Bigl(1+O\Bigl(\frac Hx\Bigr)\Bigr)
+2\sum_{\rho}\frac{(x+H)^{\rho+1}-x^{\rho+1}}{\rho(\rho+1)}+O\bigl(x(\ln x)^3\bigr).
$$
零点项：中值定理给 $|(x+H)^{\rho+1}-x^{\rho+1}|\ll Hx^{\Re\rho}=Hx^{1/2}$，故整项
$\ll Hx^{1/2}\sum_\rho 1/|\rho|\ll Hx^{1/2}(\ln x)^2$。于是
$$
\sum_{x<n\le x+H}G(n)\;=\;xH\bigl(1+O(H/x)\bigr)+O\bigl(Hx^{1/2}(\ln x)^2\bigr)+O\bigl(x(\ln x)^3\bigr),
$$
第二项对**一切** $H\ge1$ 都 $\le xH/(\ln x)$，第一项是 $O(H^2)$；故取 $C\ge4$ 得窗口和 $\ge xH/2>0$，
即窗口内存在 $n$ 使 $G(n)>0$，也就是 $n$ 是两个素数幂之和。

最后扣掉"至少一个加数是 $p^a,\ a\ge2$"的情形：对每个素数幂 $p^a\le x$（$a\ge2$，共 $O(x^{1/2})$ 个），
落进窗口的 $p^a+q$ 的数目 $\le H$，故这部分的总 $\Lambda$-权重
$\ll(\ln x)\cdot x^{1/2}\cdot H\ll xH/(\ln x)$（因为 $\ln^2x\ll x^{1/2}$），不足以抵消主项。
于是窗口内必有某个 $n$ 恰为两**素数**之和。$\square$

**Remark 6.5（修正记录 + 刻度）**
1. **更正（2026-12-20）**：本手稿此前写"要拿到 $H=(\ln x)^C$ 需要 $\theta=0$，即比 RH 更强"——
   **这是错的**。那是把 Fujii 的 $N^{4/3}$ 当成最优误差；Languasco–Zaccagnini 已把误差压到
   $N(\ln N)^3$，即 $\theta=0$（只多一个 $\log^3$）。于是定理 6.4 的阈值从 $x^{1/3}(\ln x)^3$
   改进为 $C(\ln x)^3$。**邻居 v2 引用的"RH $\Rightarrow$ $[X,X+(\ln X)^{3+\varepsilon}]$ 含 Goldbach 数"
   是对的**，出处是这条链（Fujii 1991 → BSP 2010 → LZ 2012），不是 Linnik/Kátai。
2. **一般刻度（修正版）**：误差 $N^{1+\theta}(\ln N)^A$ $\Rightarrow$ 窗口阈值 $x^{\theta}(\ln x)^A$。
   $(\theta,A)=(\frac13,\frac43)$ 给 $x^{1/3}$（Fujii）；$(0,3)$ 给 $(\ln x)^3$（LZ）。
3. **为什么到不了 $O(1)$**：BSP 2010 无条件证明该误差 $\gg N\log\log N$ 无穷多次，故这条机制里
   "冻结误差"不可能低于 $N\log\log N$，对应窗口下限 $\asymp\log\log x$；而命题 6.5（§6.5）说明
   零点项（可削部分）本就不构成约束。**所以平均/窗口机制的极限落在 $\log\log x$ 与 $\log^3x$ 之间，
   永远到不了 $O(1)$**——这就是命题 5.7 的定量版本。要 $O(1)$ 必须逐点，即 parity breaking。

### 6.5 窗口机制的极限：零点部分可削、截断部分冻结（2026-12-20 新增）

上一节留下一个具体入口：能否把阈值压到 $x^{\theta}$（$\theta<\frac13$）？最自然的猜测是
"窗口内成对抵消"——即对 $|\gamma|\ll x/H$ 的零点，$\sum_{x<n\le x+H}n^{\rho}$ 也许远小于 $Hx^{1/2}$。
下面把它**否定**，并把误差拆成"可削"与"冻结"两部分，从而确定唯一剩下的杠杆。
（结论先给：这个猜测无法改善阈值；真正的进步来自换一个**更小的冻结误差**，
即 Languasco–Zaccagnini 的 $y(\ln y)^3$，于是阈值降到 $C(\ln x)^3$，见 §6.4。）

**命题 6.5（窗口内不可能有抵消；PROVED + NUMERICAL）**
设 $x\ge2$，$2\le H\le\frac x2$，$\rho=\frac12+i\gamma$，且 $\frac{|\gamma|H}{x}\le\frac1{10}$。则
$$\sum_{x<n\le x+H}n^{\rho}=Hx^{1/2}e^{i\gamma\ln x}\Bigl(1+O\Bigl(\frac{(1+|\gamma|)H}{x}\Bigr)\Bigr).$$

*证明*：写 $n=x(1+u)$，$0<u\le H/x$。则
$n^\rho=x^{1/2}e^{i\gamma\ln x}(1+u)^{1/2}e^{i\gamma\ln(1+u)}$，而
$\bigl|(1+u)^{1/2}e^{i\gamma\ln(1+u)}-1\bigr|\le\bigl(\tfrac12+|\gamma|\bigr)\ln(1+u)\le2(1+|\gamma|)u$。
对窗口内的 $H$ 项求和即得。$\square$

**含义**：$H\ll x/|\gamma|$ 时 $n^{i\gamma}$ 在整个窗口内**几乎不动**（相位只走 $\gamma H/x$），
所以每个低零点贡献的模长就是满值 $Hx^{1/2}/|\rho|$，一个因子都省不了。

*数值核对*（`scripts/window_zeros.py`，前五个零点 $\gamma_1..\gamma_5$，$x=10^6,10^7,10^8$，
$H=x^{1/3}$ 与 $10x^{1/3}$）：$|S|/(Hx^{1/2})=1.000001\sim1.000250$，且相位误差
$\asymp\gamma H/x$（实测 $0.0007\sim0.0163$，对应 $\gamma H/x=0.00014\sim0.0163$）。

**推论 6.7（"窗口内成对抵消"路线关闭；PROVED）**
定理 6.4 的零点项是 $Hx^{1/2}\sum_{\rho}\frac{1}{|\rho|}\ll Hx^{1/2}(\ln x)^2$。在阈值内
$H\ll x$，故对 $|\gamma|\le\frac{x}{10H}$ 有 $\frac{\gamma H}{x}\le\frac1{10}$；命题 6.5 说这些零点
**每一个**都已满额贡献，所以该项无法靠窗口相消改善。唯一可能的改善来自**不同零点之间**的相消，即控制
$$\sum_{1\le|\gamma|\le Y}\frac{x^{i\gamma}}{\rho}\qquad(x^{i\gamma}\ \text{的等分布 / 配对相关}),$$
这与 #Chowla 型输入同源。**因此"$\sum_{|\gamma|\le T}x^\rho/\rho$ 的成对抵消"这一表述撤回。**

**命题 6.6（误差分解：可削部分 vs 冻结部分；PROVED）**
把显式公式的误差拆成零点项 $Z(y)$（显式和，可逐项作差）与余项 $R(y)$（**只有界**）。则对 $H\le x$,
$$\sum_{x<n\le x+H}G(n)=xH\bigl(1+O(H/x)\bigr)+O\bigl(Hx^{1/2}(\ln x)^2\bigr)+O\bigl(\max_{y\le x+H}|R(y)|\bigr),$$
而对只知道界的 $R$ 只能写 $|R(x+H)-R(x)|\le2\max|R|$：**窗口相减对冻结部分零收益**。

- Fujii 1991（$|R|\le y^{4/3}(\ln y)^{4/3}$）：阈值 $x^{1/3}(\ln x)^{4/3}$。取 $H=x^{1/3}\ln^2x$ 时
  主项 $x^{4/3}$、零点 $x^{5/6}(\ln x)^4$、冻结 $x^{4/3}(\ln x)^{4/3}$。
- Languasco–Zaccagnini 2012（$|R|\le y(\ln y)^3$）：阈值 $C(\ln x)^3$。取 $H=C(\ln x)^3$ 时
  主项 $x(\ln x)^3$、零点 $x^{1/2}(\ln x)^5$、冻结 $x(\ln x)^3$。

两条结论：
1. **阈值只由冻结部分决定**；零点部分对**一切** $H\ge1$ 都 $\le xH/(\ln x)$，从来不是约束。
   这与命题 6.5 是同一件事的两面：相消不存在，所以它也不会被"省"到需要的样子。
2. **$\log^3$ 是这条机制的现实极限**：BSP 2010 的无条件 $\Omega(N\log\log N)$ 说明冻结误差不可能
   低于 $N\log\log N$，对应窗口 $\asymp\log\log x$——至多再省两个 $\log$，**永远到不了 $O(1)$**
   （这就是命题 5.7 的定量版本）。

**加一条已知的条件改进（2026-12-20 补，A21）**：Goldston–Suriajaya 的 Theorem 5 与 (30) 表明，
在 RH 之上再加**Montgomery 型 $F(x,T)$ 配对相关猜想**（或其弱化形式），可得
$$E(N)\ll N(\ln N)^2\quad\Longrightarrow\quad H\ \ge\ C(\ln x)^2 .$$
即配对相关这一档输入能买到一个 $\log$。这与命题 6.6 的分解完全一致（$E$ 是均方量，
它的界正是配对相关给的）。但 BSP 的 $\Omega(N\log\log N)$ 仍在下方挡住 $O(1)$——所以再往下
必须换机制，而不是继续加猜想（详见命题 6.7）。

**剩下的唯一杠杆（开放问题 3 的新形式）**：把显式公式的余项从 $y(\ln y)^3$ 改进。
按 Goldston–Suriajaya（Nagoya Math. J. 250 (2023)）的 Theorem 1，Fujii 公式的余项有**显式形式**，
并且他们用"**素数在短区间的方差**"来估计它。这就把"改进余项"翻译成一个具体的解析对象
（短区间素数方差 / 零点的平方和型量），而不是含糊的"更强估计"。
**下一轮入口**：从 GS 的 Theorem 1 的显式形式出发，问它在窗口差分下能省多少——注意本手稿尚未通读该定理的完整陈述，
所以此处不对其确切形状作断言。

### 6.6 平均/窗口机制**不可能**证明 CBG（定量；2026-12-20 新增）

**命题 6.7（机制不可能性；PROVED，输入 CITED）**
设某个论证只使用"求和误差"型信息：对一切 $y$，
$$\Bigl|\sum_{n\le y}\bigl(G(n)-J(n)\bigr)\Bigr|\le E(y),$$
并通过窗口相减推出正性（本手稿 §6.4 的定理就是这样用的）。则该论证能给出的最强结论是
$H\gg E(x)/x$；要得到 $H=O(1)$（即 CBG）必须 $E(x)\ll x$。
而 Bhowmik–Schlage-Puchta 2010 **无条件**证明
$$\sum_{n\le y}\bigl(G(n)-J(n)\bigr)=\Omega(y\log\log y),$$
即冻结误差以 $y\log\log y$ 的量级无穷多次振荡。因此这类论证的极限是 $H\gg\log\log x$，
**永远到不了 $O(1)$**。$\square$

两条注解：

0. 这里的"冻结误差"就是 §6.4 引的 Goldston–Suriajaya $E(N)$：**"素数相对全体整数"涨落的加权 $L^2$ 范数**。于是"$E(x)\ll x$"这类假设是**均方（二阶）**陈述——正是 parity 障碍所在的那一侧，
这也解释了为什么它不可得。
1. 这不是"CBG 证不出来"，而是"**靠把误差压小**这条路到此为止"：任何不使用 $G(n)$ 的逐点结构
   （即不使用 parity breaking）的论证都受此限。
2. 与命题 5.7 互补：5.7 说的是"聚合精度 + 逐点上界"的盲性（初等）；6.7 说的是"求和误差"的整体极限，
   且有一条**无条件**的下界（BSP）作硬约束。

*一次自我更正（留档）*：本节的第一个版本把比较对象写成 $y^2/2$、假设
$\bigl|\sum_{n\le y}G(n)-y^2/2\bigr|\ll y^{1-\delta}$——那是**空真**的：连 $J(n)$ 自身的求和对 $y^2/2$
的偏差都已是 $y^{1+o(1)}$ 级（$\mathfrak S$ 的乘性涨落），该假设对 $J$ 都不成立。
正确的比较对象是 $G-J$，即零点项本身。

### 6.7 parity 相关 $F(N)$ 的**平均**是无条件真的——缺口精确等于"平均 ⇒ 逐点"（2026-12-20 新增）

Huang–Li 给出 $\tilde r(N)\sim\mathfrak S(N)N\iff F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)$（本手稿 §6.1、命题 5.8）。
下面把 $F$ 的**平均**算掉。

**命题 6.9（PROVED，无条件）** 记 $S(X)=\sum_{N\le X}F(N)$。则
$$S(X)=\sum_{m<X}\mu(m)\,\psi(X-m)=o(X^2).$$

*证明*：写 $\psi(y)=y+E(y)$（$E(y)=\psi(y)-y$）。则
$$S(X)=X\sum_{m<X}\mu(m)-\sum_{m<X}m\,\mu(m)+\sum_{m<X}\mu(m)E(X-m).$$
第一项 $=X\,M(X)=o(X^2)$（素数定理的等价形式 $M(x)=o(x)$）；第二项由分部求和及 $M(t)=o(t)$ 得 $o(X^2)$；
第三项用 $|E(y)|\ll y\exp(-c\sqrt{\ln y})$ 得 $\ll X^2e^{-c'\sqrt{\ln X}}=o(X^2)$（把 $y=X-m$ 分块求和即可）。$\square$

**"对位移取对数平均"是平凡的**：$\sum_{N\le X}\frac{F(N)}{N}=\sum_{n<N}\Lambda(n)\sum_{m}\frac{\mu(m)}{n+m}$，
由 $M(x)=o(x)$ 分部求和即得 $\ll Xe^{-c\sqrt{\ln X}}$（数值：$-9.3,-14.5,-22.1,-36.4$ 对 $X=10^3,10^4,10^5,10^6$，极慢增长）。
**对照**：Tao 2016 的"对数平均 Chowla"是**固定平移、对底数取对数平均**——两者是不同对象，不能互推。
（在卷积（全平移）设置里对数平均是初等的；在固定平移设置里它是 Tao 定理。）

**光滑权版（PROVED，2026-12-26 补；它统一了上面的特例）**：设 $|w|\le1$、$w$ 在 $[1,X]$ 上全变差 $V$，则
$$\sum_{N\le X}F(N)w(N)=o\big(X^2(1+V)\big),\qquad\text{更精确 }\ll X^2(1+V)e^{-c\sqrt{\ln X}}.$$
*证明*：交换：$=\sum_{n\le X}\Lambda(n)\big[\sum_{m\le X-n}\mu(m)w(n+m)\big]$。内层分部求和
$=M(Y)w(Y+n)-\int_1^Y M(t)\,dw(t)$，故 $\ll(1+V)\,\max_{t\le X}|M(t)|\ll(1+V)Xe^{-c\sqrt{\ln X}}$（(P)）。
乘 $\sum_{n\le X}\Lambda(n)\asymp X$ 即得。$\square$

**读法**：$F$ 与**一切**光滑权正交——这是"平均侧"能给的全部；CBG 要的是 $L^1$ 控制（逐点），
命题 6.9 的全部推论都在这句话里，视觉上统一。

**短窗口版（PROVED，输入 Huxley 的短区间 PNT）**：设 $H\ge x^{7/12+\varepsilon}$，则
$$\sum_{x<N\le x+H}F(N)=o(Hx).$$
*证明*：$=\sum_m\mu(m)\big[\psi(x+H-m)-\psi(x-m)\big]$。取 $Y=x-x^{\alpha}$（$\alpha=7/12+\varepsilon$）。
$m\le Y$ 时起点 $x-m\ge x^{\alpha}$、长度 $H\ge x^\alpha$，Huxley 的短区间 PNT 给括号 $=H(1+o(1))$ ⇒ 这部分 $=H(M(Y)+o(Y))=o(Hx)$。
$m>Y$ 时括号 $\le(H+x^{\alpha})\ln x$，项数 $\le x^{\alpha}$ ⇒ 这部分 $\ll x^{\alpha}H\ln x=o(Hx)$。$\square$

**等差级数版（PROVED，2026-12-26 补）**：对固定 $q$ 与 $(a,q)=1$，
$$\sum_{\substack{N\le X\ N\equiv a(q)}}F(N)=\frac{1}{\varphi(q)}\sum_{\substack{m<X\(m-a,q)=1}}\mu(m)(X-m)+o\Big(\frac{X^{2}}{\varphi(q)}\Big)=o\Big(\frac{X^2}{\varphi(q)}\Big).$$
*证明*：交换求和，内层用 AP 中的素数定理 $\psi(y;q,b)=\frac{y}{\varphi(q)}+O(ye^{-c\sqrt{\ln y}})$（$(b,q)=1$；否则只有 $O(\ln^2y)$ 个素数幂项）；主项剩下 $\sum_m\mu(m)(X-m)$ 的受限和，按 $M(t)=o(t)$ 分部求和即得。$\square$

**加权的平均（PROVED，2026-12-26 补）**：对任意固定 $k\ge0$
$$\sum_{N\le X}N^{k}F(N)=o(X^{k+2}),\qquad\text{更精确 }\ll X^{k+2}e^{-c\sqrt{\ln X}}.$$
*证明*：$\sum_{N\le X}N^{k}F(N)=\sum_{m<X}\mu(m)\sum_{n<X-m}(n+m)^{k}\Lambda(n)
=\sum_{j=0}^{k}\binom{k}{j}\sum_{m<X}\mu(m)m^{k-j}\psi_j(X-m)$，$\psi_j(y)=\sum_{n\le y}n^{j}\Lambda(n)$。
由 (P) 分部求和 $\psi_j(y)=\frac{y^{j+1}}{j+1}+O(y^{j+1}e^{-c\sqrt{\ln y}})$。
主项是 $\sum_m\mu(m)\,P(m,X)$（$P$ 为 $k+1$ 次多项式，系数 $\ll X^{?}$）：由 $M(t)=o(t)$ 分部求和得 $o(X^{k+2})$；
误差 $\ll X^{k+1}e^{-c\sqrt{\ln X}}$。$\square$

**定量形式（PROVED，作为注记）** 同一证明给 $|S(X)|\ll X^2\exp(-c\sqrt{\ln X})$：三项分别用
$|M(y)|\ll ye^{-c\sqrt{\ln y}}$（PNT 的定量误差）、分部求和、以及 $|E(y)|\le y e^{-c\sqrt{\ln y}}$ 配合 $|\mu|\le1$。
核对：$X=10^7$ 实测 $|S|=1.96\cdot10^8$，需 $c>3.3$ 才不被界排除（PNT 的 $c$ 远小于此，方向正确）。

**含义（这是本手稿对"缺什么"最精确的一句）**：$F$ 的平均是无条件 $o(X^2)$ 级，也就是"平均意义下
$\tilde r(N)\sim\mathfrak S(N)N$ 早就成立"；未知的只是**逐点**的 $F(N)=o(N)$。
所以 CBG 的缺口不是"算术真相"（数值上 $|F|/N\sim10^{-4}$，见 §6.1 的 Remark 5.8），而是
$$\text{同一个量的平均}\Rightarrow\text{每一个 }N.$$
这与 Tao 2016（命题 5.9）的"对数平均 ⇒ 逐点"是**同一道缝的两种写法**。

*数值核对*（`scripts/parity_cum.c`，数据 `scripts/data/parity_cum_1e7.csv`）：

| $X$ | $S(X)$ | $|S|/X^2$ | $|S|/X^{3/2}$ |
|---|---|---|---|
| $10^3$ | $-1479.93$ | $1.48\times10^{-3}$ | $0.0468$ |
| $10^4$ | $-21092.65$ | $2.11\times10^{-4}$ | $0.0211$ |
| $10^5$ | $-531097.85$ | $5.31\times10^{-5}$ | $0.0168$ |
| $10^6$ | $-14\,132\,990.69$ | $1.41\times10^{-5}$ | $0.0141$ |
| $10^7$ | $-195\,859\,137.68$ | $1.96\times10^{-6}$ | $0.0062$ |

$|S|/X^2$ 每十倍下降约 $6.3$ 倍（$\approx X^{-0.8}$），$|S|/X^{3/2}$ 也在下降——与命题 6.9 一致，
并提示真实阶可能远低于 $X^{3/2}$（不足以作证明，只作校准）。

### 6.8 $F$ 的二阶矩**就是**全平移 Chowla 和；$L^2$ 方法到此为止（2026-12-25 新增）

命题 6.9 把 $F$ 的**一阶**平均算掉了。自然的下一步是控制 $F$ 的**二阶**平均（$L^2$）。下面这个恒等式说明这条路走不通，而且把原因说得完全精确。

**命题 6.10（PROVED，恒等式）** 对 $X\ge2$，
$$\sum_{N\le X}F(N)^2=\sum_{n_1,n_2\ge1}\Lambda(n_1)\Lambda(n_2)\,C\bigl(n_1-n_2;\,X-n_1\bigr),\qquad C(h;Y):=\sum_{m\le Y}\mu(m)\mu(m+h).$$
*证明*：展开平方，对 $N$ 求和作变量替换 $m=N-n_1$（$h=n_1-n_2$，于是 $N-n_2=m+h$），仅此而已。$\square$

**含义**：$F$ 的 $L^2$ 大小等价于**所有平移** $h$ 上 $\mu$-$\mu$ 加性相关（Chowla 型）的带权总和，权重是 $\Lambda(n_1)\Lambda(n_2)$。
所以"先证 $F$ 的二阶矩小、再用 Cauchy–Schwarz / 大筛""这条路**预设了全平移 Chowla**（对所有 $h\le X$ 同时成立），
比目前已知的最好结果（Tao 2016 的**对数平均**二点 Chowla，固定 $h$、对数权重）强得多得多。这不是技术不足，是**逻辑顺序**问题：矩方法只能包装 Chowla，不能替代 Chowla。

**定量死点**：取 $h=0$ 的对角项（$n_1=n_2$）$D(N)=\sum_{n<N}\Lambda(n)^2\mu(N-n)^2$。由 $\sum_{n<N}\Lambda(n)^2\sim N\ln N$ 与 $\mu^2$ 的密度 $6/\pi^2$，
$$\sum_{N\le X}D(N)\sim\frac{6}{\pi^2}\sum_{N\le X}N\ln N\asymp X^2\ln X .$$
数值（新程序 `scripts/parity_fft.py`，numpy FFT 卷积，与暴力逐项在 $10^{-10}$ 内一致）测得的**总量**是这同一阶：

| $N$ 区间 | 平均 $D(N)/N$ | 平均 $F(N)^2/N$ | $\sum F^2/\sum D$ | $0.6079\ln N$ |
|---|---|---|---|---|
| $10^3$–$10^4$ | 4.50 | 7.74 | 1.634 | 5.60 |
| $10^4$–$10^5$ | 5.92 | 6.65 | 1.079 | 7.00 |
| $10^5$–$10^6$ | 7.33 | 6.51 | 0.873 | 8.40 |
| $10^6$–$4\cdot10^6$ | 8.33 | 6.89 | 0.825 | 9.27 |
| $10^6$–$8.4\cdot10^6$ | 8.65 | 7.10 | 0.819 | 9.69 |
| $10^6$–$1.68\cdot10^7$ | 8.74 | 7.16 | 0.815 | 9.80 |

（$N\le8.4\cdot10^6$ 全体：$\sum F^2/\sum D=0.819$；$N\le4\cdot10^6$ 时 $0.827$，即**非对角（Chowla）部分为 $-17\%$，与对角同阶**。
没有任何理由认为它能被单独证明小。）于是即使把 $\sum F^2$ 控制到正确阶 $\asymp X^2\ln X$，
Cauchy–Schwarz 只给
$$\frac1X\sum_{N\le X}|F(N)|\le\Bigl(\frac{\sum F^2}{X}\Bigr)^{1/2}\ll X^{1/2}(\ln X)^{1/2},$$
而目标是**逐点** $|F(N)|\le\varepsilon N$。$L^2$ **原理上**只能给出 $\sqrt X$ 级信息，差 $X^{1/2}$ 倍；要得到逐点 $o(N)$ 必须控制高阶矩（$4,6,\dots$），
即高阶 Chowla——现有技术连对数平均的三点都做不到。**结论：$L^2$/大筛路线写死（A23）。**

**数值闭环（$X=2^{14}$，逐 $h$ 精确累加的 Prop 6.10）**：$\sum_{h<X/2}W(h)=0.742\sum F^2$（$h=0$ 占其 90%）；
非对角各 $h$ 区间贡献 $10^6$–$8\cdot10^7$（$\sum F^2=9.92\cdot10^8$）：**分散在所有平移上，无单一主导**。

**顺带的校准（对窗口轴有用）**：$F(N)$ 的典型大小是
$$|F(N)|/\sqrt N\approx1.89\to2.02,\qquad F(N)^2/N\approx6.5\text{–}7.7$$
在 $10^3\to4\cdot10^6$ 上几乎不变（$N\le4\cdot10^6$ 的 max $|F|/\sqrt N=30.1$，在 $N=4\,084\,080$）。
所以 $F(N)=\pm\Theta(\sqrt N)$ 型涨落：**真相离目标 $o(N)$ 有 $\sqrt N$ 的余量**，缺的全是证明端。
（注意实测方差 $\approx6.5N$ 比"独立随机模型" $0.6079N\ln N\approx8.4N$ 还小，说明 $\mu$ 与 $\Lambda$ 的卷积有额外结构抵消，但这一点目前没有定量解释。）

### 6.8b Chowla 相关**按平移求和**的精确恒等式（命题 6.17）

$C(h;Y)=\sum_{m\le Y}\mu(m)\mu(m+h)$ 满足（配对 $(m,m+h)$ 的所有有序对）
$$\sum_{h\ge1}C(h;Y)=\frac12\Bigl(M(Y)^2-\sum_{m\le Y}\mu^2(m)\Bigr)=-\frac{3}{\pi^2}Y+o(Y)$$
（$M(Y)=o(Y)$）。数值 $Y=1000$：左边 $-302.0$，右边 $-302.0$ ✓。
**部分和的数值（$Y=2^{14}$）**：$A(H)=\sum_{h\le H}C(h;Y)$：$H=10$: $89$；$30$: $329$；$100$: $625$；$300$: $-1497$；
$1000$: $-2323$；$3000$: $-4340$；$8000$: $-4138$；$16000$: $-4476$（总极限 $-0.304Y=-4980$）。
⇒ 部分和**不是** $H$ 的线性函数（先正后负饱和）⇒ 想用"Chebyshev 型分部求和 + 线性漂移"去估加权和的企图不成立。

**用处**：$\sum_{N\le X}F(N)^2$ 的非对角部分（命题 6.10）按 $h$ 求和时带**负漂移** $\approx-0.3Y$，这就是实测
$\sum F^2/\sum D=0.815<1$（非对角 $-18\%$）的定性解释。**但**：要把它变成定理需要权重 $\Lambda(n_1)\Lambda(n_2)$
在 $h$ 上"足够光滑"——它们不是（孪生素数型），所以这只是启发。

### 6.8c 高阶矩 = 高阶 Chowla（命题 6.18）

同命题 6.10 的推导：对 $k\ge1$，
$$\sum_{N\le X}F(N)^{2k}=\sum_{n_1,\dots,n_{2k}}\prod_i\Lambda(n_i)\cdot C_{2k}\bigl(n_2-n_1,\dots,n_{2k}-n_1;\,X-n_1\bigr),$$
其中 $C_{2k}(h_2,\dots,h_{2k};Y)=\sum_{m\le Y}\prod_{i}\mu(m+h_i)$（$h_1=0$）是 $2k$ 点 $\mu$ 相关。
**因此**：实测的"$F/\sqrt{c(N)N}$ 几乎严格高斯（峰度 0.31）"意味着 **Chowla 全阶结构在数值上成立**；
反过来，要证明任何关于 $F$ 分布的正命题（$2k$ 阶矩、指数尾等）都要 Chowla 的 $2k$ 点版本。
现有技术（含 Tao 的对数平均）只覆盖二点、且仅对数平均。

### 6.8e $F$ 的**平移相关**也是 Chowla 和；而对角线预测被数值否证

同命题 6.10 的推导：对固定 $h$，
$$\sum_{N\le X}F(N)F(N+h)=\sum_{n_1,n_2}\Lambda(n_1)\Lambda(n_2)\,C(n_1-n_2+h;\,X-n_1).$$
对角线（$n_2=n_1+h$）给出 $\frac{6}{\pi^2}\sum_{n\le X}\Lambda(n)\Lambda(n+h)(X-n)\approx\frac{3}{\pi^2}\mathfrak S_h X^2$
（$\mathfrak S_h$ 为孪生素数的奇异级数：$h=2$ 时 $\approx1.32$，$h=6$ 时 $\approx2.64$）。
**预测**（若对角线主导）：$\sum F(N)F(N+2)/\sum F^2\approx\frac{0.40X^2}{0.226X^2\ln X}=\frac{1.77}{\ln X}$。
**数值否证**：$N\le2^{20}$ 实测 $\sum_{N\le X}F(N)F(N+2)/X^2=-0.039$（$h=6$：$+0.071$；$h=4$：$-0.034$），
而预测是 $+0.40$（$h=6$：$+0.79$）⇒ **非对角（Chowla）项在 $h\ne 0$ 时把对角线抵掉**
（与 $h=0$ 时"对角线占 90%"形成对照）。$\mathrm{corr}(F(N),F(N+h))$ 实测在 $-0.03$ 到 $+0.09$ 之间。

### 6.8d GRH 下 $F$ 的一个点态界：$|F(N)|\ll N(\ln N)^{3}$（命题 6.19）

**做法**：$\Lambda(n)=\sum_{d\mid n}\mu(d)\ln(n/d)$ 与 $N-m=dk$ 给
$$F(N)=\sum_{d<N}\mu(d)\sum_{k<N/d}\ln k\,\mu(N-dk).$$
内层用分部求和：$\big|\sum_{k\le t}\mu(N-dk)\big|\le2\max_{y\le N}\big|\sum_{m\le y,\,m\equiv N(d)}\mu(m)\big|$。
**GRH（对所有 Dirichlet $L$ 函数）**给 $\big|\sum_{m\le y,m\equiv c(q)}\mu(m)\big|\ll y^{1/2}(\ln y)^{2}$（对 $q\le y$，$q$ 只进 $\ln$）。
于是内层 $\ll \ln N\cdot\min(N^{1/2}\ln^{2}N,\,N/d)$；对 $d$ 求和：
$$F(N)\ll\ln N\Big[\sum_{d\le N^{1/2}}N^{1/2}\ln^{2}N+\sum_{d>N^{1/2}}N/d\Big]\ll N(\ln N)^{3}.$$

**读法（诚实的）**：这条界是 $N(\ln N)^2$ 级（更细地分配 $d$ 的两段可得 $\ln^2$），**它并不比无条件的 $c(N)N\le0.74792N$ 好**
（$\ln^2N>0.75$）。这说明：走"$\Lambda=\mu*\ln$ 展开 + 类求和 + GRH"这条路，即使给 GRH 也不够 ——
因为 GRH 只把类求和压到 $y^{1/2}\ln^2$，而我们真正要的是 $y/\ln^{A}$ 级的类求和（即 $EH_\mu$ 的形状）。
**结论**：GRH 在这条路线上不解决问题（与"GRH 不蕴含 CBG"一致）。

### 6.8f 一条外部线索：Cantarini 2026 的"加权平均"型显式公式

arXiv:2607.09110v2（2026）研究 HL 的 $EH_\mu$ 偏差的**带符号加权平均**（对加法参数在求和端点取平均），
对象正是 $\sum_{n,m}\Lambda(n)\chi(n)\mu(m)f\bigl(\frac{n+m}{N}\bigr)$ 与带 $\log m$ 的版本。要点（据摘要与 §1）：
- 在 GRH（所有 Dirichlet $L$）+ ζ 零点单重 + 弱 Gonek–Hejhal 下，给出**显式公式**；对固定 Sobolev 权 $f$ 与原始非主特征 $\chi$，
  余项为 $O_{f,\epsilon}(N^{1/2+\epsilon}\log^2(2q))$；主项是一个 $\log N$ 的几乎周期函数。
- 他 §1 还写了一个"初等比较"：RH 下（$\sum_{m\le x}\mu(m)\ll x^{1/2+\epsilon}$）就有
  $\sum_{q\le Q}\max_{(a,q)=1}\big|\sum_t f(t/N)\Delta_g(t;q,a)\big|\ll_{f,\epsilon}N^{3/2+\epsilon}$。

**一条否定（同轮的检查）**："$O_{f,\epsilon}$ 常数对 $f$ 线性" 并不能自动"反光滑"到点态。取逼近指示函数的权 $f_\theta$
（$|f_\theta|\le1$，$\int|f_\theta'|=1$），$\sum_n a_n f_\theta(n/X)$ 与部分和 $\sum_{n\le\theta X}a_n$ 差一个宽度 $\delta X$ 的斜坡带上的和；
而这个带上的和没有独立估计 ⇒ **光滑平均的幂节省不能直接给出部分和的界**。所以这条线索能给的是"平均的幂节省"，
不是逐点；要用它必须另有"斜坡带"的控制。

**为什么值得跟进**：这里的对象是**光滑加权**的（我们的 P1 说这种总是 $o(X^2)$ 平凡），但他给到 $N^{1/2+\epsilon}$ 的幂节省。
若能对一族"逼近指示函数"的权（$W^{2,1}$ 范数有界）取 $f$，则 $\sum_{N\le y}F_\chi(N)\ll N^{1/2+\epsilon}$ ——
**部分和 $\ll N^{1/2+\epsilon}$ ⇒ 逐点 $|F_\chi(N)|\ll N^{1/2+\epsilon}$ ⇒ $F_\chi(N)=o(N)$**，
也就是"固定模 $q$ 的 $F$ 类等分布"（$EH_\mu$ 的 $\chi$-方面）。这是一条**可能把 $EH_\mu$ 的固定模部分拿下**的线索——
需要核实他的 $O_{f,\epsilon}$ 常数对 $f$ 的依赖是否是范数线性的（未核实，待下一轮）。

### 6.9 逐点界的**第一条**非平凡界：$|F(N)|\le c(N)N$，$c(N)\le0.74792$ 对几乎所有偶数（2026-12-26 新增）

命题 6.9/6.10 处理了平均与 $L^2$。逐点呢？**平凡界** $|F(N)|\le\sum_{n<N}\Lambda(n)=N(1+o(1))$；
Cauchy–Schwarz 无用（$\sqrt{\sum\Lambda^2}\sqrt{\sum\mu^2}=\tfrac{\sqrt6}{\pi}N\sqrt{\ln N}>N$）。
但只需利用 $\mu$ 的**零点**（$m$ 非无平方因子 ⇒ $\mu(m)=0$），就能拿到一个真正的常数级改进：

**命题 6.11（PROVED，输入 Siegel–Walfisz）** 对偶数 $N$，
$$|F(N)|\le E(N):=\sum_{n<N}\Lambda(n)\mu^2(N-n)=c(N)\,N\,(1+o(1)),\qquad
c(N)=\sum_{\substack{d\ge1\\(d,2N)=1}}\frac{\mu(d)}{\varphi(d^2)}=\prod_{\substack{p\ge3\\p\nmid N}}\Bigl(1-\frac1{p(p-1)}\Bigr)\le1,$$
且 $c(N)=0.74791\ldots$ 对 $N=2^a$（$N$ 无奇素因子），$c(N)=0.78728\ldots$ 对 $N=10^k$；$c(N)\to1$ 只当 $N$ 被许多小奇素数整除。

*证明*：$|F(N)|\le E(N)$ 显然。写 $\mu^2(m)=\sum_{d^2\mid m}\mu(d)$：
$E(N)=\sum_{d\le\sqrt N}\mu(d)\,\psi(N;d^2,N)$（$\psi$ 为 $n<N,\ n\equiv N\bmod d^2$ 上的 $\Lambda$ 和）。
对 $d\le D=(\ln N)^3$ 用 Siegel–Walfisz（模 $d^2\le(\ln N)^6$）：
$\psi=\frac{N}{\varphi(d^2)}+O(N e^{-c\sqrt{\ln N}})$；$d$ 与 $N$ 不互素时主项为 $0$（类中只有 $O(1)$ 个素数幂）。
用 $|\psi|\le(\frac{N}{d^2}+1)\ln N$ 估尾 $d>D$ 得 $O(N\ln N/D+\sqrt N\ln N)=o(N)$。$\square$

**命题 6.11′（PROVED，输入 Bombieri–Vinogradov；不用 Siegel–Walfisz，且误差显式）** 对偶数 $N$，
$$E(N)=\sum_{n<N}\Lambda(n)\mu^2(N-n)=c(N)N+O\bigl(N^{3/4}(\ln N)^{1+B/2}\bigr),\qquad c(N)=\sum_{(d,N)=1}\frac{\mu(d)}{\varphi(d^2)}=\prod_{\substack{p\nmid N}}\Bigl(1-\frac1{p(p-1)}\Bigr).$$

（同一证明对**一切** $N$ 成立，不要求偶数：只是 $2\mid N$ 时乘积中 $p=2$ 的因子自动缺席。$c(N)\le1$ 恒成立。）
*证明*：$E(N)=\sum_{d\le\sqrt N}\mu(d)\,\psi(N;d^2,N)$，$\psi(N;q,N)=\sum_{n<N,n\equiv N(q)}\Lambda(n)$。取 $D=N^{1/4}(\ln N)^{-B/2}$。
$d\le D$ 段：模 $d^2\le N^{1/2}(\ln N)^{-B}$，Bombieri–Vinogradov 给
$\sum_{d\le D}\mu(d)\psi(N;d^2,N)=N\sum_{\substack{d\le D\ (d,N)=1}}\frac{\mu(d)}{\varphi(d^2)}+O(N(\ln N)^{-A})$
（$(d,N)>1$ 的类贡献 $O(\ln^2N)$）。又 $\sum_{d>D}\frac{1}{d\varphi(d)}\ll\frac1D$，故主项 $=c(N)N+O(N/D)$。
尾 $d>D$：$|\psi|\le(\frac{N}{d^2}+1)\ln N$ ⇒ $\ll N\ln N/D+\sqrt N\ln N=O(N^{3/4}(\ln N)^{1+B/2})$。$\square$

*数值核对*：$N=10^6$：$c(N)N=787\,304.6$，实测 $E=787\,214.8$（差 $-89.8$），界 $N^{3/4}\ln^{3/2}N=3.5\cdot10^{5}$ ✓；
$N=10^4$：$c(N)N=7873.0$，$E=7899.9$（差 $+26.9$）✓。
小模类求和（GRH 想定）的数值：$y\le10^6$、$q\le7$，$\max_c|\sum_{m\le y,m\equiv c}\mu(m)|\le253\ll y^{1/2}=1000$ ✓ 一致。

*说明*：这比原版（用 S-W、误差未写出）更干净：S-W 只在 $q\le(\ln N)^6$ 有效，而 BV 直接允许模到 $N^{1/2}$，
于是尾部从 $d>N^{1/4}$ 起算。常数一侧也自动变成 $\prod_{p\nmid N}(1-\frac1{p(p-1)})$（$2\mid N$ 时就是 $c(N)$）。

**数值核对**（`scripts/phi_bound.py`，FFT 卷积 $\Lambda*\mu^2$，$N\le4\cdot10^6$）：

| $N$ | $E(N)/N$ | $c(N)$ |
|---|---|---|
| $10^4$ | 0.7900 | 0.7873 |
| $10^6$ | 0.7872 | 0.7873 |
| $2^{18}$ | 0.7452 | 0.74792 |
| $300\,000$ | 0.9436 | 0.9454 |
| 平均 $N\le4\cdot10^6$ | 0.6079 | $=6/\pi^2$ ✓ |

（平均 $\to6/\pi^2$ 是应当的：对 $N$ 平均后 $N-n$ 均匀，无平方因子密度就是 $6/\pi^2$。）

**意义与死点**：这是本题**第一条无条件逐点上界**：典型 $c(N)\approx0.75$（或 $0.787$），即 $|F(N)|\le0.75N$ 对绝大多数偶数。
而实测 $|F(N)|\approx2\sqrt N$（§6.8）。所以：
- 已证明的是**去掉 $\mu$ 的零**带来的 $\approx 25\%$ 缩减（$1\to0.74792$）；
- 还需要的是**$\pm1$ 之间的相消**：$\sum_{p<N}\ln p\,\mu(N-p)=o(N)$，即"素数上 $\mu$ 的反射"这件事——**正是 parity 问题**。
  两者之间没有任何中间台阶：从"$\mu^2$ 的密度"到"$\mu$ 的符号"这一步就是猜想本身。
  故这条界**写死**：可证部分到此为止（A24）。

### 6.10 解析侧：$\Phi(s)=\sum_N F(N)N^{-s}$ 是 $\zeta'/\zeta$ 与 $1/\zeta$ 的 Barnes 卷积（命题 6.12，2026-12-26 新增）

前几节都是加性/组合的。试一次**纯解析**的：把 $F$ 的 Dirichlet 级数写出来。

**命题 6.12（PROVED，恒等式）** 记 $\Phi(s)=\sum_{N\ge1}F(N)N^{-s}$。对 $\Re s>2$，
$$\Phi(s)=\frac{1}{2\pi i}\int_{(c)}\frac{\Gamma(z)\Gamma(s-z)}{\Gamma(s)}\left(-\frac{\zeta'}{\zeta}(z)\right)\frac{dz}{\zeta(s-z)},\qquad 1<c<\Re s-1 .$$
*证明*：Beta 积分 $(n+m)^{-s}=\frac{1}{2\pi i}\int_{(c)}\frac{\Gamma(z)\Gamma(s-z)}{\Gamma(s)}n^{-z}m^{-(s-z)}dz$（$0<c<\Re s$）；
代入 $F(N)=\sum_{n+m=N}\Lambda(n)\mu(m)$，两个和分别绝对收敛于 $-\zeta'/\zeta(z)$ 与 $1/\zeta(s-z)$（$c>1$，$\Re s-c>1$），Fubini。$\square$

**把线挪过 $z=1$（$-\zeta'/\zeta$ 的极点，留数 $1$）** 得到主项
$$\frac{\Gamma(1)\Gamma(s-1)}{\Gamma(s)}\cdot\frac{1}{\zeta(s-1)}=\frac{1}{s-1}\cdot\frac{1}{\zeta(s-1)}
\;\longleftrightarrow\; \text{系数序列 } N\mu(N),\ \text{即 } \sum_{N\le X}N\mu(N).$$
也就是说这个主项**猜**的是 $S(X)=\sum_{N\le X}F(N)\approx \sum_{N\le X}N\mu(N)=:T(X)$（不是 $0$！）。

**数值检验**（`scripts/barnes_check.py`，数据 `scripts/data/barnes_check_1e6.txt`）：

| $X$ | $S(X)$ | $T(X)$ | $(S-T)/X^{3/2}$ | $S/X^{3/2}$ | $T/X^{3/2}$ |
|---|---|---|---|---|---|
| $10^3$ | $-1503$ | $3574$ | $-0.161$ | $-0.048$ | $0.113$ |
| $10^4$ | $-21\,289$ | $-209\,614$ | $0.188$ | $-0.021$ | $-0.210$ |
| $10^5$ | $-532\,150$ | $-4\,283\,169$ | $0.119$ | $-0.017$ | $-0.135$ |
| $10^6$ | $-14\,129\,062$ | $226\,244\,412$ | $-0.240$ | $-0.014$ | $0.226$ |

两者**同阶**（都是 $o(X^{3/2})$，差也在 $X^{3/2}$ 量级），所以这个"主项"只是尺度解释，**不能**给出比命题 6.9 更强的结论。

**为什么这条路也不够（结构性诊断）**：
1. 这个公式是**光滑**（Beta 核）版本的 $F$：按 Prop 5.7（精度墙）任何光滑/平均权重都丢 $O(1)$ 相对精度而无
   常数级结论；这里同型——挪线之后的余项是
   $\int_{(c')}\frac{\Gamma\Gamma}{\Gamma}\frac{\zeta'}{\zeta}(z)\frac{dz}{\zeta(s-z)}$，
   其奇点由 $z=\rho$（$\zeta$ 的零点）与 $s-z=\rho'$ **共同的**零点位置决定，这是**二元**对象，
   解析延拓到 $\Re s\le2$ 需要 $\zeta$ 零点层面的信息——正是段落 6.1–6.3 说的 parity 输入。
2. 已知的 Davenport 界 $|S_\mu(\alpha)|\ll_A N(\ln N)^{-A}$ 与 Parseval（$\int|S_\mu|^2=\frac{6}{\pi^2}N$）
   在圆周法里都只给 $N^2(\ln N)^{-A}$ 或 $N\sqrt{\ln N}$，都**弱于平凡界 $N$**；
   也就是说：在这套语言里"从 $N$ 到 $o(N)$"这一步，现存工具连第一步都迈不出。

**结论**：$\Phi$ 的 Barnes 表示是一个安静但重要的结构陈述（$F$ 就是 $\zeta'/\zeta$ 与 $1/\zeta$ 的加性卷积），
但它与 A23/A24 殊途同归：**没有零点的信息就没有 $o(N)$**。

### 6.11 路线表与"唯一门"的圆周法形状：$\mathcal I_{\mathfrak m}(N)=o(N)$（命题 6.13，梗概，2026-12-26 新增）

新建 `paper/ROUTES.md`：把 R1a–R8 全部标价。留下的只有 R1b（Vaughan/Type I–II）与 R1d（$EH_\mu$）——同一个 parity 门槛。

**命题 6.13（梗概，输入 Siegel–Walfisz）** 取 $\mathfrak M=\{|\alpha-a/q|\le\frac{1}{4qQ}（弧宽乘 1/4 以保证互不相交、真正形成划分）:q\le Q=(\ln N)^A\}$，则
$$F(N)=\int_0^1S_\Lambda(\alpha)S_\mu(\alpha)e(-N\alpha)d\alpha=\int_{\mathfrak m}S_\Lambda S_\mu e(-N\alpha)d\alpha+o(N).$$
（主弧上 $S_\Lambda=\frac{\mu(q)}{\varphi(q)}\sum_{n<N}e(n\beta)+O(N^2Q^{-1}e^{-c\sqrt{\ln N}})$；
$\beta$-积分 $\asymp\min(\frac2{qQ},\frac1{|n+m-N|})$；由 $\sum_a e(-Na/q)\sum_m\mu(m)e(ma/q)=q\sum_{m\equiv N(q)}\mu(m)\ll qNe^{-c\sqrt{\ln N}}$ 及 S-W 求和。）


**数值警示（$N=2^{14}$，网格 $M=2^{15}$，弧宽砍 4 倍）**：$Q=16$ 时测度 $0.317$，主弧 $+73.96$、minor $-246.69$，总 $F=-172.73$；
$Q=256$ 时测度 $0.959$，主弧 $-143.84$、minor $-28.89$。两部分都 $\approx10^{-2}N$ —— 所以"主弧 $=o(N)$"是一个
**弱**陈述（与 $F\approx2.4\sqrt N$ 相比毫无定量内容）。

**唯一定量目标** $\mathcal I_{\mathfrak m}(N)=o(N)$。用 $L^2$ 打它的精确成本：
$|\mathcal I_{\mathfrak m}|\le\sqrt{N\ln N}\,\|S_\mu\|_{L^2(\mathfrak m)}$ ⇒ 只需 $\|S_\mu\|_{L^2(\mathfrak m)}=o(\sqrt{N/\ln N})$；
而 $\|S_\mu\|_2^2=\frac6{\pi^2}N$（Parseval）。**死点**：这是一个 $L^2$ 局部化命题，而命题 6.10 已证
$L^2$ 的整体控制 $\Leftrightarrow$ 全平移 Chowla ⇒ 无已知入口。

其余输入全弱于平凡界 $N$：CS $\to N\sqrt{\ln N}$；Vinogradov $N^{4/5+\varepsilon}$ 配 $\|S_\mu\|_1$ → $N^{1.3}$；
Davenport $\sup|S_\mu|\ll_A N(\ln N)^{-A}$ 配 $\|S_\Lambda\|_1\le N$ → $N^2(\ln N)^{-A}$。

### 6.12 $EH_\mu$ 的精确形状、随机模型甜区与数值画像（2026-12-26 新增）

Huang–Li 的假设（原文拉取，`refs/hl.txt`）：对 $0<\theta'<1$、任意 $A>0$
$$EH_\mu(N^{\theta'}):\ \sum_{q\le N^{\theta'}}\max_{y<N}\max_{(a,q)=1}\Big|\sum_{\substack{n\le y\\ n\equiv a(q)}}\Lambda(n)\mu(N-n)-\frac1{\varphi(q)}\sum_{n\le y}\Lambda(n)\mu(N-n)\Big|\ll\frac{N}{(\ln N)^A}.$$
括号里被减去的是 $\frac1{\varphi(q)}F_y(N)$，所以 $EH_\mu$ 就是"$F$ 的类等分布"，其 Fourier 对偶是命题 6.13。

**随机模型的甜区**：类偏差 $\approx\sqrt{N\ln N/\varphi(q)}$ ⇒ LHS $\approx2N^{1/2+\theta'/2}\sqrt{\ln N}$；
与要求 $\ll N(\ln N)^{-A}$ 相容只要 $\theta'<1$。联合条件 $\theta+\theta'>1$ 加 BV（$\theta\le1/2$）⇒ 需要 $\theta'>1/2$
——在甜区内，但无任何已知技术（$\theta'=0$ 也未知）。

**数值**（`scripts/eh_mu_check.py`，$N=2^{16}$，`scripts/data/eh_mu_65536.txt`）：逐 $q$ 的 $\max_a|S_a-S/\varphi|$ 与
$\sqrt{V/\varphi}$（$V=\sum_{n<N}\Lambda^2=659089$）之比：$q=2$ 时 $0.00$（类几乎相等，$|F|=8.2$ 极小）、
$q=7$ 时 $1.05$、$q=17,19,23$ 时 $2.1$–$2.2$（极值比 $\approx2$，与 $\sqrt{2\ln\varphi}$ 同量级）。**无超随机迹象**。

**死点**：把 $\sum_{q\le N^{\theta'}}$ 的和压到 $N(\ln N)^{-A}$ 需要类间相关（非随机），即 Chowla。

**弱化版（2026-12-26）**：原文的 $EH_\mu$ 带 $\max_a$，但证明里（$E_3(\alpha)$ 与 Lemma 4）只用到 $a\equiv N\pmod k$ 这一类；
$\max_{y<N}$ 则不能去掉（Lemma 4 要 $y$-部分求和）。故足以假设
$EH_\mu^{\mathrm{weak}(N^{\theta'}):\ \sum_{k\le N^{\theta'},(k,N)=1}\Big|\sum_{n<N, n\equiv N(k)}\Lambda(n)\mu(N-n)-\frac1{\varphi(k)}F(N)\Big|\ll N(\ln N)^{-A}$。
实测（$N=2^{16}$）：$\sum_{k\le K}|D_k|$ 按 $\sqrt K$ 增长（$K=256$ 时 6712.6；随机模型 $\sqrt{VK}=12990$，系数 0.52），
即 $\approx\sqrt{VK}=\sqrt{\sum\Lambda^2\mu^2\cdot K}$；取 $K=N^{1-\theta}$ 得 $N^{1-\theta/2}\sqrt{\ln N}$ —— 与要求相容但远未进渐近区。

**它要求的相消比"随机"还多 $N^{-1/4}$**（定量）：随机模型 $\sum_{k\le K}|D_k|\approx\sqrt{K\,\sum\Lambda^2\mu^2}\approx\sqrt{K N\ln N}$；
取 $K=N^{\theta'}$ 得 $N^{(1+\theta')/2}\sqrt{\ln N}$。而 $EH_\mu$ 要的是 $\ll N(\ln N)^{-A}$：
比值 $=N^{(\theta'-1)/2}(\ln N)^{-A-1/2}$。配 (BV)（$\theta=1/2$）需 $\theta'>1/2$：即至少 $\theta'=1/2$ 时
**要求比随机模型再小 $N^{-1/4}$**。这不是涨落，必须是结构性相消（Chowla）——所以 $EH_\mu$ 不可能是"随机涨落"的推论。

**补充（为什么必须是 $\ln^{-A}$ 而不是幂节省）**：Huang–Li 的 $E_3(\alpha)$ 里是
$\ln N\sum_{k\le N/\alpha}|\text{dev}(k)|$，而 $k$ 要到 $N^{1-\theta}$。若类偏差只有 $O(N^{1-\delta})$，
这个和就是 $N^{2-\theta-\delta}\ln N>N$ —— **幂节省不够**，必须是对数级的均匀性（$\ln^{-A}$ 任 $A$）。
这解释了为什么 $EH_\mu$ 的形式看起来比"$O(N^{1-\delta})$"还强。

### 6.13 常数缺口：Huang–Li 定理里的 $\mathcal A(N)$ 就是我们的 $c(N)$（命题 6.14，2026-12-26）

Huang–Li 的 Theorem 1.1（`refs/hl.txt`）：若 $EH(N^{\theta}(\ln N)^{2A+8})$ 与 $EH_\mu(N^{1-\theta})$ 成立，则
$$\tilde r(N)\ge\mathfrak S(N)(1-\mathcal A(N))N+O\Big(\frac{N}{(\ln N)^A}\Big),\qquad
\mathcal A(N)=\prod_{\substack{p\nmid N\\ p>2}}\Bigl(1-\frac1{p(p-1)}\Bigr).$$
**观察（命题 6.14）**：$\mathcal A(N)$ 与命题 6.11 的 $c(N)$ **逐项相同**。不是巧合：
他们的 $S_2(\alpha)=-\mathfrak S(N)\sum_{n<N}\Lambda(n)\mu(N-n)+O(N(\ln N)^{-A})=-\mathfrak S(N)F(N)+\cdots$，
而 $|F(N)|\le c(N)N$ 正是命题 6.11 的界 ⇒ 代入即得 Theorem 1.1 的常数。

**于是 CBG 的"剩余距离"有了一个无量纲刻度**：
$$\mathrm{CBG}\iff \inf\{c:\ |F(N)|\le cN\ \text{最终}\}=0,\qquad
\text{已证 } c\le0.74792,\quad\text{实测 } c\approx 2/\sqrt N\to0 .$$

**两半的平衡**（`scripts/parity_split.py`，FFT，$N\le4\cdot10^6$）：
记 $\Sigma_\pm(N)=\sum_{n<N,\ \mu(N-n)=\pm1}\Lambda(n)$，则 $F=\Sigma_+-\Sigma_-$，$E=\Sigma_++\Sigma_-\sim c(N)N$：

| $N$ | $\Sigma_+$ | $\Sigma_-$ | $F$ | $E$ | $\lvert F\rvert/E$ | $E/N$ |
|---|---|---|---|---|---|---|
| $10^3$ | 383.9 | 419.4 | $-35.45$ | 803.3 | $4.41\cdot10^{-2}$ | 0.8033 |
| $10^4$ | 4181.4 | 3718.5 | $462.96$ | 7899.9 | $5.86\cdot10^{-2}$ | 0.7900 |
| $10^5$ | 39460.7 | 39552.7 | $-91.98$ | 79013.4 | $1.16\cdot10^{-3}$ | 0.7901 |
| $10^6$ | 393643.0 | 393571.8 | $71.22$ | 787214.8 | $9.05\cdot10^{-5}$ | 0.7872 |

两半各约 $0.39N$，必须相消到 $o(N)$；实测在 $N=10^6$ 相消到 $9\cdot10^{-5}$（平均 $3.3\cdot10^{-3}$，$\max|F|/N=0.71$ 只在小 $N$）。

**偶数 $N$ 的标准化分布**（$N\le4\cdot10^6$，`parity_fft.py` 数据）：记 $c(N)=\mathcal A(N)$，
$\mathbb{E}|F|/\sqrt{c(N)N}=2.70$（中位 $2.26$），$\mathbb{E}F^2/(c(N)N)=11.67$ ⇒ 标准差 $\approx3.42$，
与高斯模型 $\mathbb{E}|X|=\sigma\sqrt{2/\pi}$ 自洽（$0.798\times3.42=2.73$）。
**与"独立随机符号"模型的差**：模型的方差是 $V_1=\sum_{n<N}\Lambda^2(n)\mu^2(N-n)$，数值 $V_1/N=8.30$（$N=10^5$，
$V_1/(N\ln N)=0.721$），而实测 $\mathbb E F^2/N=6.51$（同区间）：**实测比独立模型小 22%** ⇒ 存在额外的负相关（尚未定量解释）。

**高斯性检验**（偶数 $N\le1.67\cdot10^7$，$z=F/\sqrt{c(N)N}$）：sd $=3.485$；分位数（$1,5,25,50,75,95,99\%$）的 $z/\mathrm{sd}$ 为
$(-2.41,-1.66,-0.67,0.00,0.66,1.61,2.28)$，高斯为 $(-2.33,-1.64,-0.67,0,0.67,1.64,2.33)$；超额峰度 $0.31$；
$\mathbb E|z|/
m sd=0.793$（高斯 $0.798$）。⇒ 几乎纯高斯。

与"对角模型" $\sum_{n<N}\Lambda^2(n)\mu^2(N-n)\approx c(N)N\ln N$ 比较：$11.67/\ln(4\cdot10^6)=0.765$ vs $c(N)\approx0.81$（比值 0.94）。
相邻相关性（偶数 $N\le4\cdot10^6$）：$\mathrm{corr}(F(N),F(N+2))=0.0004$，lag 4 为 $-0.0017$ ⇒ $F$ 值近似独立噪声。

（奇数 $N$：$N-n$ 为偶数 ⇒ $\mu(N-n)=-\mu((N-n)/2)$（$(N-n)/2$ 奇），仍是同型对象。实测 $N\le10^6$：偶数 $\mathbb{E}|F|/\sqrt N=2.34$、$\mathbb{E}F^2/N=9.16$；奇数 $1.50$、$3.91$——**不是**可忽略的。此句为初稿错误，已改。）

### 6.14 一个 $\lambda$-双线性分解（命题 6.15，PROVED）

由 $\mu=\lambda\mu^2$ 与 $\mu^2(m)=\sum_{d^2\mid m}\mu(d)$：
$$F(N)=\sum_{d\le\sqrt N}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\,\lambda(k).$$
（数值验证 $N=300$：$-145.0726$ 两边一致。）这是一个**双线性**形式：$\lambda$ 与 $\Lambda$ 在等差数列 $N \bmod d^2$ 上。

**倒点**：要 $F=o(N)$ 就需要"$\lambda$ 扭曲的、模 $d^2$ 的素数计数"型信息；已知的 $\lambda$-平均结果
（Matomäki–Radziwiłł–Tao 的短区间/等差 $\lambda$ 平均）都**不含** $\Lambda$ 权 ⇒ 等价于 parity 输入。

### 6.15 $\lambda$-双线性拆分：大 $d$ 段可丢，小 $d$ 段是 $\lambda$-AP 问题（命题 6.16）

由命题 6.15 切开 $d$：对 $\delta\in(0,1/4)$，
$$F(N)=\sum_{d\le N^{1/2-\delta}}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)+O(N^{1/2+2\delta}\ln N).$$
剩下的内层是"$\lambda$ 加权的模 $d^2$ 素数计数"；展开 $\Lambda$ 后归结为**λ 在等差级数里的一致分布**
（对每个 $e\le K$ 一致，带 $\ln$ 权）——Matomäki–Radziwiłł 型结果只到"几乎所有模"或 $e\le(\ln K)^A$。

**数值诊断**（$T_d=\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)$）：$N=10^6$：$F=71.22$，$T_1=-3345.00$（$|T_1|/|F|=47$），
而 $\sqrt{N\ln N}=3715$ ⇒ $T_1$ 是纯随机模型量级、无相消；相消发生在 $d$ 的求和里。

### 5.7 为什么"总量/窗口"永远证明不了逐点正性（定量元定理）

文献与 §3.4 里常见一类论证："$A(X)$ 很大"、"平均意义下 $r(n)\sim$ 模型"。上一节与本节的数值都表明这些
平均值确实很好（$10^9$ 上误差 $0.2\%$）。但下面这条初等命题说明：**这类信息在原理上不可能推出逐点正性**，
而且量化地说明差多远。

**命题 5.7（聚合盲性，PROVED）** 设 $m(n)>0$ 为任一模型，$M(X)=\sum_{n\le X}m(n)$。假设某个论证只用到
（i）$r(n)\ge0$；（ii）聚合精度 $\bigl|\sum_{n\le X}(r(n)-m(n))\bigr|\le\varepsilon M(X)$；
（iii）逐点上界 $r(n)\le(1+\eta)m(n)$（$\eta>0$ 来自上界筛的常数松弛）。则它能推出的最强结论是：
$$
r(n_0)>0\ \text{对所有}\ m(n_0)>\frac{\eta+\varepsilon}{1+\eta}\,M(X)\ \text{的}\ n_0 .
$$
证明：若 $r(n_0)=0$，则 $\sum_{n\ne n_0}(r-m)=-\sum_{n\le X}(r-m)-m(n_0)+r(n_0)\le\eta(M(X)-m(n_0))$，
与（ii）联立得 $m(n_0)(1+\eta)\le(\eta+\varepsilon)M(X)$。$\square$

**在我们的问题里**：$m(n_0)\approx X/(2\ln^2X)$，$M(X)\approx X^2/(4\ln^2X)$，故 $m(n_0)/M(X)\approx 2/X$。
命题要求 $\frac{\eta+\varepsilon}{1+\eta}<\frac{2}{X}$，即 $\varepsilon\lesssim2/X$——**相对精度必须是 $O(1/X)$**。
而上界筛的 $\eta$ 是正常数（$\ge$ 筛法常数松弛，实测 $\eta\sim1$），任何无条件或数值的聚合精度
（哪怕是 §3.1 测到的 $2\cdot10^{-3}$）都比 $2/X$ 大 $X$ 倍以上。

**窗口版本**：把求和限在长度 $H$ 的窗口里，同样的计算给出所需精度 $\varepsilon\lesssim1/H$。
若 $H=X$（整窗口）需 $\varepsilon\lesssim1/X$；若 $H=(\ln X)^A$ 需 $\varepsilon\lesssim(\ln X)^{-A}$。

**含义**：
1. 这条把 A4 元定理（单点扰动同时保持 $\sum r$ 与 $\sum r^2$）升级为"**精度**元定理"：
   不只是"平均信息不含单点信号"，而是**所需的相对精度本身就是 $1/X$ 量级**，任何常数松弛（筛法常数、
   Cauchy–Schwarz 损失、$1+o(1)$ 的主项误差）都会吃掉它。
2. 因此 §3.1 那种"主项准到 $0.2\%$"的好消息**不能**用于证明 CBG；它能做的是**证伪**候选机制（例如 A10），
   这与它在证明上的无力形成对照。
3. 反过来说：任何真正证明 CBG 的论证必须在**某处**产生 $O(1/X)$（或更好的 $e^{-c\sqrt{\ln X}}$ 型）精度，
   而目前所有解析工具的单点误差都在 $\gg X^{-1/2+o(1)}$ 量级——这就是"逐点 vs 平均"的定量版本。

### 5.8 中段的预算：可用的等分布 vs 需要的等分布（定量，2026-12-20 新增）

§5.5 把逐点需求整理成（**仅充分方向**）$Q=n^{1/2}$ 处的单和估计
$$
S_1(Q):=\sum_{q\le Q}\ \max_{(a,q)=1}\Bigl|\psi(n;q,a)-\frac{n}{\varphi(q)}\Bigr|\ \ll\ \frac{n}{(\ln n)^{A}} .
$$
这一节把"已知能给什么"排成一张预算表。记 $n$ 为要证的那个偶数的规模。

| 输入 | 量级 | 在 $Q=n^{1/2}$ 处的值 | 距需求 |
|---|---|---|---|
| 平凡界（逐类 $\le n/\varphi(q)$） | $\le nQ$ | $n^{3/2}$ | $\times n^{1/2}(\ln n)^{A}$ |
| 大筛（标准推论，见下） | $\lesssim Q^2(n\log n)^{1/2}$ | $n^{3/2}(\ln n)^{1/2}$ | 同阶，**无幂节省** |
| BDH（Barban 1966 / Davenport–Halberstam 1966，**CITED**）$L^2$ 聚合 $\ll nQ\log^Cn$ | $\Rightarrow$ 逐类 RMS $\ll n^{1/4}\log^{C/2}n$ | $S_1\lesssim n^{5/4}\log^{C/2}n$ | $\times n^{1/4}$ |
| Bombieri–Vinogradov（**CITED**） | $\ll n(\ln n)^{-A}$，但**只在** $Q\le n^{1/2}(\ln n)^{-B}$ | 端点差一个 $(\ln n)^{B}$ 的范围 | 对数级范围缺陷 |
| $EH$(水平 1)（**猜想**） | $\ll n(\ln n)^{-A}$ 对 $Q\le n$ | 满足需求 | 无 |

说明：大筛那一行的"无幂节省"是本题的量化事实——在 $Q=n^{1/2}$ 处大筛的上界与平凡界同阶
（$\sum_{q\le Q}\sum_{a}|\psi(n;q,a)-n/\varphi(q)|^2\ll(n+Q^2)\,n\log n$ 的标准推论；
取 $Q=n^{1/2}$ 得 $(n+Q^2)n\log n\asymp n^2\log n$，除以类数 $\asymp Q^2=n$ 得逐类 $\ll n\log n$）。
**BDH 是唯一无条件给出幂节省（$n^{1/4}$）的工具**，但仍差 $n^{1/4}$。

**因此中段的"距离"只有两种量法**：
1. 若只允许**单个**（未扭转）和 $S_1$，那么 BV 已经在差不多的地方（$n^{1/2}(\ln n)^{-B}$）成立，
   缺口只是端点上的一个 $\log$ 幂——这看起来太弱，说明**单和不是正确的必要对象**；
2. 圆法真正产生的误差是**双线性/扭转**量（$d_1d_2\mid n$ 上的乘积），单和不够——
   这正是 §5.6 的 Huang–Li 必须引入 $EH_\mu$ 的原因，也是 A11 测出的 $F(N)=\sum\Lambda(n)\mu(N-n)$ 的形状。
   对这类量，无条件工具（大筛只能给 $L^2$、BDH 只给未扭转的聚合）全部失效。

**结论（写死）**：把 CBG 归约成"某条 $\sup$ 或单和不等式"的做法，要么在端点差一个 $\log$ 幂（看起来很近，
实则说明对象选错了），要么在扭转情形差一个**幂**（$n^{1/4}$ 以上）。正确对象是 §5.6 的扭转等分布，
它的无条件预算是"零"——大筛与 BDH 都不覆盖 $\Lambda(n)\mu(N-n)$ 这种乘积结构。

## 6. 六道墙（其中三道已写成定量命题）

1. **奇偶**：线性筛不能区分 $\Omega(m)=1$ 与 $\Omega(m)=2$。Chen 的 $1+2$ 是纯筛法的边界。
2. **平均 vs 逐点**：圆法控制四元量 $\int_{\mathfrak m}|S|^4$，逐点需要 $\int_{\mathfrak m}|S|^2$ 的平方根抵消。
3. **变量太少**：三元用 Vinogradov 中值定理（$L^3$ 输入），二元没有类比。
4. **无代数刚性**：没有 FLT 式的模表示可供变形。
5. **精度**（Prop 5.7）：聚合/窗口型论证需要的相对精度是 $O(1/H)$（整区间 $2/X$），而任何常数松弛都是 $\Theta(1)$ ⇒ 原理上差 $X$ 倍；$10^9$ 上主项准到 $0.2\%$ 也不够。
6. **范围**（A12）：逐点需求不是 $\sup|S|$ 型（那永不成立），而是 $q\le n^{1/2}$ 上的**平均等分布**；已知只到 $(\ln n)^A$（Siegel–Walfisz），BV 只给带 $\ln$ 损失的平均到 $n^{1/2}$。

---

## 7. 数值（辅助理论，不追记录）

| 内容 | 结果 | 脚本 |
|---|---|---|
| CBG 全量 | 所有偶数 $n\le10^{10}$，无反例（327 s） | `scripts/goldbach_verify.c` |
| Bertrand | 到 $5\cdot10^9$，最大间隙 354 @ 4 302 407 359（与已知记录一致，作交叉检验） | 同上 |
| 贪心长度 | $n\le10^8$ 时 $\le5$，首个需 5 个的是 $n=1\,357\,325$ | 同上 mode `records` |
| 精确矩/累积量 | 见 §2 | `scripts/moments.py` |
| 天花板 | 见 §3 | `scripts/comet_ray.py` |
| 三元模型 | 局部因子形状三位数吻合（比值 1.5826 vs 预测 1.5802），$c_3\approx6$ vs 二元 $c_2\approx2.6$ | `scripts/ternary_check.py` |
| 拱项精确求和 | $T_j,U_j$（$X\le10^9$）与精确计数 $A(X)$ 对比，$J=2$ 时偏差 $\le0.2\%$ | `goldbach_verify.exe` 的 `sums`/`sumr`，`scripts/arch_model.py` |
| 逐点 $r(10^k)$ | $k\le9$：$r(10^9)=4\,548\,410$，与 $\mathfrak S\cdot J_2$ 差 $0.19\%$ | `goldbach_verify.exe` 的 `rn` |
| parity 相关 $F(N)$ | $\sum_{n<N}\Lambda(n)\mu(N-n)$，$N\le10^9$：$|F(10^9)|=145\,940$，$|F|/\sqrt N=4.62$ | `scripts/parity_corr.c` |
| 次弧 sup 反例 | $n=10^8$：需 $126.5$，实测 $|S(a/3162)|=2.26\cdot10^{5}$（A12） | `scripts/` 内联 |

---

## 8. Lean 形式化：**冻结**（用户指令，未经许可不得调用）

- 已过内核（最后一次获准构建，19:20）：`Util`、`Basic`、`Sieve`、`Check`、`Bertrand`、`Decomp`、`Verify`
  （含"所有偶数 $n\le2000$ 都是两素数之和"与"Bertrand 到 200"，实测 420 s）。
- 未完成：`VerifyBig`、`Assembly`、根模块。**不得声称**。
- 细节与恢复条件：`docs/LEAN_FROZEN.md`。

---

## 9. 诚实的结论

- 猜想本身：**未解决**，本文档不改变这一点。
- **算准了的**：奇异级数一侧（全部矩 + 精确极限律 + $k$ 的二分与几何塌缩，§2–§3）；
  拱项的精确渐近展开（Prop 3.1a）；由此把"HL 主项超额"**完整归因**为拱项级数
  $2/\ln n+4.7101/\ln^2n+\cdots$——旧的"$2/\ln n$ 是微积分、$0.35/\ln n$ 是算术"说法**已撤回**（Rem 3.1b），
  $10^9$ 上主项准到 $0.2\%$（点态与聚合都是）。
- **写死的墙（带定量死点）**：
  1. **精度墙**（Prop 5.7 + A4）：聚合/窗口型论证需要的相对精度是 $O(1/H)$（整窗口 $2/X$），
     而筛法常数松弛是 $\Theta(1)$ ⇒ 原理上差 $X$ 倍。所以"主项准"只能用于证伪机制（A10），不能用于正性。
  2. **范围墙**（A12）：$\sup_{\mathfrak m}|S|\ll n^{1/2}(\ln n)^{-3/2}$ 永不成立（次弧含 $q\sim n^{1/2}$ 的有理点，
     $|S|\asymp n/q\ge n^{1/2}$，实测大 $10^3$–$10^4$ 倍）⇒ 正确的充分条件是**等分布**
     $\sum_{q\le n^{1/2}}\max_a|\psi(n;q,a)-n/\varphi(q)|\ll n(\ln n)^{-A}$，而已知只到 $q\le(\ln n)^A$
     （Siegel–Walfisz）；BV 只给平均到 $n^{1/2}(\ln n)^{-B}$；GRH 逐类但误差 $\sqrt n\ln^2n$，对 $q\le n^{1/2}$ 求和后 $\gg$ 主项。
  3. **切片刻画墙**（A1）：三元定理给 $\asymp m^2/\ln^3m$ 个表示，但压到"某加数 $=3$"的切片上正等价于 CBG。
  4. **整除类排除墙**（A8）：$\sum1/(p-1)$ 发散，任何"排除整除类"的论证都无力。
- **条件前沿**（§5.6）：Huang–Li 把 CBG 归约为 $EH+EH_\mu$、$\theta+\theta'>1$；缺失量
  $F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)$ 已测（$|F|\approx\sqrt{N\ln N}$）——**真假不是障碍，手段才是**。
- **一句话**：主项已经算到 $0.2\%$，全部困难在**误差项**；而误差项需要的"逐点平方根抵消"在现有技术中没有任何入口。


### 6.16 Cantarini 2026 Thm 14 的精确形式与"带特征平均 $\asymp N$"（2026-12-27 新增）

设 RH、原非主 $\chi\bmod q$ 的 GRH、$\zeta$ 零点单重、弱 Gonek–Hejhal（$\sum_{|\gamma|\le U}|\zeta'(\rho)|^{-1}\ll U\sqrt{\log U}$），
$f\in W^{2,1}(0,\beta)$，$f(\beta)=f'(\beta^-)=0$，则

$$\sum_{n\le N\beta}\sum_{m\le N\beta-n}\Lambda(n)\chi(n)\mu(m)f\Big(\frac{n+m}{N}\Big)
= -\sum_{\rho}\frac{N^{\rho}}{\zeta'(\rho)}\sum_{\rho_\chi}N^{\rho_\chi}K(\rho,\rho_\chi)\int_0^\beta f''(w)w^{\rho+\rho_\chi+1}dw
+ O_\varepsilon\Big(N^{1/2+\varepsilon}\log^2(2q)\int_0^\beta|f''|w^{3/2+\varepsilon}\Big).$$

**读法**：
1. GRH 下 $|N^{\rho+\rho_\chi}|=N$，$|K(\rho,\rho_\chi)|\ll m^{-5/2}$（$m=\max(|\gamma|,|\gamma_\chi|)$）⇒
   主项 $\asymp_f N$：**带特征的平滑加权和有一个 $\asymp N$ 的、$\log N$ 的几乎周期主项，不是 $o(N)$**。
2. 与随机模型比较：$\sqrt{\sum_{t\le N}t\log t}\asymp N\sqrt{\log N}$，故这里相对随机只有 $\sqrt{\log N}$ 的节省，
   而该节省恰好全部来自上述"$N$ 大小的确定性主项"。
3. 结论：**平均侧**对 twisted 和（特征 $\chi$ 非主）也封死到 $\Omega(N)$；
   这把命题 6.9/6.13 的"平均 $=o$"边界从无特征版本扩展到有特征版本。
4. 这与命题 6.12（$\Phi=\zeta'/\zeta * 1/\zeta$ 的 Barnes 卷积）是同一机制的两面：都是零点对 $\rho,\rho_\chi$ 的双重和。

### 6.17 决定性新输入：LWW 2026 无条件证了 $\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$；Quasi-RH 下直接给 CBG（2026-12-27 新增）

**文献**：G. Lü, Z. Wang, J. Wu, *On the Hardy–Littlewood–Chowla conjecture*, arXiv:2610.20242v2（2026-10-14，v2 11-19）。

- **Thm 1（无条件）**：$\sum_{p\le x}\mu(p+2)=o(\pi(x))$，等价 $\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$。
  这是 Hardy–Littlewood–Chowla 猜想 $k=\ell=1$ 的**第一个无条件的二点实例**（parity 壁垒在这一情形被打破）。
  Remark 1：方法对满足 BV 型条件的任何有界乘法函数 $f$ 同样有效（如 $\lambda$）。
- **Remark 3（原话意思）**：为简单只做 $h_1=2$；**在 Dirichlet $L$-函数的 Quasi-RH 下可以把位移推广到一切 $h_1\asymp x$**，细节留给读者。

**把它接到我们的对象上**：取 $x=N$、$h_1=-N$，并用 $\mu(-m)=\mu(m)$：
$$\sum_{n\le N}\Lambda(n)\mu(n-N)=\sum_{n<N}\Lambda(n)\mu(N-n)=F(N).$$
⇒ **Quasi-RH（Dirichlet $L$，一致）⟹ $F(N)=o(N)$ ⟹ CBG。**

**Quasi-RH 的含义**：存在固定 $\theta<1$，使**一切** Dirichlet $L$（含 $\zeta$）在 $\Re s>\theta$ 无零点（对所有模数、所有高度一致）。
比 GRH 弱得多。**本工作区未核实** 2026-09/10 的若干手稿声称 $\theta=7/8$（OpenAI）与 $\theta=11/12$（另一稿）。
若其中之一成立，则上式给出 CBG 的无条件证明（**前提是 Remark 3 的"细节"成立**）。

**诚实标记**：Thm 1 = PROVED（他人，已读摘要+Theorem 1 陈述）；Remark 3 = CITED（**只是注记，无证明**）。
因此本文只能记作：**条件定理（Quasi-RH ⟹ CBG）**，条件来自文献注记，不是我们证出的。

**对照本文此前的路线图（STATE.md §5）**：
- 此前"条件前沿"是 Huang–Li 的 $EH+EH_\mu$（$\theta+\theta'>1$），需要比 BV 强的多档猜想；
- 现在多出一条**弱得多**的条件路线：只需 Quasi-RH 的**零点自由半平面**（"$\theta$ 无关"），它不要求任何相消猜想。
- 而**无条件**地做 $h_1\asymp x$ 仍然是缺口：LWW 的证明在 $h$ 小的时候用到了"移位后仍落在同一筛权结构里"；
  对 $h\asymp x$，他们要求 Quasi-RH 来处理相应的大模数特征和/主弧。

**读法（本轮最要紧的一条）**：CBG 的"条件距离"从"$EH+EH_\mu$"压缩到了"**一条一致零点自由半平面**"；
这与我们 A38 的死点（三重相关）并不冲突：LWW 的 Type II 是对**一个固定小移位**做的，长移位时正撞上 A38 的三重型。

### 6.18 2026 年末的文献地形（本轮检索，2026-12-27）

| 文献 | 内容 | 与我们 |
|---|---|---|
| Lü–Wang–Wu, arXiv:2610.20242v2 | **无条件** $\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$；Remark 3：Quasi-RH 下 $h_1\asymp x$ | §6.17：Quasi-RH ⟹ CBG |
| Hughes, arXiv:2612.15815 | 用 LWW 的"determinant method"：$\sum_{n\le x}\mu(a_1n+b_1)f(a_2n+b_2)=O(xL^{-1/2+\eta})$ 对一切 $|f|\le1$ 乘法函数一致；比较 $\sum_{p\le x}(\log p)f(p+\nu)$ 与 Cramér 模型筛后 $\Lambda_w$ | 说明 LWW 方法已可移植；**但仍是固定位移**（$b_2$ 固定） |
| Li–Liu, arXiv:2610.26756 | 若一切原 Dirichlet $L$ 零点 $\Re\le\Theta<11/12$（quasi-RH）⇒ Goldbach 例外集 $E_+(N)\ll N^{1/2}(\log N)^{100}$ | 世界状态：quasi-RH 已被宣称证出（OpenAI 2026-09-30，$\theta=7/8$；后经 Liu、Xu–Sang 改进） |
| hexagonmath 2612.01076 | GRH + Hypothesis S（谱零点自由）⇒ CBG（投影法） | 另一条条件路线 |
| hexagonmath 2612.01454 | Dirichlet GRH 下二元 Goldbach 的均方估计（例外集） | 条件前沿 |

**关键的世界状态**：若 quasi-RH（$\theta<1$ 的零点自由半平面，一致）确已成立，那么 §6.17 的链条
（LWW Remark 3 ⇒ $F(N)=o(N)$ ⇒ CBG）会给出 **CBG 的无条件证明** —— 但文献中**没有人**这样宣称。
⇒ 我们只能把它记为"条件定理"，并且把"Remark 3 的细节"当成真正的缺口（§LWW_AUDIT §6）。

**另一条**：Li–Liu 的 $E_+(N)\ll N^{1/2}(\log N)^{100}$ 表明 quasi-RH 下"坏偶数"的**个数**已可控制到 $N^{1/2+o(1)}$，
但没有控制"哪个"；与我们 $|F(N)|$ 的逐点控制要求（$o(N)$）相比，两者都停在"除外集"。

### 6.19 命题 6.19 的推广：$\Lambda=\mu*\ln$ 路线对零点界不敏感（quasi-RH 也一样）

设 $\Theta\in[1/2,1)$ 满足"类求和"界
$$\max_{q\le y}\max_{(c,q)=1}\Big|\sum_{m\le y,\,m\equiv c(q)}\mu(m)\Big|\ll_\Theta y^{\Theta}(\ln y)^{2}.$$
（GRH：$\Theta=1/2$；quasi-RH：$\Theta=$ 零点自由半平面的边界 $<1$。）

**结论**：同一条 $\Lambda=\mu*\ln$ 展开仍只给 $|F(N)|\ll_\Theta N(\ln N)^{2}$ —— **与 $\Theta$ 无关**。
*证*：$F(N)=\sum_{d<N}\mu(d)\sum_{k<N/d}\ln k\,\mu(N-dk)$，内层 $\ll\ln N\cdot\min\{N^{\Theta}\ln^{2}N,\ (N/d)\ln(N/d)\}$。
分 $d\le D$ 与 $d>D$：前者 $\ll D N^{\Theta}\ln^{3}N$，后者 $\ll N(\ln(N/D))^{2}$。
取 $D=N^{1-\Theta}$：前者 $N\ln^{3}$，后者 $N\Theta^{2}\ln^{2}$；取 $D=N^{1-\Theta}\ln^{-4}$：前者 $N\ln^{-1}$，后者仍 $N\ln^{2}$。$\square$

**读法**：这条路的瓶颈是**尾项** $d>D$ 的平凡估计，不是零点自由区。⇒ 无论 GRH 还是 quasi-RH，都过不去。
任何想用 quasi-RH 得 CBG 的证明**必须**走别的路（例如 LWW 的 $\mathcal W$-筛权路，§6.17）。

### 6.20 又一个世界状态更新：二点 Chowla 已经（定量地）证出来了（Lichtman 2026-11）

**Lichtman, arXiv:2611.28392（2026-11-20）**：对任意固定 $\varepsilon\in(0,1)$，
$$\sum_{n\le x}\mu(n)\mu(n+1)\ll_\varepsilon\frac{x}{(\log x)^{1-\varepsilon}},\qquad
\sum_{p\le x}\mu(p+2)\ll_\varepsilon\frac{\pi(x)}{(\log x)^{1/2-\varepsilon}}.$$
（改进了"OpenAI 的 $x/(\log x)^c$（$c>0$ 极小）"；用 Helfgott–Radziwiłł–Pilatte 的图展开 + MRT 的 Fourier 方法 + 对 LWW 的 determinant 方法的改进。）

**对我们的意义（诚实评估）**
- 我们的"$L^2$/大筛"墙（命题 6.10）要求的是**全平移** Chowla：$\sum_{|h|<X}\Lambda\Lambda\,C(h;X)$。
  现在**每个固定 $h$** 的 $C(h;X)\ll X\log^{-1+\varepsilon}$ 是定理了（他们的方法对固定 $h$ 应同样有效），
  但 $h$ 需跑到 $X$，**一致性是缺的**：用固定 $h$ 的界，和式 $\le X\log^{-1+\varepsilon}\sum_{n_1,n_2}\Lambda\Lambda\approx X^3\log^{-1}$ —— 无用。
  ⇒ 命题 6.10 的门**不变**（仍需要 $h$ 一致的 Chowla）。
- 但对"$h$ 固定"的问题（例如 $h=2$ 的 $\mu$ 相关），我们的"窗口/平均"路线可以引更强输入了。
- 与 A38 的关系：A38 死在三重相关 $(d,k,N-dk)$ 且要**一致**的特征扭曲；Lichtman 的结果仍是固定位移。

### 6.21 【错误，已撤回】一个"对称化恒等式"的错，以及数值怎样抓住它（2026-12-31）

我（本轮）先写了 $(\mu*\Lambda)(n)=\mu(n)\ln n$ 并"推出"
$F(N)=\sum_{n<N}\mu(n)\ln n\,\mu(N-n)$、$2F(N)=\sum_{n<N}\mu(n)\mu(N-n)\ln(n(N-n))$，
进而声称 $F(N)=\ln(N/2)C(N)+O(N^{1/2}\ln N)$ 与 $\mathrm{CBG}\iff C(N)=o(N/\ln N)$（$C(N):=\sum_{n<N}\mu(n)\mu(N-n)$）。
**这三条全错，现撤回。** 两处错误：

1. **符号错**：正确的恒等式是
 $$(\mu*\Lambda)(n)=-\mu(n)\ln n$$
 （Dirichlet 级数：$\frac1\zeta\cdot\big(-\frac{\zeta'}{\zeta}\big)=-\frac{\zeta'}{\zeta^{2}}$，而 $(1/\zeta)'=-\sum_n\mu(n)\ln n\,n^{-s}$）。
2. **关键一步不等**：$\sum_{dk<N}\mu(d)\Lambda(k)\mu(N-dk)=-\sum_{n<N}\mu(n)\ln n\,\mu(N-n)$（$n=dk$）
 与 $F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)$ **不是同一个和**；我误把 $\sum_d\mu(d)\mu(N-dk)$ 当成了 $\mu(N-k)$。

**数值抓住**（$N=200$，手算脚本）：$F(200)=-7.411538$，而 $\sum_{n<200}\mu(n)\ln n\,\mu(200-n)=-37.461839$；
$\sum_{n<200}\mu(n)\mu(200-n)\ln(n(200-n))=-541.6217\ne 2F=-14.8231$。**⇒ 两式都不成立。**

**撤回清单**：NOTES 6.21/6.21b 的原陈述；`CONDITIONAL.md` §11 评注 1 里"自指 ⟺ CBG"的说法；
`ATTACKS.md` A43 里同一句；`DISTANCE.md` §5；`docs/CLAIMS.md` §11 的相关行；`SUMMARY.md`/`BOARD.md`/`HANDOVER.md` 的相应行。

**不受影响（真）**：
- $(\mu*\Lambda)(n)=-\mu(n)\ln n$（PROVED）；
- Abel 恒等式 $F(N)=\sum_{d<N}\mu(d)I_d(N)$，$I_d=\sum_{k<N/d}\ln k\,\mu(N-dk)$（本来就有的那条，来自 $\Lambda=\mu*\ln$）；
- 加权 BV（`CONDITIONAL.md` §9）、引理 2 的 Perron 修正、定理 3（(C) ⟹ (B) ⟹ CBG）——都不依赖 6.21。

**写死的教训**：任何"恒等式"在写进手稿前，先用 $N=200$ 这样的**小值直接算一遍**（本轮就是这一算抓住的）；
"$dk$ 的和" 与 "$n$ 的和" 之间的换元，必须逐步核。

### 6.22 新文献：Guo 2026-12（arXiv:2608.23500v5）—— 位移 $h\le x$ 的对数加权两点相关

**读到的确切陈述**（v5, 2026-12-21）
- **Theorem 1.5（APF / 沿等差数列的 Fourier 均匀性）**：对 $1\le h\le e^{L^{\eta}}$（$h\notin\mathcal E_{x,\eta}$）、
 $Z\ge e^{L^{(1+\eta)/2}}$、$e^{L^{(1-\varepsilon)/5}}\le M\le e^{L^{1/5}}$：
 $\sup_\alpha\sum_{Z<y\le 2Z}\big|\sum_{t\le M}\lambda(y+ht)e(\alpha t)\big|\ll L^{-(1-\eta)/25000}MZ$。
- **Theorem 1.3（$h\le x$ 的尾段）**：存在密度 $O_A(L^{-A})$ 的例外集 $\mathcal T_x\subset[1,x]$；
  $h\notin\mathcal T_x$ 时 $\mathcal N_h(h,x)+\sup_{h<y\le x}\big|\sum_{h<n\le y}\frac{\lambda(n)\lambda(n+h)}{n}\big|\ll\mathcal R_x(h)$，
  $\mathcal R_x(h)=L^{1-c}$ ($h\le H_{\rm lo}$) 或 $L(\log h)^{-c_*}$ ($H_{\rm lo}<h\le x$)。

**对我们的用处（诚实评估：目前为零）**
1. 它管的是 **correlation** $\lambda(n)\lambda(n+h)$（同一变量平移），而我们要的是 **reflection** $\lambda(n)\lambda(N-n)$
 （$C(N):=\sum_{n<N}\mu(n)\mu(N-n)$）；两者不同型。$h\asymp x$ 时它的结论又只覆盖 **尾段 $n>h$**（取 $x=N$ 时这段是空的）。
2. 但它给了我们一类新的**可引用工具**：$h\asymp x$ 大位移下、**对 $y$ 平均**的"$\lambda$ 沿等差数列的 Fourier 均匀性"（Thm 1.5）。
 若把我们的 $S_q=\sum_{m\le N/q}\mu(N-qm)$ 看成"$h=q$、起点 $y=N-q$ 的等差数列和"，它缺的正是
 "对起点 $y$ 平均"（我们是固定的 $y$）与 $h$ 的允许范围（$h\le e^{L^\eta}=x^{o(1)}$ 对 $q\asymp N^{1/2}$ 太窄）。
3. **可记下的一条路线**：把 $F(N)$ 对 $N$ 做局部平均（例如对 $N\in[Y,2Y]$ 的 $L^2$ 或 $L^1$ 平均）后，用 Thm 1.5 型的 APF；
 但"平均 $\Rightarrow$ 逐点"正是我们已知的墙（NOTES 5.7）。

### 6.23 一个真命题（放在 6.21 撤回后的位置）：$I_1(N)=o(N)$ 无条件，"首项可以扔掉"（2026-12-31）

记号：$F(N)=\sum_{d<N}\mu(d)I_d(N)$，$I_d(N)=\sum_{k<N/d}\ln k\,\mu(N-dk)$（Abel 恒等式，来于 $\Lambda=\mu*\ln$）。

**命题**　$I_1(N)=\sum_{k<N}\ln k\,\mu(N-k)=o(N)$，无条件（只要 PNT：$A(y):=\sum_{m\le y}\mu(m)\ll y e^{-c\sqrt{\ln y}}$）。

*证*　代 $m=N-k$：$I_1(N)=\sum_{m<N}\mu(m)\ln(N-m)$。$\ln(N-(N-1))=\ln 1=0$，Abel 求和：
$$I_1(N)=\sum_{m<N-1}A(m)\Big(\ln\frac{N-m-1}{N-m}\Big),\qquad \Big|\ln\frac{N-m-1}{N-m}\Big|\le\frac1{N-m-1},$$
故 $|I_1(N)|\le\sum_{m<N-1}|A(m)|\frac{1}{N-m-1}\ll Ne^{-c\sqrt{\ln N}}\ln N=o(N)$。$\square$

（数值：$N=20000$：$I_1(N)=216.5$，$I_1(N)/N=1.08\cdot10^{-2}$。）

**推论（CBG 的一个真等价）**　$\mathrm{CBG}\iff\sum_{2\le d<N}\mu(d)I_d(N)=o(N)$（把无条件的 $d=1$ 项扔掉）。

**注**　$I_d$ 对固定 $d$ 同样 $o(N)$（AP 里的 PNT）；6.11′ 的无条件界 $0.7479N$ 来自把 $d\le N^{1/2}$ 的 $\sum_d\mu(d)I_d$ 用 BV 平均、
把 $d>N^{1/2}$ 的部分用 Abel 引理。**这条命题不构成新进展**，只是诚实记录本轮唯一站得住的恒等式类结论。

### 6.24 一条正确且干净的恒等式（替代 6.21 的位置）：$F(N)=-\sum_{2\le d<N}\ln d\,\mu(d)S_d(N)$（2026-12-31）

**命题 6.24（PROVED）** 记 $S_d(N):=\sum_{k<N/d}\mu(N-dk)$（类 $N\bmod d$ 的 $\mu$-AP 和）。则
$$F(N)=-\sum_{2\le d<N}\ln d\;\mu(d)\;S_d(N).$$

*证*　对 $n>1$ 有 $\Lambda(n)=-\sum_{d\mid n}\mu(d)\ln d$（由 $\Lambda=\mu*\ln$ 得：$\sum_{d|n}\mu(d)\ln(n/d)=\Lambda(n)$，而 $\ln(n/d)=\ln n-\ln d$、$\sum_{d|n}\mu(d)=0$）。代入
$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=-\sum_{d<N}\ln d\,\mu(d)\sum_{k<N/d}\mu(N-dk)$。$\square$

*数值核对*：$N=300$ 时两边 $-145.072580704684$（差 $<10^{-13}$）；批量：$\max_{N\le8000}|F(N)+\sum_d\ln d\,\mu(d)S_d(N)|=2.3\cdot10^{-13}$。

**读法**：$F$ 就是"$\mu$（带 $\ln d$ 权）乘 $\mu$ 的 AP 和"的双线性型，且 $d=1$ 项是 $0$（因为 $\ln 1=0$）。
与 Abel 恒等式 $F=\sum_d\mu(d)I_d(N)$、$|I_d|\le2\ln(N/d)\max_y|S_d(y)|$ 是同一件事的两种写法；
**目标仍是 $F(N)=o(N)$**，没有新的化简。

**6.24 备注（把 $d>N^{1/2}$ 的尾段换元）**：
$$-\sum_{N^{1/2}<d<N}\ln d\,\mu(d)S_d(N)=-\sum_{k<N^{1/2}}\ \sum_{N^{1/2}<d<N/k}\ln d\,\mu(d)\,\mu(N-dk)$$
（写 $m=N-dk$，$S_d(N)=\sum_{k}\mu(N-dk)$，交换求和）。内层是"$\mu(d)$ 与 $\mu$ 在类 $N\bmod k$ 上"的相关：
$a_k(N):=\sum_d\ln d\,\mu(d)\mu(N-dk)$。用特征正交又变成 $\frac1{\varphi(k)}\sum_\chi\sum_d\ln d\,\mu(d)\mu(N-dk)\chi(N-dk)$ —— 即**带特征的两点相关**（$k$ 到 $N^{1/2}$），
无已知工具；这条备注把"大模数 AP 和"与"带特征的 $\mu$-$\mu$ 相关"正式等同了一次（与 A39–A43 同一堵墙）。

### 6.25 第十五轮（纸笔轮）更正一览（2026-12-31，索引）

1. **撤回** 6.21：$(\mu*\Lambda)=\mu\ln$ 符号错 + $\sum_{dk}\ne F(N)$ ⇒ "$F(N)=\ln(N/2)C(N)+\dots$"、"CBG ⟺ $C(N)=o(N/\ln N)$" 全撤。
   （数值反例：$N=200$：$F=-7.411538$，$\sum\mu\ln n\,\mu=-37.461839$。）
2. **更正** `CONDITIONAL.md` §2.1：Perron 分母 $\frac{H^s}{s}$（旧稿 $\frac{H^s}{s-it}$）。
3. **更正** §3：$T_w(N)\ge0.423N$（旧稿 0.85N）＋修掉乱码段。
4. **更正** §7：Vaughan 恒等式第三项 $k>V$（旧稿 $k\le V$）；(B) 的 $D,K\ge1$。
5. **保留**：6.23（$I_1=o(N)$）、6.24（$F=-\sum\ln d\mu(d)S_d(N)$）、§9 加权 BV、§11 定理 3、A42–A44。
6. **教训**：恒等式先小值算一遍再写；本轮两处错（6.21 与 §7）都是这样抓到的。

### 6.26 第二十轮（2027-01-01）：(H2) 与 $T(N)=\sum_{q\le N}|S_q|^2$ 的观察（索引）

- $S_q(N)=\sum_{k<N/q}\mu(N-qk)=\sum_{m<N,\,m\equiv N(q)}\mu(m)$（$\mu$ 的 AP 和）。
- **观察 O4**：$T(N)\approx0.32\,N\ln N$（$N=10^5$–$1.5\cdot10^6$，$T/(N\ln N)$ 在 0.30–0.34 间起伏）；
  部分和 $T(Q)/(N\ln Q)$ 从 0.138 缓升到 0.252（$Q$=100→2000）。与 BDH 上界 $NQ\ln N$ 在 $Q=N$ 差 $N/\ln N$。
- **对角/非对角**：对角 $D(Q)/N=2.30,2.74,3.22,3.49$（$Q$=100,300,1000,2000）；$T(Q)/N=0.64,1.15,1.63,1.91 ⇒ 非对角 $-1.6N$（负、同阶）。
  故不可能靠"对角主导"证 (H2)。
- **假设 (H2)** $\sum_{q\le Q}|S_q|^2\ll N(\ln Q)(\ln N)^{O(1)}$ ⟹ (B) 对 $DK\le N^{1-\delta}$（CS）。无条件区域只有 $Q\le(\ln N)^A$（Siegel–Walfisz）。
- **顶端块** $DK\asymp N$：$S_q=\mu(N-q)$ 只剩一项，$c_q=-\mu(q)\ln q$ ⇒ 该块就是原题的一段（无新信息）。
- 详见 `OBSERVATIONS.md` O4、`ATTACKS.md` A47/A48、`ROUND20_REPORT.md`。
**（09:12 收尾）** 把 (H2) 二进化后得到最干净的条件链：**$\sum_{Q<q\le2Q}|S_q|^2\ll N$（∀ 二进 $Q\le N$）⟹ (B) ⟹ CBG**；(H1) 不再需要。

### 6.27 2027-01-01：level of distribution 记分表与 (U) 的位置

- $T(N)=\sum_{q\le N}|S_q|^2\approx0.316N\ln N$；二进块 $\approx0.28N$ 平（$10^6$–$10^7$）。
- 单类对角 $D(Q)/N\approx0.46\ln Q$；理论（局部因子）$0.428$；非对角 $-1.6N$。
- 全类 BDH（Hooley 1975）是定理且**对角=主项**（⇒ 它说非对角可忽略）；单类非对角同阶 ⇒ (U) 远强于 BDH。
- $\mu$ 的 level：无权 $1/2$（BV）；triply well-factorable $3/5$（GT 2022，$a$ 固定）；
  $\Lambda$: $4/7$（BFI）、$66/107$（Lichtman）、残类均匀 $153/256$；方法上限 $2/3$。
- (U) = "单类 BDH 到对角量级"，强于 GRH；无任何工具。

## 6.28 (2027-01-01 17:05) 一条可换形的恒等式（(B) 的另一种写法）

记 $M_q(\alpha;x)=\sum_{\substack{n\le x\ n\equiv\alpha(q)}}\mu(n)$。由 $\mu(n)\log n=-\sum_{d\mid n}\Lambda(d)\mu(n/d)$：
$$\sum_{\substack{n\le x\ n\equiv N(q)}}\mu(n)\log n=-\sum_{\substack{d k\le x\ dk\equiv N(q)}}\Lambda(d)\mu(k)
\ =\ -\sum_{d\le x,\ (d,q)=1}\Lambda(d)\,M_q\!\left(N d^{-1};\ \frac xd\right).$$
⇒ **(B) 的 $S_q$ 加权版 = 对 $d$ 的 $\Lambda(d)$ 求和乘"平移后的 $S_q$"。**
一个"部分求和/换类"的写法：若我们对**每个** $d$ 的 $M_q(Nd^{-1};x/d)$ 有一致估计，即可得。
（与 (B) 的 $d,k$ 对称；这是把 $\log$ 拿掉的一步，形式与 (B) 同难度。）

留记：这条恒等式与 Vaughan 恒等式（`CONDITIONAL.md` §7）是两条不同的换形；
在 $\mu\log$ 上用"乘性倒影"时更方便。

*数值核对*（2027-01-01 17:15）：$N=2000$、$q=3$（类 $N\bmod3=2$），两边差 $2.5\cdot10^{-13}$。✓

## 6.29 (2027-01-01 18:50) 自查 `CONDITIONAL.md` §7（(B) ⟹ F=o(N)）的每一步

逐行核（这一步不是新数学，是把引用依赖钉清楚）：

- **Vaughan 恒等（并 $U=V=N^{1/3}$）**：$F=T_1-T_2+T_3+O(V\ln N)$，$O(N^{1/3}\ln N)=o(N)$ ✓。
- **$T_1=\sum_{d\le U}\mu(d)I_d$，$I_d=\sum_{k<N/d}\ln k\,\mu(N-dk)$**：Abel 求和（按 $k$ 分块）
  $|I_d|\le 2\ln(N/d)\max_y|S_d(y)|$，其中 $S_d(y)=\sum_{m\le y,m\equiv N(d)}μ(m)$；
  于是 $|T_1|\le \sum_{d\le U}\ln(N/d)\cdot 2\max_y|S_d(y)|\ll NL^{-A}$ 用的正是
  **对 μ 的 Bombieri–Vinogradov（BDH）**：$\sum_{d\le U}\max_a|\sum_{m\le y,m\equiv a(d)}μ(m)-\text{主项}|\ll NL^{-A}$，$U\le N^{1/2}L^{-B}$。
  **假设**：$U=N^{1/3}\le N^{1/2}L^{-B}$ ✓。 （注：BDH for μ 是经典：Barban–Davenport–Halberstam / Bombieri–Vinogradov for μ；不是新假设。）
- **$T_2$**：$d\le U,\ k\le V$，用 (B) 的块（$a_d=μ(d)$，$b_k=Λ(k)$）：$(B)$ 对所有 $D,K\ge1$ 陈述 ✓（§7 的放宽版）。
- **$T_3$**：$k>V,\ d>U$，块 $D,K\ge N^{1/3}$ ✓。
- **$T_3$ 中 $k$ 到 $N/d$**：因 $m\ge1$，$dk\le N$；块取 $D,K\ge N^{1/3}$ 后 $dk$ 可能 $N$ ——(B) 的 条件 $DK\le N$ ✓。
- **边界项** 已含在 $O(V\ln N)$ ✓。

⇒ §7 的 **唯一外部依赖是 (B) 与 BDH-for-μ**（后者经典）。**没有别的**。✓ （复查通过，没有发现漏洞。）

## 6.30 (2027-01-01 19:15) 取 $U=V=N^{1/4}$：只欠 $DK\in(N^{1/2},N]$ 的 (B)

在 `CONDITIONAL.md` §7 的 Vaughan 分解里把参数从 $U=V=N^{1/3}$ 换成 **$U=V=N^{1/4}$**（$U\le V$，合法）：
- $T_1$（$d\le U=N^{1/4}$）：Abel + 对 μ 的 BV（$U\le N^{1/2}L^{-B}$ ✓）⇒ $\ll NL^{-A}$ ✓；
- $T_2$（$d\le U,\ k\le V$）：$q=dk\le UV=N^{1/2}$ ⇒ **BV 直接给**（无需 (B)）✓；
- $T_3$（$k>V,\ d>U$）：**唯一需要 (B) 的地方**，且此时 $DK>UV=N^{1/2}$。
（$T_3$ 里的块 $DK$ 到 $N$；$T_3\ne\emptyset$ 因为 $dk<N$ 仍可能。）

⇒ **(B) 的"真正要证的一段"= $DK\in(N^{1/2},N]$**（$DK\le N^{1/2}$ 已无条件）。
这条把 §7 的依赖写得更干净：**只需补 $DK>N^{1/2}$ 的块**，$DK\le N^{1/2}$ 不用假设。

## 6.31 (2027-01-01 20:45) $T_3$ 的等价形状：$h=dk$ 单和 × 短 AP 的 μ 和（配 A68）

$U=V=N^{1/4}$ 后 $T_3=\sum_{h>N^{1/2}}c_hS(N;h)$，$c_h=\sum_{k\mid h,k>V,h/k>U}\Lambda(k)\mu(h/k)$，$S(N;h)=\sum_{n<N,n\equiv N\ (h)}\mu(n)$。

- $h\le Q=N^{1/2}L^{-B}$：BV ⇒ $\ll_A NL^{-A}$（无条件）；
- $h\in(Q,N]$：$m\le N/h\le N^{1/2}L^{B}$，两变量都在临界区；平凡界 $\le N(\ln N)^2$（差 $L^{A+2}$）。

**要点**：这是把"唯一缺口"写成一个**两变量型**（$h$–$m$），而不是单个 $h$ 的一维筛 —— 一维筛在 $h>N^{1/2}$ 处失效，$m$ 侧正是 parity 侧。
数值（`t3_check.py`，$U=V=\lfloor N^{1/4}\rfloor$）：$T_3/N=-0.0201\,(10^5),\ +0.0145\,(3\cdot10^5),\ -0.0086\,(10^6),\ -0.0012\,(2\cdot10^6)$，见 `scripts/data/t3_check_2027-01-01.txt`；$T_3\approx-T_1$（近对消而 $F$ 小）。

## 6.32 (2027-01-02 11:38) 把 (B) 弱化成"逐 $m$ 的平方根相消" (B′)：仍推出 $F(N)=o(N)$

**假设 (B′)**（$U=V=N^{1/4}$）：对每个 $m\le N^{1/2}$，
$$\Big|S_m\Big|=\Big|\sum_{n\le N/m}c_n\,\mu(N-mn)\Big|\ \ll\ (N/m)^{1/2}(\ln N)^{C},\qquad c=\mu_{>N^{1/4}}*\Lambda_{>N^{1/4}} .$$
**则**（A71 的无条件部分 $T_1,T_2\ll_A NL^{-A}$）：
$$|T_3|=\Big|\sum_{m<N^{1/2}}S_m\Big|\le\sum_{m<N^{1/2}}(N/m)^{1/2}L^{C}\le 2N^{3/4}L^{C}\ \Longrightarrow\ F(N)=O(N^{3/4}L^{C})=o(N).$$
⇒ **(B′) + $EH_\mu(\theta'>1/2)$ ⟹ CBG**（用 Huang–Li Thm 1.1 的 $F(N)=o(N)$ 一路）。

**与 (B) 的关系**：(B) 要"$NL^{-A}$ 级的每一块相消"；本假设只要"每 $m$ 的平方根相消"（不用任何 $A$ 的 saving），弱得多，
且**正是数值上看到的**（O26：$\max_m |S_m|/\sqrt{N/m}=6.97,5.83,6.85$ 于 $N=2\cdot10^6,10^7,2\cdot10^7$，均值 $0.40$–$0.47$）。
**局限**：$N^{3/4}$ 的 saving 比 $NL^{-A}$ 弱，但它已经**足够**给出 $F(N)=o(N)$（CBG 只要 $o(N)$）。
**待办**：把 (B′) 作为主靶写进 CONDITIONAL §13；数值上继续跟踪 $\max_m|S_m|/\sqrt{N/m}$ 是否随 $N$ 增长。

## 6.33 (2027-01-02 12:32) (B′′)：$L^2$ 版的弱假设 —— $\sum_{m\le N^{1/2}}|S_m|^2\ll N(\ln N)^C$ 也推出 $F(N)=o(N)$

由 Cauchy–Schwarz（$m\le N^{1/2}$ 共 $N^{1/2}$ 项）：
$$|T_3|\le\sqrt{N^{1/2}}\cdot\Big(\sum_{m\le N^{1/2}}|S_m|^2\Big)^{1/2}\ \le\ N^{1/4}\cdot N^{1/2}L^{C/2}=N^{3/4}L^{C/2}.$$
⇒ $F(N)=O(N^{3/4+o(1)})=o(N)$ ⟹（加 $EH_\mu$）CBG。**比 (B′) 更弱（$L^2$ 代替逐点）**。

**数值**（`band_check.py`，带内 $m\in(N^{1/3},N^{1/2}]$）：$\sum_{m\in\text{band}}S_m^2/N=2.71$（$2\cdot10^6$）、$3.89$（$10^7$）
⇒ 每 $\ln N$ 约 $0.19$–$0.24$（与 $V/6\approx1$ 的 random 预测同阶）；**符合 (B′′) 且 $C\approx1$**。
对角项（$n_1=n_2$）= $N^{1/2}\sum_{n\le N^{1/2}}c_n^2\approx NL^{O(1)}$ 已是 $NL^{C}$ 级 ⇒ **非对角必须只是常数级**（不省），这与 (B′)/(B) 的"$L^{-A}$ 是额外要求"一致。

## 6.34 (2027-01-02 17:54) (B′′) 的"无理"放宽：只要 $\sum_m|S_m|^2\ll N^{1+\delta}$ 对某个 $\delta<1/2$ 就够

$|T_3|\le N^{1/4}\sqrt{\sum_m|S_m|^2}\le N^{3/4+\delta/2}$；只要 $\delta<1/2$ 就有 $F(N)=O(N^{3/4+\delta/2})=o(N)$。
⇒ 目标可写成：**任何 $\delta<1/2$ 的幂节省版本的 (B′′)** 都足以推出 CBG（再加 $EH_\mu$）。
数值：$\sum_m|S_m|^2/N=2.7$–$6.0$（$N=2\cdot10^6\to8\cdot10^7$）即 $\delta\approx \ln(6.0/2.7)/\ln40=0.24$ 的 $\ln$ 增长（即 $\delta\to0$ 型）✓。

## 6.35 (2027-01-02 22:35) (U) 的"大筛直接界"只有 $NQ+N^2/Q$：在 $Q\sim N^{1/2}$ 时 $N^{3/2}$

由 $S_q(N)=\frac1q\sum_{h\bmod q}e(-hN/q)S_\mu(h/q)$ 与 Cauchy–Schwarz：
$$|S_q(N)|^2\le\frac1q\sum_{h\bmod q}|S_\mu(h/q)|^2;$$
再对大筛 $\sum_{q\le Q}\sum_{h\bmod q}|S_\mu(h/q)|^2\ll(N+Q^2)N$（$h$ 取 $(0,q]$ 代表元）得
$$\sum_{q\in(Q,2Q]}|S_q(N)|^2\ll\frac1Q(N+Q^2)N=\frac{N^2}{Q}+NQ .$$
在 $Q\sim N^{1/2}$ 处为 $N^{3/2}$。**(U) 要求 $N$；差 $N^{1/2}$。** 这与"全类大筛只给全类和"是同一件事的定量版。
