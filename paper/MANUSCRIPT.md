# Goldbach 的 parity 问题：一个条件归约（手稿，2026-12-31 / 2027-01-01）

> **本文不含 Goldbach 猜想（CBG）的无条件证明。** 它把目前能写下的东西整理成一个自足的链条：
> 两条恒等式、三条无条件命题、一个（已证的）准 RH 引理、(B) ⟹ CBG、(C) ⟹ (B) ⟹ CBG，
> 以及"死在哪里"的定量记录。**所有标 PROVED 的都在文内给出证明**；其余标 CITED / NUMERICAL / OPEN。

---

## 0. 记号

$$F(N):=\sum_{n<N}\Lambda(n)\,\mu(N-n),\qquad
S_d(y):=\sum_{\substack{m\le y\\ m\equiv N\ (\mathrm{mod}\ d)}}\mu(m),\qquad
I_d(N):=\sum_{k<N/d}\ln k\;\mu(N-dk).$$

**Huang–Li（CITED，arXiv:2005.03811v2，Thm 1.1）** 对偶数 $N$，**在假设 $EH+EH_\mu$（level 之和 $>1$，见 `CORRIGENDA_2027-01-01.md` 与 `HL_AUDIT.md`）下**：
$$\mathrm{CBG}\iff F(N)=o(N).$$
（无条件方向只到「CBG ⟹ $F(N)=o(N)$」这一半；「$F(N)=o(N)$ ⟹ CBG」要 $EH_\mu$ level $>1/2$。）

本文把 CBG 当成"$F(N)=o(N)$"来攻。目前**无条件**能证的只有 $|F(N)|\le 0.7479116\,N+o(N)$。

---

## 1. 两条恒等式与一个 $o(N)$ 项

**命题 1.1（Abel 形式，PROVED）** 对 $N\ge2$：
$$F(N)=\sum_{d<N}\mu(d)\,I_d(N).$$

*证*　$\Lambda=\mu*\ln$，即 $\Lambda(n)=\sum_{d\mid n}\mu(d)\ln(n/d)$。代入并按 $n=dk$ 展开。$\square$

**命题 1.2（"AP 和"形式，PROVED）** 记 $U_d(N):=\sum_{k<N/d}\mu(N-dk)$ 为"类 $N\bmod d$ 的完整 $\mu$-AP 和"（即 $S_d(N)$ 取 $y=N$ 的极限）。则
$$F(N)=-\sum_{2\le d<N}\ln d\;\mu(d)\;U_d(N).$$

*证*　对 $n>1$：由 $\Lambda=\mu*\ln$ 得 $\Lambda(n)=\sum_{d\mid n}\mu(d)\big(\ln n-\ln d\big)=-\sum_{d\mid n}\mu(d)\ln d$（用 $\sum_{d\mid n}\mu(d)=0$）。于是
$F(N)=-\sum_{n<N}\mu(N-n)\sum_{d\mid n}\mu(d)\ln d=-\sum_{d<N}\ln d\,\mu(d)\sum_{k<N/d}\mu(N-dk)$。$\square$

*核对*：$N=300$ 两边都 $-145.072580704684$；批量 $\max_{N\le8000}|F(N)+\sum_d\ln d\,\mu(d)U_d(N)|=2.3\cdot10^{-13}$。

**命题 1.3（$d=1$ 项是 $o(N)$，PROVED）** $I_1(N)=\sum_{k<N}\ln k\,\mu(N-k)=o(N)$。

*证*　$m=N-k$：$I_1(N)=\sum_{m<N}\mu(m)\ln(N-m)$，$\ln1=0$，Abel 求和：
$I_1(N)=\sum_{m<N-1}A(m)\ln\frac{N-m}{N-m-1}$，$A(m)=\sum_{j\le m}\mu(j)$；$\big|\ln\frac{N-m}{N-m-1}\big|\le\frac1{N-m-1}$。用 PNT：$|A(m)|\ll m e^{-c\sqrt{\ln m}}$，
$|I_1(N)|\ll N e^{-c\sqrt{\ln N}}\ln N=o(N)$。$\square$

**推论 1.4**　$\mathrm{CBG}\iff\sum_{2\le d<N}\mu(d)I_d(N)=o(N)$。（把无条件的 $d=1$ 项丢掉。）

*注*　"$F(N)=\ln(N/2)\,C(N)+O(\cdot)$（$C(N)=\sum\mu(n)\mu(N-n)$）" 一类恒等式是**错的**（$(\mu*\Lambda)=-\mu\ln$，符号相反；且 $\sum_{dk}\ne F$），已撤回，本文不再使用。

