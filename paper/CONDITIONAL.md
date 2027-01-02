# CONDITIONAL.md —— 条件证明（2026-12-31，第二轮修订）

**本文不含 CBG 的无条件证明。** 本轮把"条件证明"整理成可检查的两段：

- §1 一条**已完全证明**的引理（Abel 界）和它给出的无条件界 $|F(N)|\ll N(\ln N)^2$；
- §2 **Quasi-RH ⟹ CBG** 的链：把所需的分析引理 (Q$_\Theta$) **证明**了（§2.1），剩下的唯一缺口是
  LWW (arXiv:2610.20242) 的 §4 Type II 在 $h\asymp x$ 时的复算（原文 Remark 3 说"细节留给读者"）。
- §3 一条**被数值否证**的候选干净假设（试图绕开 LWW 的），记录以免后人重试。
- §9 加权 BV（已证）；§11 一致两点 Chowla (C) ⟹ CBG。
- **2026-12-31 纸笔轮的更正**：§2.1 的 Perron 分母（应为 $\frac{H^s}{s}$）、§3 的常数（$0.423N$）、
  §7 的 Vaughan 恒等式（第三项 $k>V$）与 (B) 的范围（$D,K\ge1$）。

---

## 0. 记号（同前）

$$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n),\qquad S_d(y):=\sum_{m\le y,\ m\equiv N\ (\mathrm{mod}\ d)}\mu(m),\qquad
I_d(N):=\sum_{k<N/d}\ln k\,\mu(N-dk).$$

**Huang–Li 等价（CITED，arXiv:2005.03811v2 Thm 1.1，需 $EH+EH_\mu$）**：对偶数 $N$，$\mathrm{CBG}\iff F(N)=o(N)$（见 `CORRIGENDA_2027-01-01.md`）。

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

*证明*（2026-12-31 修正了 Perron 分母：旧稿写 $\frac{H^s}{s-it}$，应为 $\frac{H^s}{s}$。验证：$\frac1{2\pi i}\int_{(c)}\frac{H^s}{s}\sum_n\mu(n)\chi(n)n^{it}n^{-s}ds=\sum_{n\le H}\mu(n)\chi(n)n^{it}$。）

$G(s):=\sum_{n\ge1}\mu(n)\chi(n)n^{-(s-it)}=1/L(s-it,\chi)$（$\Re s>1$）。取 $c=1+1/\ln H$，Perron：
$$\sum_{n\le H}\mu(n)\chi(n)n^{it}=\frac1{2\pi i}\int_{(c)}\frac{H^{s}}{s}\,\frac{ds}{L(s-it,\chi)}.$$
把线左移到 $\Re s=\Theta+\eta$。由 quasi-RH，$L(s,\chi)$ 在 $\Re s\ge\Theta+\eta$ 无零点，故被积函数在 $\Theta+\eta\le\Re s\le c$ 内除 $s=0$ 外解析。
- 留数项：$s=0$ 处留数为 $1/L(-it,\chi)$（$t=0$ 且 $\chi$ 偶时 $L(0,\chi)=0$，是二阶极点，给 $O(\log H)$）；二者都 $\ll\log H\cdot\log(q(|t|+3)+3)$，被主项 $H^{\Theta+\eta}$ 吸收。
- 新线上的积分：由零点自由区（quasi-RH）$|1/L(\sigma+i\tau,\chi)|\ll\log(q(|\tau-t|+1)+3)$（$\sigma\ge\Theta+\eta$）与 $|s|\ge\Theta+\eta$，
$$\ll H^{\Theta+\eta}\int_{\mathbb R}\frac{\log(q(|\tau-t|+1)+3)}{|\Theta+\eta+i\tau|}\,d\tau\ \ll\ H^{\Theta+\eta}\log^{2}\big(q(|t|+H)+3\big).\ \square$$

*注*　这是 quasi-RH 下"短特征和"的标准界（GRH 端 $\Theta=1/2$ 的版本是熟知的）。量纲上 $H^{\Theta+\eta}$ 对任何 $\eta>0$。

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

