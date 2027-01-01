# ROUTES.md —— 目前所有还活着的证明路线（逐条标价）

2026-12-26 建立。目的：当"觉得没事干"时，按本表逐条动手，不做已写死的路线。

**入口的唯一性**：由前 24 轮攻击（`ATTACKS.md`），CBG 的缺口已被压到
$$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)$$
（Huang–Li 归约；等价 $\tilde r(N)\sim\mathfrak S(N)N$）。所有"别的入口"都要先回到这句。下表按"离 $o(N)$ 有多远"排序。

| # | 路线 | 需要什么输入 | 已知/已证 | 现差多少 | 状态 |
|---|---|---|---|---|---|
| R1a | 圆周法 minor arcs | $\int_{\mathfrak m}\lvert S_\Lambda S_\mu\rvert\le\varepsilon N$ | $\sup_{\mathfrak m}\lvert S_\Lambda\rvert\ll N^{4/5+\varepsilon}$（Vinogradov）；$\lVert S_\mu\rVert_2^2=\frac6{\pi^2}N$（Parseval） | 最好组合只给 $N^{4/5+\varepsilon}\cdot N^{1/2}=N^{1.3}$，或 $N\sqrt{\ln N}$ —— 都 $>N$ | ❌ 弱于平凡界 |
| R1b | Vaughan 型 Type I/II 分解 + 均值 | "μ 扭曲的 Bombieri–Vinogradov"：$\sum_{q\le Q}\max_a\lvert\sum_{n\le N}\mu(n)\Lambda(N-n)\mathbf 1_{q\mid\cdot}\rvert\ll \cdots$ | BV（无扭曲）到 $Q\le N^{1/2}\ln^{-B}$；Siegel–Walfisz 到 $(\ln N)^A$ | 扭曲 BV 无任何无条件结果；等价于 parity 输入 | 🔶 本轮动手（见 A26） |
| R1c | 筛法 parity breaking | 额外变量（Chen/GPY 型） | Chen 到 $1+2$；GPY 用两个额外线性形式 | 二元形式 $n,\,N-n$ 没有 spare variable，Selberg 筛常数 $\ge2$ | ❌ 原理性（parity 原理） |
| R1d | 假设型：$EH_\mu$ / Chowla 特定形式 | $\sum_{p<N}\ln p\,\mu(N-p)=o(N)$ | 无 | 即结论本身 | 🔶 Huang–Li 已把 CBG 归约到 $EH_\mu$ |
| R1e | 对数平均（Tao 型） | 固定平移、对数权重的二点 Chowla | Tao 2016（$\lambda$，固定 $h$） | $F$ 是**卷积**不是相关；$\sum_{N\le X}F(N)/N\ll Xe^{-c\sqrt{\ln X}}$ 只等于 Prop 6.9 | ❌ 形状不对 |
| R2 | 短区间：把 $H\ge C\ln^3x$ 压到 $O(1)$ | $\sum_{n\le x}(\tilde r-\text{model})\ll xH$ | RH：$H\ge C\ln^3x$（LZ 2012）；+对相关 $\Rightarrow H\ge C\ln^2x$ | BSP 的 $\Omega(x\log\log x)$ ⇒ 地板 $\log\log x$；$O(1)$ 即 CBG | ❌ 定量不可能（Prop 6.7） |
| R3 | 例外集 + 无长间隙 | $E(X)\ll X^{1-\delta}$ 且好数之间无 $>\ln^3X$ 间隙 | $E(X)\ll X^{0.72}$（Pintz）；已有 RH 下"每 $\ln^3$ 区间有 Goldbach 数" | 后者更强，已覆盖 | ✅ 被 R2 包含 |
| R4 | 加强假设（GRH / 对相关 / Chowla） | — | 各自只把 $\ln$ 的幂降一两个 | 没有一条到 $O(1)$ | ❌ 瓶颈不在假设强度 |
| R5 | 带额外变量的筛法（GPY/Maynard） | 需要"$\ge k$ 个线性形式"的 setup | Maynard 窄间隙素数 | 二元形式没有自由度 | ❌ |
| R6 | 有限域类比 / 结构转移 | — | 函数域 GC 是已知（依赖两个多项式不可约条件） | 转移回 $\mathbb Z$ 就丢 parity | ❌ |
| R7 | 纯计算验证 + 解析尾 | 有限验证 + R2 的尾部 | 已验证到 $10^{10}$ | 尾部仍要 R2 | ❌ 依赖 R2 |
| R8 | 新等价（换成关于 $\mu/\lambda$ 的陈述） | — | 已有 5 条（Huang–Li、Prop 6.9/6.10/6.11/6.12） | 全都指回 $F(N)=o(N)$ | 🔶 可继续找 |

