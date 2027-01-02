# OBSERVATIONS.md —— 数值观察记录（"观察结果"，不是证明）

> 用户 2027-01-01 的定位：数值验证 = 泛科学意义上的**观察**，是提出假设的基础；
> 观察记录要**留、要反复看**，不能像"做完实验把报告扔掉"那样丢掉。
> 同时：不做"一亿起步、半小时"的浩大验证（老一辈数学家没有计算机也照样做）。
>
> 规矩：数字每次**重跑**（见 `scripts/data/README.md` 的重跑命令）；旧值只作对照。

## O1. (B) 的二进块最大值 $\max_{D,K}|S(D,K)|/N$（`scripts/bilinear_check.py`）

| $N$ | $\max|S|/N$ | $\max|S|$ |
|---|---|---|
| $10^6$ | $2.65\cdot10^{-3}$ | 2650 |
| $2\cdot10^6$ | $1.96\cdot10^{-3}$ | 3920 |
| $3\cdot10^6$ | $2.32\cdot10^{-3}$ | 6960 |
| $5\cdot10^6$ | $1.12\cdot10^{-3}$ | 5600 |
| $10^7$ | $7.81\cdot10^{-4}$ | 7810 |
| $2\cdot10^7$ | $7.48\cdot10^{-4}$ | 14960 |
| $4\cdot10^7$ | $4.68\cdot10^{-4}$ | 18720 |

**观察**：对 7 点做 log–log 拟合，$\max|S|/N\approx N^{-0.486}$，即
$$\max_{D,K}|S(D,K)|\ \approx\ N^{0.51}\quad(\text{即 } \sqrt N \text{ 量级}).$$

**由此提出的假设**：块和 = 平方根相消（"随机模型" $\sqrt{N}$ 级，远小于 (B) 要求的 $N(\ln N)^{-A}$）。
⇒ (B) 数值上有**很大**余量；瓶颈是"证明"而不是"现象"。

**该观察不支持的**：任何 $N^{1-\delta}$ 型（非相消）的猜想。

## O2. (Q$_\Theta$) 的特征和（`scripts/qtheta_check.py`）

$\max_{h\le10^6}|M(h;\chi)|/\sqrt h\le0.53$（$\chi=\chi_3,\chi_4,\chi_5$）：
**观察**：$\mu\chi$ 的和像 $\sqrt h$（不是 $h^{\Theta}$）；与 (Q$_\Theta$) 的最弱版（$\Theta=\frac12$）相容。

## O3. Abel 界（`scripts/abel_check.py`）

$|I_d(N)|\le2\ln\frac Nd\max_y|S_d(y)|+2\ln\frac Nd$：$N\le5\cdot10^6$，0 次违规；
恒等式 $F=\sum_d\mu(d)I_d$ 差 $8\cdot10^{-12}$。
**观察**：界是"紧的工具"（无浪费）；用 BV 平均 $\max_y|S_d|$ 的关键是对的。

## O4. 常数 $c(N)$（`scripts/phi_bound.py` 等）

实数（不截断）$c(N)$ 的极限：$c(2^a)=0.7479116$，$c(10^k)=0.787276$；
截断值 $0.74847$ 是**错的**（截断误差），已在 6.11′ 更正。
**观察**：常数界的瓶颈是 $\mu^2$ 密度本身（parity），不是计算。

## O1b. 对 O1 的"随机模型"核算（2027-01-01）

把 $S(D,K)=\sum_{d\sim D,k\sim K}\mu(d)\Lambda(k)\sum_{m}\mu(N-dkm)$ 里的 $\mu$-值当独立 $\pm1$（随机模型）：
$$\mathrm{Var}\approx\sum_{d\sim D}\sum_{k\sim K}\Lambda(k)^2\cdot\frac{N}{dk}
\approx N\cdot\ln2\cdot\sum_{k\sim K}\frac{\Lambda(k)^2}{k}\ \approx\ N\ln2\cdot\ln K .$$
（$\sum_{k\le K}\Lambda^2(k)\approx K\ln K$，除以 $k$ 得 $\ln K$。）
⇒ $\mathrm{sd}\approx\sqrt{N\ln K}$，比 $\sqrt N$ 多一个 $\sqrt{\ln K}$。

对照 O1：$N=4\cdot10^7$ 时 $\sqrt N=6325$，观测 $\max|S|=18720\approx 3\sqrt N$（$\sqrt{\ln K}$ 级放大），
**量级吻合** ⇒ 观察与"$\mu$ 在这些块上完全随机（平方根相消）"一致；这也是 CBG 的随机模型（$|F|\approx2.4\sqrt{cN}$）同一件事。

**该核算的用途**：(B) 若为真，余量是 $\frac{\sqrt{N\ln K}}{N(\ln N)^{-A}}=N^{-1/2+o(1)}$：巨大。⇒ 证明 (B) 不需要"神迹"，只需任何一点真正的一致相消。

## O1c. 由 O1/O1b 提出的逐 $q$ 假设 (H1)（2027-01-01）

**假设 (H1)**：对每个 $\epsilon>0$，
$$\big|S_q(N)\big|:=\Big|\sum_{k<N/q}\mu(N-qk)\Big|\ \ll_\epsilon\ N^{\epsilon}\sqrt{N/q}\qquad(q\le N).$$

**为什么提它**：随机模型下 $S_q$ 是 $\approx N/q$ 个独立 $\pm1$ 之和 ⇒ $\mathrm{sd}\approx\sqrt{N/q}$；
O1b 的块级核算与它一致。

**它的推论（只覆盖一部分）**：$|B|\le\sum_{d\sim D,k\sim K}\Lambda(k)N^{\epsilon}\sqrt{N/(dk)}\approx N^{1/2+\epsilon}(DK)^{1/2}$
⇒ 对 $DK\le N^{1-\delta}$ 的块，$B\ll N^{1-\delta/2+\epsilon}=o(N)$。
但 $DK\in[N^{1-\delta},N]$ 的块 (H1) 不够（那里 $M=N/(DK)\le N^{\delta}$，用 $|S_q|\le M$ 只给 $N\ln$）。
⇒ **(H1) ⟹ (B) 在 $DK\le N^{1-\delta}$；顶端块仍要 §11 型的换元（那一步用 (C)）。**

**与已知的关系**：GRH 只给逐 $q$ 的 $|S_q|\ll N^{1/2+o(1)}$（= (Q$_\Theta$) 的 $\Theta=1/2$ 版），
比 (H1) 在 $q\gg1$ 时**弱得多**（(H1) 要 $\sqrt{N/q}$，随 $q$ 变小）。⇒ (H1) 是比 GRH 强的"AP 上的随机性"，
与 (B) 同级（不构成新入口），但它是观察直接给的、更干净的一句话。

## O1d. (H1) 的直接检验（`scripts/h1_check.py`，2027-01-01）

$$\max_{1\le q\le N}\frac{|S_q(N)|}{\sqrt{N/q}},\qquad S_q(N)=\sum_{k<N/q}\mu(N-qk).$$

| $N$ | max | 平均（对 $q$） |
|---|---|---|
| $10^4$ | 2.49 | 0.480 |
| $2\cdot10^4$ | 2.40 | 0.480 |
| $5\cdot10^4$ | 2.86 | 0.482 |
| $10^5$ | 2.77 | 0.482 |
| $2\cdot10^5$ | 2.91 | 0.481 |
| $5\cdot10^5$ | 3.53 | 0.481 |
| $10^6$ | 3.33 | 0.481 |
| $2\cdot10^6$ | 3.35 | 0.481 |
| $4\cdot10^6$ | 3.19 | 0.481 |
| $5\cdot10^6$ | 3.21 | 0.481 |
| $6\cdot10^6$ | 3.35 | 0.471 |
| $8\cdot10^6$ | 3.76 | 0.481 |
| $10^7$ | 3.35 | 0.481 |
| $1.2\cdot10^7$ | 3.64 | 0.471 |
| $1.5\cdot10^7$ | 3.95 | 0.471 |
| $2\cdot10^7$ | 3.30 | 0.481 |
| $2.5\cdot10^7$ | 3.98 | 0.481 |
| $3\cdot10^7$ | 3.50 | 0.471 |
| $4\cdot10^7$ | 3.85 | 0.481 |
| $5\cdot10^7$ | 3.58 | 0.481 |
| $6\cdot10^7$ | 3.57 | 0.471 |
| $8\cdot10^7$ | 4.11 | 0.481 |
| $10^8$ | 3.89 | 0.481 |
| $1.2\cdot10^8$ | 3.85 | 0.471 |
| $1.4\cdot10^8$ | 3.63 | 0.480 |
| $1.6\cdot10^8$ | 3.95 | 0.481 |

**观察**：比值都是 $O(1)$（**max 2.4–3.95，到 $N=1.5\cdot10^7$ 仍不涨**；均值 0.47–0.48）。
⇒ 与 (H1)（$|S_q|\lesssim\sqrt{N/q}$，逐 $q$，无 $N^\epsilon$ 也像成立）**一致**；
$\sqrt{N/q}$ 这个尺度（而**不是** $\sqrt N$）是对的。

**读法**：这是"$\mu$ 在 AP 片段上是随机符号和"的直接观察（O1b 的逐 $q$ 版）。
它给 (B) 在 $DK\le N^{1-\delta}$ 提供"现象上成立"的支持（见 O1c），但**不给证明**。

**分位数**（$N=10^5$，$|S_q|/\sqrt{N/q}$ 的 50/90/99/99.9% 分位与最大）：
0.544 / 0.985 / 1.572 / 1.975 / max 2.769；$P(>1)=8.1\%$，$P(>2)=8\cdot10^{-4}$。
与"半正态 $\times\sqrt{6/\pi^2}$"相符（半正态中位 0.674，$\times0.78=0.53$ vs 观测 0.544）。
⇒ $S_q$ 的分布像 $\sqrt{6/\pi^2}$ 倍的标准正态的绝对值 → (H1) 的 $\sqrt{N/q}$ 尺度有**方差常数** $\frac{6}{\pi^2}$ 的精确含义。

