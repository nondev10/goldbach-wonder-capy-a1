# STATE.md —— 蕴含图的现状（2026-12-27）

一次把"哪些命题推出 CBG、哪些命题被谁推出、各自差多少"画成一张表。

## 0. 中心等价

$$\mathrm{CBG}\iff \tilde r(N)\sim\mathfrak S(N)N\iff F(N):=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)\iff \inf\{c:|F(N)|\le cN\}=0 .$$
（第一、二个 ⇔ 是 Huang–Li（CITED），**需 $EH+EH_\mu$**（见 `CORRIGENDA_2027-01-01.md`）；第三个是定义。）

**已证**：$c\le 0.74791$（命题 6.11′，BV 版）。**实测**：$c(N)\approx 2.4/\sqrt{c(N)N}\to 0$。

## 1. 关于 $F$ 的无条件命题（全部 PROVED）

| # | 命题 | 内容 |
|---|---|---|
| P1 | 6.9 (+光滑权) | $\sum_{N\le X}F(N)w(N)=o(X^2(1+V))$（$w$ 有界全变差 $V$）；$k$ 次矩、等差级数版都是它 |
| P2 | 6.10 | $\sum_{N\le X}F^2=\sum_{n_1,n_2}\Lambda\Lambda\,C(n_1-n_2;X-n_1)$（全平移 Chowla 和）|
| P3 | 6.11′ | $|F(N)|\le c(N)N+O(N^{3/4}(\ln N)^{1+B/2})$，$c(N)=\prod_{p\nmid N}(1-\frac1{p(p-1)})\le1$ |
| P4 | 6.15/16 | $F=\sum_{d\le N^{1/2-\delta}}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)+o(N)$ |
| P5 | 6.17 | $\sum_{h\ge1}C(h;Y-h)=\frac12(M(Y)^2-\sum\mu^2)=-\frac{3}{\pi^2}Y+o(Y)$ |
| P6 | 6.18 | $\sum F^{2k}=\sum\prod\Lambda\cdot C_{2k}$（$2k$ 点 Chowla）|
| P7 | 6.18′ | $\sum_N F(N)F(N+h)=\sum\Lambda\Lambda\,C(n_1-n_2+h;\cdot)$ |
| P8 | 6.12 | $\sum_N F(N)N^{-s}$ = $\zeta'/\zeta$ 与 $1/\zeta$ 的 Barnes 卷积 |
| P9 | 6.19′ | （**条件**：类求和 $\ll y^{\Theta}$，$\Theta<1$）仍只给 $|F(N)|\ll N(\ln N)^2$：路线对零点界不敏感 |

## 2. 缺口的三层形状（互不推出，但都指同一件做不到的事）

$$\underbrace{\text{平均侧}}_{\text{无条件的：P1、光滑权正交}}
\qquad\underbrace{\text{二阶矩}}_{\text{= 全平移 Chowla（P2）}}
\qquad\underbrace{\text{逐点}}_{\text{要 }|F|\le\varepsilon N}.$$

- 平均侧已经完全算清（P1 是最强形状）→ 没有"再算一个平均"的空间。
- 二阶矩 = Chowla（P2）→ $L^2$/大筛路线的**充分必要**门槛。
- 逐点：无条件只到 $0.74792N$（P3：常数由 $\mu^2$ 密度定）。

## 3. 条件定理（已知输入 ⇒ 结论）

| 输入 | 结论 | 出处 |
|---|---|---|
| $EH(N^{\theta}(\ln N)^{2A+8})+EH_\mu(N^{1-\theta})$，$\theta+\theta'>1$ | CBG | Huang–Li Thm 1.1 |
| **Quasi-RH（一切 Dirichlet $L$：$\exists\theta<1$，$\Re s>\theta$ 无零点）** | **CBG**（经 LWW 2026 Remark 3 得 $F(N)=o(N)$；见 §6；装配表见 CONDITIONAL.md（(Q_Θ) 已证，缺 §4 的 $h=-N$ 复算）） | 6.17 / LWW_AUDIT / CONDITIONAL.md |
| **双线性假设 (B)**（`CONDITIONAL.md` §7） | **CBG**（Vaughan 展开，完全自足；§7 定理 2） | CONDITIONAL |
| Bombieri–Vinogradov（无条件） | $E(N)=c(N)N+O(N^{3/4}\ln)$（P3 证明里唯一的输入） | 6.11′ |
| GRH（所有 Dirichlet $L$） | $|F(N)|\ll N(\ln N)^2$，**不如** 0.74792N | 6.19 |
| GRH + 对相关 / Montgomery | RH 下短区间 $H\ge C(\ln x)^2$（Kátai, MV） | §6.4 |