## 已写死（不要重做）

- 只依赖矩/平均信息的论证（A4 元定理 + A15 渐近 + A23 $L^2=\text{Chowla}$）。
- 三元切片（A1）；整除类排除（A8）；次弧 $\sup$ 型条件（A12）；窗口相消（Prop 6.5）；
  短区间把 $\theta$ 压到 0（A19 已撤回）。
- 光滑权（Prop 5.7 精度墙；A25 又一例）。

## 本轮选择

**R1b**：把 $\mu$ 的 Vaughan 型分解 + Type I/II 记账做出来，看看"μ 扭曲 BV"到底是什么强度、缺多少。
（另一个候选是 R1d：$EH_\mu$——但它是非初等的大猜想，本轮先在 R1b 里把它的必要形状写清楚。）

## 结论怎么写

每条路线都要写：**需要什么输入 → 已知最好 → 精确差几个数量级 → 要么死点要么新命题**。

---

## 状态更新（2026-12-26 11:10，本日第三轮结束时）

| 路线 | 最新结论 | 出处 |
|---|---|---|
| R1a | CBG ⇔ $\mathcal I_{\mathfrak m}(N)=o(N)$；$L^2$ 成本 $\|S_\mu\|_{L^2(\mathfrak m)}=o(\sqrt{N/\ln N})$；其余输入全 $>N$ | Prop 6.13, A26 |
| R1b | 归约到 **μ 扭曲 BV**（TV 型，三元相关） | A27 |
| R1c | 原理性（parity 原理，筛常数 ≥2） | A1 |
| R1d | $EH_\mu$ 精确形式、甜区 $\theta'<1$、需 $\theta'>1/2$；实测逐 $q$ 偏差 $\approx1$–$2\sqrt{V/\varphi}$ | A28 |
| 新：常数缺口 | CBG ⇔ $\inf\{c:|F|\le cN\}=0$；已证 $0.74792$（=HL 的 $\mathcal A(N)$），实测 $c\approx2.4/\sqrt N$ | Prop 6.11/6.14, A29 |
| 新：λ-双线性 | $F=\sum_{d\le N^{1/2-\delta}}\mu(d)\sum_k\Lambda(N-kd^2)\lambda(k)+o(N)$；小 $e$ 段要 λ-AP，大 $e$ 段要 $(λ,μ)$ 相关 | Prop 6.15/6.16, A30 |
| 新：λ-AP 路 | "λ-BV alone ⇒ CBG" 不成立（互补段重新引入 μ 相关） | A31 |

**下一步（第四轮优先）**
1. 找 $EH_\mu$ 的"加平均"版本：例如把 $EH_\mu$ 换成"对 $N$ 在短区间上平均"是否足够？（Huang–Li 的证明对每个 $N$ 用，但 $R_3$ 项可能只需要平均）
2. 试 $\lambda$-AP 的研究级结果（Matomäki–Radziwiłł、Matomäki–Radziwiłł–Tao 熵方法）能否给出小 $e$ 段要的一致界。
3. 试把常数 $c(N)$ 从 0.74792 往下压（任何严格改进都是新结果）。

**R2 更新（2026-12-26，v2 文献）**：RH 下最优已知阈值是 $C(\ln x)^2$（Kátai；Montgomery–Vaughan），
不经过 LZ-2012 的 $(\ln x)^3$；Cesàro 窗口公式的障碍是与 $H$ 无关的 $N(\ln(2N/H))^2$。


---

## 文献补充（2026-12-26 检索）

