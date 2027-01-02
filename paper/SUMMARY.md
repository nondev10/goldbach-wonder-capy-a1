# 一页总览（2026-12-26）

**问题**：每个偶数 $N\ge4$ 是否是两个素数之和（CBG）。**状态**：未解决；本目录不含证明。

**归约（Huang–Li 2022）**：令
$$F(N)=\sum_{n<N}\Lambda(n)\mu(N-n).$$
则 $\mathrm{CBG}\iff F(N)=o(N)$（且等价于 $\tilde r(N)\sim\mathfrak S(N)N$）。所有攻击最终都回到这一句。

## 关于 $F$ 我们已经知道什么（全部可复现）

| 事实 | 命题 | 状态 |
|---|---|---|
| $\sum_{N\le X}F(N)=\sum_{m<X}\mu(m)\psi(X-m)=o(X^2)$，定量 $\ll X^2e^{-c\sqrt{\ln X}}$ | 6.9 | **PROVED** 无条件 |
| $\sum_{N\le X}F(N)^2=\sum_{n_1,n_2}\Lambda(n_1)\Lambda(n_2)C(n_1-n_2;X-n_1)$，$C(h;Y)=\sum_{m\le Y}\mu(m)\mu(m+h)$ | 6.10 | **PROVED**（恒等式）|
| $\lvert F(N)\rvert\le E(N)=\sum_{n<N}\Lambda(n)\mu^2(N-n)=c(N)N(1+o(1))$，$c(N)=\prod_{p\ge3,p\nmid N}\bigl(1-\frac1{p(p-1)}\bigr)\le0.74792$ | 6.11 | **PROVED**（S-W）|
| $c(N)=\mathcal A(N)$：Huang–Li Thm 1.1 的损失常数（其 $S_2=-\mathfrak S F+O(N\ln^{-A})$） | 6.14 | **CITED + 观察** |
| $\sum_N F(N)N^{-s}=\frac{1}{2\pi i}\int_{(c)}\frac{\Gamma(z)\Gamma(s-z)}{\Gamma(s)}\bigl(-\frac{\zeta'}{\zeta}(z)\bigr)\frac{dz}{\zeta(s-z)}$（Barnes 卷积） | 6.12 | **PROVED** |
| $F(N)=\sum_{d\le N^{1/2-\delta}}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)+O(N^{1/2+2\delta}\ln N)$ | 6.15/6.16 | **PROVED** |
| CBG ⇔ minor-arc 积分 $\int_{\mathfrak m}S_\Lambda S_\mu e(-N\alpha)=o(N)$ | 6.13 | **PROVED (SKETCH)** |

**推导侧还有**（2026-12-26 第六轮）：
- $E(N)=c(N)N+O(N^{3/4}(\ln N)^{1+B/2})$ 用 **Bombieri–Vinogradov**（不用 S–W），对一切 $N$；
- 光滑权正交性：$\sum_{N\le X}F(N)w(N)=o(X^2(1+V))$（统一了 $k$ 次矩、等差级数版）；
- $\sum_{N\le X}F(N)F(N+h)$ 也是 Chowla 和；对角线（孪生素数）预测被数值否证（$h=2$ 实测 $-0.039X^2$ vs 预测 $+0.40X^2$）；
- GRH 下 $\Lambda=\mu*\ln$ 路线只给 $|F(N)|\ll N(\ln N)^2$（不如无条件 $0.74792N$）⇒ GRH 不解决问题。

**第七轮（2026-12-27）新增**
- `STATE.md`（蕴含图）、`CORE.md`（8 条自足命题）、`HL_AUDIT.md`（HL 骨架）、`LWW_AUDIT.md`（LWW 骨架）；
- 命题 6.19 的推广：$\Lambda=\mu*\ln$ 路线对**任何**零点自由半平面（$\Theta<1$，quasi-RH 也在内）都只给 $N\ln^2$（尾项平凡估计是瓶颈）；
- **LWW 2026（arXiv:2610.20242）**：无条件 $\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$；其 Remark 3 称 **Quasi-RH 下位移可到 $h_1\asymp x$**
  ⇒ 取 $x=N,h_1=-N$ 得 **Quasi-RH ⟹ CBG**（条件定理；Remark 3 无证明 ⇒ CITED）；
- $\sum_{h\le H}C(h;Y)$ 的部分和**非线性**（数值）⇒ Chebyshev 型漂移论证死；Cantarini 2026 的带特征平均主项 $\asymp N$（$\Omega(N)$）。

**一句话**：$\mathrm{CBG}\iff\inf\{c:\ |F(N)|\le cN\ \text{最终}\}=0$；**已证 $c\le0.74792$，实测 $c\approx2.4/\sqrt N$**。

## 数值画像（偶数 $N\le1.7\cdot10^7$，FFT 卷积）

- $F(N)/\sqrt{c(N)N}$ 近似 $\mathcal N(0,3.49^2)$：分位 $(1,5,25,50,75,95,99)\%$ 的 $z/\sigma=(-2.41,-1.66,-0.67,0,0.66,1.61,2.28)$，高斯 $(-2.33,-1.64,-0.67,0,0.67,1.64,2.33)$；超额峰度 $0.31$。
- 两半：$\Sigma_\pm=\sum_{n<N,\mu(N-n)=\pm1}\Lambda(n)\approx0.39N$，$N=10^6$ 时 $F=71.22$（$|F|/E=9.05\cdot10^{-5}$）。
- 二阶矩：$\sum F^2/\sum D=0.815$（$D=\Lambda^2*\mu^2$，对角），非对角（Chowla）部分 $-18\%$。
- 相邻 $N$ 独立（corr 0.0004）；$T_1=\sum_k\lambda(k)\Lambda(N-k)$ 是随机量级 $\sqrt{N\ln N}$（比 $F$ 大 47 倍）。

## 已写死的门（带定量死点）

1. **平均/窗口**：只用 $|\sum_{n\le y}(G-J)|\le E(y)$ 的论证 ⇒ 窗口 $H\gg E(x)/x$；BSP 的无条件 $\Omega(x\log\log x)$ ⇒ 地板 $\log\log x$，**永不到 $O(1)$**（命 6.7）。
2. **$L^2$/大筛**：$F$ 的二阶矩 = 全平移 Chowla 和 ⇒ 预设了比已知强得多的 Chowla（命 6.10）。
3. **圆周法**：现有输入（Vinogradov、Davenport、Parseval）全弱于平凡界 $N$（命 6.13）。
4. **逐点常数**：$0.74792$ 是最优的 $\mu^2$-密度界，再往下就是 parity 本身（命 6.11）。
5. **$\lambda$-AP**：小 $e$ 段要 λ-AP 一致分布，大 $e$ 段要 $(\lambda,\mu)$ 相关（A31）。
6. **三元切片、整除类排除、$\sup$ 型条件、窗口相消**：均已证伪（见 `ATTACKS.md`）。

## 还活着的门

- **A′（条件）**：Quasi-RH（一致零点自由半平面）⟹ CBG（经 LWW 2026 Remark 3；见 `LWW_AUDIT.md`）——不要求相消猜想，缺的是该注记的证明细节；
- $EH_\mu$（Huang–Li）的**弱化版**：$\sum_{k\le N^{\theta'},(k,N)=1}\bigl|\sum_{n<N,n\equiv N(k)}\Lambda(n)\mu(N-n)-\frac1{\varphi(k)}F(N)\bigr|\ll N(\ln N)^{-A}$，需 $\theta'>1/2$；
- 把常数 $c(N)$ 从 $0.74792$ 往下压任何一点；
- 对 $\lambda$ 的等差级数一致分布（Matomäki–Radziwiłł 方向）；
- 任何能把 $(\lambda,\mu)$-二元相关变成定理的工具。

**文件**：`STAGE1.md`（阶段论文）、`NOTES.md`（手稿）、`ATTACKS.md`（A1–A38）、`ROUTES.md`（路线表）、
`../docs/CLAIMS.md`（台账）、`STATE.md`、`CORE.md`、`HL_AUDIT.md`、`LWW_AUDIT.md`。

## 2026-12-31（第十五轮，纸笔）新增

- ~~重述（NOTES 6.21）~~：**该恒等式是错的（符号错），已撤回**（见 NOTES 6.21 的撤回说明与 $N=200$ 的数值反例）。
 真命题只剩：$F(N)=\sum_d\mu(d)I_d(N)$（Abel）与 $(\mu*\Lambda)(n)=-\mu(n)\ln n$。
- **已证**：`CONDITIONAL.md` §9 加权 BV（τ 权免费）；§2.1 Perron 分母修正；§3 常数 $0.423N$。
- **条件**：§11 定理 3（一致两点 Chowla (C) ⟹ (B) ⟹ CBG），但 (C) 自指。
- **新的死点**：A42（(Q$_\Theta$) 经特征正交被 BV 压住）、A43（(C) 归约）。
- **新文献**：Guo arXiv:2608.23500v5（$h\le x$ 的对数加权两点相关 + 沿等差数列的 Fourier 均匀性）—— 对 CBG 目前无直接用（是 correlation 不是 reflection）。

## 2027-01-01（第 19–22 轮）新增

- **假设 (H1)/(H2)**（观察驱动）：(H1) $|S_q|\ll N^\epsilon\sqrt{N/q}$；(H2) $\sum_{q\le Q}|S_q|^2\ll N\ln^{O(1)}Q$。
  **逐二进 (H2) ⟹ (B) ⟹ CBG**（手稿 §3.5）。数值：$T(N)=0.316N\ln N$（14 点），二进块 $\approx0.28N$ 平；随机模型 0.60；对角 0.428。
- **强度审计**（DISTANCE §6）：(H2) 强于 GRH；CBG 不含单 $S_q$ 控制 ⇒ 不是条件性证明。
- **文献**：Hooley 1975 BDH for μ（全类，$\frac6{\pi^2}NQ$）；GT 2022（μ level 3/5，triply w.f.，$a$ 固定）；Lichtman 2023（$\Lambda$ level 66/107，残类均匀 153/256）；
  Pascadi（5/8；上限 2/3）；LWW 2026 Remark 3（quasi-RH 下 $h\asymp x$ = CBG）。
- **死点**：A47–A51。**路线**：攻 (B)（最弱），或 quasi-RH + LWW §4 的 $h=-N$ 复算（SL2 整性缺 $h\mid u-v$，密度 $1/N$）。
- 文件：`STATUS_2027-01-01.md`（一页状态）、`ROUND21/22_REPORT.md`、`OBSERVATIONS.md` O1b–O9。

---

**2027-01-01 15:36 补记**：Huang–Li 等价是**条件等价**（要 $EH$ 与 $EH_\mu$，level 之和 $>1$）；本仓库的 (B)/(U) 链先把 $F(N)$ 推成 $o(N)$，
再由 $EH_\mu(	heta'>1/2)$ 得 CBG。数值：O14（二进块 = 对角 ≈0.28N + 微小非对角）；$h1$ 到 $N=10^8$（max 3.892）。见 `CORRIGENDA_2027-01-01.md`、`ATTACKS.md` A52–A56。

---

## 2027-01-02 更新：缺口压到**一个和** $T_3$（详见 `STATUS_2027-01-02.md`）

取 $U=V=N^{1/4}$ 的 Vaughan 分解，$F(N)=T_1-T_2+T_3+O(N^{1/4}\ln N)$：
- $T_1,T_2$ 无条件 $\ll_A NL^{-A}$（BV 即可，A71）；
- **唯一缺口** $T_3=\sum_{d,k>N^{1/4},\,dk<N}\mu(d)\Lambda(k)\sum_{m<N/(dk)}\mu(N-dkm)$，
 也可写 $T_3=\sum_{m\le N^{1/2}}S_m$（$S_m=\sum_{n\le N/m}c_n\mu(N-mn)$，$c=\mu_{>N^{1/4}}*\Lambda_{>N^{1/4}}$），
 或 $T_3=\sum_{k<N}C(k)\mu(N-k)$（$C=c*1$，最大除子型权，A79）。

**弱化靶**（都蕴含 $F(N)=o(N)$ ⟹ 加 $EH_\mu(\theta'>1/2)$ ⟹ CBG）：
- (B′) $\lvert S_m\rvert\ll(N/m)^{1/2}(\ln N)^C$（CONDITIONAL §13）；
- (B′′) $\sum_{m\le N^{1/2}}\lvert S_m\rvert^2\ll N(\ln N)^C$（CONDITIONAL §14）；可再放宽成任何 $\delta<1/2$ 的幂版（6.34）。

**数值**（$N\le1.2\cdot10^8$）：$\max_m\lvert S_m\rvert/\sqrt{N/m}\in[5.8,7.0]$（1.2e8 有一个离群 10.13）；$\sum_m S_m^2\approx(0.2$–$0.3\ln N)N$；
非对角（扣 $\mu^2$ 真对角）在 0 附近（O31 更正）；核 $K(n_1,n_2)$ 是 √-级（O33）。
**平均 over $N$ 版本无条件**（A75：MRT + Selberg 筛）。

**已封死**：只靠 $|c|$ 大小的 CS（A82 只给 $N^{5/3}$）；一切全类 BV/BDH/大筛；平均-over-shifts 文献；$U,V$ 重选（A78）；加权 BV（A71/A73）。