**关于 max 的增长**：若 $S_q/\sqrt{N/q}$ 的 $\approx N$ 个值像独立的正态（sd$=\sqrt{6/\pi^2}\approx0.78$），
则 $\max\approx0.78\sqrt{2\ln N}$：$N=10^4$: 3.8；$N=10^6$: 4.3。观测 2.49 → 3.33：**同量级、增长趋势一致**
（观测略小，因为各 $q$ 不独立，且 $q$ 大于 $N$ 时 $S_q$ 只是 1–2 项）。
⇒ (H1) 的 $\sqrt{N/q}$ 尺度 + 正态分布 + 极值统计，三者自洽。

## O2. $F(N)/\sqrt{N}$ 的分布（$N\le10^5$，偶数；FFT 卷积，2027-01-01）

| 量 | 值 |
|---|---|
| rms $F/\sqrt N$ | 3.03 |
| 平均 $\lvert F\rvert/\sqrt N$ | 2.24 |
| 中位 $\lvert F\rvert/\sqrt N$ | 1.76 |
| 除以 $\sqrt{c}\approx0.865$ 后的中位 | 2.03（rms 3.5、平均 2.59） |
| $\max\lvert F\rvert/N$ | 0.710 |
| （$N\le2\cdot10^5$）mean / sd / 峰度 / 中位 $\lvert\cdot
vert$ | $-0.21$ / 3.00 / 3.15 / 1.80 |

**观察**：文献/笔记里常写的"$|F|\approx2.4\sqrt{cN}$" 是**平均量级**（2.6，量级对）；
分布是半正态样（中位/平均≈0.79）。
**对照随机模型**：$\mathrm{sd}=\sqrt{\frac{6}{\pi^2}\sum\Lambda^2}\approx\sqrt{\frac{6}{\pi^2}N\ln N}$ ⇒ 在 $N=10^5$：$\sqrt{0.608\cdot11.5}=2.65$，
观测 rms 3.03 —— 同量级（差 14%，$\ln$ 项 $\Lambda^2$ 的具体常数没算细）。

**随机模型的定量对照**：$\mathrm{sd}^2\approx\frac{6}{\pi^2}\sum_{n<N}\Lambda^2(n)\approx\frac{6}{\pi^2}N\ln N$。
$N=10^5$：预测 $\sqrt{0.608\cdot11.51}=2.65$，观测 rms $=3.03$（比值 1.14 —— 不是完美吻合但同阶；
差异可能来自 $\sum\Lambda^2$ 的次项与 $\mu$ 的非 $\frac{6}{\pi^2}$ 分布）。
$N=10^6$（FFT）：rms $=3.026$，模型 $\sqrt{0.608\ln N}=2.90$（比值 1.04，$10^5$ 时是 1.14）$N=2\cdot10^6$：3.053 vs 2.97（比值 1.03）$N=4\cdot10^6$：3.094 vs 3.04（比值 1.018）⇒ **比值在减小，随机模型 $\mathrm{sd}=\sqrt{\frac6{\pi^2}N\ln N}$ 对得上**。

## 观察后的总结（2027-01-01 09:00 北京）

四条观察（O1/O1b、O1d、O2、O3）同向：
1. $S_q(N)$ 逐 $q$ 像 $\sqrt{N/q}$ 级的随机和（且方差 $\approx\frac{6}{\pi^2}$）⇒ (H1) 的尺度对；
2. 块和 $\max|S(D,K)|\approx\sqrt N$（随机模型给 $\sqrt{N\ln K}$），⇒ (B) 余量 $N^{-1/2+o(1)}$；
3. $F(N)/\sqrt N$：rms 3.03（随机模型 2.65）；
4. $c(N)$ 的常数界是 $\mu^2$ 密度本身（parity）。

⇒ **现象上 (B)（甚至 (H1)）没有反例；难点全在"证明"。** 任何"平均/二阶矩"式论证都停在 level $1/2$（A41），
要从观察跨到证明，需要一条新的一致性输入（`ROUTES.md` R1–R10 列出全部试过的）。

**由此立一个"观察-猜想"**：
$$\mathrm{rms}\big(F(N)\big)\ \approx\ \Big(\frac{6}{\pi^2}\sum_{n<N}\Lambda^2(n)\Big)^{1/2}\sim\sqrt{\frac{6}{\pi^2}N\ln N}\qquad(N\to\infty),$$
比值 $1.14\,(10^5)\to1.04\,(10^6)\to1.03\,(2\cdot10^6)\to1.018\,(4\cdot10^6)$。
若成立，则 $\sum_{N\le X}F(N)^2\sim\frac{3}{\pi^2}X^2\ln X$。
**核对（$X=10^5$，偶 $N$）**：$\sum F^2=2.255\cdot10^{10}$，$\sum D=2.024\cdot10^{10}$（$D(N)=\sum\Lambda^2(n)\mu^2(N-n)$），
比值 $1.114$；模型给 $\frac{3}{\pi^2}\cdot\frac{X^2\ln X}{2}=1.75\cdot10^{10}$ ⇒ 观测比模型大 29%（$X$ 小、有低阶项）。
$X=10^6$：$\sum F^2/\sum D=0.924$，$\sum F^2/	ext{模型}=1.097$（在向 1 靠）。
**只作观察记录，未证。**

（数值来源：FFT 卷积 `np.fft`；$N\le4\cdot10^6$。可复现：见本文件各条的说明。）

**未完成**：`h1_check.py 8000000` / `6000000` 本轮尝试（各跑 ~2 分钟被报成 failed：等时器 125 s 上限、
进程终止状态不明）—— 无输出，不作为数据。O1d 的表只到 $N=4\cdot10^6$。

## O4. 二阶梯形：$\sum_{q\le Q}|S_q(N)|^2$（$N=10^5$，2027-01-01）

| $Q$ | $T(Q)/N$ | $\ln Q$ |
|---|---|---|
| $10^3$ | 2.03 | 6.91 |
| $10^4$ | 2.96 | 9.21 |
| $5\cdot10^4$ | 3.64 | 10.82 |
| $10^5$ | 3.95 | 11.51 |

**观察**：$T(Q):=\sum_{q\le Q}|S_q|^2\approx 0.34\,N\ln Q$（$T(Q)/N$ 随 $\ln Q$ 线性，斜率 ≈0.34），
与随机模型（$|S_q|^2\approx\frac6{\pi^2}N/q$ ⇒ $T\approx\frac6{\pi^2}N\ln Q$，斜率 0.61）同型（常数差 ~0.56 倍）。

**$T(N)/(N\ln N)$ 汇总（25 点，$10^5\le N\le3\cdot10^7$）：均值 0.317，标准差 0.015，范围 0.279–0.340**（无趋势）。

**$T(N)/N$ 随 $N$**：3.95（$10^5$）、4.01（$2\cdot10^5$）、4.16（$5\cdot10^5$）；$T/(N\ln N)$ = 0.34, 0.33, 0.32（缓降）；$N=2\cdot10^6$：$T/N=4.64$，0.320；$N=1.5\cdot10^6$ 补：$T/N=4.25$, $T/(N\ln N)=0.299$；$N=3\cdot10^6$：$T/N=4.46$，0.299；$N=5\cdot10^6$：4.90，0.317；$N=6\cdot10^6$：4.84，0.310；$N=7\cdot10^6$：4.97，0.315；$N=8\cdot10^6$：4.91，0.309；$N=9\cdot10^6$：4.48，0.279；$N=10^7$：5.38，0.334；$N=1.1\cdot10^7$：5.41，0.334；$N=1.2\cdot10^7$：5.10，0.313；$N=1.3\cdot10^7$：5.01，0.306；$N=1.4\cdot10^7$：5.36，0.326；$N=1.5\cdot10^7$：5.05，0.306；$N=1.6\cdot10^7$：5.33，0.322；$N=1.7\cdot10^7$：5.18，0.311；$N=1.8\cdot10^7$：4.92，0.294；$N=1.9\cdot10^7$：5.66，0.338；$N=2\cdot10^7$：5.63，0.335；$N=2.5\cdot10^7$：5.52，0.324；$N=3\cdot10^7$：5.20，0.302；$N=3.5\cdot10^7$：5.80，0.334；$N=4\cdot10^7$：5.77，0.330（起伏 0.28–0.34）。

**部分和 $T(Q)$（$N=10^6$）**：$Q$=100,300,1000,2000 时 $T(Q)/N$=0.64,1.15,1.63,1.91；$T(Q)/(N\ln Q)$=0.138,0.201,0.236,0.252（向 0.324 缓升）。
与 $\sum_{q\le Q}1/q$ 形状一致（即 (H2) 的 $\ln Q$ 增长是"每 q 贡献 $\sim N/q$"的累积）。

**对角线占比（A47 的定量核对，$N=10^6$）**：对角和 $D(Q)=\sum_{q\le Q}\sum_k\mu^2(N-qk)$ 的 $D(Q)/N$ =
2.30, 2.74, 3.22, 3.49（$Q$=100,300,1000,2000；比值到 $\frac6{\pi^2}\ln Q$ 为 0.82,0.79,0.77,0.76）。
（$N=5\cdot10^6$ 复测 $D/N$：2.30,3.22 — 与 $10^6$ 一致，$D(Q)/N$ 只依赖 $Q$、形如 $0.46\ln Q$）而 $T(Q)/N$=0.64,1.15,1.63,1.91 ⇒ **非对角 $=-\,$(1.66,1.59,1.59,1.58)$N$：负且与对角同阶** ⇒ "对角主导"不成立，A47 需更正。