- **Cantarini, arXiv:2607.09110v2 (2026)**：*Averages in the Elliott–Halberstam problem twisted by the Möbius function*。
  他研究 Huang–Li 的 $EH_\mu$ 偏差的**非主特征部分**的带符号加权平均（对加法参数在求和端点取平均），
  在 GRH + ζ 零点单重 + 弱 Gonek–Hejhal 下给显式公式，余项 $O_{f,\varepsilon}(N^{1/2+\varepsilon}\log^2(2q))$。
  ⇒ **R1d 有 2026 年的相关进展**，但那是"假设 GRH+…下的显式公式"，不是 $EH_\mu$ 本身，也不给 CBG。
  值得下一步细读：他的平均结构是否能把 $EH_\mu$ 的 $\theta'>1/2$ 需求降下来（他做的是"平均"）。

---

## 2026-12-27 更新（第七轮，12:36 起）

**已做（本轮）**
- 命题 6.11′：$E(N)=c(N)N+O(N^{3/4}(\ln N)^{1+B/2})$，输入 Bombieri–Vinogradov（不用 S-W）。
- 命题 6.19：GRH 下 $\Lambda=\mu*\ln$ 路线只给 $N(\ln N)^2$（不如 $0.74792N$）⇒ GRH 此路不通。
- 光滑权正交：$\sum F(N)w(N)=o(X^2(1+V))$；短窗口：$H\ge x^{7/12+\varepsilon}$ ⇒ 窗口平均 $o(Hx)$。
- `HL_AUDIT.md`（Huang–Li 证明骨架核对）、`STATE.md`（蕴含图）、`CORE.md`（自足命题集）。
- Cantarini 2026 线索：加权平均给 $N^{1/2+\varepsilon}$；但"反光滑"不行（斜坡带无控制）。
- $\sum_{h\le H}C(h)$ 的部分和不是线性的（数值），所以"Chebyshev 型漂移"论证不成立。

**下一步（本轮最后时段列的全部路线，逐条标价）**
1. $EH_\mu$ at $\theta'>1/2$（唯一入口）——从 Cantarini 的"算 3 个平均"找结构性输入（未成）。
2. 任何 $c(N)<0.74792$ 的改进——需要 $\mu$ 的符号信息（无入口）。
3. λ-AP 一致界——A31 说只能解决小 $e$ 段。
4. 新等价——P2/P6/P7 这类恒等式已尽量列全（都是 Chowla 和）。
5. 完全不同的几何/概率重述（例如把 $F$ 看作随机游走）——只在启发层（6.18 的"高斯性 = Chowla"已说明）。

### 第七轮收尾（13:04）：新条件路线 A′ 与下一步

**新条件路线 A′（弱条件）**：Quasi-RH（一切 Dirichlet $L$ 在 $\Re s>\theta<1$ 无零点）⟹ CBG
　（LWW 2026 Remark 3 给 $\sum_{n\le x}\Lambda(n)\mu(n+h_1)=o(x)$ 对 $h_1\asymp x$，取 $h_1=-N$）。
　缺的只是该注记的证明细节（位置：LWW Prop 2.2 的 $q\le(\log x)^{B}$ 限制）。
**不受益的路线**：$\Lambda=\mu*\ln$ + 类求和：对任何 $\Theta<1$ 都只给 $N\ln^2$（6.19 推广）。

**下一步（按优先级）**
1. 细读 LWW Prop 2.2/§4：把 $q\le(\log x)^B$ 换成 quasi-RH 的幂节省是否够？—— 这是"补上 Remark 3"的唯一可做之事。
2. 把 LWW 的 $\mathcal W$-筛权借来试 $h\asymp x$ 的 Type II（我们的 A38 三重型）；哪怕给出 $h\le x^{1-\delta}$ 也值。
3. 其它：$c(N)$ 改进、λ-AP、新等价（见上）。

## 2026-12-27 13:47（继续）：推进 Remark 3 的"细节"——定位与局部因子

- 定位到 LWW §4 里**唯一显式用 $h=2$** 的地方：$p\mid mn+2\Rightarrow p\nmid mn$（互素化简 $\mu(ah)=(-1)^K\mu(h)$）。
- 换成 $h=-N$ 后要改的只是**局部因子**：$p\nmid N$ 时密度 $1/p$；$p\mid N$ 时 $p\mid N-dk\iff p\mid dk$，密度 $(2p-1)/p^2$
  ⇒ $V_i(N)$ 的修正公式（`LWW_AUDIT.md` §10.1）。这与 $c(N)$ 的局部因子同源。