## 4. 三条"定量距离"（用来比较谁是瓶颈）

1. $EH_\mu$ 的左边，随机模型 $\approx N^{(1+\theta')/2}\sqrt{\ln N}$；它要求 $\ll N(\ln N)^{-A}$
   ⇒ 配 BV 后需 $\theta'>1/2$，且**比随机再多省 $N^{-1/4}$**（CORE 命题 8）⇒ 不是涨落，是结构相消。
2. 逐点常数：$c\le0.74792$ 与真相 $2.4/\sqrt N$ 差 $\sqrt N$。
3. 短区间：$H\ge C(\ln x)^2$（RH+), $H\gg\log\log x$ 的地板（BSP 的 $\Omega$）——差 $\log$ 的幂。
4. 新路线 A′（Quasi-RH ⟹ CBG）：**不是定量距离**，而是一条**未证的文献注记**（LWW Remark 3）；
   需要补的细节 = LWW Prop 2.2 的小模数限制 $q\le(\log x)^{B}$（见 `LWW_AUDIT.md` §6）。

## 5. 要走的路（按"离 CBG 的距离"排）——都要动手试

- **A′（新，2026-12-27）**：Quasi-RH ⟹ CBG（§6；LWW Remark 3）。这条路不要求相消猜想，只要求零点自由半平面；
  缺的只是 Remark 3 的证明细节（落点在大模数特征和 = A38 的三重型）。
- **A. $EH_\mu$（$\theta'>1/2$）**：不可能从 GRH 走（§6.19 展示了这条路的死），必须新的"$\mu$ 在 AP 一致分布"输入。
  可试：Cantarini 2026 的"平均"结构能否把 max 换成 average 并把 $\theta'$ 需求降到 $1/2$ 以下。
- **B. 常数 $c(N)$ 改进**：任何严格的小改进都是新定理；入口应是"用一次 $\mu$ 的符号"（现在只用了 $\mu^2$）。
- **C. λ-AP 一致界**：Matomäki–Radziwiłł 型；我们已证它 *只* 解决小 $e$ 段（A31）。
- **D. 新等价**：把 CBG 换成关于 $\mu,\lambda$ 的别的陈述（P2、P6、P7 都是这类；没有新入口）。

---

## 6. 2026-12-27 新增：条件距离被压到"一条一致零点自由半平面"

**LWW 2026**（Lü–Wang–Wu, arXiv:2610.20242v2）：
- Thm 1（**无条件**）$\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$ —— HL–Chowla 猜想的第一个二点实例（$h_1=2$）。
- **Remark 3**：在 Dirichlet $L$ 的 **Quasi-RH** 下，位移可推广到一切 $h_1\asymp x$（细节留读者）。

取 $x=N$、$h_1=-N$（$\mu$ 是偶函数）⇒ $\sum_{n\le N}\Lambda(n)\mu(n-N)=F(N)$。于是：

$$\boxed{\ \text{Quasi-RH}(\text{所有 Dirichlet }L)\ \Longrightarrow\ F(N)=o(N)\ \Longrightarrow\ \text{CBG}\ }$$

（Quasi-RH = 存在固定 $\theta<1$ 使一切 Dirichlet $L$ 在 $\Re s>\theta$ 无零点；比 GRH 弱得多。）

**诚实标记**：Thm 1 = PROVED（他人）；Remark 3 = CITED（**无证明的注记**）。
所以上框只能当 **条件定理**，其条件来自文献注记——**不是**我们证出的。

**与 §3 的关系**：§3 的 Huang–Li 条件要 $EH+EH_\mu$（比 BV 强的多档猜想）；
这一条只要一个一致零点自由半平面。⇒ §5 的路线表里，"唯一入口 $EH_\mu$"的**条件版**被绕开了；
**无条件**地做 $h_1\asymp x$ 仍缺（正是 A38 的三重型死点）。