**结构备注（(H2) 的"一个类 vs 平均类"）**：$C_d:=\sum_{a\bmod d}\big|\sum_{m\le N, m\equiv a(d)}\mu(m)\big|^2$.
**实测（$N=10^6$）**：$C_d/N$ = 0.045, 0.025, 0.108, 0.135, 0.116, 0.684（$d$=1,2,3,5,10,30）—— **远小于对角 $\sum\mu^2\approx0.61N$**
（故 $C_d$ 里负相关很重）。而单类（类 $N$）量 $|S_d|^2/(N/d)$=0.045, 0.01, 0.084, 0.003, 0.139, 1.573 按同一归一 $(N/d)$：平均类 $C_d/N$（=0.045,0.025,0.108,0.135,0.116,0.684）对单类 0.045,0.01,0.084,0.003,0.139,1.573：**同阶，最大差 $\sim2.3$ 倍**（更正：不是 70 倍，系归一不同所致）。
⇒ 不能用"平均类"控制"类 $N$"；$C_d$ 的 MRT 型 $o(N^2)$ 界（$\sum_{d\le Q}C_d$）对 (H2) **没有直接推论**。

**二进块（逐二进 (H2) 的直接检验，$N=10^6$）**：$\sum_{Q<q\le2Q}|S_q|^2/N$ 从 $Q\ge128$ 起是**平的 0.27–0.33**
（$Q$=128,256,512,1024,…,262144：0.331,0.282,0.271,0.284,0.270,0.289,0.275,0.280,0.279,0.282,0.281,0.305）。
⇒ 逐二进 (H2) $=\sum_{Q<q\le2Q}|S_q|^2\ll N$ 得到直接数值支持（常数 $\sim0.28$；$N=3\cdot10^6$：0.25–0.27；$N=5\cdot10^6$：0.267–0.297，同样平，$T/N=4.9$，$T/(N\ln N)=0.317$；$N=8\cdot10^6$ 的顶上七块：0.270–0.304；$N=10^7$：从 $Q\ge512$ 起 0.252–0.312（其后 16 块 0.267–0.304）），
且 $T(N)=0.28\,\frac{\ln N}{\ln2}N$ 与前面 $T/(N\ln N)=0.32$ 相容。

## O5. 固定 $(k,l)$ 的两点和（A49 的逐项检验，$N=10^6$）

$\sum_{1\le q\le N/\max(k,l)}\mu(N-kq)\,\mu(N-lq)$：

| $(k,l)$ | $Q$ | 和 | 和$/\sqrt Q$ |
|---|---|---|---|
| (1,2) | 500000 | −345 | −0.49 |
| (1,3) | 333333 | 541 | 0.94 |
| (1,5) | 200000 | −447 | −1.00 |
| (2,3) | 333333 | 34 | 0.06 |
| (3,7) | 142857 | −207 | −0.55 |
| (5,11) | 90909 | 132 | 0.44 |

⇒ 逐项都是 $\pm\sqrt Q$ 量级（固定仿射型 Chowla 的样子）。问题在**求和个数**：A49。

**数值核对（$N=10^5,Q=1000$）**：全类 $\sum_{q\le Q}\sum_{amod q}|M|^2=5.743\cdot10^7$ vs 主项 $rac6{\pi^2}NQ=6.079\cdot10^7$（0.945，有限 $Q$ 修正）。
单类（$a\equiv N$）：$T(Q)=2.035\cdot10^5=2.03N$ —— 即全类主项是"对角+类间"抵消的结果，单类只剩 $N\ln Q$ ⇒ **单类版与平均类版差 $Q/\ln Q$ 倍**。

## O7. $\lambda$ 的同类量（对照，$N=10^6$，2027-01-01 09:50）

- $T_\lambda(N)=\sum_{q\le N}|\sum_{k<N/q}\lambda(N-qk)|^2$：$T_\lambda/N=12.59$，$T_\lambda/(N\ln N)=0.911$（≈"随机 $\pm1$"模型的 1.0）。
- 二进块 $\sum_{Q<q\le2Q}|S_q^\lambda|^2/N$：0.28,0.15,0.22,0.74,0.64,0.59,0.57,0.64,0.83,0.78,0.72,0.66,0.69,0.70,0.69,0.69,0.68,0.66,0.62,0.57
  ⇒ 平坦 ~0.68（$\mu$ 是 0.28 ⇒ 比值 0.41；随机模型给 $rac6{\pi^2}=0.608$ 的密度比，量级对）。
- ⇒ 逐二进 (H2)-型估计对 $\lambda$ 也成立（$O(N)$）；差别只在常数。

**对照（09:54 检索）**：对素数（即 $\Lambda$）的"well-factorable 权"版本，Bombieri–Friedlander–Iwaniec 达到模数 $\le x^{4/7-\epsilon}$，Maynard 2020 (arXiv:2006.07088) 进一步改进。
我们的 $c_q=\sum_{d|q,d\sim D}\mu(d)\Lambda(q/d)$ 正是 well-factorable 形状——**但对象是 $\mu$ 的 AP 和 (B)，不是素的 AP 计数**；把 BFI 的结果换到 $\mu$ 上无已知办法（正文 §10 已说二者变量不同）。

**随机模型模拟（$N=2\cdot10^5$，独立符号）**：$\mu$ 取"平方自由概率 $6/\pi^2$ + 随机 $\pm1$"，$T/(N\ln N)=0.623$（期望 $0.605$；$N=10^6$ 另一 seed 得 $0.467$ —— 单点涨落大，$q=1$ 的 $S_1^2$ 自身就 $\pm$100%）。
而真 $\mu$ 是 $0.316$ ⇒ **真值的 $T$ 比随机模型小一半**。分解：对角 $D(Q)$ 已因 $\mu^2$ 在 AP 的局部因子
$\prod_{p|q}(1+1/p)^{-1}$ 降到 $0.46/0.605=0.76$（理论均值 $\prod_p(1-	frac1{p(p+1)})=0.7044$，乘 $rac6{\pi^2}$ 得 **0.428**，与观测 0.46 相符）；剩下 $0.316/0.46=0.69$ 反而是**非对角的负贡献**。

**"平方自由 + 随机符号"模型（10:22）**：用真实 $\mu^2$ 模式 + 独立随机符号，$N=10^6$ 得 $T/(N\ln N)=0.415$（≈预测 0.428）。
而真 $\mu$ 是 $0.316$ ⇒ 差 $0.316/0.415=0.76$ 是**真 μ 的符号相关性**（非对角负）——不是局部因子。（$N=2\cdot10^5$ 三 seed：$0.433,0.578,0.369$，均值 0.46；真 μ 同 $N$ 是 $0.33$。）

**对照 BDH 上界** $\sum_{q\le Q}|S_q|^2\ll NQ\ln$：在 $Q=N$ 时 $10^{11}$ vs 观测 $4\cdot10^5$ —— 上界差 $2.7\cdot10^5$ 倍。
⇒ **二阶梯形离"随机预测"的量级还差一个 $Q$ 的因子（BDH 的 $NQ$ vs 随机的 $N\ln Q$）**；这就是为什么 CS+BDH 只能给 $Q\sqrt N$（A41）。
**可提的假设 (H2)**：$\sum_{q\le Q}|S_q|^2\ll N(\ln Q)(\ln N)^{O(1)}$（比 (H1) 弱，仍是未知）。

**推论 (H2) ⟹ (B) 在 $DK\le N^{1-\delta}$**（用 CS，不需要逐 $q$ 的 (H1)）：
$|B|\le(\sum_{q}|c_q|^2)^{1/2}(\sum_q|S_q|^2)^{1/2}\le\sqrt{DK\ln N}\cdot\sqrt{N\ln(DK)(\ln N)^{O(1)}}\ll N^{1-\delta/2+o(1)}$。
（$Q=DK$ 的块只落在 $q\in[DK,4DK]$，且 $\sum_q|c_q|\le DK$。）
⇒ **(H2)（比 (H1) 弱）已足以给 (B) 的整个 $DK\le N^{1-\delta}$ 区域**；顶端块仍需 §11 换元。

** (H2) 的无条件区域（备忘）**：注意 $S_q=\sum_{m<N,\,m\equiv N\ (q)}\mu(m)$ 就是 $\mu$ 的 AP 和。
- $Q\le(\ln N)^A$：Siegel–Walfisz 给 $|S_q|\ll N e^{-c\sqrt{\ln N}}$ ⇒ $T(Q)\ll Q N^2e^{-2c\sqrt{\ln N}}$，**成立**（远小于 $N\ln Q$）。
- $Q$ 到 $N^{1/2}$：无。BV 只能给 $\sum_{q\le Q}|S_q|\ll (N)L^{-A}$（加权），$T(Q)\lesssim N^2L^{-2A}$，离 $N\ln Q$ 差 $N$ 倍。

## O6. 文献定位：BDH for $\mu$ vs 我们的 (H2)（2027-01-01 09:45）

检索到："Davenport–Halberstam theorem for the Möbius function"（exposition，Steve Fan；原始为 Hooley 1975，$V(X,Q)$ 记号见 Sutherland–? 的 AT 论文 (1-3)、(1-4)）陈述
$$\sum_{q\le Q}\sum_{a\bmod q}|M(x;q,a)|^2=\frac6{\pi^2}xQ+O\big(x^2(\log x)^{-A}\big),\qquad x(\log x)^{-A}\le Q\le x,$$
其中 $M(x;q,a)=\sum_{n\le x,n\equiv a(q)}\mu(n)$。**这是"对全部类求和"的版本**（无条件定理）。