---

## 2. 无条件界

**引理 2.1（Abel 界，PROVED）** 对 $d<N/2$：
$$\big|I_d(N)\big|\ \le\ 2\ln\frac Nd\cdot\max_{1\le y\le N}|S_d(y)|\;+\;2\ln\frac Nd.$$

*证*　$b_k=\mu(N-dk)$，$B(t)=\sum_{k\le t}b_k$：$|B(t)|\le2\max_y|S_d(y)|$（$b$ 是 $\mu$ 在类 $N\bmod d$ 的区间和）。Abel 求和 + $\ln k$ 单调。$\square$

*数值*（`scripts/abel_check.py`，$N\le5\cdot10^6$）：不等式 0 违规；恒等式 1.1 逐位一致（$8\cdot10^{-12}$）。

**命题 2.2（无条件常数界，PROVED（mod BV））** 对偶数 $N$
$$|F(N)|\le 0.7479116\,N+O\big(N^{3/4}(\ln N)^{1+B/2}\big).$$
（来自 $\mu(N-n)$ 的平方自由密度 $c(N)$ 与 Bombieri–Vinogradov；见 `docs/CLAIMS.md` 命题 6.11′。）

**命题 2.3（无条件 $N(\ln N)^2$，PROVED）** 只要 $\Lambda=\mu*\ln$ 与 BV：
$$|F(N)|\ll N(\ln N)^2 .$$

*证*　把命题 1.1 的 $d$ 分三段：$d\le D=N^{1/2}(\ln N)^{-B}$ 用 BV（$\sum_{d\le D}\max_y|S_d(y)|\ll_A N(\ln N)^{-A}$）与引理 2.1（$\ln(N/d)\le\ln N$）；
$D<d\le N/2$ 用引理 2.1 与平凡界 $|S_d(y)|\le N/d$，得 $N\sum_{D<d\le N/2}\frac{\ln(N/d)}{d}\ll N(\ln N)^2$；其余同阶。$\square$

**数值画像**（`scripts/parity_fft.py` 等）：$|F(N)|\approx2.4\sqrt{c(N)N}$；实测 $c(2^a)=0.7479116$，$c(10^k)=0.787276$。

---

## 3. 条件链

### 3.1 引理 (Q$_\Theta$)：quasi-RH 下的短特征和

**假设（quasi-RH(Θ)）**　存在 $\Theta\in[\frac12,1)$，使一切 Dirichlet $L$ 函数（任意模数）在 $\Re s>\Theta$ 无零点。

**引理 3.1（PROVED）** 设 quasi-RH(Θ)。对 $\eta>0$、$q\le X$、原特征 $\chi\bmod q$、$H\ge3$、$|t|\le X^{C}$：
$$\Big|\sum_{n\le H}\mu(n)\chi(n)\,n^{it}\Big|\ \ll_{\Theta,\eta,C}\ H^{\Theta+\eta}\log^{2}\big(q(H+|t|)+3\big).$$

*证*　$A(s):=\sum\mu(n)\chi(n)n^{it}n^{-s}=1/L(s-it,\chi)$（$\Re s>1$）。Perron（$c=1+1/\ln H$）：
$\sum_{n\le H}\mu(n)\chi(n)n^{it}=\frac1{2\pi i}\int_{(c)}\frac{H^s}{s}\frac{ds}{L(s-it,\chi)}$。
把线移到 $\Re s=\Theta+\eta$：由 quasi-RH 无零点穿过；被积函数的极点只有 $s=0$（留数 $1/L(-it,\chi)$，$t=0$ 且 $\chi$ 偶时是二阶极点给 $O(\log H)$），都 $\ll\log H\log(q(|t|+3))$；
新线上的积分用 $|1/L(\sigma+i\tau,\chi)|\ll\log(q(|\tau-t|+1)+3)$ 得 $H^{\Theta+\eta}\log^2$。$\square$

*注*：2026-12-31 修正了 Perron 分母（旧稿写 $\frac{H^s}{s-it}$）。

### 3.2 (B) ⟹ CBG

**假设 (B)（三线性相消）**　对每个 $A>0$、任意 $D,K\ge1$、任意 $|a_d|\le1$、$|b_k|\le\Lambda(k)$（或 $\le1$）：
$$\Big|\sum_{D<d\le 2D}\ \sum_{K<k\le 2K}\ a_d\,b_k\sum_{m<N/(dk)}\mu(N-dkm)\Big|\ \ll_A\ N(\ln N)^{-A}.$$

