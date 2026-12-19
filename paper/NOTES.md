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

### 3.1 超出量的分解：多少是"微积分"，多少是算术

奇异积分展开（严格）：
$$
\int_0^1\frac{du}{(\ln nu)(\ln n(1-u))}=\frac{n}{\ln^2n}\Bigl(1+\frac{2}{\ln n}+O(\ln^{-2}n)\Bigr)
$$
（用 $\int_0^1\ln u\,du=\int_0^1\ln(1-u)\,du=-1$）。所以模型 $\mathfrak{S}(n)\frac{n}{2\ln^2n}$ 自带 $2/\ln n$ 的"微积分欠账"。
用修正模型 $\mathfrak{S}(n)\frac{n}{2\ln^2n}(1+\frac2{\ln n})$ 对比：

| $X$ | 均值 $r/$模型 | 均值 $r/$修正模型 | $(\text{均值}-1)\ln X$ |
|---|---|---|---|
| $10^4$ | 1.28764 | 1.03217 | 0.30 |
| $10^5$ | 1.23235 | 1.03347 | 0.39 |
| $10^6$ | 1.18817 | 1.02670 | 0.37 |
| $10^7$ | 1.15598 | 1.02028 | 0.33 |

即
$$
\frac{r(n)}{\mathfrak{S}(n)\frac{n}{2\ln^2n}}=1+\frac{2}{\ln n}+\frac{0.35}{\ln n}+O(\ln^{-2}n):
$$
**第一项是微积分，第二项才是真正的算术次级项**（$0.35$ 在四个数量级上没有系统性漂移）。
这才是猜想要控制的东西，而在 $10^7$ 上它只有 $2\%$。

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
  主导偏差的是**系统性**的 $1+2.6/\ln X$，不是随机涨落。

---

## 5. RH/GRH 会给什么、不会给什么

- GRH ⇒ 例外集 $E(X)\ll_\varepsilon X^{1/2+\varepsilon}$（Hardy–Littlewood；Goldston 改到 $X^{1/2}\log X$）。
- 但 $E(X)\ll X^{\theta}$（$\theta<1$）**不排除例外集无穷**（初等构造），所以 GRH **不蕴含** CBG。
- GRH 能给的最强"接近"：充分大偶数 = 两素数 + 至多 7 个 2 的幂（无条件 8）。
- 结论：RH/GRH 的证明改变的是"条件定理变无条件"，不改变 CBG 的状态。

---

## 5.5 圆法需要多强的输入？算成一个具体的充分条件（新增）

把 $r(n)\log n=\int_0^1S(\alpha)^2e(-\alpha n)\,d\alpha$（$S(\alpha)=\sum_{p\le n}\log p\,e(\alpha p)$）拆成主弧 + 次弧。
主弧给 $M(n)=\mathfrak{S}(n)\frac{n}{2\ln^2 n}\asymp\frac{n}{\ln^2n}$。次弧用 Cauchy–Schwarz：
$$
\Bigl|\int_{\mathfrak m}S^2e(-\alpha n)d\alpha\Bigr|
\le\ \sup_{\alpha\in\mathfrak m}|S(\alpha)|\cdot\Bigl(\int_0^1|S|^2\Bigr)^{1/2}\cdot|\mathfrak m|^{1/2}
\ \le\ \sup_{\mathfrak m}|S|\cdot\Bigl(\frac{n}{\ln n}\Bigr)^{1/2}.
$$
**充分条件**：只要
$$
\boxed{\ \sup_{\alpha\in\mathfrak m}|S(\alpha)|\ \ll\ \frac{n^{1/2}}{(\ln n)^{3/2}}\ }
$$
就有 $r(n)>0$（对所有充分大的偶数 $n$）。也就是说：**需要的只是在 $n^{1/2}$ 之下再省一个 $(\ln n)^{3/2}$——一个纯对数级的节省。**

**而现有最好的是什么**：无条件下 $|S(\alpha)|$ 在 $(a/q)$ 附近的标准界只有
$\asymp(nq^{-1/2}+n^{1/2}q^{1/2}+n^{1/2})$-型的量级（GRH 下再加 $\log^2$ 修正），在最坏的尺度上约是 $n^{1/2}\log^2n$ 级别。
两者相比，**缺口是一个 $\approx(\ln n)^{3.5}$ 的对数因子**。

这就是"离 CBG 有多远"的定量版本，比"奇偶障碍"这种定性说法更能指路：
需要的不是新的主项，而是**次弧上一次纯对数级的一致性改进**。这也解释了为什么 RH/GRH
（它给的是平均型、且带 $\log$ 损失）帮不上忙——方向正好相反。

## 6. 四面墙（其中一面是定量定理）

1. **奇偶**：线性筛不能区分 $\Omega(m)=1$ 与 $\Omega(m)=2$。Chen 的 $1+2$ 是纯筛法的边界。
2. **平均 vs 逐点**：圆法控制四元量 $\int_{\mathfrak m}|S|^4$，逐点需要 $\int_{\mathfrak m}|S|^2$ 的平方根抵消。
3. **变量太少**：三元用 Vinogradov 中值定理（$L^3$ 输入），二元没有类比。
4. **无代数刚性**：没有 FLT 式的模表示可供变形。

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

---

## 8. Lean 形式化：**冻结**（用户指令，未经许可不得调用）

- 已过内核（最后一次获准构建，19:20）：`Util`、`Basic`、`Sieve`、`Check`、`Bertrand`、`Decomp`、`Verify`
  （含"所有偶数 $n\le2000$ 都是两素数之和"与"Bertrand 到 200"，实测 420 s）。
- 未完成：`VerifyBig`、`Assembly`、根模块。**不得声称**。
- 细节与恢复条件：`docs/LEAN_FROZEN.md`。

---

## 9. 诚实的结论

- 猜想本身：**未解决**，本文档不改变这一点。
- 我们做到的是：把奇异级数一侧**算准到"所有矩 + 精确极限律 + $k$ 的二分与几何塌缩"**；
  把障碍写成**定量定理**（上界筛 + $L^2$）；把数值超出的 $2.6/\ln X$ 分解成**微积分的 2** 与**算术的 0.35**。
- 缺的那一块非常具体：**逐点的误差项**（或等价地，$r(n)\ge1$）。这一块目前没有任何方法能碰，
  包括圆法、筛法、以及 RH/GRH。