我们的 (H2) 是**同一量的"单类"版**：
$$\sum_{q\le Q}|M(N;q,N)|^2\approx0.32\,N\ln Q\;\;(=0.46\,N\ln Q\ \text{的斜坡}),\quad$$
（$N\ln Q\ll NQ$，$Q$ 大时比 BDH 的 $Q$ 倍小得多 ⇒ **比 BDH 强很多**）。
通项对比：若每类的 $|M|^2$ 都 ≈ 通项，则 BDH 的 $\sum_{q\le Q}\sum_a|M|^2\approx\sum_q q\cdot 0.46\,x/q=0.46\,xQ$，与 $\frac6{\pi^2}=0.608$ 差 ~25%（有限大小 or 类 $a=N$ 偏小，待查）。
⇒ 定位：**(H2) = "单类 BDH for $\mu$，且到对角量级"**；BDH（平均类）是定理，单类版没有。

## O8. 重大线索：μ 的 level of distribution **3/5**（well-factorable 权）是定理（2027-01-01 09:55 检索）

arXiv:2207.08805（"The Exceptional Set in Goldbach's Problem with Almost Twin Primes", 2022）Theorem 1.3：
对固定 $a\ne0$、$A,\varepsilon$、任意 **triply well-factorable** 的 $|\lambda_d|\le\tau_k(d)$：
$$\Big|\sum_{d\le N^{3/5-\varepsilon}}\lambda_d\Big(\sum_{n\le N,\,n\equiv a(d)}\mu(n)-\frac{M(N)}{\varphi(d)}\Big)\Big|\le C_{\varepsilon}\min\{C_A N L^{-A},\,NP^{-1/200}\}.$$
（"这里 $3/5$ 与 triply well-factorable 同 Maynard [21, Thm 1.1] 相关；把 $\Lambda$ 换成 $\mu$"。）

**与 (B) 的关系**：$B(D,K)=\sum_{q}c_q S_q$，$c_q=\sum_{d\mid q,\ d\sim D}\mu(d)\Lambda(q/d)$（**卷积形状**，像 well-factorable）。
若 (i) 我们的 $c_q$ 算 triply well-factorable，(ii) 残类 $a=N$（随 $N$ 变）可用（原文 $a$ 是固定的）——
则 (B) 的已知区域从 $DK\le N^{1/2}$ 抬到 $DK\le N^{3/5-\varepsilon}$！**这是下一轮第一件要查的事**。
（注意主项 $\sum\lambda_d M(N)/\varphi(d)$ 用 PNT 的 $M(N)=o(N)$ 吸收：$M(N)L^{k}\le Ne^{-c\sqrt{\ln N}}$，在 $NP^{-1/200}$ 之内。）

## O9. 残类均匀性（|a|≍x）是独立的难点（MathOverflow 513733，2026-07）

查 MathOverflow "Moving residue classes in BFI-type theorems"（正是我们的情形：$a\equiv N\pmod q$，$|a|\asymp x$）：
- BFI I (1986) Thm 10 是**固定 $a$**；2019 修正里换位相出现与 $a$ 有关的相位，**不能**当黑箱用到 $|a|\asymp x$。
- 残类**均匀**的已知最好（对 $\Lambda$、triply well-factorable）：Lichtman arXiv:2309.08522 的 $153/256-\varepsilon$（答者 John­ston 语）；
  Pascadi 为 5/8 但只对 $|a|\ll x^{\varepsilon}$。
- 这些方法的 **绝对障碍是 level $2/3$**（Pascadi；Wright）。$\mu$ 版本（GT 3/5）同理固定 $a$。
⇒ 就算把 GT 3/5 的权条件修好，**$a=N$（随 $N$ 变）这一条仍挡着**；level 2/3 是本方法的上限。
⇒ "(B) 的已知区域" 目前仍应认为只有 $DK\le N^{1/2}$（BV）；$>1/2$ 的每一步都要过残类均匀性这一关。

## 用途总表（2027-01-01 10:07）

| 观察 | 用途 | 支撑/否证什么 |
|---|---|---|
| O1 ($\max|S(D,K)|/N$ 随 $N$ 降，斜率 −0.49) | 检验 (B) 是否相容 | (B) 的数值支持（不能证明） |
| O1d ($|S_q|/\sqrt{N/q}$ 不涨，max≤3.8) | 检验 (H1) 的尺度 | 尺度 $\sqrt{N/q}$ 对；支持 (H1) |
| O2 ($F/\sqrt N$ 分布、rms≈$\sqrt{\frac6{\pi^2}N\ln N}$) | 检验 CBG 的余量 | 随机模型合理 |
| O4 ($T(N)\approx0.3N\ln N$；二进块平坦 ~0.28N) | 检验 (H2) / 逐二进 (H2) | 直接数值靶（(H2) 的常数） |
| O4 对角/非对角 ($D/N\approx0.46\ln Q$；非对角 $-1.6N$) | 诊断 (H2) 的证明难在哪 | 排除"对角主导"的平凡证明 |
| O6 (Hooley BDH 核对 0.945；单类 2.03N) | 定位：单类 BDH | $Q/\ln Q$ 倍差距 |
| O7 ($\lambda$: 0.91$N\ln N$, 块 0.68N) | 对照（μ 的稀疏性） | 常数差 |
| O5 (固定 $(k,l)$ 和 $\pm\sqrt Q$) | 诊断 A49 | 逐项小、求和个数大 |
| O8/O9 (literature) | 定 level | 已知上限与障碍 |

**注**：全类 BDH 的"对角" $\sum_{q\le Q}\sum_{a}\sum_{m\equiv a(q)}\mu^2(m)=Q\sum_{m\le x}\mu^2(m)\simrac6{\pi^2}xQ$ **恰好等于主项** ⇒ 全类 BDH 是说"非对角可忽略"。单类时非对角不忽略（O4：$-1.6N$ 与对角同阶）。

**为什么 Hooley 的证明搬不到单类（10:11 读后）**：他的证明靠两件事——
(1) 小 $q\le Q_0=xL^{-A}$ 用算术大筛（界 $x^2L^{-A}$）；
(2) $q>Q_0$ 时把和重排成"差 $h=n-m=qr$，$r\le x/Q_0=L^A$"，于是内层是**模数 $\le L^A$ 的 AP 和**，可用 Siegel–Walfisz。
单类（$a\equiv N$）时同样重排给的是 $\sum_{q>Q_0}\mu(N-qk)\mu(N-ql)$（$k,l$ 小）——**两条线性型相关**，
没有"模数小"的特征可用 ⇒ 又回到 A49 的墙。**结论：BDH 的"证明机制"本身不能给单类版。**

**全范围对角（$Q=N$，10:18）**：$D(N)=\sum_{m<N}\mu^2(m)\tau(N-m)$；$N=10^6$：$D/N=6.04$（$0.428\ln N=5.91$ ✓；$\frac6{\pi^2}\ln N=8.4$ 不对）；
$T/N=4.47$ ⇒ 非对角 $-1.57N$。与 $Q\le2000$ 的 −1.6N 一致。

## O10. 环境更新（2027-01-01 13:55）：QRH 已经被宣布为定理；"reflected shift" 也有人做了

1. **OpenAI "The extended Riemann hypothesis for Dedekind zeta functions"**（GitHub openai/math，2026-12-11，附 Lean 形式化）：
   声称证明了 Dedekind ζ 的 ERH（= GRH 型结论）。此前还有 OpenAI 的 "The quasi-Riemann hypothesis: zero-free half-plane Re s>7/8"。
   ⇒ 我们 CONDITIONAL 里的 (Q$_\Theta$)（θ=7/8）**不再是假设**（若这些证明成立）。
2. **Hexagon Math 2612.00985**（2026-12）：「Möbius and Liouville on prime complements in arithmetic progressions」里说：
   *"for the reflected shift Guo … deduce $\sum_{p<N}\mu(N-p)=o(\pi(N))$ … under H2′ and H1⋆, the latter supplied by QRH(7/8)"*，
   其中 H2′ 是「LWW v1 §4.2–4.7 与 Appendix A (A.2)–(A.4) 证明正确」这一假设。
   ⇒ 即 **QRH(7/8) + H2′ ⟹ $\sum_{p<N}\mu(N-p)=o(\pi(N))$ ⟹ CBG**（经 Abel 求和）。
3. 结论：我们计划里的「quasi-RH ⟹ CBG」**已经（在 H2′ 下）被别人写出来**。
   我们的 (B) ⟹ CBG 等的价值不变（自足、不同路线），但"quasi-RH 路"不再是空白。
   下一步需读 Guo 的 "reflected shift"（class-lattice dictionary）与 H2′ 的精确表述。

### O10 续（13:57）

- **J. Guo, "The Möbius function at $N-p$"** v2 (2026-10-23, 65 pp.)：专门做我们这个 reflected shift。
- Hexagon 2612.00985 还说：**"Under GRH for Dirichlet L-functions, including ζ, Lin obtains
  $\sum_{p<N}f(N-p)\ll_\epsilon\pi(N)L^{-1/2+\epsilon}$ (f=μ,λ, all N≥3; Theorems 1.2 & 1.3)"**
  ⇒ 只要 GRH 是定理（Alpöge 2026-11-20 宣布 + Lean；OpenAI 2026-12-11 的 ERH 预印本），
  **$\sum_{p<N}\mu(N-p)\ll \pi(N)L^{-1/2+\epsilon}$，从而 CBG 成立**。
- 所以：我们这条"quasi-RH ⟹ CBG"的方向**在文献里已被（条件于 GRH / H2′）做出**；
  条件性工作已到"GRH 即 CBG"。我们的 (B)⟹CBG 等仍是独立自足的一支（不同条件：不依赖 GRH）。

### O11. 环境更新（14:00）：reflected shift 已被多人以 GRH/零点自由半平面为条件攻下

