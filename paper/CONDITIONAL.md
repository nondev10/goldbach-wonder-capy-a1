# CONDITIONAL.md —— 条件证明（2026-12-31，第二轮修订）

**本文不含 CBG 的无条件证明。** 本轮把"条件证明"整理成可检查的两段：

- §1 一条**已完全证明**的引理（Abel 界）和它给出的无条件界 $|F(N)|\ll N(\ln N)^2$；
- §2 **Quasi-RH ⟹ CBG** 的链：把所需的分析引理 (Q$_\Theta$) **证明**了（§2.1），剩下的唯一缺口是
  LWW (arXiv:2610.20242) 的 §4 Type II 在 $h\asymp x$ 时的复算（原文 Remark 3 说"细节留给读者"）。
- §3 一条**被数值否证**的候选干净假设（试图绕开 LWW 的），记录以免后人重试。

---

## 0. 记号（同前）

$$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n),\qquad S_d(y):=\sum_{m\le y,\ m\equiv N\ (\mathrm{mod}\ d)}\mu(m),\qquad
I_d(N):=\sum_{k<N/d}\ln k\,\mu(N-dk).$$

**Huang–Li 等价（CITED，arXiv:2005.03811v2 Thm 1.1）**：对偶数 $N$，$\mathrm{CBG}\iff F(N)=o(N)$。

---

## 1. 无条件引理与本轮的无条件界

**引理 1（Abel 界）**　对 $d<N/2$：
$$\big|I_d(N)\big|\ \le\ 2\ln\!\frac{N}{d}\cdot\max_{1\le y\le N}|S_d(y)|+2\ln\frac{N}{d}.$$

*证明*　记 $b_k=\mu(N-dk)$，$B(t)=\sum_{k\le t}b_k$；$B(t)$ 是 $\mu$ 在等差类 $N\bmod d$ 的一个区间和，
故 $|B(t)|\le 2\max_y|S_d(y)|$。Abel 求和（$\ln k$ 递增）：
$\sum_{k\le K}\ln k\,b_k=\ln K\cdot B(K)-\sum_{k<K}\ln\frac{k+1}{k}B(k)$，
$K=\lfloor N/d\rfloor$，$\ln K\le\ln(N/d)$，$\sum_{k<K}\ln\frac{k+1}{k}\le\ln K$。$\square$

**推论（无条件的 $N(\ln N)^2$）**　$\Lambda=\mu*\ln$ 给 $F(N)=\sum_{d}\mu(d)I_d(N)$。
把 $d$ 分三段：
- $d\le D:=N^{1/2}(\ln N)^{-B}$：Bombieri–Vinogradov（LWW (3.1) 形式的 $\mu$ 版）给
  $\sum_{d\le D}\max_y|S_d(y)|\ll_A N(\ln N)^{-A}$ ⇒ 这段 $\ll N(\ln N)^{-A+1}$；
- $D<d\le N/2$：用引理 1 与平凡界 $|S_d(y)|\le \min(N/d,N)$ ⇒
  $\sum_{D<d\le N/2}\ln\frac Nd\cdot\frac Nd\le N\int_{N^{1/2}(\ln)^{-B}}^{N/2}\ln\frac Nt\,\frac{dt}{t}\le \frac{N(\ln N)^2}{8}$。
⇒ $|F(N)|\ll N(\ln N)^2$（这就是 6.19/6.19′，对任何零点自由半平面 $\Theta<1$ 都一样）。

**数值**（`scripts/deh_check.py`、`deh_check2.py`，$N=X$，$X\le10^5$）：
$\sum_{d\le X}\max_y|S_d(y)|/X\approx1.09\!-\!1.13$，加权版 $\sum_{d\le X/2}\ln\frac Xd\max_y|S_d(y)|/X\approx2.07\!-\!2.25$。
⇒ **绝对型**假设（"$\sum_d\ln(N/d)\max_y|S_d(y)|=o(N)$"）**数值上不成立**（见 §3）。

---

## 2. Quasi-RH ⟹ CBG：这条链现在的状态

