# VERIFY_GRH_IMPLIES_CBG.md —— 复核「GRH ⟹ CBG」（2027-01-01 12:10，UTC 05:55）

**背景**：Hexagon（arXiv:2612.00985，二手来源，未评议）转述 Lin 的结果：GRH 下
$$\Sigma(N):=\sum_{p<N}\mu(N-p)\ \ll_\epsilon\ \pi(N)(\ln N)^{-1/2+\epsilon},\qquad N\ \text{偶数}.$$
本文件的任务是**独立复核**这条转述能否推成 CBG，以及每一步依赖谁。

---

## 0. 用到的两个已读输入

- **(HL)** Huang–Li，arXiv:2005.03811v2，Thm 1.1（本工作已逐条核对，见 `HL_AUDIT.md`）：
 $\mathrm{CBG}\iff F(N):=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)$。
- **(L)** Lin 的界（**转述**，见上）：仅由 Hexagon 2612.00985 的描述得知；
 本工作**未读原文**。见 §4 的注意。

---

## 1. 精确分解恒等式（本轮零点加，已数值核对）

对偶数 $N$：
$$F(N)=\sum_{p<N}(\ln p)\,\mu(N-p)\;+\;\sum_{k\ge2}\ \sum_{\substack{p^k<N}}\ (\ln p)\,\mu(N-p^k).\tag{1}$$

证明：$\Lambda(n)=\ln n$ 当 $n$ 是素数；$\Lambda(p^k)=\ln p$（$k\ge1$）；$\Lambda(1)=0$；$n$ 非素数幂时 $\Lambda(n)=0$。
把 $n\mid2,\dots,N-1$ 按 $n=p$、$n=p^k\ (k\ge2)$、其余 三类分开，其余类 $\Lambda(n)=0$。故 (1) 是恒等式（不是渐近式）。

数值核对（`scripts/h1_check.py` 之外的单次脚本，$N=10^4,3\cdot10^4,10^5,3\cdot10^5$）：两侧之差 $\le 3\cdot10^{-12}$（浮点舍入）。
即 (1) **逐点成立**。

第二项的大小（无条件）：
$$E(N):=\sum_{k\ge2}\sum_{p^k<N}\ln p\,\mu(N-p^k),\qquad
|E(N)|\le\sum_{p\le\sqrt N}\ln p+\sum_{k\ge3}\sum_{p\le N^{1/3}}\ln p=O(\sqrt N,\; N^{1/3}\ln N)=O(\sqrt N).\tag{2}$$

## 2. 部分求和把 $\ln p$ 换成 $\ln N$（常数只能是 $O(N/\ln N)$）

设 $A(t)=\sum_{p<t}\mu(N-p)$，于是 $|A(t)|\le\pi(t)$（**无条件**），$A(N)=\Sigma(N)$。
Stieltjes 部分求和（$f(p)=\ln p$）：
$$\sum_{p<N}\ln p\,\mu(N-p)=A(N)\ln N-\int_2^N \frac{A(t)}{t}\,dt.$$
由 $|A(t)|\le\pi(t)\le t/(\ln t-1)$（$t\ge3$）：
$$\Big|\int_2^N\frac{A(t)}{t}dt\Big|\le\int_2^N\frac{dt}{\ln t-1}=O\!\left(\frac{N}{\ln N}\right).\tag{3}$$

**因此**
$$F(N)=\ln N\cdot\Sigma(N)+O\!\left(\frac{N}{\ln N}\right)+O(\sqrt N),\tag{4}$$
并且 (4) **不假设任何东西**（只用了 (1)(2)(3)）。

## 3. 代入 (L)

由 (L)：$|\Sigma(N)|\ll_\epsilon \pi(N)(\ln N)^{-1/2+\epsilon}\ll \dfrac{N(\ln N)^{-1/2+\epsilon}}{\ln N}$；
故 $\ln N\cdot|\Sigma(N)|\ll_\epsilon N(\ln N)^{-1/2+\epsilon}=o(N)$。连同 (4)：
$$F(N)=o(N)\ \Longrightarrow\ (\mathrm{HL})\ \Longrightarrow\ \mathrm{CBG}.\qquad\blacksquare$$

**结论**：(L) 与 (HL) ⟹ CBG，这条链在纸面上是**完整、无缺环**的。
（(HL) 是「无条件的等价」，我们核过；本文件的 (1)–(4) 是初等恒等式 + 部分求和 + 一个无条件 $O(N/\ln N)$ 误差。）

## 4. 注意（诚实清单）

1. **(L) 不是我读到的**。只有 Hexagon 2612.00985 的转述；Lin 的原文、假设（是否也要 $\chi$ 的零点 = GRH 全部？是否要求 $N$ 偶？）未核。
   在读到原文前，本工作只能写「**据 Hexagon 转述**」。
2. 即使 (L) 属实，那也只是「别人的条件定理 + 传统部分求和」，**不是我们的成果**。
3. 若 OpenAI 的 ERH / Alpöge 的 GRH 宣布成立，则 CBG 被推出 —— 但那是**未经同行评议**的宣布，本仓库不把它当成无条件 CBG。
4. **我们的路线与此不重叠**：(B)/(U)/(C) 的链（`CONDITIONAL.md` §7、§11、§12.1）不含任何零点信息，
   只含双线性相消型假设。GRH 路线走的是显式公式 + 零点自由区域；两者共享的只有 (HL) 这个等价。
5. **(L) 的意义对我们是坏消息也是好消息**：
 - 坏：若 (L) 已被别人做出且 GRH 已证，CBG 的「主战场」不在我们这里（我们仍在 (B)）。
 - 好：这说明「$\Sigma(N)=o(\pi(N))$」是**够用**的强度（比 $F(N)=o(N)$ 弱，比 $EH_\mu$ 弱得多）。
   我们的 (B) 若能证，则 $F(N)=o(N)$ 直接成立；反向不成立 —— 两个假设不可互推。

## 5. 复核用的对数检查（可选）

$N=10^4$：$\Sigma=65$, $\ln N\,\Sigma=598.7$, $F=463.0$，差 135.7（(4) 中的 $O(N/\ln N)\approx 868$，相符）；
$N=3\cdot10^4$：$\Sigma=-8$, $\ln N\Sigma=-82.5$, $F=-138.7$，差 56.3；
$N=10^5$：$\Sigma=-4$, $\ln N\Sigma=-46.1$, $F=-92.0$，差 45.9；
$N=3\cdot10^5$：$\Sigma=169$, $\ln N\Sigma=2131.3$, $F=1779.6$，差 351.7。
即「主项 $\ln N\Sigma$ + 误差 $O(N/\ln N)$」在数值上完全按 (4) 呈现。
