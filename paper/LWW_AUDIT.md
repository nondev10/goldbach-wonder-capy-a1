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

---

## 9. 把 (Q$_\Theta$) 写成引理并给出证明（2026-12-27 13:40 追加）

**引理 (Q$_\Theta$, 条件于 quasi-RH(Θ))**　设对所有 Dirichlet 特征 $\chi$（任意模数 $q$），$L(s,\chi)$ 在 $\Re s>\Theta$ 无零点。
则对任意 $\eta>0$、任意 $q\le X$、任意 $\chi\bmod q$、$H\ge3$、$|t|\le X^{C}$：
$$\Big|\sum_{n\le H}\mu(n)\chi(n)n^{it}\Big|\ \ll_{\Theta,\eta,C}\ H^{\Theta+\eta}\big(\log(q(H+|t|)+3)\big)^{2}.$$

*证明梗概*　令 $b(s)=\sum_{n\ge1}\mu(n)\chi(n)n^{-s}=1/L(s,\chi)$（$\Re s>1$）。取 $c=1+1/\log H$，由 Perron（对 $n^{it}$ 扭曲：把 $s$ 换成 $s-it$）：
$$\sum_{n\le H}\mu(n)\chi(n)n^{it}=\frac{1}{2\pi i}\int_{(c)}\frac{H^{s-it}}{s-it}\,\frac{ds}{L(s-it,\chi)}. $$
在 $\Re s> \Theta$ 内 $1/L(\cdot,\chi)$ 解析（零点自由）且由零点自由区得到界
$\big|1/L(\sigma+i\tau,\chi)\big|\ll \log(q(|\tau|+1)+3)$（标准的零点自由区推论，见 Davenport; 需要对 $\sigma\in[\Theta+\eta,\ 1]$ 一致）。
把积分线挪到 $\Re s=\Theta+\eta$（无留数：$1/L$ 在零点自由区解析；$s=it$ 处 $1/L(s-it,\chi)=1/L(0,\chi)$ 需要 $L(0,\chi)\ne0$，否则用 $s=\varepsilon+it$ 的小平移）。
剩下的是 $\int_{-\infty}^{\infty}\frac{H^{\Theta+\eta}}{|\Theta+\eta+i\tau|}\log(q(|\tau|+1))\,d\tau\ll H^{\Theta+\eta}\log^{2}$（尾 $\tau\ge H$ 用分部积分/截断）。
另需 $\chi$ 非原特征时 $L$ 的零点/极点处理：只用 $1/L(s,\chi)$ 的零点自由（quasi-RH 对所有特征一致），$\square$（细节留给完整写作；此处是"形状正确"的草稿）。

**这页与 LWW §2–§3 的接口**：把他们的 (2.6)–(2.7) 换成上面引理即可得到 Type I 段（Prop 3.1）的相同结论；
§5 主弧的 Prop 5.3 同理。剩下的（真正的）工作是 §4 Type II：在 $h\asymp x$ 时它要处理的
$\sum_{m>U,n>V}\mu(m)c_V(n)\mu(mn+h)$ 的 $h$ 是 $\asymp x$；这一步与 $h$ 无关的推理在 LWW 里由算子方法给出，
但**他们只在 $h=2$ 写下来**。⇒ 下一步就去核 §4 是否用到 $|h|$ 小的事实（如果不用，Remark 3 就成立）。

---

## 10. §4（Type II）里"$h=2$"用在何处（2026-12-27 13:45，读后判断）

LWW §4 的主对象是 $T(M,N)=\sum_{M<m\le2M,\,N<n\le2N}\alpha_m\beta_n\mu(mn+2)\mathcal W(mn+2)$（(4.3)）。

- 关键化简（§4 中反复出现）：把 $a=\prod p_i$（$p_i\in\mathcal P_i$ 且 $p_i\mid mn+2$）提出来，写 $mn+2=ah$，
  用 $\mu(ah)=(-1)^{K}\mu(h)$（当 $(a,h)=1$）。**这一步用到"$p\mid mn+2\Rightarrow p\nmid mn$"**：
  由 $mn+2\equiv 2\pmod p$ 与 $p\ge3$ 得 $p\nmid m$、$p\nmid n$。这是 **"2" 的专用性质**。