**候选 (D$_\mu$)**：$T_w(N):=\sum_{d<N/2}\ln\frac{N}{d}\,\max_{y\le N}|S_d(y)|=o(N)$。若成立，引理 1 直接给 $CBG$。

**形式否证（两行，PROVED）**　对任意 $N$ 与 $d<N$：$S_d(N)-S_d(N-d)=\mu(N)$
（差只有 $m=N$ 这一项），故 $\mu(N)\ne0$ 时 $\max_{y\le N}|S_d(y)|\ge\frac12$。于是
$$T_w(N)\ \ge\ \frac12\sum_{d<N/2}\ln\frac{N}{d}\ =\ \frac{N}{4}\Bigl(\ln 2+1+o(1)\Bigr)\ \approx\ 0.423\,N ,$$
（用 $\sum_{d<N/2}\ln(N/d)=\frac N2(\ln2+1)+O(\ln N)$；2026-12-31 修正：旧稿此处把常数写成 $0.85N$，差因子 2）。
⇒ $T_w(N)=o(N)$ **不成立**（对一切无平方因子的 $N$）。

**为什么这条"看起来死"的路仍然要留在最末**（不是"作废"）：否证的是**绝对化**（把 $\max_y|S_d(y)|$ 的边界差丢了）；
真正需要的是把 $y=N$ 与 $y=N-d$ 的差（$=\mu(N)$）扣掉后的量，或保留 $\mu(d)$ 的符号的版本。
这类"精化"（例如对 $T_w$ 减去边界项 $\frac12\sum_d\ln\frac Nd$ 之后的版本）**没有**被上述两行否证，仍可作为路线图最末的一条。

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

**Vaughan 恒等式**（$1\le U\le V$，$n>V$；**2026-12-31 更正**：第三项的和对 $k>V$（旧稿误写 $k\le V$）；$n\le V$ 时多一个边界项，其贡献 $\ll V\ln N$）：
$$\Lambda(n)=\sum_{\substack{d\mid n\ d\le U}}\mu(d)\ln\frac nd\;-\;\sum_{\substack{d\mid n\ d\le U}}\sum_{\substack{k\mid n/d\ k\le V}}\mu(d)\Lambda(k)\;+\;\sum_{\substack{k\mid n\ k>V}}\Lambda(k)\sum_{\substack{d\mid n/k\ d>U}}\mu(d).$$

*推导与数值核对*：记 $S_1,S_2$ 为前两项，则（用 $\sum_{d\mid m}\mu(d)=\mathbf 1_{m=1}$）
$S_1-S_2=\sum_{k>V}\Lambda(k)\sum_{d\le U,d\mid n/k}\mu(d)=-\sum_{k>V}\Lambda(k)\sum_{d>U,d\mid n/k}\mu(d)+\Lambda(n)\mathbf 1_{n>V}$。
数值：$U=5,V=7,N=300$，恒等式对全部 $n>7$ 逐位成立（差 $<10^{-9}$），只有 $n\le V$ 的 5 个值不成立。

于是 $F(N)=T_1-T_2+T_3+O(V\ln N)$，其中
$$T_1=\sum_{d\le U}\mu(d)\sum_{k<N/d}\ln k\,\mu(N-dk),\qquad
T_2=\sum_{d\le U}\mu(d)\sum_{k\le V}\Lambda(k)\sum_{m<N/(dk)}\mu(N-dkm),$$
$$T_3=\sum_{k>V}\Lambda(k)\sum_{\substack{d>U\ d<N/k}}\mu(d)\sum_{m<N/(dk)}\mu(N-dkm).$$

**假设 (B)**（双线性/三线性和的相消；**2026-12-31 放宽**为所有 $D,K\ge1$——原稿写 $D,K\ge N^{\delta}$，但 $T_2$ 含小 $D$ / 小 $K$ 的块）：
对每个 $A>0$、任意 $D,K\ge1$ 与任意 $|a_d|\le1$、$|b_k|\le\Lambda(k)$ 或 $|b_k|\le1$：
$$\Big|\sum_{D<d\le 2D}\ \sum_{K<k\le 2K}\ a_d b_k \sum_{m<N/(dk)}\mu(N-dkm)\Big|\ \ll_{A}\ N(\ln N)^{-A}.$$