- 把 (Q$_\Theta$) 写成引理并给了 Perron 证明梗概（`LWW_AUDIT.md` §9）。
- **下一步（唯一要紧的）**：按 $V_i(N)$ 重算 LWW §4 的 $\mathcal W$-平均与 Type II（4.2–4.5）是否闭合；闭合则 Quasi-RH ⟹ CBG 补完。

## 2026-12-31（第二轮"条件证明"）：`CONDITIONAL.md`

- **已证**：(Q$_\Theta$) 引理（quasi-RH ⇒ 一切模数的特征和幂节省）；Abel 引理；无条件的 $|F(N)|\ll N(\ln N)^2$。
- **条件定理**：quasi-RH + LWW §4 在 $h=-N$ 时闭合 ⇒ CBG。唯一缺口 = LWW §4 的 Type II 复算。
- **形式否证**：绝对型假设 $\sum_{d<N/2}\ln\frac Nd\max_y|S_d(y)|=o(N)$（(D$_\mu$)）—— 因 $S_d(N)-S_d(N-d)=\mu(N)$ 给 $T_w\ge0.423N$（2026-12-31 修正常数）。**其扣掉边界项的精化版仍留在最末分支**（见下）。
- 数值：`scripts/deh_check.py`、`deh_check2.py`、`vaughan_split.py`（Vaughan 分段的 S1/S2 在 $h=2$ 与 $h=-N$ 同阶）。

### 2026-12-31 20:14：单假设 (B)

- 条件定理可写成：**(B) ⟹ CBG**（`CONDITIONAL.md` §7，Vaughan 展开自足证明）。
- 试证 (B) 的第一枪（A39）：CS 后对角段 $\ll N\ln^2$ 可过，**非对角**是两线性型 $\mu$-$\mu$ 相关（无工具）。
- 下一步仍然是：证明 (B)（等价地 LWW §4 在 $h=-N$ 的复算）。


---

## 路线图最末分支（未取得形式不可行证明的，看似不可能但留着的）

> 用户 2026-12-31 指示：**不得轻易作废**；正式不可行证明之前，最多放到路线图最末。当年蓝色 LED 就是从看似不可能里凑出来的。

1. **(D$_{\mu}$)$^{\rm ref}$**：$T_w^{\rm ref}(N):=\sum_{d<N/2}\ln\frac Nd\big(\max_{y\le N}|S_d(y)|-\tfrac12\big)=o(N)$（扣掉 $S_d(N)-S_d(N-d)=\mu(N)$ 的边界项；原版 (D$_\mu$) 已形式否证，此精化版**未被**否证）。
   若成立 ⇒ 引理 1 给 $CBG$。
2. **绝对 $L^1$ 型 / 取绝对值后再化的所有版本**（同一族）：未被整体否证，只是原版被杀。
3. **$\mu$ 的符号以外的一切半个相消**（例如只对一半的 $d$ 用绝对值）。

---

## 2027-01-01（第十六轮）：更正后的路线状态（"纸笔轮"收尾）

**存活的路线（按优先级）**

| 路线 | 现状 | 关键文件 |
|---|---|---|
| **(B)**（三线性相消）⟹ CBG | 已证条件定理；小模数区（$DK\le N^{1/2}L^{-B}$）无条件；大模数区开 | `CONDITIONAL.md` §7、§9 |
| **(C)**（一致两点 Chowla）⟹ (B) | 定理 3 已证；(C) 太强（含 $C(N)=\sum\mu(n)\mu(N-n)$ 的界） | `CONDITIONAL.md` §11 |
| **quasi-RH** ⟹ CBG | (Q$_\Theta$) 已证；缺口 = LWW §4 的 $h=-N$（§4.4 的 $T$ 需 $\det=-1/N$，整性失败） | `LWW_AUDIT.md` §11 |
| $EH_\mu$（Huang–Li） | 需 $\theta'>1/2$ + 再省 $N^{-1/4}$ | `DISTANCE.md` |
| 常数 $c(N)$ | $0.7479116$ 正对 $\mu^2$ 密度，压不下去 | `docs/CLAIMS.md` 6.11′ |

**已死（本轮新增）**：A42（(Q$_\Theta$) 经特征正交 ⇒ $|S_q|\le N^\Theta$ 被 BV 压住）、A43（(C) 归约的评注）、A44（Guo APF）。

