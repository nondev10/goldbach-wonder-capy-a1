# 哥德巴赫问题：一个阶段报告

**版本**：stage-1（2026-12-20）
**状态**：**二元哥德巴赫猜想（CBG）未解决。本文不声称证明它。**
**性质**：这是一份"阶段论文"：把该算的算准、把能证的证掉、把不能证的写成带定量死点的命题，
并把全部试错过程（包括被自己否证和撤回的结论）如实记下来，供后来者接续。

---

## 摘要

本文围绕二元哥德巴赫猜想做了四件事。

**(一) 把奇异级数一侧算到底。** 对每个实数 $t$，我们给出精确的 Laplace 变换与极限分布：
$$\lim_{X\to\infty}\frac2X\sum_{\substack{2\mid n\le X}}\mathfrak{S}(n)^t
=(2\mathfrak{P}_2)^t\prod_{p>2}\Bigl(1+\frac{(p-1)^t-(p-2)^t}{p\,(p-2)^t}\Bigr),$$
由此得到全部矩（$M(1)=2$ 精确、$M(2)=4.601923089$、$M(3)=12.065891346$、$M(4)=35.124920033$），
并证明 $\log\frac{\mathfrak{S}(n)}{2\mathfrak{P}_2}$ 的极限律是无穷 Bernoulli 卷积（**不是**对数正态：
方差收敛，故不存在中心极限定理）。对 $k$ 个加数的族，我们证明局部因子平均恒等于 $1$、二分定理
（$k\ge3$ 有界、$k=2$ 无界且 $\sim3.5621448\log\log X$）以及涨落随 $k$ 的几何塌缩。

**(二) 把主项的"超额"完全归因。** 我们证明奇异积分有精确渐近展开
$$\int_0^1\frac{du}{(\ln nu)(\ln n(1-u))}=\frac{n}{\ln^2n}\sum_{j\ge0}(-1)^j\frac{S_j}{\ln^jn},\qquad
S_j=\int_0^1\bigl(\ln u+\ln(1-u)\bigr)^jdu,$$
给出 $S_j$ 的闭式（含 $\pi^2,\zeta(3),\zeta(5)$），并证明该级数按 $j!$ 增长、最优截断在 $j\approx\ln n$。
用它对照 $X\le10^9$ 的精确计数，我们发现：长期被当作"算术次级项"的 $0.35/\ln n$ 根本没有——它就是
拱项的第二项 $S_2=8-\pi^2/3$。取到第二阶后，主项在 $10^9$ 上准到 $0.2\%$（点态与聚合都是）。

**(三) 把障碍写成定量命题（"六道墙"）。** 其中三道是本工作新写的：
*精度墙*（只依赖 $r\ge0$、聚合精度与逐点上界的方法，需要的精度是 $O(1/H)$，而筛法松弛是 $\Theta(1)$，
故原理上差 $X$ 倍）；*范围墙*（次弧上的 $\sup$ 型充分条件**永不成立**，实测差 $10^3$–$10^4$ 倍，
正确的形状是等分布，缺口是 $(\ln n)^A\to n^{1/2}$ 的**范围缺口**）；
以及 *中段预算*（大筛在 $Q=n^{1/2}$ 处无幂节省，BDH 是唯一无条件幂节省、仍差 $n^{1/4}$）。

**(四) 把"离猜想有多远"压缩成一个数：$x^{1/2}$。** 平均侧有严格渐近（Granville 的零点显式公式），
相对精度 $x^{-1/2+o(1)}$；逐点正性所需相对精度是 $O(1/x)$（本工作命题）。两者之比**恰好是 $x^{1/2}$**。
我们也把条件前沿写清：Huang–Li 的 $EH+EH_\mu$（$\theta+\theta'>1$）足以推出 CBG，而该缺失输入在
"对位移取对数平均"意义下已由 Tao 证明——于是缺口精确地等于"平均 $\Rightarrow$ 逐点"这一步。

**(五) 顺带得到一条干净的短区间结论，并证明它的机制极限。** 在 RH 条件下，
**每个**长度 $H\ge C(\ln x)^3$ 的区间都含 Goldbach 数（定理 6.4，输入为 Languasco–Zaccagnini 的
$O(x(\ln x)^3)$ 余项）。这不是本工作的原创机制，但它把"平均误差 → 短区间"这一步写成了可检验的形状；
更重要的是我们给出了它的**极限**：窗口内的零点相消**原理上不存在**（命题 6.5，附数值），
阈值只由冻结余项决定，而 Bhowmik–Schlage-Puchta 的无条件 $\Omega(x\log\log x)$ 说明这条机制
永远到不了 $O(1)$——要 $O(1)$ 等价于 CBG 本身。

**(六) 把"最后一步"写成一个人人都能检查的定量命题。** Huang–Li 归约下的缺失量
$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)$ 被算到了底：一阶平均无条件 $o(X^2)$（命题 6.9）；
二阶矩**恰是**全平移 Chowla 和（命题 6.10）故 $L^2$/大筛路线写死；无条件逐点上界
$|F(N)|\le c(N)N$、$c(N)=\prod_{p\ge3,p\nmid N}(1-\frac1{p(p-1)})\le0.74792$（命题 6.11）——
而这个 $c(N)$ **恰好就是** Huang–Li 定理里的损失常数 $\mathcal A(N)$（命题 6.14）。于是
$$\mathrm{CBG}\iff\inf\{c:\ |F(N)|\le cN\ \text{最终}\}=0,$$
**已证 $c\le0.74792$，实测 $c\approx2.4/\sqrt N$**（$F$ 的典型大小 $2.4\sqrt{c(N)N}$，近似高斯，相邻 $N$ 独立）。
另给出圆周法下的等价形状（CBG ⇔ 一个 minor-arc 积分 $=o(N)$，命题 6.13）与一个 $\lambda$-双线性分解（命题 6.15–6.16）。

**关键词**：哥德巴赫猜想；奇异级数；拱项展开；圆法；奇偶障碍；Elliott–Halberstam；Chowla 猜想；短区间

---

## 0. 阅读指南与诚实声明

- **本文任何地方都没有证明 CBG。** 每个带编号的陈述都标了状态：
  **PROVED**（文中给出证明）、**CITED**（引用文献，给出出处）、**NUMERICAL**（本机自写程序实测、可复现）、
  **HEURISTIC**（来自未证猜想）、**OPEN**。
- **试错过程完整保留**（§8）：被否证的路线（A9 的 $\sup$ 型充分条件）、被撤回的结论
  （"对数正态"、"$0.35/\ln n$ 的算术项"、"任何严格定理只到 $\asymp$"）都留在正文里并注明撤回理由。
  我们认为这比"只报成功"更有用：**这些死点是本报告最可复用的部分**。
- **数值只辅助理论**，不追求验证纪录。所有数值都能由附录 A 的脚本重现。
- Lean 形式化在本工作区被用户指令**冻结**；已过内核的部分见 §9，未完成的部分不作任何声称。

---

## 1. 问题、记号、归约

**CBG**：每个偶数 $n\ge4$ 是两素数之和。**TBG**：每个奇数 $n\ge7$ 是三素数之和（Vinogradov–Helfgott，定理）。

记号：$p,q,r$ 为素数；$r(n)=r_2(n)$ 为 $n=p+q$（$p\le q$）的表示数；$\Lambda$ 为 von Mangoldt 函数；
$e(\alpha)=e^{2\pi i\alpha}$；$S(\alpha)=\sum_{p\le n}\log p\,e(\alpha p)$；
$\mathfrak{P}_2=\prod_{p>2}\bigl(1-\frac1{(p-1)^2}\bigr)=0.6601618158\ldots$（孪生素数常数）；
$C_f=\prod_{p>2}\bigl(1+\frac1{p(p-2)}\bigr)=1.5147801193\ldots$；
$f$ 为乘性函数 $f(p^a)=\frac{p-1}{p-2}$（$p>2$）、$f(2^a)=1$；
$$\mathfrak{S}(n)=2\mathfrak{P}_2f(n)=2\mathfrak{P}_2\prod_{p\mid n,\,p>2}\frac{p-1}{p-2}\qquad(2\mid n).$$

**归约（PROVED）**：

1. CBG $\Rightarrow$ TBG（$n$ 奇 $\ge7$ $\Rightarrow$ $n-3$ 偶 $\ge4$）。反向不成立：TBG 是定理而 CBG 不是，
   说明"加数个数"这个提法丢失了全部困难。
2. **受限三元表述**：CBG 等价于"三素数和中含一个加数恰为 $3$ 的那一片覆盖所有偶数"。
   即 CBG 不是存在性问题而是**一致性**问题：Helfgott 给 $\asymp m^2\ln^{-3}m$ 个表示，
   压到"$r=3$"的切片上正等价于猜想本身（见 §8 的 A1）。
3. **最小反例**：若 CBG 假，则存在最小反例 $n$，所有更小偶数成立——计算攻击的公共起点。
4. **Bertrand 链（PROVED）**：只用 Bertrand 公设即得每个 $n\ge2$ 是 $\le2\log_2n+4$ 个素数之和。
   这里有个教科书常跳过的坑（"$n-1$ 陷阱"）：贪心取 $p\in(n/2,n]$ 后余数可能是 $1$；
   正确做法是对 $\lfloor n/2\rfloor-1$ 再用一次 Bertrand，要么得到可继续的 $p$，要么 $n=q+q$ 已完成。
5. **素间隙链（PROVED）**：把间隙换成 $Cy^{\theta}$（Baker–Harman–Pintz 可取 $\theta=0.525$）
   得 $\le1.08\log_2\log_2n+O(1)$ 个加数；换成 Cramér 型 $G(y)\ll\ln^2y$ 得 $O(\log^*n)$。
   **结论：间隙不是障碍**——这条路线的下限就是 2。

---

## 2. 奇异级数：能算准的部分

### 2.1 基本恒等式

**命题 2.1（PROVED）** (i) $C_f$ 收敛，$\mathfrak{S}(n)=2\mathfrak{P}_2f(n)$；
(ii) **恒等式** $\mathfrak{P}_2C_f=1$（逐素数互逆）；
(iii) 偶数 $n$ 上 $\mathfrak{S}$ 的均值**恰好是 2**：$\lim_{X}\frac2X\sum_{2\mid n\le X}\mathfrak{S}(n)=2$；
(iv) 最小值 $2\mathfrak{P}_2$，当且仅当 $3\nmid n$ 时取到。

*证明*：把 $f=1*g$，则 $g(p)=\frac{1}{p-2}$、$g(p^a)=0\,(a\ge2)$，于是
$\frac1X\sum_{n\le X}f(n)\to\sum_d g(d)/d=C_f$，而 $\mathfrak{P}_2C_f=1$ 逐素数验证
$\bigl(1-\frac1{(p-1)^2}\bigr)\bigl(1+\frac1{p(p-2)}\bigr)=1$。$\square$

