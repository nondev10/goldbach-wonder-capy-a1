# LWW §4 在 $h=-N$ 的复算：工作清单（2027-01-01）

目标：补上 `CONDITIONAL.md` 的条件链里唯一的缺口 —— Lü–Wang–Wu (arXiv:2610.20242v2) §4 (Type II) 的
"$h=-N$ 版"。也就是证明 (B)（或等价地 (C)）。

## 0. LWW §4 的结构（读后）

| 小节 | 内容 | 对 $h$ 的依赖 |
|---|---|---|
| 4.1 | Mellin 把 $T_3(F)$ 化成 $T(M,N)=\sum_{m\sim M,n\sim N}\alpha_m\beta_n\mu(mn+2)\mathcal W(mn+2)$ | 只通过 $\mathcal W(mn+h)$ 的局部密度 |
| 4.2 | 算子 $\mathcal T^{\mathcal C}_{-2}$ 等；关键式 (4.38) 的示性函数 $\mathbf 1_{bmn-ars=-2(b-a)}$ | 常数 $-2$ 在右端 |
| 4.3 | Prop 4.3：矩条件 (4.54) ⇒ 所需和 $\ll XYL^{-A}$ | 无 |
| **4.4** | 变换 $T=\begin{pmatrix}1&0\ \frac12&-\frac12\end{pmatrix}$，$\det T=-\frac12$：$t=2(a-b)\iff\det(TP,TQ)/D=b-a$ | **$h$ 在这里**：$\det T=-1/h$ 要整 |
| 4.5–4.7 | 位置求和公式 + 辅助算子 + 矩估计（$\mathcal A_1^{\Omega',\mathrm{odd}}$ 的标准形） | 无（在标准形 $t=b-a$ 上） |
| 4.8 | 去掉辅助限制 | 无 |

## 1. 为什么"直接把 $T$ 换成 $T_h$"不行

$T_h=\begin{pmatrix}1&0\ \frac1h&-\frac1h\end{pmatrix}$ 不是整矩阵（$h$ 的素因子处分母）。
LWW 能取 $\frac12$ 是因为 $\mathcal C$ 的同余条件保证了 $P_1-P_2$ 的偶性；
$\mathcal C$ 只涉及 $\mathcal P_i$（$Z$-sifted，$Z=\exp(L^{0.24})$）的素数，与 $N$ 无关，故不保证 $N\mid(P_1-P_2)$。
⇒ 要把 $h$ 的素因子塞进"同余结构"（正是 $V_i(N)$ 的事），或者**不化到标准形**直接估 $\mathcal A_h$ 的矩。

## 2. 待做（按顺序）

1. **重写 (4.38)**：把 $\mathbf1_{bmn-ars=-2(b-a)}$ 换成 $\mathbf1_{bmn-ars=h(a-b)}$（$h=-N$），
   并验证对应的"主弧替代" $H_h$ 的局部因子：$p\nmid h$ 同；$p\mid h$ 的密度 $(2p-1)/p^2$（`LWW_AUDIT` §10.1）。
2. **（最关键）矩估计**：把 (4.54) 的 $\mathcal A_{-2}^{\mathcal C}$ 换成 $\mathcal A_h^{\mathcal C}$；
   若 $T_h$ 不整，则要新建 $\mathcal A_h$ 的算子（4.6 的 $\mathscr G_j,\mathscr O_j$ 要按 $p\mid h$ 修正）。
3. **4.5 的原始向量计数 Lemma A.1**：它对特定同余条件计数；把 $N$ 的素因子加进去。
4. **4.8 去限制**：与 $h$ 无关，照搬。

## 3. 退路（若 §4 太重）

- 走 `CONDITIONAL.md` §7 的 (B)：只要一个"无筛权"的三线性相消，跳过 $\mathcal W$ 的一切。
  目前的死点（A39–A44）都在此处：CS 后是非对角两线性型 $\mu$-$\mu$ 相关；BDH 给 $Q\sqrt N$；特征正交被 BV 压住。
- 走 `CONDITIONAL.md` §11 的 (C)：一致两点 Chowla，太强（含 $C(N)$ 的界）。