**最末分支**：(D$_\mu$)$^{\rm ref}$ 保留。

---

## 2027-01-01 08:45（第十八方，按用户七条纪律）：路线表 + 本轮试了什么

| # | 路线 | 本轮试法 | 结果 |
|---|---|---|---|
| R1 | (B) 经 CS over $d$ | A39：非对角 = 两线性型 $\mu$-$\mu$ 相关 | 死（无工具） |
| R2 | (B) 经 BDH/大筛 | A41：$|B|\le Q\sqrt N\ln^3$ | 停在 $Q=N^{1/2}$ |
| R3 | (B) 经 LWW §4 机器 | A46 / `LWW_S4_PLAN`：第 1 步簿记可做；第 2 步 $T$ 要 $\det=-1/N$ 的整矩阵，$\mathcal C$ 只保 $2\mid(P_1-P_2)$ | 卡在 $T$ 的整性 |
| R4 | (C) 一致两点 Chowla | §11 定理 3 已证 (C)⟹(B)；(C) 含 $C(N)$ 的界 | 太强 |
| R5 | quasi-RH 链 | (Q$_\Theta$) 已证；缺口 = R3 | 同 R3 |
| R6 | $EH_\mu$ | 需 $\theta'>1/2$ + 再省 $N^{-1/4}$ | 未动 |
| R7 | (B) 经块的二阶矩 | 本轮：$\sum_q|S_q|^2$ 型 ⇒ 又回到 R2 | 停在 $1/2$ |
| R8 | 符号型/Pierce | A45 | 只给非极值性 |
| R9 | (D$_\mu$)$^{\rm ref}$ | 最末分支，仍保留 | — |
| R10 | 观察驱动：$\max|S|\approx\sqrt N$（O1/O1b） | 随机模型 $\mathrm{sd}\approx\sqrt{N\ln K}$ 与观测吻合 ⇒ 余量 $N^{-1/2+o(1)}$ | 只给"值得信"，不给证明 |

**本轮已做**：R3 第 1 步（`LWW_S4_PLAN` §4、A46）、R7 的重算、观察记录 O1/O1b、`AGENTS.md` 七条纪律。

## 2027-01-01 09:05 北京 —— 观察驱动的两条假设（并入路线表）

- **R11 (H1)**（逐 $q$）：$|S_q(N)|\ll_\epsilon N^\epsilon\sqrt{N/q}$。观察支持（O1d）；**⟹ (B) 的 $DK\le N^{1-\delta}$ 部分**。
- **R12 (H2)**（平均）：$\sum_{q\le Q}|S_q|^2\ll N(\ln Q)(\ln N)^{O(1)}$。观察 $T(N)\approx0.33N\ln N$（O4）；**
  比 (H1) 弱**，同样 ⟹ (B) 的 $DK\le N^{1-\delta}$ 部分（CS）。
- 与 known 的差距：BDH 是 $NQ\ln$（$Q=N$ 时差 $N/\ln N$ 倍）；BV 给平均 $NL^{-A}/Q$。
- **前提**：这两条都是"$\mu$ 在 AP 上随机"的强形式，超出 GRH（(Q$_\Theta$) 只给 $N^{1/2+o(1)}$ 逐 $q$）。

→ 下一步：(a) 试证 (H2) 的 $Q\le N^{1/2}$ 段（看是否能用二阶矩的 dispersion）；(b) 顶端块（$DK\ge N^{1-\delta}$）仍要 §11 换元；
(c) 其余同 R1–R10。

## 2027-01-01 09:08 —— (H1)/(H2) 的覆盖范围与"顶端块=原题"

- (H1)/(H2) 都只够 $DK\le N^{1-\delta}$（CS：$|B|\le \sqrt{DK\ln N}\sqrt{N\ln(DK)L^C}$）。
- **顶端块 $DK\asymp N$**：此时 $q=dk\asymp N$，$S_q=\sum_{k<N/q}\mu(N-kq)$ 只剩 $k=1$ 一项：$S_q=\mu(N-q)$。
  于是 $B=\sum_q c_q\mu(N-q)$ **就是 $F(N)$ 本身**（去掉 $\tau(q)$ 权后）。⇒ 顶端块不能靠 (H1)/(H2)，
  也不能靠 CS，因为它**同义反复地等于原题**；那一块需要的是 $\S11$ 的换元（把 $h=-N$ 转成短区间）。
