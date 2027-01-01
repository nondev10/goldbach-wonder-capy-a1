# OPEN_PROBLEMS.md —— 我们要的"单类"命题的确切形式（2027-01-01 18:45）

本文件把 v1 路线里"缺的那一件"写成可以直接引用的命题（带量词和常数）。

## 记号

$N$ 偶；$S_q(N)=\sum_{\substack{m<N\\ m\equiv N\ (q)}}\mu(m)$（**单个类** $a=N$）；
$k_q=\lfloor N/q\rfloor$；$M(N)=o(N)$ 为 Mertens 和。

## 三条等价/相关的缺口

### (U)（逐二进二阶矩；最弱靶）
$$\sum_{Q<q\le 2Q}|S_q(N)|^2\ \ll\ N\qquad(\text{每个二进 }Q\le N).$$
- 已证：$Q\ge N/2$ 时由平凡界 $|S_q|\le k_q$ 得 $\le 2N$（A61）。
- 数值：$N=10^6$，二进块 $\approx0.28N$ = 对角（O14）；非对角 $0.068N\to0$。
- 已知无条件：$Q\le(\ln N)^A$（Siegel–Walfisz 级）。
- **它与"单类 BDH"同义**（DISTANCE §6.2）；比 GRH 强。

### (B)（Vaughan 二进块；主线靶）
$$\Big|\sum_{d\sim D}\sum_{k\sim K}\mu(d)\Lambda(k)\,S_{dk}(N)\Big|\ \ll_A\ N(\ln N)^{-A}\qquad(\forall D,K\ge1,\ DK\le N).$$
- 已知：$DK\le N^{1/2}L^{-B}$（Bombieri–Vinogradov）。
- 不知道的：$DK>N^{1/2}$ 的块（A51/A54 已排除 GT 3/5 路线：权不合）。
- 顶端块 $q=dk>N/2$：$=\sum_{dk\in(N/2,N]}\mu(d)\Lambda(k)\mu(N-dk)$（A60/A62：含原 $F$ 的顶端，不更弱）。

### $(EH_\mu)$（Huang–Li §3.2 的输入，最强制）
$$\sum_{q\le N^{θ'}}\max_{y<N}\max_{(a,q)=1}\Big|\sum_{\substack{n\le y\\ n\equiv a(q)}}\Lambda(n)\mu(N-n)-\frac{1}{\phi(q)}\sum_{n\le y}\Lambda(n)\mu(N-n)\Big|\ \ll\ NL^{-A},$$
需 $θ'>1/2$（若满足则 CBG 由 HL Thm 1.1 得出）。
- 无条件：无（$θ'=0$ 即 $F(N)=o(N)$）；大筛只给 $NQ^{1/2}\sqrt{\log N}$（A57，无用）。
- 数值（$N\le4\cdot10^5$）：$E(\sqrt N)/N\approx0.8$–$1.0$（O15），无 $L^{-A}$ 相消。
- **弱化**：HL 的证明只需要 $o(\mathfrak S(N)N)$ ⇒ $N^{1-\delta}$ 幂节省的 $EH_\mu$ 就够（A55）。

## "单类大筛"命题（概念性的缺件）

（U）、(B)、$(EH_\mu)$ 三者都要求一种**单类**的分布信息。经典大筛给的是
$$\sum_{q\le Q}\sum_{a\bmod q}\big|\sum_{n\equiv a(q)}w(n)-\tfrac1q\sum w\big|^2\ll(N+Q^2)\sum|w|^2,$$
它是"全体类之和"。缺的是"每模取一个类"的版本：

> **（SC-大筛？）** 是否存在仅用 $w$ 的 $\ell^2$ 与结构信息、而对照"一个类（可以依 $q$ 选）"的平方和界？

若这样的不等式存在（在 $Q$ 到 $N$ 的范围），则 (U)/(B)/($EH_\mu$) 可被逐级推出。
**目前已知**：无。这是本路线剩下的唯一放映（DISTANCE §9）。

## 引用格式（建议）

> (U)、(B)、$(EH_\mu)$：见 `paper/CONDITIONAL.md` §7/§12.1、`paper/DISTANCE.md` §6/§9、`paper/OBSERVATIONS.md` O14/O15。

## 附：若 (B) 被证，它意味着什么（规模判断）

(B) 证的是：对 μ 的"weighted dyadic blocks"有 $NL^{-A}$ 相消（$DK$ 到 N）。
把它与 2026-12 的战场比较（O17）：
- Pouly 2612.08760 把**固定 $a$ 的 Λ-BV** 推到 $1/2+2^{-2^{52}}$；
- Pouly 2612.08650 把**任意类的两素数乘积**推到 $1/2+1/900$；
- GT 2022 Thm 1.3：**μ** 在 triply well-factorable 权下到 $3/5$（固定 $a$）。
我们的 (B) 是：**μ、单类 $a=N$（随 N 变）、权 $c_q=\mu_D*\Lambda_K$（不是 well-factorable）、level 到 1**。
⇒ 它比上述任一条都更"非标准"。若被证，它**不是**"微小的改进"，而是该领域的头条级（且它会立刻界给出 CBG 一侧
——当然仍另需 $EH_\mu$）。
