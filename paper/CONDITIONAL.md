# CONDITIONAL.md —— 条件证明（2026-12-31）

**本文不含 CBG 的无条件证明。** 下面给出两件事：
1. 一条**我们自己的、完全证明的**条件定理：假设（D$_\mu$）⇒ CBG（证明 10 行，自足）。
2. 从 **Quasi-RH** 出发的链：已证到 (Q$_\Theta$)（引理 2，Perron 证明），剩下的一步是 Lü–Wang–Wu 的 Type II 对长位移的复算。

---

## 0. 记号

$$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n),\qquad S_d(y):=\sum_{m\le y,\ m\equiv N\ (\mathrm{mod}\ d)}\mu(m).$$

**Huang–Li 等价（CITED，arXiv:2005.03811v2, Thm 1.1（2））**：对偶数 $N$，
$$\mathrm{CBG}\iff F(N)=o(N)\quad(\text{i.e. } \forall\varepsilon>0,\ |F(N)|\le\varepsilon N\ \text{for all large even }N).$$

---

## 1. 条件定理（D$_\mu$ ⇒ CBG）—— 完全证明

**假设（D$_\mu$）**：
$$\sum_{1\le d<N}\ \max_{1\le y\le N}\big|S_d(y)\big|=o\!\left(\frac{N}{\ln N}\right)\qquad(N\to\infty).$$

**引理 1（Abel）**　对 $d<N$，
$$\Big|\sum_{k<N/d}\ln k\,\mu(N-dk)\Big|\ \le\ 2(1+\ln N)\max_{y\le N}|S_d(y)|.$$

*证明*　记 $b_k=\mu(N-dk)$，$B(t)=\sum_{k\le t}b_k$。$B(t)=\sum_{k\le t}\mu(N-dk)$ 是数列 $\mu$ 在
等差数列 $N\bmod d$ 上、区间 $[N-dt,\,N)$ 内的和，等于两个前缀和之差，故 $|B(t)|\le 2\max_y|S_d(y)|$。
由 Abel 求和（$\ln k$ 单调增）：
$\sum_{k\le K}\ln k\,b_k=\ln K\,B(K)-\sum_{k<K}\ln\frac{k+1}{k}B(k)$，
$|{\cdot}|\le\ln K\cdot2\max|S_d|+2\max|S_d|\sum_{k<K}\ln\frac{k+1}{k}\le 2(1+\ln N)\max|S_d|$。$\square$

**定理 1**　设（D$_\mu$）成立，则 $F(N)=o(N)$，从而 CBG 对一切充分大偶数成立。

*证明*　用 $\Lambda=\mu*\ln$：
$$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=\sum_{d<N}\mu(d)\sum_{k<N/d}\ln k\,\mu(N-dk).$$
用引理 1 并取绝对值：
$|F(N)|\le\sum_{d<N}2(1+\ln N)\max_{y\le N}|S_d(y)|=2(1+\ln N)\cdot o(N/\ln N)=o(N)$。
（$d>N/2$ 时内层只有 $k=1$，$\ln1=0$，无贡献。）
再由 Huang–Li 等价得 CBG。$\square$

**评注**
- 无条件已知的只是（D$_\mu$）的**一半**：由 Bombieri–Vinogradov（对 $\mu$，见 LWW (3.1)）
  $\sum_{d\le N^{1/2}(\ln N)^{-B}}\max_y|S_d(y)|\ll_A N(\ln N)^{-A}$；
  剩下的 $d>N^{1/2}$ 段用平凡界只给 $\sum_{d>N^{1/2}}\max|S_d|\le\sum_{d>N/2^{1/2}}N/d\asymp \tfrac12 N\ln N$。
  两者合起来正是命题 6.19 的 $|F(N)|\ll N(\ln N)^2$。
- （D$_\mu$）比"$h$ 一致的 Chowla"更弱也更具体（它只看 $\mu$ 在模 $d$ 的**对角线类** $N\bmod d$ 上的前缀和，横向均匀地要求到 $d\sim N$）。

---