- 结论：**(H1)/(H2) 是覆盖 $DK\le N^{1-\delta}$ 的"局部输入"，全题仍需给顶端块一个等价于 $\S11$-换元的处理**。

**（09:12 更正）顶端块也可被假设覆盖**：若把 (H2) 定位到二进块（$\sum_{Q<q\le2Q}|S_q|^2\ll N$），则
$DK\le N^{1-\delta}$ 用 (H1)，顶端块 $DK\in[N^{1-\delta},N]$ 用 CS：$|B_{\rm top}|\ll N\ln^{3/2}N\sqrt\delta$，
取 $\delta=\ln^{-4}N$ 得 $o(N)$。⇒ **"(H1) + 逐二进 (H2) ⟹ (B) 全部块 ⟹ CBG"**（条件性，见手稿 §3.5）。
（"顶端块=原题"的说法只说明这两条假设不平凡，不是说顶端块不能处理。）

**（09:12 最终）**：盯着二进块后 **(H1) 是多余的** —— **逐二进 (H2) 单独 ⟹ (B) ⟹ CBG**（`MANUSCRIPT.md` §3.5 已证）。
即整个条件链现在只需要一条：$\sum_{Q<q\le2Q}|S_q(N)|^2\ll N$。观察支持它（$T(N)/N=4.47$–$4.46$ 在 $N=10^6$ 到 $3\cdot10^6$ 稳，$T=0.3N\ln N$）。

## 2027-01-01 09:50 —— 路线决定（用户："路线你自己选"）

**选定：攻 (B)**（`CONDITIONAL.md` §7 的 Vaughan 逐二进块双线性估计），理由：
1. (B) 是现有条件链里**假设最弱**的一条（(B) ⟹ CBG 已证，自足）；(C)、(H1)、(H2) 都在它上面。
2. (B) 是**标准形状**（Vaughan/Type II 双线性），不定制；等价于"$\mu$ 在 AP 的 level of distribution $>1/2$"这一段（与 HL 的 $EH_\mu$ 同一段但不同变量，§10）。
3. 已知：$DK\le N^{1/2}L^{-B}$ 无条件（§9，加权 BV）。**开区域 = $DK>N^{1/2}$**。

**本轮做的具体尝试**：A49（用 2026 年两点 Chowla 固定型处理 (H2) 非对角，逐项可用但求和 $N^2/Q$ 发散 ⇒ 缺"均匀性"）。
**下一步（下一轮第一件事）**：在 (B) 的框架下写"均匀性"到底要求什么：即
$\sum_{k,l}\sum_{q\le Q}$ 四参数平均的两点型（或"$\mu$ 的 level of distribution $>1/2$"的等价形式），
然后找现有最接近的定理（Guo 的对数平均、MRT 的位移平均、Lichtman 固定型）各自差多少。
**放弃的**：把 (H2) 当终极靶子（太定制）；(H2) 只保留作 O4 的数值靶。

**（09:55）新线索（O8）**：arXiv:2207.08805 Thm 1.3 = **μ 的 level of distribution $3/5$（triply well-factorable 权）**。
若我们的 $c_q$ 能用（三/双 well-factorable；残类 $a=N$；$d^->P$ 条件），(B) 的已知区域 $N^{1/2}\to N^{3/5-\varepsilon}$。
**下一轮第一件事：核 Definition 3.5 与残类 $a$ 是否允许随 $N$ 变。**

**（10:02）GT 3/5 的核查结果**：Gl. 定义已读（GT Def 3.5：任意三分拆 RST=D 的三重卷积，因子 ≤τ_k），
我们的 $c_q$ 是**固定两重**卷积 ⇒ 不合；且 GT 的 $a$ 固定（O9）。
⇒ 把 (B) 的已知区域推过 $1/2$ 的**这条路目前关闭**（除非先解决"残类 $|a|\asymp x$ 均匀"与"权可拆"两个独立难题）。
记分：$DK\le N^{1/2}$（BV）仍是已知；$>1/2$ 无。

