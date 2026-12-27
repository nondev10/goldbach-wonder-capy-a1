# HL_AUDIT.md —— Huang–Li（arXiv:2005.03811v2）Theorem 1.1 的结构核对

目的：把我们引用的那座桥写成"骨架"（每一步用了什么、哪里是缺口），核对它的形状与我们的记号一致。
**标记**：`[HL]` = 原文照录；`[核对]` = 我们按形状核对过（量级、常数、记号）；`[待核]` = 没有逐行验算。

---

## 记号对应

$$R(N):=\sum_{n<N}\Lambda(n)\Lambda(N-n)=\tilde r(N),\qquad F(N):=\sum_{n<N}\Lambda(n)\mu(N-n),$$
$$\mathfrak S(N)=2\mathfrak P_2\prod_{p\mid N,\ p>2}\frac{p-1}{p-2},\qquad
\mathcal A(N)=\prod_{p\nmid N,\ p>2}\Bigl(1-\frac1{p(p-1)}\Bigr)=c(N)\ \text{（我们的 6.11′）}.$$

`[核对]` $\mathcal A(N)=c(N)$：两边都是同一个 Euler 乘积；$N$ 偶时 $p=2$ 项自动不在（$2\mid N$）。

## 分解（`[HL]` (10)–(12)）

$$\Lambda(n)=\Lambda_\alpha(n)+\widetilde\Lambda_\alpha(n),\qquad
\Lambda_\alpha(n)=\sum_{\substack{d\mid n\\ d\le\alpha}}\mu(d)\ln\frac1d,\qquad
\widetilde\Lambda_\alpha(n)=\sum_{\substack{d\mid n\\ d>\alpha}}\mu(d)\ln\frac1d,$$
$\alpha=Q=N^{1/2}(\ln N)^{-20}$。又用 $\mu^2(N-n)$ 替换，掉 $O(N^{1/2}\ln^3N)$，得
$$R(N)=S_1(\alpha)+S_2(\alpha)+O\bigl(N^{1/2}\ln^3N\bigr),$$
$$S_1=\sum_{n<N}\Lambda(n)\mu^2(N-n)\Lambda_\alpha(N-n),\qquad S_2=\sum_{n<N}\Lambda(n)\mu^2(N-n)\widetilde\Lambda_\alpha(N-n).$$

`[核对]` 替换 $\Lambda(N-n)\to\mu^2(N-n)\Lambda(N-n)$ 的代价：$N-n$ 非平方自由时 $\Lambda(N-n)\ne0$ 只可能 $N-n=p^\ell$, $\ell\ge2$，
这样的 $n$ 只有 $O(N^{1/2}\ln N)$ 个（每个素数 $p\le\sqrt N$ 至多 $\log_pN$ 个幂）。✓

## 两块（`[HL]` (13),(17)）

$$S_1(\alpha)=\mathfrak S(N)N+O\Bigl(\frac{N}{(\ln N)^A}\Bigr)\qquad\text{用 }EH\bigl(N^{\theta}(\ln N)^{2A+8}\bigr)\ `[HL \S3.1]`,$$
$$S_2(\alpha)=-\mathfrak S(N)F(N)+O\Bigl(\frac{N}{(\ln N)^A}\Bigr)\qquad\text{用 }EH_\mu\bigl(N^{1-\theta}\bigr)\ `[HL \S3.2]`.$$

`[核对]` $S_2$ 的形状：把 $\widetilde\Lambda_\alpha$ 里的 $d>\alpha$ 用 $k=(N-n)/d<(N-n)/\alpha$ 换成"小量"：
$$S_2=\sum_{k<(N-1)/\alpha}\mu(k)\sum_{\substack{n<N\\ n\equiv N\pmod k}}\Lambda(n)\mu(N-n)\ln\frac{k}{N-n}.\tag{18}$$
（因为 $\mu^2(N-n)\mu\bigl(\frac{N-n}{k}\bigr)=\mu(N-n)\mu(k)$，当 $N-n$ 平方自由。）
再分 $\log k-\log(N-n)$，得 $S_3-S_4$；$S_3$ 里的 $E_3(\alpha)$ 与 $S_4$ 里的 Lemma 4 都用 $EH_\mu$。
`[核对]`：**这里只用 $a\equiv N\pmod k$ 这一类**（所以 $EH_\mu$ 的 $\max_a$ 可以去掉，见 NOTES §6.12）。
`[待核]`：$S_4$ 的 $y$-截断（Lemma 4）确实需要 $\max_{y<N}$，不能去。

## 组装（`[HL]` \S3.3）

由 (13),(17) 得 $R(N)=\mathfrak S(N)N-\mathfrak S(N)F(N)+O(N(\ln N)^{-A})$，结合 $R(N)\ge0$：

$$\boxed{\ R(N)\ \ge\ \mathfrak S(N)\bigl(1-\mathcal A(N)\bigr)N+O\bigl(N(\ln N)^{-A}\bigr)\ }$$

（因为 $|F(N)|\le\mathcal A(N)N$，**正是我们的命题 6.11′**，且 $\mathcal A=c(N)$。）

## 两条假设（原文）

$$EH(N^{\theta}(\ln N)^{2A+8}):\quad \sum_{q\le N^{\theta}(\ln N)^{2A+8}}\max_a\Big|\psi(x;q,a)-\frac{x}{\varphi(q)}\Big|\ll_A\frac{x}{(\ln x)^A}\quad(x\le N),$$
$$EH_\mu(N^{\theta'}):\quad \sum_{q\le N^{\theta'}}\max_{y<N}\max_{(a,q)=1}\Big|\sum_{\substack{n\le y\\ n\equiv a(q)}}\Lambda(n)\mu(N-n)-\frac1{\varphi(q)}\sum_{n\le y}\Lambda(n)\mu(N-n)\Big|\ll\frac{N}{(\ln N)^A}.$$

**结论（HL Cor 1）**：$EH$ 与 $EH_\mu$ 的"水平" $\theta+\theta'>1$ 即得 CBG（联合 Bombieri–Vinogradov 的 $\theta\le1/2$，
实际需要 $\theta'>1/2$ 的 $EH_\mu$）。

---

## 我们在这个骨架上的结论

1. $\mathcal A(N)=c(N)$ 逐项相同 ⇒ 骨架的损失常数就是我们的 **命题 6.11′** 的常数 ⇒ CBG ⇔ $c=0$ 的"常数缺口"。
2. $EH_\mu$ 的 $\max_a$ 可去（只留 $a\equiv N$）。
3. $EH_\mu$ 要求比随机模型再省 $N^{-1/4}$（$EH_\mu$ 左侧的随机值 $\asymp N^{(1+\theta')/2}\sqrt{\ln N}$，要求 $\ll N(\ln N)^{-A}$）。
4. $EH$ 一侧被 Bombieri–Vinogradov 无条件覆盖到 $\theta=1/2$；所以**整个骨架只差 $\theta'>1/2$ 的 $EH_\mu$**。