### 2.2 精确 Laplace 变换与全部矩

**定理 2.2（PROVED）** 对每个实数 $t$，
$$M(t):=\lim_{X\to\infty}\frac2X\sum_{\substack{4\le n\le X\\2\mid n}}\mathfrak{S}(n)^t
=(2\mathfrak{P}_2)^t\prod_{p>2}\Bigl(1+\frac{(p-1)^t-(p-2)^t}{p\,(p-2)^t}\Bigr),$$
右端对一切 $t\in\mathbb{R}$ 收敛。特别地
$$M(1)=2,\qquad M(2)=4.601923089,\qquad M(3)=12.065891346,\qquad M(4)=35.124920033 .$$

*证明*：写 $F_t(n)=\prod_{p\mid n}c_p^t$（$c_p=\frac{p-1}{p-2}$），则 $F_t=1*g_t$，
$g_t(p^a)=0\,(a\ge2)$、$g_t(p)=c_p^t-1$。只保留偶数 $n$ 相当于再乘 $1_{2\mid n}$；
用乘性函数的均值恒等式 $\frac1X\sum_{n\le X}u(n)\to\prod_p\bigl(1+\frac{u(p)-1}{p}\bigr)$（$u$ 乘性、$u(p^a)$ 有界）
得 $\frac1X\sum_{2\mid n\le X}F_t(n)\to\frac12\prod_{p>2}\bigl(1+\frac{c_p^t-1}{p}\bigr)$，
再乘 $(2\mathfrak{P}_2)^t$ 即得。$M(1)=2$ 就是命题 2.1(iii)；$M(2)$ 与
$4\mathfrak{P}_2^2D_f$（$D_f=\prod_{p>2}(1+\frac{2p-3}{p(p-2)^2})$）一致。$\square$

### 2.3 精确极限律：Bernoulli 卷积，不是对数正态

**推论 2.3（PROVED）** 在偶数 $n$ 上，
$$\log\frac{\mathfrak{S}(n)}{2\mathfrak{P}_2}=\sum_{p>2}Y_p\quad\text{（依分布收敛）},$$
其中 $Y_p$ 独立、以概率 $1-\frac1p$ 取 $0$、以概率 $\frac1p$ 取 $\ell_p:=\log\frac{p-1}{p-2}$。
累积量为
$$\kappa_1=0.3484251,\quad\kappa_2=0.1261995,\quad\kappa_3=0.0276328,\quad\kappa_4=-0.0170104 .$$
由于 $\sum_p\ell_p^2/p<\infty$，方差收敛到常数，**故不存在高斯极限**；$p=3$ 处概率 $1/3$ 的因子 $2$
正是"彗星图"的两支。

**Remark 2.4（撤回记录）** 早期版本把该极限律称为"对数正态"。撤回理由与判别数：
同均值同方差的对数正态给 $\mathbb{E}[\mathfrak{S}^2]=4.538034$、$\mathbb{E}[\mathfrak{S}^3]=11.681893$，
而精确值为 $4.601923$、$12.065891$；实测（偶数 $n\le2\cdot10^6$）
$\mathbb{E}[f]=1.514775$、$\mathbb{E}[f^2]=2.639801$、$\mathbb{E}[f^3]=5.241965$，与精确值一致到 $6\cdot10^{-5}$。
**教训**：把一个"看起来像"的分布名字贴上容易，撤下来难；见 §8 的教训清单。

### 2.4 $k$ 个加数：局部因子平均恒为 1，与 $k$ 无关

**定理 2.5（PROVED）** $k$ 加数的奇异级数（奇素数部分）$\mathfrak{S}^{\rm odd}_k$ 的局部因子为
$$\alpha_p(n)=\begin{cases}1-\dfrac{(-1)^k}{(p-1)^k},&p\nmid n,\\[4pt]
1+\dfrac{(-1)^k}{(p-1)^{k-1}},&p\mid n,\end{cases}$$
它在任何偶数的完整剩余系上平均**恰好为 1**；因此 $M_k(1)=1$ 对每个 $k$ 成立。

*证明*：$\alpha_p$ 在每个素数幂上取同值，用均值恒等式
$\frac1X\sum_n\prod_{p\mid n}c_p\to\prod_p\bigl(1+\frac{c_p-1}{p}\bigr)$，
再乘 $\prod_p\bigl[(1-\frac1p)a_p+\frac1pb_p\bigr]$，直接算得 $1$。数值核对：
$\prod a_p\cdot\prod(1+\frac{c_p-1}{p})=1.000000000$（$k=2,3,4,5$）。$\square$

**定理 2.6（二分定理，PROVED）** 对 $k\ge3$，
$$\prod_{p>2}\Bigl(1-\frac1{(p-1)^{k-1}}\Bigr)\le\mathfrak{S}^{\rm odd}_k(n)\le\prod_{p>2}\Bigl(1+\frac1{(p-1)^{k-1}}\Bigr)$$
（$k=3$：$[0.6601618,\,1.1504808]$，两端乘积恰为 $1$）；而 $k=2$ 无界：
取 $n=2\prod_{p\le y}p$ 得 $\mathfrak{S}_2(n)\sim2\mathfrak{P}_2e^{\gamma}C_f\log y\sim3.5621448\log\log X$。

**推论 2.7（几何塌缩，PROVED + NUMERICAL）** $\log\mathfrak{S}^{\rm odd}_k$ 的标准差
$=0.355\,(k=2),\,0.194\,(k=3),\,0.086\,(k=4),\,0.045\,(k=5),\,0.022\,(k=6)$；
精确公式 $\kappa_2^{(k)}=2\cdot4^{-k}(1+O(4^{-k}))$、$\mathrm{sd}=\sqrt2\cdot2^{-k}(1+O(4^{-k}))$。
$k=2\ldots10$ 的实测/预测比为 $1.0096,1.2066,0.9537,1.0356,0.9854,1.0081,0.9962,1.0020,0.9990$。
**二元是这族里唯一有宽分布的成员**——这解释了为什么"加数越多越容易"在某种意义上是真的。

### 2.5 彗星结构与总量窗口

- **两支（PROVED）**：$\mathfrak{S}(n)/(2\mathfrak{P}_2)=\prod_{p\mid n}\frac{p-1}{p-2}$ 只依赖素因子集合，
  故 $3\nmid n$ 与 $3\mid n$ 给出 $1.3203236$ 与 $2.6406473$ 两条"射线"。
- **天花板（PROVED + NUMERICAL）**：偶数 $n\le10^7$ 上 $D(n)=\prod_{p\mid n,p>2}\frac{p-1}{p-2}$ 的最大值取在
  $n=9\,699\,690=2\cdot3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19$，$D=4.380749$；模型高度
  $\mathfrak{P}_2D=2.8920$，实测顶射线 $r(n)\ln^2n/n=3.3134$（同一个 $n$），为模型高度的 $1.146$ 倍。
- **总量窗口（PROVED，只用 PNT）**：$\frac18\le\liminf A(X)\frac{\ln^2X}{X^2}\le\limsup\le1$；
  模型常数 $\frac14$ 严格落在窗口内；实测 $A\log^2X/X^2=0.3612,0.3362,0.3191,0.3073$（$X=10^4..10^7$）从上方趋近。

---

## 3. 主项：拱项精确展开，"超额"的完整归因

### 3.1 拱项（奇异积分）的精确渐近展开

**命题 3.1（PROVED）** 令 $f(\varepsilon,\eta)=B(1+\varepsilon,1+\eta)$ 为 Beta 函数。则
$$J(n):=\int_0^1\frac{du}{(\ln nu)(\ln n(1-u))}=\frac{n}{\ln^2n}\sum_{j\ge0}(-1)^j\frac{S_j}{\ln^jn},
\qquad S_j=\int_0^1\bigl(\ln u+\ln(1-u)\bigr)^jdu=\frac{d^j}{dt^j}f(t,t)\Big|_{t=0},$$
且
$$\log f(t,t)=\sum_{k\ge2}(-1)^k\zeta(k)\frac{2t^k(1-2^{k-1})}{k}-\ln(1+2t).$$
展开得
$$
\begin{aligned}
S_0&=1,\qquad S_1=-2,\qquad S_2=8-\frac{\pi^2}{3}=4.7101318663,\\
S_3&=-48+2\pi^2+12\zeta(3)=-13.8361083599,\\
S_4&=384-16\pi^2-96\zeta(3)-\frac35\pi^4=52.2434122588,\\
S_5&=-3840+160\pi^2+960\zeta(3)+6\pi^4-40\pi^2\zeta(3)+720\zeta(5)=-250.3991829566 .
\end{aligned}
$$
$|S_j|$ 按 $j!$ 增长，故这是**渐近级数**（最优截断 $j\approx\ln n$），不是收敛级数：
"取到第几阶"是本质性的，不能靠加大 $J$ 无限变好。

*证明*：$\frac{1}{\ln(nu)}=\frac{1}{\ln n}(1-\frac{\ln u}{\ln n}+\cdots)$，故
$J(n)\frac{\ln^2n}{n}=\sum_j(-1)^j\ln^{-j}n\int_0^1(\ln u+\ln(1-u))^jdu$，即 $S_j$ 的定义。
$S_j$ 用 Beta 函数对角线导数计算：$\int_0^1u^{\varepsilon}(1-u)^{\eta}du=B(1+\varepsilon,1+\eta)$，
$\partial^j_\varepsilon\partial^k_\eta$ 在 $0$ 处取值即 $S_j$ 的双变量矩；合并得
$\log f(t,t)=\log\Gamma(1+t)^2-\log\Gamma(2+2t)$，用 $\log\Gamma(1+x)=-\gamma x+\sum_{k\ge2}(-1)^k\zeta(k)x^k/k$
与 $\log\Gamma(2+2t)=\log\Gamma(1+2t)+\log(1+2t)$ 即得上式（$\gamma$ 项相消）。$\square$

### 3.2 数值：整条超额都是拱项，$0.35$ 不存在

把精确的奇异级数求和
$$M_J(X)=\sum_{2\mid n\le X}\mathfrak{S}(n)\frac{n}{2\ln^2n}\sum_{j\le J}(-1)^j\frac{S_j}{\ln^jn}$$
（$T_j,U_j$ 由 `goldbach_verify.c` 的 `sums` 模式精确求和）与精确计数 $A_{\rm unord}(X)$（`sumr`）对比：

| $X$ | $J=0$ | $J=1$ | $J=2$ | $J=3$ |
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

**结论（撤回旧说法）**：所谓 $1+\frac{2.6}{\ln n}$ 的"超额"**整条都是拱项级数**
$2/\ln n+4.7101/\ln^2n+13.8361/\ln^3n+\cdots$，没有留下任何 $0.35/\ln n$ 的算术项。
早期版本"$2/\ln n$ 是微积分、$0.35/\ln n$ 是算术"的分解**是错的**：$0.35$ 恰是 $S_2$ 项
（$4.7101/\ln^2X$ 在 $\ln X=11.5$ 处折合系数 $0.41$，与当时实测 $0.376$ 一致）。
取到 $J=2$ 后逐点与聚合偏差都 $\le0.2\%$（$10^8,10^9$），$J=3$ 后 $\le0.13\%$，符号在 $1$ 两侧摆动。