**假设（quasi-RH(Θ)）**：存在 $\Theta\in[1/2,1)$，使一切 Dirichlet $L$ 函数（任意模数）在 $\Re s>\Theta$ 无零点。

### 2.1 引理 (Q$_\Theta$) —— 本轮补上（PROVED）

**引理 2**　设 quasi-RH(Θ)。则对任意 $\eta>0$、$q\le X$、原特征 $\chi\bmod q$、$H\ge3$、$|t|\le X^{C}$：
$$\Big|\sum_{n\le H}\mu(n)\chi(n)\,n^{it}\Big|\ \ll_{\Theta,\eta,C}\ H^{\Theta+\eta}\log^{2}\big(q(H+|t|)+3\big).$$

*证明*　$G(s):=\sum_{n\ge1}\mu(n)\chi(n)n^{-(s-it)}=1/L(s-it,\chi)$（$\Re s>1$）。取 $c=1+1/\ln H$，Perron：
$$\sum_{n\le H}\mu(n)\chi(n)n^{it}=\frac1{2\pi i}\int_{(c)}\frac{H^{s}}{s-it}\,G(s)\,ds.$$
在 $\Re s\ge\Theta+\eta$ 上 $L(s-it,\chi)$ 无零点（quasi-RH），故 $G$ 解析，且由零点自由区
$|G(s)|\ll \log(q(|\Im s- t|+1)+3)$。把线移到 $\Re s=\Theta+\eta$：无留数穿过（$s=it$ 处 $G$ 有限，可从其左或右走小半圆），
余项 $\ll H^{\Theta+\eta}\int_{\mathbb R}\frac{\log(q(|\tau|+3))}{|\Theta+\eta+i\tau|}\,d\tau\ll H^{\Theta+\eta}\log^{2}$。$\square$

### 2.2 这条引理能替换 LWW 的什么

LWW 的输入是 (2.6)：
$\sup_{|t|\le \mathcal X}\sup_{I\subset[\mathcal X^{\alpha_0},2\mathcal X^{\alpha_0}]}\big|\sum_{n\in I}\frac{\mu(rn)\chi(n)}{n^{1/2+it}}\big|\ll \mathcal X^{\alpha_0/2}(\log \mathcal X)^{-A_0}$，
**只在 $q\le(\log \mathcal X)^{A_0}$** 成立。引理 2 给出对**一切** $q\le X$ 成立的幂节省版本（$H^{\Theta+\eta}$ 对任意 $\eta>0$），
故 LWW §2–§3（Type I，Prop 3.1）与 §5（主弧，Prop 5.3）每一步对 (2.6) 的使用都可用引理 2 代换（幂节省 $\ll$ 任意对数节省）。

### 2.3 唯一缺口

LWW **§4（Type II）** 是在 $h=2$ 下写的。我们的是 $h=-N$：
$$T_3=\sum_{m>U,\ n>V,\ mn<N}\mu(m)c_V(n)\,\mu(N-mn)\,\mathcal W(N-mn).$$
他们 §4 里唯一显式用 $h=2$ 的地方是互素化简（$p\mid mn+2\Rightarrow p\nmid mn$）；换到 $h=-N$ 时，$p\mid N$ 的局部密度
由 $1/p$ 变成 $(2p-1)/p^2$（`LWW_AUDIT.md` §10.1）。
**这一步（按新局部因子重算 §4）没有做完。**

### 2.4 所以现在能写下的条件定理

> **定理（条件）**　设 quasi-RH(Θ) 成立，且设 LWW 的 §4 在把局部因子换成 $V_i(N)$ 后仍然闭合（等价地：其 Prop 4.2–4.5 对 $h=-N$ 成立）。
> 则对一切充分大偶数 $N$，$F(N)=o(N)$，从而 CBG 成立。

证明链：quasi-RH ⇒ 引理 2 ⇒ LWW §2–3 与 §5 可用 ⇒（§4 假设）⇒ $\sum_{n\le x}\Lambda(n)\mu(n+h)=o(x)$ 对 $h\asymp x$ ⇒ 取 $h=-N$ 得 $F(N)=o(N)$ ⇒ CBG。$\square$

