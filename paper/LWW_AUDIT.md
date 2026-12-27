# LWW_AUDIT.md — Lü–Wang–Wu (arXiv:2610.20242v2) 骨架核对（2026-12-27）

**论文**：G. Lü, Z. Wang, J. Wu, *On the Hardy–Littlewood–Chowla conjecture*,
arXiv:2610.20242v2（v1 2026-10-14，v2 2026-11-19）。下载：`refs/lww.html`（部分，1.8/2.9 MB）、`refs/lww.txt`。

## 1. 定理（原话编号）

- **Thm 1**：$\sum_{p\le x}\mu(p+2)=o(\pi(x))$；等价 $\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$（部分求和）。
  第一次无条件地处理 HL–Chowla 猜想（$k=\ell=1$，$a_1=0$，$h_1=2$）。
- **Thm 2**：$\#\{p\le x:\mu(p+2)=\kappa\}=\big(\tfrac12\prod_{p>2}(1-\tfrac1{p(p-1)})+o(1)\big)\pi(x)$（$\kappa=\pm1$）。
- **Prop 6.1**：固定 $h\ne0$，$\sum_{p\le x,\,p+h\ge1}\mu^2(p+h)\log p=A_h x+O_B(x(\log x)^{-B})$，
  $A_h=\prod_{p\nmid h}(1-\frac1{p(p-1)})$ —— **与我们 6.11′/6.14 的 $c(N)$ 同一个常数**（他们是对素数求和、我们是所有 $n$）。
- **Remark 1**：方法对满足 BV 型条件的有界乘法函数 $f$ 同样有效（如 $\lambda$）。
- **Remark 3（关键）**：「为简单只做 $h_1=2$；**在 Dirichlet $L$ 的 Quasi-RH 下**可把位移推广到**一切 $h_1\asymp x$**；细节留给读者。」

## 2. 证明骨架