### 3.3 平均侧的严格渐近：常数 $1/2$、零点项

**定理 3.2（CITED）**（Granville 2007；显式公式见 Bhowmik–Halupczok–Matsumoto–Suzuki 的 (1.5) 与 Thm 2）
$$\sum_{n\le x}G(n)=\frac{x^2}{2}-2\sum_{\substack{\rho\\|\Im\rho|\le x}}\frac{x^{\rho+1}}{\rho(\rho+1)}
+O\bigl(x^{(2+4B)/3}(\ln x)^2\bigr),\qquad G(n)=\sum_{\ell+m=n}\Lambda(\ell)\Lambda(m),\quad B=\sup\Re\rho,$$
且（Granville 的等价式）$\sum_{n\le x}\bigl(G(n)-J(n)\bigr)\ll x^{3/2+o(1)}\iff$ RH，其中
$J(n)=nC_2\prod_{p\mid n,p>2}\frac{p-1}{p-2}=\mathfrak{S}(n)n$。

**同一公式的更强误差（CITED，§6.4 用的是最后一条）**：Fujii 1991 给 $O\bigl(x^{4/3}(\ln x)^{4/3}\bigr)$；
Bhowmik–Schlage-Puchta 2010 给 $O\bigl(x(\ln x)^5\bigr)$，并**无条件**证明该误差 $\gg x\log\log x$ 无穷多次
（故已接近最优）；Languasco–Zaccagnini 2012 给 $O\bigl(x(\ln x)^3\bigr)$。
注意：零点项本身是 $\asymp x^{3/2}$，所以"含零点项"的总误差仍是 $x^{3/2}$——推论 3.3 不受影响；
变小的只是**扣除零点项之后**的余项，而这正是窗口论证要用的量。

**推论 3.3** 若采用本工作区认定的"RH 已证"（见 §9 的说明），则无条件地
$\sum_{n\le x}(G(n)-J(n))=O\bigl(x^{3/2+o(1)}\bigr)$，即平均侧相对精度 $x^{-1/2+o(1)}$，
主项常数 $1/2$（与 §7 实测 $A\log^2X/X^2\to1/2$ 吻合）。

---

## 4. 圆法的形状：需要什么、已知什么

把有序计数写成 $r_{\rm ord}(n)\ln n=\int_0^1S(\alpha)^2e(-\alpha n)\,d\alpha$（$S(\alpha)=\sum_{p\le n}\log p\,e(\alpha p)$），
按 Farey 分解成主弧与次弧。主弧给出
$$M(n)=\mathfrak{S}(n)\frac{n}{2\ln^2 n}\asymp\frac{n}{\ln^2n},$$
这一部分在 $10^9$ 上已经准到 $0.2\%$（§3.2）。**全部困难在次弧。**

### 4.1 一个被自己否证的"充分条件"（A9 → A12）

早期版本写下过（现在撤回）：
$$\sup_{\alpha\in\mathfrak m}|S(\alpha)|\ \ll\ \frac{n^{1/2}}{(\ln n)^{3/2}}
\quad\Longrightarrow\quad r(n)>0 .$$
推法：次弧用 Cauchy–Schwarz
$\bigl|\int_{\mathfrak m}S^2e(-n\alpha)d\alpha\bigr|\le\sup_{\mathfrak m}|S|\cdot\bigl(\int_0^1|S|^2\bigr)^{1/2}|\mathfrak m|^{1/2}
\le\sup_{\mathfrak m}|S|\cdot(n/\ln n)^{1/2}$。

**否证（A12，PROVED 否证 + NUMERICAL）**：次弧按定义含所有分母 $q\in(Q,n^{1/2}]$ 的有理点邻域，
而在 $\alpha=a/q$ 处
$$S(a/q)=\frac{\mu(q)}{\varphi(q)}n(1+o(1)),\qquad |S(a/q)|\approx\frac{n}{\varphi(q)}\asymp\frac nq\ \ge\ n^{1/2}.$$
实测 $n=10^8$（所需上界 $n^{1/2}\ln^{-3/2}n=126.5$）：

| $q$ | $|S(a/q)|$ | 与所需上界之比 |
|---|---|---|
| 126 | $8.32\times10^{6}$ | $6.6\times10^{4}$ |
| 3162 | $2.26\times10^{5}$ | $1.8\times10^{3}$ |
| 1000 | $6.77\times10^{3}$ | 54 |
| $10^4$ | $5.97\times10^{3}$ | 47 |

连已知最优的无条件次弧界（Vinogradov：$|S|\ll n(\ln n)^{-A}$）也离所需差 $n^{1/2}(\ln n)^{A-3/2}$。
因此该蕴含式**真但空真**：假设永不成立。早期"缺口 $(\ln n)^{3.5}$"的说法据此撤回。

### 4.2 正确的形状：等分布，而不是上确界

不能对 $|S|$ 取上确界，必须先在 $a\bmod q$ 上求和：绕 $\alpha=a/q$ 的那段对 $\int S^2e(-n\alpha)$ 的贡献是
$c_q(n)$ 权的奇异积分（$c_q$ 为 Ramanujan 和）。于是**充分**方向的整理是（必要性未证）：
$$\sum_{q\le n^{1/2}}\ \max_{(a,q)=1}\Bigl|\psi(n;q,a)-\frac{n}{\varphi(q)}\Bigr|\ \ll\ \frac{n}{(\ln n)^{A}} .$$

### 4.3 中段预算：可用的等分布 vs 需要的等分布

| 输入 | 在 $Q=n^{1/2}$ 处的 $S_1$ | 距需求 |
|---|---|---|
| 平凡（逐类 $\le n/\varphi(q)$） | $n^{3/2}$ | $\times n^{1/2}(\ln n)^{A}$ |
| 大筛（标准推论） | $n^{3/2}(\ln n)^{1/2}$ | **同阶，无幂节省** |
| BDH（Barban 1966 / Davenport–Halberstam 1966，CITED） | $n^{5/4}\log^{C/2}n$ | $\times n^{1/4}$ |
| Bombieri–Vinogradov（CITED） | $\ll n(\ln n)^{-A}$，但只在 $Q\le n^{1/2}(\ln n)^{-B}$ | 端点差 $(\ln n)^{B}$ 范围 |
| $EH$(水平 1)（猜想） | $\ll n(\ln n)^{-A}$，$Q\le n$ | 满足 |

**结论**：大筛在 $Q=n^{1/2}$ 处与平凡界同阶（$\sum_{q\le Q}\sum_a|\cdot|^2\ll(n+Q^2)n\log n$，
取 $Q=n^{1/2}$ 得 $n^2\log n$，除以类数 $\asymp n$ 得逐类 $\ll n\log n$）；
BDH 是唯一无条件幂节省，仍差 $n^{1/4}$。
而 BV 在差不多的地方（$n^{1/2}(\ln n)^{-B}$）已成立却不足以证 CBG ⇒
**未扭转的单和不是圆法真正需要的量**，真对象是 $d_1d_2\mid n$ 上的**扭转**量（§6）。

---

## 5. 六道墙

1. **奇偶**：线性筛不能区分 $\Omega(m)=1$ 与 $\Omega(m)=2$。Chen 的 $1+2$ 是纯筛法的边界。
2. **平均 vs 逐点**：圆法控制四元量 $\int_{\mathfrak m}|S|^4$，逐点需要平方根抵消。
3. **变量太少**：三元用 Vinogradov 中值定理（$L^3$ 输入），二元没有类比。
4. **无代数刚性**：没有 FLT 式的模表示可供变形。
5. **精度（本工作，PROVED）**：见命题 5.1。
6. **范围（本工作，PROVED 否证 + NUMERICAL）**：见 §4.1–4.3。

### 5.1 精度墙：为什么"平均准"永远推不出"逐点正"

**命题 5.1（PROVED）** 设模型 $m(n)>0$，$M(X)=\sum_{n\le X}m(n)$。任何只用
（i）$r(n)\ge0$；（ii）聚合精度 $\bigl|\sum_{n\le X}(r(n)-m(n))\bigr|\le\varepsilon M(X)$；
（iii）逐点上界 $r(n)\le(1+\eta)m(n)$（$\eta>0$ 为筛法常数松弛）
的论证，能推出的最强结论是
$$r(n_0)>0\qquad\text{对所有满足}\quad m(n_0)>\frac{\eta+\varepsilon}{1+\eta}M(X)\ \text{的}\ n_0 .$$

*证明*：若 $r(n_0)=0$，则 $\sum_{n\ne n_0}(r-m)=-\sum_{n\le X}(r-m)-m(n_0)+r(n_0)\le\eta\bigl(M(X)-m(n_0)\bigr)$；
与（ii）联立得 $m(n_0)(1+\eta)\le(\eta+\varepsilon)M(X)$。$\square$

**推论**：本问题 $m(n_0)\approx\frac{n_0}{2\ln^2n_0}$、$M(X)\approx\frac{X^2}{4\ln^2X}$，故
$m(n_0)/M(X)\approx2/X$，命题要求 $\varepsilon\lesssim1/X$（窗口版 $\varepsilon\lesssim1/H$）。
筛法松弛 $\eta$ 是正常数，任何无条件或数值精度（包括 §3.2 的 $2\cdot10^{-3}$）都比 $2/X$ 大 $X$ 倍以上。
**因此"主项准"只能用于证伪机制，不能用于证明。**

### 5.2 距离 = $x^{1/2}$

平均侧相对精度 $x^{-1/2+o(1)}$（定理 3.2 及其推论），逐点需求 $O(1/x)$（命题 5.1），
**两者之比恰为 $x^{1/2}$**。这是本报告对"离 CBG 多远"的最简回答。

数值上也能对账：$10^9$ 处 0.2% 的偏差由拱项（§3.1）支配，零点项只贡献 $10^{-5}$ 量级。

---

## 6. 条件前沿：CBG 缺的是什么形状的输入

### 6.1 Huang–Li 的归约