**（10:05）转回 quasi-RH 路**：(B) 的 level $>1/2$ 被锁之后，最有分量的条件定理是
**(Q$_\Theta$) + LWW §4 在 $h=-N$ 的复算 ⟹ CBG**（LWW Remark 3 就是这个结论，他们没写细节）。
已读到的关键点：$\mathscr S=\{P=(P_1,P_2):\gcd=1,\ p_{i,j}\mid P_1\}$，$P\in\mathcal C$ 只给奇偶；
$T=\binom{1\ 0}{1/2\ -1/2}$ 把 $t=2(a-b)$ 变 $t=b-a$ 靠 $P_1\equiv P_2\pmod 2$。
$h=-N$ 需 $\det T=-1/h$ ⇒ $h\mid P_1-P_2$，拿不到。
**可能的替代**：不找 $T$，直接按 $t=h(a-b)$ 重做 4.5–4.7（那里是把位置求和化成一个积分，$h$ 只进局部密度/同余）。**未做**。

**（10:16）下一步清单（给下一轮/下一方）**
1. (B) 的 level $>1/2$：查有没有"$\mu$ 的二重 well-factorable 权（某个 split 就行）"的结果；核对 GT/Pascadi 的 triply 条件能否弱化为"存在一个好 split"。
2. 残类均匀性 $|a|\asymp x$：查 Lichtman 2309.08522 的 153/256 是否对 $\mu$ 有对应版本。
3. LWW §4：试"不换 $T$，直接按 $t=h(a-b)$ 做 4.5–4.7"（或找别的 $\mathrm{SL}_2$ 换元）。
4. (U)/(H2) 保持为数值靶，不再当路线。

## 2027-01-01 15:35 —— 更正后的路线图（HL 需要 $EH+EH_\mu$）

据 `CORRIGENDA_2027-01-01.md`：**「$F(N)=o(N)$ ⟹ CBG」不是无条件**（Huang–Li Thm 1.1 还要 $EH$ 与 $EH_\mu$）。
所以整个条件链的终点是：

$$(U)\ \text{或}\ (B)\ \Longrightarrow\ F(N)=o(N)\ ;\qquad F(N)=o(N)\ +\ EH_\mu(\theta'>1/2)\ \Longrightarrow\ CBG.$$

**两条腿**：
- (B)（= Vaughan 二进块）——本仓库主线，$DK\le N^{1/2}$ 无条件（BV），$>1/2$ 无（GT 3/5 权不合，A54）。
- $EH_\mu(\theta'>1/2)$——A55：CS 要把「单类二阶矩」证出来，缺的是**单类**（大筛只给全类）。
- **弱化观察（A55）**：HL 其实只需要「误差 $o(\mathfrak S(N)N)$」，所以 **$N^{1-\delta}$ 幂节省的 $EH_\mu$ 就够**。

**数值（O14）**：二进块 $\sum_{Q<q\le2Q}|S_q|^2\approx$ 对角 $\approx\frac6{\pi^2}N\log 2\cdot$局部因子；非对角趋近 $0$。
⇒ (U) 的实质是 $O(Q)=\sum_q\sum_{j_1\ne j_2}\mu(N-j_1q)\mu(N-j_2q)=o(N)$（A56），三变量 μ·μ 和，无工具。

**下一轮第一件事**：对 $EH_\mu$ 的「单类二阶矩」$\sum_{q\le Q}\max_a|\Delta_q(a)|^2$ 找一个真能用的上界
（例如用大筛 + 权重的 hybrid 技巧，见 A55 末段失败方向）。

## 「暂不使用」清单（2027-01-01 16:10，按规则 9）

- **只依赖矩 / 平均信息的路线**（A4 已写死：原理上不可能）。
- **三元切片路线**（A4/A5）。
- **(H2)/(U) 当终极靶子**：太定制且强于 GRH；只作数值靶（O4、O14）。
- **CS 换方向**：A39/A40/A53（三次，都是对角主导，死）。
- **GT 3/5 升级 (B)**：A54（triply well-factorable 权不合）。
- **大筛整 $EH_\mu$**：A57（$N^{1+\theta/2}\sqrt{\log N}$）。
- **det / determinant 路线**：需 GRH（Lin/Lichtman），无条件无工具（A56）。
- **quasi-RH + LWW §4 的 $h=-N$ 复算**：$T$ 的 $\det=-1/h$ 整性障碍（A46）。