**定理 3.2（PROVED，条件性）** (B) ⟹ $F(N)=o(N)$ ⟹ CBG。

*证*　取 $U=V=N^{1/3}$。Vaughan 恒等式（$n>V$）：
$$\Lambda(n)=\sum_{\substack{d\mid n,\ d\le U}}\mu(d)\ln\frac nd-\sum_{\substack{d\mid n,\ d\le U}}\sum_{\substack{k\mid n/d,\ k\le V}}\mu(d)\Lambda(k)+\sum_{\substack{k\mid n,\ k>V}}\Lambda(k)\sum_{\substack{d\mid n/k,\ d>U}}\mu(d).$$
（推导：$S_1-S_2=\sum_{k>V}\Lambda(k)\sum_{d\le U,d\mid n/k}\mu(d)=-\sum_{k>V}\Lambda(k)\sum_{d>U,d\mid n/k}\mu(d)+\Lambda(n)\mathbf1_{n>V}$；数值核对 $U=5,V=7,N=300$ 对全部 $n>V$ 成立。）
于是 $F(N)=T_1-T_2+T_3+O(V\ln N)$：
$$T_1=\sum_{d\le U}\mu(d)\sum_{k<N/d}\ln k\,\mu(N-dk),\quad
T_2=\sum_{d\le U}\mu(d)\sum_{k\le V}\Lambda(k)\sum_{m<N/(dk)}\mu(N-dkm),$$
$$T_3=\sum_{k>V}\Lambda(k)\sum_{d>U,\ d<N/k}\mu(d)\sum_{m<N/(dk)}\mu(N-dkm).$$
- $T_1$：引理 2.1 + BV（$U=N^{1/3}<N^{1/2}(\ln N)^{-B}$）⇒ $\ll_A N(\ln N)^{-A+1}$；
- $T_2,T_3$：按二进块 $(D,2D]\times(K,2K]$ 分块，每块由 (B) 得 $\ll N(\ln N)^{-A'}$，块数 $O(\ln^2N)$，取 $A'$ 大吸收；
- 边界 $O(V\ln N)=O(N^{1/3}\ln N)$。
⇒ $F(N)\ll_A N(\ln N)^{-A}$ 任意 $A$ ⇒ $o(N)$。$\square$

*核对*：$N=300,U=V=5$：$F-T_1+T_2-T_3=\ln10=$ 边界项 $\sum_{n\le V}\Lambda(n)\mu(N-n)$。

### 3.3 (C) ⟹ (B)：一致两点 Chowla

**假设 (C)**　对每个 $A>0$、任意 $X\le N$、任意整系数仿射型 $\ell_i(u)=c_iu+b_i$（无恒公因子）：
$$\Big|\sum_{u\le X}\mu(\ell_1(u))\mu(\ell_2(u))\Big|\ll_A X(\ln X)^{-A}\cdot\mathfrak S(\ell_1,\ell_2),\qquad \mathfrak S\le N^{o(1)}.$$

**定理 3.3（PROVED，条件性）** (C) ⟹ (B)。（故 (C) ⟹ CBG。）

*证*（对 $d$ 的 Cauchy–Schwarz）记 $T(d)=\sum_{k\sim K}\Lambda(k)\sum_m\mu(N-dkm)=\sum_{n\le N/d}\tilde\Lambda_K(n)\mu(N-dn)$，
$\tilde\Lambda_K(n)=\sum_{k\mid n,k\sim K}\Lambda(k)$；$|B|^2\le D\sum_{d\sim D}|T(d)|^2$。
对角 $\sum_{n\le X}\tilde\Lambda_K(n)^2\ll XL^5$；非对角对每个 $n_1\ne n_2$ 用 (C)（变量 $d$，型 $N-n_1d$、$N-n_2d$）得 $\ll DL^{-A'}$。故
$$\sum_{d\sim D}|T(d)|^2\ll NL^5+\frac{N^2L^{2-A'}}{D},\qquad |B|\ll(DN)^{1/2}L^3+NL^{1-A'/2}.$$
$D\le N^{1-\delta}$ 时 $o(N)$。$D>N^{1-\delta}$ 时 $K\le N^\delta$，换元 $n=dm,\ e=n/d$ 后仍是 (C)，得 $|B|\ll N^{2\delta+1}L^{-A'}$。$\square$

### 3.4 与 LWW 2026 的关系（缺口的位置）

Lü–Wang–Wu（arXiv:2610.20242v2）无条件证 $\sum_{p\le x}\mu(p+2)=o(\pi(x))$，其 Remark 3 说
quasi-RH 下位移可推到 $h_1\asymp x$（"细节留读者"）。取 $x=N$、$h_1=-N$ 即 $F(N)=o(N)$。
我们核过 §2、§3、§5 可以搬（用引理 3.1 代 (2.6)）；**唯一缺口是 §4 Type II 在 $h=-N$ 的复算**。

§4 的机器是 HRP/Pilatte 型算子；其 4.4 用到线性变换 $T$ 把 $\det(P,Q)/D=2(a-b)$ 化到 $t=b-a$（$\det T=2$）。
$h=-N$ 要 $\det T=N$ 的退化版（$p\mid N$ 处不可逆 = 局部因子 $V_i(N)$：$p\nmid N$ 密度 $1/p$，$p\mid N$ 密度 $(2p-1)/p^2$）。
⇒ 缺口 = 把 §4.4–§4.8 按 $(p,N)$ 分情形重做；与 (B) 是同一件事的"无筛权版"。

---

### 3.5 观察驱动的假设 (H1)、(H2)（2027-01-01）

**假设 (H1)**　对每个 $\epsilon>0$：$|S_q(N)|\ll_\epsilon N^{\epsilon}\sqrt{N/q}$（$1\le q\le N$）。

*观察依据*（`OBSERVATIONS.md` O1d）：$\max_q|S_q|/\sqrt{N/q}\in[2.4,3.8]$（$N\le10^7$），均值 $0.47$–$0.48$，分位数像半正态 $\times\sqrt{6/\pi^2}$。

**推论（PROVED，条件性）**：(H1) ⟹ (B) 对所有 $DK\le N^{1-\delta}$ 的块成立
（$|B|\le\sum_{d,k}\Lambda(k)N^{\epsilon}\sqrt{N/(dk)}\approx N^{1/2+\epsilon}(DK)^{1/2}\ll N^{1-\delta/2+\epsilon}$）。
顶端块 $DK\in[N^{1-\delta},N]$ 在只假设 (H1) 时仍要 §11 的换元（那里用 (C)）；加了下面的逐二进 (H2) 后不再需要。

*注*：GRH 只给 $|S_q|\ll N^{1/2+o(1)}$（$\Theta=\frac12$ 的 (Q$_\Theta$)），对 $q\gg1$ 弱于 (H1)。

**假设 (H2)**（(H1) 的平均版；观察 O4）　$\sum_{q\le Q}|S_q(N)|^2\ll N(\ln Q)(\ln N)^{O(1)}$。
观察到 $T(N)=0.324\,N\ln N$（$N\le10^6$），而 BDH 上界是 $NQ\ln N$（在 $Q=N$ 时差 $N/\ln N$ 倍）。

**推论（PROVED，条件性）**：(H2) ⟹ (B) 在 $DK\le N^{1-\delta}$（CS：$|B|\le\sqrt{DK\ln N}\sqrt{N\ln(DK)(\ln N)^{O(1)}}$）。

*观察*：非对角项为负且与对角同阶（O4），所以 (H2) 不是"对角主导"的平凡估计。

**逐二进 (H2)**：$\sum_{Q<q\le 2Q}|S_q(N)|^2\ll N$（所有二进 $Q\le N$）。

**推论（PROVED，条件性）**：**逐二进 (H2) ⟹ (B) ⟹ CBG**。证：
- $Q\le N^{1-\delta}$：$|B_Q|\le(\sum_{Q<q\le2Q}|c_q|^2)^{1/2}(\sum|S_q|^2)^{1/2}\ll (Q\ln^2N)^{1/2}N^{1/2}$，二进求和由最大项控制 = $N^{1-\delta/2}\ln N$。
- $Q\in[N^{1-\delta},N]$：$\sum|c_q|^2\ll \delta\ln N\cdot N\ln^2N$，$\sum|S_q|^2\ll \delta\ln N\cdot N$，CS 给 $|B|\ll N\delta\ln^2N$，取 $\delta=\ln^{-3}N$。
- 故 (H1) 是多余的（(H1) 单独只给 $Q\le N^{1-\delta}$）。


## 4. 数值画像（只作检验）

| 量 | 值 |
|---|---|
| $\max_{q\le10^6}\max_h|M(h;\chi)|/\sqrt h$（(Q$_\Theta$) 形状） | $\le0.53$ |
| (B) 二进块 $\max|S(D,K)|/N$ | $5.6\mathrm{e}{-3}(10^5)\to2.7\mathrm{e}{-3}(10^6)\to2.3\mathrm{e}{-3}(3\cdot10^6)\to1.1\mathrm{e}{-3}(5\cdot10^6)\to7.8\mathrm{e}{-4}(10^7)\to7.5\mathrm{e}{-4}(2\cdot10^7)\to4.7\mathrm{e}{-4}(4\cdot10^7)$；拟合 $\approx N^{-0.41}$ |
| Abel 不等式 | $N\le5\cdot10^6$：0 违规 |
| 恒等式 1.1/1.2 | 差 $<10^{-12}$（$N\le8000$） |

---

## 5. 精确死点（都定量）

- **A39**（CS over $d$）：对角 $\ll N\ln^2$ 可以，死点 = 非对角两线性型 $\mu$-$\mu$ 相关；
- **A40**（CS over $k$）：更差，连对角只给 $\sqrt{NK}$；
- **A41**（BDH 二阶矩）：$|B|\le Q\sqrt N\ln^3$，停在 $Q=N^{1/2}$；
- **A42**（(Q$_\Theta$)+特征正交）：$|S_q|\le N^\Theta$ 被 BV 完压，换不出 level $>1/2$；
- **A43**：(C) 归约；(C) 的最强特例含 $C(N)=\sum_{n<N}\mu(n)\mu(N-n)$ 的界；
- **A44**（Guo APF）：需对起点平均、且 $h\le e^{L^\eta}$，用不上。

**结论**：一切"平均/二阶矩/点态"工具（以及我们两重卷积型的权）都停在 level $1/2$（BV）；过 $1/2$ 需要关于 $\mu$ 的"变位移两点 Chowla"或等价的零点信息。**注**：对 **triply well-factorable 权**，$\mu$ 有 level $3/5$（Grimmelt–Teräväinen 2022 Thm 1.3, arXiv:2207.08805），但 (B) 的系数 $c_q$ 不是那类权（见 ATTACKS A51）。

---

## 6. 与文献的关系

- **LWW 2026**（2610.20242v2）：无条件二点 HL–Chowla（$h=2$）；Remark 3 声称 quasi-RH 下 $h_1\asymp x$（无证明）。
- **Lichtman 2026**（2611.28392）、**Hughes 2026**（2612.15815）：固定仿射型的两点 Chowla（$xL^{-1+\eta}$）。
- **Guo 2026**（2608.23500v5）：$h\le x$ 的对数加权两点相关（$\ll L(\log h)^{-c}$，例外集稀疏）；沿 AP 的 Fourier 均匀性（对起点平均）。
- **Li–Liu 2026**（2610.26756）：quasi-RH 下 $E_+(N)\ll N^{1/2}(\log N)^{100}$。
- 本稿的贡献：把"CBG 的障碍"写成 (B)（或 (C)）这种单一、有名字的陈述；给出 (Q$_\Theta$) 的证明；给出 level $1/2$ 壁垒的定量死点。

### 6.x 文献补记（2027-01-01 10:05）

- **Hooley 1975**（BDH for μ，全类求和）：$\sum_{q\le Q}\sum_{a\bmod q}|M(x;q,a)|^2=\frac6{\pi^2}xQ+O(x^2L^{-A})$（$xL^{-A}\le Q\le x$）。**单类**版（我们的 (H2)）没有。
- **Grimmelt–Teräväinen 2022**（arXiv:2207.08805, Thm 1.3）：μ 的 level $3/5$，限 **triply well-factorable** 权、$a$ 固定、$d^->P$。
- **Lichtman 2023**（arXiv:2309.08522）: $\Lambda$ 的 level $66/107$（triply w.f.），残类均匀到 $|a|\asymp x$ 只到 $153/256$（据 MathOverflow 513733）。
- **Pascadi 2025/2026**: $\Lambda$ 的 $5/8$（$|a|\ll x^\varepsilon$）；这类方法的**上限 $2/3$**。
- **LWW 2026 Remark 3**：$h_1\asymp x$ 在 quasi-RH 下可做（细节留给读者）——这正是我们的 $h_1=-N$ 情形（= CBG）。
- **Lichtman 2026**（arXiv:2611.28392）: $\sum_{p\le X}\mu(p+2)\ll\pi(X)(\log X)^{-1/2+\varepsilon}$（LWW 的定量化）。