**定理 6.1（CITED，arXiv:2005.03811 v2 (2022), Thm 1 / Cor 2）** 设
$\tilde r(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n)$，
$\mathcal{A}(N)=\prod_{p\nmid N,\,p>2}\bigl(1-\frac1{p(p-1)}\bigr)$。
若存在 $\theta\in(0,1)$ 使 $EH\bigl(N^{\theta}(\ln N)^{2A+8}\bigr)$ 与 $EH_\mu(N^{1-\theta})$ 同时成立，则
$$\tilde r(N)\ \ge\ \mathfrak{S}(N)\bigl(1-\mathcal{A}(N)\bigr)N+O\Bigl(\frac{N}{(\ln N)^{A}}\Bigr);$$
且 $\tilde r(N)\sim\mathfrak{S}(N)N\iff F(N):=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)$。
BV 给 $\theta=\frac12$，故只要 $EH_\mu(N^{\theta'})$ 对某个 $\theta'>\frac12$ 成立，CBG 即成立。

**Remark 6.2（容错度，PROVED + NUMERICAL）** 记 $P=\prod_{p>2}\bigl(1-\frac1{p(p-1)}\bigr)=0.7479116$。
因 $p\mid N$ 时从乘积中删去因子 $(1-\frac1{p(p-1)})<1$，故 $\mathcal{A}(N)\ge P$，于是 $1-\mathcal{A}(N)\le1-P=25.21\%$：该路线**最多**保住主项的 $25.21\%$（$N=2^a$ 取等），损失 $\ge74.79\%$；对高度合数 $N$（如 $9\,699\,690$）$\mathcal{A}(N)=0.989473$，
只剩 $1.05\%$——正性始终在，裕度随 $\mathfrak{S}(N)$ 增厚而变薄。

### 6.2 缺失输入是可测的

$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)$ 可精确计算（Möbius 符号翻转筛 + 素数幂求和，$N=10^9$ 用时 43 s）：

| $N$ | $F(N)$ | $|F(N)|/N$ | $|F(N)|/\sqrt N$ |
|---|---|---|---|
| $10^3$ | $-35.4493$ | $3.54\cdot10^{-2}$ | 1.121 |
| $10^4$ | $462.9632$ | $4.63\cdot10^{-2}$ | 4.630 |
| $10^5$ | $-91.9812$ | $9.20\cdot10^{-4}$ | 0.291 |
| $10^6$ | $71.2250$ | $7.12\cdot10^{-5}$ | 0.071 |
| $10^7$ | $-5030.0256$ | $5.03\cdot10^{-4}$ | 1.591 |
| $10^8$ | $15306.3165$ | $1.53\cdot10^{-4}$ | 1.531 |
| $10^9$ | $-145939.689$ | $1.46\cdot10^{-4}$ | 4.615 |

$|F(N)|/\sqrt N$ 停在个位数，与"随机符号模型"吻合：该模型给
$\mathrm{sd}\,F\approx\sqrt{\sum_{n<N}(\ln n)^2\cdot\frac{6}{\pi^2}}\approx\sqrt{N\ln N}$，
即 $|F|/\sqrt N\approx\sqrt{\ln N}=4.55$（$N=10^9$），实测 $4.615$。

**判断**：缺失的 parity-breaking 假设在现实中**以 $\sqrt N$ 的裕度成立**（远强于所需的 $o(N)$）。
所以障碍既不是"现实中缺少抵消"，也不是"主项算不准"，而是**没有任何已知技术能证明
$\Lambda(n)\mu(N-n)$ 的平方根抵消**（Chowla 型）。

### 6.3 缺口精确定位到"平均 $\Rightarrow$ 逐点"

**定理 6.3（CITED，Tao 2016）** 两点**对数平均** Chowla/Elliott 猜想成立：对乘性函数（Möbius/Liouville），
把位移 $h$ 作对数平均后二点相关趋于零；Elliott 型版本覆盖 $\Lambda$ 与乘性函数的配对。

于是：

- **对位移取对数平均**：$\Lambda(n)\mu(n+h)$ 型相关为 $o$——**已证**（无条件）；
- **逐点**（$h=N-n$ 固定、要每一个 $N$）：未知，正是定理 6.1 的 $EH_\mu$。

**缺的正是"对数平均 $\Rightarrow$ 逐点"这一步**，它与"几乎所有偶数 $\Rightarrow$ 所有偶数"是同一个差距。
这解释了为什么熵递减、乘性函数平均这些强大工具在"几乎全部"型结论上极有效，却在逐点上一步都迈不动：
它们的平均是对**位移**取的，而 CBG 要的是每一个位移。

---


### 6.4 RH 条件下的短区间定理：$H\ge C(\ln x)^3$（2026-12-20 修正）

**输入（全部 CITED）**：Fujii 1991（RH）给出
$\sum_{n\le N}G(n)=\frac{N^2}{2}-2\sum_\rho\frac{N^{\rho+1}}{\rho(\rho+1)}+O\bigl(N^{4/3}(\ln N)^{4/3}\bigr)$
（本报告的定理 3.2 即此形状）；Bhowmik–Schlage-Puchta 2010（RH）把误差压到 $O(N(\ln N)^5)$，
并**无条件**证明误差 $\gg N\log\log N$ 无穷多次；**Languasco–Zaccagnini 2012（RH）把误差压到 $O\bigl(N(\ln N)^3\bigr)$**
——本文用这一条（它达成 Egami–Matsumoto 2007 的猜想 $O(N^{1+\varepsilon})$）。

**定理 6.4**（在本工作区"RH 已证"的认定下）存在绝对常数 $C$：当 $H\ge C(\ln x)^3$ 时，每个区间 $(x,x+H]$ 含 Goldbach 数。

*证明*：由 Languasco–Zaccagnini，$y\ge3$ 时
$$\sum_{n\le y}G(n)=\frac{y^2}{2}-2\sum_{\rho}\frac{y^{\rho+1}}{\rho(\rho+1)}+O\bigl(y(\ln y)^3\bigr),$$
且 $\sum_\rho\frac{1}{|\rho||\rho+1|}<\infty$。取 $y=x$ 与 $y=x+H$ 相减：
$$\sum_{x<n\le x+H}G(n)=xH\bigl(1+O(H/x)\bigr)+2\sum_\rho\frac{(x+H)^{\rho+1}-x^{\rho+1}}{\rho(\rho+1)}+O\bigl(x(\ln x)^3\bigr).$$
零点项由中值定理 $\ll Hx^{1/2}\sum_\rho1/|\rho|\ll Hx^{1/2}(\ln x)^2$，对**一切** $H\ge1$ 都 $\le xH/\ln x$；
冻结项 $\le xH/2$ 当 $H\ge C(\ln x)^3$（取 $C\ge4$）。故窗口和 $>0$；再把加数为 $p^a\,(a\ge2)$ 的部分扣掉
（总权重 $\ll x^{1/2}H\ln x\ll xH/\ln x$）。$\square$

**更正记录（重要）**：本节旧版主张"$H=(\ln x)^C$ 需要 $\theta=0$，比 RH 更强"，并据此不引用邻居 v2 的
"RH $\Rightarrow$ $H=(\ln X)^{3+\varepsilon}$"。**那是错的**：错在把 Fujii 的 $N^{4/3}$ 当成最优误差。
Languasco–Zaccagnini 的 $N(\ln N)^3$ 已经是 $\theta=0$，所以阈值本来就是 $(\ln x)^3$，
**v2 引用的说法成立**（出处是 Fujii → BSP 2010 → LZ 2012 这条链，不是 Linnik/Kátai）。
一般刻度（修正版）：误差 $N^{1+\theta}(\ln N)^A$ $\Rightarrow$ 阈值 $x^{\theta}(\ln x)^A$。

**2026-12-26 更正（并入 v2 的文献核实）**：旧句"不是 Linnik/Kátai"应改：Linnik 确实给过 $L^{3+\varepsilon}$，
而 **Kátai 与 Montgomery–Vaughan 独立地把 RH 下的阈值改到 $C(\ln x)^2$**（见 Languasco, Acta Arith. 83 (1998) 引言）；
所以最优已知是 $C(\ln x)^2$，它**不经过** LZ-2012 的余项。本文 $(\ln x)^3$ 的推导仍正确，只是非最优。

**还能再压吗？（A18，两条 PROVED 命题）** 下一问是"窗口内零点相消能否再把阈值压小"。**不能**：

**命题 6.5（窗口内不可能相消；PROVED + NUMERICAL）** 设 $x\ge2$，$2\le H\le\frac x2$，$\rho=\frac12+i\gamma$，
$\frac{|\gamma|H}{x}\le\frac1{10}$。则
$$\sum_{x<n\le x+H}n^{\rho}=Hx^{1/2}e^{i\gamma\ln x}\Bigl(1+O\Bigl(\frac{(1+|\gamma|)H}{x}\Bigr)\Bigr),$$
即相位在整个窗口只走 $\gamma H/x$，低零点**满额**贡献 $Hx^{1/2}/|\rho|$。（证明：$n=x(1+u)$，$0<u\le H/x$，
$n^\rho=x^{1/2}e^{i\gamma\ln x}(1+u)^{1/2}e^{i\gamma\ln(1+u)}$，且
$|(1+u)^{1/2}e^{i\gamma\ln(1+u)}-1|\le 2(1+|\gamma|)u$。）
数值（`scripts/window_zeros.py`，$\gamma_1..\gamma_5$，$10^6\le x\le10^8$）：$|S|/(Hx^{1/2})=1.000001\sim1.000250$。

**命题 6.6（误差分解：可削 vs 冻结；PROVED）** 把误差拆成零点项（显式和，可逐项作差）与余项 $R$（**只有界**）。
则 $H\le x$ 时
$$\sum_{x<n\le x+H}G(n)=xH\bigl(1+O(H/x)\bigr)+O\bigl(Hx^{1/2}(\ln x)^2\bigr)+O\bigl(\max_{y\le x+H}|R(y)|\bigr),$$
而只知道界的 $R$ 满足 $|R(x+H)-R(x)|\le2\max|R|$：**窗口相减对冻结部分零收益**。
取 $H=C(\ln x)^3$：主项 $x(\ln x)^3$、零点 $x^{1/2}(\ln x)^5$、冻结 $x(\ln x)^3$。
BSP 的无条件 $\Omega(N\log\log N)$ 说明冻结误差不可能低于 $N\log\log N$，对应窗口 $\asymp\log\log x$——
**这条机制永远到不了 $O(1)$**（命题 5.7 的定量版）。要 $O(1)$ 必须逐点，即 parity breaking。

**结论**：相消路线关闭；零点项从来不是约束，阈值只由冻结误差 $N(\ln N)^3$ 决定。唯一杠杆是把
$y(\ln y)^3$ 改进——按 Goldston–Suriajaya，这个误差等价于"素数在短区间的方差"型量（见 §10 开放问题 3）。

**条件改进（A21，CITED）**：Goldston–Suriajaya 的 Theorem 5 与 (30) 表明，在 RH 之上再加
**Montgomery 型 $F(x,T)$ 配对相关猜想**（或其弱化形式）可得 $E(N)\ll N(\ln N)^2$，于是同一推法给
$$H\ \ge\ C(\ln x)^2 .$$
即配对相关这一档输入只买到一个 $\log$——这也定量回答了"多加一个猜想能换多少窗口"：
从 $\log^3$ 到 $\log^2$，而 BSP 的 $\Omega(N\log\log N)$ 仍在下界挡住 $O(1)$。

### 6.5 这条机制**证明不了** CBG（命题 6.7，定量不可能性）

**命题 6.7（PROVED，输入 CITED）** 设某论证只使用求和误差型信息，即对一切 $y$ 有
$\bigl|\sum_{n\le y}(G(n)-J(n))\bigr|\le E(y)$，并用窗口相减推出正性。则它能给出的最强窗口是 $H\gg E(x)/x$；
要 $H=O(1)$（即 CBG）必须 $E(x)\ll x$。而 Bhowmik–Schlage-Puchta 2010 **无条件**证明
$\sum_{n\le y}(G-J)=\Omega(y\log\log y)$。故这类论证的极限是 $H\gg\log\log x$，**永远到不了 $O(1)$**。

**这个 $E$ 是什么（CITED）**：Goldston–Suriajaya 的 Theorem 1 给出精确形式
$$\sum_{n\le N}G(n)=\frac{N^2}{2}-2\sum_\rho\frac{N^{\rho+1}}{\rho(\rho+1)}+O(N)+E(N),\qquad
E(N)=\int_0^1\bigl(\Psi(r,\alpha)-I(r,\alpha)\bigr)^2I_N(1/r,-\alpha)\,d\alpha,$$
其中 $\Psi(r,\alpha)=\sum_n\Lambda(n)r^ne(\alpha n)$、$I(r,\alpha)=\sum_nr^ne(\alpha n)$。
即冻结余项是**"素数相对全体整数"涨落的加权 $L^2$ 范数**——二阶（均方）信息，正是 parity 障碍那一侧。
"$E(x)\ll x$"因此是一个均方假设，而不是点态假设。

**含义**：这是本报告第一条"否定机制"的定理（不是否定某条技术路线）。它说明：即使有人把
Languasco–Zaccagnini 的 $\log^3$ 再压两个 $\log$，也只是把窗口推到 $\log\log x$；要 CBG 必须换机制
（逐点 / parity breaking）。这与 §5 的命题 5.7（聚合盲性）互补，且 6.7 有**无条件下界**支撑。

*自我更正*：本节初稿曾以 $y^2/2$ 为比较对象、假设偏差 $O(y^{1-\delta})$——那是空真的（$\mathfrak S$ 的乘性涨落
使 $\sum J(n)$ 对 $y^2/2$ 的偏差已是 $y^{1+o(1)}$）。正确的比较对象是 $G-J$。

### 6.6 parity 相关 $F(N)$ 的**平均**是无条件真的（命题 6.9）

Huang–Li 的等价：$\tilde r(N)\sim\mathfrak S(N)N\iff F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)$。
逐点做不到，但平均可以：