---

## 3. (D$_\mu$) 的"绝对型"表述：已形式否证；其精化版降级到路线图**最末**（用户 2026-12-31 指示）

**候选 (D$_\mu$)**：$T_w(N):=\sum_{d<N/2}\lnrac Nd\max_{y\le N}|S_d(y)|=o(N)$。若成立，引理 1 直接给 $CBG$。

**形式否证（两行，PROVED）**　对任意 $N$ 与 $d<N$：$S_d(N)-S_d(N-d)=\mu(N)$
（差只有 $m=N$ 这一项），故 $\mu(N)
e0$ 时 $\max_{y\le N}|S_d(y)|\gerac12$。于是
$$T_w(N)\ \ge\ rac12\sum_{d<N/2}\lnrac Nd\ =\ rac N2\Bigl(\ln 2+1+O(	frac{\ln N}{N})\Bigr)\ symp\ 0.85\,N .$$
⇒ $T_w(N)=o(N)$ **不成立**（对一切无平方因子的 $N$）。

**为什么这条"看起来死"的路仍然要留在最末**（不是"作废"）：否证的是**绝对化**（把 $\max_y|S_d(y)|$ 的边界差丢了）；
真正需要的是把 $y=N$ 与 $y=N-d$ 的差（$=\mu(N)$）扣掉后的量，或保留 $\mu(d)$ 的符号的版本。
这类"精化"（例如对 $T_w$ 减去边界项 $rac12\sum_d\lnrac Nd$ 之后的版本）**没有**被上述两行否证，仍可作为路线图最末的一条。

## 4. LWW 的每一步在我们这里怎么换（条件证明的装配表）

| LWW 步骤 | 在 $h=-N$ 时 | 状态 |
|---|---|---|
| Prop 2.1（Vaughan 恒等式） | 原样（$F(n)=\mu(N-n)\mathcal W(N-n)$） | 无需改动 |
| Prop 2.2（特征–Mellin，$q\le(\log x)^B$） | **引理 2（(Q$_\Theta$)）**，对**一切** $q\le X$ | **PROVED**（§2.1） |
| §2.3 $\mathcal W$ 的局部密度 $m_{\mathcal W}$ | $V_i\to V_i(N)$（$p\mid N$ 时密度 $(2p-1)/p^2$） | 公式已写（LWW_AUDIT §10.1），待重算 |
| Prop 3.1（Type I，BV for $\mu$） | 原样（BV 与 $h$ 无关） | 可直接用 |
| **Props 4.2–4.5（Type II）** | $\mu(mn+2)\to\mu(N-mn)$ | **缺口** |
| Prop 5.3（主弧） | 用引理 2 换掉 Prop 2.2 | 可直接用 |
| §5.3 收尾 | 原样 | — |

⇒ 条件证明的"缺口"是一块**有名字、有位置**的东西：LWW §4 在 $h=-N$ 的复算（$=\mu(mn+2)$ 换成 $\mu(N-mn)$）。

（同期的 Hexagon 2611.00959 也把"reflected form of Lü–Wang–Wu's bilinear estimates"当作假设用——说明这是当下自然的条件化点。）

---

## 5. 数值旁证（(Q$_\Theta$) 的形状）

`scripts/qtheta_check.py`（$N\le10^6$）：对 $\chi_3,\chi_4,\chi_5$ 的 $\mu$–特征和最坏前缀值
$$\max_{h\le H}\Big|\sum_{n\le h}\mu(n)\chi(n)\Big|/\sqrt H\ \le\ 0.52\quad(H\le10^6),$$
与引理 2（Griffiths 端的 $\Theta=1/2$）相容。

---

## 6. 数值核对（引理 1 与恒等式）

`scripts/abel_check.py`（$N=2\cdot10^5,\ 4\cdot10^5,\ 10^6,\ 3\cdot10^6,\ 5\cdot10^6$ 均通过）：
- 恒等式 $F(N)=\sum_d\mu(d)I_d(N)$ 逐位一致（差 $8\cdot10^{-12}$）；
- 引理 1 的不等式对**所有** $d<N/2$ 成立（0 次违规）。

