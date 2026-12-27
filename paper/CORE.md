# CORE.md —— 六条可写全证明的核心命题（2026-12-26）

这个文件只放**能写全证明**的命题（不写数值、不写路线）。每个命题都注明了用的输入。

---

## 记号

$$F(N):=\sum_{n<N}\Lambda(n)\mu(N-n),\qquad \tilde r(N):=\sum_{n<N}\Lambda(n)\Lambda(N-n)=R(N),$$
$$C(h;Y):=\sum_{m\le Y}\mu(m)\mu(m+h),\qquad E(N):=\sum_{n<N}\Lambda(n)\mu^{2}(N-n),$$
$$M(y):=\sum_{m\le y}\mu(m),\qquad \psi(y):=\sum_{n\le y}\Lambda(n),\qquad \psi(N;q,a):=\sum_{\substack{n<N\\ n\equiv a\ (q)}}\Lambda(n).$$

**输入（引用）**：

- (P) 素数定理：$M(y)=o(y)$，更强地 $|M(y)|\ll y\,e^{-c\sqrt{\ln y}}$；$|\psi(y)-y|\ll y\,e^{-c\sqrt{\ln y}}$。
- (HL) Huang–Li, arXiv:2005.03811v2, Theorem 1.1：$EH(N^{\theta}(\ln N)^{2A+8})+EH_\mu(N^{1-\theta})$ ⇒
  $\tilde r(N)\ge\mathfrak S(N)(1-\mathcal A(N))N+O(N(\ln N)^{-A})$，且 $\tilde r(N)\sim\mathfrak S(N)N\iff F(N)=o(N)$。
- (BV) Bombieri–Vinogradov：$\sum_{q\le Q}\max_{(a,q)=1}\bigl|\psi(x;q,a)-\frac{x}{\varphi(q)}\bigr|\ll_A x(\ln x)^{-A}$，
  $Q\le x^{1/2}(\ln x)^{-B}$。无条件。
- (S) 筛：$\sum_{m\le y}\mu^{2}(m)=\frac{6}{\pi^{2}}y+O(\sqrt y)$，$\sum_{n\le x}\Lambda(n)^{2}=x\ln x+O(x)$。

---

## 命题 1（一阶平均，命题 6.9）

$S(X):=\sum_{N\le X}F(N)$ 满足
$$S(X)=\sum_{m<X}\mu(m)\,\psi(X-m)=o(X^{2}),\qquad |S(X)|\ll X^{2}e^{-c\sqrt{\ln X}}.$$

*证明*：交换求和：$S(X)=\sum_{N\le X}\sum_{n<N}\Lambda(n)\mu(N-n)=\sum_{m<X}\mu(m)\sum_{n<X-m}\Lambda(n)=\sum_{m<X}\mu(m)\psi(X-m)$。
写 $\psi(X-m)=X-m+E(X-m)$：
$$S(X)=X M(X-1)-\sum_{m<X}m\,\mu(m)+\sum_{m<X}\mu(m)E(X-m).$$
逐项：$|XM(X)|\ll X^{2}e^{-c\sqrt{\ln X}}$（(P)）；$\big|\sum_{m<X}m\mu(m)\big|\ll X|M(X)|+\int_1^X|M|\ll X^{2}e^{-c\sqrt{\ln X}}$（分部求和）；
$\big|\sum_{m<X}\mu(m)E(X-m)\big|\le\sum_{m<X}|E(X-m)|\ll\sum_{y<X}ye^{-c\sqrt{\ln y}}\ll X^{2}e^{-c\sqrt{\ln X}}$。$\square$

---

## 命题 2（二阶矩 = 全平移 Chowla 和，命题 6.10）

$$\sum_{N\le X}F(N)^{2}=\sum_{n_1,n_2\ge1}\Lambda(n_1)\Lambda(n_2)\,C\bigl(n_1-n_2;\,X-n_1\bigr).$$

*证明*：展开平方并交换求和，令 $m=N-n_1$、$h=n_1-n_2$，则 $N-n_2=m+h$，故内层对 $N\in(n_1,X]$ 的和为
$\sum_{m\le X-n_1}\mu(m)\mu(m+h)=C(h;X-n_1)$。$\square$

**推论 2a**（对角）：记 $D(N)=\sum_{n<N}\Lambda^2(n)\mu^2(N-n)$，则 $\sum_{N\le X}D(N)=\frac{6}{\pi^2}\cdot\frac{X^2}{2}\ln X\,(1+o(1))$。
*证明*：交换求和 + (S)。$\square$

**推论 2b**（为什么 $L^2$ 路线不可能）：若有人证得 $\sum_{N\le X}F^{2}\ll X^{2-\delta}$，则由 Cauchy–Schwarz 得
$\frac1X\sum_{N\le X}|F(N)|\ll X^{-\delta/2}$；这条只给平均，给不了逐点。而命题 2 说：$\sum F^{2}$ 的控制本身
等价于对所有 $h$ 的 $C(h)$ 求和，即全平移 Chowla（现在只知道 Tao 的对数平均、固定 $h$ 的版本）。