**命题 6.9（PROVED，无条件）** $S(X):=\sum_{N\le X}F(N)=\sum_{m<X}\mu(m)\psi(X-m)=o(X^2)$。

*证明*：$\psi(y)=y+E(y)$ ⇒ $S=X M(X)-\sum_{m<X}m\mu(m)+\sum_{m<X}\mu(m)E(X-m)=o(X^2)$：
三项分别用 $M(x)=o(x)$（PNT 等价形式）、分部求和、$|E(y)|\ll ye^{-c\sqrt{\ln y}}$。$\square$

**意义**：缺的**不是算术真相**（平均已无条件为真；逐点数值 $|F|/N\sim10^{-4}$），而是
$$\text{同一个量的平均}\Rightarrow\text{每一个 }N,$$
与 §6.3（Tao 的对数平均）是**同一道缝**。数值（`scripts/parity_cum.c`，数据 `scripts/data/parity_cum_1e7.csv`）：
$|S(X)|/X^2=1.48\cdot10^{-3},\,2.11\cdot10^{-4},\,5.31\cdot10^{-5},\,1.41\cdot10^{-5},\,1.96\cdot10^{-6}$（$X=10^3..10^7$）。

### 6.7 $F$ 的二阶矩 = 全平移 Chowla 和（命题 6.10，L² 路线写死）

自然的下一步是控制 $L^2$。但

**命题 6.10（PROVED，恒等式）**
$$\sum_{N\le X}F(N)^2=\sum_{n_1,n_2\ge1}\Lambda(n_1)\Lambda(n_2)\,C(n_1-n_2;X-n_1),\qquad C(h;Y)=\sum_{m\le Y}\mu(m)\mu(m+h).$$
*证明*：展开平方，对 $N$ 求和作替换 $m=N-n_1$（$h=n_1-n_2$）。$\square$

**即**：$F$ 的 $L^2$ 大小 $\Leftrightarrow$ **所有平移**上 $\mu$-$\mu$ 加性相关的带权总和（权重 $\Lambda\Lambda$）。
任何"证二阶矩小再用 Cauchy–Schwarz/大筛"的论证都**预设全平移 Chowla**，这是逻辑顺序上的障碍。
定量死点：对角项 $\sum_{N\le X}D(N)\asymp X^2\ln X$，实测 $\sum F^2/\sum D=0.827$（$N\le4\cdot10^6$），
非对角 Chowla 部分占 $-17\%$、与对角同阶；即便拿到 $\sum F^2\asymp X^2\ln X$，Cauchy–Schwarz 只给
$\frac1X\sum|F|\ll X^{1/2}(\ln X)^{1/2}$，离逐点 $|F(N)|\le\varepsilon N$ 差 $X^{1/2}$ 倍；
逐点需要高阶矩 $\Rightarrow$ 高阶 Chowla（对数平均三点都未知）。**L²/大筛路线关死。**

顺带校准：$|F(N)|/\sqrt N\approx1.89\to2.02$、$F(N)^2/N\approx6.5$–$7.7$ 在 $10^3$–$4\cdot10^6$ 上几乎不变
（max $|F|/\sqrt N=30.1$ @ $N=4\,084\,080$），即 $F(N)=\pm\Theta(\sqrt N)$：**真相比目标小 $N^{1/2}$ 倍以上**。
新程序 `scripts/parity_fft.py`（numpy FFT 卷积，与暴力一致到 $10^{-10}$；数据 `scripts/data/parity_fft_1e6.txt`、`parity_fft_4e6.txt`）。

### 6.8 逐点界的第一条非平凡界：$|F(N)|\le c(N)N\le0.75N$（命题 6.11）

**命题 6.11（PROVED，输入 Siegel–Walfisz）** 对偶数 $N$，
$|F(N)|\le\sum_{n<N}\Lambda(n)\mu^2(N-n)=c(N)N(1+o(1))$，其中
$c(N)=\prod_{p\ge3,\,p\nmid N}\bigl(1-\frac{1}{p(p-1)}\bigr)\le1$（$c(2^a)=0.74791$，$c(10^k)=0.78728$）。

*证明*：$\mu^2(m)=\sum_{d^2\mid m}\mu(d)$ ⇒ $E(N)=\sum_{d\le\sqrt N}\mu(d)\psi(N;d^2,N)$；
Siegel–Walfisz 给主项，尾用 $|\psi|\le(N/d^2+1)\ln N$。$\square$

数值（`scripts/phi_bound.py`，FFT $\Lambda*\mu^2$）：$E(10^6)/10^6=0.7872$ vs $0.7873$，
$E(2^{18})/2^{18}=0.7452$ vs $0.74792$，平均 $6/\pi^2$ ✓。

**死点**：这已把"常数"从 $1$ 压到 $0.74792$（几乎每个偶数），但真值是 $2\sqrt N$。
再往下走要的是 $\sum_{p<N}\ln p\,\mu(N-p)=o(N)$ 的**符号**相消——parity 问题本身，**无中间台阶**。

### 6.9 解析侧：$\Phi(s)=\sum_N F(N)N^{-s}$ 是 Barnes 卷积（命题 6.12）