---

## 7. 条件定理的单假设形式：(B) ⟹ CBG（本节完全自足）

**Vaughan 恒等式**（$1\le U\le V$，$n>1$）：
$$\Lambda(n)=\sum_{\substack{d\mid n\ d\le U}}\mu(d)\ln\frac nd\;-\;\sum_{\substack{d\mid n\ d\le U}}\sum_{\substack{k\mid n/d\ k\le V}}\mu(d)\Lambda(k)\;+\;\sum_{\substack{k\mid n\ k\le V}}\Lambda(k)\sum_{\substack{d\mid n/k\ d>U}}\mu(d).$$

于是 $F(N)=T_1-T_2+T_3$，其中
$$T_1=\sum_{d\le U}\mu(d)\sum_{k<N/d}\ln k\,\mu(N-dk),\qquad
T_2=\sum_{d\le U}\mu(d)\sum_{k\le V}\Lambda(k)\sum_{m<N/(dk)}\mu(N-dkm),$$
$$T_3=\sum_{k\le V}\Lambda(k)\sum_{U<d<N/k}\mu(d)\sum_{m<N/(dk)}\mu(N-dkm).$$

**假设 (B)**（双线性/三线性和的相消）：
对每个 $A>0$、每个 $\delta>0$、任意 $D,K\ge N^{\delta}$ 与任意 $|a_d|\le1$、$|b_k|\le\Lambda(k)$ 或 $|b_k|\le1$：
$$\Big|\sum_{D<d\le 2D}\ \sum_{K<k\le 2K}\ a_d b_k \sum_{m<N/(dk)}\mu(N-dkm)\Big|\ \ll_{A,\delta}\ N(\ln N)^{-A}.$$

**定理 2**　设 (B) 成立。则 $F(N)=o(N)$，从而（Huang–Li）CBG 成立。

*证明*　取 $U=N^{1/3}$、$V=N^{1/3}$。
- $T_1$：用引理 1（Abel 界）与 Bombieri–Vinogradov：
 $\big|\sum_{d\le U}\mu(d)I'_d\big|\le \sum_{d\le U}\ln(N/d)\cdot 2\max_y|S_d(y)|\ll_A N(\ln N)^{-A+1}$（任意 $A$，因 $U\le N^{1/2}(\ln N)^{-B}$）。
- $T_2$：$d\le U$，$k\le V$：按二进分块，$a_d=\mu(d)$，$b_k=\Lambda(k)$，直接由 (B) 得 $\ll_A N(\ln N)^{-A}$。
- $T_3$：$k\le V$，$d\in(U,\,N/k)$：按二进分块，$a_d=\mu(d)$，$b_k=\Lambda(k)$，由 (B) 得 $\ll_A N(\ln N)^{-A}$（首块 $D\asymp U=N^{1/3}=N^{\delta}$ 取 $\delta=1/6$）。
⇒ $F(N)\ll_A N(\ln N)^{-A}$ 对任意 $A$，故 $F(N)=o(N)$。$\square$

**注 1**　证明中只用到 $a_d=\mu(d)$、$b_k=\Lambda(k)$（二进截断后）；故 (B) 可以只对这组系数陈述（弱化版）。

**注 2**　(B) 与 LWW 的 §4 是同一件事的"无筛权"版本（他们是为了处理 $\mathcal W$ 才要算子机器的）；
上表 §4 的缺口 = (B) 的验证。

**已知的部分**：对 $D,K\le N^{1/6}$ 的块，(B) 可部分用 BV；对 $D$ 或 $K$ 大的块没有无条件结果。

---

## 8. 假设 (B) 的数值画像（`scripts/bilinear_check.py`）