---

## 命题 3（Chowla 相关的平移求和，命题 6.17）

记 $C(h;Y)=C(h;Y-h)$（即把两个变量都限制在 $[1,Y]$ 内：$\sum_{m\le Y-h}\mu(m)\mu(m+h)$）。则**精确地**
$$\sum_{h\ge1}C(h;Y-h)=\frac12\Bigl(M(Y)^{2}-\sum_{m\le Y}\mu^{2}(m)\Bigr)=-\frac{3}{\pi^{2}}Y+o(Y).$$

*证明*：$M(Y)^{2}=\sum_{s,t\le Y}\mu(s)\mu(t)$ 按 $h=t-s$ 分组：$h=0$ 给出 $\sum\mu^{2}$，
$|h|\ge1$ 的 $h$ 与 $-h$ 给出相同的 $C(|h|;Y-|h|)$。再用 (P) 的 $M(Y)=o(Y)$ 与 (S) 的 $\sum\mu^{2}\sim\frac6{\pi^2}Y$。$\square$

---

## 命题 4（逐点上界，命题 6.11 与 6.11′）

对一切 $N$：
$$|F(N)|\le E(N)=c(N)\,N+O\bigl(N^{3/4}(\ln N)^{1+B/2}\bigr),\qquad
c(N)=\prod_{p\nmid N}\Bigl(1-\frac1{p(p-1)}\Bigr)\le 1 .$$

*证明*：$|F(N)|\le E(N)$。写 $\mu^{2}(m)=\sum_{d^{2}\mid m}\mu(d)$：
$$E(N)=\sum_{d\le\sqrt N}\mu(d)\,\psi(N;d^{2},N).$$
取 $D=N^{1/4}(\ln N)^{-B/2}$。$d\le D$：模 $d^{2}\le N^{1/2}(\ln N)^{-B}$，用 (BV)：
$$\sum_{d\le D}\mu(d)\psi(N;d^{2},N)=N\sum_{\substack{d\le D\\(d,N)=1}}\frac{\mu(d)}{\varphi(d^{2})}+O\bigl(N(\ln N)^{-A}\bigr)$$
（$(d,N)>1$ 的类中 $n\equiv N$ 只含 $O(\ln N)$ 个素数幂项，总贡献 $O(\ln^2N)$）。
又 $\sum_{d>D}\frac{1}{d\varphi(d)}\ll\frac1D$（因为 $d\varphi(d)\ge d^{2}/2$ 型），故主项 $=c(N)N+O(N/D)=c(N)N+O(N^{3/4}(\ln N)^{B/2})$。
尾：$d>D$ 时 $|\psi(N;d^{2},N)|\le\bigl(\frac{N}{d^{2}}+1\bigr)\ln N$，于是
$\sum_{d>D}\big|\psi\big|\ll N\ln N\sum_{d>D}d^{-2}+\sqrt N\ln N=O\bigl(N\ln N/D\bigr)=O\bigl(N^{3/4}(\ln N)^{1+B/2}\bigr)$。$\square$

**推论 4a（常数缺口）**：由 (HL) 的 Theorem 1.1 与 $S_2=-\mathfrak S(N)F(N)+O(N(\ln N)^{-A})$，
$\mathcal A(N)=c(N)$ 逐项相同（两边都是 $\prod_{p\nmid N,p>2}(1-\frac1{p(p-1)})$，$2\mid N$ 时一致），故
$$\mathrm{CBG}\iff \inf\{c:\ |F(N)|\le cN\ \text{对一切大 }N\}=0,$$
而已知 $c\le0.74791\ldots$（$N=2^{a}$ 取到）。

---

## 命题 5（$\lambda$-双线性拆分，命题 6.15–6.16）

$$\mu=\lambda\mu^{2},\qquad \mu^{2}(m)=\sum_{d^{2}\mid m}\mu(d)\quad\Longrightarrow\quad
F(N)=\sum_{d\le\sqrt N}\mu(d)\sum_{k<N/d^{2}}\Lambda(N-kd^{2})\,\lambda(k).$$
并且对 $\delta\in(0,1/4)$
$$F(N)=\sum_{d\le N^{1/2-\delta}}\mu(d)\sum_{k<N/d^{2}}\Lambda(N-kd^{2})\lambda(k)+O\bigl(N^{1/2+2\delta}\ln N\bigr).$$

*证明*：$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=\sum_{n<N}\Lambda(n)\lambda(N-n)\sum_{d^{2}\mid N-n}\mu(d)$，
令 $N-n=kd^{2}$，则 $\lambda(N-n)=\lambda(kd^{2})=\lambda(k)$（$\lambda$ 完全乘性、$\lambda(d^{2})=1$）。
尾部：$d>N^{1/2-\delta}$ 时 $k<N^{2\delta}$，逐对 $(d,k)$ 用 $\Lambda\le\ln N$，对数 $\le N^{1/2-\delta}\cdot N^{2\delta}$。$\square$

---

## 命题 6（高阶矩 = 高阶 Chowla，命题 6.18）