Hexagon 2612.00985 的引言把现状列了：
- **Lin**：GRH（含 ζ）⟹ $\sum_{p<N}f(N-p)\ll_\epsilon\pi(N)L^{-1/2+\varepsilon}$（$f=\mu,\lambda$，所有 $N\ge3$）[Thm 1.2、1.3]；
- **Lin**：只假设零点自由半平面 $\Re s>7/8$ ⟹ $\sum_{p<N}f(N-p)\ll_c NL^{-1-c}$（$0<c<1/2$）[Thm 2]；
- **Karalis–Cleveland / [10] Thm 1.3**：只要存在零点自由半平面 $\Re s>1-\theta_0$（$\theta_0\le1/2$）就得 $\pi(N)L^{-1/2+\varepsilon}$；
- 无条件版只在 $\mathrm{rad}(N)$ 有界或排除少量整数时给。
⇒ 若 GRH（现在有宣布的证明）成立：**CBG 已被推出**（$\sum_{p<N}\mu(N-p)\ll\pi(N)L^{-1/2+\varepsilon}$）。
⇒ 我们的 **(B)⟹CBG** 路线是**独立、且不依赖 GRH**的一支（条件不同）；这在 GRH 被信任的世界里是唯一"备用"。

### O12. 复核「GRH ⟹ CBG」（2027-01-01 13:56）：链完整，但输入 (L) 是转述

本轮**独立复核**了 O10 续 / O11 里写的推论，写到 `VERIFY_GRH_IMPLIES_CBG.md`：

1. 恒等式（\(N\) 偶）$F(N)=\sum_{p<N}\ln p\,\mu(N-p)+\sum_{k\ge2}\sum_{p^k<N}\ln p\,\mu(N-p^k)$，
 数值核对四次（\(N=10^4,3\cdot10^4,10^5,3\cdot10^5\)），两侧差 $\le3\cdot10^{-12}$。
2. 部分求和（无条件）：$\sum_{p<N}\ln p\,\mu(N-p)=\ln N\cdot\Sigma(N)+O(N/\ln N)$，
 误差来自 $\int_2^N\pi(t)dt/t$。
3. 故 $F(N)=\ln N\,\Sigma(N)+O(N/\ln N)+O(\sqrt N)$；代入 Lin 的 $|\Sigma(N)|\ll_\epsilon\pi(N)L^{-1/2+\epsilon}$
 ⇒ $F(N)=o(N)$ ⇒ (HL) ⇒ CBG。
4. 认账：(L) 起初只由 Hexagon 2612.00985 的**转述**得知；**13:59 已读原文**：K. Lin, Zenodo doi:10.5281/zenodo.24635814，Theorem 1.2，$\|P_\mu(N,1)\|\ll_arepsilon\pi(N)L^{-1/2+arepsilon}$（Dirichlet GRH，所有 $N\ge3$）——逐字一致。(HL) 已核（`HL_AUDIT.md`）。
 ⇒ 「GRH ⟹ CBG」是**别人**的条件定理 + 传统部分求和，**不是本仓库的产出**；
 本仓库的 (B)/(U)/(C) 链与此不重叠（不含任何零点信息）。

### O12 附：$\Sigma(N)$ 的数值 sanity（14:07）

FFT 卷积：$10^4\le N\le10^6$（步长 $10^4$）上 $\max|\Sigma(N)|/(\pi(N)/\sqrt{\ln N})=0.161$（$N=10^4$），
之后降到 $\sim0.01$。与 Lin Thm 1.2 的 $\ll_arepsilon\pi(N)L^{-1/2+arepsilon}$ 相容。

### O13. 更正（2027-01-01 15:20，据 `grh2cbg-verification/VERDICT_2027-01-01.md`）

**断点不在 Lin，而在 Huang–Li**：HL Thm 1.1 不是无条件的「CBG ⟺ $F(N)=o(N)$」，它要两条假设
$EH(N^{	heta}(\log N)^{2A+8})$ 与 $EH_\mu(N^{1-	heta})$（$0<	heta<1$）。（原文 §3.1、§3.2 的标题就写明"using $EH$"、"using $EH_\mu$"。）
所以：
- **「Dirichlet GRH ⟹ CBG」不成立**（只能写到 $F(N)=o(N)$，补不上 $EH_\mu$ level $>1/2$）；
- 本仓库所有引用「(HL) CBG ⟺ $F(N)=o(N)$」的地方（`CONDITIONAL.md` §7、`MANUSCRIPT.md` §2 等）都要读作
 **在 $EH+EH_\mu$ 下**；因此我们的条件链实际是
 $$(B)+(EH_\mu	ext{ level}>1/2)\Longrightarrow 	ext{CBG},$$
 而不是 $(B)\Rightarrow$ CBG。
- Lin 的 Zenodo 论文与 Lean 仓库 `longinuslkr-collab/farey-goldbach-grh` 不是同一命题（仓库是另一篇更弱论文，
 不足为 Thm 1.2 的 Lean 证书）。

### O14. 二进块 $\sum_{Q<q\le2Q}|S_q|^2$ = 对角 + 极小非对角（2027-01-01 15:30，$N=10^6$）

$N=10^6$（$N=2^6 5^6$），$|S_q|^2$ 的二进块总和 vs 对角 $\sum_{q}\#\{m\equiv N(q),\mu(m)\ne0\}$：

| $Q$ 块 | total$/N$ | diag$/N$ | off$/N$ |
|---|---|---|---|
| $(100,200]$ | 0.3430 | 0.2745 | 0.0685 |
| $(500,1000]$ | 0.2651 | 0.2743 | −0.0092 |
| $(1000,2000]$ | 0.2837 | 0.2744 | 0.0093 |
| $(10^4,2\cdot10^4]$ | 0.2820 | 0.2739 | 0.0081 |
| $(10^5,2\cdot10^5]$ | 0.2855 | 0.2850 | 0.0006 |
| $(3\cdot10^5,6\cdot10^5]$ | 0.2862 | 0.2862 | 0.0000 |

⇒ 二进块的 $\approx0.28N$ **几乎全是对角**（对角 $\approx\frac6{\pi^2}N\log 2$ 乘局部因子，因为只有 $(q,N)=1$ 的 $q$ 才有效）。
**非对角**从 $0.068N$ 迅速掉到 $\sim0$：所以 (U) 的实质是「**非对角和** $\sum_q\sum_{j_1\ne j_2}\mu(N-j_1q)\mu(N-j_2q)=o(N)$」。

### O15. $EH_\mu$ 缺口量的数值画像（2027-01-01 15:40，$N=10^5$；已有脚本 `scripts/eh_mu_check.py`、数据 `scripts/data/eh_mu_65536.txt`）

$w(n)=\Lambda(n)\mu(N-n)$，$\Delta_q(a)=\sum_{n\equiv a(q)}w(n)-\frac1{\varphi(q)}\sum w$；
$E(Q):=\sum_{q\le Q}\max_{a}|\Delta_q(a)|$（$a$ 跑遍所有类，含非单位——比 $EH_\mu$ 的 $(a,q)=1$ 更强）。

| $Q$ | $E(Q)$ | $E(Q)/N$ | $\sqrt{QN}$ |
|---|---|---|---|
| 100 | 38,190 | 0.382 | 3,162 |
| 316 | 90,525 | 0.905 | 5,621 |
| 1000 | 197,874 | 1.979 | 10,000 |
| 3162 ($=N^{1/2}$) | 404,975 | 4.050 | 17,782 |

**读数**：$E(Q)\approx 2.3\,\sqrt{QN}\cdot$（量级 $\sqrt{QN}$，与随机模型一致：$E(Q)\sim\sqrt{QN}$ 个量级）。
⇒ 在 $Q=N^{1/2}$ 处 $E\approx4N$，离 $EH_\mu$ 要求的 $N L^{-A}$ 差 $L^{A}$ 的**整幂**；要 $\theta'>1/2$ 时 $E\ll NL^{-A}$，
需要比随机模型更强的相消（$Q$ 越大要求越尖锐：$E\sim\sqrt{QN}$ 在 $Q=N^{θ'}$ 给 $N^{(1+θ')/2}\gg N L^{-A}$）。
**注意**：对素数本身，BV 说这个和到 $Q\le N^{1/2}L^{-B}$ 是 $\ll NL^{-A}$（即比随机模型小得多）；
对 $\Lambda(n)\mu(N-n)$ 这一扭曲序列，数值上仍是 $\sqrt{QN}$ 级（无 BV 型相消）⇒ 想达到 $	heta'>1/2$ 的 $EH_\mu$ 需要的相消远超已知工具。

#### O15 续（15:45）：$E(\sqrt N)$ 的 $N$-标度

| $N$ | 5e4 | 1e5 | 2e5 | 4e5 |
|---|---|---|---|---|
| $E(\sqrt N)$ | 50,021 | 90,525 | 163,059 | 318,839 |
| $E/N$ | 1.000 | 0.905 | 0.815 | 0.797 |

$E$ 随 $N$ 的增长指数 $\approx0.85$–$0.97$（比随机模型 $N^{3/4}$ 快）。所以不但没有 $NL^{-A}$ 的迹象，
甚至比 $\sqrt{QN}$ 还差。$EH_\mu$ 所需的相消离已知差得远。

### O16. 2026-12 的两篇 level-of-distribution 新文献（2027-01-01 16:08）

- **arXiv:2611.29075v2**（Runbo Li）"Primes in arithmetic progressions to large moduli with multilinear weights"：
  $q=q_1\cdots q_n$ 多重线性权，绝对权到 $x^{10/19}$、双线性权 $x^{8/15}$（unbalanced）/$x^{13/24}$（balanced），
  trilinear 到 $73/127$，… 趋 $4/7$。