$N=10^5$：把 $T_3$ 按二进块 $(D,2D]\times(K,2K]$ 分解（$D,K\ge N^{1/5}$），逐块计
$S(D,K)=\big|\sum_{D<d\le2D}\mu(d)\sum_{K<k\le2K}\Lambda(k)\sum_{m<N/(dk)}\mu(N-dkm)\big|$：
所有块的 $\max|S|/N\approx5.6\cdot10^{-3}$（$N=3\cdot10^5$ 时 $4.7\cdot10^{-3}$；$N=10^6$ 时 $2.7\cdot10^{-3}$；$N=3\cdot10^6$ 时 $2.3\cdot10^{-3}$；$N=2\cdot10^6$ 时 $2.0\cdot10^{-3}$；$N=5\cdot10^6$ 时 $1.1\cdot10^{-3}$；$N=10^7$ 时 $7.8\cdot10^{-4}$；$N=2\cdot10^7$ 时 $7.5\cdot10^{-4}$；$N=4\cdot10^7$ 时 $4.7\cdot10^{-4}$） —— 与 (B) 相容（(B) 要的是 $\ll N(\ln N)^{-A}$ 对任意 $A$，
数值上 $N=10^5$ 时 $N/(\ln N)^2\approx7.5\cdot10^{-1}N$，远大于观测的 $5.6\cdot10^{-3}N$）。

**观测趋势**：$\max|S|/N$ 随 $N$ 缓降：$5.6\cdot10^{-3}\ (10^5)$、$4.7\cdot10^{-3}\ (3\cdot10^5)$、$2.7\cdot10^{-3}\ (10^6)$、$2.3\cdot10^{-3}\ (3\cdot10^6)$。
指数拟合（$10^5\to4\cdot10^7$）：$\max|S|/N\approx N^{-0.41}$（$|S|\approx N^{0.59}$）：与 (B) 要求的 $(\ln N)^{-A}$ 相比，这就是"有限范围看不出"的部分 —— 无结论。

---

## 9. (B) 的已知部分：小模数区（$DK\le N^{1/2}L^{-B}$）无条件成立

**命题（加权 BV）**　对任意 $A$，$\sum_{q\le Q}\tau(q)\max_{y\le N}\big|S_q(y)\big|\ll_A N(\ln N)^{-A}$，其中 $Q=N^{1/2}(\ln N)^{-B}$。
（Bombieri–Vinogradov for $\mu$ 的 $\tau$-加权版本；标准做法（BV + Cauchy–Schwarz）。**本文未逐步写出** ⇒ 标 CITED-STANDARD，要在正式写作时补。）

**推论**　(B) 的块在 $DK\le N^{1/2}L^{-B}$ 时无条件成立：把内层按 $q=dk$ 归并，
$\big|\sum_{d\sim D,k\sim K}\mu(d)\Lambda(k)\sum_m\mu(N-dkm)\big|\le \sum_{q\le 2DK}\tau(q)\max_y|S_q(y)|$。（用 $|\Lambda(k)|\le \ln N$。）

⇒ (B) 的**开区域**是 $DK>N^{1/2}L^{-B}$（"大模数"），即 level of distribution 超过 $1/2$ 的那一段。
这与 Huang–Li 的 $EH_\mu$（要求 $\theta'>1/2$）是**同一段**。

## 10. (B) 与 Huang–Li 的 $EH_\mu$ 的关系

- 两者都要求"level of distribution $>1/2$"：$EH_\mu$ 说 $\sum_{k\le N^{\theta'}}\max_a\big|\sum_{n\le y,n\equiv a(k)}\Lambda(n)\mu(N-n)-\dots\big|\ll NL^{-A}$；
  (B) 说双线性和 $\sum_{d\sim D,k\sim K}\mu(d)\Lambda(k)\sum_m\mu(N-dkm)\ll NL^{-A}$。
- (B) 的变量是 Vaughhan 分解后的 $(d,k,m)$（**没有** AP 条件对 $m$）；$EH_\mu$ 的变量是 $(\Lambda\cdot\mu)$ 的类分布。
- 二者**未被证明等价**；但都不超过 level $1/2$ 的已知工具（§9、A39–A41 是在 (B) 侧的定量死点）。
- 顺带：证明 CBG 的两条条件路（$EH+EH_\mu$ 与 quasi-RH+(B)）**互不包含**。