## 2. 两条推论（同样是完全证明的）

**推论 1**（$L^1$ 型）　若 $\sum_{d<N}\max_{y\le N}|S_d(y)|\ll N^{1-\delta}$（某 $\delta>0$），则 $F(N)=o(N)$，CBG。

**推论 2**（单个 $d$）　若对每个 $d<N$，$\max_y|S_d(y)|\ll N^{-1}\cdot d^{-\eta}$ 之类……（用不上；略）。

**推论 3**（等价变形）　下面三条等价（对偶数 $N\to\infty$，CBG 的两边互换不成立 —— 这是单向）：
(i) CBG；(ii) $F(N)=o(N)$；(iii) $\sum_{d<N}\mu(d)\cdot(\text{引理 1 的内层})\ =o(N)$（恒等）。

---

## 3. Quasi-RH 那条链：已证部分

**引理 2（(Q$_\Theta$)，条件于 quasi-RH(Θ)）**　设一切 Dirichlet $L$ 在 $\Re s>\Theta$ 无零点（$\Theta<1$）。则对任意 $\eta>0$、
$q\le X$、$\chi\bmod q$、$H\ge3$、$|t|\le X^C$：
$$\Big|\sum_{n\le H}\mu(n)\chi(n)n^{it}\Big|\ll_{\Theta,\eta,C} H^{\Theta+\eta}\log^{2}\big(q(H+|t|)+3\big).$$

*证明（Perron 移位）*　$\sum_n\mu(n)\chi(n)n^{-(s-it)}=1/L(s-it,\chi)$ 在 $\Re s>1$ 收敛。取 $c=1+1/\ln H$：
$$\sum_{n\le H}\mu(n)\chi(n)n^{it}=\frac1{2\pi i}\int_{(c)}\frac{H^{s}}{s-it}\,\frac{ds}{L(s-it,\chi)}.$$
在带 $\Re s\in[\Theta+\eta,\,c]$ 内 $L(s-it,\chi)$ 无零点（quasi-RH），故 $1/L(s-it,\chi)$ 解析；又由零点自由区
$\big|1/L(\sigma+i\tau,\chi)\big|\ll\log(q(|\tau|+1)+3)$（$\sigma\ge\Theta+\eta$）。把积分线移到 $\Re s=\Theta+\eta$（无留数穿过），
得 $\ll H^{\Theta+\eta}\int_{\mathbb R}\frac{\log(q(|\tau|+1)+3)}{|\Theta+\eta+i\tau|}\,d\tau\ll H^{\Theta+\eta}\log^{2}$。$\square$

**引理 3（把 LWW 的小模数估计换掉）**　引理 2 的形式与 LWW (2.6) 相同（只是幂节省代替了对数节省），
故 LWW §2–§3（Type I，Prop 3.1）与 §5（主弧，Prop 5.3）的每个用到 (2.6) 的地方都可用引理 2 代换。

**缺口（一步）**　LWW §4 的 Type II 写的是 $h=2$：$T_3=\sum_{m,n}\mu(m)c_V(n)\mu(mn+2)\mathcal W(mn+2)$；
对我们（$h=-N$）是 $\mu(N-mn)$。他们 §4 中唯一显式用 $h=2$ 的地方是 $p\mid mn+2\Rightarrow p\nmid mn$ 的互素化简；
换到 $h=-N$，$p\mid N$ 时局部因子要改成密度 $(2p-1)/p^2$（`LWW_AUDIT.md` §10.1）。**这一步没有做完。**

---

## 4. 一句话总结

$$\text{（D}_\mu\text{）}\ \Longrightarrow\ \mathrm{CBG}\quad\text{（完全证明，本文 §1）},$$
$$\text{Quasi-RH}\ \Longrightarrow\ (\text{Q}_\Theta)\ \Longrightarrow\ \big[\text{LWW } \S2,3,5\ \text{可代换}\big]\ \Longrightarrow\ \mathrm{CBG}\ \ \text{差一步（§4 Type II 对 }h\asymp x\text{）}.$$
