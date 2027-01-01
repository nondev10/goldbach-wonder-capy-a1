# Goldbach Wonder — Capy A1

**条件性路线攻哥德巴赫强猜想（CBG, Goldbach's strong conjecture）。**
本仓库给出若干**完整证明的条件性定理**（假设 ⟹ CBG），并记录一条通向 *quasi-RH ⟹ CBG* 的未完成路线。
CBG 本身仍然开放；这里没有任何无条件证明。

> **现状（2027-01-01）**：2026-11-20 Alpöge 发布 Lean 4 的 RH + Dirichlet GRH（Lean FRO 内核核过），2026-12-11 OpenAI 再发 ERH 预印本；
> 而 **K. Lin（Zenodo 24635814, Thm 1.2）在 Dirichlet GRH 下证明 $\sum_{p<N}\mu(N-p)\ll_arepsilon\pi(N)(\ln N)^{-1/2+arepsilon}$**，
> 配合初等部分求和与 Huang–Li 等价即得 CBG。本仓库已把这条链独立复核（`paper/VERIFY_GRH_IMPLIES_CBG.md`）。
> 因此：**若上述 GRH 宣布成立，CBG 已被别人条件于 GRH 推出**；本仓库的价值转为
> (i) 不依赖 GRH 的独立条件链 (B)/(U)/(C)，(ii) 对 Lü–Wang–Wu 路线的审计，(iii) 数值画像。详见 `paper/OVERLAP_2027-01-01.md`。

## 头条

- **定理（已证）**：假设 **(B)** ⟹ $F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)$；再加 Huang–Li 的 $EH_\mu$（level $>1/2$，见 `paper/CORRIGENDA_2027-01-01.md`）⟹ 哥德巴赫强猜想。
- **定理（已证）**：**(C)** ⟹ (B)；**(C)** 是一致两点 Chowla 型输入。
- **定理（已证）**：**逐二进 (U)** ⟹ (B)；其中 (U): $\sum_{Q<q\le 2Q}\big|\sum_{m<N,\,m\equiv N(q)}\mu(m)\big|^2\ll N$（每个二进 $Q\le N$）。
- **下一步目标**：**quasi-RH（弱于 GRH）⟹ CBG**。依据 Lü–Wang–Wu (2026) Remark 3；他们把 shift $h=2$ 做完，
  $h\asymp x$（即我们的 $h=-N$）的细节未写。我们已经把那一缺口的精确形状写下来（见下）。
- 全部是无条件推导的"条件性"结果：**没有**任何无条件进展；不要把它读成 CBG 的证明。

## 定义

记 $F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)$。Huang–Li 归约给
$$\mathrm{CBG}\iff F(N)=o(N)$$
（$F(N)$ 是偶数 $N$ 的 Goldbach 表示与奇异级数主项之差）。

记 $S_q(N)=\sum_{m<N,\ m\equiv N\ (q)}\mu(m)$（$\mu$ 的等差级数和），$c_q=\sum_{d\mid q,\,d\sim D}\mu(d)\Lambda(q/d)$。

**假设 (B)**（Vaughan 逐二进块）：对任意二进块 $(D,K)$，
$$\Big|\sum_{d\sim D}\sum_{k\sim K}\mu(d)\Lambda(k)\,S_{dk}(N)\Big|\ll_A N(\ln N)^{-A}.$$
**(B) ⟹ CBG**：Vaughan 恒等（$U=V=N^{1/3}$）把 $F$ 分成 $T_1-T_2+T_3$；$T_1$ 用 Bombieri–Vinogradov，
$T_2,T_3$ 用 (B)。完整证明：`paper/CONDITIONAL.md` §7。

**假设 (U)**（单类 BDH 型，数值支持）：$\sum_{Q<q\le 2Q}|S_q(N)|^2\ll N$ 对每个二进 $Q\le N$。
**(U) ⟹ (B) ⟹ CBG**（CS 论证）；证明在 `paper/CONDITIONAL.md` §12.1。
数值：$T(N)=\sum_{q\le N}|S_q|^2\approx0.316\,N\ln N$（27 点，$10^5\le N\le4\cdot10^7$，sd 0.015）；
二进块 $\sum_{Q<q\le2Q}|S_q|^2/N\approx0.28$ 平（`paper/OBSERVATIONS.md`）。

## quasi-RH 路线：缺口在哪

- Quasi-RH (Q$_\Theta$)：一切 Dirichlet $L$ 在 $\Re s>\Theta<1$ 无零点（弱于 GRH）。我们证明了
  (Q$_\Theta$) ⟹ 短特征和幂节省（`paper/CONDITIONAL.md`）。
- 若补上 LWW §4 在 $h=-N$ 的复算，就得到 **(Q$_\Theta$) ⟹ CBG**——假设比 GRH 弱。
- 缺口的精确形状：LWW 的变换 $T=\binom{1\ 0}{1/2\ -1/2}$ 靠 $P_1\equiv P_2\pmod 2$ 的整性；
  $h=-N$ 时需要 $\det T=-1/h$，即 $h\mid u-v$，而 $P\in\mathcal C$ 只保证奇偶 ⇒ 满足的 $P$ 只占 $\asymp1/N$。
  详见 `paper/LWW_AUDIT.md` §11、`paper/ATTACKS.md` A46、`paper/LWW_S4_PLAN.md`、`paper/PLAN_2027-01-01.md`。

## 仓库结构

- `paper/` — 手稿与记录：`MANUSCRIPT.md`（自足手稿）、`CONDITIONAL.md`（条件定理证明）、
  `OBSERVATIONS.md`（数值观察 O1–O9）、`ATTACKS.md`（A1–A51 死点）、`DISTANCE.md`（强度/距离）、
  `ROUTES.md`（路线）、`LWW_AUDIT.md`（LWW 2026 核对）、`STATUS_2027-01-01.md`、`FINAL_ANALYSIS.md`、`PLAN_2027-01-01.md`。
- `scripts/` — 数值脚本与数据（`scripts/data/README.md` 索引）；`docs/` — 台账（`CLAIMS.md`）。
- `refs/` — 文献文本（本地副本）。
- `Goldbach.lean` 等：早期 Lean 骨架（已冻结）。
- `AGENTS.md`, `HANDOVER.md`：工作规则与交接。

## Context (2027-01-01)

As of late 2026 the reflected-shift problem has (conditional) literature: Lin proves under GRH that
$\sum_{p<N}\mu(N-p)\ll_arepsilon\pi(N)(\log N)^{-1/2+arepsilon}$ (and with only a zero-free half-plane $\Re s>7/8$,
$\ll NL^{-1-c}$); Karalis–Cleveland and others get the same from a fixed zero-free half-plane.
So **if GRH holds, Goldbach's strong conjecture follows**. The conditional theorems in this repository
((B) ⟹ CBG, (C) ⟹ (B), (U) ⟹ (B) ⟹ CBG) are an **independent, GRH-free** branch: their hypotheses are
different in kind (a bilinear estimate on $\mu$ in arithmetic progressions).

## 免责声明

- 条件定理的**写法**：条件假设（(B)/(C)/(U)/(Q$_\Theta$)）均未被证明；CBG 未被证明。
- 数值只是观察（"科学观察"），不是证明。
- 本仓库是研究记录，非同行评议论文。