**命题 6.12（PROVED）** 对 $\Re s>2$，
$$\Phi(s)=\frac{1}{2\pi i}\int_{(c)}\frac{\Gamma(z)\Gamma(s-z)}{\Gamma(s)}\Bigl(-\frac{\zeta'}{\zeta}(z)\Bigr)\frac{dz}{\zeta(s-z)},\qquad 1<c<\Re s-1 .$$
（Beta 积分逐项代入。）挪过 $z=1$ 的主项是 $\frac{1}{s-1}\frac{1}{\zeta(s-1)}$，系数序列是 $N\mu(N)$：
即"主项猜 $S(X)\approx\sum_{N\le X}N\mu(N)$"。
数值（`scripts/barnes_check.py`）：两者同阶（$X=10^6$：$-1.41\cdot10^7$ vs $2.26\cdot10^8$，$(S-T)/X^{3/2}=-0.24$），
差值不更小 ⇒ 只是尺度解释。

**死点**：这是光滑（Beta 核）版本，按 Prop 5.7 光滑权丢 $O(1)$ 相对精度；挪线后余项奇点由零点对
$(\rho,\rho')$ 决定（二元对象）；而圆周法现有输入 $|S_\mu|\ll_A N(\ln N)^{-A}$、$\int|S_\mu|^2=\frac6{\pi^2}N$
只给 $N^2(\ln N)^{-A}$、$N\sqrt{\ln N}$，**都弱于平凡界 $N$**。→ 路线写死。

### 6.10 常数缺口：Huang–Li 的 $\mathcal A(N)$ 就是 $c(N)$（命题 6.14）；一个 $\lambda$-双线性分解（命题 6.15）

Huang–Li Theorem 1.1：若 $EH(N^\theta(\ln N)^{2A+8})$ 与 $EH_\mu(N^{1-\theta})$ 成立，则
$\tilde r(N)\ge\mathfrak S(N)(1-\mathcal A(N))N+O(N(\ln N)^{-A})$，$\mathcal A(N)=\prod_{p\nmid N,p>2}(1-\frac1{p(p-1)})$。
**这就是命题 6.11 的 $c(N)$**（他们 $S_2=-\mathfrak S(N)F(N)+O(N(\ln N)^{-A})$，代入 $|F|\le c(N)N$）。
于是
$$\mathrm{CBG}\iff\inf\{c: |F(N)|\le cN\ \text{最终}\}=0,\qquad\text{已证 }c\le0.74792,\ \text{实测 }c\approx 2.4/\sqrt N.$$

**两半平衡**（`scripts/parity_split.py`）：$\Sigma_\pm=\sum_{n<N,\mu(N-n)=\pm1}\Lambda(n)$，各约 $0.39N$：
$N=10^6$：$\Sigma_+=393643.0$，$\Sigma_-=393571.8$，$F=71.22$，$|F|/E=9.05\cdot10^{-5}$。
**标准化分布**（偶数 $N\le4\cdot10^6$）：$\mathbb E|F|/\sqrt{c(N)N}=2.70$，$\mathbb E F^2/(c(N)N)=11.67$（$\sigma\approx3.42$）
——高斯模型自洽，且与对角模型 $c(N)N\ln N$ 吻合到 0.94。

**命题 6.15（PROVED）**：$F(N)=\sum_{d\le\sqrt N}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)$（$\mu=\lambda\mu^2$，$\mu^2=\sum_{d^2\mid\cdot}\mu(d)$；$N=300$ 数值验证）。
双线性形式，需要 $\lambda$ 扭曲的等差素数计数 ⇒ parity 输入。

### 6.11 $EH_\mu$、$\lambda$-双线性、以及 $C(h)$ 的平移求和恒等式

**$EH_\mu$（Huang–Li）**：$\sum_{q\le N^{\theta'}}\max_{y<N}\max_{(a,q)=1}\Big|\sum_{n\le y,n\equiv a(q)}\Lambda(n)\mu(N-n)-\frac1{\varphi(q)}F_y(N)\Big|\ll N(\ln N)^{-A}$。
它就是"$F$ 的类等分布"；`refs/hl.txt` 原文。**弱化（2026-12-26）**：证明只用到 $a\equiv N\pmod k$（$E_3(\alpha)$ 与 Lemma 4），
故 $\max_a$ 可去；$\max_{y<N}$ 不可去。随机模型下左边 $\approx2N^{1/2+\theta'/2}\sqrt{\ln N}$ ⇒ 与 $\theta'<1$ 相容；
联合 $\theta+\theta'>1$ 配 BV（$\theta\le1/2$）⇒ 需要 $\theta'>1/2$。实测（$N=2^{18}$）：$\sum_{k\le256}|D_k|=25418$ vs 随机 $\sqrt{VK}=27731$。

**$\lambda$-双线性**：$F(N)=\sum_{d\le N^{1/2-\delta}}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)+O(N^{1/2+2\delta}\ln N)$；
$T_1=\sum_k\lambda(k)\Lambda(N-k)$ 是随机量级 $\sqrt{N\ln N}$（比 $F$ 大 47 倍 @ $10^6$）⇒ 相消在 $d$ 求和里。
小 $e$ 段只须 $\lambda$ 在等差级数的分布；大 $e$ 段重新引入 $(\lambda,\mu)$-二元相关（A31）。

**命题 6.17（PROVED）** $\sum_{h\ge1}C(h;Y)=\frac12\bigl(M(Y)^2-\sum_{m\le Y}\mu^2(m)\bigr)=-\frac{3}{\pi^2}Y+o(Y)$。
⇒ 非对角部分按 $h$ 求和带负漂移，解释实测 $\sum F^2/\sum D=0.815$（数量级差一个 $\ln$，只能当启发）。

### 6.12 三条"平均侧"的统一形状与短窗口版

**光滑权正交（PROVED）**：$|w|\le1$、全变差 $V$ ⇒ $\sum_{N\le X}F(N)w(N)=o(X^2(1+V))$。
它一次推出：$S(X)=o(X^2)$、加权矩 $\sum N^kF(N)=o(X^{k+2})$、等差级数版 $\sum_{N\equiv a(q)}F(N)=o(X^2/\varphi(q))$。
**这是"平均侧"能给的全部**。

**短窗口（PROVED，输入 Huxley 的短区间 PNT）**：$H\ge x^{7/12+\varepsilon}$ ⇒ $\sum_{x<N\le x+H}F(N)=o(Hx)$。

### 6.13 GRH 下"$\Lambda=\mu*\ln$"路线只到 $N(\ln N)^{2}$

由 $\Lambda=\mu*\ln$ 得 $F(N)=\sum_{d<N}\mu(d)\sum_{k<N/d}\ln k\,\mu(N-dk)$；
用 GRH 的类求和 $\ll y^{1/2}\ln^2$ 与分部求和得 $|F(N)|\ll N(\ln N)^2$ —— **不如**无条件的 $0.74792N$。
⇒ 走这条路 GRH 不解决问题（与"GRH 不蕴含 CBG"一致，且给了定量版本）。

### 6.14 外部线索：Cantarini 2026 的加权平均显式公式

arXiv:2607.09110v2：对 $\sum_{n,m}\Lambda(n)\chi(n)\mu(m)f\bigl(\frac{n+m}{N}\bigr)$（$\chi$ 非主）在 GRH+零点单重+弱 Gonek–Hejhal 下给显式公式，
固定 Sobolev 权 $f$、原始 $\chi$ 时余项 $O_{f,\varepsilon}(N^{1/2+\varepsilon}\log^2(2q))$。
**注意**：由"光滑平均的幂节省"**不能**反光滑到部分和（斜坡带 $\delta X$ 上的和没有独立估计）⇒ 不能直接给逐点。
它在 §1 还给出 RH 下（用 $\sum\mu\ll x^{1/2+\varepsilon}$）初等界 $\ll_{f,\varepsilon}N^{3/2+\varepsilon}$。

**HL 骨架核对**见 `paper/HL_AUDIT.md`；蕴含图见 `paper/STATE.md`。

---

## 7. 数值证据（辅助理论，可复现）

**外部可对照数据（2026-12-26 记）**：Oliveira e Silva 的验证页 https://sweet.ua.pt/tos/goldbach.html （已验到 $4\cdot10^{18}$，
附最小分拆所用素数的统计表）；OEIS A002375（Goldbach 分拆数）。本工作只验证到 $10^{10}$，与之不冲突。

所有数值都由本机自写程序产生；脚本与数据见附录 A。数值的作用只有两个：**校准模型**与**证伪机制**。

| 内容 | 结果 | 脚本/模式 | 状态 |
|---|---|---|---|
| CBG 全量验证 | 所有偶数 $n\le10^{10}$ 无例外（327 s） | `goldbach_verify.c` `verify` | NUMERICAL |
| Bertrand | 到 $5\cdot10^9$，最大间隙 $354$ @ $4\,302\,407\,359$（与已知素间隙记录一致，作交叉检验） | 同上 | NUMERICAL |
| 贪心加数个数 | $n\le10^8$ 时 $\le5$；分布 $\{2:11\,522\,909,\,3:62\,246\,012,\,4:26\,228\,543,\,5:2\,533\}$，首个需 5 个的是 $1\,357\,325$ | `records` | NUMERICAL |
| 精确矩与累积量 | 见 §2.2–2.3 | `moments.py` | NUMERICAL |
| 拱项精确求和 | 见 §3.2 两表（$X\le10^9$） | `sums`/`sumr`，`arch_model.py` | NUMERICAL |
| 逐点 $r(10^k)$ | $k\le9$：$r(10^9)=4\,548\,410$ | `rn` | NUMERICAL |
| parity 相关 $F(N)$ | 见 §6.2（$N\le10^9$）；$|F|/\sqrt N\approx1.9\to2.0$，$F^2/N\approx6.5$–$7.7$（$N\le4\cdot10^6$），即 $F=\pm\Theta(\sqrt N)$ | `parity_corr.c`, `parity_fft.py` | NUMERICAL |
| $F$ 的二阶矩分解 | $\sum F^2/\sum D=0.827$（对角 $D=\sum\Lambda^2\mu^2$，$N\le4\cdot10^6$）；非对角 Chowla 部分占 $-17\%$，与对角同阶 | `parity_fft.py`（numpy FFT） | NUMERICAL |
| 次弧 $\sup$ 反例 | 见 §4.1（$n=10^8$） | 内联 numpy | NUMERICAL |
| 单零点窗口和 | $\gamma_1..\gamma_5$，$|S|/(Hx^{1/2})=1.000001\sim1.000250$（命题 6.5） | `window_zeros.py` | NUMERICAL |
| 彗星与天花板 | 见 §2.5 | `comet_ray.py`, `plot_comet.py` | NUMERICAL |
| 三元局部因子 | 形状吻合（比值 $1.5826$ vs 预测 $1.5802$），$c_3\approx6$ vs 二元 $c_2\approx2.6$ | `ternary_check.py` | NUMERICAL |

**读表须知**：$10^{10}$ 的验证不改变猜想的状态（它只排除有限多个反例）；$0.2\%$ 的准确性也不能用于证明（命题 5.1）。

---

## 8. 试错全过程（本报告最可复用的部分）

按时间顺序记录每一次实质攻击、它的死点、以及它留下了什么。状态标记：✅ 成功/保留，❌ 被否证，🟡 部分。

### A1 三元切片 ❌
**想法**：用 TBG 的 $r_3(m)\asymp m^2\ln^{-3}m$ 个表示，加约束"其中一个加数是 3"。
**死点**：受约束的那一片的期望大小 $\asymp\ln m/m\to0$（相对于全部表示的比例），
所以三元定理的$99.999\%$ 质量与我们要的那一片无关；把质量压到切片上正等价于 CBG 本身。
**留下**：命题 1.2（受限三元表述）。

### A2 筛法/奇偶 ❌
**想法**：线性筛给 $1+2$（Chen），想把 $P_2$ 升到 $P_1$。
**死点**：Selberg 的奇偶障碍是形式化的：任何只在每点局部信息上工作的线性筛权重，
对 $\{n:\Omega(n)=1\}$ 与 $\{n:\Omega(n)=2\}$ 给出同样的上界。$1+2$ 是纯筛法的天花板。
**留下**：墙 1。

### A3 加数个数与间隙 ✅（部分结果）
**想法**：把"每个偶数"放宽成"每个偶数附近有 Goldbach 数"。
**结果（PROVED）**：Goldbach 数的间隙 $\ll N^{0.525}$（用 Baker–Harman–Pintz 的素间隙）。
**局限**：间隙再小也不给逐点正性。

### A4 平均方法的盲性元定理 ✅（保留）
**想法**：能不能用"平均正确"推"处处正确"？
**结果（PROVED）**：单点扰动同时保持 $\sum r$ 与 $\sum r^2$，故任何只用这两类矩的论证对单点不可见。
**后来加强**：命题 5.1（精度墙）把"不可见"升级为"所需精度是 $O(1/H)$"。
**注意**：这条*不是*说平均方法无用——它精确地划出了平均方法的边界。

### A5/A6 奇异级数的区分能力 ❌
**想法**：能否用奇异级数的差异区分"$1+1$"与"$1+2$"？
**结果（PROVED）**：$1+1$ 与 $1+2$ 的奇异级数完全相同（局部因子逐素数相等）。
**教训**：局部（模）信息不能区分加数个数——这与墙 1 是同一件事的算术版本。

### A7 加权能量 ❌
**想法**：用 $\sum_n\mathfrak{S}(n)R(n)^2$ 的加权二阶矩替代朴素二阶矩，以获得更好的抵消。
**死点**：重新回到同一堵墙，且额外损失 $\log\log X$。定量记录在 `ATTACKS.md` A7。

### A8 整除类排除 ❌
**想法**：若 $n$ 是反例，则对每个小素数 $\ell$，$n-p$ 被 $\ell$ 整除的 $p$ 必须"用完"，看是否矛盾。
**死点**：$\sum_\ell 1/(\ell-1)$ **发散**，允许的类覆盖了全部，排除法无力。

### A9 次弧 $\sup$ 型充分条件 ❌（后被 A12 否证）
**想法**：把需求写成 $\sup_{\mathfrak m}|S|\ll n^{1/2}(\ln n)^{-3/2}$，缺口是 $(\ln n)^{3.5}$。
**死亡**：见 §4.1——次弧必然含 $q\sim n^{1/2}$ 的有理点，那里 $|S|\asymp n/q\ge n^{1/2}$，假设永不成立。
**教训（重要）**：写"充分条件"时必须先检查它的前提能不能被满足，否则得到的是空真命题。

### A10 把"超额"当杠杆 ❌（但换来 §3 的精确展开）
**想法**：若 $\sum r$ 相对 HL 主项有**算术**次级项（例如 $c/\ln n$），也许能当逐点强制的起点。
**结果**：整条超额都是拱项；旧"$0.35/\ln n$"就是 $S_2=8-\pi^2/3$；$10^9$ 上取到 $J=2$ 后偏差 $\le0.2\%$。
**留下**：命题 3.1（拱项精确展开）与 §3.2 的两张表。

### A11 换一种形状的 parity 输入 ✅（文献定位 + 测量）
**结果**：Huang–Li 的 $EH+EH_\mu$（$\theta+\theta'>1$）足以推出 CBG；容错度（最多保住主项的 $25.21\%$）；
缺失量 $F(N)$ 实测为 $\sqrt{N\ln N}$ 量级（§6.2）。

### A12 自查：A9 的假设不可满足 ❌（撤回 A9）
见 §4.1。留下：范围墙与"等分布才是正确形状"。

### A13 / 命题 5.1 精度墙 ✅（保留）
见 §5.1。

### A14 中段预算 ❌（排除"更强单和估计"这条路）
见 §4.3。留下：三条可检验的不等式。

### A15 平均侧严格渐近 ⇒ 距离 $x^{1/2}$ ✅
见 §3.3 与 §5.2。

### A16 短区间尝试 ❌
**想法**：把"平均精度"换成"每个长 $H$ 的窗口都有 Goldbach 数"。
设窗口计数 $\sum_{N\in[x,x+H]}\tilde r(N)=\int|S|^2\widehat W_H$，其中 $\int|\widehat W_H|^2=H$。
主弧给 $\asymp Hx$；次弧用 $\sup$ 型界：
$$\Bigl|\int_{\mathfrak m}\Bigr|\ll x(\ln x)^{-A}(x\ln x)^{1/2}H^{1/2}=x^{3/2}H^{1/2}(\ln x)^{1/2-A},$$
要求 $\ll Hx$ 得
$$H\ \gg\ x\,(\ln x)^{1-2A}\quad\text{（$A$ 任意大）},$$
即**等于没省**。要到对数级窗口必须用"零点项在窗口上抵消 + 零点密度"这类精细论证。
**附注（2026-12-20 补记）**：邻居（v2）引用过"RH $\Rightarrow$ $[X,X+(\ln X)^{3+\varepsilon}]$ 含 Goldbach 数"。
当时本工作核不到出处、且粗算显示它不可能由 $\sup$ 型论证得到。现在结清：**结论是对的**，
它由 Languasco–Zaccagnini 2012（RH 下扣除零点项后的余项 $O(x(\ln x)^3)$）经窗口相减立即得到（§6.4）；
"不可能由 $\sup$ 型论证得到"这一半仍然成立。出处不是 Linnik/Kátai。

### A17 换机制就通了 ✅（条件定理 6.4）
见 §6.4：显式公式窗口相减。用 Fujii 1991 的 $O(x^{4/3}(\ln x)^{4/3})$ 只给 $H\ge x^{1/3}(\ln x)^{4/3}$；
换成 Languasco–Zaccagnini 2012 的 $O(x(\ln x)^3)$ 后阈值降到 $H\ge C(\ln x)^3$。

### A18 想把阈值压下去 ⇒ 得到两条负命题 ❌（路线关闭，但定位更准）
**想法**：让零点项在窗口内相消，从而不依赖冻结误差。**死点**：命题 6.5 证明低零点在窗口内**满额**贡献
（$|\gamma|H/x\le\frac1{10}$ 时 $\sum n^\rho=Hx^{1/2}e^{i\gamma\ln x}(1+O(\gamma H/x))$，数值 $1.000001\sim1.000250$），
相消不存在；命题 6.6 说明零点项对一切 $H\ge1$ 都 $\ll xH/\ln x$、本来就不是约束，阈值完全由**冻结**余项决定。
**教训**：真正的进步不是"削误差项"，而是"换一个更小的冻结误差"（$x^{4/3}\to x(\ln x)^3$）。
剩余杠杆：把 $x(\ln x)^3$ 再改进（Goldston–Suriajaya：它等价于素数在短区间的方差）。详见 §6.4 末。

### 教训清单（写给后来者）

1. **不要写"空真的充分条件"。** 任何 $\sup$ 或上确界型归约，先检验前提可满足性（A9/A12 的教训）。
2. **不要给分布贴名字。** "对数正态"贴错了，判别只用两个矩就能发现（§2.3）。
3. **不要把微积分当算术。** "超额"整条是拱项级数，$0.35$ 不是算术常数（§3.2）。
4. **不要用平均精度做逐点结论。** 所需精度是 $O(1/H)$，与筛法松弛 $\Theta(1)$ 差 $H$ 倍（命题 5.1）。
5. **不要把"平均正确"当"处处正确"。** 两者之间隔着 $x^{1/2}$（§5.2），而这一步等价于 parity breaking。
6. **不等号方向要复核两次。** 本文档内部曾把 "$\mathcal{A}(N)\le P$"（错）写成"保住主项 $\ge25.21\%$"，正确方向是 $\mathcal{A}(N)\ge P$、最多保住 $25.21\%$（因为"从乘积中删去因子 $<1$"使乘积变大）。这类错误不影响主结论，但会让"容错度"的叙述反向——已在 §6.1 更正，留此记录。

7. **同一个量换一种记账方式可以差一个幂。** A16 的粗圆法（按 $\sup$ 记账）要求 $H\gg x$；
   §6.4 的显式公式（按零点记账）只要求 $H\ge C(\ln x)^3$（Kátai/Montgomery–Vaughan 更细的分析到 $C(\ln x)^2$）。
   误差项如何随窗口缩放，比误差多大更重要。

8. **先证明"省不下来"，再去找"省下来的地方"。** A18 想用窗口相消把阈值压下去，
   结果得到一条更强的负命题（命题 6.5：低零点在窗口内满额贡献，相消**原理上不存在**），
   反而把"唯一杠杆"定位得更准：阈值只由冻结余项决定，与零点项无关。**负引理也是结果**。

9. **"我引的定理"不等于"这个量的最优已知结果"。** 本文件曾据 Fujii 的 $O(x^{4/3}(\ln x)^{4/3})$
   断言"对数窗口需要比 RH 更强"，并因此三度拒引邻居的说法。实际最优是 Languasco–Zaccagnini 2012 的
   $O(x(\ln x)^3)$，阈值就是 $(\ln x)^3$。**教训：对一个具体量，去查"这个量的最新误差界"，
   而不是"一篇我能引的定理"**；引用一件旧结果可以是对的，但据此下"做不到"的结论会错。

---

## 9. Lean 形式化的状态（冻结，不作声称）

用户指令：**未经许可不得调用 Lean**（并声明违规将破坏/删除工具链）。本工作严格遵守。
因此本报告**不包含任何"已形式化"的主张**。已过内核的最后状态（仅供恢复时参考）：

- 通过内核：`Util`、`Basic`、`Sieve`、`Check`、`Bertrand`、`Decomp`、`Verify`
  （含"所有偶数 $n\le2000$ 都是两素数之和"与"Bertrand 到 200"；实测 420 s）。
- 未完成：`VerifyBig`（`checkRangeFast 100000` 从未跑完）、`Assembly`、根模块。
- 恢复条件与细节：`docs/LEAN_FROZEN.md`。
- 关于"RH 已证"：本工作区 `BOARD.md` 的 `[Master]` 条目记录了 2026-11 的 RH 证明与 Lean 验证公告
  （arXiv:2608.13637；Lean FRO / Mathlib 联合声明）。本文在推论 3.3 中**把它作为工作区假定的既成事实**使用，
  并明确标注：**若该认定变化，推论 3.3 退回为"RH 条件定理"**。

---

## 10. 结论、判据与开放问题

### 10.1 本文做到了什么

- 奇异级数一侧：**精确 Laplace 变换、精确极限律、$k$ 族的二分与几何塌缩**（§2）。
- 主项一侧：**拱项精确渐近展开**，由此把"超额"完整归因，撤回旧的"算术 $0.35$"（§3）。
- 平均一侧：**严格渐近**（常数 $1/2$ + 零点项，CITED），相对精度 $x^{-1/2+o(1)}$（§3.3）。
- 障碍一侧：**六道墙**，其中精度墙、范围墙、中段预算是本工作新写的定量命题（§4、§5）。
- 距离：**$x^{1/2}$**（§5.2）。
- 条件前沿：$EH+EH_\mu$ 的归约与容错度，缺失输入的实测大小，"平均 $\Rightarrow$ 逐点"的精确定位（§6）。
- 缺失量 $F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)$ 的**完整定量画像**（§6.6–6.10）：
  一阶平均无条件 $o(X^2)$（Prop 6.9）；二阶矩 = 全平移 Chowla 和（Prop 6.10）⇒ $L^2$ 路线关死；
  逐点上界 $|F(N)|\le c(N)N$、$c(N)\le0.74792$（Prop 6.11）——它恰好是 Huang–Li 定理里的损失常数 $\mathcal A(N)$（Prop 6.14）；
  实测 $F(N)$ 伽马近似高斯、$\mathbb E|F|/\sqrt{c(N)N}=2.70$；
  圆周法下 CBG ⇔ 一个 minor-arc 积分 $=o(N)$（Prop 6.13）；$\lambda$-双线性分解（Prop 6.15）。
  总结成一句：$\mathrm{CBG}\iff\inf\{c: |F(N)|\le cN\ \text{最终}\}=0$，**已证 $c\le0.74792$，实测 $c\approx2.4/\sqrt N$**。
- 短区间一侧：RH 条件下**每个** $H\ge C(\ln x)^3$ 的区间含 Goldbach 数（定理 6.4，经 Languasco–Zaccagnini 的
  $O(x(\ln x)^3)$ 余项），并证明该机制的**极限**：窗口内不存在零点相消（命题 6.5），阈值只由冻结余项决定，
  且 BSP 的 $\Omega(x\log\log x)$ 下界说明这条机制到不了 $O(1)$（命题 6.6）。

### 10.2 本文没有做到什么

- **没有证明 CBG**，也没有给出任何新的无条件"正比例/几乎全部"改进（那类结果已有更强的文献结论）。
- **没有**任何 Lean 形式化主张（工具链冻结）。
- **没有**新的解析工具：本文的贡献是"把已知的东西算准、把障碍写成定量命题"，不是"突破"。
- **没有**把常数 $c(N)=0.74792$ 再降低（Prop 6.11 的 $\mu^2$-密度是最优的；往下走就是 parity）。

### 10.3 给后来者的判据

任何声称证明 CBG 的论证，必须至少说出下面三件事之一：

1. 它在哪里比平凡界多赚了 $x^{1/2}$（§5.2 的距离），且不是靠 $\sup$ 型条件（§4.1 已把那条路封死）；
2. 它如何证明 $\Lambda(n)\mu(N-n)$ 的**逐点**平方根抵消（§6.2 表明这是"真但不可及"的输入）；
3. 它如何绕过精度墙（命题 5.1）：即它从哪里获得 $O(1/x)$ 的相对精度。

只给"平均成立"、"$A(X)$ 很大"、"$r(n)$ 通常是正的"这类信息的论证，必然在命题 5.1 处原地不动。

### 10.4 开放问题（本工作留下的具体缺口）

1. **拱项级数的可和性**：$S_j$ 按 $j!$ 增长，是否存在 Borel 型求和使 $J(n)$ 的展开在 $j\to\infty$ 有意义？
   （若有，可给出 $J(n)$ 的一个"精确主项 + 指数小误差"的表达式，可能改进 §3.2 的 $0.2\%$。）
2. **$EH_\mu$ 的弱化形式**：Huang–Li 的证明中，$EH_\mu$ 只用于 $R_3(N)$ 项。能否把它弱化为
   "对 $q\le N^{1/2}$ 的**平均**（而非逐类）"并仍得 CBG？
3. **短区间：从 $\log^3$ 到 $O(1)$（已定位，未解决）**：§6.4 给出 RH 下 $H\ge C(\ln x)^3$（定理 6.4，
   用 Languasco–Zaccagnini 的 $O(x(\ln x)^3)$ 余项），一般刻度为：误差 $x^{1+\theta}(\ln x)^A$
   $\Rightarrow$ 阈值 $x^{\theta}(\ln x)^A$。命题 6.5/6.6 已把"窗口相消"这条路**关掉**（零点项对一切 $H\ge1$
   都 $\ll xH/\ln x$），并把变量锁定为**冻结余项**。**剩余问题（唯一形式）**：把冻结余项从 $x(\ln x)^3$
   再改进。按 Goldston–Suriajaya，这个余项等价于"素数在短区间的方差"型量；而 BSP 2010 的无条件
   $\Omega(x\log\log x)$ 说明它不可能低于 $x\log\log x$——所以这条机制的天花板在 $\log\log x$ 与 $\log^3x$ 之间，
   **永远到不了 $O(1)$**（要求 $O(1)$ 就是 CBG 本身，必须逐点，即 parity breaking）。
   *2026-12-20 更正*：旧版曾把 Fujii 的 $x^{4/3}$ 当最优、并据此说"$(\ln x)^C$ 比 RH 更强"——那句已撤回。
4. **$k\ge3$ 的三元常数归一化**：实测 $R_3/(A_3n^2/(2\ln^3n))\approx3.09$–$3.11$，$p=2$ 因子只解释 $2$。
   这个未解决的归一化是否指向我们对 $k$ 元拱项的某个系统性遗漏？
5. **形式化**：在解冻后，把 §2 的精确 Laplace 变换与 §3 的拱项展开（有限项）形式化；
   这两块是初等的、可形式化的，且不涉及任何未证猜想。

---

## 附录 A：脚本与数据清单

| 文件 | 作用 | 关键用法 |
|---|---|---|
| `scripts/goldbach_verify.c` | 主计算器：`verify`（全量验证）、`records`（贪心长度）、`sumr`（精确计数 $A(X)$）、`sums`（精确奇异级数求和 $T_j,U_j$）、`rn`（逐点 $r(10^k)$）、`comet`（彗星数据） | `gcc -O3 -march=native -o goldbach_verify.exe goldbach_verify.c -lm` |
| `scripts/goldbach_seg.c` | 分段验证器（大范围） | 见文件头 |
| `scripts/parity_corr.c` | 计算 $F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)$（Möbius 符号翻转筛） | `./parity_corr.exe 1000000000`（43 s） |
| `scripts/parity_fft.py` | 整条序列 $F(N)$（numpy FFT 卷积 $\Lambda*\mu$）与二阶矩分解 $D=\Lambda^2*\mu^2$；与暴力逐项一致到 $10^{-10}$ | `python parity_fft.py 4194304`（~40 s） |
| `scripts/window_zeros.py` | 命题 6.5 的核对：单零点窗口和 $|S|/(Hx^{1/2})$ 与相位误差 | `python window_zeros.py` |
| `scripts/arch_model.py` | 拱项系数 $S_j$ 的精确闭式 + 与精确计数的对比表 | 读 `scripts/data/*.csv` |
| `scripts/moments.py` | 精确矩、累积量、$k$ 族 | 输出 `moments_out.txt` |
| `scripts/comet_ray.py`, `scripts/plot_comet.py` | 彗星与天花板 | — |
| `scripts/ternary_check.py` | 三元局部因子核对 | — |
| `scripts/data/sums_1e9.csv`, `sumr_1e9.csv`, `rn_1e9.csv`, `parity_corr_1e9.csv` | §3.2、§6.2 的原始数据 | 由上述程序生成 |

环境：Windows，mingw-w64 gcc（`D:\Scoop\apps\mingw-winlibs\...\mingw64\bin`，不在 PATH），Python 3 + numpy + sympy。

## 附录 B：一句话总结

> 主项已经算到 $0.2\%$，平均侧已知到 $x^{-1/2+o(1)}$，而逐点正性需要 $O(1/x)$——
> 两者之间的距离恰好是 $x^{1/2}$，而这 $x^{1/2}$ 就是奇偶障碍的定量形态。
> 本文把这段距离量清了，但没有缩短它。

---

## 参考文献（本文直接引用的）

1. J.-J. Huang, H. Li, *On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture*, arXiv:2005.03811v2 (2022).
2. A. Granville, *Refinements of Goldbach's conjecture, and the generalized Riemann hypothesis*, Funct. Approx. Comment. Math. 37 (2007); Corrigendum.
3. G. Bhowmik, K. Halupczok, K. Matsumoto, Y. Suzuki, *Goldbach representations in arithmetic progressions and zeros of Dirichlet L-functions*.
4. T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum Math. Pi 4 (2016).
5. H. L. Montgomery, R. C. Vaughan, *The exceptional set in Goldbach's problem*, Acta Arith. 27 (1975).
6. J. Pintz, *A new explicit formula in the additive theory of primes with applications I*, and later exceptional-set papers ($X^{0.72}$).
7. H. Iwaniec, E. Kowalski, *Analytic Number Theory*, AMS Colloq. Publ. 53 (2004)（大筛、BDH 的标准形式）.
8. R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Cambridge (1997).
9. H. A. Helfgott, *The ternary Goldbach conjecture is true*, arXiv:1312.7748.
10. G. H. Hardy, J. E. Littlewood, *Some problems of "partitio numerorum" III*, Acta Math. 44 (1923).
11. A. Fujii, *An additive problem of prime numbers I, II, III*, Acta Arith. 58 (1991)（RH 下的显式公式，误差 $O(N^{4/3}(\ln N)^{4/3})$）.
12. G. Bhowmik, J.-C. Schlage-Puchta, *Mean representation number of integers as the sum of primes*, Nagoya Math. J. 200 (2010)（RH 下误差 $O(N(\ln N)^5)$；无条件 $\Omega(N\log\log N)$）.
13. A. Languasco, A. Zaccagnini, *The number of Goldbach representations of an integer*, Proc. Amer. Math. Soc. 140 (2012)（RH 下误差 $O(N(\ln N)^3)$）.
14. T. Egami, K. Matsumoto, *Convolutions of the von Mangoldt function over arithmetic progressions* (2007)（猜想 $O(N^{1+\varepsilon})$）.
15. D. A. Goldston, A. I. Suriajaya, *On an average Goldbach representation formula of Fujii*, Nagoya Math. J. 250 (2023), arXiv:2110.14250（无条件形式；与素数在短区间的方差的关系）.
16. J.-J. Huang, H. Li, *On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture*, arXiv:2005.03811v2 (2022)（Theorem 1.1：$\mathcal A(N)$ 损失常数；$EH_\mu$ 的定义）.
17. A. Languasco, *A conditional result on Goldbach numbers in short intervals*, Acta Arith. 83 (1998)（引言：Kátai 与 Montgomery–Vaughan 的 RH 下 $C(\ln x)^2$ 阈值）.
18. A. Languasco, A. Zaccagnini, arXiv:1606.00869（RH 下的 Cesàro 窗口平均公式；障碍是 $N(\ln(2N/H))^2$）.
19. K. Matomäki, M. Radziwiłł, *Multiplicative functions in arithmetic progressions*（λ 在等差级数中的分布）.
20. T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum Math. Pi 4 (2016)（同 4 条）.

（另有本工作区的内部文档：`paper/NOTES.md`（手稿）、`paper/ATTACKS.md`（攻击日志 A1–A32）、`paper/ROUTES.md`（路线表）、
`docs/CLAIMS.md`（命题台账）、`docs/LEAN_FROZEN.md`、`HANDOVER.md`。）

---

### 6.15 条件定理（2026-12-27）：Quasi-RH ⟹ CBG（经 Lü–Wang–Wu 2026）

**文献**：Lü–Wang–Wu, arXiv:2610.20242v2，Thm 1（**无条件**）：
$$\sum_{p\le x}\mu(p+2)=o(\pi(x))\iff\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x).$$
**Remark 3（原话意思）**：$h_1=2$ 只是为简单；在 **Dirichlet $L$ 的 Quasi-RH** 下可把位移推广到一切 $h_1\asymp x$（细节留给读者）。

**推论（条件）**：取 $x=N$、$h_1=-N$（$\mu$ 为偶函数）：
$$\sum_{n\le N}\Lambda(n)\mu(n-N)=\sum_{n<N}\Lambda(n)\mu(N-n)=F(N)=o(N)\ \Longrightarrow\ \mathrm{CBG}.$$

**诚实标记**：Thm 1 = PROVED（他人论文）；Remark 3 = **CITED（无证明注记）** ⇒ 上面只能是**条件定理**。
Quasi-RH（$\exists\theta<1$：一切 Dirichlet $L$ 在 $\Re s>\theta$ 无零点）比 GRH 弱得多；
2026 年若干手稿声称 $\theta=7/8$（本工作区未核实）。

**缺口 = Remark 3 的细节**：LWW 的 Prop 2.2 的 "特征–Mellin 估计" 只在 $q\le(\log x)^{B}$ 有任意对数节省；
$h\asymp x$ 时模数会到 $\asymp x$，需要 (Q$_\Theta$) 型的幂节省。见 `paper/LWW_AUDIT.md` §6–§7。