- **Hexagon 2612.10116v1**（Xiangjun Dai, Huixi Li）"Primes in arithmetic progressions with well-factorable weights and large residues"：
  把 BFI 的 $4/7$ 抬到 $39/67$（well-factorable 权）；triply well-factorable 权上把 Lichtman 的 $153/256$ 抬到 $5/8$。

**与我们的关系**：这些仍是 **well-factorable / multilinear 权**的结果；我们的 $c_q=(\mu\mathbf1_{[D,2D]})\star(\Lambda\mathbf1_{[K,2K]})$
不满足任一这样的权条件（A54）。**不适用**，但说明"$1/2$ 之上"的战场仍在推进。

### O17. 2026-12 的"固定类 / 任意类 level > 1/2"生态（2027-01-01 16:10 检索）

这几条都是最近（12 月）的、正对着我们的"单类 level $>1/2$"方向：

- **Hexagon 2612.08760v1/v3**（Brice Pouly）：**固定 $a$** 的 $\sum_{q\le x^{1/2+\eta}}\max_y|\pi(y;q,a)-$主项$|\ll xL^{-A}$。
- **Hexagon 2612.09014**："Bombieri–Vinogradov up to $1/2+2^{-2^{319}}$ with fixed residue classes"。
- **Hexagon 2612.05578v1**："Bombieri–Vinogradov up to $0.50025$ with fixed residue classes"。
- **Hexagon 2612.09735**："Divisor functions in arithmetic progressions up to $1/2+10^{-8}$ with fixed residue classes"。
- **Hexagon 2612.09480v1**："Third-order uniformity and primes in a fixed residue class"；
  **2612.05709v1** "Prime counts just beyond the square root and a cubic bound for the mean absolute error"；
  **2612.06027v1** "Prime counts in a fixed residue class and the factorization of the quotient"。
- **Zenodo 25668079**（Pouly, 2026-12-26）："**Bilinear sums in arbitrary residue classes** beyond the square-root level"：
  对 $M=X^{1/2-1/299}$、$N=X^{1/2+1/299}$ 的素数乘积证明 level $1/2+1/900$，最大绝对误差over reduced classes
  $O_B(X L^{-B})$，短的变量可带**任意的 divisor-bounded 权**（对每个模与类分别选）。
- **Zenodo 24093999**（Aoki, R11 2026-11-05）："A single fixed-endpoint Möbius input for the Goldbach reduction"：
  对 $\Lambda(n)\mu(N-n)$ 在**一个固定端点**、模到 $\sqrt N L^{12}$ 的 BV 型估计（无权的 $L^{-3}$ saving）
  ⟹ $\gg N/L^3$ 个 Goldbach 对；并说明该输入在 $\sqrt N$ 以上任意固定幂截断下可由"divisor cancellation"给任意 $L^{-A}$。

**对我们的意义**：这些是"单类 level $>1/2$"的**真在动的战场**。
我们的 $a=N$ **随 $N$ 变**，这些结果（"固定 $a$"或"任意单位 $a_q$"）里 Pouly 25668079 的 **arbitrary residue classes** + 任意权
是最接近的——值得下一轮把 25668079 的定理陈述逐字对照我们的 (B)。

#### O17 续（16:15）：再补几篇同一战场

- **Hexagon 2612.01296v1**："Möbius cancellation in Bombieri's asymptotic sieve: global cancellation does not force primes, cancellation at level $x^\alpha$"。
- **Zenodo 25432384**："Central Möbius Divisor Sums and the Square-Root Transition in Goldbach's Problem"。
- **Zenodo 25480148**："Primes in every reduced class for a majority of moduli beyond the square root"。
- **Hexagon 2612.08650v1**（= 上面的 Zenodo 25668079 的 Hexagon 版）"Bilinear sums in arbitrary residue classes beyond the square-root level"。
- **Hexagon 2611.01251**："The least cap for removing primes below the square-root twisted level"。

**判断**：这一片是 2026-12 的"热战场"（多为 AI 参与、未评议）。**没有一条是 μ 的单类 level $>1/2$**（要么是 Λ，要么是固定 $a$）；
我们的 (B)（μ 的 AP 和、$a=N$ 变动）仍需自己打。

### O18. Pouly 2612.08650 的 Thm 1.2 / Cor 1.3 与允许 $|a|\le X$ 的 dispersion 结果（2027-01-01 16:40）

- **Thm 1.2**（核心均方）：$J=N/Q$，$H=Q/M$，$s\in\{2,3\}$，$C_2=224,\gamma_2=1/3$；$C_3=1472,\gamma_3=1/7$；
  $$\frac1{QM}\sum_{q\sim Q}^*\max_{a\bmod q}\sum_{m\sim M}\sup_I\Big|\frac1J\sum_{n\in I}A(n)\Delta_{q,J}(mn;a)\Big|^2\ll_\varepsilon N^\varepsilon\Big(\frac H{J^s}\Big)^{\gamma_s}.$$
  $\Delta_{q,J}$ 把 conductor $\le J$ 的字符留在主项里（"arbitrary coefficient" 版本）。
  其中 $A$ 可带 divisor 界，短序列 $m$ 可带 divisor 界权（Cor 1.3）。
- **比较段（§2）** 说：Fouvry–Radziwiłł [4, Thm 1] 的 dispersion 定理给任意 $L^{-A}$ 节省、两个 divisor-bounded 序列，
  **且允许 $1\le|a|\le X$、$a$ 对各模相同**（Wright [16] 同）。
  ——**这正是我们需要的"$a$ 可以随 $X$ 大"的版本**（我们 $a=N$）；可惜对象仍是对**素数**/divisor-bounded 序列的双线性，
  不是我们的 $\mu$。
- **对我们**：我们的 (B) 有"$a=N$ 随 $N$ 变"的问题，而 Fouvry–Radziwiłł 型的 dispersion 允许 $|a|\le X$；
  若它（或 Pouly 的）能被推广到 $\mu$ 的加权，则 (B) 有戏。**这是"最近的一条可试之路"**。

### O19. Fouvry–Radziwiłł「不平衡卷积的分布水平」（arXiv:1811.08672）与本方块的对照（2027-01-01 16:45）

**结果**：任意的（SW 型的）短序列（长度 $\exp((\log x)^\varepsilon)$）与任意序列作乘法卷积，其卷积有
level $x^{1/2+1/66-\varepsilon}$ 的（弱）分布。应用：$d_k$ 的分布、两素数乘积的分布、筛权等。

**对照我们的 (B)**：$(B)$ 的块 $q=dk$；"不平衡卷积"要求一个因子极小 $\exp((\log x)^\varepsilon)$，
我们的困难区是 $D\asymp K\asymp N^{1/2}$（**平衡**）——不受它覆盖。
⇒ 这条（FR 1811.08672）对 (B) 的 hard 区无用；对 $D$ 或 $K$ 很小的区段也只是已知 BV 的弱化。

### O20. 又两条很贴的 2026-12 预印本（2027-01-01 16:55）

- **Zenodo 24866936**（= 24891561 同名 pdf）"One residue class for almost all moduli up to $x^{1-\varepsilon}$, and the prime factors of $N-p$"（2026-12-05）：
  **无假设**：对固定 $a\ne0$、所有 $D\le x^{1-\varepsilon}$，$(D,2D]$ 中除 $O(DL^{-A})$ 个以外 $q$ 都满足
  $\pi(x;q,a)=\frac{\pi(x)}{\varphi(q)}(1+O(L^{-1/2+\varepsilon}))$。工具：某"bilinear estimate at a fixed shift"。
  **在目标 $N$ 上、假设 Dirichlet $L$ 在半平面 $\Re s>\beta_0$（$\beta_0<1$）无零点**，
  同一 bilinear estimate 给「$N$ 模 $d$ 的类里素数个数 $=(1+O(L^{-1/2+\varepsilon}))\pi(N)/\varphi(d)$，对几乎所有 $d\le N^{1-\varepsilon}$」，
  从而得出 $N-p$ 的素因子服从 Poisson–Dirichlet。
- **Zenodo 24832945 / 24891316** "A bilinear estimate at a Goldbach target: two primes and a small multiplier"。
- 同族：Zenodo 25509926 "Products of primes and the prime count in a fixed residue class"（2026-12-05 前后）。

**对照我们的 (B)**：这些是 $\Lambda$（素数）的、"固定 $a$ 或目标 $N$ 的几乎全体模"；我们的是 $\mu$ 的单个 $S_q$（全部模、要 $o(N)$）。
**仍差**：$\mu$ 版本没有；"almost all moduli" 也不等于每个 $dk$ 块。

### O21. A60 的顶端块数值（2027-01-01 17:00）

$T_{\rm top}(N)=\sum_{dk\in(N/2,N]}\mu(d)Λ(k)\mu(N-dk)$：
$N=10^5$: $177.7$（$/N=0.0018$）；$N=4\cdot10^5$: $5280.4$（$/N=0.0132$）。
（项数 $\sim NL$，故这是 $N^{-1}$ 级之后还有 $\sim N^{-0.5}$ 的相消；4 倍 N 之间涨了 30 倍——不稳，样本太小，仅记。）

### O22. 同一战场的"撤回"（2027-01-01 17:30）

- **Hexagon 2612.05578v1**（Runbo Li）"Bombieri–Vinogradov up to 0.50025 with fixed residue classes" — **已撤稿**
 （理由："Pouly's result cannot be applied here"）。
- **Hexagon 2612.09014**（Runbo Li, 12-27）：重做 Pouly 的论证（修正 amplification 里的计数）、
 给出 $1/2+2^{-2^{319}}$ 的显式指数；其指数由 Pei 的七阶 Gowers 平均双线性估计控制。
**读法**：这一片（AI 生成、未评议）**还没有稳定**——撤稿已出现。引用要非常小心（O17–O20 的条目同样如此）。

