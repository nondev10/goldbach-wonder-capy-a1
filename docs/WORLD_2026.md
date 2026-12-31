# WORLD_2026.md — 2026 年末的相关世界状态（v1 检索记录，2026-12-27）

> 只记**与我们路线相关**的 2026 年动态。每条都给出 arXiv 号；**未经我们核实**的声明标 (未核)。

## 零点 / 黎曼型
- **quasi-RH（$\theta=7/8$）**：OpenAI 手稿（2026-09-30）声称一切 Dirichlet $L$（含 $\zeta$）在 $\Re s>7/8$ 无零点；
  后有 Liu、Xu–Sang 的改进 (未核)。参见 Li–Liu arXiv:2610.26756 的引言。
- **RH**（本工作区先例）：2026-11 Lean 形式化，见根 `BOARD.md`。

## Goldbach 条件路线
- **Liu–Li（山东大学），Hexagon 2612.01076**：GRH + Hypothesis S（或 PC）⇒ 每个充分大偶数是两素数之和（投影法）。
  3012.00983 是从五条假设出发的 reduction。
- **Li–Liu arXiv:2610.26756**：quasi-RH($\Theta<11/12$) ⇒ $E_+(N)\ll N^{1/2}(\log N)^{100}$。
- **Hughes arXiv:2612.15815**：LWW 的 determinant 方法 + amplifier：$\sum_{n\le x}\mu(a_1n+b_1)f(a_2n+b_2)=O(xL^{-1/2+\eta})$（固定仿射型).

## 二点 Hardy–Littlewood–Chowla
- **Lü–Wang–Wu arXiv:2610.20242v2**：**无条件** $\sum_{p\le x}\mu(p+2)=o(\pi(x))$（Thm 1）。
  Remark 3：Quasi-RH 下位移可到 $h_1\asymp x$。**⇒ Quasi-RH 蕴含 CBG。**（我们的条件结论，见 `paper/LWW_AUDIT.md`）
- **Lichtman arXiv:2611.28392**：$\sum_{n\le x}\mu(n)\mu(n+1)\ll_\varepsilon x(\log x)^{-1+\varepsilon}$，$\sum_{p\le x}\mu(p+2)\ll \pi(x)(\log x)^{-1/2+\varepsilon}$。

## 与我们六道墙的关系
- 平均侧 / L² / 圆周法 / 常数 $c(N)$ / λ-AP / 新等价：**均未受影响**。
- 唯一变化：出现一条**弱条件**路线（Quasi-RH ⟹ CBG），以及"固定位移 Chowla 已成定理"（但不含 $h$ 一致）。

## 我们的文件
`paper/LWW_AUDIT.md`（LWW 骨架）、`paper/HL_AUDIT.md`（Huang–Li 骨架）、`paper/STATE.md`（蕴含图）、`paper/CORE.md`。

## 2026-12-31 追记：Guo arXiv:2608.23500v5（v5: 2026-12-21）
- **Thm 1.5**（APF）：$h\le e^{L^\eta}$（$h\notin\mathcal E_{x,\eta}$）、$M\in[e^{L^{(1-\varepsilon)/5}},\,e^{L^{1/5}}]$：
  $\sup_\alpha\sum_{Z<y\le 2Z}\big|\sum_{t\le M}\lambda(y+ht)e(\alpha t)\big|\ll L^{-(1-\eta)/25000}MZ$（**对起点 $y$ 平均**）。
- **Thm 1.3**（$h\le x$ 的尾段）：密度 $O_A(L^{-A})$ 的例外集 $\mathcal T_x$ 之外，
  $\sup_{h<y\le x}\big|\sum_{h<n\le y}\lambda(n)\lambda(n+h)/n\big|\ll L(\log h)^{-c_*}$。
- 对 $\mathrm{CBG}$ 的用处：**零**（方向是 correlation $\lambda(n)\lambda(n+h)$，我们是 reflection $\lambda(n)\lambda(N-n)$；且 $h\asymp x$ 时只覆盖尾段 $n>h$）。