**定理 2**　设 (B) 成立。则 $F(N)=o(N)$；**再加 Huang–Li 的 $EH_\mu(N^{	heta'})$（$	heta'>1/2$）**（见 `CORRIGENDA_2027-01-01.md`）则 CBG 成立。

*证明*　取 $U=V=N^{1/3}$。
- $T_1$：用引理 1（Abel 界）与 Bombieri–Vinogradov：
 $\big|\sum_{d\le U}\mu(d)I_d\big|\le \sum_{d\le U}\ln(N/d)\cdot 2\max_y|S_d(y)|\ll_A N(\ln N)^{-A+1}$（任意 $A$，因 $U\le N^{1/2}(\ln N)^{-B}$）。
- $T_2$：$d\le U$，$k\le V$：按二进块 $(D,2D]\times(K,2K]$ 分（$D<K$ 各从 1 起），每块用 (B)（$a_d=\mu(d)$，$b_k=\Lambda(k)$）得 $\ll N(\ln N)^{-A'}$；块数 $O(\ln^2N)$，取 $A'$ 大吸收。
- $T_3$：$k>V$，$d>U$：二进块都满足 $D,K\ge N^{1/3}$，由 (B) 同得 $\ll_A N(\ln N)^{-A}$。
- 边界项 $O(V\ln N)=O(N^{1/3}\ln N)$ 可略。
⇒ $F(N)\ll_A N(\ln N)^{-A}$ 对任意 $A$，故 $F(N)=o(N)$。$\square$

*数值核对*（$N=300$，$U=V=5$）：$F-T_1+T_2-T_3=2.302585=\ln 10=\sum_{n\le V}\Lambda(n)\mu(N-n)$（$298=2\cdot149,\ 295=5\cdot59$ 平方自由）——即**恰好**只剩边界项。

**注 1**　证明中只用到 $a_d=\mu(d)$、$b_k=\Lambda(k)$（二进截断后）；故 (B) 可以只对这组系数陈述（弱化版）。

**注 2**　(B) 与 LWW 的 §4 是同一件事的"无筛权"版本（他们是为了处理 $\mathcal W$ 才要算子机器的）；
上表 §4 的缺口 = (B) 的验证。

**已知的部分**：对 $D,K\le N^{1/6}$ 的块，(B) 可部分用 BV；对 $D$ 或 $K$ 大的块没有无条件结果。

---

## 8. 假设 (B) 的数值画像（`scripts/bilinear_check.py`）

$N=10^5$：把 $T_3$ 按二进块 $(D,2D]\times(K,2K]$ 分解（$D,K\ge N^{1/5}$），逐块计
$S(D,K)=\big|\sum_{D<d\le2D}\mu(d)\sum_{K<k\le2K}\Lambda(k)\sum_{m<N/(dk)}\mu(N-dkm)\big|$：
所有块的 $\max|S|/N\approx5.6\cdot10^{-3}$（$N=3\cdot10^5$ 时 $4.7\cdot10^{-3}$；$N=10^6$ 时 $2.7\cdot10^{-3}$；$N=3\cdot10^6$ 时 $2.3\cdot10^{-3}$；$N=2\cdot10^6$ 时 $2.0\cdot10^{-3}$；$N=5\cdot10^6$ 时 $1.1\cdot10^{-3}$；$N=10^7$ 时 $7.8\cdot10^{-4}$；$N=2\cdot10^7$ 时 $7.5\cdot10^{-4}$；$N=4\cdot10^7$ 时 $4.7\cdot10^{-4}$；$N=8\cdot10^6$ 时 $1.16\cdot10^{-3}$；$N=1.6\cdot10^7$ 时 $6.63\cdot10^{-4}$） —— 与 (B) 相容（(B) 要的是 $\ll N(\ln N)^{-A}$ 对任意 $A$，
数值上 $N=10^5$ 时 $N/(\ln N)^2\approx7.5\cdot10^{-1}N$，远大于观测的 $5.6\cdot10^{-3}N$）。

**观测趋势**：$\max|S|/N$ 随 $N$ 缓降：$5.6\cdot10^{-3}\ (10^5)$、$4.7\cdot10^{-3}\ (3\cdot10^5)$、$2.7\cdot10^{-3}\ (10^6)$、$2.3\cdot10^{-3}\ (3\cdot10^6)$。
指数拟合（$10^5\to4\cdot10^7$）：$\max|S|/N\approx N^{-0.41}$（$|S|\approx N^{0.59}$）：与 (B) 要求的 $(\ln N)^{-A}$ 相比，这就是"有限范围看不出"的部分 —— 无结论。

---

## 9. (B) 的已知部分：小模数区（$DK\le N^{1/2}L^{-B}$）无条件成立

**命题（加权 BV）**　对任意 $A$，$\sum_{q\le Q}\tau(q)\max_{y\le N}\big|S_q(y)\big|\ll_A N(\ln N)^{-A}$，其中 $Q=N^{1/2}(\ln N)^{-B}$。

*证（2026-12-31 补写：把原 CITED-STANDARD 降为"经典 BV + 一行"）*
**输入**（经典）：对任意 $A'>0$，$\sum_{q\le Q}\max_{y\le N}|S_q(y)|\ll_{A'}N(\ln N)^{-A'}$（BV for $\mu$；由 $\mu\ln=\mu*\Lambda$ 从 BV for $\Lambda$ 转移，Davenport）。**权的吸收**：$\tau(q)\ll_\epsilon q^{\epsilon}$，取 $\epsilon=(A'-A)\frac{\ln\ln N}{\ln N}$ 得 $\max_{q\le Q}\tau(q)\ll(\ln N)^{A'-A}$。于是
$$\sum_{q\le Q}\tau(q)\max_{y}|S_q(y)|\le \Big(\max_{q\le Q}\tau(q)\Big)\sum_{q\le Q}\max_y|S_q(y)|\ll(\ln N)^{A'-A}\cdot N(\ln N)^{-A'}=N(\ln N)^{-A}.\ \square$$
（结论：$\tau$ 权是"免费"的——目标误差是 $(\ln N)$ 的任意幂，任何 $q^{o(1)}$ 权都能被吸收。）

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

---

## 11. 一致两点 Chowla (C) ⟹ (B)：CS over $d$ 的完整归约（2026-12-31 纸笔）

**假设 (C)（一致两点 Chowla）**：对每个 $A>0$，任意 $X\le N$ 与任意整系数仿射型
$\ell_i(u)=c_iu+b_i$（$(c_1,b_1)\ne(c_2,b_2)$，无恒公因子素因子），
$$\Big|\sum_{u\le X}\mu(\ell_1(u))\,\mu(\ell_2(u))\Big|\ \ll_A\ X(\ln X)^{-A}\cdot\mathfrak S(\ell_1,\ell_2),$$
其中 $\mathfrak S$ 是通常的奇异级数（$\mathfrak S\le N^{o(1)}$）。为简写，下面把 $\mathfrak S$ 吸收进 $(\ln N)$ 的幂。

**定理 3**　(C) ⟹ (B)（$o(N)$ 形式）⟹ CBG。

*证明*（对 $d$ 的 Cauchy–Schwarz；2026-12-31 稿）

记 $T(d)=\sum_{k\sim K}\Lambda(k)\sum_{m\le N/(dk)}\mu(N-dkm)$，于是 $B=\sum_{d\sim D}\mu(d)T(d)$ 且
$$|B|^2\le D\sum_{d\sim D}|T(d)|^2 .$$

**把 $T(d)$ 写成"$\mu$ 乘一个系数序列"**：令 $\tilde\Lambda_K(n)=\sum_{k\mid n,\,k\sim K}\Lambda(k)$，则
$$T(d)=\sum_{n\le N/d}\tilde\Lambda_K(n)\,\mu(N-dn).$$
（$n=km$，$k\sim K$。）注意 $\sum_{n\le X}\tilde\Lambda_K(n)=\sum_{k\sim K}\Lambda(k)\lfloor X/k\rfloor\ll XL$。

**展开 $|T(d)|^2$**：
$$|T(d)|^2=\underbrace{\sum_{n\le N/d}\tilde\Lambda_K(n)^2\mu^2(N-dn)}_{D_1(d)}
+\underbrace{\sum_{\substack{n_1\ne n_2\le N/d}}\tilde\Lambda_K(n_1)\tilde\Lambda_K(n_2)\,\mu(N-n_1d)\mu(N-n_2d)}_{D_2(d)}.$$

- 对角：$\sum_{n\le X}\tilde\Lambda_K(n)^2\ll XL^{5}$（$\tilde\Lambda_K(n)\le\tau(n)\ln n$，$\sum_{n\le X}\tau^2(n)\ll XL^{3}$），
 故 $D_1(d)\ll (N/d)L^5$。
- 非对角：对每对 $(n_1,n_2)$，内层 $\sum_{d\sim D}\mu(N-n_1d)\mu(N-n_2d)$ 是 (C) 中 $u=d$ 型、斜率为 $-n_1,-n_2$、截距同为 $N$ 的两点 Chowla 和
  ⇒ $\ll D L^{-A'}$（$\mathfrak S$ 已吸收）。于是
 $$D_2(d)\ll D L^{-A'}\Big(\sum_{n\le N/d}\tilde\Lambda_K(n)\Big)^2\ll D L^{-A'}\Big(\frac Nd\Big)^2L^2 .$$

**求和**：$\sum_{d\sim D}\frac1d\asymp1$，$\sum_{d\sim D}\frac1{d^2}\asymp\frac1D$，所以
$$\sum_{d\sim D}|T(d)|^2\ll NL^5+\frac{N^2L^{2-A'}}{D},\qquad
|B|^2\le D\sum_{d\sim D}|T(d)|^2\ll DNL^5+N^2L^{2-A'}.$$
取 $A'$ 大，得
$$|B|\ \ll\ (DN)^{1/2}L^{3}\;+\;N L^{1-A'/2}.$$
⇒ 对 $D\le N^{1-\delta}$ 的块：$|B|\ll N^{1-\delta/2}L^{3}+NL^{1-A'/2}=o(N)$。

**剩下的块**（$D>N^{1-\delta}$，于是 $K\le N/D\le N^{\delta}$，$M=N/(DK)$）：令 $n=dm$，
$$B=\sum_{k\sim K}\Lambda(k)\sum_{n\le N/k}\Big(\sum_{\substack{d\mid n\ d\sim D}}\mu(d)\Big)\mu(N-kn).$$
$D>N^{1-\delta}$ 时 $\sum_{d\mid n,d\sim D}\mu(d)=\sum_{e\le N^{\delta}}\mu(n/e)\mathbf 1_{n/e\sim D}$（写 $e=n/d$）。令 $u=n/e$：
$$B=\sum_{k\sim K}\Lambda(k)\sum_{e\le N^{\delta}}\ \sum_{u\sim D,\ eu\le N/k}\mu(u)\,\mu(N-keu),$$
对每个 $(k,e)$ 内层还是 (C)（变量 $u$，型 $u$ 与 $-ke\,u+N$）⇒ $\ll D L^{-A'}$。于是
$|B|\ll (\sum_{k\sim K}\Lambda(k))\cdot N^{\delta}\cdot DL^{-A'}\ll K N^{\delta}N L^{-A'}\ll N^{2\delta+1}L^{-A'}$，
取 $A'$ 大 ⇒ $o(N)$。$\square$

**评注**（诚实）
1. (C) 的最强特例：取 $(c_1,b_1)=(1,0)$、$(c_2,b_2)=(-1,N)$、$X=N$，(C) 就含 $C(N)=\sum_{u<N}\mu(u)\mu(N-u)$ 的界。**（原稿此处引 NOTES 6.21 说"等价于 CBG"——那条恒等式 2026-12-31 已撤回（符号错），现在只知 (C) 比它强。）**
2. 证明里实际只用了 (C) 在 $c_iX\le N$ 且 $X\le N^{1-\delta}$（或 $c_i$ 小）的**短程**片段；这个短程片段是否是严格更弱的东西，未知（没有反过来的归约）。
3. 新内容只有两点：非对角项被精确写成"同一变量 $d$ 上的两点 Chowla"（此前 A39 只写到"两线性型上的 $\mu$-$\mu$ 相关"）；以及"小 $K$ / 大 $D$ 块"也被 (C) 吃到（$e\le N^{\delta}$ 的换元）。

---

## 12. 三条假设的统一陈述（2027-01-01 10:15）

记 $M(N;q,a)=\sum_{m<N,m\equiv a(q)}\mu(m)$，$S_q=M(N;q,N)$。

- **(U) 单类 BDH**：$\sum_{Q<q\le 2Q}|S_q|^2\ll N$ 对每个二进 $Q\le N$。（= (H2) 的逐二进版；观察 O4。）
- **(H1)**：$|S_q|\ll_\epsilon N^\epsilon\sqrt{N/q}$。
- **(B)**（Vaughan 块）：$|\sum_{d\sim D}\sum_{k\sim K}\mu(d)\Lambda(k)S_{dk}|\ll_A NL^{-A}$。

**已证链**：(U) ⟹ (B) ⟹ CBG（§3.5 + §7）；(H1) ⟹ (B) 的 $DK\le N^{1-\delta}$；
(C) 一致两点 Chowla ⟹ (B)（Thm 3.3）。

**强度**：(U) 强于 GRH（GRH ⇒ $T(Q)\ll QN$；$Q=N^{1/2}$ 差 $N^{1/2}$），更远强于 CBG（CBG 只含单个线性泛函）。
(U) 的无条件区域只有 $Q\le(\ln N)^A$（Siegel–Walfisz）。BDH（全类，Hooley 1975）是定理，但只给类平均。

### 12.1 命题（(U) ⟹ CBG），证明细节

设 (U) 对所有二进 $Q\le N$ 成立：$\sum_{Q<q\le 2Q}|S_q|^2\ll N$（常数绝对）。

**第一步（块分解）**：Vaughan 展开把 $F$ 的每个二进块写成 $B(D,K)=\sum_{q}c_q S_q$，
$c_q=\sum_{d\mid q,\ d\sim D,\ k\sim K}\mu(d)\Lambda(k)$，$|c_q|\le\log q$；$q\in[DK,4DK]$。

**第二步（CS）**：$|B(D,K)|\le(\sum_{q\sim Q}|c_q|^2)^{1/2}(\sum_{q\sim Q}|S_q|^2)^{1/2}$，$Q=DK$。
$\sum_{q\sim Q}|c_q|^2\le Q(\log 4Q)^2$；$\sum_{q\sim Q}|S_q|^2\ll N$（用 (U) 该二进块）。⇒ $|B(D,K)|\ll ((Q)(\log Q)^2 N)^{1/2}$。

**第三步（求和）**：
- $DK\le N^{1-\delta}$：$|B(D,K)|\ll N^{1-\delta/2}\log N$，二进块数 $O(\log^2N)$（对 $D,K$ 各 O(log)）⇒ 总和 $\ll N^{1-\delta/2}\log^3N=o(N)$。
- $DK\in[N^{1-\delta},N]$：把这些块按 $Q$ 分并记 $\delta$ 这些块的个数 $\asymp\delta(\log N)$：
 $\sum|c_q|^2\ll(\delta\log N)(N\log^2N)$，$\sum|S_q|^2\ll(\delta\log N)N$ ⇒ $|B|\ll\delta N\log^2N$。
 取 $\delta=(\log N)^{-3}$：$|B|\ll N/\log N=o(N)$。

**第四步**：$F=\sum_{D,K}B(D,K)+O(N^{1/3}\log N)$（边界项）⇒ $F(N)=o(N)$；再加 Huang–Li 的 $EH_\mu$（level $>1/2$）⇒ CBG。∎（见 `CORRIGENDA_2027-01-01.md`）

*注*：顶端（$Q\ge N^{1-\delta}$，$\delta=\ln^{-3}N$）其实**平凡**：$N^{\delta}	o1$ ⇒ $|S_q|\le N/q\le N^{\delta}$ ⇒ $\sum_{
m top}|S_q|^2\le N^{1+2\delta}=N(1+o(1))$。所以真正需要的只是 $Q\le N^{1-\delta}$ 的 (U)。
*注*：证明只用到 (U) 的**二进形式**；没有用到 $S_q$ 的逐点界，也没有用 (H1)。
*注*：(U) 与 $T(N)\approx0.316N\ln N$ 的观测相容（$0.316N\ln N=\sum$ 二进块 $\approx0.28N\cdot\log_2N$）。

---

## 13. 弱化假设 (B′)（2027-01-02）：逐 $m$ 平方根相消 ⟹ $F(N)=O(N^{3/4+o(1)})$ ⟹ CBG（加 $EH_\mu$）

在 $U=V=N^{1/4}$ 分解下（NOTES 6.30/6.32，A71）：$T_1,T_2\ll_A NL^{-A}$ 无条件。若
$$\Big|S_m\Big|=\Big|\sum_{n\le N/m}c_n\,\mu(N-mn)\Big|\ \ll\ (N/m)^{1/2}(\ln N)^{C}\qquad(m\le N^{1/2},\ c=\mu_{>N^{1/4}}*\Lambda_{>N^{1/4}}),$$
则 $|T_3|\le\sum_{m<N^{1/2}}(N/m)^{1/2}L^{C}\le 2N^{3/4}L^{C}$，故 $F(N)=O(N^{3/4+o(1)})=o(N)$；再加 $EH_\mu(	heta'>1/2)$ 得 CBG。
数值支持：O26（$\max_m|S_m|/\sqrt{N/m}=5.8$–$7.0$，$N\le2\cdot10^7$）。

---

## 14. 更弱的 (B′′)（2027-01-02）：$\sum_{m\le N^{1/2}}|S_m|^2\ll N(\ln N)^C\Longrightarrow F(N)=O(N^{3/4+o(1)})$

$U=V=N^{1/4}$，$S_m=\sum_{n\le N/m}c_n\mu(N-mn)$，$c=\mu_{>N^{1/4}}*\Lambda_{>N^{1/4}}$。若
$$\sum_{m\le N^{1/2}}|S_m|^2\ll N(\ln N)^C,$$
则 Cauchy–Schwarz 给 $|T_3|\le N^{1/4}\sqrt{N(\ln N)^C}=N^{3/4}(\ln N)^{C/2}$，故 $F(N)=o(N)$；加 $EH_\mu(	heta'>1/2)$ 得 CBG。
数值：$\sum_{m\in	ext{band}}S_m^2/N=2.71\ (2\cdot10^6),\ 3.89\ (10^7)$（OBSERVATIONS O30 / NOTES 6.33）。

---

## 15. 条件定理（2027-01-02）：$\mu$ 的"超 $1/2$ 级单类分布"把 $T_3$ 的 $h\le N^{4/7-arepsilon}$ 段拨掉

**假设 $\mathrm{Dist}_\mu(\eta)$**（$\eta\in(1/2,1)$）：对每个 $A$，
$$\sum_{h\le N^{\eta}}\max_a\Big|\sum_{\substack{n<N\ n\equiv a(h)}}\mu(n)\Big|\ \ll_A\ NL^{-A}.$$
**命题**：若 $\mathrm{Dist}_\mu(\eta)$ 成立，则 $T_3=\sum_{h>N^{\eta}}c_hS(N;h)+O_A(NL^{-A})$。
（证：$|c_h|\le N^{o(1)}$，$T_3$ 的 $h\le N^{\eta}$ 段 $\le N^{o(1)}\sum_{h\le N^{\eta}}\max_a|S(N;h)|$。）
取 $\eta=4/7$（Fouvry–Iwaniec 对 $\Lambda$ 的 level；对 $\mu$ 未知）⇒ 剩 $h\in(N^{4/7},N],\ m\le N^{3/7}$。