- 对我们（$F(N)$ 的 Type II：$\sum_{d>U,\,k>V,\,dk<N}\mu(d)\Lambda(k)\mu(N-dk)$ 的 Vaughan 化）：
  $p\mid N-dk\Rightarrow p\mid N-dk$ 与 $p\mid k$ 推出 $p\mid N$；若 $p\mid N$（$N$ 常被小素数整除），
  就**没有**"$p$ 与 $mn$ 互素"的化简。局部因子必须按 $(p,N)$ 分情况（即奇异级数 $\mathfrak S(N)$ 的局部修正）。
- ⇒ 二点：
  1. **这道"小位移的互素性"是 §4 唯一显式的 $h=2$ 依赖**（其余是 $\mathcal W$ 的局部密度计算，可按 $(p,h)$ 改）；
  2. 换到 $h=-N$ 时出现的是"$p\mid N$ 的局部因子"，与 Huang–Li 的 $\mathcal A(N)=c(N)$ 是同一批局部因子
     —— 也就是我们的命题 6.14 的常数缺口所在的同一处。

**结论（这轮推进）**：Remark 3 的"细节"不是纯技术性的：它要先处理 $p\mid N$ 的局部因子。这给出下一轮最具体的待办：
> 把 LWW §4 的 $\mathcal W$-权与 $(a,h)=1$ 的化简按 $p\mid N$ 修正，验证 Type II 在 $h=-N$ 时是否照样闭合；
> 若闭合，且 (Q$_\Theta$) 成立（§9），则 Quasi-RH ⟹ CBG 就补完了。

### 10.1 局部因子（$p\mid N$ 时的修正，下一轮直接要用的公式）

对我们的 Type II 形式 $N-dk$：对模 $p$ 的密度，
- $p\nmid N$：$\#\{(d,k)\bmod p: p\mid N-dk\}=p$（几何级，与 $mn+2$ 的 1 个 $a\equiv -2$ 情形同）⇒ 密度 $1/p$；
- $p\mid N$：$p\mid N-dk\iff p\mid dk$ ⇒ 有 $p^2-(p-1)^2=2p-1$ 个解 ⇒ 密度 $\frac{2p-1}{p^2}$。

于是"筛权平均"的局部因子 $V_i=\sum_{p\in\mathcal P_i}1/p$ 要改成
$$V_i(N):=\sum_{p\in\mathcal P_i}\begin{cases}1/p,& p\nmid N\ (2p-1)/p^2,& p\mid N\end{cases}$$
（差是 $O(\sum_{p\mid N}1/p)$ 级，与 $\mathcal A(N)=c(N)$ 的局部因子同源）。
**这就是"$p\mid N$ 修正"的具体形状**：下一轮要把 LWW §4 的 $\mathcal W$ 平均按 $V_i(N)$ 重算。

### 10.2 §4 的"2"在机器里到哪儿去了（2026-12-31 读 4.4 后的判断）

- §4.4 的 key 是**线性变换** $T$：$\frac{\det(P,Q)}{D}=2(a-b)\iff\frac{\det(TP,TQ)}{D}=b-a$（即 $\det T=2$），
  把常数 $2$ 的方程化到"斜率差 $1$"的标准形（$\mathcal T_1$ 的核 $\mathbf 1_{t=b-a}$）；之后 4.5–4.7 的
  积分公式 / 辅助算子 / 矩估计都**只依赖这个标准形**，与 $h$ 无关。
- 换 $h=-N$ 时要做的是：找 $\det T=N$ 的 $T$ 把 $\det(P,Q)/D=N(a-b)$ 化到 $t=b-a$。
  **但 $\det T=N$ 在 $p\mid N$ 处不可逆**（$\mathbb P^1(\mathbb F_p)$ 上的变换退化）⇒ 不能直接套用 4.5–4.7；
  退化处的修补恰好给出 §10.1 的局部密度 $V_i(N)$（$p\mid N$: $(2p-1)/p^2$）。
- 另一处是 Lemma A.1（原始向量计数，A 节）：它对 $a,b$ 的互素条件敏感 —— 也是 $N$ 的局部因子入口。
- ⇒ 复算 §4 的工作量 = 把 4.4 的 $T$ 换成"$N$-twisted"版本，并在 $p\mid N$ 处补退化项；
  **不是**只改局部密度的一行。