### O23. (U) 的"平均 over $N$"版：Hooley–BDH 可给；逐 $N$ 版是墙（2027-01-01 19:00）

$\{N\in[10^3,2\cdot10^3]\}$ 上 $\sum_{q\in(100,200]}|S_q(N)|^2$ 的平均 $=614.4$（$/N\approx0.41$）——量级 $N$。

**理论上**：Hooley 的 BDH（全类）告诉 $\sum_{q\le Q}\sum_{a\bmod q}|\sum_{m\equiv a(q)}\mu(m)-\frac1{\varphi(q)}M(N)|^2\asymp NQ$。
对 $N$ 取平均时 $S_q(N)$ 会遍历类 $a$，故 $\frac1X\sum_{N\in[X,2X]}\sum_{q\sim Q}|S_q(N)|^2$ 应该由 BDH 给出 $O(N)$
（⇒ **(U) 的"几乎每个 $N$"版本成立**）。
**但**：CBG 是**逐 $N$** 的。 (U) 的逐 $N$ 版本 = 单类 BDH，与"平均-over-N" 不是一回事。
数值也印证：逐 $N$ 的块和是 $0.28$–$0.34N$（O14），平均 over $N$ 是 $0.41N$ —— 同一量级。

## O24 (2027-01-01 21:35) 块级 (B) 的"最烫区"不在 $DK>N/2$：$N=2\cdot10^6$ 的块级排序

`bilinear_check.py 2000000` 的全部 91 个二进块（$D,K\ge N^{1/5}$），按 $|S|/N$ 排序：
- 全局最大 $|S|/N=1.96\cdot10^{-3}$：$D=144$，$K=2304$（$DK/N=0.17$）；
- 次大若干块的 $DK/N\approx0.04$–$0.33$，**都在 $DK\le N/2$**；
- 13 个 $DK>N/2$ 的块里最大只有 $6.8\cdot10^{-4}$（$D=144,K=9216$）——**比全局最大小 3 倍**。

**初判**：$DK>N/2$ 时 $m\le N/(dk)<2$ ⇒ 块内只有 $m=1$ 一项，即块退化成"二元相关"
$\sum_{D<d\le2D}\sum_{K<k\le2K}\mu(d)\Lambda(k)\mu(N-dk)$（短而"硬"），项数少所以数值上偏小；
而 $DK$ 居中（$0.04$–$0.33N$）的块 m 长度约 $3$–$30$，项数多、看起来最危险。
**下一步**：把 (B) 的"剩余段"进一步按 $m$-层（$T_3=\sum_m\sum_{dk\le N/m}$）拆，看是否可以将 $DK\in(N^{1/2},N]$ 段的困难归为 $m=1$ 的二元相关 + $m\ge2$ 的 Type II（A69）。

## O25 (2027-01-02 00:16) $T_3$ 按 $d$-段的分布：$d\le N^{1/2}$ 段（"BV 可及"）与 $d>N^{1/2}$ 段对比

`scripts/t3_layers.py`（$U=V=N^{1/4}$）：
| $N$ | $d\in(U,N^{1/3}]$ | $d\in(N^{1/3},N^{1/2}]$ | $d>N^{1/2}$ | $T_3/N$ |
|---|---|---|---|---|
| $10^5$ | $-0.00865$ | $-0.00241$ | $-0.00907$ | $-0.02012$ |
| $10^6$ | $-0.00044$ | $-0.00844$ | $+0.00033$ | $-0.00855$ |

**初判**：$10^6$ 时 $T_3$ 几乎全来自 $d\le N^{1/2}$ 的段（$-0.0089$，而 $d>N^{1/2}$ 只 $+3\cdot10^{-4}$）；
$10^5$ 时三段同阶（噪声大）。若"$d\le N^{1/2}$ 段可由加权 BV 拨掉"成立（T-A69a），则 $T_3$ 的实质只剩 $d>N^{1/2}$ 段——但那一小段在 $10^6$ 上已经只是 $3\cdot10^{-4}N$。**下一步**：把这两段的数值在 $10^7$ 上重算（成本 $\sim N\log^2N$），并检查 $d>N^{1/2}$ 段的 $N$-依赖。

**补（00:21）**：$N=4\cdot10^6$: $d\le N^{1/2}$ 段 $+0.00163-0.00263=-0.00100$，$d>N^{1/2}$ 段 $-0.00079$（总 $-0.00179$）；
$N=10^7$: $d\le N^{1/2}$ 段 $+0.00057$，$d>N^{1/2}$ 段 $-0.00122$（总 $-0.00064$）。
⇒ 不能只看 $d\le N^{1/2}$ 段：两段在 $4\cdot10^6$、$10^7$ 上都同阶（且符号相反），
"$d\le N^{1/2}$ 并联 BV" 不会一劳永逸。$|T_3|/N$ 的序列：$10^5:0.0201$，$10^6:0.0086$，$4\cdot10^6:0.0018$，$10^7:0.00064$（$
propto N^{-1/2}$ 到 $N^{-0.7}$ 级）。

**再补（08:40）**：$N=2\cdot10^7$（$U=V=67$，cuts $271,4472$）：$d\le N^{1/2}$ 段 $+0.00041$，$d>N^{1/2}$ 段 $+0.00060$，总 $T_3/N=+0.00101$。
$|T_3|/N$ 序列（$10^5	o2\cdot10^7$）：$0.0201,0.0086,0.0018,0.00064,0.0010$ —— $10^7$ 与 $2\cdot10^7$ 之间**不再下降**（噪声区，$\sim10^{-3}$），两段始终同阶。

## O26 (2027-01-02 11:25) 平衡带 $m\in(N^{1/3},N^{1/2}]$ 上的 $S_m$ 像随机游走（`band_check.py`）

$S_m=\sum_{n\le N/m}c_n\mu(N-mn)$，$c=\mu_{>U}*\Lambda_{>V}$（$U=V=N^{1/4}$）：
| $N$ | 带内 $m$ 个数 | $\max |S_m|/\sqrt{N/m}$ | 均值 | $\sum S_m/N$ | $\sum|S_m|/N$ | $\sum\sqrt{N/m}/N$ |
|---|---|---|---|---|---|---|
| $2\cdot10^6$ | 1289 | 6.97 ($m=157$) | 0.398 | $-0.00058$ | 0.0187 | 0.0373 |
| $10^7$ | 2947 | 5.83 ($m=273$) | 0.472 | $-0.00060$ | 0.0157 | 0.0263 |
| $2\cdot10^7$ | 4201 | 6.85 ($m=299$) | 0.445 | $+0.00039$ | 0.0131 | 0.0225 |
| $4\cdot10^7$ | 5983 | 6.34 ($m=699$) | 0.435 | $-0.00033$ | 0.0112 | 0.0193 |
| $8\cdot10^7$ | 8514 | 7.00 ($m=853$) | 0.500 | $-0.00010$ | 0.0109 | 0.0165 |
| $1.2\cdot10^8$ | 10461 | **10.13** ($m=523$) | 0.467 | $+0.00006$ | 0.0093 | 0.0129 |

**初判**：每个 $S_m$ 的典型大小 $\asymp 0.45\sqrt{N/m}$（与"随机的 $\mu$"一致，均值随 $N$ 稳在 $0.4$–$0.47$）；
$\sum|S_m|$ 约为 $\sum\sqrt{N/m}$ 的一半 ⇒ 带内**没有**系统同号（正负各半），故带的总和 $\sum S_m$ 比 $\sum|S_m|$ 还小 25 倍。
⇒ 若把每个 $S_m$ 都证到 $\ll\sqrt{N/m}\,L^{C}$，带的和就是 $\ll N^{3/4}L^{C}$（远小于 $N$，足以得 $F(N)=o(N)$！），
但 (B) 要的 $NL^{-A}$ 仍差 $N^{1/4}$ 的 saving。**关键数值事实**：$\sum S_m\sim N^{3/4}$ 的"随机预期"与观测相容。

## O27 (2027-01-02 11:33) 块间相消：$\sum|S(D,K)|$ 比 $|\sum S(D,K)|$ 大 28×（$2\cdot10^6$）到 164×（$1.6\cdot10^7$）

从块级数据（`bil_2e6_blocks.txt`、`bil_1.6e7_blocks.txt`，$D,K\ge N^{1/5}$ 的二进块）：
| $N$ | $\sum|S|/N$ | $|\sum S|/N$ | 比 |
|---|---|---|---|
| $2\cdot10^6$ | 0.0470 | 0.00167 | 28 |
| $1.6\cdot10^7$ | 0.0227 | 0.00014 | 164 |
| $3.2\cdot10^7$ | 0.0162 | 0.00040 | 41 |
| $6.4\cdot10^7$ | 0.0148 | 0.00076 | 19 |

**初判**：块和之间还有一层次相消（比 28→164 还在涨）。⇒ 对逐块要 |S|≪NL^{-A} 是**过强**的要求；
真正需要的只是"块的和"这一级的相消。这与 O26 的 $S_m$ 随机游走、"和远小于绝对值和"同一主题。
**下一步**：把 (B) 的陈述改成"块平均"形式（如 $L^2$ 或 $L^1$ over 块），看能否用大筛的整体不等式
（Gauchy–Schwarz 之后对角项的数目）吃下；若可行，需的估计大约是对角 $N^{3/2}$ 量级——已见 A70 的 $N^{5/6}$ 界。

## O28 (2027-01-02 11:40) $S_m$ 的分布：rms $|S_m|/\sqrt{N/m}\approx0.76$–$0.86$，max 在带的最左端（最小 $m$）