对 $k\ge1$：
$$\sum_{N\le X}F(N)^{2k}=\sum_{n_1,\dots,n_{2k}}\Bigl(\prod_{i}\Lambda(n_i)\Bigr)C_{2k}\bigl(n_2-n_1,\dots,n_{2k}-n_1;\,X-n_1\bigr),$$
$$C_{2k}(h_2,\dots,h_{2k};Y):=\sum_{m\le Y}\prod_{i=1}^{2k}\mu(m+h_i)\quad(h_1=0).$$

*证明*：同命题 2。$\square$

## 命题 7（GRH 下这条路线能到哪：$|F(N)|\ll N(\ln N)^{2}$）

假设 GRH（对所有 Dirichlet $L$ 函数）：对任意 $q\le y$ 与 $(c,q)=1$，
$\big|\sum_{m\le y,\,m\equiv c(q)}\mu(m)\big|\ll y^{1/2}(\ln y)^{2}$。则
$$F(N)=\sum_{d<N}\mu(d)\sum_{k<N/d}\ln k\,\mu(N-dk)\ \ll\ N(\ln N)^{2}.$$
*证明*：由 $\Lambda=\mu*\ln$ 得上面的恒等式。内层由分部求和
$\le\ln N\cdot 2\max_{y\le N}\big|\sum_{m\le y,m\equiv N(d)}\mu(m)\big|\ll\ln N\cdot\min\{N^{1/2}(\ln N)^{2},\,N/d\}$，
对 $d$ 求和（分 $d\le N^{1/2}(\ln N)^{-2}$ 与其余）得 $\ll N(\ln N)^{2}$。$\square$

*读法*：这**不比**无条件的 $c(N)N\le0.74792N$（命题 4）好。也就是说：在"$\Lambda=\mu*\ln$ 展开 + 类求和"这条路上，
GRH 给的是 $N(\ln N)^{2}$，距 $o(N)$ 差 $\ln^{2}$；真正要的是形如 $N(\ln N)^{-A}$ 的类求和，即 $EH_\mu$。

---

## 命题 7′（同一路线对 quasi-RH 也不敏感：任何 $\Theta<1$ 都只到 $N(\ln N)^2$）

设 $\Theta\in[1/2,1)$ 且 $\max_{q\le y}\max_{(c,q)=1}\big|\sum_{m\le y,m\equiv c(q)}\mu(m)\big|\ll_\Theta y^{\Theta}(\ln y)^{2}$。
则（同命题 7 的证明，分 $d\le N^{1-\Theta}$ 与 $d>N^{1-\Theta}$）
$$|F(N)|\ll_\Theta N(\ln N)^{2}.$$
*证明*：内层 $\ll\ln N\cdot\min\{N^{\Theta}\ln^{2}N,\,(N/d)\ln(N/d)\}$。前段 $\le N\ln^{3}N$；后段
$\le N\int_{N^{1-\Theta}}^{N}\ln(N/t)\,dt/t\le\frac{\Theta^{2}}{2}N(\ln N)^{2}$。$\square$

*读法*：瓶颈是尾段 $d>N^{1-\Theta}$ 的**平凡估计**，不是零点界。⇒ 想把 CBG 从 quasi-RH 推出来，
**必须走 LWW 筛权路**（见 `LWW_AUDIT.md`），不能走 $\Lambda=\mu*\ln$ 展开。

## 命题 8（$EH_\mu$ 比随机模型再强 $N^{-1/4}$）

$EH_\mu(N^{\theta'})$ 的左边 $\sum_{k\le N^{\theta'}}|D_k|$ 的**随机模型**值是
$\approx\sqrt{K\sum\Lambda^{2}\mu^{2}}\approx\sqrt{KN\ln N}=N^{(1+\theta')/2}\sqrt{\ln N}$。
而 $EH_\mu$ 要求 $\ll N(\ln N)^{-A}$。比值 $=N^{(\theta'-1)/2}(\ln N)^{-A-1/2}$。
与 Bombieri–Vinogradov（给出 $EH$ 到 $\theta\le1/2$）配，需要 $\theta'>1/2$，故 $\theta'=1/2$ 就要
**比随机模型再小 $N^{-1/4}$**：这不是涨落能给的，必须是结构性相消（Chowla）。

---

## 依赖图

```mermaid
graph TD
  P["(P) 素数定理"] --> Q1["命题 1: S(X)=o(X^2)"]
  S["(S) 筛 / 平方自由密度"] --> Q1
  P --> Q3["命题 3: sum_h C(h) = -3Y/pi^2"]
  S --> Q3
  Q2["命题 2: 二阶矩 = Chowla 和"] --> Q6["命题 6: 高阶矩"]
  BV["(BV) Bombieri-Vinogradov"] --> Q4["命题 4: |F|<=c(N)N"]
  S --> Q4
  Q4 --> Q4a["推论 4a: CBG <=> inf c = 0"]
  HL["(HL) Huang-Li Thm 1.1"] --> Q4a
  Q1 --> Q4a
```