| 步骤 | 位置 | 内容 |
|---|---|---|
| Vaughan 恒等式 | Prop 2.1 | $\sum_{x<n\le2x}\Lambda(n)F(n)=T_1(F)-T_2(F)+T_3(F)+O(\|F\|_\infty Z)$，$Z=\exp(L^{0.24})$，$U=V=x^{1/5}$ |
| 特征–Mellin 估计 | Prop 2.2 | $\chi\bmod q$，**$1\le q\le(\log x)^B$** —— 只处理**小模数** |
| 辅助权 | §2.3 | $\mathcal W(n)=\prod_i \rho^{\omega_i(n)-1}\omega_i(n)/V_i$（区间 $\mathcal P_i$ 的素数因子计数），$m_{\mathcal W}\asymp1$ |
| Type I | Prop 3.1 | $T_1,T_2\ll_A x(\log x)^{-A}$ |
| Type II | Prop 4.2–4.5 | 算子 / 二次型 / $\mathrm{SL}_2(\mathbb Z)$ 及移位算子的矩估计 |
| 主弧 | Prop 5.3 | 由 §4 与 Prop 2.2 得 $Q_Y=Q_Y^{\rm maj}+O(MNYL^{-A'})$ |
| 收尾 | §5.3 | 组合得 Thm 1 |

## 3. 和我们工作的对应

1. 他们的 $\sum_{n\le x}\Lambda(n)\mu(n+2)$ 是 Huang–Li 的 $F$ 的**短位移**版；
   取 $x=N$、$h_1=-N$（$\mu$ 偶）⇒ $\sum_{n\le N}\Lambda(n)\mu(n-N)=F(N)$ —— 我们的 $F$ 是 $h_1\asymp x$ 的**边界情形**。
2. 常数 $A_h$（Prop 6.1）= 我们的 $c(N)$：同一条 $\prod(1-\frac1{p(p-1)})$。
3. 小模数限制 $q\le(\log x)^B$（Prop 2.2）正是 **Quasi-RH** 进入的位置：$h\asymp x$ 时要处理到大模数特征和。

## 4. 由此得到的条件定理（本工作区能合法写下的最强一句）

$$\text{Quasi-RH}(\text{一切 Dirichlet }L)\ \Longrightarrow\ \sum_{n\le x}\Lambda(n)\mu(n+h_1)=o(x)\ \ (\forall h_1\asymp x)
\ \Longrightarrow\ F(N)=o(N)\ \Longrightarrow\ \text{CBG}.$$

**诚实标记**：Thm 1 = PROVED（他人论文）；Remark 3 = **CITED（注记，无证明）** ⇒ 上框只能作**条件定理**。

## 5. 缺口 = 把 Prop 2.2 的小模数限制去掉（或把 Quasi-RH 的细节补上）

我们自己的 A38 说明：长度 $\asymp x$ 的位移上，Type II 段出现 $(d,k,N-dk)$ 的**三重相关**；
LWW 的小位移证明靠 $\mathcal W$–筛权绕开这一点。⇒ **无条件 $h\asymp x$ 仍缺**，
缺的正是一致零点自由半平面（Quasi-RH）下的大模数特征和估计。

## 6. Quasi-RH 进入的确切位置（读后的判断）

- 关键输入是 **(2.6)**（引自其参考文献 [12] Lemma 3.9(ii)）：对 $q\le(\log \mathcal X)^{A_0}$，
  $$\sup_{|t|\le \mathcal X}\sup_{I\subset[\mathcal X^{\alpha_0},2\mathcal X^{\alpha_0}]}\Big|\sum_{n\in I}\frac{\mu(rn)\chi(n)}{n^{1/2+it}}\Big|\ll \mathcal X^{\alpha_0/2}(\log \mathcal X)^{-A_0}$$
  —— **任意对数幂**的节省，且只对 $q\le(\log \mathcal X)^{A_0}$。这正是零点自由区（PNT for $L(s,\chi)$，模数小）能给的。
- 小位移 $h=2$ 时，一切特征和都落在 $q\le(\log x)^{O(1)}$ 里（筛权 $\mathcal W$ 的最大模数 $P=\prod p\in\mathcal P_i$ 是 $\exp(O(L^{1/5+}))$），故 (2.6) 够用。
- 位移 $h\asymp x$ 时模数会到 $\asymp x$；这时 (2.6) 型的任意对数节省没有已知来源，
  只能用 Quasi-RH 的幂节省（$\ll \mathcal X^{\theta}$）去换 —— 这就是 Remark 3 所说的「细节」。
- **我们这边的对应**：A38 说 $h\asymp x$ 的 Type II 会出 $(d,k,N-dk)$ 三重相关；LWW 用 $\mathcal W$-筛权避免三重化，
  但在大模数处需要 Quasi-RH。两条描述（我们的三重型 / 他们的小模数限制）是同一堵墙的两个面。

## 7. 要"补上 Remark 3"到底需要什么（可写成引理的形状）

LWW 的 (2.6)（$q\le(\log\mathcal X)^{A_0}$，任意对数幂的节省）需要被替换成对**大模数**的估计。
若假设下面的 (Q$_\Theta$)（Quasi-RH 的期望推论）：
$$\text{(Q}_\Theta\text{)}\qquad \forall X\ge3,\ \forall\chi\bmod q,\ q\le X,\ 
\sup_{|t|\le X^C}\sup_{I\subset[H,2H]}\Big|\sum_{n\in I}\mu(n)\chi(n)n^{it}\Big|\ll_\Theta H^{\theta}\quad(\theta<1),$$
那么在 LWW 的每一步里，凡是用到 (2.6) 的地方都能用 (Q$_\Theta$) 的**幂节省**更好（$H^\theta\ll H L^{-A}$）；
唯一要检查的是 "区域大小 $H$ 与 $X$ 的关系"（(2.6) 中 $\mathcal X$ 是由 $H$ 定义的大数）。
⇒ **Remark 3 的证明 = (Q$_\Theta$) + LWW 证明的逐行代换**。这在本文没有做，留给下一位。

## 8. 把 (Q$_\Theta$) 从 quasi-RH 推出来的草稿（我们这个版本，未完成但自洽）

**引理 (Q$_\Theta$) 的推导梗概**：设 quasi-RH(Θ) 成立（一切 Dirichlet $L$ 在 $\Re s>\Theta$ 无零点）。
对 $(\chi\bmod q)$、$y\ge3$：由 Perron
$$\sum_{n\le y}\mu(n)\chi(n)=\frac{1}{2\pi i}\int_{(c)}\frac{y^{s}}{s}\frac{ds}{L(s,\chi)}\qquad(c>1),$$
把积分线挪到 $\Re s=\Theta+\eta$（$\eta>0$ 固定小）。在 $\Re s\ge\Theta+\eta$ 上由 quasi-RH 得
$1/L(s,\chi)\ll (q(|t|+1))^{o(1)}$（标准零密度/零点自由区的后果），故
$\sum_{n\le y}\mu(n)\chi(n)\ll_\eta y^{\Theta+\eta}\log(2qy)$。
带 $n^{it}$ 的版本同理（把 $s$ 换成 $s-it$，零点集平移 $it$，实部不变）。
⇒ **(Q$_\Theta$) 在 quasi-RH 下成立**（$\theta:=\Theta+\eta<1$ 任意固定）。

**剩下的**：把 LWW 的每处 (2.6) 用此引理代換后验证其余步骤仍闭合——本文未做；
但这是"补上 Remark 3"最直接的计划，且**所有输入都在 quasi-RH 之内**。