$N=2\cdot10^6$: rms 0.755，mean 0.398（比 1.90）；$N=10^7$: rms 0.855，mean 0.472（比 1.81）。
（高斯：rms/mean $=\sqrt{\pi/2}=1.25$；观测 1.8–1.9 ⇒ 尾部比高斯重，符合"$m$ 每个都带对数因子"的图景。）
**max 位置**：三个 $N$ 的 $\max|S_m|/\sqrt{N/m}$ 都在 $m=157,273,299$（最左端：$X=N/m$ 最大）。
**用途**：给 (B′)（CONDITIONAL §13）的数值画像：$|S_m|\lesssim\sqrt{N/m}$ 的常数在 7 以内，$N$ 到 $2\cdot10^7$ 没有增长。

## O29 (2027-01-02 11:42) 平衡带的"随机模型"定量对上了：$\mathrm{SD}\big(\sum_m S_m\big)\approx\sqrt{V N\ln N}$

测得 $\sum_{n\le X}c_n^2/X\approx5.7$（$2\cdot10^6$）–$7.9$（$10^7$）；设 $\mathrm{Var}(S_m)\approx V X$（$X=N/m$），则
$$\mathrm{Var}\Big(\sum_{m\in\rm band}S_m\Big)\approx V N\sum_{m\in\rm band}\frac1m=VN\ln\tfrac{N^{1/2}}{N^{1/3}}=\tfrac{V}{6}N\ln N
\ \Rightarrow\ \mathrm{SD}\approx\sqrt{N\ln N}.$$
预测 vs 观测的 $|T_3^{\rm band}|/N$：$N=2\cdot10^6$ 预测 $0.0027$（观测 $0.00058$）；$N=10^7$ 预测 $0.0013$（观测 $0.00060$）。
**同阶**（观测约为预测的 1/5–1/2）。⇒ 平衡带的 $T_3$ 大小**完全可以由"$S_m$ 是方差 $VX$ 的独立随机和"解释**，
没有任何超出了随机模型的系统性偏差（与 O26/O28 一致）。

## O30 (2027-01-02 12:32) (B′′) 的数值：$\sum_{m\in\rm band}S_m^2/N=2.71\ (2\cdot10^6)$、$3.89\ (10^7)$

`band_check.py`（已加打印）：$\sum S_m^2/N$ 约随 $\ln N$ 缓增（$0.19$→$0.24$ 每 $\ln N$），常数 $C\approx1$。
与对角预测 $N^{1/2}\sum_{n\le N^{1/2}}c_n^2\approx NL^{O(1)}$ 同阶 ⇒ **非对角项只贡献常数级**，没有额外 saving。
比值得到 $\sum_m|S_m|^2 \approx 0.2\,N\ln N$。

## O31 (2027-01-02 12:33) 平衡带的"非对角"是负的且趋于 $-\tfrac12$ 对角：$\sum_m S_m^2\approx\tfrac12 D$

对角 $D=\sum_{m\in\rm band}\sum_{n\le N/m}c_n^2$（executed：`D/N=2.40` at $3\cdot10^5$，`4.80` at $2\cdot10^6$，`7.64` at $10^7$）；
总和 $\sum S_m^2/N$：$1.66$，$2.71$，$3.89$。差（非对角）：$-0.74$，$-2.09$，$-3.75$；
$O/D$：$-0.31$，$-0.44$，$-0.49$。

**更正（12:34）**：上面把"对角"算成 $\sum c_n^2$（忘了 $\mu^2$）。真正的对角是 $DT=\sum_m\sum_n c_n^2\mu^2(N-mn)$：
$DT/N=1.182\ (3\cdot10^5),\ 2.703\ (2\cdot10^6),\ 4.189\ (10^7),\ 5.166\ (4\cdot10^7)$，与总和的差 $O/N$：
$+0.477,\ +0.003,\ -0.300,\ -0.664$（$O/DT$：$+40\%,+0.3\%,-7\%,-13\%$）。⇒ **非对角在 0 附近摆动，没有 $-1/2$ 结构**；
即 $\mu(N-mn)^2$ 的均值 $6/\pi^2$ 已经把 $D/2$ 那件事全部解释了（$0.608D$：$2.92\ vs\ 2.71$、$4.65\ vs\ 3.89$）。

**排除的解释**：小 gap（$n_2-n_1\le3$）的项在 $N=3\cdot10^5$ 只有 $+0.010N$（正、很小），
所以负号来自"长程"的 $(n_1,n_2)$ 对。**没有**找到机制解释 $-\tfrac12$；记号，**留作线索**（若真是 $-1/2$，则 $\sum S_m^2\sim D/2\sim\tfrac12N^{1/2}\sum c_n^2$ 有结构含义）。

## O32 (2027-01-02 12:46) $|S_m|/\sqrt{N/m}$ 的尾部是"指数型"而不是高斯型：$\max\approx$ 均值 $\times\ln(\#m)$

$N=8\cdot10^7$：8514 个 $m$，观测 $\max=7.00$，mean $=0.500$。若为高斯（$\sigma=\rm rms\approx0.87$），
$\max\approx\sigma\sqrt{2\ln8514}=3.7$（太小）；若是指数分布，$\max\approx\sigma\ln8514=7.9$（接近）。
同样 $N=4\cdot10^7$（5983 个）：观测 6.34，指数预测 $\approx0.85\ln5983=7.4$；$2\cdot10^6$（1289 个）：观测 6.97，指数预测 $0.75\ln1289=5.3$（量级对）。
**初判**：均值 $\times\ln$ 的尾部 ⇒ (B′) 的常数需 $L^{C}$ 中的 $C\gtrsim 1$；不影响 (B′) 的形式。

## O33 (2027-01-02 17:40) (B′′) 的非对角核 $K(n_1,n_2)$ 也是"平方根级"：$|K|/\sqrt{\#m}\approx0.4$–$0.5$（median），max 1.9

`kernel_check.py`（$N=2\cdot10^6$，$n\le N^{0.6}$，随机抽 300 对 $(n_1,n_2)$）：
$K(n_1,n_2)=\sum_{m\le N/\max(n_1,n_2)}\mu(N-mn_1)\mu(N-mn_2)$；
$|K|/\sqrt{\#m}$：mean 0.468，median 0.402，max 1.862。

**初判**：核的平方根相消成立（随机符号级）；$K$ 的"形式大小 $\asymp N$、长度 $\asymp N/\max(n_1,n_2)$" 与 (B′)/(B) 的 μ-相关是同一个对象（A70/A77）。
**用途**：(B′′) 的误差 $O=\sum_{n_1\ne n_2}c_{n_1}c_{n_2}K(n_1,n_2)$ 数值上是 √-级核叠加；
但用 $|K|\lesssim\sqrt{N/n_2}$ + $\sum_{n_1\le n_2}|c_{n_1}|\approx n_2L^{C}$ 得到的 $|O|\lesssim N^2$ 仍差一个 $N$（需再用 $c$ 的符号）。

**O33 补（17:40）**：按 $\gcd(n_1,n_2)$ 分组抽 600 对：$\gcd=1$ mean 0.482（355 对），$\gcd>1$ mean 0.431（245 对）——**没有分组差异**；
核的大小对 $\gcd$ 不敏感（与"随机 μ"一致）。

**O33 再补（17:44）**：$N=10^7$（$n\le N^{0.6}=15848$，1638 个 $n$，抽 300 对）：$|K|/\sqrt{\#m}$ mean 0.410、median 0.284、max 2.00 —— 与 $2\cdot10^6$ 一致（√-级）。

**O33 再补（17:55）**：$N=2\cdot10^7$（$n\le 24022$，2350 个 $n$，抽 300 对）：mean 0.467、median 0.396、max 1.976 —— 三点一致（√-级，无 $N$-增长）。

## O34 (2027-01-02 17:36) 带内最左 10% 的 $m$ 大 3 倍：$|S_m|/\sqrt{N/m}$ 随 $m$ 下降

把带 $m\in(N^{1/3},N^{1/2}]$ 切成最左 10% 与其余：
| $N$ | 左 10% mean / max | 其余 mean / max |
|---|---|---|
| $2\cdot10^6$ | 0.979 / 6.97 | 0.333 / 3.19 |
| $10^7$ | 1.122 / 5.83 | 0.400 / 4.10 |

（全局 mean 0.40–0.47 是被左端抬起来的。）若写成 $|S_m|/\sqrt{N/m}\sim(\ln(N/m))^{-c}$：左端 $\ln X=\tfrac23\ln N$、其余 $\approx\tfrac12\ln N$，
比值 $0.75^{-c}=3$ ⇒ $c\approx3.8$。**初判**：不是 (B′) 的常数为 7，而是"$|S_m|\sim\sqrt{N/m}/\ln^{3.8}(N/m)$"型（比 √ 还小）：这对 (B′) 是**好消息**（数值上）。

**O34 补（17:43）**：第二矩的分布（左 10% vs 其余，$\Sigma S_m^2/N$ 与 $DT/N$）：
$N=2\cdot10^6$: 左 $1.70$ $(DT\ 1.71)$，其余 $1.01$ $(1.00)$；
$N=10^7$: 左 $2.39$ $(2.75)$，其余 $1.50$ $(1.44)$。
⇒ 每一段都"总和 $pprox$ DT"（对角占优），没有哪一段出格。

**O34 再补（17:44）**：先怀疑右端只是"支撑效应"（$c_n=0$ 对 $n\le N^{1/2}$，$m$ 近 $N^{1/2}$ 时 $X=N/m$ 里能取的 $n$ 只有 $(N^{1/2},N/m]$ 共 $L=N/m-N^{1/2}$ 个）。
改用有效长度归一 $|S_m|/\sqrt{L}$：左均值 $1.051$/max $7.39$（$2\cdot10^6$），$1.191$/$6.10$（$10^7$）；其余 $0.456$/$3.97$，$0.558$/$4.90$。
⇒ **支撑效应只能解释一部分**，左端仍大 ~2.2 倍（$N=10^7$）。
