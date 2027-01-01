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

---

## 4. 第 1 步做了多少（2027-01-01，读 (4.36)–(4.38) 之后）

LWW 的设定（(4.36)–(4.38)）：
$$P=\binom{Dbm}{s},\quad Q=\binom{Dar}{n},\quad t=\frac{\det(P,Q)}{D}=bmn-ars,\qquad \text{条件 }t=2(a-b);$$
$\mathcal C=\{(u,v):\gcd(u,v)=1,\ u\equiv v\equiv1\pmod 2\}$；$(\mathcal T^{\mathcal C}_{-2}f)$ 用核 $\psi_{-2}(t/Y)$。

**$h$ 一般（取 $h=-N$）的第 1 步**：
1. 把条件改 $\mathbf 1_{t=h(a-b)}$；核 $\psi_h$ 作对应（就是把 $\psi_{-2}(t/Y)$ 换成 $\psi_h(t/Y)$，$h$ 只出现在 $(a,b)$ 的组合里）。
2. $\mathcal C$ 的奇偶条件来自 $\alpha_m\bar\alpha_r\beta_n\bar\beta_s\ne0$（$D,a,b$ 奇）：$h$ 奇偶不影响 $\mathcal C$。
3. **局部密度**（`LWW_AUDIT` §10.1）：$p\nmid h$ 同 $h=2$（密度 $1/p$）；$p\mid h$ 时密度 $(2p-1)/p^2$。
   （若 $N$ 偶，$p=2$ 已经不在 $\mathcal P$ 里（$Z$-sifted 的素数 $\ge 3$）—— 只对 $p\mid N/2$ 有修正。）
4. 剩下（**核心**）：4.4 的 $T$ 与 4.5–4.7 的矩估计。$T$ 在 $h=-N$ 不整（`LWW_AUDIT` §11）⇒ 这一块是要重做的。

⇒ 第 1 步是**簿记**（可做）；第 2–3 步里 4.4 是关键障碍；4.5–4.7 在标准形上，标准形拿不到就没法搬。

## 4. 阶段 1：拆 h 的依赖（2027-01-01 13:10）

把 "h=2 专属" 的步骤搜出来了（在 `refs/lww.txt` 里搜 $b-a$、$-2$、$T$）：

| 位置 | 原文 | 对 h 的依赖 | 状态 |
|---|---|---|---|
| (4.38) | $bmn-ars=-2(b-a)$ | 条件本身要 $t=h(a-b)$ | 簿记（换） |
| (4.76) | $\psi_{-2}(t/Y)=\psi_1(t'/Y)$、$\mathbf 1_{t=b-a}$：$t'=-t/2$ | $\psi_h,\ t'=-t/h$ | 簿记（换局部密度） |
| **4.4** | $T=\binom{1\ 0}{1/2\ -1/2}$，$\det T=-1/2$ | 需 $\det T=-1/h$ | **硬**（要 $h\mid u-v$，密度 1/N） |
| **4.5** | $g'= TgE\in SL_2(\mathbb Z)$，$(u-v)/2$ | 需 $(u-v)/h$ 整 | **硬**（同上） |
| 4.5–4.7 | $\sum_{z'}$, $z'=(h,-Dt/2)^T$、$t'=\det(z,z')/D$ | $t'$ 的整性同样要 $1/h$ | **硬** |
| (4.94) | $\mathbf 1_{t'=b-a}$ 与 $\int_{\mathfrak M_1}e(\theta(t'-b+a))$ | $b-a\to h(b-a)$ 的 major arc | 待核 |
| A.1 | 原始向量计数 | 局部密度 $p\mid h$: $(2p-1)/p^2$（LWW_AUDIT §10.1） | 已算 |

**下一步（真正的活）**：检验"$t'\in(1/h)\mathbb Z$"是否真的必要——4.5–4.7 的计数/积分用的是 $t'=\det(z,z')/D$ 的**整数**性。
若必须整，则要么改用量 $z''=(h,-Dt)$ 之类带因子 $h$ 的向量（于是 $z''$ 的集合稀 $1/h$，要大改）；要么完全换一种表示。**未做**。

---

## 5. §4 的 $h$-依赖清单（2027-01-01 13:20 读后）

| 位置 | $h=2$ 的形式 | $h$ 一般 | 性质 |
|---|---|---|---|
| 4.1 (4.1)–(4.3) | $\mu(mn+2)\mathcal W(mn+2)$ | $\mu(mn+h)\mathcal W(mn+h)$ | 簿记（$W$、$R_Z$ 不变）|
| 4.2 (4.12) | $bmn-ars=2(a-b)$ | $bmn-ars=h(a-b)$ | 簿记 |
| 4.2 | $p\mid mn+2\Rightarrow p\nmid mn$（$(a,b)=1$ 化简）| $p\mid mn+h\Rightarrow p\nmid mn$ 需 $p\nmid h$；$p\mid h$ 另算局部密度 $(2p-1)/p^2$（`LWW_AUDIT` §10.1）| 簿记+局部因子 |
| 4.3 (4.38) | $\mathbf 1_{t=2(a-b)}-\int_{\mathfrak M_{-2}}e(\theta(t-2(a-b)))$ | $\mathbf 1_{t=h(a-b)}-\int_{\mathfrak M_h}e(\theta(t-h(a-b)))$ | 簿记 |
| 4.3 (4.54) 矩条件 | $\langle u_P,(\mathcal A^{\mathcal C}_{-2}(\mathcal A^{\mathcal C}_{-2})^*)^R u_P\rangle$ | 需定义 $\mathcal A^{\mathcal C}_h$ | 待建 |
| **4.4** (4.67) | $T=\binom{1\ 0}{1/2\ -1/2}$, $\det=-1/2$, 整性靠 $P_1\equiv P_2\ (2)$ | 需 $\det T=-1/h$；整性需 $h\mid u-v$（密度 $1/N$）| **硬：不通** |
| 4.5 (4.80) | $g'=TgE\in SL_2(\mathbb Z)$ | 同上，需 $h\mid u-v$ | **硬：不通** |
| 4.6–4.7 | 在标准形 $t'=b-a$ 上做矩估计 | 需在 $t=h(a-b)$ 上重做 | **未做** |

**结论**：$h$ 只以"簿记+局部因子"的方式进入前 4 步；**唯一的结构性障碍是 4.4–4.5 的 $\mathrm{SL}_2$ 整性**。
两条可能的出路（都未做）：
(a) 不换 $T$：直接在方程 $bmn-ars=h(a-b)$ 上重建 4.5–4.7（把 $T$-变换视为"把方程化为标准形"的方便，而不是必须）；
(b) 换成另一种保持整性的线性化（例如允许 $2\times2$ 不整矩阵，只要 $TP$ 落在某个更大的格子里，并相应改 $\mathcal C$）。