**可写下的引理形状（下一步要证的）**：对所有 $|h_1|\asymp x$（不假设 $h_1$ 固定），
$\big|Q_Y-Q_Y^{\rm maj}\big|\ll_{A,K,\rho}XYL^{-A}$，其中局部因子是 $V_i(h_1)$。
若这一条证出来，Remark 3（quasi-RH ⟹ $h_1\asymp x$）就补齐，从而 Quasi-RH ⟹ CBG。

## 11. §4.4 的变换 $T$ 的确切形式（2026-12-31 / 2027-01-01 读后）

LWW 取
$$T=\begin{pmatrix}1&0\ \tfrac12&-\tfrac12\end{pmatrix},\qquad \det T=-\tfrac12,\qquad T^{-1}=\begin{pmatrix}1&0\1&-2\end{pmatrix}.$$
于是 $TP=(P_1,\frac{P_1-P_2}{2})$，且 $\det(TP,TQ)/D=-t/2$（$t=\det(P,Q)/D$），
故 $t=2(a-b)\iff\det(TP,TQ)/D=b-a$（$=-t/2$）。
**要点**：这一步把"差 $2(a-b)$"化到标准形"$b-a$"（$\mathcal T_1$ 的核），而 $T^{-1}$ 必须**整**（$T$ 的分子 $\frac12$ 靠 $\mathcal C$ 的
同余条件与 $P_1-P_2$ 的整除性来消化）。

**$h=-N$**：同样的计算要
$$T_h=\begin{pmatrix}1&0\ \tfrac1h&-\tfrac1h\end{pmatrix},\qquad \det T_h=-\frac1h,$$
即需要 $h\mid(P_1-P_2)$ 对所有相关 $P$ 成立 —— 对 $h=2$ 成立（$P$ 的坐标同奇偶性由 $\mathcal C$ 保证），
对 $h=-N$（$N$ 含各种素因子）**不成立**：$T_h$ 不是整矩阵，$\mathcal C$ 的同余条件也不保证 $N\mid(P_1-P_2)$。
⇒ "把 §4.4 的 $T$ 换成 $T_N$"这条最直接的推广**不成立**；要按 $(p,N)$ 分情形重做整个 §4.4–4.8
（等价地：需要 $h\asymp x$ 的"行列式方程 + 退化变换"的新算子机器）。这就是缺口的具体形状。

*附*：$\mathcal C$ 的同余条件（4.36）只涉及 $\mathcal P_i$ 里的素数（$Z$-sifted，$Z=\exp(L^{0.24})$），与 $N$ 的素因子无关。

**（2027-01-01 09:50 补读 4.4）**：$T=\begin{pmatrix}1&0\1/2&-1/2\end{pmatrix}$ 之所以能工作，是因为 $P\in\mathcal C$ ⇒ $P_1\equiv P_2\pmod 2$ ⇒ $TP$ 整。
对 $h=-N$ 需要的 $\det T=-1/h$ 的 $T=\begin{pmatrix}1&0\1/h&-1/h\end{pmatrix}$ 要求 $h\mid P_1-P_2$，
而 $\mathcal C$ 只保证奇偶（$h=2$ 的素因子只有一个 2）。$N$ 的其它素因子/大小都拿不到 ⇒ **换 $T$ 的路不通**，
除非把 $\bmod\ N$ 的同余塞进 $\mathcal C$（那会把 $P$ 的集合变稀疏，4.5–4.7 的计数/A.1 全部要改）。

**（10:06 补读 4.5 的起点）**：$g'=TgE=\begin{pmatrix}u&-2c\ (u-v)/2&d-c\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z)$ 用 $(u-v)/2$（由 $u,v$ 奇）。
对 $h=-N$ 要 $(u-v)/h$；$P\in\mathcal C$ 只保证奇偶 ⇒ $h\mid u-v$ 的 $P$ 只占 $\asymp1/N$ ⇒ **整条 SL2 机制不适用**（定量：密度 $1/N$）。
⇒ 要过 §4 只能"(a) 换一种不需要整 $T$ 的表示；或 (b) 直接在 $t=h(a-b)$ 上重建 4.5–4.7"。两条都未做。
